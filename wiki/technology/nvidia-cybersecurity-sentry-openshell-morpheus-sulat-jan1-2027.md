---
type: literature-note
source_url: https://news.sulat.com/2027/01/01/nvidia-cybersecurity
author: JP Caparas
tags: [nvidia, ai-agent-security, sentry, morpheus]
date_consumed: 2027-01-02
---

## Summary

[[Nvidia]] has built a security line, including [[OpenShell]], [[Sentry]], [[BlueField-4]], [[DOCA Argus]] and [[Morpheus]], that monitors AI agents, blocks unwanted network calls and detects leaked secrets, with [[CrowdStrike]], [[Palo Alto Networks]] and [[Cisco]] building on it. The author's hands-on test found Morpheus's leak-detection example missed three of nine secrets because its word-pattern step discarded them before the AI model saw them. The tools only cover agents on infrastructure the company controls, and Sentry has no release date or price yet.

## Core Concepts

- [[Nvidia]] security line: free software ([[OpenShell]], Morpheus), paid hardware ([[BlueField-4]]) and building blocks for partners; Nvidia does not disclose its revenue.
- [[Sentry]]: checks move to a BlueField-4 card that controls the agent's only path to the model, can redact secrets and quarantine agents; due early 2027.
- [[Morpheus]]: open-source (Apache 2.0) kit announced April 2021; last release July 2025; its leak example uses a word-pattern step followed by a small AI model.
- [[Security Partner Ecosystem]]: 11 security companies, including [[CrowdStrike]], [[Palo Alto Networks]], [[Cisco]], [[Fortinet]], [[Okta]] and [[Zscaler]].
- [[Open Agent Safety Platform]]: analysts at [[IDC]] and [[Gartner]] weigh in on its coverage and lock-in risk.
- [[Shadow AI Agents]]: agents inside SaaS platforms or vendor products that Nvidia's tools cannot reach.

## Key Takeaways

- **Release Status**: OpenShell, BlueField-4 and DOCA Argus shipped; Sentry is due early 2027.
- **Morpheus Test**: Full pipeline found six of nine test secrets; model alone found all nine.
- **Pattern Step Loss**: On 5,000 documents, it dropped 8 of 59 passwords and 11 of 60 keys.
- **Hardware Split**: Sentry's checks run on a card separate from the agent's server.
- **Unverified Claims**: Millisecond quarantine and 20% capacity gain are Nvidia's own, untested.
- **Coverage Gap**: IDC's Brent Ellis says the platform covers "probably less than 25%" of agent security problems.
- **Market Reaction**: Palo Alto rose 4.6% and CrowdStrike 2.8% on Sept. 28 launch.
- **Buyer Advice**: Count all agents, get a Sentry date and price in writing.

## 🧠 Core Principles

**T1. A control that runs on the system it protects can be disabled by whoever takes over that system** — Enforcement must sit outside the thing being monitored. · *model:* [[Separation of Duties]]
→ explains: Hardware Split

**T2. A serial filter caps the recall of every stage after it** — Anything the first stage discards never reaches the stronger second stage, so the pipeline misses what the model alone would catch.
→ explains: Morpheus Test, Pattern Step Loss

**T3. You cannot enforce policy on an agent you do not know exists** — Controls only cover inventoried, controlled deployments, leaving embedded or third-party agents ungoverned.
→ explains: Coverage Gap, Buyer Advice

## 🃏 Review Questions

**Q1**: What is the article's core assessment of Nvidia's security tools?
**A**: They are a real and growing line that partners are building on, but they only guard agents on machines you control, and Sentry is not yet released.

**Q2**: What did the Morpheus test show?
**A**: The full two-step example found six of nine private items, while the same model found all nine with the word-pattern step turned off using `--model_only`. The pattern step discarded messages before the model could read them.

**Q3**: What should a buyer do before planning around Nvidia's tools?
**A**: Count all agents, including those inside other companies' apps, ask the security vendor what it has shipped, try the free OpenShell now, and get a Sentry date and price in writing.
