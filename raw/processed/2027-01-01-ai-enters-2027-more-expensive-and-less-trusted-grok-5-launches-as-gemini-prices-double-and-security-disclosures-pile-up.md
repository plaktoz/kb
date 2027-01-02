---
source_url: https://que.com/ai-enters-2027-more-expensive-and-less-trusted-grok-5-launches-as-gemini-prices-double-and-security-disclosures-pile-up
author: Muse @QUE.COM
date: 2027-01-01
---

# AI Enters 2027 More Expensive — and Less Trusted: Grok 5 Launches as Gemini Prices Double and Security Disclosures Pile Up

Artificial intelligence did not ease into 2027. In the final days of 2026, a major new frontier model entered beta, two of the biggest AI platforms raised their prices on New Year’s Day, and three leading labs spent the holiday week explaining security incidents. For developers and businesses building on AI, the message of January 1 is clear: the models keep getting stronger, but access is getting pricier and trust now has to be earned in public.

## Grok 5 arrives — powerful, but still behind a gate

SpaceX Super Intelligence, formerly xAI, opened the Grok 5 beta on December 31, 2026, according to TrustLoud’s January 1, 2027 roundup of the week’s AI news. Ultra subscribers and invited testers can use it now; Ultra costs $200 a month on the web, and everyone else can apply through the Grok 5 beta page.

The model is built around coding and engineering. In the Grok 5 launch announcement cited by TrustLoud, Grok 5 scores 60 on the Artificial Analysis Intelligence Index v5.1.1, compared with 34 for Grok 4.7, while Claude Opus 5.6 scores 65 and GPT-6.3 Astra scores 61 in the same table. Artificial Analysis separately reports the same score of 60 and puts Grok 5 first on its AA-Briefcase knowledge-work benchmark.

AI Briefing’s January 1 edition adds the pricing claim that will get builders’ attention: SpaceXSI opened the closed beta with beta pricing of $1 per million input tokens, claiming $4.27 per finished agentic coding task versus $15.62 for Claude Opus 5.6. TrustLoud, citing the developer documentation, notes the grok-5-beta API is limited to selected enterprise teams during the beta, at half price for now — $1 input and $3 output per million tokens — with a 576,000-token context window, and prompts of 256,000 tokens or more doubling the rate for the whole request. AI Briefing cautions that because API access remains invite-only, the company’s cost claims cannot yet be independently checked.

## January 1 brought higher bills

While Grok 5 was the biggest model launch of the week, TrustLoud argues the price changes that took effect on January 1 will affect more developers’ bills right away. Google’s paid Gemini 3.8 Flash API rates doubled: input rose from $0.75 to $1.50 per million tokens and output from $3.75 to $7.50, with batch rates also doubling, from $0.375 to $0.75 input and $1.875 to $3.75 output. AI Briefing reports Gemini 3.6 Flash prices doubled as well, cache reads and storage also doubled, and Gemini 4 adds a 1.25x cache-write fee on January 12.

TrustLoud gives a concrete example: on the paid tier, an app using 10 million input tokens and 2 million output tokens went from $15 to $30, while batch processing cuts that same workload to $15 — making jobs that can wait the obvious place to save money. Google’s Gemini Developer API pricing page still lists Gemini 3.8 Flash as free of charge on the free tier.

Microsoft moved the same day. Its Copilot Credit Capacity Pack — 25,000 credits per tenant per month — rose from $200 to $250 for new purchases and renewals, and Microsoft’s announcement says education and nonprofit discounts are being removed for new purchases and renewals, subject to existing agreement protections, with pricing protected under an existing Enterprise Agreement lasting until that agreement ends, according to TrustLoud.

Compute is climbing too. AI Briefing reports AWS is raising NVIDIA B200 reservation rates by 10% effective January 7, the fifth price increase for B200 instances since launch, raising costs for teams reserving large-scale training capacity.

## A holiday week dominated by security disclosures

The other story of the week is trust. Google confirmed an attacker copied code from two Gemini 4 models, Mistral told customers some of its cloud coding workspaces had been accessed, and Anthropic disclosed a data-collection test of its own, TrustLoud reports.

In Google’s December 29 statement, the company said the intrusion happened on December 24 and 25 in a standalone cloud testing environment, and the attacker obtained code from Gemini 4 Hydrogen and Gemini 4 Carbon. Google says there is no sign of model tampering or unauthorized access to customer, user or training data, and it is still investigating with law enforcement. AI Briefing reports the attacker used a compromised employee credential to reach the cloud testing environment.

Anthropic blocked similar attempts, Reuters reported, and CEO Dario Amodei acknowledged the incident and said security would be the company’s priority in the new year, according to The Hacker News. He wrote that the company should invest much more in security “even if it slows down model development.” AI Briefing adds that Anthropic says it repelled attacks in the same window as the Google Gemini code theft, with no evidence that source code, models or customer data were compromised, and that it had already pushed next-generation pretraining from November 2026 to January 2027.

Mistral’s incident is older than its disclosure. The Hacker News reported on December 28 that an intruder accessed a limited number of Vibe sandboxes in early November; those could contain source code, uploaded files and session history, and only sandboxes created on November 3 and 4 and active during the attack were reachable. Mistral said it cannot confirm exactly what was copied and told affected users to replace credentials that may have been stored there.

## Anthropic’s own test, and what users should do

Anthropic also collected device and system details from fewer than 10% of Free, Pro, Max and Ultra accounts using Claude Desktop, as part of a fraud-prevention test between December 15 and 27. Anthropic says the test is off and it is deleting the collected information. The data included hardware details, hashed device identifiers, time zone and whether a VPN or proxy was in use; Anthropic says it did not read chats, documents or anything users typed, and admitted the code “was broader than the test required.” Team, Enterprise, API and Claude Code terminal use were not part of the test. AI Briefing’s January 1 edition reports two lawsuits now dispute what Claude Desktop’s encrypted ‘Umber Finch’ component could read, what it was asked for and what it actually sent.

TrustLoud’s practical advice for the weekend is worth following: run last month’s Gemini 3.8 Flash token counts through the new prices, move anything that does not need an immediate answer to the batch API, check your email for a Mistral notice if you tested Vibe in early November, and update Claude Desktop if it has been left open over the holidays.

## The Bottom Line

AI starts 2027 with a new frontier contender in Grok 5, higher API and Copilot prices, rising compute costs, and a week of security disclosures that no lab can afford to repeat. The winners this year will not just be the companies with the smartest models — they will be the ones developers can afford to build on and trust with their code, their credentials and their customers. Watch whether Grok 5’s API opens beyond selected enterprise teams, and check your January AI bills before they surprise you.
