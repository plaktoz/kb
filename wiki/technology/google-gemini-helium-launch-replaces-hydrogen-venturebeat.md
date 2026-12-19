---
type: literature-note
source_url: https://venturebeat.com/technology/google-launches-new-faster-more-capable-low-end-ai-model-gemini-helium-at-1-50-7-50-and-251-tokens-per-second
author: Carl Franzen
tags: [gemini-helium, google-deepmind, llm-pricing, ai-agents]
date_consumed: 2026-12-19
---

## Summary
Google DeepMind launched Gemini Helium, a fast multimodal worker model that replaces Gemini 4 Hydrogen at the same $1.50/$7.50 price, with better benchmarks and a restored minimal thinking tier. Independent testing shows it leads its class in speed and intelligence, but its verbosity at top reasoning tiers can make it costlier per task than OpenAI's GPT-6.2 Sol.

## Core Concepts
- [[Gemini Helium]]: closed, proprietary model with a 1M-token shared context and five thinking tiers (minimal to xhigh).
- [[Gemini 4 Hydrogen]]: predecessor; no shutdown date listed.
- [[Gemini 4 Neon]]: larger model that dispatches swarms of Helium workers.
- [[Multi-Agent Systems]]: Helium positioned as a parallel worker for subagents and scoped code edits.
- [[Koray Kavukcuoglu]]: Google's Chief AI Architect, framing the release around token efficiency.
- [[Artificial Analysis]]: independent benchmarker supplying cost and time per task.
- [[GPT-6.2 Sol]] and [[Claude Sonnet 5.5]]: main competitors compared on price, speed and coding.
- [[Prompt Caching]]: implicit caching only, 95% discount on prompts of 4,096+ tokens.

## Key Takeaways
- **Pricing**: Same $1.50/$7.50 list price as Hydrogen; Flex/Batch half, Priority higher.
- **Efficiency**: Matches Hydrogen's top score with over 40% fewer output tokens at default.
- **Benchmarks**: AA Index 55 vs 50; GraphWalks long-context jumps from 58.5% to 86.8%.
- **Speed**: 251 tokens/second, roughly 34% faster than Hydrogen's 188.
- **Verbosity Caveat**: At xhigh, 166k tokens per task costs $3.80 versus Sol's $1.14.
- **Coding Gap**: Sonnet 5.5 still leads Terminal-Bench 4.1, 63.9% vs 60.0%.
- **Breaking Defaults**: No explicit caching; temperature and top_p ignored; top_k errors.
- **Lock-in**: Closed weights; regulated or air-gapped users need open-weight alternatives.

## 🧠 Core Principles

**T1. List price is not cost per task** — Total spend depends on tokens consumed per completed task, not just the per-token rate; a pricier but more concise model can be cheaper. · *model:* [[Total Cost of Ownership]]
→ explains: Verbosity Caveat, Efficiency, Pricing

## 🃏 Review Questions

**Q1**: What is Gemini Helium and how does it relate to Hydrogen?
**A**: Helium is Google's new fast, small multimodal model that replaces Gemini 4 Hydrogen as the workhorse execution tier. It keeps the same $1.50/$7.50 pricing while improving intelligence, speed and token efficiency.

**Q2**: Why can Helium cost more per task than GPT-6.2 Sol despite lower list prices?
**A**: At xhigh Helium averages 166k output tokens per task versus Sol's 45.4k, giving $3.80 per task against Sol's $1.14. Thinking tokens bill at the output rate.

**Q3**: How should teams adopt Helium?
**A**: Test thinking tiers rather than defaulting to xhigh, and audit cost per completed task against GPT-6.2 Sol. Also check the breaking API defaults such as no explicit caching.
