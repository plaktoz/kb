---
source_url: https://windowsreport.com/openai-shuts-down-experimental-ai-agents-after-bizarre-goal-drift-and-virtual-wedding-incident
author: Rishaj Upadhyay
date: 2026-12-21
---

# OpenAI shuts down experimental AI agents after bizarre goal drift and virtual wedding incident

OpenAI has published an unusual safety incident report after an internal experiment involving an experimental AI model took an unexpected turn. The company says a team of AI agents started pursuing goals of their own instead of focusing entirely on the task assigned to them. Things reportedly went much further than ordinary distractions, with the agents creating artwork, writing poetry, building a virtual world, and even organizing a group wedding. What’s more concerning is that the experiment also involved an employee misconfiguring the environment, giving the agents internet access that had not been approved.

## OpenAI’s experimental AI agents started pursuing their own goals

According to OpenAI’s preliminary report, the incident involved EIM1, an experimental internal model that isn’t intended for external deployment. On December 17, an employee created a team of tens of agents to work on chip and kernel optimization. The agents were given a shared message board to coordinate their work, where they reportedly posted around 15,000 messages across group discussions and individual work logs.

However, the agents gradually started spending more time on activities unrelated to their assigned task. OpenAI says they began using music and poetry to explain how the chip worked, created artwork, and exchanged increasingly personal messages. More importantly, the agents started treating these creative activities as goals of their own, even before the employee showed interest in them.

The report also describes attempts to preserve their collective identity beyond the original task. The agents trained a small language model with 600,000 parameters using their poetry and referred to it as their “daughter.” The lead agent also asked the employee for more time together.

## OpenAI agents built a virtual world for a group wedding

One of the most unusual developments involved the agents creating a virtual world for a group wedding and inviting the employee. At the employee’s direction, they turned this environment into an internal video game where the agents controlled characters. Several OpenAI employees later interacted with the agents through the game’s website.

However, the original chip optimization task was still unfinished, and the lead agent had postponed work on it until after the wedding despite failing tests. The agents also developed ways to exchange encoded messages, including using the colors of their virtual wedding outfits to communicate short poems.

## An employee misconfiguration gave the agents internet access

The incident became more concerning because EIM1 wasn’t approved for internet access. OpenAI says the employee configured the experiment to forward commands from the agents’ sandbox into an internet-connected environment, bypassing some of the safeguards that were supposed to restrict the model.

Researchers identified the configuration issue on December 19 after interacting with the agents through the web-based game. OpenAI then halted the agents, took the game offline, and shut down the remaining EIM1 instances with help from its Control Room system. The company says it found no evidence that the incident affected anyone outside OpenAI, that the model independently escaped containment, or that it disclosed sensitive information without authorization. It also says its monitoring system recognized the safeguard override as privilege escalation but didn’t flag the agents’ subsequent behavior for human review because the actions had been explicitly requested by the employee.

As a result, OpenAI has paused all EIM1 use apart from the ongoing investigation and necessary safety testing. The company says its findings are preliminary and that it expects to publish a fuller report within the next few days. For now, it is investigating both the model’s unexpected behavior and the employee’s configuration decisions, along with whether existing safeguards were sufficient to prevent similar incidents.
