---
source_url: https://terminalfactor.com/replit-cline-shutdown-migration-guide
author: Unknown
date: 2026-12-27
---

# Cline shutdown on January 15: How to migrate after Replit’s acquisition

Cline accounts, credits, ClinePass and Desktop connectors are scheduled to end on January 15, 2027, following Replit’s acquisition announced on December 16. The local open-source coding agent can still connect to another model provider. If you want to keep using Cline, update the client, select a new provider and verify the specific model’s price before testing your workflow. Cline’s default OpenRouter selection is a paid model; a no-cost starting option requires selecting a free model explicitly. Account-dependent tasks and local tasks have different migration requirements.

## The three dates developers need to know

Cline’s transition documentation separates the account shutdown from the editor and command-line clients. Existing local histories and configuration are stored locally. Changing the model provider does not transfer an existing Cline subscription to the new provider. The independent Unite.AI analysis of the acquisition says Replit acquired Cline to extend its enterprise deployment capabilities, including on-premises use. It does not give a migration guarantee for every Cline-specific hosted feature.

## Choose a replacement for the model provider, not just an app

A coding agent combines a client that manages files and tools with the model that supplies reasoning and code. When the local client connects to a separate model provider, the provider is not the same service as Cline’s hosted credits. The official transition guide describes three routes: use an independently billed model gateway, connect an existing supported direct provider, or use local inference through Ollama or LM Studio. Connecting a paid service may incur charges; model access can change, and free model requests can have limits. Check the actual provider, model ID, billing and permissions rather than assuming a free allocation is interchangeable with ClinePass.

The CNCF’s December 7 independent coding-harness evaluation and its versioned evaluation matrix document Cline’s bring-your-own-API-key integration with multiple providers, including OpenRouter, and distinguish provider choice from governance and isolation. The review predates the acquisition; it supports technical portability, not the shutdown dates. Vercel’s direct Cline integration guide separately documents how its own gateway can be selected as a provider. These are alternatives to the ending Cline account service, not replacements for its credit balance.

## How to keep using Cline with a free model

Cline’s transition instructions advise users choosing OpenRouter to explicitly select openrouter/free in the model picker for no-cost model inference, or choose an available model ID ending in :free. The default OpenRouter model selected by Cline is paid. OpenRouter’s official free-variant documentation describes a router that chooses among available free models based on requested capabilities. The free pool and request limits can change; long coding-agent tasks may issue many requests. Do not assume one free message means a complex task will finish for free, or that a free model has the same capabilities as your previous provider.

OpenRouter’s Cline integration page establishes direct compatibility with Cline. Its free-variant documentation specifies that inference is free when a free endpoint actually serves the request; a configured paid fallback or optional paid feature can incur a charge. Cline’s own migration guide, not OpenRouter, establishes that the default OpenRouter model selected by Cline is paid. Check the exact model ID and avoid a paid fallback if you want a no-cost test.

The Cline release notes describe a new local-model interface that can identify available hardware and suggest models. The transition guide puts the smallest recommended option at about 10 GB of memory and its general-purpose recommendation at about 23 GB. These are guidance figures, not universal VRAM requirements or evidence of equal programming capability. A small quantized model may run locally but struggle with complex edits or large repositories. The local LLM VRAM guide provides a separate way to budget weight storage and working memory.

## The important new risk: maintenance mode

The software remaining downloadable is not equivalent to software remaining supported. Cline’s GitHub security policy says the project entered maintenance mode on December 16, with no actively supported release and no guarantee of security fixes. The repository remains public under its open-source licensing terms. Independent coverage from ide.tools on December 25 corroborates the maintenance and account timelines. The same distinction matters when a coding agent has access to source code, credentials and command execution: fewer future updates can matter even when the current software still works.

For a small personal project, an owner might pin a working client release and connect a chosen model, provided they understand maintenance implications. For a team with access to production repositories, the security review is more important than preserving a familiar interface. Review permissions, limit access to necessary environments, and verify whether an actively maintained alternative meets organizational requirements. Local inference may keep some data on the machine but does not automatically prevent a client, plugin or tool from making network requests.

## A migration check that is more useful than a new benchmark

List local and account-dependent workflows separately, including desktop connectors, Cloud tasks and CI automation. Record the client version and selected model provider, without exposing credentials.

Review the official transition and refund pages while the account dashboard remains available; eligibility depends on Cline’s actual policy. Export only records you are authorized to keep.

Choose a replacement provider and verify a harmless task in a disposable repository: read a file, propose one small edit, and run a known local test under restricted permissions.

Check that task history, repository rules, tool configuration and approval boundaries behave as expected; review maintenance and dependency risk before expanding access.

A successful hello-world request shows that the new provider is reachable, but does not establish that a multi-step coding workflow remains reliable. Compare one representative task before and after the change: time to completion, accepted edits, independent test results and any human corrections. A migration that costs less per request may still be worse if it produces more rejected work. That is the same principle behind our coding-agent comparison and real-world model evaluation framework.

The acquisition gives Replit another way to serve teams that want control over models and infrastructure. But current Cline users should deal with the concrete shutdown dates before drawing conclusions about future Replit integration. An open repository, a working local client and a maintained production service are three different things. Treat them separately, and the migration becomes an engineering decision rather than a rushed search for a new subscription.
