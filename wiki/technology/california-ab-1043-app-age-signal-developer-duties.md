---
type: literature-note
source_url: https://startupfortune.com/california-apps-must-now-ask-apple-and-google-for-users-age-brackets
author: Janet Harrison
tags: [age-verification, ab-1043, app-development, child-safety]
date_consumed: 2027-01-02
---

## Summary
California's Digital Age Assurance Act (AB 1043) took effect January 1, 2027, requiring developers to request a user's age bracket from the operating system or app store at download and launch. Receiving the signal counts as actual knowledge of the user's age range, and civil penalties reach $7,500 per affected child. Developers must decide how their app behaves for child, and for unknown, users.

## Core Concepts
- **[[Digital Age Assurance Act (AB 1043)]]**: California law requiring apps to request age brackets: under 13, 13 to 15, 16 to 17, 18 and over.
- **[[Apple Declared Age Range API]]**: Apple's tool, needing OS version 27.3 or later; shares automatically for accounts created from January 1, 2027.
- **[[Google Play Age Signals API]]**: Google's beta route, with responses of shared, not shared or verification required.
- **[[Actual Knowledge Standard]]**: A developer receiving the signal is treated as knowing the user's age range, even if ignored.
- **[[California Attorney General]]**: Sole enforcer; no private lawsuits under the act.
- **[[AB 1856]]**: September amendment to the act.

## Key Takeaways
- **Four brackets**: Apps get an age range, not ID verification.
- **Signal is knowledge**: Receiving it creates actual knowledge of age, even if ignored.
- **Broad scope**: Any app on general-purpose devices is covered, not just kids' products.
- **Existing users gap**: Apple's automatic sharing excludes accounts created before 2027.
- **Missing signal**: Silence means unknown, not adult; decide what unknown users see.
- **Older installs**: Apps updated after January 1, 2026 have until July 1, 2027.
- **Penalties**: $2,500 per negligent violation, $7,500 per intentional, counted per child.
- **Multi-state**: Brazil, Texas and Alabama have similar rules; build one flexible age setting.

## 🧠 Core Principles

**T1. Fail safe when information is missing** — An absent answer carries no information, so the design should treat the user as unknown rather than defaulting to the adult experience. · *model:* [[Fail-Safe Defaults]]
→ explains: Missing signal, Existing users gap

## 🃏 Review Questions

**Q1**: What does AB 1043 require of app developers?
**A**: Developers must request the user's age bracket from the operating system or app store when an app is downloaded and launched. The brackets are under 13, 13 to 15, 16 to 17 and 18 and over.

**Q2**: Why does receiving the age signal matter legally?
**A**: The law treats a developer who receives the signal as having actual knowledge of the user's age range, even if ignored. Penalties are up to $2,500 per negligent and $7,500 per intentional violation, counted per affected child.

**Q3**: How should an app handle users for whom no age signal arrives?
**A**: Treat them as unknown, not adult, and decide what they can see, such as keeping messaging off until more is known. Check that refusals or errors do not drop users into the adult experience.
