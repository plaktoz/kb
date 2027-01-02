#!/usr/bin/env python3
"""PreToolUse policy that lets the unattended kb pipeline (`claude -p`) work without a human to ask.

Claude Code runs this before every Write, Edit and Bash call, in the main session and in subagents.
It reads the call as JSON on stdin and answers in one of three ways:

  allow  the call is fully understood and stays inside the pipeline's folders
  deny   the call force-pushes, hard-resets or cleans a git tree
  (none) anything else: no output, so Claude Code applies the permission rules in settings.json.
         With nobody to ask in `claude -p`, that means the call is refused. Interactive sessions
         get their normal prompt.

So the policy can only widen access inside the folders named below, and it never loosens the
protected files: data/investments.md, skills-lock.json, .obsidian/, .git/, .claude/ and kbm.log.md
get no answer from it. The activity log stays append-only through kb_log.py.

Bash commands are read, not pattern-matched: quotes, `$(...)`, heredocs and newlines are resolved,
the command is split into segments, and every segment must be understood. One segment the policy
cannot read means no answer for the whole command. Every decision is appended to .scratch/policy.log.

Standard library only. Tests: python3 -m unittest discover -s .claude/hooks
"""
import json
import os
import re
import shlex
import sys
import tempfile
import time

WRITE_DIRS = ("wiki", "topics", "daily-update", "weekly-update", "research", "canvases",
              "raw", "youtube-transcript", ".scratch")
WRITE_FILES = ("librarian-report.md", "librarian-followup.md", "glossary.md")
RM_DIRS = (".scratch", "raw/url")
ARCHIVE = re.compile(r"^raw/(?:processed|archived)/")
NOT_ADDABLE = ("data/investments.md", "skills-lock.json", ".obsidian", ".git", ".claude", ".env")
NOTIFY = "~/.claude/channels/telegram/notify.sh"

OPAQUE = "\x01"  # a value the policy cannot know, such as the output of a command
LOOP = "\x02"    # a loop variable over a literal word list: every word is checked as a path
SKILL_SCRIPT = re.compile(r"^\.claude/skills/kb-[a-z0-9-]+/scripts/[A-Za-z0-9_]+\.py$")
BRANCH = re.compile(r"^(?:daily|issue|fix|feat|chore)/[A-Za-z0-9._-]+$")
SECRET = re.compile(r"(?:^|/)\.env(?:$|\.)|\.ssh|\.aws|\.gnupg|\.netrc|id_rsa|credentials|\.claude/channels|\.claude\.json")
HEREDOC = re.compile(r"<<(?P<dash>-?)[ \t]*(?P<q>['\"]?)(?P<tag>[A-Za-z_][A-Za-z0-9_]*)(?P=q)")
DATE_SUB = re.compile(r"date(?:\s+['\"]?\+[%\w:. -]*['\"]?)?")
NULL_REDIRECT = re.compile(r"\d?>&\d|&>>?\s*/dev/null|\d?>>?\s*/dev/null")
ASSIGN = re.compile(r"^[A-Za-z_]\w*=")
KEYWORDS = {"do", "then", "else", "elif", "fi", "done", "while", "until", "if", "!", "{", "}"}
READ_ONLY = {"ls", "cat", "head", "tail", "wc", "grep", "egrep", "rg", "sort", "uniq", "cut", "tr", "echo",
             "printf", "date", "pwd", "true", "false", "test", "[", "[[", "basename", "dirname", "stat",
             "diff", "jq", "file", "realpath", "which", "sleep", "find", "sed", "awk"}
GIT_READ = {"status", "diff", "log", "show", "rev-parse", "symbolic-ref", "ls-files", "describe", "blame",
            "cat-file", "shortlog", "fetch", "check-ignore", "reflog", "ls-remote"}
GH_ALLOWED = {"pr": {"create", "view", "list", "checks", "diff", "status", "merge", "comment"},
              "issue": {"list", "view", "comment", "close"}, "repo": {"view"}, "label": {"list"},
              "auth": {"status"}}


class Unknown(Exception):
    """The policy cannot read the call, so it gives no answer."""


class Deny(Exception):
    pass


class Policy:
    def __init__(self, root, cwd=None):
        self.root = os.path.realpath(root)
        self.cwd = os.path.realpath(cwd or root)
        self.vars = {}
        self.temp_roots = {os.path.realpath("/tmp"), os.path.realpath(tempfile.gettempdir())}

    # ---- paths -------------------------------------------------------------------------------
    def resolve(self, text):
        if OPAQUE in text or any(ch in text for ch in "{`\0"):
            raise Unknown(f"path not known: {text!r}")
        return os.path.realpath(os.path.join(self.cwd, os.path.expanduser(text)))

    def rel(self, path):
        rel = os.path.relpath(path, self.root)
        return None if rel == ".." or rel.startswith("../") else rel

    def in_temp(self, path):
        return any(path.startswith(base + "/kb-") for base in self.temp_roots)

    def can_write(self, path):
        rel = self.rel(path)
        if rel is None:
            return self.in_temp(path)
        if ARCHIVE.match(rel) and os.path.lexists(path):
            return False  # an archived source is never rewritten; a new file may still be moved in
        return rel in WRITE_FILES or any(rel.startswith(d + "/") for d in WRITE_DIRS)

    def write_target(self, text):
        if text == "/dev/null":
            return
        if LOOP in text:
            # a loop variable carries every word its list can produce, so each one is checked as a path
            head, _, values = text.partition(LOOP)
            for value in values.split("\n"):
                self.write_target(head + value)
            return
        if not self.can_write(self.resolve(text)):
            raise Unknown(f"not a pipeline output path: {text}")

    # ---- reading the command -----------------------------------------------------------------
    def sanitize(self, s, i=0, nested=False):
        """Turn a command into plain text: heredoc bodies and comments dropped, newlines made into `;`,
        each `$(...)` replaced by its value. Returns (text, index after it)."""
        out, q, depth, pending, n = [], None, 0, [], len(s)
        while i < n:
            c = s[i]
            if q == "'":
                out.append(c)
                q = None if c == "'" else q
                i += 1
                continue
            if c == "\\":
                out.append(" " if s.startswith("\\\n", i) else s[i:i + 2])
                i += 2
                continue
            if c == "`":
                raise Unknown("backtick")
            if c == "$" and s.startswith("$(", i):
                if s.startswith("$((", i):
                    end = s.find("))", i + 3)
                    if end == -1 or not re.fullmatch(r"[\w\s+\-*/%()]*", s[i + 3:end]):
                        raise Unknown("arithmetic")
                    out.append(OPAQUE)
                    i = end + 2
                    continue
                inner, i = self.sanitize(s, i + 2, nested=True)
                out.append(self.sub_value(inner))
                continue
            if q is None:
                if c == "<" and s.startswith("<<", i) and not s.startswith("<<<", i):
                    m = HEREDOC.match(s, i)
                    if not m:
                        raise Unknown("heredoc")
                    pending.append((m["tag"], bool(m["q"]), bool(m["dash"])))
                    out.append("<< HEREDOC ")
                    i = m.end()
                    continue
                if c == "\n":
                    i = self.skip_heredocs(s, i + 1, pending)
                    pending = []
                    out.append(" ; ")
                    continue
                if c == "#" and (i == 0 or s[i - 1] in " \t\n;&|("):
                    while i < n and s[i] != "\n":
                        i += 1
                    continue
                if c == "(":
                    depth += 1
                elif c == ")":
                    if nested and depth == 0:
                        if pending:
                            raise Unknown("heredoc not closed")
                        return "".join(out), i + 1
                    depth = max(depth - 1, 0)
            if c == "'" and q is None:
                q = "'"
            elif c == '"':
                q = '"' if q is None else None
            out.append(c)
            i += 1
        if nested or q or pending:
            raise Unknown("unterminated")
        return "".join(out), i

    @staticmethod
    def skip_heredocs(s, pos, pending):
        for tag, quoted, dash in pending:
            body = []
            while True:
                end = s.find("\n", pos)
                line = s[pos:] if end == -1 else s[pos:end]
                if (line.lstrip("\t") if dash else line) == tag:
                    pos = len(s) if end == -1 else end + 1
                    break
                if end == -1:
                    raise Unknown("heredoc not closed")
                body.append(line)
                pos = end + 1
            text = "\n".join(body)
            if not quoted and ("$(" in text or "`" in text):
                raise Unknown("heredoc body runs commands")
        return pos

    def sub_value(self, inner):
        if DATE_SUB.fullmatch(inner.strip()):
            return "DATE"
        child = Policy(self.root, self.cwd)
        child.vars = dict(self.vars)
        child.run(inner)
        return OPAQUE

    def expand(self, token):
        if token.startswith("~"):
            token = os.path.expanduser(token)
        token = re.sub(r"\$\{(\w+)([#%]{1,2})([^}]*)\}", lambda m: self.trim(m[1], m[2], m[3]), token)
        token = re.sub(r"\$(?:(\w+)|\{(\w+)\})", lambda m: self.vars.get(m[1] or m[2], OPAQUE), token)
        return token.replace("$", OPAQUE)

    def trim(self, name, op, pattern):
        """${var#pat} and ${var%pat}: remove a shortest (#, %) or longest (##, %%) prefix or suffix. Only a loop
        value with a known word list is trimmed; the result must still be a value the policy can check."""
        value = self.vars.get(name, OPAQUE)
        if value == OPAQUE or not value.startswith(LOOP) or OPAQUE in pattern or "$" in pattern:
            return OPAQUE
        words = value[len(LOOP):].split("\n")
        glob = lambda p: re.escape(p).replace(r"\*", ".*").replace(r"\?", ".")
        out = []
        for w in words:
            if op[0] == "#":
                rx = "^" + glob(pattern)
                k = range(len(w) + 1) if op == "#" else range(len(w), -1, -1)
                cut = next((w[i:] for i in k if re.fullmatch(glob(pattern), w[:i])), w)
            else:
                k = range(len(w) + 1) if op == "%" else range(len(w), -1, -1)
                cut = next((w[:len(w) - i] for i in k if re.fullmatch(glob(pattern), w[len(w) - i:])), w)
            out.append(cut)
        return LOOP + "\n".join(out)

    # ---- deciding ----------------------------------------------------------------------------
    def check(self, command):
        text, _ = self.sanitize(command)
        self.run(text)

    def run(self, text):
        lex = shlex.shlex(NULL_REDIRECT.sub(" ", text), posix=True, punctuation_chars=True)
        lex.whitespace_split, lex.commenters = True, ""
        try:
            tokens = list(lex)
        except ValueError as e:
            raise Unknown(str(e))
        segments = [[]]
        for token in tokens:
            if token in (";", "&&", "||", "|"):
                segments.append([])
            else:
                segments[-1].append(token)
        for segment in segments:
            if segment:
                self.segment(segment)

    def segment(self, tokens):
        tokens = [t if set(t) <= set("();<>|&") else self.expand(t) for t in tokens]
        while tokens and tokens[0] in KEYWORDS:
            tokens.pop(0)
        if tokens[:1] == ["for"]:
            if len(tokens) < 4 or tokens[2] != "in":
                raise Unknown("for loop")
            words = tokens[3:]
            values = self.loop_values(words)
            self.vars[tokens[1]] = LOOP + "\n".join(values) if values is not None else OPAQUE
            return
        args, targets, i = [], [], 0
        while i < len(tokens):
            t = tokens[i]
            if t in (">", ">>", "<"):
                if i + 1 >= len(tokens):
                    raise Unknown("redirect without a target")
                if t == "<":
                    self.no_secret([tokens[i + 1]])
                else:
                    targets.append(tokens[i + 1])
                i += 2
            elif t in ("<<", "<<<"):
                i += 2
            elif t and set(t) <= set("();<>|&"):
                raise Unknown(f"shell syntax {t!r}")
            else:
                args.append(t)
                i += 1
        while args and ASSIGN.match(args[0]):
            name, value = args.pop(0).split("=", 1)
            self.vars[name] = value
        for target in targets:
            self.write_target(target)
        if not args:
            return
        prog, rest = args[0], args[1:]
        if os.path.expanduser(prog) == os.path.expanduser(NOTIFY):
            return
        if "/" in prog:
            if prog.rsplit("/", 1)[1] in READ_ONLY and prog.startswith(("/bin/", "/usr/bin/")):
                prog = prog.rsplit("/", 1)[1]  # the same read-only program, called by its full path
            else:
                raise Unknown(f"program by path: {prog}")
        handler = getattr(self, "do_" + prog.replace("[", "test"), None)
        if prog in READ_ONLY:
            self.read_only(prog, rest)
        elif handler:
            handler(rest)
        else:
            raise Unknown(f"program not in the policy: {prog}")

    # ---- programs ----------------------------------------------------------------------------
    @staticmethod
    def no_secret(args):
        if any(SECRET.search(a) for a in args):
            raise Unknown("names a secret file")

    def read_only(self, prog, args):
        self.no_secret(args)
        banned = {"find": {"-delete", "-execdir", "-ok", "-okdir", "-fprint", "-fprintf", "-fls"},
                  "sort": {"-o", "--output"}, "date": {"-s", "--set"}}.get(prog, set())
        if banned & set(args) or (prog == "sort" and any(a.startswith("-o") for a in args)):
            raise Unknown(f"{prog} flag writes")
        if prog == "sed" and any(re.search(r"(?:^|[;{}\s\d,$/])[we]\b", script) for script in self.sed_scripts(args)):
            raise Unknown("sed script writes a file or runs a command")
        if prog == "find" and "-exec" in args:
            # -exec runs another program on each match; only a read-only program is allowed, and its name must be literal
            i = args.index("-exec")
            runner = args[i + 1] if i + 1 < len(args) else ""
            if runner not in ("grep", "egrep", "wc", "head", "tail", "cat", "file", "stat", "basename", "sed", "awk") \
                    or (runner in ("sed", "awk")) and not args[i + 1:]:
                raise Unknown("find -exec runs a program that can write")
            if runner == "sed" and any(a.startswith("-i") or a == "--in-place" for a in args[i + 1:]):
                raise Unknown("find -exec sed -i writes files")
        if prog == "sed" and any(a.startswith("--in-place") or re.match(r"-[A-Za-z]*i", a) for a in args):
            self.sed_in_place(args)
        if prog == "awk" and any(re.search(r"system\s*\(|getline|\bprintf?\b[^;}]*?(?<![<>=!])>|\bprintf?\b[^;}]*?\|", a) for a in args):
            raise Unknown("awk script writes or runs a command")

    @staticmethod
    def sed_scripts(args):
        """The sed script text: each -e/--expression value, or else the first argument that is not a flag. File
        operands are not scripts, so a path such as .../tool-results/... is never read as sed commands."""
        scripts, i, explicit = [], 0, False
        while i < len(args):
            a = args[i]
            if a in ("-e", "--expression") and i + 1 < len(args):
                scripts.append(args[i + 1])
                explicit = True
                i += 2
            elif a.startswith("--expression="):
                scripts.append(a.split("=", 1)[1])
                explicit = True
                i += 1
            else:
                i += 1
        if not explicit:
            first = next((a for a in args if not a.startswith("-")), None)
            if first is not None:
                scripts.append(first)
        return scripts

    def sed_in_place(self, args):
        """sed -i edits its files, so each one must be a pipeline output, like any other write."""
        files, script_given, i = [], False, 0
        while i < len(args):
            a = args[i]
            if a in ("-f", "--file"):
                raise Unknown("sed script read from a file")
            if a in ("-e", "--expression"):
                script_given, i = True, i + 2
            elif a.startswith("-") and a != "-":
                i += 2 if re.fullmatch(r"-[A-Za-z]*i", a) and i + 1 < len(args) and args[i + 1] == "" else 1
            else:
                files.append(a)
                i += 1
        files = files if script_given else files[1:]
        if not files:
            raise Unknown("sed -i without a file")
        for f in files:
            self.write_target(f)

    def loop_values(self, words):
        """Values a for-loop variable can take, or None when the list cannot be known. A glob is represented by
        its folder plus a marker, so it is checked as "some name inside that folder": it passes only when the
        folder itself is a pipeline output folder, and it can never be a protected file."""
        values = []
        for w in words:
            if OPAQUE in w or "$" in w or "`" in w:
                return None
            if any(ch in w for ch in "*?["):
                folder, _, pattern = w.rpartition("/")
                if "*" in folder or "?" in folder or "[" in folder or not folder:
                    return None
                if not self.can_write(self.resolve(folder + "/_")):
                    return None
                values.append(folder + "/_")
            else:
                values.append(w)
        return values

    def do_read(self, args):
        names = [a for a in args if not a.startswith("-")]
        if any(a.startswith("-") and a not in ("-r", "-d") for a in args):
            raise Unknown("read flag not in the policy")
        for name in names[1:] if "-d" in args else names:
            self.vars[name] = OPAQUE

    def do_xargs(self, args):
        """xargs runs another program, so that program has to pass the same checks with unknown arguments."""
        rest = [a for a in args if a not in ("-r", "-0", "-n1", "-P1")]
        if not rest or rest[0].startswith("-") or rest[0] not in READ_ONLY - {"find", "sed", "awk"}:
            raise Unknown("xargs runs a program that can write")
        self.read_only(rest[0], rest[1:])

    def read_from_scratch(self, name):
        rel = self.rel(self.resolve(name))
        if rel is None or not rel.startswith(".scratch/"):
            raise Unknown(f"file read by the command is not under .scratch/: {name}")

    def do_cd(self, args):
        if len(args) != 1:
            raise Unknown("cd needs one directory")
        path = self.resolve(args[0])
        if SECRET.search(path + "/"):
            raise Unknown("cd into a secret folder")
        self.cwd = path

    def paths(self, args, flags):
        if any(a.startswith("-") and a not in flags for a in args):
            raise Unknown("flag not in the policy")
        paths = [a for a in args if not a.startswith("-")]
        if not paths:
            raise Unknown("no path")
        return paths

    def do_mkdir(self, args):
        for p in self.paths(args, {"-p"}):
            rel = self.rel(self.resolve(p))
            if rel not in WRITE_DIRS:
                self.write_target(p)

    def do_touch(self, args):
        for p in self.paths(args, set()):
            self.write_target(p)

    def do_mv(self, args):
        paths = self.paths(args, {"-n", "-f", "-v"})
        if len(paths) < 2:
            raise Unknown("mv needs a source and a destination")
        for p in paths:
            self.write_target(p)

    def do_cp(self, args):
        paths = self.paths(args, {"-r", "-R", "-p", "-n", "-v", "-f"})
        self.no_secret(paths)
        self.write_target(paths[-1])

    def do_tee(self, args):
        for p in self.paths(args, {"-a"}):
            self.write_target(p)

    def do_rm(self, args):
        paths = self.paths(args, {"-f", "-r", "-R", "-rf", "-fr", "-v"})
        recursive = any(a.startswith("-") and ("r" in a or "R" in a) for a in args)
        for p in paths:
            path = self.resolve(p)
            rel = self.rel(path)
            inside = rel is not None and any(rel.startswith(d + "/") for d in RM_DIRS)
            scratch = rel is not None and rel.startswith(".scratch/") or self.in_temp(path)
            if not (inside or self.in_temp(path)) or (recursive and not scratch):
                raise Unknown(f"rm outside the scratch areas: {p}")

    def do_python3(self, args):
        # -I, -B, -u and -E only change how the interpreter runs; -c, -m and - run code that is not a committed script
        while args and args[0] in ("-I", "-B", "-u", "-E", "-s", "-S", "-O"):
            args = args[1:]
        if not args:
            raise Unknown("python3 without a script")
        path = self.resolve(args[0])
        rel = self.rel(path)
        if not (rel and SKILL_SCRIPT.match(rel) and os.path.isfile(path)):
            raise Unknown(f"not a kb skill script: {args[0]}")

    def do_gh(self, args):
        if len(args) < 2 or args[1] not in GH_ALLOWED.get(args[0], ()) or "--admin" in args:
            raise Unknown("gh command not in the policy")

    def do_git(self, args):
        if not args:
            raise Unknown("git without a command")
        sub, rest = args[0], args[1:]
        if (sub == "push" and any(a in ("-f",) or a.startswith(("--force", "+")) for a in rest)) \
                or (sub == "reset" and "--hard" in rest) or sub == "clean":
            raise Deny("force-push, hard reset and clean are not part of the pipeline")
        if sub in GIT_READ:
            if any(a.startswith("--output") for a in rest):
                raise Unknown("git writes a file")
        elif sub == "branch":
            # listing only: any name given without --list would create or delete a branch
            listing = {"--show-current", "-a", "-r", "-v", "-vv", "--list", "-l", "--merged", "--no-merged"}
            if any(a.startswith("-") and a not in listing and not a.startswith(("--merged", "--no-merged")) for a in rest):
                raise Unknown("git branch changes branches")
            if any(not a.startswith("-") for a in rest) and "--list" not in rest and "-l" not in rest:
                raise Unknown("git branch with a name creates or deletes a branch")
        elif sub in ("checkout", "switch"):
            names = [a for a in rest if a not in ("-b", "-c", "-q", "--quiet")]
            if not 1 <= len(names) <= 2 or not all(n == "main" or n == "origin/main" or BRANCH.match(n) for n in names):
                raise Unknown("checkout target not in the policy")
        elif sub == "mv":
            moved = self.paths(rest, {"-f", "-k"})
            if len(moved) < 2:
                raise Unknown("git mv needs a source and a destination")
            for p in moved:
                self.write_target(p)
        elif sub == "add":
            rest = [a for a in rest if a not in ("-A", "--all", "-u")] if any(a in ("-A", "--all", "-u") for a in rest) else rest
            for p in self.paths(rest, set()):
                rel = self.rel(self.resolve(p))
                if rel in (None, ".") or any(rel == d or rel.startswith(d + "/") for d in NOT_ADDABLE):
                    raise Unknown(f"git add of {p}")
        elif sub == "commit":
            i = 0
            while i < len(rest):
                if rest[i] in ("-m", "-F", "--file") and i + 1 < len(rest):
                    if rest[i] in ("-F", "--file"):
                        # a message file is read, so it must be one the run itself wrote under .scratch/
                        self.read_from_scratch(rest[i + 1])
                    i += 2
                elif rest[i] in ("-q", "--quiet"):
                    i += 1
                else:
                    raise Unknown("commit flag not in the policy")
        elif sub == "push":
            names = [a for a in rest if a not in ("-u", "--set-upstream", "-q", "--quiet")]
            if len(names) != 2 or names[0] != "origin" or not BRANCH.match(names[1]):
                raise Unknown("push target not in the policy")
        elif sub == "pull":
            if not set(rest) <= {"--ff-only", "origin", "main", "-q"}:
                raise Unknown("pull not in the policy")
        else:
            raise Unknown(f"git {sub} not in the policy")


def decide(event, root):
    """Return ("allow" | "deny", reason), or None for no answer."""
    tool, data = event.get("tool_name"), event.get("tool_input") or {}
    policy = Policy(root, event.get("cwd") or root)
    try:
        if tool in ("Write", "Edit", "MultiEdit"):
            path = data.get("file_path") or ""
            if not os.path.isabs(path) or not policy.can_write(os.path.realpath(path)):
                raise Unknown("not a pipeline output path")
            return "allow", "pipeline output path"
        if tool == "Bash":
            command = data.get("command")
            if not isinstance(command, str) or not command.strip():
                raise Unknown("no command")
            policy.check(command)
            return "allow", "every command in the policy"
    except Deny as e:
        return "deny", str(e)
    except Unknown as e:
        return None, str(e)
    return None, "tool not covered"


def main():
    event = json.load(sys.stdin)
    root = os.environ.get("CLAUDE_PROJECT_DIR") or event.get("cwd") or os.getcwd()
    try:
        decision, reason = decide(event, root)
    except Exception as e:  # a bug in the policy must never turn into an allow
        decision, reason = None, f"policy error: {type(e).__name__}: {e}"
    data = event.get("tool_input") or {}
    try:
        os.makedirs(os.path.join(root, ".scratch"), exist_ok=True)
        with open(os.path.join(root, ".scratch", "policy.log"), "a") as f:
            f.write(json.dumps({"t": time.strftime("%H:%M:%S"), "tool": event.get("tool_name"),
                                "agent": event.get("agent_id"), "decision": decision or "none",
                                "reason": reason, "target": (data.get("file_path") or data.get("command") or "")[:160]}) + "\n")
    except OSError:
        pass
    if decision:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": decision,
                                                 "permissionDecisionReason": reason}}))


if __name__ == "__main__":
    main()
