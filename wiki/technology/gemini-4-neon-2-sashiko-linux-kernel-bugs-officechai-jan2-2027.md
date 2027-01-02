---
type: literature-note
source_url: https://officechai.com/ai/unreleased-gemini-4-neon-2-is-already-being-used-to-find-linux-kernel-bugs
author: Unknown
tags: [gemini, google, linux-kernel, formal-verification]
date_consumed: 2027-01-02
---

## Summary
Google's unreleased Gemini 4 Neon 2 already appears in a Sashiko design document, where `gemini-4-neon-2-high` workers paired with a TLA+ model checker found kernel concurrency bugs in a blind 14-commit pilot. The article uses this first look, plus Neon's strong launch, to argue Neon 2 could let Google retake the lead as Claude Opus 5.6 and GPT-6.3 Astra face pricing and reception problems.

## Core Concepts
- **[[Gemini 4 Neon 2]]**: unconfirmed [[Google]] model spotted as a new Vertex AI model ID and a "Neon 2 Early Access" label in the Gemini app; likely a new checkpoint of [[Gemini 4 Neon]].
- **[[Sashiko]]**: open-source AI tool that reviews [[Linux Kernel]] patches; its design document describes the pilot.
- **[[TLA+]] model checking**: the model writes small formal models of the code, and the checker searches every thread ordering to confirm suspected [[Concurrency Bugs]].
- **Frontier rivals**: [[Claude Opus 5.6]] (Artificial Analysis Intelligence Index 65), [[Claude Fable 5.2]] (62), and [[GPT-6.3 Astra]] (61).
- **Neon's market position**: $3 / $15 per million input/output tokens, top coding model by spend on [[OpenRouter]], Google passing [[OpenAI]] on dollar spend.
- **Release cadence**: Argon, Carbon, Hydrogen and Neon shipped within about 50 days; Cobalt, Krypton and Gluon are spotted in Google's code.

## Key Takeaways
- **Pilot Results**: Caught four of ten previously missed bugs, with no false alarms on clean code.
- **Live Deadlock**: Found a three-actor deadlock in an Intel audio driver, still unfixed in mainline.
- **Caveat**: Authors haven't tested how much credit goes to the model versus the checker.
- **Model Suspects First**: In every case the model suspected the bug before the checker confirmed it.
- **Neon Launch**: Released November 18; ahead of Opus 5.5 and GPT-6.2 Sol on 16 of 19 Google-published results.
- **Leadership Lost**: Opus 5.6 (December 21) now tops the Artificial Analysis index at 65.
- **Rivals' Weak Spots**: Opus 5.6 drew mixed reviews and ended automatic zero data retention; GPT-6.3 Astra costs $8 / $40.
- **Opening for Google**: Neon 2 matching rivals at Neon's pricing could win developers paying for coding and agents.
- **Unconfirmed**: Google has not confirmed Neon 2 or published benchmarks.

## 🧠 Core Principles

**T1. Interleaving bugs need exhaustive search** — Concurrency bugs appear only under particular orderings of threads, so finding them reliably means enumerating the possible orderings, not sampling a few. An AI proposing the suspect and a formal checker verifying it combines fast hypothesis generation with exhaustive confirmation.
→ explains: Pilot Results, Model Suspects First, Live Deadlock

**T2. Near-frontier quality at a lower price wins adoption** — When quality is close, the cheaper option takes volume, and rivals that raise price or add restrictions open a gap for it. Neon's rise and the opening for Neon 2 both follow from this.
→ explains: Neon Launch, Rivals' Weak Spots, Opening for Google

## 🃏 Review Questions

**Q1**: What does the Sashiko pilot show about Gemini 4 Neon 2?
**A**: Paired with a formal model checker, `gemini-4-neon-2-high` workers caught four of ten previously missed kernel bugs with no false alarms, and found an unfixed deadlock in an Intel audio driver. The authors say it is not yet clear how much comes from the model versus the checker.

**Q2**: How does the pilot find concurrency bugs?
**A**: The model writes small formal models of the code and uses the TLA+ model checker to search every possible thread ordering. In every case the model suspected the bug before the checker confirmed it.

**Q3**: Why might Neon 2 let Google retake the lead?
**A**: Opus 5.6 and GPT-6.3 Astra have passed Neon but face mixed reception, data-retention limits, or much higher prices ($8 / $40 for Astra). If Neon 2 closes the quality gap at Neon's $3 / $15 pricing, it could win developers paying for coding and agent work.
