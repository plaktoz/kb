---
type: literature-note
source_url: https://www.androidauthority.com/google-ai-agent-rules-gmail-drive-mcp-30-day-limit-3747088
author: Unknown
tags: [google-workspace, mcp, ai-agents, data-retention]
date_consumed: 2026-12-18
---

## Summary
Google's new Workspace AI Tools Addendum will require third-party AI agents to reach Gmail, Drive and other Workspace data through Google's own MCP servers or Workspace CLI, starting February 1, 2027. Derived data such as embeddings and memory indexes can be kept for only 30 days, and usage-based billing begins April 1, 2027. Several details, including effects on Claude and ChatGPT connectors, remain unclear.

## Core Concepts
- [[Model Context Protocol (MCP)]]: standard for plugging AI tools into services; Google mandates its own MCP servers and the Workspace CLI over direct APIs.
- [[Google Workspace]]: Gmail, Drive and Calendar data covered by the addendum.
- "Google Technical Information": vector embeddings, memory indexes, user profiles and derived findings.
- [[Vector Embeddings]]: numerical representations enabling search by meaning, now subject to the 30-day limit.
- [[AI Agents]] with long-running memory may need to rebuild context frequently.
- [[Google Gemini]] agents are being pushed into Workspace as [[Anthropic]] competes with Claude's workplace tools.

## Key Takeaways
- **Enforcement Date**: Direct API access by AI tools must move to MCP from Feb 1, 2027.
- **Retention Limit**: Derived data cannot be kept longer than 30 days.
- **Training Ban**: User data and derived information cannot train AI models.
- **Pricing**: Free tier caps at 5,000 requests daily; paid tier bills from first request.
- **Scope Ambiguity**: Personal versus business accounts and named third-party connectors are unclear.
- **Internal Exemption**: Companies' own internal agents need not use MCP.

## 🃏 Review Questions

**Q1**: What is the core change Google is making for AI agents?
**A**: Third-party AI tools must access Gmail, Drive and other Workspace data via Google's MCP servers or Workspace CLI rather than direct APIs, from February 1, 2027.

**Q2**: What limits apply to data an AI tool derives from a user's account?
**A**: Embeddings, memory indexes, profiles and findings can be retained for no more than 30 days, and neither user data nor derived data may be used for model training.

**Q3**: What should users of third-party agents do?
**A**: Watch for notices from their AI service before February, since it is unclear how each service's connectors and long-term memory will be affected.
