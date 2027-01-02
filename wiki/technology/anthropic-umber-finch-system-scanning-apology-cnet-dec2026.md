---
type: literature-note
source_url: https://tech.yahoo.com/ai/claude/articles/anthropic-disables-system-scanning-software-221522306.html
author: Omar Gallaga
tags: [anthropic, claude, privacy, data-collection]
date_consumed: 2027-01-02
---

## Summary
Anthropic turned off "Umber Finch," a data-collection module in its Claude apps that ran as a test from Dec. 15 to Dec. 27, 2026 and could scan for 136 types of system information. Anthropic said the test was meant to detect fake accounts created to evade region limits or bans, affected fewer than 10% of users, and collected data has been purged. Anthropic's Addy Osmani apologized, and a ThreatLocker CEO said the episode is a warning for companies using AI tools.

## Core Concepts
- [[Anthropic]] and the "Umber Finch" module in [[Claude Desktop]], plus the iOS and Android apps.
- [[WildVariable01]], the developer whose post on X exposed the code.
- [[Addy Osmani]], who said the code "was broader than it needed to be."
- Account abuse: bulk fake accounts resold to banned or unsupported-region users.
- [[Danny Jenkins]] of [[ThreatLocker]] and the [[Principle of Least Privilege]] for AI tools.
- [[Data Privacy]] and user transparency.

## Key Takeaways
- **Scope**: Scanned 136 information types, including IP addresses, Windows license status, disk encryption, usernames, remote access configurations.
- **Adjustable**: Anthropic could change which types of information were scanned.
- **Reach**: Under 10% of Free, Pro, Max, Ultra accounts; not Team, Enterprise, API, or terminal Claude Code.
- **Work Devices**: Personal-plan users may have been included even on work devices.
- **Data Limits**: Not drawn from chats, uploaded files, or keystrokes; collected data purged.
- **Timeline**: Test ran Dec. 15 to 27; Anthropic blog post and apology came Dec. 28.
- **History**: Earlier privacy apology over private chats indexed by search engines.

## 🧠 Core Principles

**T1. Grant only the access needed** — A tool should be given access to what it needs and nothing else, since trusting a vendor does not justify unlimited visibility. · *model:* [[Principle of Least Privilege]]
→ explains: Scope, Work Devices

**T2. Trust should not depend on vendor goodwill** — Users and companies should be able to see what leaves their environment without relying on a vendor's good intentions or extra tools. · *model:* [[Trust but Verify]]
→ explains: Adjustable, Data Limits, History

## 🃏 Review Questions

**Q1**: What did Anthropic do that drew backlash?
**A**: It ran a test in its Claude apps from Dec. 15 to Dec. 27, 2026 with a module called Umber Finch that could scan 136 types of system information. After a developer exposed the code, Anthropic turned it off and apologized.

**Q2**: What did Anthropic say the test was for, and who was affected?
**A**: It said the test aimed to identify accounts behind bulk fake-account creation used to evade region limits or bans. Fewer than 10% of Free, Pro, Max and Ultra accounts were included, not Team, Enterprise, API, or terminal Claude Code accounts.

**Q3**: What lesson does the article draw for companies using AI tools?
**A**: ThreatLocker's CEO says to give AI access to what it needs and nothing else, and not to rely on a vendor's good intentions to know what leaves their environment.
