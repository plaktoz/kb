---
source_url: https://startupfortune.com/california-apps-must-now-ask-apple-and-google-for-users-age-brackets
author: Janet Harrison
date: 2027-01-01
---

# California Apps Must Now Ask Apple and Google for Users' Age Brackets

Developers who get this wrong face civil penalties of up to $7,500 for every affected child, enforced by California's Attorney General. Apps already sitting on users' devices have until July 1, 2027 in many cases, while new downloads are covered now.

Having nothing for children in your product won't keep you clear of this law. You need to know what your app does when the answer comes back as a child, and when no answer comes back at all.

Even a recipe timer has a new job in California as of Friday, January 1, 2027. The Digital Age Assurance Act, known as AB 1043, is now in force, and it tells developers to ask the operating system or app store for a user's age bracket when an app is downloaded and launched.

That's the California age verification law for apps in 2027, and the name oversells what you have to do. You aren't being asked to scan anyone's ID. You get one of four brackets: under 13, 13 to 15, 16 to 17, or 18 and over.

The catch is what you're treated as knowing once it arrives. The law says a developer who receives the signal has actual knowledge of that user's age range, even if the developer ignores it. Your signal is the main indicator of age unless you hold clear and convincing information that says otherwise, and you can't pass it to third parties for purposes the law doesn't require. Lawmakers amended the act in September through AB 1856, so a checklist written from the 2025 text is worth a second look.

The state's definition of an application covers software that runs on a computer, phone or other general-purpose device that can reach an app store or download apps. It doesn't stop at games or products aimed at kids.

On iPhone, iPad and Mac, the tool is Apple's Declared Age Range API, and you need version 27.3 or later of the operating system. Apple says age categories are shared automatically, when your app asks, for Apple Accounts created on or after January 1, 2027. A parent or guardian now has to confirm the age of anyone under 18 opening a new one.

Think about who that leaves out on day one. Nearly all of your existing California users opened their accounts before today, and Apple's promise of automatic sharing doesn't cover them.

Google's route is the Play Age Signals API, which its developer pages still label as beta. Google says California age ranges are mandatory from January 2027, and the current library is version 0.0.6. Your code has to cope with more than a neat number, because a request can come back as shared, not shared or verification required.

Don't read silence as adulthood. A missing answer tells you nothing about who's holding the phone, so treat it as unknown and decide what an unknown user can see. An app with open chat, for instance, might keep messaging off until it knows more, while a unit converter may have nothing to change at all.

## A founder's list for this week

Start by finding every place your product behaves differently by age, or should: messaging, public profiles, targeted ads, purchases. Then check that your iOS and Android builds actually request the signal at first launch, and that a refusal or an error doesn't quietly drop someone into the adult experience. Keep the bracket out of your analytics and advertising tools. If you already ask for a birthday at sign-up, write down which answer wins when the two disagree.

Older installs get more time, though less than you might hope. If someone downloaded your app before today, you updated it on or after January 1, 2026, and you haven't yet requested a signal for that user, you have until July 1, 2027. New downloads don't get that cushion.

The penalties are counted per affected child: up to $2,500 for each negligent violation and $7,500 for each intentional one. Only California's Attorney General can bring the case, so you won't face private lawsuits under this act. A few thousand dollars sounds survivable until you multiply it by every child using a popular free app.

Don't build this as a California-only patch either. Brazil already has its own rules in Apple's and Google's age tools, and Texas has one too. Alabama's law was also due to start today, but Apple has paused its rollout there, saying state rule-making is still pending. One internal age setting that can take an answer from several places, including no answer, will save you from rewriting the same screen every few months.
