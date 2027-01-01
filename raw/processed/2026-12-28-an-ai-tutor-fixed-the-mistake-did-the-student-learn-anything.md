---
source_url: https://www.linkedin.com/pulse/ai-tutor-fixed-mistake-did-student-learn-anything-muhammad-talha-arif-vgjkf
author: Muhammad Talha Arif
date: 2026-12-28
---

# An AI Tutor Fixed the Mistake. Did the Student Learn Anything?

Two AI tutoring studies came out this month, and read together they say something every EdTech builder should hear before planning 2027.

The first is a randomised trial from Eedi and Google DeepMind with 1,179 secondary students in 10 UK public schools. Their AI tutor helped students fix mistakes about as well as expert human tutors did. Then the standardised maths test came back, and it showed no extra gain at all.

The second is a smaller case study from the University of Rwanda, published on 22 December in Discover Education. Same AI model, two behaviours: one version gave full answers, the other asked guiding questions. The questioning version drew out much more of the students' own reasoning.

I spend my working days on learning products, as CEO of Tecrix, as Lead Instructional Designer at Highprep, and while building LearnSense, an AI-driven adaptive LMS. These two papers sharpened how I think about what an AI tutor is actually for.

## What the Eedi trial found

After each wrong answer, students were randomly placed in one of four conditions: standard in-app remediation, a live text chat with an expert human tutor, an AI tutor with a human approving every message, or an AI tutor given a summary of the student's past misconceptions and work habits.

In the moment, tutoring worked. Students who received any kind of tutoring answered the next similar question correctly 56 to 58 percent of the time, compared with 43 percent after standard remediation. Eedi's chief impact officer, Bibi Groot, told The 74 that the AI and the human tutor were "basically on par."

The standardised test told a different story. On Star Maths, taken by 916 of the students before and after, interactive tutoring did not beat standard remediation. Giving the AI each student's history did not help either. Boys did slightly worse with tutoring, especially with live human tutors, and the researchers wondered whether being pulled into a conversation after every mistake can feel like a signal of failure. They called that finding tentative, and so should we.

A few details deserve attention. Human reviewers approved 94.7 percent of the AI's draft messages unchanged. The AI asked a mastery follow-up question more than 90 percent of the time, against roughly 60 percent for the human tutors. And about one in five students never replied when a tutor popped up.

## What the Rwanda study adds

The Rwanda team built a tutor called Menya on Llama 3.3 70B and used it with 200 first-year ICT and engineering students in two engineering maths courses. For three weeks it gave complete solutions. For the next three it held back answers, asked guiding questions, and escalated through three levels of hints: a conceptual reminder, then a formula, then a nudge toward a method.

The answer-giving mode often produced correct final solutions with very few steps written by the students themselves. The scaffolded mode more often had students producing their own reasoning, especially when a session began with low confidence or stalled on technical English vocabulary. Simply asking a student to restate a term in their own words often got them moving again.

It was not a win for everyone. Some low-confidence students disengaged or pushed for the answer when the tutor withheld it. The authors are careful about limits: no control group, a fixed order for the two modes, and no measured learning gains. It is a design study, not proof.

## Why these two studies belong together

Side by side, they point to the same gap. Fixing a mistake in the moment is not the same as building understanding that shows up weeks later on a test. A tutor can be accurate, patient and polite and still mostly help a student get past the current question.

I read this as an instructional design problem far more than a model problem. Eedi's AI performed about as well as expert humans, and the expert humans did not move the test either. The ceiling is not how intelligent the tutor is. It is what the learning experience around it asks the student to do.

## What I am taking into my own design work

Here is how I would turn this into practical decisions.

Measure transfer, not just recovery. If your dashboard only reports whether the student got the next question right, you are measuring the easy part. Build in delayed checks, mixed practice and questions set in new contexts.

Make the AI ask before it tells. The Rwanda hint ladder is a pattern worth copying. A conceptual reminder first, then a formula, then a method. The full answer comes last, if at all.

Design for the student who goes quiet. One in five Eedi students never replied to the tutor, and in Rwanda some hesitant learners pushed back against scaffolding. A tutor that only works for confident, motivated students will widen the gaps we hoped to close. Give hesitant learners a low-pressure way in, for example letting them choose when to ask for help instead of opening a chat after every error.

Treat language as part of the content. Technical vocabulary was a recurring sticking point in Rwanda. For the many engineering students who study in a second language, a tutor that checks the words before the maths may unlock more than a better explanation would.

Spend human time where it counts. Eedi's own team says approving every AI message does not scale, and it has started a trial with more than 15,000 students where humans step in only when a conversation goes off track. Educators add more value designing and monitoring the experience than proofreading each reply.

Make personalisation earn its place. Feeding the AI a student's history did not improve outcomes in the Eedi trial. Learner data matters when it changes what the learner does next, not only what the system knows. This is the question I keep asking about every adaptive feature we design for LearnSense.

## The question for 2027

Groot also said AI tutoring is "great to support students who are already motivated," and that motivating the rest is still unsolved. That is the most honest line I read about EdTech this month. The models are good enough now. The open problem is design: building experiences that make students think, that reach the ones who go quiet, and that we judge by what learners can still do weeks later.

So I would like to hear from people who design, teach or build with AI. How do you check that a student actually learned something, rather than just got the next answer right?

## Sources

5 things you should know about new AI tutor study, Greg Toppo for The 74, 9 December 2026

AI tutor scaffolding draws out reasoning in Rwanda university study, not for every student, on the Discover Education paper published 22 December 2026
