---
title: "Hacker News Front Page Roundup — December 17, 2026"
pubDate: 2026-12-17
description: "Canada's Lawful Access Act passes and Windscribe walks, a rant about Claude output tops 1,700, an iOS camera permission bypass, Dirty Wrap in every kernel since 2018, and Google locks a two-person company out of its own project."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

162 of the 500 ranked ids cleared 200 points at 13:00 PST, up from 145 yesterday. 33 are new to the archive and the other 129 are carryovers; only 20 of those moved by 20 points or more, with Anna's Archive accounting for most of the motion. What's new is new: a law passed, a project was suspended, a kernel bug got eight years of reach retroactively, and a camera handed out frames to an app it had denied.

## Tell HN: Canada just passed a bill that lets the government order surveillance built into any service — 2,407 points

**2,407 points** · 980 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50927980) · [HN discussion](https://news.ycombinator.com/item?id=50927980)

Bill C-22, the Lawful Access Act. The Tell HN post summarizes the CCLA's reading: the government can order any digital service — messaging, smart home, laptops, phones — to build surveillance capability into its products without judicial authorization, and require providers to retain metadata about users' locations, contacts, and app usage for up to six months. Orders can be issued in secret and the provider cannot tell its users. All opposition parties voted against it. OpenMedia's writeup ([1,014 points](https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake)) has the legislative detail: the House passed it December 9 rejecting the Senate's remaining safeguards — an explicit encryption ban on weakening orders, a necessity-and-proportionality requirement, and annual public reporting — while keeping one Senate amendment that lets a provider try to refuse an order that would compromise its own security. The Senate had already voted down the stronger encryption protection. Windscribe's announcement ([836 points](https://windscribe.com/blog/windscribe-is-leaving-canada/)) says C-22 became law December 16 and that it is moving its headquarters out of Canada; the company says it has fielded 671 law-enforcement data requests since 2018 and answered every one with "we don't store this."

The thread's engineering detail is the part worth stealing: mandated access is an attack surface. One commenter points at Salt Typhoon, which got into AT&T and Verizon through the CALEA wiretap systems the law made carriers build. Another notes that Canada's Supreme Court has already treated metadata as private — subscriber information in R v Spencer (2014), IP addresses in R v Bykovets (2024) — so a Charter challenge is close to guaranteed.

Worth stating the dissent, because there is one: a commenter who says he read the bill argues it is about the issuing of warrants and that CCLA and Windscribe are overselling it, with a link to the text — the thread doesn't settle that argument, and the dispute is what a Charter challenge will look like in court. And the "will they actually leave" question is real — 1Password, Tailscale, Shopify and every US company with a Canadian subsidiary are named in the thread, and only one of them has announced anything. All of this arrived in virtual silence from Canadian media until today, which is the point Yegor from Windscribe makes in the top comment: the bill was tabled in March.

## I don't want your Claude output — 1,776 points

**1,776 points** · 790 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50927814) · [HN discussion](https://news.ycombinator.com/item?id=50927814)

A text post, no link, and it is just a man yelling: people keep bombarding him with walls of Claude output, asking him to "does this make sense?" and "is there anything here we should act on?", and if you can't defend what the model wrote you shouldn't be in the conversation. It ends with "We're going in the wrong direction here." 1,776 points says the audience already agreed.

The thread turns it into something more useful than a rant. The sharpest framing is asymmetry of effort: if the sender spent 30 seconds generating and the recipient has to spend 30 minutes verifying, the model didn't do the work, it moved it. Several workplaces describe the same slide — agents wired into Slack that reply when you @ a human, which one commenter says chilled the whole org. Others report the working conventions: draft-only AI that a human edits before sending; a team agreement that "outputs are fine, but they get read by my models, not me"; flagging anything machine-written with an explicit marker. And a counterpoint that is hard to dismiss: an LLM's output isn't a facts-free artifact — it carries the value of the tokens spent, like a compiler's or a test runner's, and we only object because it looks like human prose and therefore gets judged as one.

## Own Your Phone — 1,690 points

**1,690 points** · 481 comments · [ownyourphone.org](https://www.ownyourphone.org/) · [HN discussion](https://news.ycombinator.com/item?id=50925154)

A campaign site with a specific legal ask, not a manifesto. The group is drafting a European Citizens' Initiative for binding EU law requiring three things: unconditional bootloader unlocking and relocking with custom keys (no manufacturer permission, no warranty loss), a ban on closed hardware attestations like Play Integrity that block custom ROMs, and a guarantee that devices can be maintained and updated independently of the vendor. The site's argument is that banking, government ID, and payment apps increasingly require hardware attestation, so a locked phone is the price of admission to daily life. Backers listed: KDE Eco, Murena, the E Foundation, Repair Café. Next steps are Commission review and then a million signatures.

The comments bring two real problems the site doesn't resolve. First, the security case for attestation is not fake: a cybersecurity engineer says he can't reconcile the campaign with needing to know that employees aren't on tampered devices, and asks for an alternative that isn't corporate gatekeeping. Second, people are already being locked out in smaller ways — a commenter's UK bank app stopped working because he had the FUTO keyboard installed, and another notes Apple's Measure app can't be denied camera permission at all (see the CVE section below). And the site's own registration endpoint returned HTTP 500 under the HN load, which is either ironic or a proof of concept.

## Internet Friends — 1,067 points

**1,067 points** · 227 comments · [xkcd.com](https://xkcd.com/3338/) · [HN discussion](https://news.ycombinator.com/item?id=50924121)

xkcd 3338, "Internet Friends" — atypically long, and by the thread's consensus one of the hard-hitting ones. A response post ([297 points](https://www.standingpad.org/posts/2026/12/reflections-on-xkcd-s-internet-friends/)) from someone born into the walled-garden era describes being nostalgic for a web he never used: forums and IRC that didn't require an account to read, that were niche by construction, and that were indexable so the answer was still findable a decade later.

The thread is where the memory lives. A Fallout 3 forum admin describes members aged 11 to 67, fan fiction, tabletop sessions, merchandise, two members who met and married — and none of them coming back for Fallout 4. Others point at the mechanics of what displaced them: platforms that reward being first to reply, so anything you post after the first ten minutes is unwritten; Reddit's structure being right while the conversation is gone. It's nostalgia, but the complaint has a concrete engineering property behind it: the old web's discussions were persistent, addressable, and not owned by a feed.

## Goodbye Electron: Native desktop and web on Rune — 676 points

**676 points** · 373 comments · [opencode.ai](https://opencode.ai/changelog/v2.6.0) · [HN discussion](https://news.ycombinator.com/item?id=50936753)

The OpenCode 2.6.0 changelog leads with a rewrite: Electron dropped for Rust on Rune, "up to 100× faster, as low as 40 MB CPU / 90 MB GPU in Windows Task Manager, and up to 40% smaller installers." No Chromium at launch, same app in the browser, automatic migration from v2.5.1.

A commenter went looking for the 100× and found the underlying numbers in the two PRs: first paint 556 ms on Electron vs 38.1 ms, editable/input-ready 597 ms vs 40.0 ms — about 15×, not 100×. The "100×" is presumably some other metric, and the changelog doesn't say which. That's a small fib on top of a real result. The objection that matters is accessibility: dropping Chromium drops the accessibility tree and a decade of edge cases, and the reply — "if you're going to have an LLM write native software, why not write native software" (SwiftUI, WinUI) — is the right question to ask of a Rust-Rune GUI layer that is fast partly because it's new. The context nobody says out loud: RAM prices went up this year, and "40 MB instead of 300" started sounding like a feature again.

## Tell HN: Opus 5.5 safeguards trigger when asking about Huawei GPUs and local models — 642 points

**642 points** · 299 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50933107) · [HN discussion](https://news.ycombinator.com/item?id=50933107)

The prompt is a hardware question: two Huawei Atlas300i cards, 192 GB of VRAM, what Linux drivers and what speeds. It got flagged as "Frontier AI" and routed to Opus 5, and other commenters report the same trigger silently downgrading them to Opus 4.8. A commenter reproduced it and found the flag survives a small rewording — "availability of Atlas300i for purchase" passes — which tells you it's a keyword-adjacent classifier, not a capability check.

Whatever it is, the thread is a catalogue of the same failure across unrelated work: a pentester's memory makes Opus 5.5 downgrade him to 4.8; a cancer immunotherapy project gets "safety flag reason: [bio]"; a Kindle Fire jailbreak works, then the second identical request refuses with [CYBER]; a fuzzing patch is generated and then the pull request describing it is refused. Several people say they paid annually and regret it. One commenter notes the flagged conversation is retained for two years. The technical critique isn't "safety bad" — it's that a pay-per-token tool that silently routes you to a weaker model based on subject matter makes its benchmark scores unverifiable, and that a policy enforced by an opaque classifier with no appeal path is indistinguishable from sabotage from the user's seat.

## Linux privilege escalation on every kernel from v4.20 (Dirty Wrap) — 625 points

**625 points** · 268 comments · [seclists.org](https://seclists.org/oss-sec/2026/q4/1214) · [HN discussion](https://news.ycombinator.com/item?id=50928210)

CVE-2026-145930, "Dirty Wrap", in kTLS. Any unprivileged user can overwrite the page cache of any file they can read, which is a root escalation as soon as the target is `/bin/su`. Introduced in v4.20 (December 2018) with commit d829e9c4112b, fixed in v7.4-rc6, stable fixes in 6.1.195, 6.6.165, 6.12.122, 6.18.68 and 7.3.9. RHEL 8.10 ships 4.18 with the code backported, so it is affected inside the stated range too. The exploit is deterministic on mainline 6.5+, a race you win in a second before that.

The bug is a bookkeeping cursor in kTLS record building: `splice()` splices page-cache pages into the record ring without copying, and a `send()` whose memory starts exactly where the last entry ends causes the kernel to extend the existing entry, leaving the cursor on an empty slot and the next copy wrapping into the spliced file's page cache. The container escape part is the ugly one: Ubuntu 22.04, 24.04 and SLES 16.1 on AWS load `tls` at boot or login, so it is reachable inside containers — and blacklisting the module is not enough, the mitigation is `install tls /bin/false` plus `modprobe -r bonding tls`. There's also a companion note in the thread about how the fix came together: the credits list three discoverers, with Niccolini doing the fix and the exploit and Zeng sending the first public patch — which is what happens when a bug is found by the people who get paid to find them.

## Tapping Don't Allow did not stop an app from accessing the camera on iOS — 565 points

**565 points** · 160 comments · [dbg.re](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) · [HN discussion](https://news.ycombinator.com/item?id=50924548)

CVE-2026-86990: a sandboxed app with no entitlements whose camera permission was denied got live camera frames anyway. The mechanism, per the post and a commenter's summary, is a token: `FigCaptureSourceServerCopySourceForToken` in the private CMCapture framework looks up a `sourceToken` in one global list of camera sources for every app on the device, returns the first match, and never checks that the caller owns the source. So the app requests its own source (no camera permission needed for that type), opens Apple's Measure app, which takes camera sources and gets tokens in the same monotonically allocated range, comes back, requests another token, and walks the range until one returns frames. The daemon then uses the permission stored on the *source*, which is Measure's.

Apple fixed it on 26 October 2026 (iOS/iPadOS 27.2, 26.7.2, 18.7.11, macOS 27.2 and 26.7.2, visionOS 27.2), and the post is dated December — the writeup is the disclosure, not a live exploit. Caveats that matter: the attack requires the user to return to the attacking app, and the app cannot pull itself to the foreground or capture from the background. Thread's complaint is about the indicator: a former FaceTime team member says the green dot was under the control of the app's own process, and commenters say hardware-enforced indicators only exist on the newest phones. Also: a commenter found Measure has no camera permission toggle at all, which is the same design assumption in a friendlier direction.

## Ask HN: Google disabled my company's billing mail out of the blue — 528 points

**528 points** · 205 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50936177) · [HN discussion](https://news.ycombinator.com/item?id=50936177)

A company's billing email — where every subscription and invoice lands — was disabled by Google. The recovery phone goes through an SMS loop that doesn't complete, so the appeal form can't be reached; a Google One support contact from the recovery address went nowhere; the BBB got copy-paste replies. OAuth-linked accounts are unreachable, expensive subscriptions keep charging, and the account was the one that held Gemini. The poster knows the free-account-as-business-address part was foolish and says so.

The thread is thin on fixes and heavy on pattern. Two escalation paths reported to work: the Google Workspace X account and a named Google employee who asks to be told about Gemini-related account bans. The systemic complaint: Gemini promo signups have been tripping bans for people who weren't new users, and — as several commenters point out — a paid Workspace account gets locked the same way, just more slowly. The practical advice is uniform: buy a domain, keep the mail there, export via Takeout, and treat Gmail as a login provider you don't control. Note for the calendar: California's law requiring large businesses to offer a live human by phone starts January 1, 2027.

## Mistral 5 Nano and Flash — 457 points

**457 points** · 167 comments · [mistral.ai](https://mistral.ai/news/mistral-5/) · [HN discussion](https://news.ycombinator.com/item?id=50940325)

Mistral 5 Nano (95B parameters, 7B active) and Flash (422B, 24B active), preview release, co-trained with NVIDIA's Nemotron team on the Nemotron Coalition's platform and post-trained by Mistral. The pitch is intelligence per dollar: Nano on one Hopper GPU, Flash at 40.4 on the Artificial Analysis Intelligence Index against 46.5 for Kimi K3.1 Pro and 40.4 for DeepSeek V4.1 Flash. Prices: Flash $0.21 input / $0.60 output per million tokens, Nano $0.105 / $0.30.

Three things to read past the marketing. The license is "Mistral Ecosystem Open-Weight 5", described as a modified MIT that is "free unless you are making a lot of money from them" — a revenue condition, not an OSI license, and the fine print is what matters. The cyber section is a pitch to enterprises rather than a benchmark result: 97.7%–100% refusal rates on cyber tasks, with vetting removing the safeguards for KYC'd partners. And "highest refusal rates" is being sold as a feature in the same week that HN's top threads are about refusals firing on hardware questions and immunotherapy research. The two are not contradictory — every lab is raising the wall and selling the key — but it's worth naming the business model out loud.

## Redis confirms breach: 8.4 MB of backups from 26 customer databases taken — 419 points

**419 points** · 104 comments · [redis.io](https://redis.io/blog/security-incident-redis-development-systems-122026/) · [HN discussion](https://news.ycombinator.com/item?id=50923985)

The timeline: December 13, an attacker got into a service Redis uses to manage test results; same day, a compromised access key read stored credentials; December 14, the attacker used GitHub Actions to run unauthorized code on Redis's build and test systems. Malicious workflows in internal repositories exposed credentials, including via job logs and files in temporary branches. Nine public repositories had malicious workflow files, including the ones behind Redis Search, RedisJSON and Redis Time Series in Redis 8 and Stack — so the repos that ship the add-ons are the ones that were reached. Redis disabled Actions across 208 repositories in its incident inventory, revoked the tokens, rotated three GitHub App keys, and is checking cloud keys, AI service credentials and the crates.io token for jsonpath_rs.

What the update says about the software is careful rather than reassuring: no confirmed writes or deletes in the distribution storage the attacker could read, no confirmed attacker activity in Docker Hub logs, package signing keys rotated (separate APT and RPM keys, signing in AWS KMS instead of GitHub Actions), and the Redis Cloud Terraform provider 2.21.0 published December 14 is "pending verification" against its build records. The 8.4 MB of backups come from 26 entry-level databases bought through third-party services, not the paid tiers. The instruction to act on: if you install from packages.redis.io, remove the old signing key and configure the replacement before your next install or update. The pattern — test infrastructure as the network path into CI — is not specific to Redis; it's just Redis's turn.

## Hebrew Wikipedia's Erasure of Palestinians — 408 points

**408 points** · 103 comments · [tandfonline.com](https://www.tandfonline.com/doi/full/10.1080/14623528.2026.2774869) · [HN discussion](https://news.ycombinator.com/item?id=50923220)

A Journal of Genocide Research article by Shira Klein (Chapman University), published online 13 December, CC BY-NC-ND. The primary is behind a Cloudflare challenge and would not load for me; the abstract, per search results, argues that Hebrew Wikipedia "has become a tool of erasure of Palestinians and denial of international law," tracing a "massive canon of information — or rather dis-information — that poses as encyclopedic fact" that erases Palestinian history, minimizes ethnic cleansing, legitimizes settlement expansion, and denies Israel(a) — the snippet is cut off at that point. It's a history-of-knowledge paper built on the article corpus, not on interviews.

The thread is the usual Wikipedia fight plus something more interesting: several comments were flagged and the topic spent the day hovering, which commenters noted wryly. The substantive lines are comparative — what does the same subject look like on English, Arabic, Farsi, Urdu Wikipedia — and a methodological charge from a commenter who says the author objects to Walid Khalidi's work being questioned on political grounds while dismissing Israeli historians and archaeologists for their ideological motives; if bias disqualifies a source, the rule has to cut both ways. That's a fair hit on a paper of this kind and it doesn't answer the corpus evidence. Worth reading the Hebrew article and the English one side by side rather than the 26 pages.

## Upcoming Critical PHP Security Release — 369 points

**369 points** · 232 comments · [php.net](https://www.php.net/archive/2026.php) · [HN discussion](https://news.ycombinator.com/item?id=50925121)

PHP's security team announced an out-of-band release for 17 December, 14:00–14:30 UTC, with the highest severity rated CRITICAL. The release landed: PHP 8.2.37, 8.3.38, 8.4.29, 8.5.14 and 8.6.1. The qualifier in the announcement is the one to read closely — the critical issues "require either non-default configuration or uncommon setups" — which is the standard hedge and not a reason to wait. A separately submitted advisory ([200 points](https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp)) covers CVE-2026-128988, a shell-escaping bypass in legacy charset handling that ends in command injection.

The thread's complaint is about the process: an announce-only security release with no details means you patch blind, and the same four-week cycle has now produced several of these. The counterargument is that pre-announcing details in a CRITICAL release is how you get exploited in the gap. Both are true; the practical note is that 8.2 is still receiving security fixes, so the upgrade treadmill has no exit for anyone running old code.

## Gemini Live 1 and Gemini Live Duplex 1 — 356 points

**356 points** · 140 comments · [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) · [HN discussion](https://news.ycombinator.com/item?id=50925298)

Two models: Gemini Live 1 upgrades the production audio model, and Gemini Live Duplex 1 is the full-duplex one — it can talk, listen, and see through the camera at once, with barge-in that doesn't wait for a turn boundary. Both are in AI Studio today; Live 1 is in the Gemini app. Numbers from the thread rather than the announcement: Duplex runs about $6/hour in practice, and Live 1 is priced like Gemini 4 Live with caching, so it's an in-place upgrade rather than a new price.

The demos are good and the caveats come from the people who tried them: a commenter reports the audio in AI Studio lagging several sentences behind the on-screen transcript, which he says makes the conversation feel broken (UI bug or model, unknown), and someone demonstrated the classic speaker-mode loop where Gemini talked to itself. The business question is cost — $6/hour is fine for a demo and wrong for anything ambient — and the design question is whether full-duplex matters when the interruption handling is worse than GPT's live model, as one commenter claims. A chunk of the thread is about whether this is good for children to grow up with. That's not an argument, but it's the reaction Google should expect by now.

## Google suspended our whole GCP project on a suspected Gemini terms violation — 354 points

**354 points** · 169 comments · [canarics.com](https://canarics.com/blog/google-suspended-our-gcp-project) · [HN discussion](https://news.ycombinator.com/item?id=50938539)

A two-person company in Riga runs voice agents that answer phones for car parks and garages; a driver at a closed barrier calls the number and the agent opens the gate. At 1:57 a.m. on December 14 Google emailed to say the GCP project was suspected of violating Section 17 of the AI/ML terms — build a competing product, or reverse-engineer the service — and suspended the whole project, not the Gemini API. Every service returned `CONSUMER_SUSPENDED`: Cloud Run, Firestore, Firebase Auth and Hosting, Cloud Storage, Vertex AI, Scheduler, Secret Manager. Nobody was at a barrier for six hours.

The rebuild was improvised and fast: by 08:12 a container was running in Azure, the Firestore emulator was in production, gate access lists were reconstructed from the Excel sheets clients had sent, and a year of AI coding assistant session logs turned out to be the backup of the import scripts. Firebase Auth could not be exported, so logins were rebuilt as email codes. Billing was reconstructed from the inbox. What stayed gone: months of call history, contacts, calendar integration. A commenter notes the section 17 text they'd read was about competing products and reverse engineering, and nobody — including the author — can find the actual reason; two hours after the post hit HN, a human from Google wrote and restored the project. The lesson printed on the page is the best sentence any of today's stories produced: a backup in the same account protects you from yourself, not from the provider.

## Claude Conjectures — 335 points

**335 points** · 184 comments · [anthropic.com](https://www.anthropic.com/conjectures) · [HN discussion](https://news.ycombinator.com/item?id=50938868)

Anthropic says its molecular-biology team ran teams of Claude agents over public genomics and protein data for two months, produced tens of thousands of candidate discoveries, and is publishing several hundred as an open catalog of "conjectures" — claims with evidence, not yet confirmed by experiment — plus up to $100 million in grants for researchers to test them (the thread quotes $120,000 per award). Examples: genetic codes read eight letters at a time rather than three, a previously overlooked gene active in the human brain, naturally occurring gene editors, an RNA splicing pattern possibly linked to postviral autoimmune disease, a new family of shark olfactory receptors. Anthropic says preliminary in-house lab evidence supports four, including a bacterial enzyme that has puzzled researchers for 50 years.

The skepticism in the thread is the good kind. "Geniuses in a data center" don't do biology — the bottleneck is wet labs, and 2026 is the year fields with no physical infrastructure (code, security, math) moved. An ex-bench-scientist says the grant size is too small for that class of experiment and the reviewer load too high. Another looks at the incentive straight on: $100 million to validate who can produce actionable biological ideas is money spent proving the model's value, not charity, and the accompanying paper mentions patent filings. None of that makes the list wrong. It does mean the catalog's quality will be decided by whether the misses are disclosed, and the post doesn't say.

## 2027 is prime year — 311 points

**311 points** · 84 comments · [community.wolfram.com](https://community.wolfram.com/t/2027-is-prime-year/28811) · [HN discussion](https://news.ycombinator.com/item?id=50877720)

A Wolfram Community note by Anton Antonov that 2027 is prime and nicer than that: a safe prime (2 × 1013 + 1 with 1013 prime), twinned with 2029 (next pair 2081/2083), the 307th prime with 307 itself prime, the sum of 15 and of 25 consecutive primes, and — because 2027 ≡ 3 mod 4 — not a sum of two squares. The comment thread does the rest: 2025 was the only perfect square year most of us will ever see (45², also the sum of the first nine cubes), prime years this century run 2003, 2011, 2017, 2027, 2029, 2039…, the last 13 years had no prime at all until 2017, and one commenter points out the funniest use of this: olympiad problem setters love the current year, so "there are 2027 balls arranged in a circle" is about to mean something.

## Condemn Alpöge and Anthropic's anti-scientific behavior — 296 points

**296 points** · 317 comments · [proofsandprompts.com](https://proofsandprompts.com/2026/12/16/condemn-alpoge-and-anthropics-anti-scientific-behavior/) · [HN discussion](https://news.ycombinator.com/item?id=50930674)

A blog post, plus a linked video, arguing that Levent Alpöge and Anthropic have behaved anti-scientifically around the claimed Riemann Hypothesis proof: 17 million lines of Lean output later reduced by others to about 70,000 lines, a dump released fast rather than simplified, accusations that OpenAI stole "his" work, and a pass of programmatic renaming before release that the post reads as Anthropic controlling the output. The thread is pointed in both directions — people who think the author is running a witch hunt on a person who works under corporate constraints and has been getting death threats, and people who think a proof presented as a 17M-line pile is not a proof of anything anyone can check.

The disagreement underneath is about norms that didn't exist a year ago: who gets credit when a model generates the proof, whether a public dump with a timestamp counts as priority, how hidden text in a 17-million-line file could be stripped, and who gets to be named as an author. Much of the thread is about conduct — death wishes, pile-ons — and the rest splits on whether 17 million lines of Lean with a timestamp is an artifact the field can use. The substantive claim in the post, that verification is being skipped in the rush to priority, is not answered, only argued about. Read it next to Claude Conjectures: same company, same week, opposite methodology, and both of them asking mathematics to accept a new kind of artifact.

## What's using all my System Data on iOS? — 292 points

**292 points** · 89 comments · [sebastian.io](https://sebastian.io/blog/tracking-ios-storage-system-data) · [HN discussion](https://news.ycombinator.com/item?id=50921498)

On an iPhone 14 Pro stuck on iOS 18, System Data grows from ~10 GB to ~50 GB every four months, and the only fix has been a backup, factory reset, and restore. The post explains how to actually see what's in it: install Apple's "Disk Space Diagnostics (FSMetadata)" logging profile from the developer feedback-assistant page (any Apple ID, no $99), trigger the snapshot from Settings > Privacy & Security > Analytics & Improvements, then pull the log with `pymobiledevice3 crash pull -m 'FilesystemMeta*'` and read the `.fslisting` files. Not a developer tool in any documented sense; just a profile that writes up the filesystem, and the author says every LLM he asked insisted it wasn't possible.

Comments add the useful parts: a commenter found Instagram holding tens of gigabytes of cached reels that iOS filed under System Data; another notes APFS snapshots make "free space" nebulous to begin with; another says the Feedback-app variant generates the report but won't let you share it. That an undocumented profile is the way to answer "what is using my storage" — on the device with the biggest gross margins in the industry — is the whole story.

## Spotify Shocked to Learn Someone Else Distributing Music Without Paying Artists — 241 points

**241 points** · 122 comments · [bloatberg.com](https://bloatberg.com/2026/12/17/spotify-shocked-to-learn-someone-else-distributing-music-without-paying-artists) · [HN discussion](https://news.ycombinator.com/item?id=50937717)

A satire site (Bloatberg) doing an Onion on Spotify: "There is a right way and a wrong way not to pay artists… The right way involves licensing agreements, a public listing, and a royalty threshold of 1,000 streams per track per year, below which the artist is paid in exposure. Anna's Archive skipped every one of those steps." The tell is that the byline is "Policy Correspondent, Brussels" and the share button is captioned "Anyone can read it. They could always read it. There is no paywall. It just felt right to have this button."

The thread is split, and that's the interesting part: a working musician with ~100k monthly listeners says the "Spotify doesn't pay" line is wrong for independent artists and the real extraction is in label deals; another cites Spotify paying ~70% of revenue to rights holders; others didn't realize it was satire and argued with it. Satire landing on the front page is usually a test of what readers already believe, and this one passed by a wide margin. It also, accidentally, arrived the day after Anna's Archive went down and the Spotify catalogue was named in that thread as the reason — which is either a coincidence or a very good joke.

## Also new, below the sections

- **[PgBouncer 1.26.2 fixes 10 CVEs, including login with the password 'MD5'](https://www.pgbouncer.org/changelog.html#pgbouncer-126x)** · 286 points · 87 comments · [pgbouncer.org](https://www.pgbouncer.org/changelog.html#pgbouncer-126x) — the headline bug: when `auth_query` returned a NULL password, PgBouncer 1.6.0 through 1.26.1 stored the string `md5` as that user's password and then accepted `md5` as a valid password; with the default query that hits roles whose password has expired. Plus nine more: an HBA rule mixup for replication connections, empty-password SCRAM logins, a double-free on OOM during `Parse`, a cross-pool packet leak, a 45-byte stack overflow from a long SCRAM nonce, and a use-after-free after `KILL`.
- **[FreeBSD 15.2](https://www.freebsd.org/releases/15.2R/relnotes/)** · 246 points · 68 comments · [freebsd.org](https://www.freebsd.org/releases/15.2R/relnotes/) — release notes; kernel now built with `-fstack-protector-strong` by default, boot loader recognizes ELF constructor sections, new `rge(4)` driver, plus the usual security and errata roll-up.
- **[Decoupling the Unix Dynamic Linker from the C Library](https://arxiv.org/abs/2612.23815)** · 240 points · 93 comments · [arxiv.org](https://arxiv.org/abs/2612.23815) — Rui Ueyama and Takahiro Shinagawa define a small interface between loader and libc — loader owns mapping, symbol resolution, TLS; libc owns the rest — reorganize glibc, musl and FreeBSD libc around it without ABI changes, and build a new loader that works with all three, including a whole-program analysis at load time for control-flow protection.
- **[New DeepSeek Flash beats Sonnet 5.5 and GPT-6 Astra on our coding benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)** · 233 points · 96 comments · [requesty.ai](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark) — 129 tasks from Requesty's own Go backend, hidden tests: DeepSeek V4.1 Flash 1214 solved 113 (87.6%), tied fourth of 36 with Sonnet 5.5 and GPT-6 Astra, at $14.86 for the whole run, $0.13 per solved task versus 7.7–30× that for the three above it. Requesty sells model routing; the harness is identical across models, which is the fair part.
- **[Muse Ember 1.1](https://dev.meta.ai/models/muse-ember)** · 224 points · 91 comments · [dev.meta.ai](https://dev.meta.ai/models/muse-ember) — Meta's smallest multimodal model, pitched at high-volume agent subtasks, with Box and Cline testimonials in place of benchmarks.
- **[$799-a-month water heater uses two RTX 4090s to heat your shower and run AI](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html)** · 218 points · 225 comments · [techspot.com](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html) — Superheat's I2C: two liquid-cooled 4090s, a 9950X3D, 128 GB of DDR5 and 6.5 TB of NVMe in a 50-gallon tank capped at 140°F; the company projects up to $600/month in GPU rental income against the $799 rent, on a $4,000 refundable deposit. There is a backup heater, for when inference demand dries up.
- **[Typography of Neon Genesis Evangelion (2019)](https://fontsinuse.com/uses/28760/neon-genesis-evangelion)** · 204 points · 35 comments · [fontsinuse.com](https://fontsinuse.com/uses/28760/neon-genesis-evangelion) — Peiran Tan's Fonts In Use piece on NGE's title cards and its Matisse-derived lettering; a 2019 post resurfaced.
- **[Xorg-Server 26.1.0](https://lists.x.org/archives/xorg-announce/2026-December/003775.html)** · 202 points · 161 comments · [lists.x.org](https://lists.x.org/archives/xorg-announce/2026-December/003775.html) — the non-Xwayland X servers release, xorg, Xephyr, Xnest, Xvfb, Xwin and Xquartz together; comments are mostly about whether anyone still ships it.
- **[Show HN: AMDA – Run CUDA Binaries on AMD GPUs Without ROCm](https://github.com/cleett/amda)** · 200 points · 59 comments · [github.com](https://github.com/cleett/amda) — a clean-room GPU runtime and compiler in `std`-only Rust; point `LD_LIBRARY_PATH` at it or wrap a command with `amda-run` and unmodified CUDA, cuBLAS, NCCL and NVML binaries go through `/dev/kfd`. Verified by the author on CDNA3 (MI300X/MI325X) and by testers on RDNA3/3.5.

## Still on the page

129 of the 200+ stories were already in the archive. Only twenty moved by 20 points or more, and none lost points. Every repeat is below, sorted by movement:

| Story | Last | Dec 17 |
| --- | --- | --- |
| [The end of Anna's Archive](https://annas-archive.gl/) | 1,051 (12-16) | 3,827 (+2,776) |
| [AI undermines decades of research on effective problem solving](https://www.fast.ai/posts/2026-12-09-problem-finding/) | 221 (12-16) | 605 (+384) |
| [Opensky – Open-source alternative to OpenAI Skydive](https://github.com/saadkamal/opensky) | 315 (12-16) | 588 (+273) |
| [Allstate has been attacked almost continuously by AI tools](https://www.allstate.com/serviceupdate) | 325 (12-16) | 548 (+223) |
| [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) | 549 (12-16) | 735 (+186) |
| [Micron and Apple expand partnership with American-made memory](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) | 343 (12-16) | 516 (+173) |
| [Google to pay $1B, let schools opt out of AI mode in FTC settlement](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/) | 458 (12-16) | 617 (+159) |
| [We call upon Congress to protect open source and open-weight A.I.](https://openintelligence.foundation/protect-open-models/) | 1,140 (12-16) | 1,217 (+77) |
| [Volumetric clouds in WebGL 2, rendered in real time in the browser](https://cloud-lab-lovis.vercel.app) | 413 (12-16) | 484 (+71) |
| [I figured out how to handle cell phones in my classroom](https://jaywamsted.substack.com/p/i-dont-want-to-brag-but-i-solved) | 609 (12-16) | 661 (+52) |
| [Ubiquiti Introduces UniFi Remote and Hardware KVM](https://blog.ui.com/article/introducing-unifi-remote) | 250 (12-16) | 302 (+52) |
| [Researcher releases iOS zero-day after no response from Apple](https://github.com/lostfnm/hotd0g) | 2,465 (12-16) | 2,506 (+41) |
| [Rtings discovers TV firmware mentioning their name, used to cheat during testing [video]](https://www.youtube.com/watch?v=1Lka-hNXP74) | 980 (12-16) | 1,021 (+41) |
| [Elliptic Curve Discrete Logarithms in L[1/2] Time](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) | 252 (12-16) | 290 (+38) |
| [openpilot 1.0](https://blog.comma.ai/openpilot1.0/) | 1,085 (12-16) | 1,121 (+36) |
| [Lutnick Demanded a 15% Stake in Samsung Before Last Year's U.S.-S.Korea Summit](https://www.ft.com/content/7113f4f7-7e41-493f-be6a-20a53878bc6b) | 388 (12-16) | 424 (+36) |
| [AI attack tools are making margin calls on tech debt](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/) | 484 (12-16) | 516 (+32) |
| [AI was cheap until we couldn't work without it](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/) | 371 (12-16) | 402 (+31) |
| [Myths of Maths: The Golden Ratio](https://plus.maths.org/myths-maths-golden-ratio) | 212 (12-16) | 239 (+27) |
| [North Korea behind 83% of global crypto theft in 2026, report says](https://www.upi.com/Top_News/World-News/2026/12/16/North-Korea-crypto-theft-2026-83-percent-hacking-Binance/8841797409775/) | 310 (12-16) | 336 (+26) |
| [Go Contributions in the LLM Era](https://go.dev/blog/llm-era) | 507 (12-16) | 526 (+19) |
| [Ask HN: How do I stop getting dumber](https://news.ycombinator.com/item?id=50906074) | 650 (12-16) | 668 (+18) |
| [Ask HN: Are you using your co-workers vibecoded tools?](https://news.ycombinator.com/item?id=50908326) | 408 (12-16) | 424 (+16) |
| [Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) | 601 (12-16) | 613 (+12) |
| [Hospital closures cut patient mortality by shifting patients to better hospitals](https://www.aeaweb.org/articles?id=10.1257/aer.20231366) | 209 (12-16) | 220 (+11) |
| [DeepSeek-v4.1-Flash-1214](https://api-docs.deepseek.com/zh-cn/updates/) | 2,356 (12-16) | 2,366 (+10) |
| [Skydive](https://openai.com/index/meet-skydive/) | 1,688 (12-16) | 1,697 (+9) |
| [GPT-6.3 Astra is a beast at video creation and 3D modeling](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) | 939 (12-16) | 948 (+9) |
| [Privacy and Security Notice: Health100 Personal Health Records Privacy Policy](https://www.health100.com/phr_privacy_policy) | 402 (12-16) | 410 (+8) |
| [ZRuby: A Ruby Implementation in Zig](https://github.com/tenderlove/zruby) | 292 (12-16) | 300 (+8) |
| [How Diplomats See the World](https://asteriskmag.com/issues/15/how-diplomats-see-the-world) | 968 (12-16) | 974 (+6) |
| [Ask HN: How do you deal with AI anxiety?](https://news.ycombinator.com/item?id=50890747) | 676 (12-16) | 682 (+6) |
| [Principles of Loop Engineering](https://jonathannen.com/principles-of-loop-engineering/) | 579 (12-16) | 585 (+6) |
| [Ask HN: Is Hacker News getting slower?](https://news.ycombinator.com/item?id=50910683) | 280 (12-16) | 286 (+6) |
| [The Anthropic and OpenAI SDKs blew up my Go binary size by 75 MB](https://jo3-l.dev/posts/chonky-sdk/) | 243 (12-16) | 249 (+6) |
| [No home](https://ethanmarcotte.com/wrote/no-home/) | 548 (12-16) | 553 (+5) |
| [Evangelion UI](https://www.ff.bio/ui/evangelion) | 1,087 (12-16) | 1,091 (+4) |
| [MacBooks can feel what you type: read keystrokes from the built-in motion sensor](https://github.com/ds-kimi/keytremor) | 467 (12-16) | 471 (+4) |
| [The tech industry is discarding fifty years of software engineering wisdom](https://slissner.com/posts/has-the-tech-industry-just-gone-mad/) | 208 (12-16) | 212 (+4) |
| [Tell Congress: No ID Checks for Open Models](https://osaidefense.org/campaigns/stop-the-trace-act/) | 560 (12-16) | 563 (+3) |
| [Ask HN: What are your favorite niche books?](https://news.ycombinator.com/item?id=50865757) | 496 (12-16) | 499 (+3) |
| [Disappearing White Christmas](https://www.adriankrebs.ch/blog/white-christmas/) | 481 (12-16) | 484 (+3) |
| [Ask HN: Best podcasts of 2026?](https://news.ycombinator.com/item?id=50876124) | 474 (12-16) | 477 (+3) |
| [I got hacked and now treat local security with more care](https://mrlokans.work/posts/towards-a-more-secure-local-environment/) | 430 (12-16) | 433 (+3) |
| [Ask HN: What are you working on? (December 2026)](https://news.ycombinator.com/item?id=50880426) | 379 (12-16) | 382 (+3) |
| [Wait till AI turns its attention to papers in the humanities and social sciences](https://twitter.com/paulg/status/2132515722815316160) | 334 (12-16) | 337 (+3) |
| [NIH director says "Havana syndrome" research was manipulated, unethical](https://arstechnica.com/health/2026/12/nih-director-says-havana-syndrome-research-was-manipulated-unethical/) | 264 (12-16) | 267 (+3) |
| [Simulating iOS and Android](https://peachsim.com/why) | 257 (12-16) | 260 (+3) |
| [Show HN: Grad – open-source post-training stack for developers](https://github.com/gradiated/grad) | 228 (12-16) | 231 (+3) |
| [Algorithmic wage experiments destabilize nursing](https://ainowinstitute.org/publications/research/same-gig-different-pay) | 227 (12-16) | 230 (+3) |
| [Spanish court has ordered Proton to comply with LaLiga's request and block sites](https://twitter.com/ProtonVPN/status/2132843995231666445) | 219 (12-16) | 222 (+3) |
| [Kill Your Darlings: Your Network Edge Needs to Go](https://taggart-tech.com/edge/) | 215 (12-16) | 218 (+3) |
| [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | 1,777 (12-16) | 1,779 (+2) |
| [Is your son an open source AI hacker?](https://trustmebrocertificateauthority.com/doc/cs/security/2026-12-10-treginaldgibbons-isyoursonanopensourceaihacker.html) | 1,166 (12-16) | 1,168 (+2) |
| [Stop the STOP CSAM Act](https://blog.cryptographyengineering.com/2026/12/11/stop-the-stop-csam-act/) | 1,039 (12-16) | 1,041 (+2) |
| [Permission received from Arm to keep running this site](https://arm.jonpalmisc.com/?date=20261214) | 950 (12-16) | 952 (+2) |
| [Ask HN: What are you optimistic about?](https://news.ycombinator.com/item?id=50872798) | 705 (12-16) | 707 (+2) |
| [Linux for M4 Macs with Vulkan 1.4; M5 Launch Imminent; Gravity Linux Release](https://gravitylinux.org/blog/m4-release/) | 665 (12-16) | 667 (+2) |
| [Gemini Agent](https://gemini.google/overview/agent/) | 632 (12-16) | 634 (+2) |
| [Young viewers are losing interest in AI-made content](https://kidscreen.com/2026/05/04/report-young-viewers-are-rapidly-losing-interest-in-ai-made-content/) | 585 (12-16) | 587 (+2) |
| [Technical Review at Oxide](https://rfd.shared.oxide.computer/rfd/0801) | 511 (12-16) | 513 (+2) |
| [I cut GTA Online loading times by 70% (2021)](https://nee.lv/2021/02/28/How-I-cut-GTA-Online-loading-times-by-70/) | 415 (12-16) | 417 (+2) |
| [Engineered fabric cools skin by up to 12°C in extreme heat](https://www.kaust.edu.sa/en/news/engineered-fabric-cools-skin-by-up-to-12-degrees-celsius-in-extreme-heat) | 317 (12-16) | 319 (+2) |
| [How to get P-384 certificates from Let's Encrypt](https://sslboard.com/blog/p384-certificates-lets-encrypt.md/) | 271 (12-16) | 273 (+2) |
| [GPUI Kit 1.0](https://github.com/longbridge/gpui-kit/releases/tag/v1.0.0) | 252 (12-16) | 254 (+2) |
| [GitHub Sponsors is still not paying thousands of dollars to open source devs](https://tadhglewis.dev/github-sponsors-not-paid/) | 1,775 (12-16) | 1,776 (+1) |
| [OpenFace – A permanent archive for open-source AI models](https://openface.co/) | 1,011 (12-16) | 1,012 (+1) |
| [Search smuggling: AI rigs its research to prove its point](https://www.danshapiro.com/blog/2026/12/search-smuggling/) | 789 (12-16) | 790 (+1) |
| [I found re-used images in Alzheimer's papers](https://science.caseyhandmer.com/alzheimers/) | 772 (12-16) | 773 (+1) |
| [Qwen-SVG](https://github.com/QwenLM/Qwen-SVG) | 767 (12-16) | 768 (+1) |
| [HashiCorp HCP Terraform is still down after the weekend](https://status.hashicorp.com) | 720 (12-16) | 721 (+1) |
| [AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors](https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/) | 704 (12-16) | 705 (+1) |
| [First steps on a new server](https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/) | 639 (12-16) | 640 (+1) |
| [I’m leaving Canonical and planning to support open source software in Namibia](https://vurt.org/articles/leaving-canonical/) | 622 (12-16) | 623 (+1) |
| [Google Antigravity CLI: 287 GB written in ~3.5h for a 25 MB background task log](https://github.com/google-antigravity/antigravity-cli/issues/1641) | 548 (12-16) | 549 (+1) |
| [GPT-6.3 Astra is 1 point behind Claude Fable 5.2 at ~4x lower cost per task](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) | 530 (12-16) | 531 (+1) |
| [TableTop-Beamer: Atmospheric projection mapping for tabletop board games](https://github.com/McFredward/TableTop-Beamer) | 416 (12-16) | 417 (+1) |
| [Show HN: I built a retro game console for my kids](https://simedw.com/2026/12/10/skiva-retro-console/) | 413 (12-16) | 414 (+1) |
| [MediaTek AP driver: WPA2/WPA3 auth bypass, SAE key recovery, pre-auth DoS, more](https://www.openwall.com/lists/oss-security/2026/12/12/5) | 402 (12-16) | 403 (+1) |
| [Apple's password reset was offline with error 503](https://iforgot.apple.com/) | 394 (12-16) | 395 (+1) |
| [Ask HN: Technical books for learning AI?](https://news.ycombinator.com/item?id=50854831) | 376 (12-16) | 377 (+1) |
| [Notes on the TRACE Act](https://neilmacintyre.com/posts/trace-act/) | 353 (12-16) | 354 (+1) |
| [CVE-2026-146431: Dropbear SSH Timing Leak Allows Extraction of Ecdsa Private Key](https://nvd.nist.gov/vuln/detail/cve-2026-146431) | 333 (12-16) | 334 (+1) |
| [Deterministic BitTorrent Infohashes for Open-Weight Models](https://github.com/pirateface/pirateface_cli/blob/main/docs/PACKING_SPEC.md) | 324 (12-16) | 325 (+1) |
| [Unauthorized access to the information system of France's Ministry of Finance](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/) | 310 (12-16) | 311 (+1) |
| [US cybersecurity firm Kryptos Logic provided code which powered Predator spyware](https://www.lighthousereports.com/investigation/hidden-exploits/) | 300 (12-16) | 301 (+1) |
| [Acorn Computers co-founder Chris Curry dies aged 80](https://www.bbc.co.uk/news/articles/cw62p1pevy79o) | 289 (12-16) | 290 (+1) |
| [Google Fi adds Verizon as a second 5G network](https://blog.google/products-and-platforms/products/google-fi-wireless/super-network/) | 278 (12-16) | 279 (+1) |
| [Lean is cool, but have you heard of Dafny?](https://gavinray97.github.io/blog/lean-is-cool-but-have-you-heard-of-dafny) | 271 (12-16) | 272 (+1) |
| [Crush v1.0](https://github.com/charmbracelet/crush/releases/tag/v1.0.0) | 265 (12-16) | 266 (+1) |
| [Evolution strategies at scale: LLM fine-tuning beyond reinforcement learning](https://arxiv.org/abs/2509.24372) | 231 (12-16) | 232 (+1) |
| [Show HN: No Slop UI](https://no-slop-ui.dev/) | 219 (12-16) | 220 (+1) |
| [Artex: AI autonomous penetration testing system](https://github.com/BaaRai/ARTEX) | 217 (12-16) | 218 (+1) |
| [Where we live, and where we don't](https://wherewelive.bogachev.fr/) | 215 (12-16) | 216 (+1) |
| [US govt and frontier AI labs plotting to kill off open-weight AI models?](https://twitter.com/franzbruckhoff/status/2130839147124519241) | 987 (12-16) | 987 (+0) |
| [Attention really is all you need](https://nickalexander.org/attention-really-is-all-you-need.html) | 851 (12-16) | 851 (+0) |
| [GitLab pushes a prompt injection to every instance](https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/) | 784 (12-16) | 784 (+0) |
| [MSNightmare, researcher who disclosed 14 Windows zero days, reportedly dead](https://blog.projectnightcrawler.dev/posts/2026-12-10-yes-he-is-indeed-gone-and-it-is-difficult-to-process/) | 648 (12-16) | 648 (+0) |
| [The abc conjecture [pdf]](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) | 634 (12-16) | 634 (+0) |
| [Bring back netbooks please](https://jetgirl.art/bring-back-netbooks-please/) | 606 (12-16) | 606 (+0) |
| [Gemini Transcribe 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/) | 591 (12-16) | 591 (+0) |
| [A Statement from Cryptography Researchers](https://cryptography-letter.ai) | 581 (12-16) | 581 (+0) |
| [Portable Markdown – A PDF Alternative](https://portablemarkdown.com) | 580 (12-16) | 580 (+0) |
| [Cat Petting Simulator](https://pet-the-cat.pages.dev/) | 551 (12-16) | 551 (+0) |
| [Claude suspected I was removing DRM from Kindle books I own and shut itself down](https://twitter.com/jcenters/status/2131159012800626885) | 532 (12-16) | 532 (+0) |
| [Detecting unreported random number generation in scientific papers](https://moreisdifferent.blog/p/detecting-random-number-generator) | 530 (12-16) | 530 (+0) |
| [Compromising Global Passport, Visa and Immigration Systems](https://eaton-works.com/2026/12/10/god-mode-at-the-border/) | 520 (12-16) | 520 (+0) |
| [Apple Store subscription trial sign-ups](https://consumerrights.wiki/w/Apple_Store_subscription_trial_sign-ups) | 493 (12-16) | 493 (+0) |
| [The extended Riemann hypothesis](https://math.mit.edu/~drew/erh/) | 489 (12-16) | 489 (+0) |
| [Jank is being renamed to ClojureNative](https://jank-lang.org/blog/2026-12-11-clojurenative/) | 467 (12-16) | 467 (+0) |
| [The SØPHIA Android app can spot undercover cop cars using WiFi and Bluetooth](https://www.thedrive.com/news/your-phone-can-spot-undercover-cop-cars-for-you-using-wifi-and-bluetooth) | 453 (12-16) | 453 (+0) |
| [AI is writing the equivalent of the public internet every 15 days](https://www.sid.ai/research/llm-output-vs-human-text) | 452 (12-16) | 452 (+0) |
| [I turned my hometown into a 144 km² open world by talking to an old Echo Dot](https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/) | 420 (12-16) | 420 (+0) |
| [Cosmopolitan v5.0](https://github.com/jart/cosmopolitan/releases/tag/5.0.0) | 412 (12-16) | 412 (+0) |
| [The vulnerability flood is 40 years of technical debt [pdf]](https://spaf.cerias.purdue.edu/pers/Spafford-DontBlameTheAuditor-preprint.pdf) | 410 (12-16) | 410 (+0) |
| [Memory safe C and C++, checked at compile time](https://safe-c-project.github.io/) | 354 (12-16) | 354 (+0) |
| [Installing PWA just became way easier](https://blogs.windows.com/msedgedev/2026/12/10/making-the-web-a-better-place-to-discover-and-install-apps/) | 335 (12-16) | 335 (+0) |
| [Service Degradation on Microsoft 365](https://status.cloud.microsoft/#2026-12-14) | 322 (12-16) | 322 (+0) |
| [Opus and Sonnet keep breaking written rules in skills](https://ajaychavda.com/blog/turn-off-superpowers-frontier-models) | 309 (12-16) | 309 (+0) |
| [Don McLean has died](https://apnews.com/article/don-mclean-dead-american-pie-095dd9178ebf867f1994e44b65100dfa) | 300 (12-16) | 300 (+0) |
| [Seagate has sold out all of next years HDD supply, raising prices to test demand](https://www.tomshardware.com/pc-components/hdds/seagate-has-sold-out-all-of-next-years-hdd-supply-keeps-raising-prices-to-test-demand-and-still-hasnt-hit-a-price-ceiling-margins-surge-from-20-percent-to-60-percent-amid-14-quarter-shortage) | 294 (12-16) | 294 (+0) |
| [Critical security update in Home Assistant 2026.12.2](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/) | 286 (12-16) | 286 (+0) |
| [Global Azure Outage](https://azure.status.microsoft/en-us/status) | 270 (12-16) | 270 (+0) |
| [Rust Needs to Decentralize](https://jyn.dev/rust-needs-to-decentralize/) | 263 (12-16) | 263 (+0) |
| [Ancient DNA shows no sign of modern dog breeds until the Middle Ages](https://arstechnica.com/science/2026/12/europes-dog-breeds-can-be-traced-back-to-the-middle-ages/) | 230 (12-16) | 230 (+0) |
| [Native macOS on OnePlus Pad 2 Pro](https://github.com/yzddmr6/onepluspad-2pro-macos/blob/main/README.en.md) | 222 (12-16) | 222 (+0) |
| [Extracting Smart Home Device Firmware with Electromagnetic Fault Injection](https://github.com/vegantransistor/BoschSmartHome/blob/main/P2/README.md) | 211 (12-16) | 211 (+0) |
| [Programming Vehicles in Games](https://wassimulator.com/blog/programming-vehicles-in-games) | 211 (12-16) | 211 (+0) |
| [A guide through civil court for people who show up alone](https://free.law/justice-initiatives/litigant-portal/) | 210 (12-16) | 210 (+0) |

## Throughline

Today's front page is mostly about lockouts, and none of them broke anything. A Canadian law lets a minister order a company to build a surveillance capability into its product and forbids the company from saying so. A frontier model silently downgrades a paying customer to a weaker one because his prompt contained the name of a Huawei GPU. Google suspends a whole project — database, logins, secrets, website — on a *suspected* terms violation in the middle of the night, and the appeal form is a text box. An app's camera permission reads `denied` while the camera daemon hands over frames because it looks the permission up on a different object. A billing email goes dark and the appeal goes into an SMS loop. Own Your Phone is the general case: a bank app that stops working because you installed a keyboard. The failure mode is the same every time — the decision is made by a system, and there is no human who owns the decision. The GCP company got its project back two hours after posting to HN. That is not a support channel, it's a lottery with a leaderboard.

The second thread is what the lockouts cost and who is building around them. Four days after DeepSeek's V4.1 Flash landed, Requesty's benchmark has it tied with Sonnet 5.5 and GPT-6 Astra at a seventh to a thirtieth of the price per solved task; Mistral ships two open-weight models that claim the same price point at a fraction of the parameters; Meta puts out another small multimodal model for subtasks. At the same time the desktop crowd pays for RAM by the gigabyte, opencode drops Chromium for Rust and quotes a 15× startup win as 100×, and a man rents out two 4090s as a water heater. The economics are converging on small, local, and cheap — which is exactly the direction that makes a lab's keywords-and-KYC gatekeeping more expensive for everyone involved. The thread on Opus 5.5 lists cancer immunotherapy, fuzzing and a Kindle jailbreak in the same breath. Those users are not going to stop asking; they are going to buy the model that answers.

The third thread is who verifies. "I don't want your Claude output" is a demand that the person who generated the text own the reading of it, and a commenter's framing — the receiver ends up paying the verification cost — applies with equal force to Anthropic's several hundred conjectures and its 17-million-line Lean dump. The company published both in the same week: one as an open catalog with $120k grants and an honest label of "not yet confirmed by experiment," the other as a scrambled pile released under priority pressure while an outsider calls it anti-scientific. The gap between those two products is the gap between a claim and a fact, and this year it is being policed by argument in public. Meanwhile the man in Riga found his disaster recovery in an AI coding assistant's session logs, which is the most honest thing anyone said today about what these tools are actually for.
