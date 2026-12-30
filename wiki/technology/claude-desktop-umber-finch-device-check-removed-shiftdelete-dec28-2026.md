---
type: literature-note
source_url: https://shiftdelete.net/en/claude-desktop-umber-finch-device-check-removed
author: Ender Öztürk
tags: [claude-desktop, anthropic, device-check, privacy]
date_consumed: 2026-12-30
---

## Summary
Anthropic shipped Claude Desktop 20.3155.2 on December 28, and the hidden "umber-finch" device-check module is no longer in the Windows package. Anthropic says it was a test to catch account farms and resellers that has been turned off. A developer's offline analysis showed what the module could query on a user's machine, not what was actually sent.

## Core Concepts
- [[Claude Desktop]] and the removed encrypted module `umber-finch.bin` (255,597 bytes in version 20.3155.1).
- [[Anthropic]] says the test targeted account farms and resellers; [[Addy Osmani]] said it "didn't read your chats."
- [[LiteLoaderCC]], an open-source plugin framework whose developer uncovered the module and ships an "Anti Check" plugin.
- Device fingerprinting: hardware, network, security settings, virtual-machine and cloud-server detection, and local port checks.
- [[Abuse Prevention]] versus user transparency and consent.

## Key Takeaways
- **Removal**: Version 20.3155.2 has no "umber" or "finch" entries in app.asar.
- **Timeline**: Update landed about 33 hours after the developer's write-up.
- **Scope of Checks**: Server requested 26 checks; offline run made 153 queries, 136 report fields.
- **Data Categories**: OS, CPU, GPU, BIOS, region, battery, Defender, Secure Boot, TPM, BitLocker.
- **Odd Signals**: Counted input events over five seconds; labelled "Clash" if port 7890 listened.
- **Caveat**: Offline run shows what could be queried, not what was transmitted.
- **Open Questions**: Check may return; retention or deletion of collected data unstated.

## 🃏 Review Questions

**Q1**: What was umber-finch and what happened to it?
**A**: It was a hidden, encrypted device-check module in Claude Desktop that scanned hardware, network and security settings on some users' computers. Version 20.3155.2 no longer ships it.

**Q2**: How did the developer measure what the module could do, and what limit applies to that finding?
**A**: They decrypted the inner program and ran it offline, producing 153 native system queries and a 136-field report. That run used a test process and placeholder inputs, so it shows what the module could query, not what Claude sent to Anthropic.

**Q3**: What should a user take away about the module's future and their data?
**A**: The developer warns the check could return in a later version, and Anthropic has not said whether data already collected will be kept or deleted. Anthropic said it will share more if it makes the check part of its abuse prevention.
