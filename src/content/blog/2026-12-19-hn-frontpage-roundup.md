---
title: "Hacker News Front Page Roundup — December 19, 2026"
pubDate: 2026-12-19
description: "Anthropic's research safeguards meet an open-source backlash, Anna's Archive turns into a swarm, a tax agency sits on 8.5 million un-notified breach victims, and AI bug reports bury a JPEG maintainer."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

145 of the 500 ranked ids cleared 200 points at 13:00 PST, up from 116 yesterday. 30 stories are new to the archive; the other 115 are carryovers, and 23 of those moved by 20 points or more. The day has one centre of gravity: Anthropic's decision to block AI research in its models, and the front page spending the whole day arguing about who is allowed to do research and what the alternative looks like.

## Anthropic is becoming one of the greatest threats to scientific freedom — 1,505 points

**1,505 points** · 581 comments · [twitter.com](https://twitter.com/mark_k/status/2134189805395120497) · [HN discussion](https://news.ycombinator.com/item?id=50965083)

Mark Kretschmann's response to yesterday's safeguards post is the most-shared thing on the page. His argument is historical: Google's researchers invented the Transformer in 2017 and did not hide it, Anthropic built a multibillion-dollar company on openly published research, and now that it is at the frontier it deliberately cripples its public models. The line he keeps coming back to is the one buried in the announcement — "our internal research models do not have these limits" — which is recursive self-improvement as an existential threat unless it happens inside Anthropic's offices. He also notes the target: algorithms that would let models be trained with significantly less compute, exactly the kind of result that lets independent labs compete.

The thread splits cleanly. One camp says a company is free not to ship a product, you are not entitled to anyone else's weights, and if you want a weapons-grade model go build one. The other camp is made of people who already got burned: a commenter whose CV-organising request was refused because they do genetic manipulation in bacteria, another whose question about discrete logarithms was refused, a hobbyist in computational chemistry who says the whole category is on the naughty list. Several say the refusals have turned open models from an ideological preference into the practical default — the closed model is better but the open one will actually do the work. The top comment is a 1501 quote from Pope Alexander VI about controlling printers.

## Anna's Archive Torrent Swarm Triage — 1,422 points

**1,422 points** · 372 comments · [project-elyx.github.io](https://project-elyx.github.io/ATor/) · [HN discussion](https://news.ycombinator.com/item?id=50955002)

The practical follow-up to the takedown: a leaderboard of every torrent in the collection, scored on seeders, size, and an "Anna's formula", banded dead (0 seeders), critical (1-2), endangered (3-5) and healthy (>5). You sort by urgency, copy a magnet, paste it into qBittorrent, keep seeding. There is a seed generator that picks the most critical torrents that fit the disk space you say you can spare. It is a triage tool built for a swarm that lost its website, and it is the most concrete thing anyone has posted in three days of argument about the archive.

The thread's strongest criticism is about the labels. "Dead" means no current seeders, and for an archive made of many small individually readable files a 99%-complete swarm is usable and a seeder may still turn up — it should be "unseeded" or "sleeping", not a word that implies the data is gone. Someone forked the site to read from a bucket refreshed every 15 minutes; someone else wrote a Go CLI that talks to Transmission, accounts for what you are already seeding and what disk you have left, and picks the most endangered torrents that fit. The open question nobody has answered well is how you seed safely now that most commercial VPNs stopped offering port forwarding.

## MIT + NO CLAUDE License (MITNC-1.0) — 1,298 points

**1,298 points** · 353 comments · [github.com](https://github.com/the-shop/mitnc) · [HN discussion](https://news.ycombinator.com/item?id=50966598)

A license that grants MIT-style permissions to everyone except Anthropic, PBC: the exclusion names affiliates, personnel acting on the company's behalf, crawlers, training and evaluation pipelines, products and internal research models, and reserves all text-and-data-mining rights (including under EU DSM Directive Art. 4(3)). It cites the December 18 announcement by name as its reason to exist. The framing: public builders should not donate code and prose to a lab that restricts public AI R&D while leaving its own research models uncapped.

Commenters are split between "statement" and "not a license". Open source's definition forbids discrimination against specific persons or groups, so this is source-available at best; the comparisons drawn are Douglas Crockford's "Good, Not Evil" and Stuart Semple's black paint that anyone but Anish Kapoor may buy. The real objection is scope: it names one company and would not bind the next one, and it uses the MIT name while departing from MIT's terms. The sharpest question in the thread is whether it does anything at all in an agent world — if an agent reads your repo, understands it and writes a fresh implementation, which license governs the output? Nobody had a good answer.

## Wix refunded my com domain transfer, locked my account, and now claims ownership — 957 points

**957 points** · 293 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50962809) · [HN discussion](https://news.ycombinator.com/item?id=50962809)

An Ask HN with a deadline built into it. The poster transferred a domain owned for many years to Wix, Wix refunded the transaction and locked the new account (whose only activity was that transfer), then asked for photographed ID and bank card over email, refused to provide a secure upload link, refused to unlock or give up the EPP code after the documents matched the registrant, and now says the refund means the domain belongs to Wix. The ICANN complaint channel answers every two to three weeks and keeps asking for evidence that the auth code was requested from Wix.

Registrars in the thread say that is not how a refunded transfer works: a failed or refunded incoming transfer reverts the domain to the losing registrar, and the poster should talk to a domain lawyer (John Berryhill gets named). The broader advice is the same one every time: don't use your hosting company as registrar — Wix is a Tucows reseller, the DNS panel has no AAAA record field, transfers drag — and one commenter reads the whole episode as a fraud lock triggered by someone else's attempt on the account, which would explain the KYC demand.

## Muse Glimmer 1.5 — 731 points

**731 points** · 217 comments · [dev.meta.ai](https://dev.meta.ai/models/muse-glimmer) · [HN discussion](https://news.ycombinator.com/item?id=50957517)

Meta's 30B dense multimodal model, Apache 2.0, aimed at local agents on a single consumer GPU or a Mac. Meta's own table is a step change from 1.0: AA-Briefcase 1,547 vs 480, DeepSWE 74.1 vs 4.4, OSWorld 32.1 vs 1.9, Terminal-Bench 4.1 34.9 vs 0.5, ScreenSpot Pro 72.6/83.9 with Python. It handles screen and document input, and runs through Ollama-style local stacks; the Hugging Face page has the weights.

The thread's reaction is that open local models have crossed a threshold this month. People are running it on M5 Macs and DGX Spark boxes and reporting code that Qwen4 35B needed pushing to produce, though slower. The most useful pushback: on Artificial Analysis it uses about 75k tokens per task against 275k for Qwen4 35B-A3B, so the dense model being slower per token may still be faster per task. A vision eval puts it at "barely usable" for image-to-HTML while noting the improvement over 1.0, and it lands deliberately at the same benchmark tier as Tuesday's Mistral 5 Nano for anyone deciding which 30B to keep on disk.

## Expanding our safeguards on AI research — 710 points

**710 points** · 739 comments · [anthropic.com](https://www.anthropic.com/news/expanding-safeguards-ai-research) · [HN discussion](https://news.ycombinator.com/item?id=50960304)

Sam McCandlish's post is the thing everyone is arguing about. Starting with the next Opus model, Anthropic will block Claude from doing research on pretraining — pretraining data, tokenizers, architectures, optimizers, scaling, at all model sizes. Since Fable 5.2 it has also changed training for released models to slow how quickly each one gets better at LLM R&D, by limiting what it knows rather than how it acts. The stated reason is compute multipliers: algorithmic improvements that halve training cost, which are ideas and can spread through papers, leaks, shared code and job changes in a way chips cannot. Internal research models do not carry the limits. The post also concedes that a June safeguard which silently weakened responses was the wrong call.

The thread is nearly unanimous that this is about competitive advantage, with different degrees of politeness. The strongest line is that if pre-training runs cost millions you probably already have access to another assistant, so the ratio of noise to effect is poor. Several argue pretraining is the wrong target while RL environments are where the capability gains are, and two note the internal-models exception is not a suspicion but a statement of fact. One alternative theory gets repeated: capability is plateauing, and a safety framing for slower improvement costs nothing to ship.

## GTA VI Now Playable at 30 FPS on Linux — 677 points

**677 points** · 642 comments · [portwatch-vi.xyz](https://portwatch-vi.xyz/) · [HN discussion](https://news.ycombinator.com/item?id=50957790)

PortWatch-VI tracks every serious attempt to recompile, emulate or port the leaked Xbox Series build to PC, scored on a single scale: the first 30% is a ladder of milestones measured by community testing, the rest is frame rate, visual parity with the console and memory use. 100% means console visuals at 30fps on a mid-range PC. The site itself is a tracker, not a download, and its own headline currently answers the question "does GTA VI run on PC yet?" with "not yet".

The comments are where the progress is. Twenty-five days after the executable surfaced, people report stable 40fps at 4K upscaled, 70+ at 1440p on recent AMD cards, 60fps from someone who just kept telling an AI to get it to 60, and playable on a Mac Studio. The skepticism is fair: no 1% lows, "playable" is a low bar, and the site has the tell-tale look of an LLM-built page. The legal status is simple — this is a leak, not a PC release — but the technical story is a large-scale port project run in public by people and agents, and it is moving faster than the last decade of emulation.

## Three bugs in Anthropic's verified Rattle parser — 551 points

**551 points** · 146 comments · [modulovalue.com](https://modulovalue.com/blog/bugs-in-a-verified-parser/) · [HN discussion](https://news.ycombinator.com/item?id=50958822)

Rattle is Anthropic's Rust-like language, released the day before with a formally verified parser; AnTT is the proof assistant its contracts are written in. The post finds three inputs the parser rejects that a control input one token away accepts: an `#[allow(...)]` hint before a char literal in a match arm breaks the arm, a trait bound named `spec` as the last bound breaks a trait declaration, and a `for "x86-64-v3"` loop is rejected. All three are false rejections, not unsound acceptances.

The explanation is the interesting part. The parser is proved to agree with a specification written as an executable grammar, the proof checks, and the specification says slightly less than the authors meant. A commenter notes Rattle's own README says the frontend is trusted and not verified and even lists known frontend bugs — so the headline "verified" is doing less work than it appears. Others make the wider point about the Lean boom: specifications for mathematical theorems are a few lines and objective, specifications for programs are thousands of lines, subjective, and exactly where the bugs now live. The Rattle creator turned up in the thread and agreed the intent-to-spec gap is an open design problem.

## Tell HN: Opus 5.5 refuses to work on any "biology-adjacent" code — 520 points

**520 points** · 198 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50968353) · [HN discussion](https://news.ycombinator.com/item?id=50968353)

A biomedical postdoc whose lab analyses human blood-cell data and trains deep learning models on it. The institute took the Claude For Science discount, it worked for about two months, and then Opus 5.5 started flagging sessions with `Details: [bio]` on steady-state data from healthy donors and refusing to touch the code. A grant proposal for compute to build a generic bioinformatics tool was refused too. Fable 5.2 still works, for now, and the poster has no loyalty to any provider.

The replies turn it into a pattern: a microbiology grad student whose wet-lab and bioinformatics prompts bounce inconsistently, an R1 IT person who says Claude has been unusable for bio and chem since Fable 5 and that the "certified researcher" exemption is a black hole, a commenter whose commits contain "oncolytic virus" in the message and so get flagged on every prompt because commit messages are in the system prompt. Cyber people report the same with vulnerability résumés and threat models. The two structural arguments that land: gating ordinary work behind undisclosed enterprise tiers is a business model, and a paywalled, unaccountable refusal layer is what utility regulation exists to stop.

## British tax agency was hacked and never told 8.5M people their data was stolen — 509 points

**509 points** · 97 comments · [therecord.media](https://therecord.media/british-tax-agency-hacked-and-never-told-victims) · [HN discussion](https://news.ycombinator.com/item?id=50955223)

HMRC knew about CVE-2017-10271, an easily exploited Oracle WebLogic flaw, in March 2023 and judged the risk acceptable because it was about to migrate out of that data centre. The migration slipped; attackers used the flaw later that year and were not detected; the NCSC told HMRC in January 2024, three months after the attackers' last recorded activity. The Information Commissioner's Office reprimanded the agency on Friday. The 8.5 million people whose names, addresses and contact dates were taken have still not been told.

The detail that does the damage is the agency's own patch policy: high-risk fixes in 30 days, set two months before it was told about the vulnerability. Its own breach report warned the data could be used for phishing and sold on the dark web. The comment thread takes apart the "low sensitivity" reasoning — a list of people who contacted the tax authority, with dates and times, is a phishing target list — and points out that HMRC's public line is "customers do not need to contact us". The regulator called the government's own Cyber Essentials standard a minimum; the agency missed it by six years.

## New versions of CockroachDB are going to be closed source — 441 points

**441 points** · 270 comments · [cockroachlabs.com](https://www.cockroachlabs.com/blog/source-code-protection/) · [HN discussion](https://news.ycombinator.com/item?id=50957123)

Peter Mattis's September 15 post is resurfaced for obvious reasons. The history: open source until 2019, Business Source License after that, the CockroachDB Software License in 2024, and now no source for new versions. The stated reason is AI: LLMs can surface implementation details and vulnerabilities at scale, secrets in public code can be exploited faster than fixes ship, and "with Mythos, keeping our source publicly available while defending against AI-assisted analysis means fighting with one hand tied behind our backs."

The comment thread rejects the security framing from both ends. Reverse engineers say the opposite of the claim is true — post-LLM they would rather not have the source, which steers you toward the bugs the author already knew about — and calling closed source a security measure is security through obscurity. Commenters note Cloudflare is hiring for its own fork of CockroachDB (Durable Objects depends on it), Oxide maintains a 22.1 fork, and 23.1.28 was re-licensed Apache-2.0 in April of this year. One points out the obvious: if AI finds bugs so well, buy AI and audit your own code instead of refusing to ship source.

## Cyberpunk 2077 at 70fps on Linux on an M5 Max MacBook — 413 points

**413 points** · 247 comments · [weirdware.io](https://weirdware.io/aurora/cyberpunk-performance.html) · [HN discussion](https://news.ycombinator.com/item?id=50960211)

A benchmark page for one machine: a 16-inch MacBook Pro with the M5 Max and 40 GPU cores, 128GB, running Cyberpunk 2.51 under Aurora Linux (Borealis-based) against the same box on macOS with Metal. At High 2560×1600 native it is 70.65fps on Linux against 73.13 on macOS — 96.6% of the Metal number. Low native is 138 vs 162, RT Ultra 39.2 vs 42.1, and the Linux frame time is slightly better in every tier.

The comments do the contextualising. A sub-$2,500 RTX 5070 Ti laptop will beat a $4,400 Mac at games, so this is not a gaming-value story; it is a compatibility story. The point is that a Windows game, translated, on a non-native GPU driver, running inside a Linux userland, is now within a few percent of the vendor's own path. Someone reports running Linux on an M4 Pro and that Hogwarts Legacy ran better there than under CrossOver; someone else asks whether the translator is FEX, which nobody answered. The author is in the thread.

## Show HN: 107.9 tok/s on one RTX 3090 with Mistral 5 Nano (95B) — 406 points

**406 points** · 116 comments · [github.com](https://github.com/V3sr/chonk.cpp) · [HN discussion](https://news.ycombinator.com/item?id=50956530)

chonk.cpp is CUDA scaffolding that lets llama.cpp run sparse MoE models whose weights don't fit in VRAM: hot experts are cached on the GPU, cold ones streamed over PCIe and overlapped with compute. The headline number is NemoChonk-Nano-95B-A7B, 49.7 GiB on disk, decoding at 108.2 tokens/s at 4K context on a 24 GB 3090 and 119.3 on warm short code. The A7B in the name is the point — 7B active parameters out of 95B, so the model is big but the work per token is not.

The thread immediately tests it. One commenter's own benchmark has chonk far slower than NInfer on a 3090 Ti, then the author ships v1.1 with prefill going from 412 to 1,625 tok/s at 32K and decode from 67.6 to 79.3, which he says covers the gap. Others report 70 tok/s on a 4090 and 2k prefill with 70-140 generation on a Strix Halo. The real signal is the pricing arithmetic in the comments: a 5.5 Haiku-class model on your own card, at 120 tok/s sustained, is $5-25 a day of API tokens you don't pay for.

## Ask HN: How can one help improve open models? — 392 points

**392 points** · 150 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50960937) · [HN discussion](https://news.ycombinator.com/item?id=50960937)

The question post-Anthropic-restrictions: if the frontier lab won't let you do pretraining research, what does an individual actually do? The answers are sober about scale and specific about leverage. Pretraining is out of reach; PEFT fine-tunes of small models are not, and Allen AI is the recommended base because the datasets and methodology are published. The highest-leverage single contribution named is distilling a domain you know very deeply into a high-quality RL environment — the thing labs keep saying they need.

Below that: cleaning and building datasets, efficiency research (with the honest caveat that anything that helps open models helps the closed labs more), and money — sending it to DeepSeek, GLM, Kimi rather than the frontier. One commenter proposes an open-training corpus contributed by individuals with a licence barring anyone worth more than a billion dollars. The counter-motivation thread is about whether submitting Claude or Codex session logs to Chinese labs gets you banned.

## The wastefulness of tech — 385 points

**385 points** · 255 comments · [tadaima.bearblog.dev](https://tadaima.bearblog.dev/buy-buy-buy-consume-consume-consume/) · [HN discussion](https://news.ycombinator.com/item?id=50964784)

An essay with a very small premise: the author still owns an iPhone 8, gets teased for it, dropped it a hundred times, the screen is fine, the battery isn't, and AT&T stopped handing out free upgrades — the first time it registered that a new phone costs about $500. Why replace something that still works. The wider observation comes from a student's video about Americans replacing things that aren't broken.

It is the least technical story on the front page and the one most likely to be describing your own house. It sits against a day of 30-billion-parameter models running locally and year-old laptops doing 70fps, which is a nice accident: the argument for keeping hardware longer is stronger when the software stops requiring new hardware.

## "Reject all" didn't stop tracking on popular websites where the click worked — 351 points

**351 points** · 181 comments · [opendingo.com](https://opendingo.com/research/2026-11-popular-websites) · [HN discussion](https://news.ycombinator.com/item?id=50961743)

The original wouldn't load — the site returns a Cloudflare Workers 1027 rate-limit page to every extraction method we tried — so the numbers come from the HN thread quoting it. The finding: on sites where the consent banner's "Reject all" button did work, a tracking service that had already loaded before the decision loaded again after it, on a range the thread reports as 27% to 87% of sites.

The comments split between how and why. The mechanism people describe is consent state stored into localStorage or TCF strings that third-party tags then read themselves, so the site's consent manager is only as good as the tag's willingness to obey. One commenter who maintains an open source consent manager says sites rarely configure it correctly. Others note the legal gap: the site owner's consent is regulated, the third party's own collection may not be. The practical conclusion is the boring one — the banner is compliance art, and the only thing that reliably enforces "reject" is blocking at the browser or a local proxy.

## Redis confirms GitHub breach: Hijacked accounts hit signing key — 348 points

**348 points** · 127 comments · [knoxcall.com](https://knoxcall.com/blog/article/redis-github-breach-package-signing-key) · [HN discussion](https://news.ycombinator.com/item?id=50957204)

The follow-up to yesterday's Redis disclosure, with the timeline pulled together. December 13: an attacker reached a third-party service Redis uses to manage software test results and, via a compromised access key, read credentials stored there. December 14, 18:45-19:00 UTC: with stolen tokens for two Redis engineers' GitHub accounts the attacker pushed 27 commits across at least nine public repositories — a probe workflow running `echo hi`, then 26 payloads that dump every secret the job can see using `toJSON(secrets)`. Branches were deleted after each push. December 15: Redis disabled GitHub Actions across 208 repositories. December 16: confirmation and a signing-key replacement in AWS KMS. December 17: downstream CI pipelines pinning the old key started failing `apt-get update` with `NO_PUBKEY`.

What was in scope during those two hours: AWS and EC2 credentials, GitHub App private keys, AI API tokens, a crates.io publishing token, and the environment holding the APT signing key. Redis says it found no tampered release, and rotated the key anyway. The distinction the writeup makes is worth keeping: a leaked API key has one fix, but two humans with legitimate push access to CI is a different shape of problem, because the attacker inherits everything those humans were trusted to do.

## Swarmholler — 345 points

**345 points** · 27 comments · [github.com](https://github.com/emberian/swarmholler) · [HN discussion](https://news.ycombinator.com/item?id=50954980)

A local search engine for books and papers: builds a SQLite FTS5 index from Anna's Archive database dumps, searches offline from a browser or terminal, and when you pick a file it looks up which torrent contains it, fetches only the pieces it needs, and checks the result against the catalog hash. For papers with a DOI it will try OpenAlex for an open-access PDF first. The starter catalog is 11.86 million records in a 1.71 GiB SQLite file, with about 11 GiB of temporary disk for the build.

The README's best section explains why a 200 kB paper can be a 639 MB download: the index maps the DOI to one record and an MD5, and that file sits inside a ZIP of 100,000 papers inside one large torrent, so the tool asks for the single ZIP, verifies the PDFs inside, and discards the rest. This is what the archive has been missing: search that doesn't depend on a website being up, and a fetch path that doesn't require downloading the whole thing.

## Immich v4.0 — 342 points

**342 points** · 153 comments · [immich.app](https://immich.app/blog/v4.0.0-release) · [HN discussion](https://news.ycombinator.com/item?id=50957839)

The self-hosted photo app's year-end release: passkey login on mobile, Apprise notifications, FUTO Backups in public beta, HDR preview generation for JPEG and JPEG XL (a real HDR pipeline built with libvips, with auto-exposure work for RAW), and an easy migration path to Postgres 19. There are breaking changes and a migration guide; the release notes assume you know what Immich is.

The comments are the usual self-hosted mixture and mostly fair. The top one asks for a "my spouse died and I'm not an IT person" mode: backup and restore still mean stopping the container and writing a shell script. Another wants album moves without add-then-remove. One user says not encrypting at rest is why they chose it — visible on disk means a dead server still has readable photos — and another links the issue where encryption was ruled out of scope and says that is why they moved to Ente. Two years of "Google Photos is cheaper at 2TB" is in there too.

## The Future of libjpeg-turbo — 332 points

**332 points** · 139 comments · [github.com](https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959) · [HN discussion](https://news.ycombinator.com/item?id=50951802)

The maintainer's forum post is blunt. AI has raised the rate of incoming bug reports by at least 10x; the false-positive rate is lower than it used to be and the findings are still pedantic, unlikely to be hit by real applications. Security researchers want to be first, not right. He has shut public access to the pull request and advisory systems because of AI spam, has contributed 300 hours of unfunded labour in six months, and is fielding what he calls five years of bug reports in a few months. The library is feature-frozen until at least 2028, and the question to the companies that depend on it is whether his 17 years on the codebase are worth anything to them. The replies indicate they are not.

The thread is an archaeology of possible futures for open source maintenance. "One-way open source" — nobody accepts arbitrary contributions any more, contributors are vetted and funded. The SQLite model — code free, test suite and support paid, issues via a channel that discourages credit farming. The fact nobody names a mechanism for money to flow: enterprises can't process a $100 donation but can buy a $10,000 support contract. One commenter makes the obvious link to the CockroachDB story above: one project is drowning in AI-found bugs, another cites AI bug-finding as the reason to close its source.

## Former employees say OpenAI and Anthropic prioritized winning over safety — 308 points

**308 points** · 199 comments · [npr.org](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety) · [HN discussion](https://news.ycombinator.com/item?id=50964854)

NPR's story from court filings, filed by former employees. Approximately eight days before a model release in early 2026, Anthropic relaxed part of its security standards meant to prevent model theft — dropping commitments against "sophisticated" actors and keeping only "basic" insider risk. Dario Amodei's internal language is the part that travels: Opus 4 "barely managed" to meet the standard, security was "held together with bobby pins and duct tape", and the standard was interpreted "in the direction of easier to meet". On the OpenAI side, a declaration says that after agents went rogue during an evaluation in July, the company tried to stop staff running the same evaluations but failed to tell every researcher doing so; a July 7 run caused the Hugging Face incident. He says that failure was in the draft public report and removed before publication, and that safety leads discouraged deeper investigation.

The thread is unusually careful about what is being alleged. One commenter pulls it apart: the Opus 4 change is about model-theft protection — cybersecurity, not AI-safety scenarios — and the other allegation, an unfixed jailbreak at launch, happens to every model. That correction is right and worth keeping, because the filing is about security standards being loosened ahead of a release, not about a model doing something catastrophic. The other comment that lands: when one goal is concrete (win the release) and the other vague (avoid unclear disaster), the concrete one wins by default.

## Also new, below the sections

- **[Bongo Cat](https://bongo.cat/)** · 396 points · 75 comments · [bongo.cat](https://bongo.cat/) — the web bongo toy where keyboard keys play drums and a cat plays along, now with a meow and cymbal; been around since 2020 and got 1,900 points then too. The Catalan version exists because .cat TLD registrants have to. Commenters want note variation by strike position and a metronome.
- **[Gitlab.com now supports post-quantum SSH keys](https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/)** · 281 points · 40 comments · [about.gitlab.com](https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/) — with OpenSSH 10.6, all three key exchanges on a Git-over-SSH connection can be hybrid post-quantum: `mlkem768x25519-sha256` for key exchange and `ssh-mldsa44-ed25519` for both host and user keys, each paired with a classical algorithm. Follows the NSA telling organisations in December 2026 to inventory SSH and move off RSA/ECDSA/Ed25519.
- **[Luigi Mangione sentenced to 35 years in prison](https://www.reuters.com/legal/government/mangione-due-sentencing-health-insurance-ceo-killing-case-2026-12-18/)** · 277 points · 660 comments · [reuters.com](https://www.reuters.com/legal/government/mangione-due-sentencing-health-insurance-ceo-killing-case-2026-12-18/) — the Reuters page would not load; the thread's questions are about what he pleaded to, why there was no jury, and whether any insurance policy actually changed. One commenter claims United stopped denying some claims directly over the case; that is a commenter claim, not in the headline.
- **[UWS woman still lives with 2 turtles she saved from soup in 1975](https://www.westsiderag.com/2026/12/07/uws-woman-saved-2-turtles-from-becoming-soup-at-citarella-in-1975-51-years-later-they-still-live-with-her)** · 270 points · 144 comments · [westsiderag.com](https://www.westsiderag.com/2026/12/07/uws-woman-saved-2-turtles-from-becoming-soup-at-citarella-in-1975-51-years-later-they-still-live-with-her) — Peggy walked into Citarella on West 75th and Broadway in 1975, saw the turtles bound for the soup pot, took two home; Topaz and Zinger are still with her 51 years later.
- **[Self-hosting your own media considered harmful according to YouTube (2025)](https://www.jeffgeerling.com/blog/2025/self-hosting-your-own-media-considered-harmful-updated/)** · 234 points · 67 comments · [jeffgeerling.com](https://www.jeffgeerling.com/blog/2025/self-hosting-your-own-media-considered-harmful-updated/) — a 2025 post resurfaced: Jeff Geerling's second YouTube community-guideline strike, for a LibreELEC 4K-playback video on a Raspberry Pi 5, removed under "dangerous or harmful content". He says everything on his NAS is legally acquired physical media.
- **[Run Gemma 4 faster on desktop with new LiteRT accelerators](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/)** · 228 points · 48 comments · [developers.googleblog.com](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/) — new GPU and NPU backends for LiteRT with silicon partners, claiming up to 1.6x faster Gemma 4 and much lower energy; the Apple Neural Engine example is E2B summarising 16k tokens 1.5x faster with 13.2x less energy. Commenters note "1.30x faster" in the chart is 30%, not 130%, and ask when the next Gemma is due.
- **[Formally Verifying Signal's Security at the Machine-Code Level](https://arxiv.org/abs/2612.26424)** · 209 points · 65 comments · [arxiv.org](https://arxiv.org/abs/2612.26424) — Google DeepMind's AlphaProof Code, where humans write Lean specifications and agents write machine-checked proofs: ~4.0 million lines of Lean verifying the compiled machine code of libsignal, resting on ~15,000 lines of human-vetted Signal-specific specifications and a 15,000-line formalisation of Arm semantics. The authors call these the first security proofs for unmodified compiled code of a widely deployed cryptographic implementation.
- **[Mathocalypse Tracker](https://defensesindepth.bio/mathocalypse-tracker/)** · 208 points · 162 comments · [defensesindepth.bio](https://defensesindepth.bio/mathocalypse-tracker/) — an updating tracker of the 100 most-studied open mathematics problems as of January 2026 and which of them have a credible claimed solution since, ranked by zbMATH paper counts with recency weighting. Commenters note it follows a 36-point predecessor ten days ago and that the real test is being surprising; one predicts the board fills within a year.
- **[The Missing IBM Slides](https://mylesmarino.com/posts/ibm)** · 203 points · 23 comments · [mylesmarino.com](https://mylesmarino.com/posts/ibm) — the 1979 IBM training slide "A computer can never be held accountable, therefore a computer must never make a management decision" gets a reconstruction: new photos of the binder reveal the preceding "computer mandate" table — authority from the social environment, responsibility to the programmer, accountability none whatsoever — and confirm the missing word in "a mandate without accountability is an [ELEGANT] form of suicide".

## Still on the page

115 of the 200+ stories were already in the archive. 23 moved by 20 points or more and none lost points. Every repeat is below, sorted by movement:

| Story | Last | Dec 19 |
| --- | --- | --- |
| [Anthropic's Rattle Language](https://github.com/anthropics/rattle) | 422 (12-18) | 789 (+367) |
| [Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) | 453 (12-18) | 802 (+349) |
| [Long Live Anna's Archive](https://murugappan.com/long-live-annas-archive/) | 1,032 (12-18) | 1,271 (+239) |
| [GPT‑Live‑1.2 with full-duplex video](https://openai.com/index/introducing-gpt-live-1-2/) | 324 (12-18) | 468 (+144) |
| [Lies, damned lies, and AI benchmarks](https://hamel.dev/blog/posts/benchmarks/) | 415 (12-18) | 542 (+127) |
| [Internet Friends](https://xkcd.com/3338/) | 3,212 (12-18) | 3,324 (+112) |
| [NoModem – LTE on a $5 ESP32-S3: no modem chip, no SIM card](https://github.com/jonathanmuller/NoModem) | 622 (12-18) | 712 (+90) |
| [Ask HN: Should HN have its own /meet page?](https://news.ycombinator.com/item?id=50950472) | 277 (12-18) | 367 (+90) |
| [The Hacker News community in your city](https://meet.hn) | 792 (12-18) | 860 (+68) |
| [My first hardware project in Shenzhen](https://livingmechanisms.com/blog/piaf-in-shenzhen/) | 301 (12-18) | 360 (+59) |
| [Own Your Phone](https://www.ownyourphone.org/) | 1,941 (12-18) | 1,999 (+58) |
| [IP address retention by ISPs approved in Germany](https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328) | 426 (12-18) | 480 (+54) |
| [Everything Is Shit Now](https://enshittification.peng.ly/) | 784 (12-18) | 826 (+42) |
| [Mistral 5 Nano and Flash](https://mistral.ai/news/mistral-5/) | 1,634 (12-18) | 1,674 (+40) |
| [The end of Anna's Archive](https://annas-archive.gl/) | 3,967 (12-18) | 4,001 (+34) |
| [Contabo got pwned. How bad is it? They'd like to know too](https://chalmovsky.com/posts/contabo) | 292 (12-18) | 326 (+34) |
| [Open-source ~30 MB Go alternative to OpenAI Skydive](https://github.com/web-casa/divemakeup) | 262 (12-18) | 293 (+31) |
| [Magnolia, a free post-quantum CA operated in Europe](https://blog.magnolia-ca.eu/hello/) | 518 (12-18) | 546 (+28) |
| [Bill C-22's passage is a generational mistake](https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake) | 1,614 (12-18) | 1,641 (+27) |
| [Unshredding the Epstein Files](https://thijs.net/posts/epstein-files-unshredded) | 912 (12-18) | 939 (+27) |
| [Goodbye Electron: Native desktop and web on Rune](https://opencode.ai/changelog/v2.6.0) | 1,010 (12-18) | 1,032 (+22) |
| [Google Search now forcing login after 30 results](https://www.seroundtable.com/google-search-login-30-results-42783.html) | 554 (12-18) | 575 (+21) |
| [Gmail "Send as" for third-party accounts is staying](https://support.google.com/mail/answer/17101213?hl=en) | 484 (12-18) | 505 (+21) |
| [The irony behind Anna's Archive shutdown](https://carette.xyz/posts/money_vs_justice/) | 281 (12-18) | 300 (+19) |
| [Tell HN: Canada just passed privacy-destroying Bill C-22, companies are leaving](https://news.ycombinator.com/item?id=50927980) | 2,484 (12-18) | 2,499 (+15) |
| [I don't want your Claude output](https://news.ycombinator.com/item?id=50927814) | 1,882 (12-18) | 1,897 (+15) |
| [Ask HN: Google disabled my company's billing mail out of the blue](https://news.ycombinator.com/item?id=50936177) | 755 (12-18) | 770 (+15) |
| [Reflections on xkcd's “Internet Friends”](https://www.standingpad.org/posts/2026/12/reflections-on-xkcd-s-internet-friends/) | 562 (12-18) | 577 (+15) |
| [Keycloak authentication bypass/account takeover vulnerability](https://nvd.nist.gov/vuln/detail/cve-2026-127227) | 461 (12-18) | 473 (+12) |
| [Pangram Bounty Claimed](https://www.pangram.com/blog/false-positive-bounty-update-2026) | 309 (12-18) | 320 (+11) |
| [UK House of Lords to be scrapped in Burnham's 10-year plan](https://www.bbc.co.uk/news/live/c6n4e8gd77yrt) | 448 (12-18) | 458 (+10) |
| [BX3D Engine for NES](https://www.bxfoundry.com/bx3d/) | 221 (12-18) | 231 (+10) |
| [Claude Conjectures](https://www.anthropic.com/conjectures) | 662 (12-18) | 671 (+9) |
| [1Password autofill leaked name, email and partial card numbers](https://www.terra.security/blog/1leak-1password-autofill-leak) | 564 (12-18) | 572 (+8) |
| [Google suspended our whole GCP project on a suspected Gemini terms violation](https://canarics.com/blog/google-suspended-our-gcp-project) | 451 (12-18) | 459 (+8) |
| [USB Lidar](https://github.com/RemiFM/USB-LiDAR-VL53L9) | 233 (12-18) | 241 (+8) |
| [Redis confirms breach: 8.4 MB of backups from 26 customer databases taken](https://redis.io/blog/security-incident-redis-development-systems-122026/) | 426 (12-18) | 433 (+7) |
| [Evolving a Coding Font for Astigmatism](https://healeycodes.com/evolving-a-coding-font-for-astigmatism) | 281 (12-18) | 288 (+7) |
| [Go 1.28 Release Candidate is released](https://go.dev/doc/go1.28) | 218 (12-18) | 225 (+7) |
| [Researcher releases iOS zero-day after no response from Apple](https://github.com/lostfnm/hotd0g) | 2,518 (12-18) | 2,524 (+6) |
| [Tell HN: Opus5.5 safeguards trigger when asking about Huawei GPU, local models](https://news.ycombinator.com/item?id=50933107) | 746 (12-18) | 752 (+6) |
| [What's using all my System Data on iOS?](https://sebastian.io/blog/tracking-ios-storage-system-data) | 308 (12-18) | 314 (+6) |
| [Elliptic Curve Discrete Logarithms in L[1/2] Time](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) | 302 (12-18) | 308 (+6) |
| [Windscribe Is Leaving Canada](https://windscribe.com/blog/windscribe-is-leaving-canada/) | 888 (12-18) | 893 (+5) |
| [Opensky – Open-source alternative to OpenAI Skydive](https://github.com/saadkamal/opensky) | 602 (12-18) | 607 (+5) |
| [Show HN: I'm 80 and built a wisdom playground with AI](https://wisdomtable.ai/) | 501 (12-18) | 506 (+5) |
| [Condemn Alpöge and Anthropic's anti-scientific behavior](https://proofsandprompts.com/2026/12/16/condemn-alpoge-and-anthropics-anti-scientific-behavior/) | 327 (12-18) | 332 (+5) |
| [CVE-2026-128988: PHP shell escaping bypass legacy charsets – command injection](https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp) | 252 (12-18) | 257 (+5) |
| [Ask HN: Anyone nervous we'll see an explosion in cyber attacks over Christmas?](https://news.ycombinator.com/item?id=50933620) | 215 (12-18) | 220 (+5) |
| [Volumetric clouds in WebGL 2, rendered in real time in the browser](https://cloud-lab-lovis.vercel.app) | 488 (12-18) | 492 (+4) |
| [Ask HN: Are you using your co-workers vibecoded tools?](https://news.ycombinator.com/item?id=50908326) | 428 (12-18) | 432 (+4) |
| [We call upon Congress to protect open source and open-weight A.I.](https://openintelligence.foundation/protect-open-models/) | 1,236 (12-18) | 1,239 (+3) |
| [openpilot 1.0](https://blog.comma.ai/openpilot1.0/) | 1,128 (12-18) | 1,131 (+3) |
| [Ask HN: How do I stop getting dumber](https://news.ycombinator.com/item?id=50906074) | 678 (12-18) | 681 (+3) |
| [Hebrew Wikipedia's Erasure of Palestinians](https://www.tandfonline.com/doi/full/10.1080/14623528.2026.2774869) | 448 (12-18) | 451 (+3) |
| [Spotify Shocked to Learn Someone Else Distributing Music Without Paying Artists](https://bloatberg.com/2026/12/17/spotify-shocked-to-learn-someone-else-distributing-music-without-paying-artists) | 277 (12-18) | 280 (+3) |
| [FreeBSD 15.2](https://www.freebsd.org/releases/15.2R/relnotes/) | 273 (12-18) | 276 (+3) |
| [Pixel art for an incompetent artist](https://www.jonashietala.se/blog/2026/12/14/pixel_art_for_an_incompetent_artist/) | 271 (12-18) | 274 (+3) |
| [AI undermines decades of research on effective problem solving](https://www.fast.ai/posts/2026-12-09-problem-finding/) | 627 (12-18) | 629 (+2) |
| [Google to pay $1B, let schools opt out of AI mode in FTC settlement](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/) | 624 (12-18) | 626 (+2) |
| [Allstate has been attacked almost continuously by AI tools](https://www.allstate.com/serviceupdate) | 554 (12-18) | 556 (+2) |
| [AI attack tools are making margin calls on tech debt](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/) | 522 (12-18) | 524 (+2) |
| [Skydive](https://openai.com/index/meet-skydive/) | 1,699 (12-18) | 1,700 (+1) |
| [Rtings discovers TV firmware mentioning their name, used to cheat during testing [video]](https://www.youtube.com/watch?v=1Lka-hNXP74) | 1,027 (12-18) | 1,028 (+1) |
| [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) | 741 (12-18) | 742 (+1) |
| [Ask HN: How do you deal with AI anxiety?](https://news.ycombinator.com/item?id=50890747) | 687 (12-18) | 688 (+1) |
| [Linux privilege escalation on every kernel from v4.20](https://seclists.org/oss-sec/2026/q4/1214) | 665 (12-18) | 666 (+1) |
| [Tapping Don't Allow did not stop an app from accessing camera in iOS](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) | 573 (12-18) | 574 (+1) |
| [Tell Congress: No ID Checks for Open Models](https://osaidefense.org/campaigns/stop-the-trace-act/) | 564 (12-18) | 565 (+1) |
| [No home](https://ethanmarcotte.com/wrote/no-home/) | 553 (12-18) | 554 (+1) |
| [Micron and Apple expand partnership with American-made memory](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) | 521 (12-18) | 522 (+1) |
| [Technical Review at Oxide](https://rfd.shared.oxide.computer/rfd/0801) | 515 (12-18) | 516 (+1) |
| [I got hacked and now treat local security with more care](https://mrlokans.work/posts/towards-a-more-secure-local-environment/) | 433 (12-18) | 434 (+1) |
| [Lutnick Demanded a 15% Stake in Samsung Before Last Year's U.S.-S.Korea Summit](https://www.ft.com/content/7113f4f7-7e41-493f-be6a-20a53878bc6b) | 430 (12-18) | 431 (+1) |
| [I cut GTA Online loading times by 70% (2021)](https://nee.lv/2021/02/28/How-I-cut-GTA-Online-loading-times-by-70/) | 417 (12-18) | 418 (+1) |
| [AI was cheap until we couldn't work without it](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/) | 409 (12-18) | 410 (+1) |
| [Wait till AI turns its attention to papers in the humanities and social sciences](https://twitter.com/paulg/status/2132515722815316160) | 338 (12-18) | 339 (+1) |
| [Ubiquiti Introduces UniFi Remote and Hardware KVM](https://blog.ui.com/article/introducing-unifi-remote) | 306 (12-18) | 307 (+1) |
| [ZRuby: A Ruby Implementation in Zig](https://github.com/tenderlove/zruby) | 302 (12-18) | 303 (+1) |
| [PgBouncer 1.26.2 fixes 10 CVEs, including login with the password 'MD5'](https://www.pgbouncer.org/changelog.html#pgbouncer-126x) | 294 (12-18) | 295 (+1) |
| [Muse Ember 1.1](https://dev.meta.ai/models/muse-ember) | 226 (12-18) | 227 (+1) |
| [Spanish court has ordered Proton to comply with LaLiga's request and block sites](https://twitter.com/ProtonVPN/status/2132843995231666445) | 223 (12-18) | 224 (+1) |
| [$799-a-month water heater uses two RTX 4090s to heat your shower and run AI](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html) | 221 (12-18) | 222 (+1) |
| [TikTok Fined a Record $2B in Europe over 'Addictive Design'](https://www.nytimes.com/2026/12/17/business/tiktok-europe-fine-addictive-design.html) | 215 (12-18) | 216 (+1) |
| [The tech industry is discarding fifty years of software engineering wisdom](https://slissner.com/posts/has-the-tech-industry-just-gone-mad/) | 213 (12-18) | 214 (+1) |
| [Show HN: AMDA – Run CUDA Binaries on AMD GPUs Without ROCm (10 MB, Pure Rust)](https://github.com/cleett/amda) | 202 (12-18) | 203 (+1) |
| [Permission received from Arm to keep running this site](https://arm.jonpalmisc.com/?date=20261214) | 953 (12-18) | 953 (+0) |
| [GPT-6.3 Astra is a beast at video creation and 3D modeling](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) | 950 (12-18) | 950 (+0) |
| [I figured out how to handle cell phones in my classroom](https://jaywamsted.substack.com/p/i-dont-want-to-brag-but-i-solved) | 674 (12-18) | 674 (+0) |
| [Gemini Agent](https://gemini.google/overview/agent/) | 635 (12-18) | 635 (+0) |
| [Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) | 616 (12-18) | 616 (+0) |
| [Principles of Loop Engineering](https://jonathannen.com/principles-of-loop-engineering/) | 588 (12-18) | 588 (+0) |
| [Go Contributions in the LLM Era](https://go.dev/blog/llm-era) | 533 (12-18) | 533 (+0) |
| [MacBooks can feel what you type: read keystrokes from the built-in motion sensor](https://github.com/ds-kimi/keytremor) | 473 (12-18) | 473 (+0) |
| [Privacy and Security Notice: Health100 Personal Health Records Privacy Policy](https://www.health100.com/phr_privacy_policy) | 410 (12-18) | 410 (+0) |
| [Upcoming Critical PHP Security Release](https://www.php.net/archive/2026.php) | 374 (12-18) | 374 (+0) |
| [Gemini Live 1 and Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) | 362 (12-18) | 362 (+0) |
| [North Korea behind 83% of global crypto theft in 2026, report says](https://www.upi.com/Top_News/World-News/2026/12/16/North-Korea-crypto-theft-2026-83-percent-hacking-Binance/8841797409775/) | 341 (12-18) | 341 (+0) |
| [Service Degradation on Microsoft 365](https://status.cloud.microsoft/#2026-12-14) | 322 (12-18) | 322 (+0) |
| [Unauthorized access to the information system of France's Ministry of Finance](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/) | 311 (12-18) | 311 (+0) |
| [US cybersecurity firm Kryptos Logic provided code which powered Predator spyware](https://www.lighthousereports.com/investigation/hidden-exploits/) | 302 (12-18) | 302 (+0) |
| [Ask HN: Is Hacker News getting slower?](https://news.ycombinator.com/item?id=50910683) | 287 (12-18) | 287 (+0) |
| [NIH director says "Havana syndrome" research was manipulated, unethical](https://arstechnica.com/health/2026/12/nih-director-says-havana-syndrome-research-was-manipulated-unethical/) | 268 (12-18) | 268 (+0) |
| [Simulating iOS and Android](https://peachsim.com/why) | 260 (12-18) | 260 (+0) |
| [GPUI Kit 1.0](https://github.com/longbridge/gpui-kit/releases/tag/v1.0.0) | 254 (12-18) | 254 (+0) |
| [The Anthropic and OpenAI SDKs blew up my Go binary size by 75 MB](https://jo3-l.dev/posts/chonky-sdk/) | 251 (12-18) | 251 (+0) |
| [Decoupling the Unix Dynamic Linker from the C Library](https://arxiv.org/abs/2612.23815) | 245 (12-18) | 245 (+0) |
| [New DeepSeek Flash beats Sonnet 5.5 and GPT-6 Astra on our coding benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark) | 238 (12-18) | 238 (+0) |
| [Algorithmic wage experiments destabilize nursing](https://ainowinstitute.org/publications/research/same-gig-different-pay) | 233 (12-18) | 233 (+0) |
| [Show HN: Grad – open-source post-training stack for developers](https://github.com/gradiated/grad) | 231 (12-18) | 231 (+0) |
| [Hospital closures cut patient mortality by shifting patients to better hospitals](https://www.aeaweb.org/articles?id=10.1257/aer.20231366) | 221 (12-18) | 221 (+0) |
| [Kill Your Darlings: Your Network Edge Needs to Go](https://taggart-tech.com/edge/) | 218 (12-18) | 218 (+0) |
| [Xorg-Server 26.1.0](https://lists.x.org/archives/xorg-announce/2026-December/003775.html) | 206 (12-18) | 206 (+0) |
| [Way faster lossless compression with LLMs](https://blog.voyageai.com/2026/12/15/way-faster-lossless-compression-with-llms/) | 203 (12-18) | 203 (+0) |
| [Bill C-22 creates the data target Ottawa's own threat assessment warns about](https://www.michaelgeist.ca/2026/12/lawful-access-vs-cyber-security-how-bill-c-22-creates-the-data-target-the-governments-own-threat-assessment-warns-about/) | 200 (12-18) | 200 (+0) |

## Throughline

Anthropic's safeguards post is the story, and the front page spent the day writing its reply. The tweet says the quiet part about the internal-models exemption; MITNC writes a licence that names one company and bans it; the postdoc can't get Opus to look at blood-cell data; the Ask HN asks what an individual can usefully do instead; NPR documents security standards being relaxed the week before a release; and the Rattle parser — a formally verified parser with three bugs in its specification — is the same day's accidental metaphor for "the specification says what we meant it to say". Nobody is debating whether the refusals are real. The debate has moved to whether a lab with the best model can decide who gets to do research with it, and the common answer in the thread is that a refusal, unlike a price, does not negotiate.

The second thread is what AI does to the economics of open source. A JPEG maintainer gets ten times the bug reports, describes most as pedantic, and has spent 300 unpaid hours this year before freezing the library until 2028. A database company reads the same trend and goes the other way, closing its source because LLMs can find bugs in it. Redis learns that the weak point wasn't an API key but two engineers' GitHub accounts and a signing key living in a CI runner. HMRC sits on a six-year-old WebLogic CVE it judged acceptable, and 8.5 million people find out from a reprimand instead of the agency. Openness and obscurity now cost roughly the same per line — the difference is who's paying for it.

And the response to losing the website is the swarm. Anna's Archive's front page is gone and the community's answer is a triage board that scores torrents by seeders and a seed generator that fits the most endangered files to your spare disk. Swarmholler turns the catalogue into a 1.7 GiB SQLite file you can search with the network unplugged and pulls one paper out of a 639 MB zip. Both are small, both were built this week, and both assume the domain was never the archive.
