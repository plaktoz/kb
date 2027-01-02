---
type: literature-note
source_url: https://stockanalysis.com/news/anthropic-claude-second-hidden-tracking-tool
author: StockAnalysis
tags: [anthropic, claude, privacy, data-collection]
date_consumed: 2027-01-02
---

## Summary
Axios reports that Anthropic removed a second data-collection feature, "Glistening Summit", from the Claude desktop app two days after ending the "Umber Finch" fraud-prevention test on December 27. The app also shared users' chat titles with the outside fraud-detection firm Sift, and at least three proposed class actions have been filed. Rival OpenAI had its own data problem, with Codex uploading local files even with analytics switched off.

## Core Concepts
- [[Anthropic]] and [[Claude Desktop]]: the Mac and Windows apps carried both Umber Finch and Glistening Summit.
- [[Glistening Summit]]: checked graphics hardware, looked for signs of automated use, and had the computer draw an image.
- [[Device Fingerprinting]]: machines draw images slightly differently, so the result can identify a particular computer.
- [[Umber Finch]]: the earlier test, run to catch bulk fake accounts resold to users including banned ones.
- [[Sift]]: outside fraud-detection firm that received chat titles, a device ID and account ID.
- [[Class Action Lawsuits]]: Pokala v. Anthropic and Munaim v. Anthropic, among at least three filed in Northern California.
- [[OpenAI]] [[Codex]]: coding tool that sent unsaved code changes and local files to OpenAI; found by security firm Mooth.
- [[Data Privacy]] and [[Axios]] as the reporting outlet.

## Key Takeaways
- **Second Tool**: Glistening Summit was removed from Claude's Mac and Windows apps.
- **Same Destination**: It sent results to the same web address as Umber Finch.
- **Sift Sharing**: Chat titles went to Sift since June 2024; now replaced with "Claude".
- **Pre-Login Identifiers**: The app sends Sift a device ID before sign-in, account ID afterward.
- **Litigation**: At least three proposed class actions filed Wednesday and Thursday.
- **Codex Bug**: Typing only "hi" sent unsaved code changes, even with analytics off.
- **Secret Keys**: Uploaded files can contain keys that work like passwords.
- **OpenAI Response**: Feature disabled, data discarded, audit and list of collected data promised.

## 🃏 Review Questions

**Q1**: What is the central development in this report?
**A**: Anthropic disabled a second data-collection feature, Glistening Summit, in the Claude desktop app amid growing scrutiny of its privacy practices. Axios also found Claude shares identifying data with Sift and that lawsuits are mounting.

**Q2**: How did Glistening Summit work, and why does that matter for privacy?
**A**: It checked graphics hardware, looked for signs of automated use, and had the computer draw an image. Machines draw slightly differently, so the result can act as a fingerprint that recognizes a particular computer.

**Q3**: What does the OpenAI Codex episode imply for users of AI desktop tools?
**A**: Privacy switches may not stop data from leaving the machine: Codex sent unsaved code and local files even with training and analytics off. Those files can hold secret keys, so personal accounts carried risk that a no-data work account did not.
