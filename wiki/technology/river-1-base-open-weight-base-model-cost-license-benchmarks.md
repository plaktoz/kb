---
type: literature-note
source_url: https://www.aiwizard.ai/news/river-1-base
author: aiwizard
tags: [open-weight-models, base-models, ai-training-cost, river-ai]
date_consumed: 2027-01-02
---

## Summary

River AI released River-1-Base on December 31, 2026, a 2.66-trillion-parameter [[Base Models|base model]] that anyone may download and businesses may use, under a license that requires derivative model names to include "River." The company says four people built it in about 60 days for roughly $7.5 million in chip time, and that it beats [[DeepSeek]]'s comparable base model in coding, math, and science on its own tests. The article stresses that it is raw material for developers rather than a chatbot, and that its recall of general knowledge trails DeepSeek's.

## Core Concepts

- [[River AI]]: Palo Alto start-up founded in April 2026 by three former [[xAI]] researchers; raised $1.1 billion, including from [[Nvidia]].
- [[Base Models]]: models that continue text but have not been taught to follow instructions or hold a conversation.
- [[Open-Weight Models]]: downloadable model weights; River's license restricts some uses.
- [[Training Compute Cost]]: the $7.5 million figure is about 1.38 million Nvidia chip-hours at $5.45 an hour, excluding salaries.
- [[Hardware Utilization]]: the share of peak chip performance a training run reaches; River reports 57%.
- [[DeepSeek]]: the benchmark comparison, with its own comparable base model.

## Key Takeaways

- **Low Cost Claim**: About $7.5M in chip time, excluding salaries, per River's estimate.
- **Fewer Tokens**: Trained on 15.42 trillion tokens, about half of DeepSeek's.
- **High Utilization**: Chips reached 57% of peak, more than double earlier open models' figures.
- **Base, Not Chat**: Not instruction-tuned; further training is needed before it works as an assistant.
- **License Naming Rule**: Derivative models must carry "River" in their name; some uses are banned.
- **Company Benchmarks**: Beats DeepSeek's base model in coding, math, and science, by River's tests.
- **Weak Recall**: Trails DeepSeek on SimpleQA and TriviaQA, and on non-English web recall.
- **Hardware Barrier**: Files total about 5.3 TB and are split across many data center chips.

## 🧠 Core Principles

**T1. Training cost follows the chip-hours a run consumes** — Those hours fall when a run needs fewer tokens or its chips run closer to peak performance.
→ explains: Low Cost Claim, Fewer Tokens, High Utilization

**T2. A base model only continues text; assistant behavior needs further training** — Pretraining produces text continuation, and instruction-following is a separate stage.
→ explains: Base, Not Chat

## 🃏 Review Questions

**Q1**: What is River-1-Base, and what makes its build notable?
**A**: It is a 2.66-trillion-parameter open-weight base model that River built in about 60 days for an estimated $7.5 million in chip time. The company credits this to fewer training tokens and better chip utilization.

**Q2**: What two factors does River give for the low training cost?
**A**: The model learned from 15.42 trillion tokens, about half of DeepSeek's usage. Its software also kept chips at 57% of peak performance, more than double earlier open models on similar machines.

**Q3**: What should a developer check before building on River-1-Base?
**A**: Read the license, since derivative names must include "River" and certain uses are banned. Wait for independent tests, because the benchmarks are River's own, and plan further training, since it is not a chat model.
