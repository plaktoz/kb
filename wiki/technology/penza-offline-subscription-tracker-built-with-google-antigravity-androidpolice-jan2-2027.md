---
type: literature-note
source_url: https://www.androidpolice.com/i-built-my-own-subscription-tracker-with-google-antigravity-and-never-wrote-a-line-of-code/
author: Tamizharasan Govindaraj
tags: [vibe-coding, google-antigravity, android, subscription-tracker]
date_consumed: 2027-01-02
---

## Summary
A non-programmer used Google Antigravity on a Windows PC to build Penza, an offline Android subscription tracker, in nine iterations from a plain-language feature list. The app handles custom billing cycles, free-trial warnings, local alerts and JSON/CSV backups without ads or network access. Its limits are manual entry, no bank syncing and a PC-based update workflow.

## Core Concepts
- [[Google Antigravity]]: the AI coding tool that installed OpenJDK 17, Android build files and Gradle on its own.
- [[Vibe Coding]]: building a working app from plain-language requests without writing code.
- [[Penza]]: the resulting app, built with Kotlin and Material 3 and distributed as a 1.52 MB sideloaded APK.
- [[Offline-First Apps]]: no INTERNET permission, so stored bills never leave the phone.
- [[Sideloading]]: installing outside the Play Store, which triggers a Google Play Protect scan.
- [[Iterative Prompting]]: screenshots and bug reports driving each rebuild.

## Key Takeaways
- **Zero Setup**: Antigravity installed the missing Android toolchain on a blank PC itself.
- **Feature Checklist**: A plain-language list covered totals, trial warnings, prepaid cycles, alerts and backups.
- **Privacy by Design**: Omitting the INTERNET permission keeps data on the phone; apkanalyzer confirmed no trackers.
- **Nine Iterations**: Layout, calendar-duplicate and keyboard bugs were fixed over quick rebuilds of about two minutes.
- **Real Use**: Nine bills totaled a $628.46 monthly average and $7,541.55 yearly.
- **Flexible Cycles**: Handles 28-day prepaid plans that rigid store apps miss.
- **Gaps**: Manual entry means an unlogged free trial still gets charged.
- **Maintenance Cost**: Tweaks require a new APK build; switching phones requires manual JSON export and import.

## 🧠 Core Principles

**T1. Capability granted is exposure created** — Choosing to give an app no network, email or bank access protects data but removes automation that depends on that access. The article shows both sides of this trade.
→ explains: Privacy by Design, Gaps, Maintenance Cost

## 🃏 Review Questions

**Q1**: What is the article's central claim?
**A**: A person with no coding experience can build a useful, ad-free, offline subscription tracker with Google Antigravity using plain-language requests.

**Q2**: How did the build reach a working app?
**A**: Antigravity installed the tools and generated the app, and nine rounds of fixes, often driven by screenshots, resolved layout, calendar and keyboard bugs, each rebuilding in about two minutes.

**Q3**: What trade-off should someone weigh before relying on a DIY tracker like this?
**A**: Staying offline protects privacy but means manual entry with no bank sync or cloud backup, so it suits light users more than heavy ones who juggle dozens of bills.
