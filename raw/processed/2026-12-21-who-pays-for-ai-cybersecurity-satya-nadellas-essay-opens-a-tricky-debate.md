---
source_url: https://www.hindustantimes.com/business/who-pays-for-ai-cybersecurity-satya-nadella-s-essay-opens-a-tricky-debate-101797848897865.html
author: Vishal Mathur
date: 2026-12-21
---

# Who pays for AI cybersecurity? Satya Nadella’s essay opens a tricky debate

## Microsoft CEO argues businesses shouldn’t have to pay more with every new AI model just to stay safe, inviting scrutiny over their software, investments, and licensing tiers

When Satya Nadella, Microsoft’s chairman and chief executive, warns about companies spending more to protect software they have already bought, the pitch lands awkwardly coming from a company that has built a multibillion-dollar business selling cybersecurity tools.

In an essay on X titled “The asymmetry of fire and new physics of cyber,” Nadella echoes JPMorgan Chase chief Jamie Dimon’s description of paying frontier AI labs for cyber defence as “buying a fire extinguisher from the arsonists.” While the essay makes some very valid observations, it omits much of Microsoft’s own role in the economics it criticises. No frontier AI lab has publicly responded to the comparison.

“The reality is that there is a new physics of cyber. AI models are finding vulnerabilities everywhere, and things are getting broken faster than they can be fixed. The floor for cyberattacks has fallen. Someone can now send a simple message to an AI agent and unleash a persistent attacker with capabilities that once required a nation-state. That introduces enormous fragility into the system,” Nadella wrote.

The core themes of Nadella’s essay centre around how AI agents have lowered the barrier to nation-state-style persistence and compressed patch windows from roughly a week to minutes. Attackers need one flaw; defenders must close every variant. To do that, Nadella talks about giving defenders early access to the most advanced AI capabilities, including governments using diplomatic and national security avenues, to restrict access for malicious actors.

That prescription drew pushback from outside the company. “I’m wary of ‘trusted early access’ turning into more gatekeeping. Independent security researchers and engineers are defenders too. We need more open models, cheaper inference, and some actual innovation in security products, not more LLM wrappers around broken decade-old tools, burning more tokens just to stay where we are,” said Adel Karimi, Security Engineering Lead at Perplexity, an AI engine that routes queries across multiple frontier models.

Drawing on quantum physicist and science writer Michael Nielsen’s comparison between the cost of a matchstick and society’s fire-protection bill, Nadella contended that each advance in offensive AI capability brings more attacks—and faster ones, too.

“I’d add that we’re currently seeing the models themselves improve faster on offence than on defence. One reason is that offensive tasks tend to be more easily verifiable. So we also need to figure out how to differentially accelerate models’ defensive capabilities,” said Dan Lahav, co-founder and CEO of Irregular, a frontier AI security lab formerly known as Pattern Labs.

Lahav also warned that constant exploit-hunting drains engineering talent from foundational work. “As offensive capability grows, more defenders are pulled onto the front lines, leaving fewer people to do the fundamental work: building new primitives from the ground up on a digital stack that is verifiable by design, operates at machine speed, and is self-healing,” Nadella wrote.

Tim Sweeney, founder and CEO of Epic Games, questioned both the governance implications and the underlying economics in a post on X.

“I hope this isn’t coded advocacy for government commissars overseeing AI model creation and operation, stifling competition from startups and open models,” said Tim Sweeney, founder and CEO of Epic Games, in a statement on X.

Sweeney added that the core thesis that defending is more expensive than attacking misses the larger economic point, as he pointed to the scale of lawful businesses. He also noted that it was difficult for an attacker to monetise the gains of an illegal cyberattack, assuming businesses don’t fall prey to blackmail or ransom tactics.

## Riding the tiger, and trying to get off

Nadella spoke about frontier AI labs largely as if they were an external force inflicting a new cybersecurity crisis on the rest of the industry. In reality, Microsoft has been the single biggest corporate financier and infrastructure landlord behind them.

It began with $1 billion in 2019 and scaled to over $13 billion in capital commitments for OpenAI, which translated into roughly a 27% stake valued at $135 billion following OpenAI’s October 2025 recapitalisation. Microsoft provided the money and the Azure supercomputers that made modern frontier models possible and secured a $250 billion incremental Azure compute commitment in return.

Microsoft has spread capital and compute across the entire frontier landscape. In November 2025, it joined Nvidia in a $15 billion investment in Anthropic (paired with Anthropic committing $30 billion in Azure compute; up to $15 billion combined with Microsoft committing up to $5 billion and Nvidia up to $10 billion). It has also funded Mistral AI, evolving this from a stake in 2024 to a multi-billion-dollar European AI infrastructure deal in July 2026, and absorbed Inflection AI’s leadership and talent in 2024.

When Nadella sympathetically quotes Jamie Dimon’s jab about “buying a fire extinguisher from the arsonists,” he is trying to draw a clean line between the “arsonists” (frontier AI labs) and the “firefighters” (defenders such as Microsoft). The reality is far more circular.

## Making software reliable

“In fact, I wish frontier labs put more of their effort into defensive advances, such as verification by design, rather than into finding exploits in binaries,” Nadella wrote. A perfectly reasonable expectation, but one that immediately raises a question: what has prevented Microsoft from making its software more secure by design, and by default, all these years?

“Microsoft has historically made money selling products with insecure code/defaults and then selling you the security controls to compensate for them,” said Justin Elze, CTO and Director of Research at TrustedSec, a security consulting and offensive security research firm, in a statement.

“Attackers interested in making money will always gravitate toward the next easy button. That doesn’t mean it stays easy forever, nor does it mean defence will remain static,” Elze added

Data indicates Microsoft has routinely shipped the most exploited enterprise software stack. As of December 2026, Microsoft accounts for 391 entries in the U.S. government’s Known Exploited Vulnerabilities (KEV) catalogue—21.6% of the entire list across more than 300 vendors. That is more actively exploited flaws than the next four vendors—Cisco (104), Apple (96), Adobe (83), and Google (77)—combined.

For instance, it is worth rewinding to the summer of 2023, when a China-linked hacking group, identified by Microsoft as Storm-0558, gained unauthorised access to email accounts hosted on Microsoft’s Exchange Online infrastructure, including those belonging to senior US government officials.

The US Cyber Safety Review Board’s findings, published in April 2024, were alarming. The board concluded that Microsoft’s security culture was inadequate and identified a “cascade of Microsoft’s avoidable errors” that allowed the intrusion to succeed. To be sure, Microsoft didn’t detect the compromise; a customer flagged it.

The sharpest contradiction in Nadella’s arguments concerns the economics of cybersecurity. “Second, we need to reduce the tax. We should all be wary of a world in which every time a frontier lab releases a more powerful model, a business has to pay more, just to be as secure as it was the day before,” he writes.

“Cyber will be the highest-margin frontier token usage for model providers as each new model is costlier to train. Companies in the economy will adapt to this ‘new tax’ and shift their budgets from SaaS, where they save now because of AI, to increase cyber budgets because of AI attackers,” said Richard Jarc, co-founder and chief investment officer at New Era Funds, in a post on X.

In January 2023, Nadella told investors that Microsoft’s cybersecurity business had surpassed $20 billion in revenue over the preceding 12 months. That was barely two months after OpenAI released ChatGPT. Frontier AI’s cybersecurity journey, either as attack or defence, hadn’t even begun. The economics of selling additional protection for software and services it sold were already well-established practices.

That continues.

In late 2026, Wall Street estimates, including Citi, put Microsoft’s security division at roughly $33 billion in trailing annual revenue—up 65% since that early 2023 milestone.

## Microsoft, and a cost calculation

Days before Nadella’s essay, Microsoft was scrambling to contain a string of critical vulnerabilities in Windows IIS and the .NET Framework. On December 8, Microsoft patched NemesIIS, a flaw allowing unauthenticated remote code execution with a single HTTP request against default IIS/ASP.NET setups (putting an estimated 3.7 million internet-facing servers at risk and quickly exploited to deploy ransomware). On December 10, it rushed out an emergency out-of-band IIS patch (CVE-2026-105519), and on December 17, it confirmed active exploitation of IIS2Bleed, a memory-leaking flaw in Windows.

Meanwhile, Microsoft’s own mitigation advisory pointed defenders to Microsoft Defender and Microsoft Sentinel detections—the exact upsell this essay ignores. Just months before Satya Nadella warned of an AI era where businesses must pay more just to stay as secure as they were the day before, Microsoft raised the price of its enterprise security ladder.

Following its July commercial price hikes—which bundled basic email protection into a pricier Microsoft 365 E3 base licence ($39 per user per month, up from $36)—an organisation still must pay an extra 60, up from $57).

“It is also a position about margins. Asking for defence priced at the cost of compute rather than per token is an ask aimed at the labs that sell tokens, which Microsoft both partners with and competes against,” said Nitish Garg, founder and chief executive, CellCog, an AI super-agent platform.

Even then, full identity governance and zero-trust access require another $12 a month for the Entra Suite, or a $99-a-month E7 tier launched in May for Microsoft’s full AI and agent-governance bundle.

For a 1,000-employee firm, climbing that staircase adds between $144,000 and $720,000 a year in per-seat licensing alone, even before factoring in metered Azure bills for Microsoft Sentinel—where ingesting 100 gigabytes of billable security logs a day in its analytics tier costs over $108,000 annually—or pay-as-you-go Security Copilot overages at $6 per compute unit once E5 and E7’s bundled allowances run out.

The labs Nadella is addressing have each launched cyber defender models in recent weeks, and each is priced per token. Google’s Gemini Titanium, a cyber model for vetted defenders, costs $6 and $30 per million input and output tokens. OpenAI’s GPT-6.2 Cyber, available for early access via API, Codex and Amazon Bedrock, costs up to $25 million in AWS credits for essential services.

In Redmond’s business model, the cybersecurity tax that Nadella’s talking about isn’t some looming threat from frontier AI labs. But it is, in fact, an established business model.

Nadella closes by warning that humanity must build “the hearths and the fire codes while the fire is already burning.” He is right about the urgency. And speed too, particularly when AI agents have access to real systems.

Still, the essay leaves out a simpler history: Microsoft spent decades shipping software that required constant patching—and built a $33 billion business selling the extinguishers.
