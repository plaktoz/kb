---
type: literature-note
source_url: https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip
author: Amazon Staff
tags: [trainium, ai-chips, inference, aws]
date_consumed: 2026-12-04
---

## Summary
Amazon introduced Trainium3SR, which pairs Trainium3 (prefill) with a new SRAM-based chip (decode) to speed up token generation, alongside six Graviton5 instances and Nitro v7. Its custom-silicon business passed a $25 billion annual revenue run rate, and Trainium4 is on track to exceed its goals for a 2H 2027 launch. Amazon frames the gains as the result of designing chips together with the data centers, networking, and software.

## Core Concepts
- **[[Trainium3SR]]**: a Trainium3 plus SRAM-chip inference system with one network and one [[Neuron SDK]]; limited preview today.
- **[[Prefill and Decode]]**: prefill is compute-intensive; decode generates one token at a time and is memory-bandwidth bound.
- **[[SRAM]] vs [[High-Bandwidth Memory]]**: on-chip SRAM largely removes the data-movement bottleneck that limits even the fastest HBM.
- **[[Amazon Ergo]]**: agentic coding model reaching up to 2,200 output tokens per second on Trainium3 plus Trainium3SR.
- **[[Trainium4]]**: now targeting 10x compute, 5x memory bandwidth, 2x memory capacity versus Trainium3; adds CPTC quantization.
- **[[Graviton5]] and [[Nitro System]]**: general-purpose CPU instances and the offload and security layer, with Nitro v7 at 1.6 Tbps per card.
- **[[Amazon Bedrock]]**: Trainium powers the majority of its traffic; [[Anthropic]] runs Claude on over 1 million Trainium2 chips.

## Key Takeaways
- **Business Scale**: Custom silicon exceeded a $25B run rate, growing triple digits year over year.
- **Decode Bottleneck**: Token generation speed depends on moving model weights from memory, not raw compute.
- **Ergo Speed**: Up to 2,200 tokens/sec, nearly 5x its Trainium3-only speed of 400+.
- **Trainium4 Targets**: 10x compute, 5x memory bandwidth, 2x capacity; available second half of 2027.
- **CPTC Quantization**: Cuts KV cache 3.5x while preserving model quality.
- **Agent-Designed Chips**: Agents finished months of engineering in about a week, yielding a circuit nearly 30% more efficient.
- **Customer Results**: Odyssey saw 3.5x price-performance; Supabase saw 38% better on Graviton.
- **Graviton Reach**: 180,000+ customers; C9gn offers up to 600 Gbps networking.
- **Manufacturing Pace**: 50,000+ racks per week; an AI chip installed about every 14 seconds.

## 🧠 Core Principles

**T1. Throughput is set by the binding constraint** — A workload's speed is limited by its slowest resource, so adding capacity elsewhere does not help; here decode is limited by memory bandwidth, not compute. · *model:* [[Theory of Constraints]]
→ explains: Decode Bottleneck, Ergo Speed

**T2. Designing the whole stack together unlocks optimizations unavailable to parts** — Integrating chips, network, SDK, and data centers lets one party tune across layer boundaries. · *model:* [[Vertical Integration]]
→ explains: Ergo Speed, Manufacturing Pace

## 🃏 Review Questions

**Q1**: What is Trainium3SR and what problem does it address?
**A**: It pairs Trainium3, which handles prefill, with an SRAM-based chip that handles decode. It targets decode's memory-bandwidth bottleneck to make inference faster and more power efficient.

**Q2**: What evidence shows the speed gain on Ergo?
**A**: Ergo runs at more than 400 output tokens per second on Trainium3 alone and up to 2,200 with Trainium3SR, nearly 5x, versus under half the Trainium3 speed for comparable models.

**Q3**: How does CPTC help customers serve more users?
**A**: Trainium4's CPTC quantization cut the KV cache 3.5x in Amazon's tests while preserving model quality, so more users can be served on the same hardware at lower cost per inference.
