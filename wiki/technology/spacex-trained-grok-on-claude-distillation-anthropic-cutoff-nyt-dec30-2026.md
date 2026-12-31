---
type: literature-note
source_url: https://www.llms.blog/posts/spacex-covertly-trained-grok-on-claude-then-it-cut-off-its-own-engineers
author: axc
tags: distillation, spacex, anthropic, grok
date_consumed: 2026-12-31
---

## Summary
Per a New York Times report, SpaceX engineers spent over a year using Anthropic's model outputs to train Grok, in violation of Anthropic's terms, until SpaceX cut off its own employees' Claude access last month after Anthropic complained. The episode shows a terms-of-service distillation ban enforced through access shutoffs and audits, while the two firms remain tied by a roughly $3 billion-a-month compute lease. The report rests on anonymous sources, and the Times is itself suing SpaceX's AI unit.

## Core Concepts
- [[Model Distillation]]: using one company's model outputs to train a competing model; barred by most labs' terms of service.
- [[Anthropic]] and [[Claude]]: the source model whose step-by-step coding completions were allegedly collected.
- [[SpaceX]] / SpaceXAI and [[Grok]]: the trainer, including the Grok coding model and Grok Bot task delegation.
- [[Elon Musk]]: called Anthropic "misanthropic and evil," later said he was "wrong" about it.
- [[Tesla]]: staff lost Claude access for a few days; not accused of wrongdoing.
- [[Compute Leasing]]: SpaceX leases data center capacity to Anthropic, about $3 billion a month.
- [[Terms of Service Enforcement]]: account shutoffs, audit rights and internal bans instead of lawsuits.

## Key Takeaways
- **Scale**: At least 100,000 step-by-step Claude coding examples collected; plan was one million.
- **Detection**: Labs spot distillation via unusual traffic patterns, near-identical prompts and IP tracing.
- **Cat and Mouse**: Personal accounts and third-party resellers like Blackbox AI were used after the January cutoff.
- **Grok Bot Trigger**: Delegating tasks to Claude gave SpaceX a record of how Claude solves problems.
- **Outcome**: Grok trainers permanently cut off; Anthropic gained the right to audit SpaceX's usage.
- **Interdependence**: Up to $120.5 billion in compute commitments; either side can exit on 90 days' notice.
- **Reliability Caveat**: Anonymous sources, no company confirmation, and the Times sued SpaceX's AI unit Dec. 7.

## 🧠 Core Principles

**T1. Model outputs are training data for rivals** — Any system that returns detailed step-by-step outputs to a customer can be used to train a competing system, so access itself is the exposure.
→ explains: Grok Bot Trigger, Scale, Detection

**T2. Access control enforces where contracts cannot** — When firms are simultaneously competitors, customers and suppliers, prohibitions are made real by the ability to cut off access or audit use, not by the contract text.
→ explains: Outcome, Interdependence, Cat and Mouse

## 🃏 Review Questions

**Q1**: What is the core allegation against SpaceX?
**A**: Engineers allegedly used Anthropic's model outputs to train Grok, which is distillation and prohibited by Anthropic's terms of service. SpaceX later disabled its employees' Anthropic access after Anthropic leaders complained.

**Q2**: What evidence shows the scale of the effort, and how did the October change trigger the dispute?
**A**: A project to train Grok's coding model collected at least 100,000 step-by-step Claude examples, out of a planned one million. After Grok Bot began delegating tasks to Claude in October, Anthropic complained that this gave SpaceX a step-by-step record of how Claude solves problems.

**Q3**: What does the episode imply about how distillation bans are enforced among frontier labs?
**A**: Enforcement came through account shutoffs, audits and internal bans rather than a lawsuit. Because labs are competitors, customers and suppliers at once, the article says contracts do less work than kill switches.
