---
source_url: https://www.bioscience.com.pk/en/subject/technology/researchers-tested-ai-feedback-with-566-online-students-but-predictive-alerts-lost-accuracy
author: Asif Iqbal
date: 2026-12-24
---

# Researchers Tested AI Feedback With 566 Online Students, but Predictive Alerts Lost Accuracy

## Students receiving teacher-reviewed AI messages failed at 29.22 percent compared with 47.47 percent for non-participants, though voluntary sign-ups and modest grade gains limit causal claims.

During the 2024 autumn semester, researchers at the Universitat Oberta de Catalunya tested an artificial intelligence feedback tool with 566 online students. Those receiving teacher-reviewed messages failed less often, at 29.22 percent, than non-participants at 47.47 percent, suggesting guided automation could support learners at scale.

## How Teachers Kept Control of Automated Feedback

In large online classes, instructors rarely have time to write individual comments for every student. To bridge that gap, first author David Bañeres and colleagues built a system called LISFEED, combining an early warning tool with a generative AI model. The research was published in the International Journal of Educational Technology in Higher Education.

Unlike fully automated chatbots, LISFEED keeps teachers in control before any message reaches a student. Before grading begins, a Llama 3.1 language model drafts five short feedback fragments for each assessed skill in Spanish or Catalan. Teachers review, edit, or discard those drafts, keeping only accurate notes on student mistakes and how to improve.

Separately, a predictive model called Profiled Gradual At-Risk estimates each student’s chance of failing based on prior grades and course load. It displays a traffic-light color alert, giving self-regulation feedback, or practical advice that helps learners adjust their study habits.

## Lower Failure Rates With Modest Grade Gains

The team tested the approach in a first-year online microeconomics course called Markets and behavior, which had 918 enrolled students. Of those learners, 566 volunteered to take part, split into 178 receiving full LISFEED messages and 388 receiving risk alerts alone. The remaining 352 students declined and served as a comparison group.

Course failure rates were lowest in the LISFEED group at 29.22 percent, compared with 39.44 percent for risk alerts alone and 47.47 percent for non-participants. Among students who submitted at least one task, average final marks reached 5.82 out of 10 for LISFEED, 4.99 for risk alerts, and 4.53 for non-participants. Median scores followed the same order, at 7.00, 6.60, and 6.10.

Statistical tests showed the grade advantage for LISFEED was small, with a Cliff’s Delta, a measure of practical effect size, of 0.17 against risk alerts and 0.24 against non-participants. Assignment submission rates also stayed near 90 percent for LISFEED across the final four tasks. However, submission differences between LISFEED and the risk-alert group were not statistically significant.

## Where Predictive Accuracy Fell Short in Practice

Reliable alerts matter because they determine what study advice students receive. On validation data from earlier semesters, the predictive model achieved 81.10 to 94.50 percent overall accuracy across five course tasks. During the live pilot among non-participating students, overall accuracy dropped to between 69.42 and 85.40 percent.

The model’s ability to catch struggling students fell by 10.6 to 17.0 percentage points compared with validation. On the first assignment, accuracy dropped below the university’s 75 percent quality threshold, meaning early warnings required extra caution. Course rules allowing students to drop their lowest score likely contributed to missed warnings.

By the third assignment, detection improved as more student grades became available. Still, the authors report that the model should be retrained on current cohorts before educators rely heavily on its early alerts.

## What Students Liked and Questioned About AI

At the end of the term, 187 participating students completed an anonymous survey on a 1 to 10 scale. Both groups rated the feedback positively, with most scores between 6.6 and 8.0. Only two items showed statistically significant advantages for LISFEED: feedback depth at 7.5 versus 6.6, and alignment with specific mistakes at 7.8 versus 6.7.

Open-ended comments from 52 students revealed mixed feelings about automated wording. Several praised the warning dashboard for keeping them motivated, while stressing that AI tools cannot replace human teachers. Others felt the pre-validated messages sounded too generic and repetitive, especially when classmates noticed identical phrasing.

A few learners also reported distress from false risk alarms or confusion over warning labels. Three LISFEED students questioned an institutional double standard, noting they were barred from using AI while teachers used it to draft feedback.

## Study Limits and Open Questions Ahead

Because ethics rules required voluntary consent, more motivated students may have opted in, leaving open whether self-selection bias explains part of the better outcomes. The study also examined only one online economics course at a single university with unequal group sizes.

The team did not directly measure whether students improved their underlying learning skills or self-regulation habits. They also did not track how much time teachers actually saved while reviewing AI drafts, leaving real-world workload benefits untested until future randomized trials.

The research was published in International Journal of Educational Technology in Higher Education on December 24, 2026.
