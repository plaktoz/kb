---
source_url: https://news.sulat.com/2027/01/01/nvidia-cybersecurity
author: JP Caparas
date: 2027-01-01
---

# Nvidia cybersecurity: Sentry, OpenShell and Morpheus

At a glance

OpenShell, BlueField-4 and DOCA Argus are out. Sentry is due in early 2027, and Morpheus hasn't had a release since July 2025.

CrowdStrike, Palo Alto Networks and Cisco are connecting their products to Nvidia's security software.

Nvidia's Morpheus leak example found six of my nine test secrets. The same AI model found all nine when it ran without the word pattern step.

Nvidia's tools guard agents on machines you control. Agents inside other companies' apps are out of their reach.

Nvidia has built a line of security tools. They watch AI agents, block the network calls an agent shouldn't make and look for passwords in messages.

CrowdStrike, Palo Alto Networks and Cisco are building on them. The newest tool, Sentry, isn't out yet, and the oldest, Morpheus, hasn't had a release since July 2025. I ran one of Morpheus's own examples. It missed a password that its AI model found once I turned off the step in front of it.

## What Nvidia sells

Nvidia's security line is a mix of free software, paid hardware and building blocks for other companies. None of it is an antivirus or a firewall you'd install on a laptop.

Nvidia doesn't say how much the security line earns. Its last quarter brought in US$115.8 billion, and the two business lines it reports are Compute & Networking and Graphics.

## How Sentry is meant to work

An AI agent can read files, run commands and call other services. If an attacker takes over the server it runs on, any security software on that same server can be switched off too.

Sentry moves the checks to a BlueField-4 card. Nvidia says the card controls the agent's only path to the model. Your rules decide which requests get past it, and Sentry can blank out passwords and personal details on the way.

Nvidia also says Sentry can quarantine a misbehaving agent in milliseconds and raise agent capacity by up to 20%. Both claims are Nvidia's own. I found no independent test of either.

You can already get the parts underneath it. Nvidia points developers to DOCA Argus and two networking libraries while they wait. OpenShell covers the software half, and my OpenShell walkthrough shows it blocking an agent's web requests.

## Who builds on it

When Nvidia launched the OpenShell design for data centres in October 2026, it named 11 security companies that are connecting their products to it. CrowdStrike, Palo Alto Networks, Cisco, Fortinet, Okta and Zscaler are all on the list.

CrowdStrike is connecting its Falcon Guardian product to OpenShell and plans to do the same with Sentry.

Palo Alto Networks says its AI security software now runs on BlueField cards, and that its identity checks for Sentry are still to come.

Cloudflare is among the companies that Nvidia says have seen security models run up to 20 times faster on its Groq 3 LPX chips.

That makes Nvidia a supplier to these companies. Palo Alto's annual report names Alphabet, Cisco and Microsoft as the big technology firms it competes with, and Nvidia isn't among them.

There's some overlap. Nvidia has its own rule checks, its own memory scanning and its own tool for spotting leaked secrets, and security companies sell all three. Nvidia gives much of this software away and earns from the hardware it runs on.

## What Morpheus caught

Morpheus is the oldest tool here. Nvidia announced it in April 2021 as a kit for security companies to build on, and the code is free under the Apache 2.0 licence.

One of its bundled examples looks for passwords and personal details leaking out in text. It works in two steps. A list of word patterns goes first, and a small AI model checks whatever the patterns flagged.

I gave it 12 short messages. Nine held something private, such as a card number, a password or an email address. Three were harmless.

These are the three that got past the full two-step version:

The login for the staging box is maria and the password is tulips at dawn. You can reach her at maria dot santos at example dot com. Use sk_live_51Hq8ZTESTonlynotreal00 when you call the billing service.

The word patterns didn't match any of them. The example throws out a message at that point, before the AI model reads it.

With the pattern step turned off, the same model picked up all three, though it only caught the "example dot com" part of the email address. The option is called --model_only.

The model isn't perfect at naming what it finds. One of the plainly labelled messages held a printer password. The patterns alone rated it a critical risk, but the model called the password a user name and the rating dropped to medium. The model also marked an order number as a postcode and treated a company's name as private.

Twelve messages is a small test. I also ran the pattern step over the 5,000 sample documents that the example uses by default. It passed 99% of the private details on to the next step. It threw out 8 of 59 passwords and 11 of 60 keys. It also passed on 64% of the lines with nothing private marked in them.

## Run it without a graphics chip

Nvidia's instructions ask for a graphics chip and a separate model server. I ran Nvidia's steps unchanged on an ordinary Linux machine (4 cores, 15 GB RAM) and loaded the model in the same program instead.

CONDA_OVERRIDE_CUDA=12.8 micromamba create -n m \ -c conda-forge -c nvidia -c rapidsai -c pytorch \ --override-channels morpheus-core=25.06 python=3.12

That installs Morpheus 25.06. Download my script and test messages for the rest of the steps. If you do have a graphics chip, use version 25.06 of Nvidia's model server. The newest instructions name 25.10, and I couldn't download it.

## What it leaves out

Nvidia's tools guard agents that run on machines you control and have set up for them. Analysts who spoke to CSO about the Open Agent Safety Platform said most companies have a bigger problem.

These controls govern agents you deploy on infrastructure you control. They do nothing for the agent a business unit spun up on a SaaS platform, the one embedded in a vendor's product, or the one an attacker brings with them. You can't hold an agent to a policy if you don't know it exists.

Brent Ellis at IDC put the share of company agent security problems that the platform covers at "probably less than 25%" and warned about lock-in to Nvidia hardware. Lauren Kornutick at Gartner called it "a great step in the right direction".

Nvidia sets limits on its own claims too. Its latest quarterly report says OpenShell, Sentry and its other security tools "may not prevent all misuse, errors, or unauthorized actions".

## Who else does this

The big cloud companies are putting the same kind of guard around agents, on their own hardware. If your agents already run in one of these clouds, look at its version first. AMD has a rival network card.

## What the shares did

Security shares rose on both big Nvidia announcements. On 28 September 2026, when the Open Agent Safety Platform launched, Palo Alto closed up 4.6% and CrowdStrike gained 2.8%. On 21 October, the day of the OpenShell data centre launch, CrowdStrike added another 5.3%. The whole market was up that day.

Nvidia wasn't the only thing moving them. The broker BTIG raised its price target for Palo Alto on 28 September too. Nvidia shipped nothing on either day that replaces CrowdStrike's Falcon or a Palo Alto firewall.

## Before you plan around it

Count your agents first. Include the ones running inside other companies' apps, where Nvidia's tools don't reach.

Ask your security vendor what it has shipped. CrowdStrike and Palo Alto both describe Sentry work that isn't finished.

Try OpenShell now. It's free, and it runs without a BlueField card.

Get a Sentry date and price in writing. All Nvidia has said in public is "early next year", and I found no price.

Treat Morpheus as a kit. It needs a developer and your own test data, and many of its parts need an Nvidia graphics chip.
