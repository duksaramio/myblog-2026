---
title: "Hacker News Front Page Roundup — December 14, 2026"
pubDate: 2026-12-14
description: "Three vendors ship computer-use agents on the same day, GitHub Sponsors is caught holding developer money, an Azure storage agent bug grounds flights for eleven hours, and HashiCorp's control plane enters day six."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

166 of the 500 ranked ids cleared 200 points at 13:00 PST, seven fewer than yesterday. 137 are already somewhere in this archive. Of the remaining 29, one is a secondary write-up of the HDCP story covered on 11 December, so 28 are new — the fullest day since the middle of last week.

Two things happened at once. Every vendor with a frontier model shipped an agent that drives your computer: OpenAI's Skydive, Google's Gemini agent, DeepSeek's flash model with a computer-use mode. And the reliability ledger came due in the same 24 hours: Azure's own host agent corrupted memory in the storage fleet for eleven hours, Google's Antigravity agent rewrote a log file 287 GB into a disk in an afternoon, and HashiCorp's Terraform control plane is preparing to come back with a switch customers must flip themselves.

## DeepSeek-V4.1-Flash-1214 — 1,598 points

**1,598 points** · 701 comments · [api-docs.deepseek.com](https://api-docs.deepseek.com/zh-cn/updates/) · [HN discussion](https://news.ycombinator.com/item?id=50889013)

A point release to the cheapest model in DeepSeek's line, with the same price, the same model name (`deepseek-flash`), and a benchmark table that is starting to matter less than the price column. The release note's first line is the one to keep: V4.1 Flash was "jointly trained on NVIDIA and Ascend 950DT GPUs" — NVIDIA hardware and Huawei's Ascend, in the same sentence, in the changelog. The model adds computer use across harnesses — DeepSeek Harness, Codex, Claude Code, OpenCode — and claims parallel tool calls shorten end-to-end task time at similar output length.

The self-reported numbers: Terminal Bench 4.1 61.1, Terminal Bench Science 46.5, SWE-sweep 13.1, OSWorld V2.1 83.3 on the offline subset, THU-ResearchMath 65.7 on a private 65-question Tsinghua set. None of these is directly comparable to October's release, which was scored on Terminal-Bench 4.0, not 4.1 — and a private math test set is a claim, not a measurement you can check. A commenter's comparison table is the fair read: Kimi K3.1 Pro at 68.2, GPT-6.3 Astra at 66.7, Claude Opus 5.5 at 65.8, DeepSeek at 61.1 on Terminal-Bench 4.1. Not the leader. The leader on price, by a wide margin.

The thread is where the claim is being tested, and it is the same story every release: a developer reports Astra 6.3 and DeepSeek 1214 at similar quality on a code-analysis task with DeepSeek roughly twice as fast and 32 times cheaper; an OpenRouter usage graph showing spend falling and token counts climbing; a medicinal chemist running both models through patent structure extraction and compound design and finding Neon better at figures but both competent. And a complaint worth reading: benchmarks keep moving the quality bar while ignoring cost and speed, which is the axis where "good enough" actually wins. Two people also note the submission links the Chinese page when an English changelog exists.

## GitHub Sponsors is still not paying thousands of dollars to open source devs — 1,545 points

**1,545 points** · 236 comments · [tadhglewis.dev](https://tadhglewis.dev/github-sponsors-not-paid/) · [HN discussion](https://news.ycombinator.com/item?id=50888574)

Tadhg Lewis had a A$750 sponsorship from Tailscale in July 2025 and waited 131 days for it. GitHub's own terms say 60. When he finally got a support reply, the answer was that his profile had been left in manual payouts pending a review with no notification — and that going forward he'd be paid automatically. He then went back through public complaints and counted A$5,553 unpaid or paid late across 13 people, and he says he contacted the COO and two GitHub staff after last week's A$1,000-for-A$1,000 fee story went up and was ignored: "Do I need to make a Hacker News post before you care?"

GitHub's reply came in the thread, from Cassidy on the GitHub team: payouts use manual reviews, the backlog in those reviews delayed some payouts, it is unrelated to last week's one-time sponsorship bug, and they are working through pending reviews including for maintainers who never opened a ticket. That is an admission of the backlog and a denial of the connection to the fee bug. Both can be true — the fee bug was a rounding error that made a good screenshot; this is a queue.

The file this belongs in is "accountability requires a megaphone," but the concrete point is smaller and more useful: a state flag and a support queue has been withholding people's sponsorship money since 2025, and the fix rate correlates perfectly with how public the complaint is. One commenter has about US$1,000 sitting in Sponsors with a "90 days wait, no ETA"; another says they cancelled all their sponsorships because they no longer believe the money arrives. The author's Stripe Connect argument is the weakest part — Stripe's own holding-period table allows 90 days for most countries and two years for the US, so it is a terms violation against GitHub's 60-day promise, not against Stripe.

## Gravity Linux for M4 Macs with Vulkan 1.4 — 646 points

**646 points** · 338 comments · [gravitylinux.org](https://gravitylinux.org/blog/m4-release/) · [HN discussion](https://news.ycombinator.com/item?id=50880229)

Gravity Linux ships an alpha for every M4-class Mac and the MacBook Neo: KDE, GNOME or Sway, a GUI installer, external monitors over USB-C, an overhauled audio stack, and Vulkan 1.4 plus D3D12 in the GPU driver. The demo numbers are concrete. Elden Ring runs 40–45 fps at 1080p on an M4 Mac mini, Skyrim runs on the 8 GB MacBook Neo, and the post says M5 reverse engineering is complete with an imminent alpha. Installation is `curl -fsSL https://install.gravitylinux.org | sh` from macOS.

The honesty is above average and the caveats are load-bearing. The core team has tested four devices. Two more have community testing. Everything else — every iMac, every 14-inch MacBook Pro — is gated behind a developer-mode toggle because support is extrapolated from data. The fingerprint reader does not work; HDR is unreliable; Thunderbolt 4 tunneling works only on base M4; power draw is slightly higher than macOS.

The thread's technical disagreement is the interesting part. A commenter who has read both audio stacks argues Gravity's inline DSP monitor is a better design than Asahi's out-of-band `speakersafetyd`, because if the processor stops forwarding samples there is no output at all. Others ask the obvious question about a project this size: how much gets upstreamed, and what happens when the driver hits a bug no LLM has seen. The reply that these drivers are built on Asahi's upstream patches is the fair defence. The reasonable position is that running an OS whose GPU driver was written by agents against four tested machines is a hobbyist proposition, not a daily driver — and that the games actually run, which is more than the sceptics predicted.

## I'm leaving Canonical and planning to support open source software in Namibia — 593 points

**593 points** · 155 comments · [vurt.org](https://vurt.org/articles/leaving-canonical/) · [HN discussion](https://news.ycombinator.com/item?id=50882876)

Daniele Procida — the author of Diátaxis, the documentation framework half the industry now quotes at each other — is leaving Canonical on 31 December after five and a half years as director of engineering and head of documentation. The post is a resignation letter that is actually about the work: the docs team went from four people in a company of 650 to forty in a company of 1,650, a growth rate several times the company's own, and he says internal documentation headcount and open technical-author roles grew faster than that.

There are two good anecdotes. He was interviewed twice by Mark Shuttleworth, disagreed with him for most of both hours about how to fix the company's documentation, kept disagreeing, and was hired anyway. And his opening offer included the line that the mission would be to "set a standard of excellence in documentation for the entire industry" — the one ambition nobody else in his interview loop had voiced. He also notes, without much bitterness, that he resolved to keep his opinions to himself and failed.

The thread is mostly warm, which is unusual for an HN resignation post. Two threads in it are worth pulling: one commenter who watched the change from inside says the team's reputation across product groups really did move; another asks whether this is internal or public documentation and where LLMs fit, and gets no tidy answer. Against a year of "AI will write the docs," a company growing its technical-writing headcount tenfold is a data point in the other direction.

## Young viewers are losing interest in AI-made content — 563 points

**563 points** · 773 comments · [kidscreen.com](https://kidscreen.com/2026/05/04/report-young-viewers-are-rapidly-losing-interest-in-ai-made-content/) · [HN discussion](https://news.ycombinator.com/item?id=50883914)

KiDScreen reporting Luminate's *Generative AI in Music, Film & TV* survey of 2,000 people 13 and over: between May and November 2025, the net share of Gen Alpha and Gen Z comfortable with AI-written movies and shows fell from −6% to −13%, and comfort with AI in music fell from −6% to −16%. Comfort declined in every category they asked about — digital replicas, scripts, music, design, de-aging effects. The article's own reporting date is 4 May 2026, and the survey window ends November 2025.

That date gap is the first thing the thread does to the piece, correctly. A study whose last data point is thirteen months old is being front-paged as current sentiment, and the top reply points out how primitive AI video was in May 2025. It does not make the finding wrong. It makes the headline's "rapidly" a bit of a stretch — though a 10-point drop in music and a doubling of the negative share in film and TV over six months is not nothing, and the fact that a year of better generators has not been re-measured is itself the finding.

The comments are better than the data. Several parents report "AI-y" as an active insult among children, with a specific disgust face. Others describe the mechanism more sharply than the survey does: polish used to signal effort and expert vocabulary used to signal expertise; cheap generation broke both signals at once, so rejection is now a proxy test rather than an aesthetic judgment. One commenter says they consume less content altogether because they can no longer tell. Another gives the useful counterpoint that surveys of stated preference are unreliable, which is true and does not refute a directional shift of this size.

## Skydive — 531 points

**531 points** · 476 comments · [openai.com](https://openai.com/index/meet-skydive/) · [HN discussion](https://news.ycombinator.com/item?id=50895017)

OpenAI's new computer-use interface, shipping today in the macOS ChatGPT desktop app. You speak or type and it operates the screen; it streams a live video feed of the entire desktop and your voice as audio tokens rather than screenshotting in a loop, and it can draw annotations over your apps. The measured claim is latency, not capability: 17× faster than existing computer use on the Default tier, 26× on Fastest, with accuracy "similar" to GPT-6.1 Terra, and about 2 minutes per OSWorld 2.1 task against 11 minutes for the previous feature. Median human time on the same benchmark is 1.6 hours.

The pricing is the part the announcement buries. Skydive draws on your existing ChatGPT and Codex limits, and the help centre table gives the full-allowance hours per week: 5 on Pro 100, 10 on Pro 200, 25 on Pro 500 at Default speed, 2.7 hours on Pro 500 at Fastest, and 5 on Business Premium. That is the product a $200/month subscriber gets if they spend everything on it — five hours of an agent using their computer. Availability excludes the EEA, the UK and Switzerland for Pro users, with no reason given, and Windows is "soon".

OpenAI says screen frames and microphone audio are not stored; transcripts of prompts, a text summary of what was on screen, and an action log may be kept when a safety check fires. It pauses for review before sending a message or deleting files and yields to your mouse at any time. The thread is roughly two-thirds "this sounds like Her" and one-third "I think in front of a microphone badly" — the more interesting objection is that the demo has no hesitation in it, while real computer work is mostly reading. That criticism is fair. The counter is that 2 minutes of agent time against 11 is a different shape of tool, and the 5-hour-a-week meter suggests OpenAI knows it is not yet a replacement for the keyboard.

## Permission received from Arm to keep running this site — 463 points

**463 points** · 64 comments · [arm.jonpalmisc.com](https://arm.jonpalmisc.com/?date=20261214) · [HN discussion](https://news.ycombinator.com/item?id=50894458)

Jon Palmisc's community Arm instruction-set reference was served a takedown request, and the story — the site was to be discontinued on 4 December — was on this front page at 1,177 points last month. Today's page is a two-line update: after the response, he reached the right people at Arm, had some calls, and got permission to keep running it. Arm worked out the details with legal internally. The site now carries an explicit note that it is a community resource not affiliated with or endorsed by Arm, plus the standard copyright line.

The thread is positive and mostly deserved. The sharper versions of the point are in the comments: no law required the takedown, which means no law required the permission either; and the fix was a disclaimer and a conversation. One commenter compares the live page with an August Wayback snapshot and finds the change is a copyright line and an explicit community-resource disclaimer. Someone else brings up a 2023 episode of Arm being heavy-handed with a hobbyist. Nobody has Arm's side of why the takedown happened in the first place, and the author's own recap does not supply it.

The useful takeaway is procedural rather than heroic. Trademark and copyright threats from large vendors are cheap to send and usually unchallenged, so they land far more often than they should. This one reversed because the target had a public audience and no commercial threat — both conditions that most hobbyist sites do not have.

## HashiCorp HCP Terraform is still down after the weekend — 448 points

**448 points** · 287 comments · [status.hashicorp.com](https://status.hashicorp.com) · [HN discussion](https://news.ycombinator.com/item?id=50889233)

Day six. The status page's update, matching bulletin HCSEC-2026-64 updated at 19:31 UTC today, says HCP Terraform restoration is expected by 8pm Eastern / 5pm Pacific on 14 December, and that following the suspension HashiCorp is implementing a feature requiring customers to re-enable operations for their tenant, to "resume operations at their discretion and control." HCP Waypoint is affected alongside it, and two separate ongoing degradations — Infragraph snapshots and Vault Dedicated functions — are listed for three days each.

Read that sentence twice. Restoring service with a customer-side enable switch is what you write when you are not confident the environment is clean. This archive covered the reporting on the silence — Gergely Orosz's account that IBM's CEO vetoed communications, the founder's own statement — and the six-day gap is now the fact that matters more than the reporting about it. A Terraform control plane is not a downtime-you-reload; for teams whose plans and state live in it, this has been a week without a write path.

The thread adds colour from both inside and outside. An account calling itself a current employee says there is an internal struggle and that employees are being held back. Another commenter says his free-tier service was used as one exfil path alongside EC2 and GitHub artifacts and job logs. Mitchell Hashimoto's statement is linked. The most practical comment is the least dramatic: a goal of "we can still deploy even when CI is down" — the incident is a case for runbooks outside the platform.

## The SØPHIA app can spot undercover cop cars using WiFi and Bluetooth — 438 points

**438 points** · 199 comments · [thedrive.com](https://www.thedrive.com/news/your-phone-can-spot-undercover-cop-cars-for-you-using-wifi-and-bluetooth) · [HN discussion](https://news.ycombinator.com/item?id=50839932)

A $39 one-time Android app that scans for WiFi networks and Bluetooth devices, classifies known identifiers, alerts on a watchlist, and exports CSV or JSON. The premise in The Drive is that a modern police vehicle is a rolling IT closet — body cams, in-car routers, laptops, telematics, docks — that cannot help announcing itself, so an unmarked Charger broadcasts like an equipment rack. The developer's own framing is more restrained than the coverage: a signal or manufacturer match is context, not proof of ownership or use, and the app does not triangulate.

The thread supplies the corrections the article does not. SØPHIA is one of several; RF Sentinel is free and open source, and other commenters have built plate-recognition and BLE-beacon cop detectors. A commenter who did the Raspberry Pi version points out that the real signal was a missing DMV registration sticker, not a radio. A TPMS transmitter is a 32-bit ID per wheel that persists until the tyres change, which is a better vehicle fingerprint than any hotspot. And the most useful scepticism is that without an SDR or directional antenna the app only shows nearby WiFi and BLE, which the phone already knows how to see — the value will have to come from its classification database, not the radio.

## AI is writing the equivalent of the public internet every 15 days — 436 points

**436 points** · 287 comments · [sid.ai](https://www.sid.ai/research/llm-output-vs-human-text) · [HN discussion](https://news.ycombinator.com/item?id=50879862)

SID Research, paper dated 14 November, estimates that LLM output tokens in 2026 will have been about 1.7× all human-authored digital text — indexed web, private messages, documents — and that 2026 output passed the indexed public web by early February: a web's worth of tokens every 15 days. The methodology counts output tokens only (input and cached tokens excluded), compares them against accumulated stocks of indexed public text and an estimate of private digital text, and deliberately leaves AI-written text inside the human corpora, which makes the crossover conservative if it is wrong in either direction.

The thread's first objection is the strongest one: text generated and discarded is not text published. The analogy someone reaches for is that CCTV records the footage of every film ever made every day, which is true and tells you nothing. Several people extend it — a chat answer nobody reads, the same question asked a thousand times, agent scratchpads written and thrown away. The paper's own framing acknowledges that it is measuring tokens processed, not attention or novelty, but the headline does not.

There is also a real defensibility question about the human baseline: the private-text estimate extrapolates from 2024 figures, and the indexed-web number is a snapshot of a moving index. Take the 1.7× as a sign-and-order-of-magnitude claim. The more useful quantity is the one at the end of the comments: generation has become cheap enough that we are now producing more text than we can ever consume, and storage is three to four orders of magnitude cheaper than generation. The paper is a month old and resurfaced today; no one in the thread argues the direction is wrong, only what it buys you.

## Google Antigravity CLI: 287 GB written in ~3.5h for a 25 MB background task log — 429 points

**429 points** · 182 comments · [github.com/google-antigravity](https://github.com/google-antigravity/antigravity-cli/issues/1641) · [HN discussion](https://news.ycombinator.com/item?id=50888073)

A bug report filed on 18 November against Antigravity CLI 1.5.11 on Linux. A `run_command` step backgrounded a test runner that redraws its status block once a second. The model's turn ended, nothing cancelled the task, and from then on the CLI truncated and rewrote the whole output file roughly once per second. The log reached 25 MB and kept being rewritten: sampling the same inode every 5 ms showed the file falling to zero and climbing back in 1 MB steps, seven times in six seconds. `/proc/<pid>/io` rose 252 MB in ten seconds; 287 GB written since start, where other Antigravity processes on the same machine showed 0–3 GB over three days.

The thread scales it up. A user of the GUI Antigravity app reports roughly 25 GB a day of writes, climbing while it sits open, noticed only because of disk-driver CPU spikes in a VM. Someone links an open Codex issue with the same shape and SSD-wear arithmetic. A third remembers a 2023 scare over Chromium writing keyboard and navigation timings to a SQLite database every keystroke. The classic reply is that a bug that rewrites a file once a second is not a log, it is a disk-wear program with a sideline in logging.

The engineering point is that append-only output files are not supposed to be rewritten from byte zero; the fix is an offset or an atomic rename, not a buffer, and the issue carries a 1.5.30 label a month after filing. The procurement point is that agent tooling writes to your SSD at a rate you would notice in a SMART table, and nobody is benchmarking that.

## CVE-2026-146431: Dropbear SSH timing leak allows extraction of ECDSA private key — 323 points

**323 points** · 110 comments · [nvd.nist.gov](https://nvd.nist.gov/vuln/detail/cve-2026-146431) · [HN discussion](https://news.ycombinator.com/item?id=50883369)

Dropbear SSH before 2026.95 leaks private keys through ECDSA signing timing in libtomcrypt. Recovering a nistp256 key takes about 1,500 connections on a 32-bit system and about 1.5 million on 64-bit, and the timing difference is observable over a network, so it is remote and practical only where the target is patient. The CNA (MITRE) score is 8.7 with AC:H; NVD has not assigned its own. If Dropbear links against an OS copy of libtomcrypt, that library needs the patch too.

The thread's practical notes exceed the advisory. OpenWrt has ECDSA disabled by default in stable releases, so most OpenWrt routers are not exposed as configured. The leak is the host key, which means impersonation rather than login, unless user auth keys are also ECDSA. And the biggest population — embedded devices that will never receive firmware — cannot be patched, which is the same story as the MediaTek access-point driver the archive covered yesterday. The Dropbear maintainer wrote a Rust replacement called Sunset a few years ago; it has not displaced Dropbear, and after this year's embedded CVE parade that looks like a choice rather than an accident. Put the SSH port behind WireGuard and the rest of the thread's mitigation list is a locked LAN and key-only auth.

## Opus and Sonnet keep breaking written rules in skills — 290 points

**290 points** · 222 comments · [ajaychavda.com](https://ajaychavda.com/blog/turn-off-superpowers-frontier-models) · [HN discussion](https://news.ycombinator.com/item?id=50872677)

Randal Olson ran 42 real issues — 30 from the hard split of Longtail-SWE, 12 from SWE-bench-Live — through Codex with three models, each with and without the Superpowers plugin. With the plugin: Sol solved 54.8% instead of 65.5% and its median cost per issue went from $0.75 to $2.19; Terra slipped from 56.0% to 53.6%; only Luna, the weakest, improved, 27.4% to 34.5%. Runtime and cost went up for all three. The author's own seven weeks of logs tell the same story from the other side: 3,787 blocked tool calls where Opus or Sonnet broke a rule already written in the skill text — a reviewer trying to edit code, an orchestrator pushing a branch it was told to hand to a gate runner.

The conclusion drawn is narrow and worth repeating: skills help weak models and hurt strong ones when the model can already work out the steps. What actually holds is a script that checks the result. Their ship gate decides by exit code — tests green, review file present, no open P0/P1 findings, screenshots match the mockup — and approved 869 runs without a human signing off.

The thread has a reasonable amount of pushback about sample size and about whether a 42-issue benchmark generalises to shipping a feature. Both fair. But the failure mode being described is testable in a way most agent-tooling claims are not: log every tool call your harness blocks and count how many are frontier models ignoring instructions they were given. If your number is not zero, prose is not a control.

## Global Azure Outage — 266 points

**266 points** · 63 comments · [azure.status.microsoft](https://azure.status.microsoft/en-us/status) · [HN discussion](https://news.ycombinator.com/item?id=50880412)

Microsoft's own incident history puts the window at 17:20 UTC on 13 December to 04:30 UTC on 14 December — eleven hours and ten minutes — for a subset of Azure Storage infrastructure across multiple regions. The immediate cause was the Host Agent, RDAgent, the software that manages the storage servers: on affected machines it hit memory corruption and either crashed or refused to start, at which point the server went unhealthy and stopped serving storage. Microsoft suspended deployments at 19:20 UTC and the rate of new failures stabilised. Recovery had to be worked out by hand: engineers found a manual procedure, validated it on 7% of affected units, and automated it — but Ars Technica notes the gap from validated procedure to automated rollout was three hours and thirty-five minutes, with Microsoft's own report citing "initial challenges with recovery tooling and permissions."

The blast radius is the part to read. IndiGo, India's largest airline, cancelled hundreds of flights; per Indian Express reporting cited by Ars, 51,264 passengers were affected, 31,134 rebooked and 3,497 refunded. Azure SQL, MySQL, Container Registry, Cosmos DB, Key Vault and Service Bus all showed impact in the matrix, and a separate 365 degradation ran the same day. Microsoft says the initial investigation found no evidence of a cybersecurity event, and that the root cause of the memory corruption is still under investigation — which means the answer so far is "the agent broke."

The thread is more diagnostic than the status page. One commenter argues you cannot roll a binary out fast enough to crash every region, so it is either a latent bug or a config change; Microsoft's deployment pause supports the second. Another points out that the regional tabs showed most of Azure was fine, so "Azure is down" was less accurate than "the storage layer for a large subset is." GitHub's status stayed green throughout. And the cheapest line is the one about performance bonuses for uptime, which is the question no cloud vendor wants to put on a slide.

## Rust Needs to Decentralize — 260 points

**260 points** · 179 comments · [jyn.dev](https://jyn.dev/rust-needs-to-decentralize/) · [HN discussion](https://news.ycombinator.com/item?id=50877748)

Part four of a series on what open source should do about AI reimplementations. The argument: Rust is in GCC-in-2000 position — de facto standard, trademark included, monolithic, culturally resistant to decentralisation — and the result is a language that has not solved most of the problems known in 2019, RFCs that take too long, and a project that cannot move when the ground shifts. The fixes proposed are librarification, custom lints, and an actual specification so other implementations can exist. "People are vibe-coding Rust compilers" is a heading, not a hypothetical.

The thread is the best kind of disagreement. One camp says stagnation is fine: C is done and works, Rust works, demanding new features is how C++ happened. Another says the monoculture is the strength, and a fork that is bug-for-bug compatible is pointless while one that is not is a different language. A former Rust project member (steveklabnik) says the governance was deliberately federalised years ago and the recent change looks more like renaming than reform. The strongest counter against the post's own framing is that Swift and Go have no real forks either and ship faster — which is an argument about decision speed, not structure.

## Tell Congress: No ID Checks for Open Models — 250 points

**250 points** · 38 comments · [osaidefense.org](https://osaidefense.org/campaigns/stop-the-trace-act/) · [HN discussion](https://news.ycombinator.com/item?id=50892409)

A campaign page against H.R. 11301, the TRACE Act, introduced 9 December by Reps. Josh Gottheimer and John Moolenaar and sitting in House Energy and Commerce. As the page summarises it: sites hosting covered models would need a name, country, affiliation, verified email and phone number before a download; people who upload a covered model would give a government ID; the bill covers models from a foreign entity of concern and anything derived from them by fine-tuning, merging or quantization; Commerce would set the size threshold and could designate a model later; hosts would retain date, time and IP for each download; and small hosts would carry the same duties as large ones.

The derivative clause is the whole ballgame, and the thread sees it. An American who fine-tunes a Chinese open-weight model has produced a covered model, and the person downloading it is doing a registration. The commenters do not need persuading — 38 comments is not a debate, it is a mailing list — but two make useful points: attackers do not buy inference with their own cards, they use stolen credentials, so identity-checking downloaders targets the one part of the pipeline that is not criminal; and non-AI companies have a competitive interest against this kind of friction, because a licence-and-register regime on models turns their suppliers into landlords.

This archive has covered the TRACE Act as a fight between frontier labs and open weights. Today's item is the other side of that fight getting a constituency. The bill is not law; the page has a ZIP-code lookup and a phone script.

## Gemini Agent — 245 points

**245 points** · 128 comments · [gemini.google](https://gemini.google/overview/agent/) · [HN discussion](https://news.ycombinator.com/item?id=50893169)

Google's version of the same product Skydive is selling, launched to a page that reads "coming soon." One continuous conversation with background tasks; a morning brief assembled from Gmail and Calendar that stays quiet until something matters; tasks handed off across apps; the ability to call local businesses in the US, Canada and Australia and to check out with Google Pay in the US. It asks before sending, booking or buying. Free, for 18+ personal accounts in the US, Canada, Australia and South Korea, on mobile, web and desktop — which, as commenters note, means most of Europe sees a generic landing page.

The rollout is the strategy statement. Consumer accounts first, no mention of Workspace, nothing about third-party integrations or MCP. The agent is a feature of the Google account, not a platform, and the data that makes it useful — mail, calendar, contacts — is the lock-in. A commenter who likes it describes it surfacing a shop selling a specific produce they had complained about months ago. Another says the blocker for them is that a single account cannot see multiple Gmail inboxes. A third asks what happens when it does something that gets your account banned, which is the question nobody selling this category has answered.

## Also new, below the sections

- **[AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors](https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/)** · 691 points · 247 comments — A secondary write-up of the research this archive covered on 11 December, which is now at 387 points against this one's 691. Same Xusheng Li work: 814 firmware images across 303 monitor models, 12 private keys, an LC128 secret in 627 files, a OnePlus 7 Pro rooted in 5.5 hours, an FPGA receiver that decrypts 4K Netflix. The dilemma is unchanged — revoking the keys breaks 4K playback on up to 303 monitor models.
- **[Deterministic BitTorrent Infohashes for Open-Weight Models](https://github.com/pirateface/pirateface_cli/blob/main/docs/PACKING_SPEC.md)** · 320 points · 45 comments — A packing spec that fixes piece size, file order, padding and the six `info` keys so independent tools produce the same torrent for a model folder. The reason is good: every different infohash splits the swarm. The reason it exists is better — this is a distribution workaround for model licensing, not a technical project.
- **[Google Fi adds Verizon as a second 5G network](https://blog.google/products-and-platforms/products/google-fi-wireless/super-network/)** · 273 points · 196 comments — Dated 10 November on Google's blog and front-paged today. Two 5G carriers, automatic switching, plus Wi-Fi. The thread's criticism is that the "super network" is a T-Mobile priority plan with failover marketing.
- **[Ancient DNA shows no sign of modern dog breeds until the Middle Ages](https://arstechnica.com/science/2026/12/europes-dog-breeds-can-be-traced-back-to-the-middle-ages/)** · 226 points · 170 comments — Genetic reconstruction of dogs found no recognisable modern breed until mediaeval times; the thread's favourite detail is a dachshund-type animal in a German nunnery site centuries before kennel clubs. Dogs as humanity's first and longest genetic engineering project.
- **[Native macOS on OnePlus Pad 2 Pro](https://github.com/yzddmr6/onepluspad-2pro-macos/blob/main/README.en.md)** · 217 points · 98 comments — The README's install instruction is not a shell command but an agent prompt, which is the sign of the year. Someone in the thread says Linux on the same tablet also works.
- **[Service Degradation on Microsoft 365](https://status.cloud.microsoft/#2026-12-14)** · 211 points · 94 comments — The satellite of the Azure incident; a status page with no text on it. Everyone in the Azure thread assumed it was a second event because Microsoft's status pages are useless without JS.
- **[Show HN: No Slop UI](https://no-slop-ui.dev/)** · 207 points · 135 comments — A skill that rewrites an agent-built interface. The thread's advice is better than the skill: give the agent an existing design system, and forbid headlines that are questions. Two commenters say both demo pages still look sloppy.
- **[A guide through civil court for people who show up alone](https://free.law/justice-initiatives/litigant-portal/)** · 206 points · 66 comments — A law-help portal for self-represented litigants, mostly small claims. The commenters who are lawyers are supportive of the aim and scathing about procedure being the hard part; several note the prose reads AI-written.
- **[Extracting Smart Home Device Firmware with Electromagnetic Fault Injection](https://github.com/vegantransistor/BoschSmartHome/blob/main/P2/README.md)** · 204 points · 27 comments — A coil, a cheap high-voltage generator and a glitching bench, on a Bosch smart-home device. A commenter with prior EMFI work and an older Siemens write-up trades notes; everyone in the thread wants to know if the debug port can be burned out in hardware.
- **[Ask HN: What are you working on? (December 2026)](https://news.ycombinator.com/item?id=50880426)** · 366 points · 1,210 comments — The highest comment count on the page, and the only thread today that is not about somebody's product. Skip the first-level pitch and read the replies.
- **[Ask HN: Best podcasts of 2026?](https://news.ycombinator.com/item?id=50876124)** · 453 points · 499 comments — A year-end list thread. The pattern that emerges is that nobody recommends shows, people recommend single episodes.
- **[Ask HN: How do you deal with AI anxiety?](https://news.ycombinator.com/item?id=50890747)** · 443 points · 549 comments — The recurring answer is reducing task surface, not tools: fewer projects, rules about when the phone is in the room, more time doing things the model cannot do.

## Still on the page

137 of the 200+ stories were already in the archive. 59 have moved by five points or more since they were last reported, and none lost points:

| Story | Last | Dec 14 |
| --- | --- | --- |
| [First steps on a new server](https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/) | 281 (12-13) | 617 (+336) |
| [I turned my hometown into a 144 km² open world by talking to an old Echo Dot](https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/) | 244 (12-13) | 412 (+168) |
| [Ask HN: What are you optimistic about?](https://news.ycombinator.com/item?id=50872798) | 540 (12-13) | 683 (+143) |
| [Disappearing White Christmas](https://www.adriankrebs.ch/blog/white-christmas/) | 332 (12-13) | 471 (+139) |
| [Engineered fabric cools skin by up to 12°C in extreme heat](https://www.kaust.edu.sa/en/news/engineered-fabric-cools-skin-by-up-to-12-degrees-celsius-in-extreme-heat) | 207 (12-13) | 311 (+104) |
| [Breaking HDCP 2.x – Part 1: Keys in the Firmware](https://binary.ninja/2026/12/10/breaking-hdcp-2x-keys-in-the-firmware.html) | 292 (12-13) | 387 (+95) |
| [I found re-used images in Alzheimer's papers](https://science.caseyhandmer.com/alzheimers/) | 686 (12-13) | 759 (+73) |
| [How Diplomats See the World](https://asteriskmag.com/issues/15/how-diplomats-see-the-world) | 873 (12-13) | 940 (+67) |
| [Cat Petting Simulator](https://pet-the-cat.pages.dev/) | 490 (12-13) | 542 (+52) |
| [Apple's password reset was offline with error 503](https://iforgot.apple.com/) | 345 (12-13) | 390 (+45) |
| [Ask HN: What are your favorite niche books?](https://news.ycombinator.com/item?id=50865757) | 452 (12-13) | 486 (+34) |
| [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | 1,739 (12-13) | 1,769 (+30) |
| [Memory safe C and C++, checked at compile time](https://safe-c-project.github.io/) | 320 (12-13) | 350 (+30) |
| [Installing PWA just became way easier](https://blogs.windows.com/msedgedev/2026/12/10/making-the-web-a-better-place-to-discover-and-install-apps/) | 304 (12-13) | 332 (+28) |
| [The extended Riemann hypothesis](https://math.mit.edu/~drew/erh/) | 458 (12-13) | 485 (+27) |
| [Search smuggling: AI rigs its research to prove its point](https://www.danshapiro.com/blog/2026/12/search-smuggling/) | 756 (12-13) | 780 (+24) |
| [Seagate has sold out all of next years HDD supply, raising prices to test demand](https://www.tomshardware.com/pc-components/hdds/seagate-has-sold-out-all-of-next-years-hdd-supply-keeps-raising-prices-to-test-demand-and-still-hasnt-hit-a-price-ceiling-margins-surge-from-20-percent-to-60-percent-amid-14-quarter-shortage) | 263 (12-13) | 286 (+23) |
| [The abc conjecture [pdf]](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) | 610 (12-13) | 632 (+22) |
| [Stop the STOP CSAM Act](https://blog.cryptographyengineering.com/2026/12/11/stop-the-stop-csam-act/) | 1,016 (12-13) | 1,033 (+17) |
| [Acorn Computers co-founder Chris Curry dies aged 80](https://www.bbc.co.uk/news/articles/cw62p1pevy79o) | 275 (12-13) | 289 (+14) |
| [Detecting unreported random number generation in scientific papers](https://moreisdifferent.blog/p/detecting-random-number-generator) | 512 (12-13) | 525 (+13) |
| [TableTop-Beamer: Atmospheric projection mapping for tabletop board games](https://github.com/McFredward/TableTop-Beamer) | 401 (12-13) | 413 (+12) |
| [Critical security update in Home Assistant 2026.12.2](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/) | 272 (12-13) | 284 (+12) |
| [MediaTek AP driver: WPA2/WPA3 auth bypass, SAE key recovery, pre-auth DoS, more](https://www.openwall.com/lists/oss-security/2026/12/12/5) | 390 (12-13) | 401 (+11) |
| [OpenAI reportedly sees major revenue slowdown](https://www.wsj.com/tech/ai/openai-financials-show-just-how-much-it-has-riding-on-new-model-launches-e6b6ac98) | 203 (12-13) | 214 (+11) |
| [Dario Amodei wants to destroy open LLMs through the TRACE Act?](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants) | 2,089 (12-13) | 2,099 (+10) |
| [Cloudflare's forced withdrawal of 1.1.1.1 from Belgium](https://blog.cloudflare.com/1111-withdrawal-from-belgium/) | 1,205 (12-12) | 1,215 (+10) |
| [Ask HN: Is learning a waste of time?](https://news.ycombinator.com/item?id=50797973) | 1,029 (12-12) | 1,039 (+10) |
| [Attention really is all you need](https://nickalexander.org/attention-really-is-all-you-need.html) | 835 (12-13) | 844 (+9) |
| [A Statement from Cryptography Researchers](https://cryptography-letter.ai) | 566 (12-13) | 575 (+9) |
| [My bike was stolen. I tracked it down and got it back](https://duggan.ie/posts/my-bike-was-stolen-i-tracked-it-down-and-got-it-back) | 327 (12-13) | 336 (+9) |
| [Where we live, and where we don't](https://wherewelive.bogachev.fr/) | 203 (12-13) | 212 (+9) |
| [OpenFace – A permanent archive for open-source AI models](https://openface.co/) | 998 (12-13) | 1,005 (+7) |
| [Portable Markdown – A PDF Alternative](https://portablemarkdown.com) | 569 (12-13) | 576 (+7) |
| [Ask HN: Technical books for learning AI?](https://news.ycombinator.com/item?id=50854831) | 364 (12-13) | 371 (+7) |
| [Looks like the intelligence explosion will happen in 2027 after all](https://www.lesswrong.com/posts/f9PajMLmBYzmWzyDv/q3-5-timelines-update-looks-like-the-intelligence-explosion) | 296 (12-12) | 303 (+7) |
| [Don McLean has died](https://apnews.com/article/don-mclean-dead-american-pie-095dd9178ebf867f1994e44b65100dfa) | 293 (12-12) | 300 (+7) |
| [I Upgraded My Home Network to 10 Gb/s for 8 Gb/s Internet](https://louwrentius.com/i-upgraded-my-home-network-to-10-gbs-for-8-gbs-internet.html) | 244 (12-13) | 251 (+7) |
| [Evolution strategies at scale: LLM fine-tuning beyond reinforcement learning](https://arxiv.org/abs/2509.24372) | 222 (12-12) | 229 (+7) |
| [Southern Ocean nears shell-dissolving threshold](https://www.science.org/content/article/southern-ocean-nears-ominous-shell-dissolving-threshold) | 211 (12-13) | 218 (+7) |
| [GitHub Sponsors took a $1k fee on a $1k donation](https://hyperknot.com/blog/github-sponsors-fee-bug/) | 3,107 (12-13) | 3,113 (+6) |
| [Ask HN: I'm burned out](https://news.ycombinator.com/item?id=50808749) | 1,160 (12-12) | 1,166 (+6) |
| [Anneal – Formal verification for Rust programs in Lean 4](https://github.com/google/anneal) | 769 (12-10) | 775 (+6) |
| [Qwen-SVG](https://github.com/QwenLM/Qwen-SVG) | 760 (12-13) | 766 (+6) |
| [Claude suspected I was removing DRM from Kindle books I own and shut itself down](https://twitter.com/jcenters/status/2131159012800626885) | 522 (12-13) | 528 (+6) |
| [Apple Store subscription trial sign-ups](https://consumerrights.wiki/w/Apple_Store_subscription_trial_sign-ups) | 486 (12-13) | 492 (+6) |
| [Ask HN: What are the best resources/examples for writing well?](https://news.ycombinator.com/item?id=50820868) | 426 (12-12) | 432 (+6) |
| [Lean is cool, but have you heard of Dafny?](https://gavinray97.github.io/blog/lean-is-cool-but-have-you-heard-of-dafny) | 262 (12-13) | 268 (+6) |
| [The internet needs new locks. Don't let NSA pick them](https://soghoian.net/blog/internet-needs-new-locks/) | 1,310 (12-12) | 1,315 (+5) |
| [Is your son an open source AI hacker?](https://trustmebrocertificateauthority.com/doc/cs/security/2026-12-10-treginaldgibbons-isyoursonanopensourceaihacker.html) | 1,157 (12-13) | 1,162 (+5) |
| [US govt and frontier AI labs plotting to kill off open-weight AI models?](https://twitter.com/franzbruckhoff/status/2130839147124519241) | 979 (12-13) | 984 (+5) |
| [MSNightmare, researcher who disclosed 14 Windows zero days, reportedly dead](https://blog.projectnightcrawler.dev/posts/2026-12-10-yes-he-is-indeed-gone-and-it-is-difficult-to-process/) | 639 (12-13) | 644 (+5) |
| [Bring back netbooks please](https://jetgirl.art/bring-back-netbooks-please/) | 601 (12-12) | 606 (+5) |
| [I am curious about the anti-AI motivations](https://twitter.com/ID_AA_Carmack/status/2130364067005251907) | 523 (12-11) | 528 (+5) |
| [GPT-6.3 Astra is 1 point behind Claude Fable 5.2 at ~4x lower cost per task](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) | 520 (12-13) | 525 (+5) |
| [Intel confirms hyper-threading flaw across multiple CPU generations](https://www.techpowerup.com/355512/intel-confirms-hyper-threading-flaw-across-multiple-cpu-generations-no-fix-planned) | 449 (12-10) | 454 (+5) |
| [Show HN: I built a retro game console for my kids](https://simedw.com/2026/12/10/skiva-retro-console/) | 404 (12-13) | 409 (+5) |
| [Romacs: Emacs in Rust, 180x Faster and Finally Multi-threaded](https://thanosapollo.org/posts/romacs-intro/) | 275 (12-12) | 280 (+5) |
| [Show HN: Building a peer to peer "internet"](https://github.com/plainprince/pwb) | 229 (12-13) | 234 (+5) |

## Throughline

The front page's two halves met on the same day, and they are the same subject.

Three vendors shipped a computer-use agent today: OpenAI's Skydive (paid, macOS only, five hours a week on the $200 plan), Google's Gemini agent (free, four countries, lives in Gmail and Calendar), and DeepSeek's flash model with computer use bolted on across every harness (costs a fraction of either). None of these is a breakthrough in what a computer can do; they are a breakthrough in how fast and how cheaply a model can watch a screen and click. The benchmarks all say the same thing — accuracy is close to last quarter's model, latency is down 5–17×, and the real product is the price per task. The one that wins is not the one with the best OSWorld number, it is the one whose price you can leave running.

The other half of the page was what happens when a lot of infrastructure is an agent away from being hurt. Azure's Host Agent corrupted its own memory and failed to start on a subset of storage servers, and it took eleven hours from first failure to restore because the automated recovery tooling and permissions did not work and a manual procedure had to be validated and automated on the fly. That is a storage-agent bug that grounded hundreds of IndiGo flights and affected 51,000 passengers. Google's Antigravity rewrote a 25 MB log file from byte zero every second and put 287 GB on a developer's SSD in an afternoon; the same class of bug, the same week. And HashiCorp's Terraform control plane is going back up after six days with a switch customers must flip themselves, which is the sound of a vendor who is not sure the environment is clean. Note that all three of these are control-plane failures: a host agent, a CLI task log, a SaaS control plane. Software that manages other software is the part of the stack nobody can afford to be this careless with, and it is being shipped with agent-grade care.

Around that, the ledger of who holds the money and who has to ask for permission. GitHub Sponsors has had a bug since 2025 that leaves accounts in manual payout mode, and the fix rate on A$5,553 in withheld payouts tracks publicity rather than severity — the A$1,000 fee bug got an answer within days because the number was legible in a headline; the A$750 hold took 131 days and a support ticket. Arm sent a takedown it did not need and then granted permission it was never compelled to grant, which is the same lesson from the other direction: the lever is optional in both directions. And an advocacy group is trying to stop Congress from turning a model download into an identity check for anything derived from a Chinese weights file.

The page itself barely moved: 166 stories at 200 points, 59 carryovers gaining five or more, none losing. The biggest movers were the same pieces getting read rather than new ones arriving — "First steps on a new server" more than doubling to 617, the Echo Dot town at 412, the White Christmas data piece at 471. When the top of the page is this sticky, the news is in the 28 new arrivals, and today they were mostly agents: the ones that drive your computer, and the ones that quietly write 287 GB to your disk while you sleep.
