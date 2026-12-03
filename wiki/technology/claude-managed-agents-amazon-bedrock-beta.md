---
type: literature-note
source_url: https://www.unite.ai/anthropic-launches-claude-managed-agents-beta-on-amazon-bedrock/
author: Jonas Reeve
tags: [claude-managed-agents, amazon-bedrock, ai-agents, data-retention]
date_consumed: 2026-12-04
---

## Summary
Anthropic launched Claude Managed Agents in beta on Amazon Bedrock on December 1, 2026, with AWS operating and billing the service and IAM controlling access. Tool execution stays in customer-controlled environments, while resumable sessions store state server-side. That retained state makes the service ineligible for Zero Data Retention and HIPAA BAA coverage, so those customers must use the self-hosted version.

## Core Concepts
- **[[Claude Managed Agents]]**: Anthropic's managed harness for Claude's autonomous tool-using loop, aimed at long-running asynchronous work.
- **[[Amazon Bedrock]]**: AWS operates the service, bills usage, and controls access through [[AWS IAM]].
- **[[Amazon Bedrock AgentCore]]**: Runtime gives each session a separate container; Gateway exposes [[Model Context Protocol]] tools under customer IAM roles.
- **[[Agent Sessions]]**: sessions take user messages as events, stream results via server-sent events, and can be redirected or interrupted.
- **[[Zero Data Retention]]**: unavailable because sessions keep history and sandbox state server-side.
- **[[Self-Hosted Managed Agents]]**: launched November 12, 2026; the customer stores agents, sessions, and history.

## Key Takeaways
- **Operating Model**: AWS operates and bills; customers keep tool execution in their own accounts.
- **Harness Features**: Built-in prompt caching, context compaction, Bash, file editing, and web access.
- **Scheduling**: Amazon EventBridge can schedule agent runs.
- **Persistent State**: Sessions resume with history and sandbox state; transcripts persist until deleted.
- **Compliance Limits**: No Zero Data Retention and no HIPAA BAA coverage for any sub-feature.
- **Workaround**: ZDR or HIPAA customers must run the self-hosted service.
- **Access**: Requires the managed-agents-2026-04-01 beta header across many regions.

## 🧠 Core Principles

**T1. Capability that depends on retained state conflicts with data minimization** — A service that remembers context to resume work must store data, so it cannot also promise that nothing is retained. The only way to keep both is to move storage to the customer.
→ explains: Persistent State, Compliance Limits, Workaround

## 🃏 Review Questions

**Q1**: What did Anthropic launch on Bedrock and who runs it?
**A**: Claude Managed Agents in beta, with AWS operating the service and billing usage while AWS IAM controls access. Tool execution stays in customer-controlled environments.

**Q2**: Why is the Bedrock service not eligible for Zero Data Retention?
**A**: Resumable sessions keep conversation history, sandbox state, and outputs server-side until deleted. That retained state rules out ZDR and HIPAA BAA coverage.

**Q3**: What should a customer needing ZDR or HIPAA coverage do?
**A**: Use the self-hosted Claude Managed Agents, launched November 12, 2026, and keep agent and session data on their own infrastructure.
