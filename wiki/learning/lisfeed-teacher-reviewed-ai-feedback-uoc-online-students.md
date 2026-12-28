---
type: literature-note
source_url: https://www.bioscience.com.pk/en/subject/technology/researchers-tested-ai-feedback-with-566-online-students-but-predictive-alerts-lost-accuracy
author: Asif Iqbal
tags: [ai-feedback, learning-analytics, online-learning, early-warning-systems]
date_consumed: 2026-12-28
---

## Summary

Researchers at the [[Universitat Oberta de Catalunya]] tested LISFEED with 566 online microeconomics students. LISFEED combines AI-drafted feedback that teachers review with a predictive at-risk alert. Students who got the full LISFEED messages failed at 29.22%, against 39.44% for alerts alone and 47.47% for non-participants, but the gain in grades was small and voluntary sign-up limits causal claims. The predictive model also lost 10.6–17.0 points of detection ability in live use compared with validation, so the authors say it should be retrained on current cohorts.

## Core Concepts

- **LISFEED**: A system built by [[David Bañeres]] and colleagues. It pairs an early warning tool with a [[Generative AI]] model, [[Llama 3.1]], which drafts five feedback fragments per assessed skill in Spanish or Catalan.
- **[[Human-in-the-Loop]] feedback**: Teachers review, edit or discard every AI draft before a student sees it, unlike fully automated chatbots.
- **Profiled Gradual At-Risk model**: A predictive [[Early Warning System]] that estimates each student's chance of failing from prior grades and course load. It shows a traffic-light alert with [[Self-Regulated Learning]] advice.
- **Study design**: In a course of 918 students, 178 received full LISFEED, 388 received risk alerts only, and 352 who declined served as the comparison group.
- **[[Effect Size]]**: [[Cliff's Delta]] of 0.17 against alerts and 0.24 against non-participants, a small practical effect.
- **Model drift in deployment**: Accuracy fell from 81.10–94.50% in validation to 69.42–85.40% in the live pilot, partly because a course rule let students drop their lowest score.
- **Student perception**: Feedback was rated 6.6–8.0 out of 10. Students criticized generic, repeated wording and false alarms, and some called it a double standard that teachers could use AI while students could not.
- **[[Selection Bias]]**: Ethics rules required voluntary consent, so more motivated students may have opted in.

## Key Takeaways

- **Failure Rates**: 29.22% with LISFEED, 39.44% with alerts only, 47.47% for non-participants.
- **Grade Gains Small**: Mean 5.82 against 4.99 and 4.53; Cliff's Delta 0.17–0.24.
- **Submission Rates**: About 90% for LISFEED, but not significantly above the alerts group.
- **Teacher Control**: The AI drafts feedback fragments; teachers validate them before release.
- **Validation vs. Live**: Model accuracy dropped from 81–94% to 69–85% in practice.
- **Detection Loss**: Catching struggling students fell 10.6–17.0 percentage points.
- **Early Weakness**: First-assignment accuracy fell below the university's 75% threshold.
- **More Data Helps**: Detection improved by the third assignment as more grades came in.
- **Retrain Needed**: The model should be retrained on current cohorts before heavy reliance.
- **Depth Valued**: LISFEED was significantly better only on feedback depth (7.5) and mistake alignment (7.8).
- **Generic Wording**: Reused, pre-validated phrasing felt repetitive once classmates compared messages.
- **Self-Selection**: Volunteers may have been more motivated, which confounds the outcome gaps.
- **Untested Benefits**: Teacher time saved and gains in self-regulation skills were not measured.

## 🧠 Core Principles

**T1. Predictive models degrade on live data that differs from their training data** — A model validated on past cohorts loses accuracy when it is used on a new cohort under different rules. It needs to be retrained on current data before people rely on its early predictions. · *model:* [[Out-of-Distribution Generalization]]
→ explains: Validation vs. Live, Detection Loss, Early Weakness, Retrain Needed

**T2. Prediction improves as evidence accumulates** — An early forecast rests on thin data and is the least reliable. Accuracy rises as more observations of the same subject come in.
→ explains: More Data Helps, Early Weakness

**T3. Self-selected groups confound outcome comparisons** — When participants choose whether to take part, the gap between groups may reflect who chose to join rather than the intervention itself. Causal claims need random assignment. · *model:* [[Selection Bias]]
→ explains: Self-Selection, Failure Rates, Grade Gains Small

## 🃏 Review Questions

**Q1**: What did the UOC LISFEED pilot find about AI feedback reviewed by teachers?
**A**: Students who got full LISFEED messages failed less often (29.22%) than those who got risk alerts only (39.44%) or did not take part (47.47%), but the gain in grades was small and voluntary participation limits causal claims.

**Q2**: How much did the predictive at-risk model's performance drop in live use, and why?
**A**: Overall accuracy fell from 81.10–94.50% in validation to 69.42–85.40% live, and detection of struggling students fell 10.6–17.0 points. A course rule that let students drop their lowest score probably contributed.

**Q3**: What should an institution do before using a predictive early-warning model to guide student advice?
**A**: Retrain the model on the current cohort, be cautious with first-assignment alerts, and keep teachers reviewing AI-drafted messages. Ideally, confirm the benefits with randomized trials that also measure how much teacher time is saved.
