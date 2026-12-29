---
type: literature-note
source_url: https://www.ibtimes.com.au/microsoft-ai-agents-windows-11-photos-gallery-1882044
author: George Anton
tags: [ai-coding-agents, microsoft, windows-photos, agentic-engineering]
date_consumed: 2026-12-29
---

## Summary
Microsoft disclosed that AI coding agents wrote most of the front end of the Windows 11 Photos Gallery, with 1,021 commits in the first five weeks of the prototype. Early quality problems (agents reintroducing fixed bugs) were handled with a knowledge base, about 30 reusable skills, ownership rules and parallel reviewer agents, with humans keeping final approval.

## Core Concepts
- [[Microsoft]] [[Windows 11]] Photos Gallery rebuilt from a March hackathon; data platform kept, UI layer rewritten.
- [[AI Coding Agents]]: started in [[Claude Code]], later moved to [[GitHub Copilot]] with [[Anthropic]] and [[OpenAI]] models.
- [[Agent Skills]]: roughly 30 reusable instruction sets to launch the app, take screenshots and read telemetry.
- [[Multi-Agent Code Review]]: six specialist reviewer agents run in parallel before each pull request.
- [[WebGL]] in [[WebView2]]: constant page size regardless of library size, avoiding garbage-collection pauses.
- [[Vibe Coding]] and [[Jeff Teper]]'s public summary of the effort.

## Key Takeaways
- **Speed**: 1,021 commits in five weeks, written primarily by AI agents.
- **Timeline Caveat**: Full path to default rollout took about eight months.
- **Performance First**: "Performance Is the Prime Directive" outranked every other agent rule.
- **Memory Gap**: Fresh agent sessions reintroduced already-fixed bugs.
- **Fix Pattern**: Team added documentation and automated checks, not longer instructions.
- **Human Gate**: Engineers retain final approval; six reviewer agents run first.
- **Open Question**: No share of agent-written code disclosed; scaling to sensitive components unaddressed.

## 🧠 Core Principles

**T1. Stateless workers need externalized memory** — If each worker session starts without memory of prior work, knowledge must live in durable documents and automated checks, or past errors recur. ("What the agent cannot see does not exist.")
→ explains: Memory Gap, Fix Pattern

**T2. Generation speed shifts the bottleneck to verification** — As code is produced faster, conflicting changes and regressions accumulate, so review capacity and ownership become the limiting factors. · *model:* [[Theory of Constraints]]
→ explains: Speed, Human Gate, Fix Pattern

## 🃏 Review Questions

**Q1**: What did Microsoft disclose about the Windows 11 Photos Gallery?
**A**: Its front end was written primarily by AI agents after a March hackathon, with the prototype reaching 1,021 commits in five weeks. Humans still approve every change.

**Q2**: Why did early builds have quality problems and how were they fixed?
**A**: Each agent session lacked memory of prior changes, so fixed bugs returned and conflicts piled up. The team built a knowledge base, about 30 skills, clearer ownership and automated checks.

**Q3**: What does the episode imply for teams adopting coding agents?
**A**: Fast generation requires extra process, such as documenting what future agents need, automated checks and parallel reviewer agents, to keep software reliable.
