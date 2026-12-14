---
type: literature-note
source_url: https://techcrunch.com/2026/12/14/openais-skydive-offers-high-speed-voice-controlled-computer-use
author: Tim Fernholz
tags: [openai, computer-use, voice-ai, ai-safety]
date_consumed: 2026-12-15
---

## Summary
OpenAI launched Skydive, a desktop ChatGPT feature that controls a computer by voice, which it says runs seventeen times faster than its existing Voice offering. It combines computer use and voice at low latency, backed by a real-time two-stage safety system. It is limited to Pro users and is compute-intensive.

## Core Concepts
- [[Skydive]]: voice-controlled computer use in the desktop [[ChatGPT]] app.
- [[OpenAI]] models such as [[Astra]] powering low-latency actions.
- [[Computer Use Agents]] combined with [[Voice Interfaces]].
- [[Activation Probes]] as the first safety stage, followed by a second reasoning-system review.
- [[Accessible Computing]] as a key use case for users with hand pain or muscular dystrophy.

## Key Takeaways
- **Speed**: Seventeen times faster than Voice; up to 300 clicks per minute in fastest mode.
- **Latency Chain**: Model, network and client must all perform quickly.
- **Cost**: $100 plan gives 5 hours weekly; $500 plan gives 25 hours.
- **Safety Stack**: A real-time probe flags misbehavior, then a second system reviews.
- **Accessibility**: Voice control lets a muscular dystrophy user edit video.
- **Usage Pattern**: Compute cost suggests use mainly in limited bursts.

## 🧠 Core Principles

**T1. A pipeline is only as fast as its slowest stage** — End-to-end speed is capped by the slowest component, so every stage, including safety review, must be fast. · *model:* [[Weakest Link Principle]]
→ explains: Latency Chain, Safety Stack

## 🃏 Review Questions

**Q1**: What is Skydive and what is its main accomplishment?
**A**: It is a desktop ChatGPT feature for voice-controlled computer use. Its main accomplishment is combining computer use and voice at low latency with a safety system that keeps pace.

**Q2**: How does Skydive's safety system work?
**A**: A probe examining the model's internal activations flags potential misbehavior in real time, and flagged cases go to a second reasoning system for follow-up review. The probe was made larger than usual while staying real-time.

**Q3**: Who can use it, and what does the cost imply?
**A**: Pro users can use it, with 5 hours a week on the $100 plan and 25 on the $500 plan. That suggests use mainly in limited bursts.
