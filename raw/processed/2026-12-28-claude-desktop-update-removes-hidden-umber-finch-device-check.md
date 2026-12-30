---
source_url: https://shiftdelete.net/en/claude-desktop-umber-finch-device-check-removed
author: Ender Öztürk
date: 2026-12-28
---

# Claude Desktop update removes hidden 'umber-finch' device check

Anthropic says the module was a test to catch account farms and resellers. Version 20.3155.2 no longer ships the encrypted file, which we confirmed in the Windows package.

Anthropic has shipped Claude Desktop 20.3155.2, and the hidden device-check module known as "umber-finch" is no longer in the app. The module had been scanning hardware, network and security settings on some users' computers.

The update landed on Anthropic's download server on December 28 at 03:03 GMT. That was about 33 hours after a developer published a detailed breakdown of the module.

It also came roughly seven hours after an Anthropic engineer said the test had been turned off.

## What umber-finch was

The module was uncovered by the developer behind LiteLoaderCC, an open-source plugin framework for Claude Desktop. The developer says they started digging after their own Claude accounts were banned.

The project has a stake in the issue: it ships an "Anti Check" plugin built to show these checks and the values they collect.

According to the write-up, the check only ran when the app was signed in through Anthropic's own first-party mode, and only when a remote server switch was on. Users had no setting to turn it off.

The core of the check was an encrypted file, umber-finch.bin. Its decryption key only arrived from Anthropic's server when a check started, so the inner program could not be read from the app alone.

## What it could check

The developer captured one real session on Windows version 20.3155.1 on December 25. In that session, Anthropic's server asked for 26 checks.

They then decrypted the inner program and ran it offline. It made 153 native system queries and produced a report with 136 fields.

That offline run used a test process and placeholder inputs. The developer stresses that it shows what the module could query, not what Claude actually sent to Anthropic.

The listed categories include the operating system, CPU, RAM, GPU, displays and BIOS. Language, region, time zone and country code were also on the list, along with uptime, battery and lock-screen state.

The program also looked for virtual machines and cloud servers such as AWS and Azure. It read Windows Defender, Secure Boot, TPM and BitLocker status, plus whether the PC was joined to a company domain or Azure AD.

The developer singled out two items. One counted keyboard and mouse events in the Claude window over five seconds, without recording which keys were pressed.

The other checked local listening ports. If something was listening on port 7890, the default for the Clash proxy tool and many similar apps, the report added a "Clash" label.

## What Anthropic said

Addy Osmani, who works on Claude Code at Anthropic, responded on X on December 27.

He said it was "a test on some Claude Desktop accounts to help us catch account farms and people who resell access to Claude, which is against our policy."

He added that the module "didn't read your chats" and that the test had been turned off. Anthropic will share more about how it works if it decides to make it part of its abuse prevention, he said.

## We checked the Windows packages

We pulled the two most recent full Windows packages from Anthropic's update server and read the file index of the app.asar archive inside each one, without installing either version.

In 20.3155.1, posted on December 24, the archive lists resources/umber-finch.bin at 255,597 bytes. That matches the size in the developer's report.

In 20.3155.2, the archive has no entry with "umber" or "finch" in its name.

The developer's verification record reports the same result for Windows and macOS and says no trace was found in the Linux build. We did not check the Mac or Linux builds ourselves.

The developer warns that the check could return in a later version. Anthropic has not said whether the data already collected will be kept or deleted.
