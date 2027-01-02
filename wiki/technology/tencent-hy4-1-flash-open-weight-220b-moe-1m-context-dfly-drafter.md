---
type: literature-note
source_url: https://appdevelopermagazine.com/open-weight-hy4.1-flash
author: Trey Abbe
tags: [tencent, open-weights, mixture-of-experts, speculative-decoding]
date_consumed: 2027-01-02
---

## Summary

Tencent's Hunyuan team released Hy4.1 flash, an open-weight multimodal [[Mixture of Experts]] model with 220B total and 12B active parameters per token and a 1M-token context window. It adds a built-in [[Speculative Decoding]] drafter (DFly2.1) and an INT4 quantized release, with the team reporting gains in knowledge work, frontend development, and computer use. It needs server-class hardware (8 GPUs in the serving examples) and ships under a modified-Apache Tencent Hy License.

## Core Concepts

- [[Tencent Hunyuan]] Hy4.1 flash: the "most cost-effective Hy model to date", released as an instruct model plus Hy4.1 flash-INT4 on Hugging Face, ModelScope, and AtomGit.
- [[Open-Weight Models]]: released under the Tencent Hy License, derived from Apache 2.0 with extra commercial terms for large Model-as-a-Service businesses.
- [[Mixture of Experts]] with LatentMoE: routed experts work in a lower-dimensional latent space; each token activates 16 of 512 routed experts plus one shared expert.
- [[Sparse Attention]]: hybrid of IndexPool sparse attention and sliding-window attention at a 1:3 ratio (12 sparse layers, 30 sliding-window layers).
- [[Engram N-gram Embedding]]: learned bigram and trigram representations retrieved by multi-head hash lookups; 63.5B of the parameters.
- [[Speculative Decoding]] via DFly2.1: a 0.85B-parameter, 5-layer drafter trained with AngelSpec that shares the target model's sparse KV cache.
- [[Computer Use Agent]]: available in WorkBuddy, with a reported 74.9% task success rate on OSWorld 2.1.
- Serving stack: [[vLLM]], [[SGLang]], Transformers, and [[AngelSlim]] for compression.

## Key Takeaways

- **Scale**: 220B total parameters, but only 12B active per token.
- **Context**: Native text and image input with up to 1,048,576 tokens.
- **Architecture**: 42 layers: one dense, 41 mixture-of-experts, four residual streams.
- **Drafter Cost**: DFly2.1 attends to at most about 2,000 keys regardless of context length.
- **Drafter Memory**: The drafter needs no separate KV cache.
- **Computer Use**: 74.9% on OSWorld 2.1, up 6.8 points from Hy4 flash.
- **Pricing**: Hy4.1 flash is priced the same as Hy4 flash.
- **Hardware**: Serving examples use 8 GPUs with the INT4 model; not laptop-class.
- **Benchmark Caveat**: Base-model scores may be distorted by synthetic instruction data seen in mid-training.
- **Licensing**: Not Apache 2.0; read the commercial terms before hosting a service.

## 🃏 Review Questions

**Q1**: What is Hy4.1 flash and what makes it cost-effective?
**A**: It is Tencent Hunyuan's open-weight multimodal model with 220B total parameters but only 12B active per token. That large-pool, small-active-slice design in a mixture-of-experts architecture aims for strong results at lower inference cost.

**Q2**: How does the DFly2.1 drafter keep speculative decoding cheap at long context?
**A**: It shares the target model's top-k sparse KV cache and indexer selection, so each draft token attends to at most about 2,000 keys regardless of context length. It also needs no separate KV cache and adds only one last-layer hidden state to the prefill-decode transfer.

**Q3**: What should a team check before building a commercial service on Hy4.1 flash?
**A**: Read the Tencent Hy License, which modifies Apache 2.0 with extra commercial terms for large Model-as-a-Service businesses. Also plan for server-class hardware (8 GPUs in the examples) and test on their own workload, since the benchmark figures are Tencent's own.
