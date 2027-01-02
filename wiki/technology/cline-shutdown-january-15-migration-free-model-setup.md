---
type: literature-note
source_url: https://terminalfactor.com/replit-cline-shutdown-migration-guide
author: Unknown
tags: [cline, coding-agents, migration, open-source-maintenance]
date_consumed: 2027-01-02
---

## Summary
Cline accounts, credits, ClinePass and Desktop connectors end on January 15, 2027, after Replit's acquisition announced December 16. The open-source local client keeps working with another model provider, but the project is in maintenance mode with no security-fix guarantee. The article lays out a provider choice, a free-model setup and a migration check that compares real task outcomes.

## Core Concepts
- [[Cline]]: open-source local coding agent whose hosted accounts and credits are ending.
- [[Replit]]: acquirer, aiming to extend enterprise deployment capabilities, including on-premises use.
- [[OpenRouter]]: model gateway that Cline defaults to with a paid model. Free use needs `openrouter/free` or a model ID ending in `:free`.
- [[Bring Your Own API Key]]: the client connects to any supported provider, so the client and the model provider are separate services.
- [[Local Inference]]: running models through Ollama or LM Studio. The guidance is about 10 GB of memory for the smallest option and about 23 GB for the general-purpose one.
- [[Maintenance Mode]]: the project stopped active releases on December 16, with no guaranteed security fixes.
- [[Coding Agent Security]]: agents hold source code, credentials and command execution, so stale software carries more risk.

## Key Takeaways
- **Shutdown Date**: Cline accounts, credits, ClinePass and Desktop connectors end January 15, 2027.
- **Provider Swap**: Changing model provider does not transfer an existing Cline subscription.
- **Three Routes**: Use a paid gateway, a direct supported provider, or local inference.
- **Free Setup**: Explicitly pick `openrouter/free` or a `:free` model; the default is paid.
- **Free Limits**: Free pools and request limits change; long agent tasks may not finish free.
- **Maintenance Risk**: No supported release or security-fix guarantee since December 16.
- **Migration Check**: Test a harmless task in a disposable repo under restricted permissions.
- **Outcome Comparison**: Compare time, accepted edits, test results and human corrections before and after.

## 🧠 Core Principles

**T1. Available is not supported** — An open repository, a working client and a maintained service are three different things. Running software can still be unsafe once updates stop. · *model:* [[Technical Debt]]
→ explains: Maintenance Risk, Shutdown Date

**T2. Judge a migration by accepted work, not price per request** — A cheaper provider can cost more overall if it produces more rejected work. A successful hello-world request does not show a multi-step workflow still works. · *model:* [[Total Cost of Ownership]]
→ explains: Outcome Comparison, Migration Check

## 🃏 Review Questions

**Q1**: What is the article's core claim about Cline's shutdown?
**A**: Only Cline's hosted accounts and credits end on January 15, 2027. The local open-source client can keep working with another provider, though it is in maintenance mode.

**Q2**: How do you use Cline at no cost after the shutdown through OpenRouter?
**A**: Explicitly select `openrouter/free` or a model ID ending in `:free`, because Cline's default OpenRouter model is paid. Free pools and request limits can change.

**Q3**: How should a team decide whether a migration succeeded?
**A**: Run a harmless task in a disposable repo, then compare one representative task before and after on time, accepted edits, test results and human corrections. Also review maintenance and security risk before widening access.
