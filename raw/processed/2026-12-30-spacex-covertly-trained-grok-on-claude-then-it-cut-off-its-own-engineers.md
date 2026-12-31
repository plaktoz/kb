---
source_url: https://www.llms.blog/posts/spacex-covertly-trained-grok-on-claude-then-it-cut-off-its-own-engineers
author: axc
date: 2026-12-30
---

# SpaceX Covertly Trained Grok on Claude. Then It Cut Off Its Own Engineers.

For more than a year, engineers at SpaceX fed Anthropic's answers into its own chatbot. On Wednesday, The New York Times reported that the arrangement ended last month when SpaceX, following complaints from Anthropic's senior leaders, disabled its employees' access to Anthropic models "effective immediately," per an internal memo the paper viewed. Tesla staff lost access too, for a few days, though the paper does not accuse Tesla engineers of any wrongdoing. Bloomberg's relay framed the cutoff as Anthropic's move; per the Times, SpaceX pulled the plug on its own people.

The core allegation, drawn from interviews with more than a dozen current and former SpaceX employees, is model distillation: using one company's model outputs to train a competing model. Anthropic's terms of service prohibit it, as do most labs' terms. SpaceX and Tesla did not respond to the Times' requests for comment. Anthropic and OpenAI declined to comment.

## The 100,000-answer project

The most concrete number in the report: a SpaceX project to train Grok's coding model collected at least 100,000 step-by-step examples of Anthropic's AI completing coding tasks before it was stopped. The plan, per one person with knowledge of the work, had been one million examples, roughly half a trillion tokens, which at Anthropic's standard API prices could cost millions of dollars, according to a Times estimate.

Inside SpaceX, teams of engineers and data labelers compared Grok's answers against Anthropic models for over a year, five people told the Times. At times they uploaded Anthropic's answers directly into Grok, three of them said.

How Anthropic found out is described in general terms: AI companies spot distillation by looking for unusual traffic patterns, such as large volumes of near-identical prompts, and can trace them through clues like IP addresses.

## A year of cat and mouse

The Times dates the fight back to January, when SpaceX AI co-founder Tony Wu told engineers in a memo that Anthropic had cut off the company's access. Some engineers kept using Claude through personal accounts. When those were shut down, SpaceX reportedly turned to third-party services such as Blackbox AI, which offers access to other companies' models. Musk, meanwhile, called Anthropic "misanthropic and evil" on X in February.

Then came the truce, and it was commercial. In April, SpaceX agreed to lease computing power to Anthropic, and many engineers regained Claude access. Musk later posted that he had been "wrong" about Anthropic and called it "currently the leader in AI." Anthropic has told securities regulators that the "expanded engagement" with SpaceX helped accelerate revenue.

The détente broke again in October, when Musk announced that Grok Bot would hand some tasks to whichever model performed them best. Claude quickly became one of the main models running behind Grok Bot, per the Times, and SpaceX paid Anthropic per task. Less than a month later, Anthropic executives complained: the delegation gave SpaceX a step-by-step record of how Claude solves problems, which it could use on its own models.

Last month's cutoff followed. Tesla's access returned within days (the Times cites an internal dashboard showing some Tesla engineers spend thousands of dollars a week on Anthropic models). Some SpaceX engineers got access back too. Those who worked on training Grok were permanently cut off, and Anthropic secured the right to audit how SpaceX uses its models, the paper reports. This month, SpaceX also barred most employees from OpenAI models and warned that attempts to reach OpenAI or Anthropic systems would be closely monitored and could bring disciplinary action.

## Tied together by a $3 billion-a-month lease

The fight happens while the two companies are among each other's biggest dependencies. Anthropic expects to pay SpaceX about $3 billion a month to rent data center capacity, and its IPO filing lists as much as $120.5 billion in compute commitments to SpaceX's AI operations. Either party can walk away with 90 days' notice once the initial contract terms expire in January and March, the Times reported.

SpaceX says it can easily replace Anthropic as a customer. Anthropic CEO Dario Amodei praised the "high quality" of SpaceX's data centers on CNBC last month but would not commit to future plans. At the Times's DealBook Summit, Musk offered the flattest line of the season: "No one I met at Anthropic set off my evil detector."

## The irony, and the enforcement signal

Two contextual facts sharpen the story. First, this is not Musk's first distillation question: he testified in an April court trial that his AI company had "partly" used distillation on OpenAI's models to train Grok. And SpaceXAI's own acceptable use policy, updated this year, bars customers from using Grok's outputs to help build products that compete with it "directly or indirectly," the same rule its engineers allegedly broke against Anthropic.

Second, the episode is a rare public example of a terms-of-service distillation ban being enforced: not through a lawsuit, but through account shutoffs, audits and internal bans. OpenAI made the same judgment call in August, pulling its models from Cursor after SpaceX bought it, only to reverse course this month with tighter limits inside the renamed Grok Build. Labs have warned all year that rival labs are the biggest extraction threat; Google's Gemini code intrusion points the same way. Frontier labs are competitors, customers and suppliers to each other at once, and the contracts are doing less work than the kill switches.

One disclosure matters for how much weight the reporting can carry: the Times itself sued SpaceX's AI unit on December 7, alleging Grok was trained on millions of its articles and asking a court to destroy Grok models. The paper notes the suit in its story. The report rests on anonymous sources, and no company has confirmed any part of it.

## Sources

The New York Times, "How Elon Musk Copied Anthropic's A.I. and Got Caught" (Dec 30, 2026)

Bloomberg, "SpaceX and Tesla Lose Anthropic Access After Covertly Lifting Models, Report Says"

ZeroHedge, timeline relay of the Times report

CryptoBriefing, summary of the Times report

OpenAI, "Our decision on Cursor following its acquisition by SpaceX" (August 2026)

RuntimeWire, "SpaceXAI bars Grok customers from helping direct or indirect rivals"

The Dispute Index, "New York Times v. SpaceXSI: Grok copyright lawsuit"
