---
type: literature-note
source_url: https://www.wired.com/story/amazon-says-its-open-weight-ergo-ai-model-is-the-most-capable-to-date
author: Will Knight
tags: [open-weight-models, amazon, agentic-coding, custom-silicon]
date_consumed: 2026-12-02
---

## Summary
Amazon released Ergo, a 1.1-trillion-parameter open-weight model it claims is the most capable on day one, ranking first or second among open-weight models behind Moonshot AI's Kimi. It targets agentic coding, is cheaper and faster than Kimi K3.1 Pro and Claude Opus 5.5 on a public coding benchmark, and runs on Amazon's own silicon. Amazon pitches it as a US alternative to Chinese open models and a way to reduce customer lock-in.

## Core Concepts
- [[Ergo]]: [[Amazon]]'s open-weight model, [[Mixture of Experts]] architecture activating 55B of 1.1T parameters.
- [[Open-Weight Models]]: downloadable, runnable on different hardware, easier to fine-tune; dominated by Chinese labs ([[DeepSeek]], [[Alibaba]], [[Moonshot AI]], Z.ai).
- [[Peter DeSantis]]: Amazon executive leading AI efforts.
- [[Trainium3SR]]: pairs a Trainium 3 chip with a second output-generation chip; Ergo hits 2,200 output tokens/sec (about 5.5x standard).
- [[Agentic Coding]]: multi-step coding and agent tasks Ergo is designed for.
- [[Platform Lock-In]]: customer worry about dependence on a frontier model provider.
- [[Nvidia]]: US open-weight champion ($26B committed, nearly $13B for [[Hugging Face]]) and incumbent chip leader Ergo's silicon may challenge.
- [[Model Distillation]]: DeSantis says Ergo was not distilled from other models.

## Key Takeaways
- **Benchmarks**: Top or second-best open-weight model, after Kimi, on Amazon's published scores.
- **Cost and Speed**: 10% cheaper than Kimi K3.1 Pro; a tenth the cost of Claude Opus 5.5.
- **Throughput**: 1.5x faster than Kimi and 3.5x faster than Opus on one benchmark.
- **Geopolitics**: Launches as US considers curbing access to Chinese models.
- **Lock-In Concern**: Customers fear providers using their data to compete with them.
- **Safety**: Amazon says Ergo automatically blocks malicious use, including offensive cyber tasks.
- **Still Behind**: Ergo lags the best closed Anthropic and OpenAI models.

## 🧠 Core Principles

**T1. Single-provider dependence erodes customer control** — The more a customer's operations and data are tied to one supplier, the less control they retain, including the risk the supplier competes with them. · *model:* [[Platform Lock-In]]
→ explains: Lock-In Concern, Cost and Speed

## 🃏 Review Questions

**Q1**: What is Amazon's claim about Ergo?
**A**: Amazon says Ergo is the most capable open-weight model on day one, ranking top or second among open-weight models and rivaling Chinese competitors. It still trails the best closed models from Anthropic and OpenAI.

**Q2**: What technical and cost details support Ergo's positioning?
**A**: It has 1.1T parameters but activates only 55B via mixture-of-experts. It is 10% cheaper than Kimi K3.1 Pro and a tenth the cost of Claude Opus 5.5 on one coding benchmark, and hits 2,200 tokens/sec on Trainium3SR.

**Q3**: Why might enterprises care about an open-weight US model?
**A**: Customers want lower AI costs and more control, and worry about lock-in and providers using their data to compete. A US open-weight model also sidesteps risk from Chinese models and could loosen Nvidia's grip.
