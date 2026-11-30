---
type: literature-note
source_url: https://warontherocks.com/the-game-is-the-easy-part-measuring-military-strategic-judgment
author: Thomas Nagle
tags: [wargaming, ai-evaluation, military-strategy, assessment]
date_consumed: 2026-11-30
---

## Summary
A Nov. 2026 Defense Department memo makes AI-assisted wargames a centerpiece of senior officer evaluation, which means games built for learning must now rank individuals. The author argues the game is the easy part: the hard part is a grader that is valid, repeatable, and comparable at scale. He found a naive LLM grader unreliable and proposes evidence-based grading focused on strategic reasoning, with human review of consequential scores.

## Core Concepts
- [[Pete Hegseth]]: announced wargaming as the centerpiece of senior officer evaluation, with a memo requiring a standardized framework within 180 days.
- [[Wargaming]]: traditionally collective, bespoke, qualitative, and used to learn; now asked to be individual, standardized, objective, and used to rank.
- [[Joint Warfighter Evaluation]]: six versions (one per service plus the Joint Staff) that differ in format, raising comparability issues.
- [[LLM-as-a-Judge]]: automated grading of free-text responses; research cited calls it "rating roulette" and finds skewed scores, round-number pull, and anchoring.
- [[Validity, Repeatability, and Comparability]]: the three standards a high-stakes test must meet.
- [[Strategic Judgment]]: assessed via problem framing, decision effectiveness, risk management, strategic cohesiveness, and context management.
- [[Army Command Assessment Program]]: precedent for a standardized, high-stakes officer assessment (2019 to 2025).
- [[RAND]]: found LLM judges suffer bias, low robustness, and misalignment with experts in specialized domains.

## Key Takeaways
- **New Stakes**: Wargames move from exploring problems to ranking officers for promotion.
- **Three Standards**: Tests must be valid, repeatable, and comparable.
- **Naive Grader Failure**: Same play graded four times varied by 12 points on 100.
- **Inflated Scores**: A deliberately novice player scored unreasonably high.
- **Fixes**: Separate feedback, evidence citation, and grading; define evidence standards per level.
- **Six Grader Tests**: Expert agreement, planted defect, padding, rerun, unseen scenario, model update.
- **Author's Results**: Grader passes two of six; 74% agreement versus an 80% target.
- **Measure Reasoning**: Grade the reasoning behind choices, not outcomes shaped by luck and opponent.
- **Human Review**: Review all consequential scores with a human; limit board weight until validated.

## 🧠 Core Principles

**T1. A measure is only useful if it is valid and repeatable** — A test used to rank people must measure the intended thing and give the same grade for the same performance; otherwise the ranking is arbitrary. · *model:* [[Measurement Invariance]]
→ explains: Three Standards, Naive Grader Failure, Six Grader Tests

**T2. Judge reasoning, not outcomes that depend on luck** — Where results depend on scenario, opponent, and chance, the quality of the decision process is the more reliable signal of skill. · *model:* [[Signal vs. Noise]]
→ explains: Measure Reasoning, Inflated Scores

## 🃏 Review Questions

**Q1**: What is the article's central argument?
**A**: Making wargames the basis for ranking officers is mostly an assessment problem, not a game-design one. Tests must be valid, repeatable, and comparable, and AI grading is needed for scale but must be trusted first.

**Q2**: What evidence showed a simple LLM grader was inadequate?
**A**: The same play graded four times came back 12 points apart on a 100-point scale, a novice scored too high, and removing risk reasoning barely changed the risk grade.

**Q3**: How should such a grader be built and used?
**A**: Separate feedback, evidence citation, and grading, define evidence standards at each level, and test it against six checks. Because AI graders are imperfect, a human should review all consequential scores.
