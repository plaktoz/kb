---
source_url: https://officechai.com/ai/unreleased-gemini-4-neon-2-is-already-being-used-to-find-linux-kernel-bugs
author: Unknown
date: 2027-01-02
---

# Unreleased Gemini 4 Neon 2 Is Already Being Used To Find Linux Kernel Bugs

Google hasn't released Gemini 4 Neon 2 yet, but the model is already at work on the Linux kernel.

A [design document](https://github.com/sashiko-dev/sashiko/blob/main/designs/DESIGN_TLA_STAGE.md) from Sashiko, an open-source AI tool that reviews Linux kernel patches, describes a blind 14-commit pilot run with `gemini-4-neon-2-high` workers paired with a formal model checker. They caught four of ten bugs that Sashiko had previously missed and raised no false alarms on clean code. They also found a three-actor deadlock in an Intel audio driver that is still unfixed in mainline Linux. The authors caution that they haven't yet tested how much of that comes from the model rather than the checker. Still, it is the first look at the model doing real work, and it lands at a point when the race at the top of the AI model rankings is unusually tight.

## What we know about Neon 2

Neon 2 first surfaced as [a new model ID on Google Cloud's Vertex AI](https://officechai.com/ai/google-could-be-preparing-to-release-gemini-4-neon-2-x-users-say/), listed next to the existing Neon entries. Users have also reported a "Neon 2 Early Access" label in the Gemini app's model picker. Neon is the only Gemini 4 model with a "-2" variant, which points to a new checkpoint rather than a renamed one.

The name itself is a break from habit. Google has named every Gemini 4 model after a chemical element (Argon, Carbon, Hydrogen and Neon) without version numbers. Watchers think Google is keeping the Neon name because the first model was received so well. The "high" in the pilot's model ID suggests Neon 2 will keep the thinking-level settings Neon already offers.

Google has not confirmed the model or published any benchmarks. Elon Musk, though, appears to have seen numbers he takes seriously. He said [Grok 4.8 beats Neon on several benchmarks](https://officechai.com/ai/grok-4-8-beats-gemini-4-neon-on-several-benchmarks-elon-musk/), but that matching Neon 2 would probably take SpaceXAI's much larger 3.6-trillion-parameter model, if the rumoured figures are right.

## Why a Neon successor matters

Neon has been Google's breakout model of the year, so a follow-up carries high expectations.

Google released Gemini 4 Neon on November 18, pitching it as close to Gemini 4 Carbon's intelligence at Flash-tier speed and cost. It is priced at $3 per million input tokens and $15 per million output tokens, has a context window of about one million tokens, and accepts text, images, video, audio and PDFs. The benchmark table Google published had [Neon ahead of Claude Opus 5.5 and GPT-6.2 Sol on 16 of 19 results](https://officechai.com/ai/gemini-4-neon-benchmarks/), including a large lead on long-context tasks.

The independent numbers held up. On the Artificial Analysis Intelligence Index, Neon placed ahead of the larger Carbon to become Google's top-scoring model, and it topped the firm's Coding Agent Index. It also came second on the Vals Index and on Arena's Agent Index, ahead of Opus 5.5.

Usage followed the benchmarks. In its first full week, [Neon became the top coding model by spend on OpenRouter](https://officechai.com/ai/gemini-4-neon-becomes-top-coding-model-on-openrouter-for-the-first-time/), the first time a Google model had led that ranking after nearly a year of Anthropic dominance. Around the same time, [Google passed OpenAI on dollar spend on OpenRouter](https://officechai.com/ai/google-passes-openai-on-dollar-spend-on-openrouter-after-gemini-4-neon-release/) for the first time in more than five months. Sundar Pichai said Gemini app usage hit all-time highs after the launch, with more than 100 trillion tokens processed on Neon.

Developers took notice too. Ruby on Rails creator DHH, ThePrimeagen and a16z's Martin Casado praised the model or switched to it in its first week, and [Stripe CEO Patrick Collison built a chess prediction model with Neon](https://officechai.com/ai/stripe-ceo-patrick-collison-uses-gemini-4-neon-to-build-a-human-eval-bar-for-chess-sundar-pichai-says-super-cool/). Google has since [explained how it got Gemini back to the frontier](https://officechai.com/ai/google-reveals-how-it-got-gemini-back-to-the-frontier-in-new-blog-post/), and much of that explanation centres on Neon.

## The landscape Neon 2 is walking into

Six weeks is a long time at the frontier, and Neon no longer leads.

Anthropic launched Claude Opus 5.6 on December 21, and it went straight to [the top of the Artificial Analysis Intelligence Index at 65](https://officechai.com/ai/claude-opus-5-6-tops-artificial-analysis-intelligence-index-with-3-point-lead-over-fable-5-2/). That put it ahead of Anthropic's own Claude Fable 5.2 at 62 and OpenAI's GPT-6.3 Astra at 61, at less than half of Fable's cost per task. The reception has been mixed, however. Many users have called it [underwhelming](https://officechai.com/ai/dumb-underperforming-claude-opus-5-6-gets-a-lukewarm-reaction-from-many-users/), citing its research restrictions, and Anthropic has also [ended automatic zero data retention for the model](https://officechai.com/ai/anthropic-ends-automatic-zero-data-retention-on-claude-opus-5-6-some-enterprise-customers-say-they-cant-use-it/), which has locked out some enterprise customers.

OpenAI has had a rougher quarter. GPT-6.2 Astra and Sol drew unusually harsh early reviews in November, and the weak reception reportedly left the company [about 20% behind its internal revenue targets](https://officechai.com/ai/openai-has-missed-its-internal-revenue-targets-by-20-because-of-lackluster-response-to-gpt-6-2-wsj-reports/). Less than a month later it shipped [GPT-6.3 Astra](https://officechai.com/ai/gpt-6-3-astra-benchmarks/), which beats Fable 5.2 and Neon on most of OpenAI's published benchmarks and costs $8 per million input tokens and $40 per million output tokens. That is far more than Neon's price.

Google, meanwhile, is shipping at a pace few expected a year ago. It released Argon on September 30 and then Carbon, Hydrogen and Neon within about 50 days. Its code already lists [three more unreleased Gemini 4 names, Cobalt, Krypton and Gluon](https://officechai.com/ai/gemini-4-cobalt-gemini-4-gluon-apart-from-krypton-spotted-in-googles-code-indicating-possible-launches/).

That leaves an opening. Neon succeeded by offering near-frontier quality at a mid-tier price, while the models now ahead of it are either pricier or facing a backlash over restrictions. If Neon 2 can close the gap to Opus 5.6 and GPT-6.3 Astra while keeping Neon's pricing, Google could retake the lead in the market where it has been gaining fastest: developers paying for coding and agent work.

## A first look at the model in action

The Sashiko pilot gives an early, if narrow, sense of what Neon 2 can do. Concurrency bugs in the kernel are among the hardest defects to find, because they appear only when several threads interleave in a particular order. In the pilot, the model wrote small formal models of the code and used the TLA+ model checker to search every possible ordering. It recovered bugs in the memory manager, the slab allocator, BPF and RCU. The design document notes that in every case the model suspected the bug before the checker confirmed it. Precise findings like these matter in a project where Linus Torvalds has complained that [AI-generated bug reports were swamping the kernel's security list](https://officechai.com/ai/flood-of-ai-reports-is-making-linux-security-list-unmanageable-linus-torvalds/).

Fourteen commits is a small test, and the Sashiko authors are clear that more experiments are needed. But a Neon successor that is already finding live deadlocks in mainline Linux before its launch suggests Google's next release could be a strong one.
