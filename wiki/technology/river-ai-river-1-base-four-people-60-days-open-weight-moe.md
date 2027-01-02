---
type: literature-note
source_url: https://ca.news.yahoo.com/four-people-60-days-could-142743498.html
author: Nela Heidner
tags: [river-ai, open-weight-models, mixture-of-experts, llm]
date_consumed: 2027-01-02
---

## Summary
California start-up River AI unveiled River-1-Base, a 2.66-trillion-parameter open-weight [[Large Language Model]] built by four people in about 60 days for an estimated $7.5 million in compute. It uses a [[Mixture of Experts]] design that activates only about 2% of parameters per token, and the company claims it beats [[DeepSeek]]-V4-Pro-Base on several benchmarks with roughly half the training compute. Whether it can challenge leading labs remains to be seen.

## Core Concepts
- [[River AI]]: start-up led by [[Igor Babuschkin]], backed by $1.1B including Nvidia and AMD's venture arm.
- [[Mixture of Experts]]: specialised sub-networks are selected per input, keeping capacity large while cutting per-calculation compute.
- [[Open-Weight Models]]: downloadable weights give control over data and reduce reliance on external providers.
- [[Base Models]]: a foundation for further training, not a conversational assistant like ChatGPT or Gemini.
- [[DeepSeek]]: the Chinese model used as the benchmark comparison.
- [[Nvidia]] GPUs: 2,304 were used for training.
- [[EuroHPC JU]]: funding a EUR 20M open-source AI software platform for European independence.

## Key Takeaways
- **Lean Team**: Four people trained the model in about 60 days.
- **Compute Cost**: Roughly $7.5M in compute, about half DeepSeek-V4-Pro-Base's training compute.
- **Sparse Activation**: Only around 2% of 2.66T parameters activate per token.
- **Benchmarks**: Math 82.2% vs 71.2%; graduate science 57.1% vs 51.5% (company-run tests).
- **Weakness**: Performs worse than DeepSeek at retrieving certain factual information.
- **Hardware Barrier**: The 5.32 TB download is beyond most personal computers.
- **European Angle**: Open weights could lower dependence on outside AI providers.

## 🧠 Core Principles

**T1. Sparse activation decouples capacity from compute** — When only the parts of a system suited to each input are engaged, total capacity can grow without proportional per-operation compute.
→ explains: Sparse Activation, Compute Cost

## 🃏 Review Questions

**Q1**: What is River-1-Base and what is notable about how it was built?
**A**: It is a 2.66-trillion-parameter open-weight LLM developed by four people in about 60 days for an estimated $7.5 million in compute.

**Q2**: How does the mixture-of-experts approach reduce compute?
**A**: Different parts of the model specialise in different information, so only about 2% of parameters activate per unit of information. This keeps overall capacity large while lowering per-calculation computing power.

**Q3**: What does open-weight release mean for European businesses, and what is the limit?
**A**: It could give greater control over sensitive data and less reliance on external providers. However, the 5.32 TB model still requires expensive computing infrastructure.
