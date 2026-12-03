---
type: literature-note
source_url: https://analyticsindiamag.com/ai-news/anthropic-investor-amazon-unveils-ergo-a-11-trillion-parameter-open-weights-model
author: Siddharth Jindal
tags: [ergo, open-weights, amazon-bedrock, trainium3]
date_consumed: 2026-12-04
---

## Summary
Amazon Frontier Model Research released Ergo, a 1.1-trillion-parameter open-weights model for software engineering and agentic workflows, available on Bedrock, SageMaker AI and Hugging Face. Amazon positions it on inference speed and cost (400+ tokens/sec on Trainium3, $1/$3 per million tokens) while it still trails closed models such as Opus 5.5 on its internal benchmark. The article notes the tension with Amazon's large investment in Anthropic, whose CEO has warned about open-weight risks.

## Core Concepts
- [[Ergo]]: [[Amazon]]'s open-weights model, a [[Mixture of Experts]] design with 55B of 1.1T parameters active per token and a 1-million-token context window.
- [[Open-Weight Models]]: licensed for running, fine-tuning, modifying and redistributing, including commercially, under an acceptable use policy.
- [[Amazon Bedrock]] and [[SageMaker AI]]: managed hosting, with zero data retention on Bedrock; weights also on [[Hugging Face]] via [[SGLang]] or [[vLLM]].
- [[Trainium3]] and [[Trainium3SR]]: Amazon chips; the SRAM-based SR pairing powers a Turbo mode of 2,200 tokens/sec in limited preview.
- [[Kimi K3.1 Pro]]: the open-weights rival Ergo is compared against on speed, cost and benchmarks.
- [[Agentic Coding]]: multi-step software tasks without continuous human intervention, usable from [[Claude Code]], Codex, OpenCode and Kiro.
- [[Anthropic]] and [[Dario Amodei]]: Amazon invested $5B in April on top of $8B earlier; Amodei has warned open weights cannot be withdrawn once released.

## Key Takeaways
- **Architecture**: 1.1T parameters, 55B active per token, 1M context, 128K output.
- **Benchmarks**: DeepSWE 74.2, second to Kimi K3.1 Pro's 77.9.
- **Internal Eval**: FMR-Bench 65.4 beats open peers but trails Opus 5.5's 85.3.
- **Speed**: Over 400 tokens/sec on Bedrock; Turbo mode claims 2,200.
- **Price**: $1 per million input tokens, $3 per million output.
- **Cost Per Task**: 14.3 minutes and $1.41 versus Kimi's 21.7 minutes and $1.58.
- **Security**: Zero data retention on Bedrock; self-hosters secure their own deployments.
- **Strategic Tension**: Amazon backs Anthropic, whose closed models Amodei defends on safety grounds.

## 🃏 Review Questions

**Q1**: What is Ergo and how does Amazon position it?
**A**: Ergo is Amazon's 1.1-trillion-parameter open-weights model for software engineering and agentic workflows. Amazon positions it on inference speed and operating cost rather than on beating closed frontier models.

**Q2**: What data points support Ergo's speed and cost claims?
**A**: It generates over 400 output tokens/sec on Trainium3 at $1 and $3 per million input and output tokens. On an internal task it took 14.3 minutes and $1.41 versus Kimi K3.1 Pro's 21.7 minutes and $1.58.

**Q3**: Why is the launch awkward for Amazon's AI strategy?
**A**: Amazon is a major Anthropic investor, yet Anthropic's closed-weights Claude models sit opposite an open-weights release. Amodei has said open weights cannot be withdrawn once released, though he supports open models without dangerous capabilities.
