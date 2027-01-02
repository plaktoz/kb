#!/usr/bin/env python3
"""Deterministic half of /kb-scrapecontent: find pending URLs, probe them, and close out the run.

  scrape_queue.py probe URL...           probe the given URLs, print JSON
  scrape_queue.py discover [--out FILE]  read raw/url/, drop already-scraped URLs, probe the rest;
                                         writes the queue to FILE (default: a fresh temp dir) and
                                         prints a summary naming it
  scrape_queue.py seen URL...            split URLs into inVault (a source_url in raw/ or wiki/),
                                         failedBefore (named in kbm.log.md, e.g. scrape-failed),
                                         blockedDomain (domain listed in data/blocked-domains.md) and fresh
  scrape_queue.py finalize QUEUE ROWS    append ROWS (JSON list of {filename, activity}) to
                                         kbm.log.md, archive the source files named in QUEUE and
                                         regenerate data/blocked-domains.md; blockedDomains lists
                                         domains auto-blocked by this run
  scrape_queue.py blocklist              regenerate data/blocked-domains.md and print it as JSON
  scrape_queue.py free-name NAME         print NAME, or NAME-2, NAME-3, ... (before the .md), whichever is the first
                                         that exists in none of raw/, raw/processed/ and raw/archived/

Probe verdicts: ok (article text saved to text_path), thin, paywall, blocked, unreachable,
dead (HTTP 404/410). Every URL resolves within TIMEOUT_S, and a whole batch within DEADLINE_S
per 32 URLs, so a stalling site can never hang a run.

A domain is auto-blocked when its last BLOCK_STREAK or more scrapes in kbm.log.md all failed for a
reason other than a dead link. The block expires BLOCK_DAYS after the last failure, because a blocked
domain is never scraped again and so can never log the success that would clear it. Manual rows in
data/blocked-domains.md are never rewritten.

Test runs: KB_MAX_URLS=N makes discover probe only the first N unscraped URLs, so a whole pipeline run
exercises every stage on a small input and costs a fraction of a full run. The URL files are still
archived by finalize, so the rest of that day's URLs are dropped; never set it for a real daily run.

Run from the vault root. Standard library only.
"""
import hashlib
import json
import logging
import os
import re
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass
from datetime import date, datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit

log = logging.getLogger("scrape_queue")
TIMEOUT_S = 10
DEADLINE_S = 20
SLOTS = 32
MAX_BYTES = 3_000_000
MAX_TEXT_CHARS = 60_000
THIN_CHARS = 600
TEASER_CHARS = 2_500
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36")
TRACKING_PREFIXES = ("utm_", "fbclid", "gclid", "mc_", "ref")
URL_RE = re.compile(r"https?://[^\s<>\"'`)\]]+")
CHALLENGE_RE = re.compile(
    r"cf-chl-|challenge-platform|<title>\s*(just a moment|attention required|access denied|"
    r"are you a robot|pardon our interruption|security check)|captcha-delivery|px-captcha|"
    r"perimeterx|datadome|_incapsula_|enable javascript and cookies to continue",
    re.I,
)
PAYWALL_RE = re.compile(
    r"subscribe to (continue|read)|to continue reading|already a subscriber|"
    r"this (article|content) is (for|available to) (subscribers|members)|"
    r"create a free account to (continue|read)|sign in to read",
    re.I,
)
LIVE_BLOG_RE = re.compile(r"live-updates|/live/|liveblog", re.I)
DEAD_STATUSES = {404, 410}
DEAD_REASON_RE = re.compile(r"\b(404|410|dead|not found)\b", re.I)
CELL_BREAK_RE = re.compile(r"[|\n]")
BLOCK_STREAK = 2
BLOCK_DAYS = 60
BLOCKLIST = Path("data") / "blocked-domains.md"
BLOCKLIST_HEADER = f"""# Blocked domains

The news agent skips these domains. `manual` rows are hand-edited and never touched by code.
`auto` rows are regenerated from `kbm.log.md` by `scrape_queue.py` on every `finalize` or
`blocklist` run. A domain is listed while its last {BLOCK_STREAK} or more scrapes all failed (dead links
excluded) and drops off after its next success or {BLOCK_DAYS} days after its last failure. A domain
also covers its subdomains.

| Domain | Source | Reason | Since |
|--------|--------|--------|-------|
"""


@dataclass
class Probe:
    url: str
    verdict: str
    reason: str
    status: int | None = None
    chars: int = 0
    title: str = ""
    author: str = ""
    published: str = ""
    text_path: str | None = None


class _Extract(HTMLParser):
    SKIP = {"script", "style", "noscript", "nav", "header", "footer", "aside", "svg", "button"}
    BLOCK = {"p", "h1", "h2", "h3", "h4", "li", "blockquote", "pre"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.block = None
        self.buf = []
        self.paras = []
        self.loose = []
        self.meta = {}
        self.ld = []
        self.ldbuf = []
        self.in_ld = False
        self.in_title = False
        self.title = ""
        self.time = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "meta":
            key = (a.get("property") or a.get("name") or "").lower()
            if key and a.get("content"):
                self.meta.setdefault(key, a["content"].strip())
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self.in_ld = True
            self.ldbuf = []
        elif tag == "title":
            self.in_title = True
        elif tag == "time" and a.get("datetime") and not self.time:
            self.time = a["datetime"]
        elif tag == "br":
            self.loose.append("\n")
        if tag in self.SKIP and not self.in_ld:
            self.skip += 1
        elif tag in self.BLOCK and not self.skip:
            self.block = tag
            self.buf = []

    def handle_endtag(self, tag):
        if tag == "script" and self.in_ld:
            self.ld.append("".join(self.ldbuf))
            self.in_ld = False
            return
        if tag == "title":
            self.in_title = False
        if tag in self.SKIP and self.skip:
            self.skip -= 1
        elif tag == self.block:
            text = " ".join("".join(self.buf).split())
            if text:
                self.paras.append(("## " if tag in ("h2", "h3") else "") + text)
            self.block = None

    def handle_data(self, data):
        if self.in_ld:
            self.ldbuf.append(data)
        elif self.skip:
            return
        elif self.block:
            self.buf.append(data)
        elif self.in_title:
            self.title += data
        else:
            self.loose.append(data.replace("\n", " "))


def _ld_objects(blobs):
    for blob in blobs:
        try:
            data = json.loads(blob)
        except ValueError:
            continue
        stack = [data]
        while stack:
            node = stack.pop()
            if isinstance(node, list):
                stack.extend(node)
            elif isinstance(node, dict):
                yield node
                stack.extend(v for k, v in node.items() if k == "@graph")


def _ld_first(objs, key):
    for o in objs:
        v = o.get(key)
        if isinstance(v, list) and v:
            v = v[0]
        if isinstance(v, dict):
            v = v.get("name")
        if v not in (None, ""):
            return v
    return None


def parse(html):
    p = _Extract()
    p.feed(html)
    objs = list(_ld_objects(p.ld))
    free = _ld_first(objs, "isAccessibleForFree")
    text = "\n\n".join(p.paras)
    lines = (" ".join(line.split()) for line in "".join(p.loose).split("\n"))
    loose = "\n\n".join(line for line in lines if line)
    if len(loose) > 3 * len(text):
        # Table/<font> layouts (e.g. paulgraham.com) keep the essay outside <p>; on 484 real
        # article pages this switch fired only for those.
        text = loose
    return {
        "text": text,
        "title": (p.meta.get("og:title") or _ld_first(objs, "headline") or p.title).strip(),
        "author": str(p.meta.get("author") or _ld_first(objs, "author") or "").strip(),
        "published": str(p.meta.get("article:published_time") or _ld_first(objs, "datePublished")
                         or p.time or "")[:10],
        "paywalled": str(free).lower() == "false",
    }


# Ordered: the first matching rule decides the verdict.
RULES = [
    ("dead", lambda s, h, d, u: s in DEAD_STATUSES, "http {status}"),
    ("blocked", lambda s, h, d, u: bool(CHALLENGE_RE.search(h[:20000])), "bot challenge page"),
    ("unreachable", lambda s, h, d, u: s >= 500, "http {status}"),
    ("blocked", lambda s, h, d, u: s >= 400, "http {status}"),
    ("paywall", lambda s, h, d, u: d["paywalled"] and len(d["text"]) < TEASER_CHARS,
     "isAccessibleForFree=false, {chars} chars visible"),
    ("paywall", lambda s, h, d, u: bool(PAYWALL_RE.search(d["text"])) and len(d["text"]) < TEASER_CHARS,
     "subscribe prompt, {chars} chars visible"),
    ("thin", lambda s, h, d, u: bool(LIVE_BLOG_RE.search(u)), "live blog url"),
    ("thin", lambda s, h, d, u: len(d["text"]) < THIN_CHARS, "{chars} chars of text, likely js-rendered"),
    ("ok", lambda s, h, d, u: len(d["text"]) > MAX_TEXT_CHARS, f"{{chars}} chars of text, first {MAX_TEXT_CHARS} kept"),
    ("ok", lambda s, h, d, u: True, "{chars} chars of text"),
]


def classify(url, status, html):
    d = parse(html)
    for verdict, test, reason in RULES:
        if test(status, html, d, url):
            return verdict, reason.format(status=status, chars=len(d["text"])), d


def _fetch(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    })
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_S) as r:
            status, raw, ctype = r.status, r.read(MAX_BYTES), r.headers.get("Content-Type", "")
    except urllib.error.HTTPError as e:
        with e:
            status, raw, ctype = e.code, e.read(MAX_BYTES), e.headers.get("Content-Type", "")
    charset = (re.search(r"charset=([\w-]+)", ctype) or [None, "utf-8"])[1]
    try:
        return status, raw.decode(charset, errors="replace"), ctype
    except LookupError:
        return status, raw.decode("utf-8", errors="replace"), ctype


def probe_one(url, outdir):
    p = _probe(url, outdir)
    level = logging.INFO if p.verdict == "ok" else logging.WARNING
    log.log(level, "probe %-11s %s (%s)", p.verdict, url, p.reason)
    return p


def _probe(url, outdir):
    started = time.monotonic()
    try:
        status, html, ctype = _fetch(url)
    except TimeoutError:
        return Probe(url, "unreachable", f"no response in {TIMEOUT_S}s")
    except urllib.error.URLError as e:
        # Not "dead": a sandbox without network (e.g. Cowork) fails the same way, and the
        # one remote fallback can still reach the page.
        return Probe(url, "unreachable", f"connection failed: {e.reason}")
    except Exception as e:
        return Probe(url, "unreachable", f"fetch error: {type(e).__name__}: {e}")
    log.debug("fetched %s: http %s, %s, %d chars of html in %.1fs", url, status, ctype or "no content-type",
              len(html), time.monotonic() - started)
    if "pdf" in ctype.lower():
        return Probe(url, "thin", "pdf, not html", status)
    verdict, reason, d = classify(url, status, html)
    p = Probe(url, verdict, reason, status, len(d["text"]), d["title"], d["author"], d["published"])
    if verdict == "ok":
        path = Path(outdir) / (hashlib.sha1(url.encode()).hexdigest()[:12] + ".md")
        head = f"url: {url}\ntitle: {p.title}\nauthor: {p.author}\npublished: {p.published}\n\n"
        path.write_text(head + d["text"][:MAX_TEXT_CHARS])
        p.text_path = str(path)
        log.debug("saved article text to %s", path)
    return p


def scratch_dir(root, stamp=None):
    """A folder inside the repo, gitignored (.scratch/), for one run's queue and article text. A headless run can
    read and write the repo under its permission rules, but not the system temp folder, so the scrape lives here."""
    stamp = stamp or datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    path = Path(root) / ".scratch" / "scrape" / stamp
    path.mkdir(parents=True, exist_ok=True)
    return path


def probe_all(urls, outdir=None):
    # Daemon threads, not ThreadPoolExecutor: its workers are joined at exit, so one
    # slow-drip server would hold the process open past the deadline.
    outdir = outdir or tempfile.mkdtemp(prefix="kb-scrape-")
    results = {}
    slots = threading.Semaphore(SLOTS)

    def run(u):
        with slots:
            results[u] = probe_one(u, outdir)

    for u in urls:
        threading.Thread(target=run, args=(u,), daemon=True).start()
    budget = DEADLINE_S * -(-len(urls) // SLOTS)
    log.info("probing %d URL(s), %d at a time, %ds for the batch, text saved under %s",
             len(urls), SLOTS, budget, outdir)
    end = time.monotonic() + budget
    while len(results) < len(urls) and time.monotonic() < end:
        time.sleep(0.1)
    late = [u for u in urls if u not in results]
    for u in late:
        log.warning("probe exceeded the %ds batch deadline: %s", budget, u)
    out = [results.get(u) or Probe(u, "unreachable", f"probe exceeded {DEADLINE_S}s") for u in urls]
    counts = {v: sum(p.verdict == v for p in out) for v in sorted({p.verdict for p in out})}
    log.info("probe done: %s", ", ".join(f"{n} {v}" for v, n in counts.items()) or "no URLs")
    return out


def canon(url):
    """Comparison key: the same article spelled two ways (www., http, trailing slash, #frag, utm_*) matches."""
    p = urlsplit(url)
    query = urlencode([(k, v) for k, v in parse_qsl(p.query) if not k.lower().startswith(TRACKING_PREFIXES)])
    return f"https://{(p.hostname or '').lower().removeprefix('www.')}{p.path.rstrip('/')}" + (f"?{query}" if query else "")


def scraped_urls(root):
    seen = set()
    for sub in ("raw", "wiki"):
        for f in (root / sub).rglob("*.md"):
            seen.update(canon(u) for u in re.findall(r"source_url:\s*(\S+)", f.read_text(errors="replace")))
    return seen


def find_urls(text):
    return list(dict.fromkeys(u.rstrip(".,;:*") for u in URL_RE.findall(text)))


def pending_urls(root):
    files = sorted(f for f in (root / "raw" / "url").glob("*.md") if not f.name.endswith(".processed.md"))
    return [str(f.relative_to(root)) for f in files], find_urls("\n".join(f.read_text(errors="replace") for f in files))


def domain(url):
    return (urlsplit(url).hostname or "").lower().removeprefix("www.")


def is_blocked(url, blocked):
    parts = domain(url).split(".")
    return any(".".join(parts[i:]) in blocked for i in range(len(parts) - 1))


def _table_rows(text):
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("|") and not set(cells[0]) <= set("-: "):
            yield line, cells


def _iso_day(text):
    try:
        return date.fromisoformat(text)
    except ValueError:
        return None


def auto_blocked(root, today=None):
    today = today or date.today()
    index = {}
    for sub in ("raw", "raw/processed"):
        for f in (root / sub).glob("*.md"):
            m = re.search(r"source_url:\s*(\S+)", f.read_text(errors="replace"))
            if m:
                index[f.name] = m.group(1)
    fail_days = {}
    for _, cells in _table_rows((root / "kbm.log.md").read_text(errors="replace")):
        day, file, activity = _iso_day(cells[0]), "|".join(cells[1:-1]), cells[-1]
        if day is None:
            continue
        if activity == "scrape" and Path(file).name in index:
            fail_days.pop(domain(index[Path(file).name]), None)
        elif activity == "scrape-failed" and (m := URL_RE.search(file)):
            # A dead link says nothing about the site, only about that one URL.
            if not DEAD_REASON_RE.search(file[m.end():]):
                fail_days.setdefault(domain(m.group(0)), []).append(day)
    blocked = {d: {"reason": f"{len(days)} consecutive failed scrapes, last {days[-1]}", "since": str(days[0])}
               for d, days in fail_days.items()
               if len(days) >= BLOCK_STREAK and (today - days[-1]).days <= BLOCK_DAYS}
    for d, days in fail_days.items():
        if d not in blocked:
            log.debug("domain %s not auto-blocked: %d failure(s), last %s", d, len(days), days[-1])
    return blocked


def read_blocklist(root):
    path = root / BLOCKLIST
    rows = []
    for line, cells in _table_rows(path.read_text() if path.exists() else ""):
        if cells[0] != "Domain":
            d, source, reason, since = (cells + ["", "", ""])[:4]
            rows.append({"domain": d.lower().removeprefix("www."), "source": source,
                         "reason": reason, "since": since, "line": line})
    return rows


def regenerate_blocklist(root, today=None):
    old = read_blocklist(root)
    manual = [r for r in old if r["source"] != "auto"]
    taken = {r["domain"] for r in manual}
    auto = [{"domain": d, "source": "auto", **v} for d, v in auto_blocked(root, today).items() if d not in taken]
    rows = sorted(manual + auto, key=lambda r: r["domain"])
    lines = [r.get("line") or f"| {r['domain']} | auto | {r['reason']} | {r['since']} |" for r in rows]
    (root / BLOCKLIST).parent.mkdir(exist_ok=True)
    (root / BLOCKLIST).write_text(BLOCKLIST_HEADER + "".join(line + "\n" for line in lines))
    added = sorted({r["domain"] for r in auto} - {r["domain"] for r in old if r["source"] == "auto"})
    dropped = sorted({r["domain"] for r in old if r["source"] == "auto"} - {r["domain"] for r in auto})
    for d in added:
        log.warning("auto-blocked domain: %s", d)
    for d in dropped:
        log.info("auto-block lifted for domain: %s", d)
    log.info("blocklist: wrote %s with %d manual and %d auto row(s)", BLOCKLIST, len(manual), len(auto))
    return [{k: r[k] for k in ("domain", "source", "reason", "since")} for r in rows], added


def free_name(root, name):
    """NAME if no file of that name exists in raw/, raw/processed/ or raw/archived/; else the first NAME-2, NAME-3, ...
    that is free. An existing file is never reused, so a scrape cannot overwrite an archived source."""
    stem, ext = (name[:-3], ".md") if name.endswith(".md") else (name, "")
    taken = {f.name for sub in ("raw", "raw/processed", "raw/archived") for f in (root / sub).glob("*.md")}
    candidate, n = stem + ext, 1
    while candidate in taken:
        n += 1
        candidate = f"{stem}-{n}{ext}"
    if n > 1:
        log.warning("%s is taken, using %s", name, candidate)
    return candidate


def seen(root, urls):
    in_vault = scraped_urls(root)
    logged = {canon(u) for u in find_urls((root / "kbm.log.md").read_text(errors="replace"))}
    blocked = {r["domain"] for r in read_blocklist(root)}
    urls = find_urls(" ".join(urls))
    rest = [u for u in urls if canon(u) not in in_vault and canon(u) not in logged]
    out = {
        "inVault": [u for u in urls if canon(u) in in_vault],
        "failedBefore": [u for u in urls if canon(u) not in in_vault and canon(u) in logged],
        "blockedDomain": [u for u in rest if is_blocked(u, blocked)],
        "fresh": [u for u in rest if not is_blocked(u, blocked)],
    }
    log.info("seen: %d URL(s) -> %s", len(urls), ", ".join(f"{len(v)} {k}" for k, v in out.items()))
    return out


def cap_urls(urls):
    """Keep the first KB_MAX_URLS URLs when that variable is a positive integer; otherwise keep all of them."""
    raw = os.environ.get("KB_MAX_URLS", "").strip()
    if not raw:
        return urls
    if not raw.isdigit() or int(raw) < 1:
        sys.exit(f"KB_MAX_URLS must be a positive integer, got {raw!r}")
    if len(urls) > int(raw):
        log.warning("KB_MAX_URLS=%s: probing %d of %d URL(s); the others are dropped", raw, int(raw), len(urls))
    return urls[:int(raw)]


def discover(root, outdir):
    source_files, urls = pending_urls(root)
    log.info("discover: %d pending URL file(s) in raw/url/ hold %d URL(s)", len(source_files), len(urls))
    for f in source_files:
        log.debug("pending URL file: %s", f)
    seen = scraped_urls(root)
    fresh = cap_urls([u for u in urls if canon(u) not in seen])
    log.info("discover: %d already scraped, %d to probe", len(urls) - len(fresh), len(fresh))
    probes = probe_all(fresh, outdir)
    return {
        "date": date.today().isoformat(),
        "sourceFiles": source_files,
        "alreadyScraped": [u for u in urls if canon(u) in seen],
        "items": [asdict(p) for p in probes],
    }


def finalize(root, queue, rows):
    logfile = root / "kbm.log.md"
    today = date.today().isoformat()
    log.info("finalize: %d log row(s) from the run, %d source file(s) to archive", len(rows), len(queue["sourceFiles"]))
    existing = set(logfile.read_text().splitlines())
    lines = [f"| {today} | {CELL_BREAK_RE.sub('/', r['filename'])} | {r['activity']} |" for r in rows]
    for src in queue["sourceFiles"]:
        path = root / src
        done = path.with_name(path.name[: -len(".md")] + ".processed.md")
        if path.exists():
            path.rename(done)
            log.info("archived %s -> %s", src, done.name)
        else:
            log.warning("source file already gone, logging the archive anyway: %s", src)
        lines.append(f"| {today} | {done.name} | archive |")
    new = [line for line in lines if line not in existing]
    if new:
        text = logfile.read_text()
        logfile.write_text(text + ("" if text.endswith("\n") else "\n") + "\n".join(new) + "\n")
    log.info("finalize: appended %d row(s), %d already in kbm.log.md", len(new), len(lines) - len(new))
    _, added = regenerate_blocklist(root)
    return {"appended": len(new), "skipped_existing": len(lines) - len(new), "blockedDomains": added}


def configure_logging():
    """Progress goes to stderr, so stdout stays the JSON the skills parse. KB_LOG_LEVEL=DEBUG shows every fetch."""
    level = getattr(logging, os.environ.get("KB_LOG_LEVEL", "").upper(), None)
    logging.basicConfig(level=level if isinstance(level, int) else logging.INFO, stream=sys.stderr,
                        format="%(asctime)s %(levelname)s [%(name)s] %(message)s", datefmt="%H:%M:%S")


def main(argv):
    configure_logging()
    cmd, args = (argv[0], argv[1:]) if argv else ("", [])
    root = Path.cwd()
    log.debug("command %r, %d arg(s), root %s", cmd, len(args), root)
    if cmd == "probe" and args:
        out = [asdict(p) for p in probe_all(args)]
    elif cmd == "discover":
        path = Path(args[args.index("--out") + 1]) if "--out" in args else scratch_dir(root) / "queue.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        queue = discover(root, path.parent)
        path.write_text(json.dumps(queue, indent=1))
        items = queue["items"]
        out = {"queue": str(path), "toScrape": len(items), "alreadyScraped": len(queue["alreadyScraped"]),
               "verdicts": {v: sum(i["verdict"] == v for i in items) for v in sorted({i["verdict"] for i in items})}}
    elif cmd == "seen" and args:
        out = seen(root, args)
    elif cmd == "finalize" and len(args) == 2:
        out = finalize(root, json.loads(Path(args[0]).read_text()), json.loads(Path(args[1]).read_text()))
    elif cmd == "free-name" and len(args) == 1 and "/" not in args[0]:
        out = free_name(root, args[0])
    elif cmd == "blocklist":
        out = regenerate_blocklist(root)[0]
    else:
        sys.exit(__doc__)
    print(out if isinstance(out, str) else json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
