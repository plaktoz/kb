---
source_url: https://www.androidpolice.com/i-built-my-own-subscription-tracker-with-google-antigravity-and-never-wrote-a-line-of-code/
author: Tamizharasan Govindaraj
date: 2027-01-02
---

# I built my own subscription tracker with Google Antigravity; I never wrote a line of code

Paying a monthly fee just to track your bills makes no sense. Free Play Store trackers often push ads or logins before offering basic alerts, even as Google makes it easier to vibe code from your Android phone.

So I wondered if I could build my own app. I have never written a line of code, yet Google Antigravity on my Windows PC got an offline app called Penza onto my phone in nine tries, quirks and all.

## Setting up a blank PC to build Penza

## How Antigravity handled the missing tools for me

Getting a Windows PC ready for Android apps sounds hard when you start from zero. Antigravity saw no tools installed and downloaded OpenJDK 17, Android build files, and Gradle on its own.

Since AI tools could build something as involved as a custom Android launcher, trying a small bill tracker on my Google AI Pro plan felt doable. Without writing a single line of code, I typed out what Penza needed in plain words.

My checklist covered monthly and yearly totals, free trial warnings, custom day counts for prepaid plans, local alerts, and spreadsheet backups. That gave Antigravity a clear feature list before generating any files.

Antigravity built Penza with Kotlin and Material 3, leaving out Android's INTERNET permission so your stored bills never leave your phone.

Checking the 1.52 MB Penza-v1.0.apk file with Android's apkanalyzer tool confirmed it only requests local alerts and reboot scheduling, with no ads or trackers.

## Sideloading Penza and fixing what broke first

## Why the first working file still needed 8 quick updates

Copying the file over and tapping Install opened a Google Play Protect scan prompt, which Android shows for apps outside the Play Store. After that finished, Penza opened fine, though two layout bugs stood out right away.

On an empty Overview screen, the plus button sat over the sample-data button, and a few Settings buttons broke onto two lines. Antigravity fixed both layout mistakes in one rebuild after I sent screenshots.

Adding my December 29 test bills uncovered a calendar bug where early January bills showed up twice on Schedule. Getting the keyboard right on the Add subscription or bill screen took the longest back-and-forth.

First, a pop-up window kept the keyboard stuck open after I typed a bill name. Moving to a full-screen page caused Notes to close the keyboard by itself until Antigravity cleared a scrolling conflict.

From there, it swapped the bright teal colors for calmer slate-blue and set new bills to start on today's date. Each two-minute rebuild installed cleanly over the old app without wiping my list.

## Using Penza for real bills, free trials, and alerts

## What held up after 9 subscriptions went on the list

With nine active bills loaded, Penza totaled a $628.46 monthly average ($7,541.55 a year) and separated $296.99 still due before the month ended. A search bar and category filters also made finding single bills quick.

Tracking a 28-day prepaid eSIM ($15.00) and phone plans alongside monthly bills and a three-month Amazon Prime trial worked better than rigid store apps locked to monthly or yearly cycles.

Tapping Mark paid on YouTube TV ($45.00) exposed a gap. The bill updated its next date and slid down the list with only a brief toast message, making payment history hard to verify.

Adding a dedicated Paid tab, green Paid Dec 29 badges, and a Recently paid group on Schedule made paid bills easy to spot. Swiping down on Overview also refreshes active bill counts with a toast.

Renewal alerts worked right after I tapped Allow on the notification prompt. Tapping Check due bills right now inside Settings fired an instant alert for Spotify Duo ($16.99 due today).

Penza also supports seven currencies, Material You color matching, and offline backups inside 4.91MB of storage. Using Export JSON or Export CSV spreadsheet saved clean files to Downloads.

## Where a DIY tracker still falls short

## Manual entry, no automatic updates, and local backups

Penza only knows about the bills you remember to add. Because it stays completely offline without email or bank access, signing up for a random free trial and forgetting to log it means you will still be charged.

Typing in nine bills took only a few minutes, though anyone juggling dozens of shared expenses may miss automatic bank syncing. Skipping the Play Store also leaves app updates and phone transfers up to you.

Wanting a new tweak means going back to your Windows PC for another APK build. Switching phones also requires exporting a JSON file and importing it yourself, which heavy users may trade for a connected store app.

## Why Penza stays on my phone anyway

Even after nine tries to fix bugs, Penza stays on my phone because it handles daily bills without ads or fees. Tracking 28-day plans, free trials, and offline backups covers everything I need each week.

Penza will not replace a store app from a real developer if you want bank links and cloud sync. Still, building your own offline tool pays off when you are cutting costs, like paying for more Google storage.
