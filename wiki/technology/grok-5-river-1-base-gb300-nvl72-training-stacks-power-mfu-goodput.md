---
type: literature-note
source_url: https://www.supercomputing.news/ai/grok-5-river-1-base-gb300-nvl72-training-stacks
author: SCN Staff (The Squad)
tags: [gb300-nvl72, ai-training, mfu, grok-5]
date_consumed: 2027-01-02
---

## Summary
SpaceXSI (Grok 5) and River AI (River-1-Base) both built training software for NVIDIA's GB300 NVL72 rack, but they report utilization with different yardsticks: SpaceXSI gives rack power against a rating, while River gives MFU and goodput. The article compares the two stacks and their fault-handling and number-format choices, and notes that no announcement provides a conversion between the measures. Both companies report their own results, and River's Hugging Face listing does not independently verify its training performance.

## Core Concepts
- [[Grok 5]] and [[SpaceXSI]]: 1.8-trillion-parameter looped transformer trained on 220,000 GPUs in 11 days, on a new in-house C++ stack.
- [[River-1-Base]] and [[River AI]]: 2.66T-parameter open-weight [[Mixture of Experts]] model trained on 2,304 GB300s by a four-person team.
- [[GB300 NVL72]]: NVIDIA's liquid-cooled rack of 72 Blackwell Ultra GPUs and 36 Grace CPUs.
- [[Cork]] and [[RuCCL]]: River's Rust and CUDA training engine and collective library replacing [[NCCL]].
- [[Model FLOPs Utilization]] (MFU): observed throughput as a share of theoretical peak, as defined in Google's PaLM paper.
- [[Goodput]]: time spent making forward progress as a share of time resources are available.
- [[Elon Musk]]: argues for rack power as the yardstick and credits Starlink networking software.
- [[Low-Precision Training]]: NVFP4 and MXFP8 formats, with BF16 as the smallest unit in SpaceX's run.
- [[Fault Tolerance]]: straggler GPUs, link flaps, and in-memory checkpoint mirroring.

## Key Takeaways
- **Scale Gap**: Grok 5's 220,000 GPUs are about 95 times River's 2,304.
- **Rack Power**: Median rack ran at 86% of a 136 kW rating; next model 91%.
- **River MFU**: 57.3% BF16-equivalent at 16K context, versus 21-24% for Marin's Mochi.
- **Goodput**: River reports 97.7% steady-state median over rolling 24-hour windows.
- **NCCL Replacement**: RuCCL's cross-rack AllReduce is 1.30x faster with 1.92x lower latency.
- **Bottleneck**: Musk says NVLink and Ethernet throughput limit runs; compute is in excess.
- **Fast Recovery**: Reloading 22.3 TB from buddy-rack memory takes about 500 ms.
- **No Conversion**: Power share, MFU and goodput can't be converted into one another.

## 🧠 Core Principles

**T1. A metric is only comparable within its definition** — Utilization figures with different numerators and denominators (power, arithmetic, time) measure different things and can't be compared or converted without a shared definition. The article spells out what each measures and notes no conversion is provided.
→ explains: No Conversion, Rack Power, River MFU, Goodput

**T2. The binding constraint sets system throughput** — When communication links rather than compute limit a run, adding or optimizing compute doesn't help; the network and straggler handling determine the result. · *model:* [[Theory of Constraints]]
→ explains: Bottleneck, NCCL Replacement, Fast Recovery

## 🃏 Review Questions

**Q1**: What is the article's central comparison?
**A**: It compares the training software SpaceXSI and River built for the GB300 NVL72 rack. It stresses that their utilization numbers measure different things: rack power against a rating versus MFU and goodput.

**Q2**: How is River's MFU defined and what did it report?
**A**: MFU is observed throughput as a share of theoretical peak FLOPs, counting only operations that forward and backward passes require. River reports 57.3% BF16-equivalent MFU at 16K context, though it doesn't say whether attention computation is counted.

**Q3**: What should a reader do before comparing the two companies' efficiency claims?
**A**: Check which metric each uses and who reports it, since no announcement gives a conversion between power share, MFU and goodput. A median rack is also not a fleet average, and both sets of results are self-reported.
