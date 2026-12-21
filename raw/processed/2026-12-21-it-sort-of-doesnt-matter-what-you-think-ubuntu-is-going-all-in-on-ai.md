---
source_url: https://www.pcmag.com/opinions/it-sort-of-doesnt-matter-what-you-think-ubuntu-is-going-all-in-on-ai
author: Chris Hoffman
date: 2026-12-21
---

# 'It Sort of Doesn't Matter What You Think': Ubuntu Is Going All-In on AI

Despite sometimes negative sentiment about AI features amongst Linux users, Canonical is still trying to integrate them deeply into Ubuntu. The good news is it seems committed to doing so in the right way.

"What's the tasteful way to integrate AI with someone's desktop?" asks Jon Seager, VP of Ubuntu engineering at Canonical, during my recent interview with him about Ubuntu's approach to AI. "I don't know about you, but I don't want to chat on my desktop," he says, emphasizing that Ubuntu isn't making yet another AI chatbot.

Instead, Ubuntu is focusing exclusively on AI tools that run entirely on your PC. Myna, a system-level speech-to-text tool, is the first among those, and an AI-powered launcher is next on the docket. I share some first impressions of Myna below and can't wait to try out all of Ubuntu's forthcoming AI features, but I'm still concerned that some users will ignore these features out of principle, and that others will prefer more powerful cloud-powered models and tools.

## Myna: Ubuntu's AI Dictation That Never Leaves Your PC

Myna works in nearly every desktop app on Ubuntu. You press a shortcut, speak into your microphone, and Myna types for you. It uses Nvidia's Parakeet model by default, but it also supports OpenAI's Whisper models. Myna always runs these models entirely on your local PC, never sending your data to a cloud server.

Ubuntu's Myna isn't yet installed by default, although Canonical promotes it as the top feature of the recent 26.10 Stonking Stingray release. You can install Myna on either Ubuntu 26.04 or 26.10 by following these instructions.

Myna works similarly to the speech-to-text features in ChatGPT, Claude, and other similar apps (such as Wispr Flow). In testing, Myna did a good job of recognizing words and inserting appropriate punctuation. However, its lightweight local models aren't as reliably accurate as the more powerful cloud-based ones for the aforementioned speech-to-text solutions. In other words, you'll still need to fix some errors manually.

Seager isn't particularly concerned about speech-to-text errors, however, arguing that Myna is an upgrade over existing tools. "We've had speech-to-text for years and it's never been that accurate," he says. "I've never seen it be more accurate in as many languages as it is now." He points out that Myna simply types the words you speak directly into a text field, so you can see errors and fix them.

Myna does represent an improvement over Ubuntu's accessibility offerings, since Ubuntu never included a speech-to-text tool. However, it's not currently as compelling as Voice Access on Windows, which also works offline. For instance, unlike Voice Access, Myna doesn't let you issue voice commands or edit text with your voice. Jean Baptiste Lallement, who works on the Canonical Desktop Team, says voice commands are "outside the scope of the initial project."

## More AI Is Coming, But There's No Kill Switch

Myna is just the first of many planned AI features in Ubuntu. Seager distinguishes between "implicit AI features," such as Myna, that improve the desktop experience and "explicit AI features," such as agentic workflows, that automate tasks. Ubuntu will pursue both, but Seager sees things like Myna as the more critical of the two. In his view, agentic AI tools need further testing and planning to ensure their safety and security.

He's also clear that Ubuntu uses open-weight models that run entirely on your PC, giving you control and privacy that the Copilot experience in Windows 11 doesn't offer. Even Apple Intelligence, which uses local AI models for some tasks, calls on Apple's cloud servers (albeit private ones) for more demanding ones.

Although Ubuntu will let users turn off and uninstall AI features, the OS won't include an AI "kill switch," as Mozilla does in Firefox. "It's very hard to do that in an honest way," explains Seager, noting that users could encounter AI features on websites and install AI apps from software repositories. Still, this seems like a strange argument since Firefox also doesn't block AI on websites or in extensions when you toggle its kill switch. Instead, the browser just does its best to turn off its own AI features. It seems like Canonical just doesn't want Ubuntu's users flipping a "No AI, thanks" switch, but the Linux community will no doubt create tools to do just that.

## Next Up: An AI Launcher That Changes Your Desktop for You

Canonical engineer Didier Roche says the company is creating "a new way to interact with Ubuntu" for its next AI feature. Like Windows 11's new search box, it's a launcher with an optional AI integration. It lets you search for apps and files, and you can also direct commands to an AI model.

Canonical shared an image of an early version of the launcher (it's not yet available to try) that shows it setting a desktop wallpaper and changing the desktop theme. Again, this will work entirely with local models, and no data ever leaves your PC. That seems fine if all you want to do is change your desktop wallpaper, create calendar events, and move files around. But I fear that the launcher's underlying local models will struggle with complex tasks.

To that point, Seager tells me that cloud AI models will be an option in Ubuntu. People who want more sophisticated automation from Ubuntu's new launcher may need to connect to one of those if their PCs aren't powerful enough to run the most demanding local models.

"I think a lot of people will use cloud inference," Seager says. He expects many people will pay Claude, Google, OpenAI, or other providers for AI token usage and connect it to their Ubuntu desktops. "But I don't think we can make that a universal assumption, and I certainly don't think it should be the default."

Canonical's approach is very different from Microsoft's. Redmond continues to aggressively push the cloud-powered Copilot, making just a few local Hybrid Intelligence features available only on Copilot+ PCs. Ubuntu is designing AI features to be local-first, but still giving you the option to plug into any cloud model service you want. I prefer Canonical's approach from a data privacy standpoint, but Ubuntu is admittedly far behind Windows on AI features.

## 'In Ubuntu, We Are Saying It Is OK to Use AI'

Seager speaks as if Ubuntu has no choice but to embrace AI. "It sort of doesn't matter what you think of the technology," he explains. "It is very clear that it is going nowhere. It's also very clear that a large portion of the population wants to engage with it and finds it useful."

He says Ubuntu is giving people who want to use AI "the safest and the most pleasing experience with it." He understands some Linux distributions may choose not to use AI. "I respect that choice," he states. "It's their project. But in my project, in Ubuntu, we are saying it is OK to use AI." As Ubuntu's project governance documents explain, Canonical founder and sponsor Mark Shuttleworth is the self-appointed benevolent dictator for life, and Ubuntu is not a democracy, so this spirited statement feels consistent.

"But make no mistake: We will keep evolving Ubuntu to keep it modern and relevant, whatever that means."

"We're going to keep evolving Ubuntu to keep it modern and relevant, but give people choice along the way," continues Seager. "But make no mistake: We will keep evolving Ubuntu to keep it modern and relevant, whatever that means."

Canonical is a company with a 22-year reputation of stewarding Ubuntu, and Seager thinks the project deserves your trust. "We have a track record," he says, "and I intend to uphold the track record."

## Ubuntu Has the Right AI Plan, Now It Needs to Move Faster

I'm eager to see Ubuntu develop its user-first suite of local AI features, and I think it's offering an important alternative to macOS and Windows. However, while Myna is convenient, it doesn't feel like a generational leap for the Ubuntu desktop. It's not something that will convince anyone to switch from another desktop OS to Ubuntu, and some users are sure to seek out other Linux distros that eschew AI features entirely. The popular Linux Mint, for example, hasn't announced any plans to integrate AI features. I can appreciate Canonical's careful approach, but it needs to pick up the pace of innovation if it hopes to make Ubuntu the torchbearer for local AI on the desktop.
