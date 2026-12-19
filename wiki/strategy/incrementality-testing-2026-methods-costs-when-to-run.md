---
type: literature-note
source_url: https://www.morshedpp.com/guides/incrementality-testing-2026
author: Morshed Parvej
tags: [incrementality, marketing-measurement, geo-experiments, attribution]
date_consumed: 2026-12-20
---

## Summary
Platform-reported ROAS overstates impact because every platform claims credit for any touched conversion, so only deliberate holdouts reveal what a channel actually causes. The guide compares four methods (conversion lift, geo experiments, [[Marketing Mix Modeling]], modelled conversions) and maps which to use by monthly ad spend. Tests only pay off if a decision rule is written beforehand and the result changes a budget.

## Core Concepts
- [[Incrementality Testing]]: measures causal lift over a scenario where the campaign did not run.
- [[Attribution Modeling]] versus causation: attribution for daily bidding, incrementality for scale-or-cut decisions.
- [[Conversion Lift Study]]: randomised in-platform holdout, free, results in 2 to 4 weeks.
- [[Geo Experiments]]: 4 to 8 week market holdouts against synthetic controls; needs 8+ comparable markets.
- [[Marketing Mix Modeling]]: regression on 18+ months of weekly data; open-source options Meta Robyn and Google Meridian.
- Cannibalisation: brand search and retargeting claiming organic demand.

## Key Takeaways
- **Platform ROAS Inflation**: Summed channel-reported ROAS can reach 4x actual revenue.
- **Spend Tiers**: Under $15k skip tests; $15-40k lift study quarterly; $150k+ continuous roadmap.
- **Typical Findings**: 15-40% of reported conversions non-incremental; median reallocation 18% of budget.
- **Test Cost**: Holdouts cost 10-20% of test-cell spend, far below mis-allocation waste.
- **Decision Rules**: Write the decision rule first; report confidence intervals, not point estimates.
- **Common Mistakes**: Early stopping, too few geo markets, peak-season holdouts, stale MMM output.

## 🧠 Core Principles

**T1. Causation requires a counterfactual** — The only way to know what a channel causes is to withhold it from a comparable group; correlation-based credit assignment cannot show it. · *model:* [[Counterfactual Thinking]]
→ explains: Platform ROAS Inflation, Typical Findings

**T2. Pre-commit to decision rules** — Defining the decision rule before the test prevents post-hoc rationalisation and early stopping on flattering numbers. · *model:* [[Pre-Commitment]]
→ explains: Decision Rules, Common Mistakes

## 🃏 Review Questions

**Q1**: Why does platform-reported ROAS mislead?
**A**: Each platform and analytics tool takes credit for any conversion it touched, so totals can reach 4x real revenue. Cannibalisation of organic demand is the gap.

**Q2**: How do the four methods differ?
**A**: Conversion lift is a quick free in-platform holdout for one channel; geo experiments handle cross-channel questions over 4-8 weeks; MMM needs 18+ months of data for budget allocation; modelled conversions only estimate attribution, not causation.

**Q3**: How should a brand decide whether to run a test and what to do with it?
**A**: Match method to spend tier, write a one-page plan with a decision rule, run to the planned end, and convert the finding into a budget shift. If it changes no decision, it was not worth running.
