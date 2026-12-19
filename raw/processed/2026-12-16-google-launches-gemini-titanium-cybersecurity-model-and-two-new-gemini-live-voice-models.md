---
source_url: https://siliconangle.com/2026/12/16/google-launches-gemini-titanium-cybersecurity-model-and-two-new-gemini-live-voice-models
author: Duncan Riley
date: 2026-12-16
---

# Google launches Gemini Titanium cybersecurity model and two new Gemini Live voice models

Google LLC today launched Gemini Titanium, an artificial intelligence model built for cybersecurity work that is being offered only to vetted partners, alongside two new voice models in its Gemini Live range.

Titanium is aimed at security teams up against hackers who have started automating cyberattacks with AI agents. According to Google, the new model is designed to go further in security testing than general-purpose models safely can.

Access to Titanium comes through Fairwind Beacon, a new tier of the Fairwind Program that Google opened to trusted cyber defenders in September. The tier is reserved for critical infrastructure operators, allied governments and authorized security testers and researchers, all of whom must pass enhanced due diligence checks. Approved organizations can use Google's models for reverse engineering, something not permitted in the standard Fairwind tier.

Titanium covers seven areas of security work, including vulnerability discovery, exploitation, penetration testing and patching. The other three are reverse engineering, security operations and AI red teaming, none of which had been trained into a Gemini model before.

Among the benchmark results provided by Google is ExploitBench PLUS, which tests whether an AI agent can turn known bugs in Chrome's JavaScript engine into working attacks. Titanium succeeded in 63.5% of cases, compared with 40.4% for OpenAI Group PBC's GPT-6.2 Astra and 36.5% for Anthropic PBC's Claude Mythos 5.2. Google's own Gemini 4 Neon, released last month, managed 7.7%. The benchmark's authors independently validated Titanium's score, according to Google.

Titanium's lead was smaller on CWE-Bench v2, which tests how well a model patches vulnerabilities. It scored 77.1% to 75% for Anthropic's Claude Fable 5.2 and 72.3% for OpenAI's GPT-6.3 Astra.

Google has already been using Titanium on its own products. Chrome's security team ran the model in CodeMender, Google's vulnerability discovery and patching agent, where it found five times more verified vulnerabilities than competing models in its class. Of those, 140 were previously unknown.

At Wiz Inc., the cloud security company owned by Google, Titanium was tested inside an AI penetration testing tool called Red Agent on targets that had authorized the work. In one case, the model took 15 minutes to go from an initial clue to a way into the target's cloud without logging in. Earlier AI agents had spent a combined 370-plus hours on the same target without a critical finding.

Five outside researchers and research groups were also given access to the model for 48 hours. They reported more than 100 zero-day vulnerabilities, which are now going through responsible disclosure.

Companies that have tested Titanium include Chainguard Inc., CrowdStrike Holdings Inc. and Palo Alto Networks Inc. Dan Lorenc, chief executive of Chainguard, called it the best model his company has tried with its Chainguard Harness vulnerability hunting service. The bad news, he said, is that there are now "a lot more bugs to fix in everything we've scanned."

OpenAI and Anthropic also vet customers before letting them use AI for more advanced cybersecurity work. OpenAI released GPT-6 Cyber to a select group of approved customers in November, while Anthropic expanded its Cyber Verification Program into three access tiers in October. Google's main results table compares Titanium with OpenAI's Astra models but not with GPT-6 Cyber.

Titanium is available now to select Fairwind Beacon partners at $6 per million input tokens and $30 per million output tokens, double the price of Neon. Beacon partners will also be able to use it through CodeMender in the coming weeks, and Google is working on ways to offer the model beyond the Beacon tier through CodeMender and Red Agent.

On the voice side, Google today introduced Gemini Live Duplex 1 and Gemini Live 1, two weeks after the release of Gemini 4 Live, the model they build on.

Gemini Live Duplex 1 is Google's first full-duplex model, meaning that it can keep listening and watching while it talks. Users can drop in a quick "yeah" without cutting the model off, and the model can interrupt them if it spots a mistake. Duplex 1 ranks first on the Artificial Analysis Speech-to-Speech Index with a score of 91, just ahead of voice AI startup Phonic Inc.'s Phonic 1.1 at 90. OpenAI's GPT-Live-1 scored 84.

Gemini Live 1, which ranks third on the same index, is designed for companies running voice agents at scale. It supports more than 70 languages, whereas Duplex 1 is primarily optimized for English. Google says Live 1 completed 88% of tasks on the Tau-Bench 3.0 Voice benchmark, up from 79.2% for its previous model.

Both Gemini Live models are available today in Google AI Studio and the Live Interactions API, with Gemini Live 1 also rolling out in the Gemini mobile app. Duplex 1 costs 9 cents per minute for audio.
