---
type: literature-note
source_url: https://arxiv.org/html/2612.00874v1
author: Unknown
tags: [ai-governance, decision-intelligence, delegated-authority, sociotechnical-systems]
date_consumed: 2026-12-03
---

## Summary
The paper proposes the Decision Intelligence Framework (DIF), a five-layer architecture (Truth, Context, People, Tooling, Decision) for governing AI that exercises delegated authority in high-stakes organizational decisions. It argues that decision reliability emerges from the whole sociotechnical system, not from individually correct AI outputs. Better infrastructure can widen the set of decisions eligible for delegation without changing the underlying model.

## Core Concepts
- [[Decision Intelligence Framework]]: five-layer architecture for governed decision capability; the decision class is the design unit, the decision instance the authorization unit and the outcome trajectory the evaluation unit.
- [[Governed Decision Capability]]: ability to formulate, authorize, execute and evaluate decisions toward an explicit objective within a defined authority boundary.
- [[Truth Layer]]: publishes decision-grade facts with definitions, sources, freshness rules, lineage, owners and contradiction rules.
- [[Context Layer]]: builds the decision situation, including the Goal & Guardrail Lens, World View and Guardrail Memory.
- [[People Layer]]: converts responsibility into decision rights for Decision, Workflow and Model or Product Owners.
- [[Tooling Layer]]: executable control surface (the Console) with tool contracts and an execution boundary independent of model output.
- [[Decision Layer]]: six-stage loop of diagnosis, simulation, selection, execution, measurement and learning, plus the clearance rule.
- [[Decision & Work Ledger]]: persistent record of evidence, context version, authorization, action and outcome.
- [[Delegation Boundary]]: set of actions an organization authorizes under specified conditions.
- [[Meaningful Human Control]]: oversight that needs intervention mechanisms, information and time.
- [[Indirect Prompt Injection]]: untrusted content altering an AI system's behavior, the basis of decision hacking.
- [[Human-AI Decision Structures]]: full delegation, sequential and aggregated human-AI decisions ([[Shrestha et al.]]).

## Key Takeaways
- **Unit of Analysis**: Shift from individual AI tasks to the organization's decision system.
- **Five Layers**: Truth, Context, People, Tooling and Decision supply complementary capabilities.
- **Failure Modes**: Strategic drift, false coherence, productivity theater, unowned decisions, decision hacking.
- **Clearance Rule**: Action needs admissible evidence, sufficient context, valid authority and a compliant execution contract.
- **Model vs Authority**: Better models widen options; infrastructure determines what can be executed.
- **Joint Feasibility**: Two locally valid six-unit reservations of ten units total twelve.
- **Oversight**: Human review policies without capacity to intervene give false assurance.
- **Evidence Status**: Five propositions are testable; organizational prevalence of failures remains empirical.

## 🧠 Core Principles

**T1. System reliability is not the sum of output reliability** — Individually correct, reviewed outputs can combine into infeasible or misaligned commitments, so control must sit at the decision instance and its dependencies. · *model:* [[Systems Thinking]]
→ explains: Joint Feasibility, Unit of Analysis, Failure Modes

**T2. Authority to act is bounded by infrastructure, not by model capability** — Model capability expands which alternatives can be generated; only evidence, context, authority and execution controls justify putting them into effect, and all four are necessary.
→ explains: Model vs Authority, Clearance Rule, Five Layers

**T3. Nominal oversight is not accountability** — Responsibility is effective only when the owner has the evidence, rights, time and means to intervene. · *model:* [[Principal-Agent Problem]]
→ explains: Oversight, Failure Modes

## 🃏 Review Questions

**Q1**: What is the paper's core claim about governing AI decisions?
**A**: Decision reliability emerges from the sociotechnical system in which decisions are constructed, authorized, executed and evaluated, not from AI outputs passing review. The DIF's five layers (Truth, Context, People, Tooling, Decision) supply the capabilities needed.

**Q2**: How does the paper show that locally correct decisions can still fail?
**A**: In its constructed example, two reviewed decisions each reserve six units from a shared inventory of ten, committing twelve units in total. This shows local review does not imply joint feasibility, so a shared-state consistency mechanism is needed at commitment.

**Q3**: How can an organization expand AI delegation without changing the model?
**A**: By improving complementary capabilities such as versioned evidence, context sufficiency, explicit decision rights and an independent execution boundary. These raise the set of decisions that satisfy the clearance conditions.
