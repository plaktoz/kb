---
type: literature-note
source_url: https://the-decoder.com/four-people-a-few-weeks-and-under-8-million-in-hardware-river-1-marks-river-ais-first-push-for-more-efficient-ai-training/
author: Matthias Bastian
tags: [river-ai, open-weight-models, ai-training-efficiency, llm]
date_consumed: 2027-01-02
---

## Summary
River AI released River-1-Base, an open-weight [[Large Language Model]] with 2.66 trillion parameters (52.8 billion active) and a million-token context window, trained by four people on under $8 million of hardware. CEO [[Igor Babuschkin]] argues that fast, cheap training is the route to competing with proprietary models. The company says the model beat every other open model it tested on unseen code.

## Core Concepts
- [[River AI]]: US startup focused on more efficient open-source AI; raised about $1.1 billion in August 2026.
- [[Igor Babuschkin]]: CEO, xAI co-founder, former OpenAI and Google DeepMind researcher.
- [[Open-Weight Models]]: weights published on Hugging Face for anyone to download.
- [[Mixture of Experts]]: 52.8B of 2.66T parameters active per token.
- [[Bits per Byte]]: loss metric; lower means predictions match the actual text more closely.
- [[Nvidia]] GB300: 2,304 chips used, with the training software rewritten in Rust.
- [[Post-Training]]: River is now post-training the base model.

## Key Takeaways
- **Small Team**: Four people trained the model from scratch, about 60 days after project start.
- **Low Hardware Cost**: Trained in a few weeks on hardware costing under $8 million.
- **Rust Rewrite**: Training software rewritten in Rust for 2,304 GB300 chips.
- **Benchmark Claim**: Lowest bits-per-byte loss on previously unseen code among open models tested.
- **Long Context**: A million-token context window.
- **Open Models Bet**: Babuschkin expects open models to win 99% of daily use cases.
- **Next Step**: Post-training now; a larger-compute training run is starting.

## 🃏 Review Questions

**Q1**: What is River-1-Base and who built it?
**A**: It is an open-weight language model with 2.66 trillion parameters, 52.8 billion of them active, and a million-token context window. Four people trained it from scratch at River AI.

**Q2**: What evidence does River AI offer that the model is strong, and what does it cost?
**A**: It recorded the lowest bits-per-byte loss on previously unseen code among the open models it tested. It was trained in a few weeks on hardware costing under $8 million, with training software rewritten in Rust for 2,304 Nvidia GB300 chips.

**Q3**: Why does Babuschkin think fast, cheap training matters?
**A**: He sees it as key to competing with proprietary models and believes open models will win 99% of daily use cases over the next few years. River is post-training the base model and starting a run with substantially more compute.
