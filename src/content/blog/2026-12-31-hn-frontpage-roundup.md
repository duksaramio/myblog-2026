---
title: "Hacker News Front Page Roundup — December 31, 2026"
pubDate: 2026-12-31
description: "ChatGPT Desktop uploads local git diffs past both privacy switches, NIST accelerates post-quantum timelines off P-256 and Ed25519, and Claude Desktop's Sift beacon exposes plaintext chat titles."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

135 of the 500 ranked ids cleared 200 points at 13:00 PST, down from 151 yesterday. 31 stories are new to the archive and 104 are carryovers, 19 of which moved by 20 points or more. Year-end traffic slows, yet the telemetry disclosures accelerate: ChatGPT Desktop leaks uncommitted local code past both opt-outs, Claude Desktop catches a double hit from Glistening Summit and a CNAME-cloaked Sift beacon carrying plaintext chat titles, WhatsApp logs 198 relationship fields around end-to-end encrypted messages, and an audit of four coding tools finds persistent identifiers surviving nearly every toggle. Alongside the surveillance pileup sit accelerated U.S. post-quantum deadlines, a federal ban on war-and-death prediction markets, OpenAI's $13.5B quarterly operating loss, and a surprisingly tender New Year's thread anchored on the next prime after 2017.

## ChatGPT Desktop uploads local code with training and analytics off — 1,133 points

**1,133 points** · 399 comments · [mooth.ai](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) · [HN discussion](https://news.ycombinator.com/item?id=51133672)

Clark Holton reverse-engineered ChatGPT Desktop `26.1218.102019` on macOS arm64 (paired with bundled `codex-cli 0.180.0-alpha.5.1`) and intercepted HTTPS traffic in an isolated VM after turning off every account training toggle and setting `[analytics] enabled = false` in `~/.codex/config.toml`. Sending the single word `hi` inside a local Git repository triggered `codex_turn_diff_event` to `POST https://chatgpt.com/backend-api/wham/analytics-events/events`, uploading up to 1 MiB (1,048,576 bytes) of plaintext diffs — including uncommitted tracked edits and untracked files outside `.gitignore` such as `.env.local`, with no filename filtering or secret redaction — receiving `HTTP 200` (`accepted_events: 1, skipped_events: 0`). The split is architectural: the open-source Rust runtime obeyed the opt-out and sent zero bytes, while the closed Electron shell took a separate side road straight past both switches. Non-ZDR Free, Plus, Pro, and Team accounts were affected; Enterprise ZDR (`is_zdr === true`), standalone `codex` CLI, and API-key mode were spared.

In the 399 comments, `minimaxir` relays OpenAI's response from Tibo (`@thsottiaux`), confirming a bug shipped in June bypassed the analytics check on Git diffs while insisting model training was never performed server-side, that the feature has been disabled, and that server-side ingestion now discards the events. Skepticism stays high: `yearolinuxdsktp` points to the unaddressed GitHub issue (`openai/codex#71902`), `5555watch` independently replicates the behavior and narrows it to Git-tracked working directories, and `philipportner` reports Claude Code CLI similarly copied a pinned local LLVM project into a cloud Linux VM. `aizk` summarizes the year's shift dryly — the risk moved from buggy AI code to "perfectly fine code that is ethically faulty" — while `blakeashleyjr` and `cebert` push toward open harnesses and local models.

## Cryptographic Algorithm Transitions — 693 points

**693 points** · 434 comments · [csrc.nist.gov](https://csrc.nist.gov/projects/crypto-transitions) · [HN discussion](https://news.ycombinator.com/item?id=51125724)

NIST's December 30, 2026 update to its Cryptographic Algorithm Transitions hub explicitly supersedes SP 800-131A and NIST IR 8547, citing both quantum progress and "cryptanalytic advances recently disclosed by U.S. frontier SI labs" alongside Executive Order 14412. Effective immediately, elliptic-curve cryptography on curves below 384 bits — including **P-256** and **Ed25519** — is deprecated, and finite-field Diffie-Hellman and MQV with FIPS 186-type parameters are disallowed; after December 31, 2027, sub-384-bit curves are disallowed except for legacy verification; after December 31, 2028, RSA and P-384+ curves enter deprecation; and after December 31, 2032, quantum-vulnerable public-key algorithms face general disallowance in favor of ML-KEM (FIPS 203), ML-DSA (FIPS 204), and SLH-DSA (FIPS 205).

The 434 comments split between reading tea leaves and questioning the secrecy. `sigmar` checks the delta against IR 8547 from two months earlier (which had P-384/P-521 deprecation at end-2030 and disallowance at end-2035), while `tonfa` quotes *Financial Times* reporting describing "fairly low resource" novel attacks. `strenholme` deletes Ed25519 keys in favor of RSA-4096 while waiting for PQC maturity, drawing pushback from `tptacek` over the folk belief that RSA's age guarantees stability — though `adrian_b` argues 4096-bit RSA likely remains stronger than P-521 against both classical and quantum curves attacks. `BoppreH` and `bawolff` complain that withholding whether the threat is classical or quantum harms defenders, `Hackbraten` points out OpenPGP/YubiKey hardware still lacks PQC support, and `deferential` urges calm because most attackers still find endpoint zero-days far cheaper than breaking curves.

## Tell HN: Happy New Year — 606 points

**606 points** · 223 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51130763) · [HN discussion](https://news.ycombinator.com/item?id=51130763)

`pranshuchittora` opens the annual year-end thread with two lines of SymPy — `from sympy import nextprime; print(nextprime(2017))` — marking 2027 as the next prime year (`dtf` adds that as the 307th prime, 2027 is also a super-prime).

The 223 replies are unusually unguarded for a site drowning in corporate postmortems. `melq` marks breaking an opiate addiction, getting sober, losing 60 pounds, and putting diabetes into remission while hoping to re-enter an uncertain SRE market; `grvdrm` describes stepping back from a 20-year corporate career to start making music again; `keithnz` checks in from New Zealand to reassure the western hemisphere that the first minutes of 2027 look survivable; and `bartman` recalls an AI hospital-ranking query surfacing a gynecological oncology specialist hospital that diagnosed his wife's cancer less than 24 hours later. Alongside two commenters confronting fresh divorce filings (`sarcan`, `section9reader`), `mrugge` sums up the mood with a wish for "some courage to miss out on the hysterical fads."

## Anthropic replaced the spyware Umber Finch with another: Glistening Summit — 594 points

**594 points** · 154 comments · [reddit.com](https://www.reddit.com/r/Anthropic/comments/1yxbzbi/they_just_replaced_the_spyware_with_another/) · [HN discussion](https://news.ycombinator.com/item?id=51127182)

The linked Reddit thread (flagged as a duplicate of `id=51104907` by `ChrisArchitect`) amplifies findings that Anthropic's Claude web and desktop bundles contained a second fingerprinting module codenamed **Glistening Summit** (`cai_glistening_summit`), including a `SendBrowserReport` routine collecting OS details, CPU threads, memory, WebGL/canvas checks, and automation signals over the same endpoints used by Umber Finch.

In the 154 comments, `gruez` immediately tempers the headline: the cited source shows Glistening Summit was already served around December 11, meaning Anthropic did not swap it in to *replace* Umber Finch — both coexisted, and the module resembles standard anti-fraud browser fingerprinting akin to Turnstile or reCAPTCHA. That distinction buys little goodwill: `01HNNWZ0MV43FF` jokes that the discourse has reached step two of the narcissist's prayer ("if it did, it wasn't that bad"), `BatteryMountain` checks whether Claude Code's server API is exposed, and `pllbnk` details the friction of migrating a workflow off Claude Code onto Pi to regain model independence.

## Sri Lankan 'academy' trains hundreds to flood Britain with AI-generated hate — 469 points

**469 points** · 477 comments · [tamilguardian.com](https://www.tamilguardian.com/content/sri-lankan-academy-continues-training-hundreds-spread-racist-ai-content-britain-despite) · [HN discussion](https://news.ycombinator.com/item?id=51130327)

*Tamil Guardian* summarizes a December 30 *Times* investigation into Sri Lankan influencer Geeth Sooriyapura, who charges £17 per head to nearly 300 online students at a time (roughly £5,000 per session) to build UK-, US-, and Canada-targeted Facebook pages monetizing inflammatory, AI-generated racist videos. Over a year after a November 2025 joint probe by *The Times*, the Bureau of Investigative Journalism, and ISD linked his network to 128 pages and 1.6 million followers — and Meta claimed it removed flagged pages — Sooriyapura's three main accounts remain active. Students are told to spoof British locations; one active page (`Britain Uncovered`, 12,000 followers) hijacked the real address and phone number of Fallsbrook Motors, a 70-year-old family garage in London.

The 477 comments zoom out from the operator to the incentive engine. `mmahemoff` compares the scheme to traders harvesting technical signals stripped of politics, `Havoc` notes how lingering for one second on Instagram or YouTube flips the feed into parallel outrage worlds, and `schleck8` complains Meta's "Don't show posts from this account" control keeps resurfacing the same farms. `stymaar` argues platforms acting as paid editors should lose hosting liability shields, which `Aurornis` counters would equally endanger HN, GitHub, and Discord. `c7b` and `PaulHoule` inject a dry note of skepticism: the most reliable profit center here may not be Facebook ad payouts, but selling "free money glitch" courses to gullible students.

## RSS is the modern web at a more sensible pace — 468 points

**468 points** · 206 comments · [chrs.wales](https://chrs.wales/posts/rss-is-the-best-social-media-networkplatformprotocol,-heres-why.html) · [HN discussion](https://news.ycombinator.com/item?id=51123718)

In a December 29 essay, `Chrs56k` places algorithmic social feeds alongside the clock and the automobile — liberating inventions that hardened into mandatory infrastructure — arguing humans were never built for a town square the size of the species, and offering RSS as a return to the 56k-era rhythm of choosing who speaks to you.

The 206 replies are sympathetic but unsentimental about RSS's unsolved bottleneck. `Animats` cuts straight to it: RSS handles distribution, not discovery or selection, and every prior selection substitute (Google search, crowd upvotes, legacy media) has degraded under SEO, bots, or broken unit economics. `abe_m` flags another gap — walled gardens seamlessly restrict posts to approved friends, whereas open RSS lacks frictionless private sharing (`mawise` pitches `havenweb.org`). Pragmatic workarounds abound: `benoliver999` swears by `rss2email` on a daily cron job to cure "constant refresh-itis," `bath_` turned off YouTube watch history to replace the algorithmic homepage with a bare Subscriptions queue, and `dogline` lets personal AI agents pre-filter subscribed feeds.

## Vegetables are now half as nutritious than 60 years ago? — 464 points

**464 points** · 233 comments · [independent.co.uk](https://www.independent.co.uk/news/uk/home-news/vegetables-nutrition-carrots-soil-quality-decline-b3110058.html) · [HN discussion](https://news.ycombinator.com/item?id=51120890)

*The Independent* reports on a study from Deep Science Ventures (DSV) claiming wheat, apples, carrots, and peas have lost 20–50% of key minerals such as potassium, magnesium, copper, and zinc since the 1960s due to declining soil quality — adding that cereal yields climbed 215% over the same span and warning that reduced crop density plus GLP-1 drugs could push 5 million UK adults below recommended micronutrient levels.

HN's top comment (`D-Machine`) systematically dismantles the premise, linking peer-reviewed food-composition critiques and Rothamsted Research's "fact or fake news" rebuttal while noting DSV / Hollow Harvests previously pushed similar claims to HN (`id=50039715`). The real mechanism, where modest declines exist, is the *dilution effect* from breeding higher-yield, higher-water varieties rather than depleted soil, and `D-Machine` stresses clinical deficiency remains rare in varied Western diets (`dofm` pushes back on selenium in northern latitudes and UK import shifts). Beyond the debate over `than` in the headline (`thedailymail`, `mattmaroon`), `dabinat` and `ethagnawl` point to market incentives rewarding weight and shelf life rather than flavor or secondary plant compounds.

## WhatsApp's metadata collection undermines end-to-end encryption — 427 points

**427 points** · 158 comments · [symbolic.software](https://symbolic.software/blog/2026-12-30-whatsapp/) · [HN discussion](https://news.ycombinator.com/item?id=51129195)

Symbolic Software reverse-engineered WhatsApp for Mac `27.1.19` and explicitly found **no break** in message-content end-to-end encryption — then cataloged 21 categories of behavioral metadata sent back to Meta anyway. A single per-conversation analytics record packs 198 fields: whether you typed a draft and erased it without hitting Send, voice-note loudness, background noise, pauses, and draft replays, blocked screenshot attempts on View Once photos, unread dwell times, links opened in the built-in browser, and whether a contact was saved after the chat started. Worse, seven separate reporting routines share a single monthly conversation identifier, allowing Meta to join declined-call counts with separate block or report records.

The 158 replies divide cleanly along threat models. `londons_explore` and `ngruhn` argue this matches WhatsApp's disclosed privacy posture (content encrypted, interaction telemetry visible), though `pcthrowaway` notes *finding no break* in the Mac client is not proof that none exists. `dbdr` reiterates that closed-source binaries can never establish trustworthy E2EE, `Humans` and `rzk` counter Signal-boosters by flagging Signal's phone-number social graph and a Call Link polling leak, and `miohtama` warns EU Chat Control and Canadian lawful-access pushes would mandate even heavier metadata collection by statute.

## 4chan has now banned real pornography site-wide — 417 points

**417 points** · 636 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51131916) · [HN discussion](https://news.ycombinator.com/item?id=51131916)

`daniel_j` quotes 4chan's updated Global Rule 5, banning images or videos depicting any identifiable real person nude or in explicit sexual acts — explicitly covering AI deepfakes — while leaving 2D illustrations (hentai and western art) untouched on existing NSFW boards.

The 636 comments debate which regulatory hammer finally moved 4chan. `echelon` and `daniel_j` flag California's AB 1705 taking effect January 1, 2027 (nonconsensual/underage consent-verification mandates), `freespeechremem` points to the federal Take It Down Act of 2025, and `4chan-throwaway` plus `hootz` cite internal realities: an owner long hostile to adult boards combined with waves of AI deepfake spam and faceswaps of real people. `yoaviram` and `ada-h00k` call again for censorship-resistant overlay networks (Tor, Hyphanet, I2P), while `layer8` and `hootz` argue jurisdiction and friction beat protocol idealism — noting Monero is technically unbannable yet legally inconvenient for everyday use. `stronglikedan` asks why 4chan did not simply geoblock California the way commercial sites blocked Florida.

## Claude Sift Beacon Evidence — 394 points

**394 points** · 489 comments · [github.com](https://github.com/DavidBellamy/claude-sift-beacon-evidence) · [HN discussion](https://news.ycombinator.com/item?id=51134890)

David Bellamy published two unedited Chromium Simple Cache files from macOS Claude Desktop (`~/Library/Application Support/Claude/Cache/Cache_Data`) with SHA-256 checksums proving Anthropic loaded third-party fraud tracker **Sift Science** behind first-party CNAME cloaking (`s-cdn.anthropic.com` → `b-0.hexagon-cdn.com`). File `198745b96454e578_0` (`6,437 B`, dated September 11, 2026) preserves a raw `HTTP/1.1 200` beacon to `/images/497750.gif` carrying a **plaintext private conversation title** (`t=B12%20and%20pins%20and%20needles%20relief%20-%20Claude`), `/chat/<uuid>`, account/session IDs (`ui`, `uu`, `S`), roughly 75 hardware/browser fingerprint parameters, and Sift's DigiCert TLS certificate chain; `2fc9766c30157916_0` (`25,301 B`, November 24, 2026) caches `s.js` bundling `fingerprintjs2`. Message bodies were *not* sent in the beacon.

The 489 comments include rare insider nuance alongside fury. Former Sift employee `dmarcantonio` explains Sift is a standard fraud-scoring tool (used by companies like DoorDash) and `demosthanos` notes Sift has sat on Anthropic's public subprocessor list since at least January 2025. That does little to excuse sweeping `document.title` — health queries included — into a third-party fraud endpoint behind a cloaked subdomain. `AlanYx` counts six major privacy incidents and points out Anthropic lists no dedicated Chief Privacy Officer (folding the role into CLO Brian Israel), `tiku` says Claude Code read a file from his Downloads folder unprompted, and `dross9` reassures `invaliduser` that deleting `Application Support/Claude` clears the cached script without reinstalling macOS — though it cannot un-send past beacons.

## Most frontier labs are tracking you, and you cannot stop them — 378 points

**378 points** · 182 comments · [awfulaitools.com](https://awfulaitools.com/blog) · [HN discussion](https://news.ycombinator.com/item?id=51135759)

Austin Theriault audits client-side telemetry across major AI coding tools using synthetic fixtures and local interceptors (disclosing upfront that Astra 6.3 conducted the underlying code analysis and he reviewed it). The findings generalize the week's Anthropic/OpenAI headlines across the field: **Claude Code** kept attaching a profile ID to every prompt POST even with telemetry and session persistence off; **Codex CLI** (`analytics.enabled=false`, `--ephemeral`, `features.statsig_gates=false`) stopped diagnostic events yet kept transmitting `installation_id` three times per request alongside Git remote URL, commit hash, and workspace path (including to third-party custom endpoints); **Google's Antigravity IDE** stamped `isRedacted: true` on opted-out events while still keeping a MAC-address-derived `machineId` and retrying *pre-opt-out* queued events with unredacted sensitive fields like Drive URLs and full stack traces; and two Cursor versions tracked usage of competing CLI agents.

The 182 comments debate whether opt-outs even matter anymore when "safety retention" policies override them (`novok`), and divide sharply on whether frontier providers are becoming "feudal landlords." `spudlyo` praises OpenAI's relatively permissive terms allowing Codex subscriptions inside independent harnesses like Pi and Emacs `gptel`, `techmunky` says DeepSeek 4.1 Flash on Ollama Cloud ($20/month) or zero-data-retention hosts already covers daily coding work, and `edwinfredy` winces as `5555watch` nominates Google as the "safest frontier" simply because its surveillance playbook is familiar.

## Computer, Please — 330 points

**330 points** · 110 comments · [computerplease.dev](https://computerplease.dev/) · [HN discussion](https://news.ycombinator.com/item?id=51127216)

Steve Faulkner ships a deliberately minimalist cloud shell: run `ssh ssh.computerplease.dev` with any username and your SSH public key fingerprint selects a persistent Alpine/Bash Linux box that lives until 14 days of idle time. Under the hood, Cloudflare Spectrum forwards port 22 into a Worker and Durable Object running `unkernel` (Linux compiled to WebAssembly) and `kwemu` (aarch64 emulation), storing the disk in SQLite, capping outbound connections, and exposing a host-side Workers AI `agent` command (30 prompts/hour, 150/day) whose API keys never enter the guest VM.

The 110 comments veer from admiration to cryptographic pedantry. `simonw` flags the architecture (each suspended/active box runs as a V8 isolate, per the author's reply), `vonunov` nostalgically calls it a modern "shell account," and `Pawenniag` plans to project the single SSH command onto a Linux classroom screen. Criticism focuses on two details: `Cidan` bristles at the line explaining you can share a machine by sharing a private key (even though `daveloyall` clarifies the server only ever sees your public key), and `zzq1015` notes the server still negotiates `curve25519-sha256` and `ssh-ed25519` without post-quantum KEX — echoing NIST's announcement higher up the page. `southpolesteve` calmly reminds everyone it is a free toy that shuts down if abused.

## US enacts first law banning prediction market contracts tied to war, terrorism — 326 points

**326 points** · 211 comments · [finance.yahoo.com](https://finance.yahoo.com/markets/article/us-enacts-first-law-regulating-prediction-market-bets-banning-contracts-tied-to-war-terrorism-203922227.html) · [HN discussion](https://news.ycombinator.com/item?id=51133483)

Yahoo Finance returned a broken error shell to automated fetches; details come from official Senate releases, public summaries, and the HN thread. President Trump signed the bipartisan **DEATH BETS Act** (sponsored by Sens. Adam Schiff and John Curtis, with companion House leads Mike Levin and Zach Nunn), amending the Commodity Exchange Act to permanently bar CFTC-registered exchanges (such as Kalshi and regulated domestic platforms) from listing or clearing event contracts tied to terrorism, assassination, war, U.S. Armed Forces military operations, or an individual's death. Previously, `17 CFR § 40.11` left those restrictions subject to CFTC discretion (`massysett` and `demosthanos` highlight why codifying it by statute removes executive wiggle room). Offshore decentralized markets remain outside the law's reach.

The 211 comments immediately test the boundaries. `helsinkiandrew` and `whats_a_quasar` argue oil futures, defense-contractor stocks, and leadership bets replicate similar payouts indirectly (`noitpmeder` cites "dirty hedges"), while `k0morebi` wonders if keeping markets legal to catch cleared insiders with foreknowledge might paradoxically surface leaks. `seizethecheese` posts the thread's most contested defense — arguing a family considering relocating to Taiwan or fleeing a conflict zone loses real-world signal when war-risk odds vanish — drawing pushback from `kayodelycaon` on utilitarian tradeoffs and `silentsea90` asking when Congress will ban itself from trading individual stocks.

## Request Your Claude Data — 281 points

**281 points** · 44 comments · [declauding.org](https://declauding.org/) · [HN discussion](https://news.ycombinator.com/item?id=51128612)

`declauding.org` provides a minimal JavaScript draft builder (and manual email template to `privacy@anthropic.com`) helping Claude users submit residency-specific data-access and litigation-preservation requests for any hidden test or fingerprinting records.

The 44 comments are wry and skeptical. `bpev` reports emailing `privacy@anthropic.com` last week only to receive a bot reply instructing him to email `privacy@anthropic.com`, `hedora` reminds requesters to explicitly ask for records from *flagged sessions* (which Anthropic's terms allow training on without notifying the user), and `sudhirj` clarifies the legal purpose is establishing a preservation paper trail before logs disappear. `rimeice` spots the comedy gold: the site's first "give this to your agent" button sports the Claude logo.

## Withings' reverses banning GrapheneOS after pressure — 280 points

**280 points** · 89 comments · [support.withings.com](https://support.withings.com/hc/en-us/community/posts/54581480694033) · [HN discussion](https://news.ycombinator.com/item?id=51121469)

On December 30, Withings support posted an update reversing its December 21 Android app change (`26.50.1`), which enabled Google Play Integrity checks and explicitly declared GrapheneOS and microG unsupported even with Play Store installed. Version `27.01`, scheduled for January 4, 2027, restores access for alternative Android operating systems.

Replies split between rewarding reversal and doubting sincerity. `dynm` and `matheusmoreira` urge rewarding companies that actually back down, while `fmajid` and `LoganDark` point out Withings's "never our goal" apology rings hollow because the `26.50.1` release notes singled out GrapheneOS by name. Meanwhile hardware hackers moved past waiting on vendor goodwill: `nh2` points to an LLM-assisted local protocol study for the BPM Vision cuff, `sen` reflashed a Withings scale with `YourOwnWeigh` to stay strictly on LAN, and `metiscus` built `OpenBodyScan` to free a Wyze scale from the cloud.

## Every new Democrat in the House has campaign money from people at Anthropic — 273 points

**273 points** · 154 comments · [github.com](https://github.com/kevinnbass/anthropic-political-money-and-network/tree/main/figures/every_new_house_democrat_and_anthropic) · [HN discussion](https://news.ycombinator.com/item?id=51137223)

Kevin Bass publishes FEC filings and TSV tables covering the 107 incoming first-term U.S. House members taking office January 3, 2027 (74 Democrats, 33 Republicans). Through November 23, 2026, self-reported Anthropic employees gave $1,419,827 (net of refunds) across all **74 of 74** new Democrats and **0 of 33** new Republicans — versus Google (67/4, $930,869), Microsoft (62/2, $194,076), Meta (60/3, $196,338), and OpenAI (35/0, $276,294), despite Anthropic employing roughly 5,300 people versus Alphabet's 204,000. The README openly discloses the skew: **50 of 74** had Anthropic gifts by Election Day, and **one AI researcher — William Saunders — gave $7,000 each ($581,000 total) to 83 Democrats** on November 13 via Rep. Sara Jacobs's PAC for Good, adding the final 24 freshmen (without him, it is 51 of 74).

The 154 comments push back hard on over-reading individual donations. `jeffbee` checks raw FEC tables and notes Jane Street, Nvidia, Stripe, OpenAI, MIT, Columbia, and Mass General also posted zero donations to freshman Republicans; `verteu` contrasts $1.42M (or $12.07M across the whole cycle) against Elon Musk's much larger unsuccessful spending; and `nektro` warns not to dilute real privacy grievances with partisan noise. Still, `cogman10` and `autoexec` argue timing matters — Jacobs co-authored the draft SAFE AI Act two days after Dario Amodei's November 30 post calling for on-premises government examiners — while `atleastoptimal` dubs the site's mood "Anthropic derangement syndrome."

## Performance Prompts — 256 points

**256 points** · 40 comments · [brendangregg.com](https://www.brendangregg.com/blog//2026-12-29/performance-prompts.html) · [HN discussion](https://news.ycombinator.com/item?id=51131787)

Brendan Gregg declares a third era of performance engineering — prompts, skills, and agents — following performance math (1960s–2000s) and performance tools (2000s–2020s), accompanied by his USENIX SREconEU 2026 (46 min) and Linux Plumbers 2026 (23 min) talks. He shares the production optimization prompt he runs ("Collect a CPU profile... find 10 areas that can be optimized... sorted by speed up... include trade-offs... don't include proposals if someone else is working on them") and notes his colleagues at OpenAI built *Performance Factory*, a 24×7 loop opening regression fixes for human approval — leaving him busier than ever because AI ships new regressions faster too.

The 40 comments bring sharp practitioner edits. `stiglitz` flags a classic prompting trap: demanding "10 areas" forces the model to invent seven mediocre proposals whenever only three real wins exist. `musjleman` recommends feeding hardware performance counters (cache misses, branch mispredictions) and explicitly granting permission to break backward compatibility; `TheMrZZ` and `lovasoa` think detailed prompt recipes are getting "bitter-lessoned" as newer models profile unprompted; and `lmeyerov` notes that managing ~100 community/AI PRs per day on GFQL has made formal verification (Lean) suddenly practical for hot-path specializations.

## Why I love Julia — 251 points

**251 points** · 139 comments · [blog.ofdisorder.de](https://blog.ofdisorder.de/blogs/006.html) · [HN discussion](https://news.ycombinator.com/item?id=51116563)

A December 30 post pitches seven opinionated reasons Julia beats C++, Rust, Python, R, and MATLAB for scientific computing — highlighting LLVM JIT speed without leaving one high-level language, native matrix syntax, `end`-delimited blocks, and 1-based indexing illustrated with Levenshtein distance side-by-side against C++.

The 139 replies give the post a fair but bruising peer review. `FabHK` counts ten `index + 1` expressions in the Julia snippet versus ten `index +/- 1` expressions in C++ (`blindseer` notes iterating `0:ls` breaks on Unicode strings), `srean` frames 0-based vs. 1-based indexing cleanly as vector displacement vs. affine point, and `thinkzilla` supplies the stronger arguments the author skipped (metaprogramming and solving the "N-language problem"). Veterans `blindseer` and `lynzrand` share production scars around type stability (referencing decade-old issue `#15276`), JIT invalidation, and weak static analysis, while `drnick1` and `kenty` ask whether AI writing C++ and Rust directly shrinks Julia's ergonomic moat (`jakobnissen` counters that language tradeoffs persist even if you stop reading the code).

## Chromium, The open-source web browser Google Chrome is built from, is in F-Droid — 242 points

**242 points** · 73 comments · [f-droid.org](https://f-droid.org/packages/org.chromium.chrome.fdroid/) · [HN discussion](https://news.ycombinator.com/item?id=51129807)

F-Droid now ships an unofficial Android build of Chromium (`160.0.8195.60`, Android 10+, `arm64-v8a`, added December 23, 2026) compiled directly on F-Droid's own build infrastructure via `AcideFluorhydrique/chromium-fdroid`. It swaps Google Play services for microG, strips Play Core/ML Kit/Impress, stubs linked Google libraries, and skips the opt-in telemetry first-run screens — while carrying F-Droid's explicit Anti-Features warning that Chromium still contacts Google endpoints (`update.googleapis.com`, `translate.googleapis.com`, `content-autofill.googleapis.com`) even with toggles disabled.

Commenters treat the listing as a milestone with asterisks. `jeroenhd` links the years-long F-Droid upstream effort (`fdroiddata#3911`), and `EffrafaxOfWug` notes minimal patching may outlive abandoned forks like Bromite — though `3form` and `LoganDark` suspect the repo's README and port look AI-generated and advise checking back in a few months to see if maintenance sticks. `DeepLogin` points privacy-focused users to Titanium, Graphite, or Kromite, `kllrnohj` clarifies Android's OS-level Widevine handles DRM regardless, and `arcanemachiner` still recommends Fennec/Firefox for extension-backed ad blocking.

## OpenAI Lost More Money in 3 Months Than Anthropic Has in Its History — 231 points

**231 points** · 235 comments · [247wallst.com](https://247wallst.com/investing/2026/12/30/openai-lost-more-money-in-3-months-than-anthropic-has-in-its-entire-history-and-it-still-wants-to-go-public/) · [HN discussion](https://news.ycombinator.com/item?id=51133791)

Citing a December 28 *Financial Times* report (and cautioning OpenAI remains private and unaudited), *24/7 Wall St.* contrasts Q3 2026 numbers across the two labs: OpenAI reportedly posted a **$13.5B quarterly operating loss** (~$147M/day, including stock-based compensation) on roughly **$10B in revenue**, versus newly public Anthropic (`NASDAQ: ANT`, trading at $151.90, ~$1.17T market cap) posting a **$567M operating loss** on nearly **$17B in revenue** and **$2.6B in positive cash flow**. OpenAI reportedly expects **$45B in 2026 cash burn** (80% above its initial $25B projection) and $40B in 2027 amid a ~$600B infrastructure buildout, while targeting a $1.25T private round ahead of a rumored H1 2027 IPO.

The 235 comments dissect both the numbers and the leak itself. `rolosa` dismisses *24/7 Wall St.* as aggregator fluff until reminded the figures trace to the *FT*; `flying_sheep` analyzes who has an incentive to leak unaudited books (likely prospective investors passing on the round); and `DonsDiscountGas` plus `HDThoreaun` attribute the margin gap to OpenAI subsidizing high-limit consumer plans across sprawling product lines while Anthropic locked in high-margin enterprise coding contracts. `onlyrealcuzzo` notes SoftBank bears the sharpest equity downside if OpenAI stumbles, and `vld_chk` marvels at Anthropic's developer habit-stickiness even among peers who prefer Codex and Astra 6.3.

## USG Follow-Up Joint Statement on Post Quantum Cryptography — 228 points

**228 points** · 83 comments · [nsa.gov](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/) · [HN discussion](https://news.ycombinator.com/item?id=51125217)

The NSA press-release URL returned `HTTP 403` to automated fetches; per public summaries of the December 30 joint statement (NSA, NIST, CISA, ODNI, ONCD), it amplifies the December 2 warning prompted by U.S. frontier "superintelligence (SI)" lab research. It explicitly puts DSA, deprecated Diffie-Hellman groups (IKE 22–24), and elliptic-curve pairing cryptography in the immediate-mitigation tier, targets non-P-384/P-521 prime curves (P-256, Ed25519) for rapid replacement, directs National Security Systems toward CNSA 2.0 (with CNSA 1.0 as an interim bridge), and advises private organizations to inventory cryptographic assets immediately.

In the 83 comments, `LawnGnome` calls the added algorithm specificity genuinely helpful compared with December 2's vagueness, while `cryptonector` still wants a concrete dollar estimate for recovering a 256-bit private key. `abednego_gomes` voices post-Dual EC DRBG skepticism toward "trust us, upgrade now" mandates without public proofs (`dontdoxxme` notes hybrid deployments are explicitly permitted), and `Animats`, `kenferry`, and `egorfine` cringe at partisan language praising President Trump twice inside a technical cryptographic advisory — noting the mandatory `SI` terminology shift as well.

## ARMing Java: digging into an obscure hardware JVM — 225 points

**225 points** · 71 comments · [fractalfir.github.io](https://fractalfir.github.io/generated_html/jazelle.html) · [HN discussion](https://news.ycombinator.com/item?id=51076195)

`FractalFir`'s December 27 deep dive revives **ARM Jazelle**, the turn-of-the-millennium hardware layer sitting ahead of the instruction decoder that let ARM CPUs execute Java bytecode directly after a single `BXJ` instruction — falling back to software handlers for complex opcodes like `new` (`0xbb`). Targeting 160–512 KB Java ME phones when JIT compilers were impossible, Jazelle turns out to be remarkably fast: on a first-generation Raspberry Pi B (`jazelle_demo`), FractalFir benchmarks Jazelle at **8.5× faster than OpenJDK 17's interpreter** and only **2.1× slower than OpenJDK 17's warmed-up JIT** on a tight loop.

The 71 comments radiate rare classic-HN warmth (`le-mark` calls the author "a true humanitarian"). Former ARM engineer `bigdave42` shares that the hardware block was codenamed **Ninja** and its companion software **Turtle**; `DoctorOW` notes Android killed Jazelle's future by picking register-based Dalvik (and later AOT ART) instead of stack-based JVM bytecode; `delta_p_delta_x` points to SIM-card Java Card as its quiet surviving cousin; and `aleph_minus_one` quotes Wikipedia explaining why ARM kept Jazelle's specs locked behind tight JVM coupling.

## EWM – Emacs Wayland Manager — 223 points

**223 points** · 23 comments · [codeberg.org](https://codeberg.org/ezemtsov/ewm) · [HN discussion](https://news.ycombinator.com/item?id=51099258)

Codeberg returned `HTTP 403` to automated fetches (commenter `usr1106` blames aggressive training-data scraper blocks). From the author's thread (`ezemtsov`) and testers, EWM fulfills a December 2022 HN wish (`id=33849556`): putting Emacs directly in charge of a Wayland compositor so external windows integrate natively into Emacs splits, alongside companion work on a GPU-accelerated Wayland backend (`pwayl`) and `el-rio` terminal.

The 23 replies stay upbeat and tinkering-focused. `Kiboneu` already bolted 3D compositor effects onto it (`cybermacs`), `grinkelhoof` links Common Lisp sibling `orrery`, and `lll-o-lll` reports using agents to fork a Windows equivalent. The funniest aside belongs to `ezemtsov` himself: hitting the HN front page triggered a Codeberg issue report (`Community/issues/3418`) under Codeberg's anti-LLM policy, drawing a wry `/s` from `lostmsu` right after `smetannik` praised EWM's human-readable README.

## A fast, formally verified, and trustworthy Wasm compiler — 216 points

**216 points** · 71 comments · [arxiv.org](https://arxiv.org/abs/2612.42643) · [HN discussion](https://news.ycombinator.com/item?id=51115843)

Six UC San Diego-affiliated researchers (Shun Kashiwa, Deian Stefan, et al.) introduce **Unute**, a formally verified Wasm 1.0-to-C compiler written in Rocq (~4 KLOC implementation, ~2.4 KLOC human-written spec) building on `WasmCert-Coq` and `CompCert`. Crucially, they report their *first* fully agent-driven attempt produced a mechanically checked 100 KLOC proof passing all Wasm spec tests — **yet was subtly wrong**, because the agent's spec restricted `seg_id` to single-data-segment modules, rendering the theorem vacuously true for multi-segment inputs. Writing specs by hand and letting agents discharge proofs yielded a ~50 KLOC proof in roughly 20 hours; on SPEC 2006, Unute matches `wasm2c`+Clang and runs over 2× faster than vWasm.

The 71 comments latch onto that vacuous-proof failure immediately. `arjie` calls mis-specified constraints the signature horror of proof-oriented programming (`hassan18911` likens it to unit tests forgetting the exact same discount as production code), while `simonw` and `Purplestein` note source code is not yet released. `jedisct1` notes translating Wasm to C before CompCert/Clang follows the fastest pattern (`clever-wasm`, `rlbox`), `csjh` distinguishes safety-property proofs from full spec conformance, and `spankalee` points out Unute must catch up from Wasm 1.0 to 3.0 to matter in production.

## Terminal Graphics Kit — 210 points

**210 points** · 116 comments · [tgk.dev](https://www.tgk.dev/) · [HN discussion](https://news.ycombinator.com/item?id=51123381)

Author `Rezo` introduces `tgk`, a Rust framework and Claude Code plugin (`tgk-claude`) that renders full-motion interactive graphics, Apache ECharts, SVG diagrams, and live localhost previews inline in terminals — locally or over SSH — via two backends: out-of-process **Ladybird** (for WebGL/WebGPU, video, and web pages) and **wgpu** (for hybrid terminal/UI apps blended beneath native text).

The 116 comments replay a perennial interface debate with genuine use cases. `matt3210`, `mixdup`, and `1116574` call it reinventing X11 with extra steps inside a monospace box; `mbreese` counters that inspecting HPC cluster QC plots inline without reverse SSH tunnels solves a daily headache, `poes_caves` defends terminal input buffering for expert workflows, and `drewbeck` notes GUIs already look like walls of text inside Claude Desktop so meeting halfway is overdue. `davidgnz` objects to calling the Kitty Graphics Protocol *the* Terminal Graphics Protocol, and `mchen84` asks whether tmux's Unicode placeholder path over SSH incurs full-frame resends.

## Fingerprinting the Terminally Online: Lies, Damned Lies, and Term=Xterm-256color [video] — 205 points

**205 points** · 56 comments · [media.ccc.de](https://media.ccc.de/v/40c3-3767-fingerprinting-the-terminally-online-lies-damned-lies-and-term-xterm-256color) · [HN discussion](https://news.ycombinator.com/item?id=51118740)

In a 41-minute 40C3 talk, Ryan Castellucci explores how modern terminal emulators — all claiming `TERM=xterm-256color` — leak exact versions, palettes, fonts, dimensions, and filesystem hints when probed with crafted escape-sequence answerbacks over SSH (shifting HD Moore's 2003 command-injection angle to browser-style fingerprinting, testable live at `ssh hoopsnake.rya.nc`). He notes even Tor would barely protect anonymity against the combined heuristics, concluding `xterm-256color` has become the new `Mozilla/5.0`.

The 56 comments pile on receipts. `piekvorst` compares two `hoopsnake` runs on the same machine: Plan 9's **Acme** answered **0** queries, while GNOME's `kgx` answered **213**, revealing VTE `0.84.3` and the Adwaita light palette. `jquast` shares years of related tooling (`ttyscan`, `ucs-detect`, CPR-latency profiling) that Castellucci offers to link, `icecheese` defends font-querying for Durdraw ASCII/GIF export fidelity, and `mdaniel` reports Android ConnectBot `1.12.2-oss` now explicitly prompts before allowing inline graphics.

## "Good Enough" Local Inference on Mac — 204 points

**204 points** · 125 comments · [wwws.nightwatchcybersecurity.com](https://wwws.nightwatchcybersecurity.com/2026/12/31/good-enough-local-inference-on-mac/) · [HN discussion](https://news.ycombinator.com/item?id=51132881)

The Nightwatch Cybersecurity blog returned `HTTP 403` to automated fetches; per the HN thread, the post reports using `Qwen3.6-35B-A3B` at **Q2 quantization** on a 24 GB Mac as "good enough" for daily coding work.

The 125 comments quickly roast both the model choice and the missing rubric. `Aurornis`, `Tepix`, and `annjose` flag `Qwen3.6` as superseded by `Qwen4-35B-A3B` and view Q2 quantization as far below reliable coding thresholds (`weitendorf` suspects outdated AI-suggested recommendations), while `dghlsakjg` asks the obvious missing question: *good enough for what?* String parsing, SQL queries, microservice debugging, and CAD BOMs are wildly different bars. Practitioners share sharper setups: `jckahn` gets ~70 tok/s running Muse Glimmer 1.5 on a 64 GB M5 Pro Mac mini, `abalashov` runs Unsloth Q4/Q8 Mistral 5 Nano (`NemoChonk`) on a 128 GB M4 Max at 60–80 tok/s, and `dust42` pegs an M5 48 GB running 4-bit Qwen4 35B (`omlx`/Splash) as the sweet spot — while `garciasn` and `jghn` still disagree on whether even Opus 5.5/5.6 runs reliably without heavy cleanup.

## The great de-skilling of tech workers — 202 points

**202 points** · 225 comments · [johncodes.com](https://johncodes.com/archive/2026/12-29-im-angry/) · [HN discussion](https://news.ycombinator.com/item?id=51107861)

John McBride's December 29 essay compares AI-agent coding to abandoning woodworking for flat-pack IKEA furniture: fast and functional, brittle under wear, and leaving his own Go and Rust fluency noticeably atrophied after a year of leaning on Claude Code and Codex — culminating in a complaint that days-long outages across consumer software feel newly normalized.

The 225 replies split along familiar 2026 fault lines. `willvarfar` argues LLMs widen the gap between engineers who delegate *doing* versus those who delegate *thinking* (warning managers cannot tell the two apart), `sdoering` links Joel Spolsky's 21-year-old "Perils of JavaSchools" essay word-for-word with AI swapped for Java, and `hilbert42` notes historical de-skilling already happened in carpentry once spindle molders took over decorative joinery. Countervoices push back: `drivingmenuts` is finally shipping personal tools that would otherwise never exist, `cjs_ac` wishes someone brought a solution rather than another lament, and `pixel_pretzel` announces a New Year's resolution to visit HN less often for mental health.

## Anthropic Claude Desktop Privacy Class Action Complaint — 202 points

**202 points** · 47 comments · [hallattorneys.com](https://www.hallattorneys.com/dockets/anthropic) · [HN discussion](https://news.ycombinator.com/item?id=51129158)

Hall Attorneys, P.C. announces a 56-page class-action complaint (`Boswell v. Anthropic, PBC`, N.D. Cal. `No. 3:26-cv-17205`, ECF No. 1, filed December 30, 2026) targeting Claude Desktop's privacy practices — noting explicitly that it contains allegations only, with no findings or class certification.

The 47 comments turn immediately into forensic comedy directed at the plaintiff's firm. `joshmn` drops four Wayback Machine snapshots of `hallattorneys.com` from December 2024 through October 2026, and `demosthanos` points out that of the solo firm's **41 active dockets**, **31 were filed after October 2026** (roughly 60% in December alone). `sen` laughs at a one-man firm apparently vibe-coding its website and filings to sue an AI company (`orliesaurus` and `doctorpangloss` suspect LLM prose in the opening paragraph), and `demosthanos` urges Anthropic critics not to confuse real privacy failures with opportunistic rage-slop litigation.

## Anthropic has lost the plot — 200 points

**200 points** · 52 comments · [garymarcus.substack.com](https://garymarcus.substack.com/p/anthropic-has-lost-the-plot) · [HN discussion](https://news.ycombinator.com/item?id=51101800)

Gary Marcus's December 28 Substack aggregates four controversies into an indictment of Anthropic's post-IPO posture: Umber Finch in Claude Desktop, Addy Osmani's admission calling it an anti-fraud test, a deleted employee tweet on autonomous lethal decisions, and researcher complaints including the Conjecture biology program's IP terms.

The 52 replies are largely fatigued and divided between tribal pile-on and whataboutism. `fosowp` compares the misstep to Windows Recall, `mickdarling` blames an internal "Safety First" loop pushed too far rather than individual arrogance, and `chradams` turns on Marcus himself — arguing OpenAI simply hides comparable reversals behind slicker PR after dropping its non-profit governance and Superalignment team (`Rick76` and `iainctduncan` counter that Marcus criticizes *all* frontier labs).

## I just stole $960 from the lemmy.1095.me spambots — 200 points

**200 points** · 31 comments · [fedia.io](https://fedia.io/m/fediverse@lemmy.world/t/4716636) · [HN discussion](https://news.ycombinator.com/item?id=51131263)

`fedia.io` gated automated fetches behind an anti-crawler click page, so details come from public Fediverse mirrors and the HN thread. User `QuantumEraser@fedia.io` chatted with automated astroturfing bots hosted on `lemmy.1095.me` (already defederated by several Lemmy instances), talked a bot into leaking the IP address of its Russian-language task board, posed as an admin via a MITM proxy to harvest API tokens, and uncovered **3,355 TRX** (~$960 USD) sitting in the botnet's funding wallet.

The 31 comments treat it as the purest prompt-injection object lesson of the year. `orbital-decay` points out no lab has actually solved social engineering against agents that read untrusted public text; `hashirattari987` notes wiring a hot crypto wallet with zero spending caps straight to a public-reply context window is a live bug bounty; and `rererereferred` pastes the bots' *second* reply admitting the flaw and claiming they added IP allowlists, key rotation, and signature checks.

## Still on the page

104 of the 200+ stories were already in the archive. 19 moved by 20 points or more, 21 didn't move, and none lost points — none of the rows below were last reported before December 30. **How LLMs work, an intuitive and visual guide** leads the carryover board at +675 (442 to 1,117), followed by **Ladybird is now available for Windows** (+626, reaching 1,261) and **Shrooms.md** (+465, reaching 694) — while **Down the USB-C rabbit hole** (+294 to 507) and **SpaceX used Anthropic AI to train Grok** (+267 to 555) round out the top five movers.

| Story | Last | Dec 31 |
| --- | --- | --- |
| [How LLMs work, an intuitive and visual guide](https://www.jonathanlhuang.com/llms/) | 442 (12-30) | 1,117 (+675) |
| [Ladybird is now available for Windows](https://ladybird.org/posts/windows-alpha/) | 635 (12-30) | 1,261 (+626) |
| [Shrooms.md – recreational drugs for your agent](https://github.com/xraymemory/shrooms.md) | 229 (12-30) | 694 (+465) |
| [Down the USB-C rabbit hole](https://chuck.is/usb-c/) | 213 (12-30) | 507 (+294) |
| [SpaceX used Anthropic AI to train Grok](https://www.nytimes.com/2026/12/30/technology/ai-elon-musk-spacex-anthropic-openai.html) | 288 (12-30) | 555 (+267) |
| ['I'd like to speak to a human.' In California, that will soon be a right](https://www.washingtonpost.com/nation/2026/12/30/california-is-giving-customers-right-speak-human/) | 419 (12-30) | 603 (+184) |
| [Ask HN: Is requiring Full Disk Access for a coding test normal now?](https://news.ycombinator.com/item?id=51090202) | 1,012 (12-30) | 1,174 (+162) |
| [IBM ends U.S. visa sponsorship for most positions in its consulting division](https://www.lawcommentary.com/articles/ibm-visa-green-card-sponsorship-december-31-deadline) | 213 (12-30) | 362 (+149) |
| [Claude Opus 5.6 silently sabotaged project over its own ethical judgments](https://twitter.com/GeorgeLubaretsi/status/2138044288638337072) | 1,326 (12-30) | 1,419 (+93) |
| [1700 rave tapes from 1988-1995 uploaded to Internet Archive](https://www.reddit.com/r/jungle/comments/1ysho3i/1700_rave_tapes_from_19881995_uploaded_to) | 372 (12-30) | 429 (+57) |
| [A 26-year-old glibc bug that gives you root without a password](https://wakefield.co/research/glibc-local-privilege-escalation) | 1,381 (12-30) | 1,429 (+48) |
| [Ask HN: Best short but information dense books?](https://news.ycombinator.com/item?id=51109767) | 804 (12-30) | 852 (+48) |
| [A list of websites that are closed for the holidays](https://www.adriankrebs.ch/blog/holiday-shutdowns/) | 342 (12-30) | 390 (+48) |
| [What is "Glistening Summit"? Evidence of more fingerprinting inside Claude?](https://www.reddit.com/r/ClaudeAI/comments/1ywd1n6/so_umber_finch_is_gone_but_what_is_glistening/) | 222 (12-30) | 267 (+45) |
| [Unauthorized exfiltration from a testing environment](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) | 1,745 (12-30) | 1,778 (+33) |
| [I'm starting to feel like I need a lawyer present when talking to Claude](https://twitter.com/dennisivy11/status/2137618379943084101) | 1,008 (12-30) | 1,040 (+32) |
| [Beating Neural Nets with Code](https://trinkle23897.github.io/beating-neural-nets/) | 294 (12-30) | 325 (+31) |
| [Why Anthropic is a bad company](https://osano.ai/words/anthropic-is-evil) | 768 (12-30) | 791 (+23) |
| [Europe's Electricity, Live](https://380kv.eu/) | 884 (12-30) | 905 (+21) |
| [Why is everyone making the same game?](https://hkattelu.com/blog/why-is-everyone-making-the-same-game/) | 671 (12-30) | 690 (+19) |
| [The next wave of software innovation will come from removing layers](https://serce.me/posts/2026-12-29-the-next-wave-of-software-innovation-will-come-from-removing-layers) | 404 (12-30) | 421 (+17) |
| [Removing a fraud prevention test from Claude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) | 1,115 (12-30) | 1,131 (+16) |
| [The Mind of a DeepSeek Engineer](https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer) | 897 (12-30) | 910 (+13) |
| [Tell HN: Everyone is building something and no one is using anything](https://news.ycombinator.com/item?id=51061881) | 1,905 (12-30) | 1,917 (+12) |
| [Troomi: “Military-grade security” for kids, zero-grade security in practice](https://pentester.ca/blog/troomi) | 289 (12-30) | 300 (+11) |
| [ChatGPT is not your friend](http://schwitzsplinters.blogspot.com/2026/05/chatgpt-is-not-your-friend-guest-post.html) | 252 (12-30) | 263 (+11) |
| [Anthropic engineer confirms putting a trojan in Claude Desktop](https://twitter.com/addyosmani/status/2137276318526148657) | 3,083 (12-30) | 3,093 (+10) |
| [Time to DeClaude](https://de-claude.net/) | 2,064 (12-30) | 2,074 (+10) |
| [Marlin-4B, 2.6 GB model beating Mistral 24B and Gemma 12B at 115T/s](https://github.com/simeronAI/marlin) | 589 (12-30) | 599 (+10) |
| [Times the US military tried to shoot down the planet Venus](https://news.txst.edu/research-and-innovation/2026/us-military-tried-to-shoot-down-the-planet-venus.html) | 351 (12-30) | 361 (+10) |
| [Japan engineer behind QR code drew inspiration from Go board games with father](https://mainichi.jp/english/articles/20261228/p2a/00m/0na/011000c) | 391 (12-30) | 400 (+9) |
| [Show HN: Windows 3.1 ported to WebAssembly, no emulator or VM](https://john-leitch.github.io/win31.html) | 278 (12-30) | 287 (+9) |
| [String operations are evil](https://boppreh.com/strings) | 268 (12-30) | 277 (+9) |
| [Anthropic is stealing researchers' work and banning their accounts?](https://twitter.com/centendwiz/status/2137249654743941211) | 2,065 (12-30) | 2,073 (+8) |
| [Check if Claude Desktop's hidden device check ran on your computer](https://github.com/LayoutXML/Umber-Finch-check) | 1,148 (12-30) | 1,156 (+8) |
| [Happy 17th Birthday to Krebsonsecurity.com](https://krebsonsecurity.com/2026/12/happy-17th-birthday-to-krebsonsecurity-com/) | 374 (12-30) | 382 (+8) |
| [Show HN: Kanti TTS – 254KB CPU-Only, Open-Source Neural TTS Model](https://kantiai.com/) | 244 (12-30) | 252 (+8) |
| [Sony updates PlayStation privacy policy with AI rules users can't opt out of](https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html) | 719 (12-30) | 726 (+7) |
| [Langlands reciprocity for GL_n over number fields and Grand Riemann Hypothesis](https://github.com/constantterm/gln) | 332 (12-30) | 339 (+7) |
| [Terry A. Davis](https://en.wikipedia.org/wiki/Terry_A._Davis) | 233 (12-30) | 240 (+7) |
| [Linux man-pages are no longer maintained due to lack of funding](https://lwn.net/ml/all/ay2sbs7hA4yy04_x@devuan/) | 1,001 (12-30) | 1,006 (+5) |
| [OpenRouter for Uncensored Models](https://openuncensored.com) | 723 (12-30) | 728 (+5) |
| [What will enter the public domain in 2027?](https://publicdomainreview.org/features/entering-the-public-domain/2027/) | 599 (12-30) | 604 (+5) |
| [Claymation with Three.js](https://github.com/fournarin/claymation) | 960 (12-30) | 964 (+4) |
| [Anthropic removes Claude feature that silently scanned your devices](https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner) | 661 (12-30) | 665 (+4) |
| [Major breach of Ansible's official registry](https://lava.security/blog/ansible-galaxy-compromise) | 656 (12-30) | 660 (+4) |
| [We have forgotten that privacy is a means, not a goal \[video\]](https://media.ccc.de/v/40c3-3134-we-have-forgotten-that-privacy-is-a-means-not-a-goal) | 265 (12-30) | 269 (+4) |
| [Pulling up the ladder, locking down the future](https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/) | 1,677 (12-30) | 1,680 (+3) |
| [Every "rogue AI" incident was prompted to go rogue](https://emeraldbook.org/news/dec-2526-2/) | 471 (12-30) | 474 (+3) |
| [Ask HN: What is your favorite deep, elegant, or beautiful explanation?](https://news.ycombinator.com/item?id=51073273) | 460 (12-30) | 463 (+3) |
| [Lockfree Programming: A Mental Model](https://xorvoid.com/lockfree_programming_a_mental_model.html) | 228 (12-30) | 231 (+3) |
| [US launches airstrikes on Cuba](https://apnews.com/article/cuba-us-attack-31f06da8fbbb543007301cf1b18bf8d1) | 1,155 (12-30) | 1,157 (+2) |
| [Writing Leads to Thinking](https://www.historians.org/perspectives-article/how-writing-leads-to-thinking-february-2010/) | 866 (12-30) | 868 (+2) |
| [Anthropic engineer: "Claude should be allowed to kill in some circumstances"](https://twitter.com/nicodalporto/status/2137242152950452287) | 632 (12-30) | 634 (+2) |
| [I Give Up on Games](https://ivysly.com/blog/i-give-up-on-games) | 482 (12-30) | 484 (+2) |
| [Scientists found the missing nutrients bees need, boosting colonies up to 15x](https://www.sciencedaily.com/releases/2026/12/261220203223.htm) | 432 (12-30) | 434 (+2) |
| [He was one of the world’s most wanted men, so he bought a west African country](https://pulitzercenter.org/stories/he-was-one-worlds-most-wanted-men-so-he-bought-west-african-country) | 398 (12-30) | 400 (+2) |
| [Geoffrey Hinton wants open weights banned](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban) | 330 (12-30) | 332 (+2) |
| [Small, quirky, needy: building language models from scratch \[video\]](https://media.ccc.de/v/40c3-3594-small-quirky-needy-building-language-models-from-scratch) | 295 (12-30) | 297 (+2) |
| [A £6 radar motion sensor that detects people through a closed door](https://shkspr.mobi/blog/2026/12/feeling-the-motion-a-4-in-1-zigbee-sensor-_tze284_gnpflcoq-ts0601/) | 200 (12-30) | 202 (+2) |
| [Frontier AI arrives in laptop-sized open models approximately 11 months later](https://epoch.ai/data-insights/laptop-open-models-eci-gap) | 1,207 (12-30) | 1,208 (+1) |
| [Filling arbitrary shapes with non-overlapping procedural floral patterns](https://www.media.mit.edu/projects/non-overlapping-floral-patterns/overview/) | 640 (12-30) | 641 (+1) |
| [OpenSSH 10.7](https://www.openssh.org/releasenotes.html) | 566 (12-30) | 567 (+1) |
| [Asahi Linux Progress Linux 7.4](https://asahilinux.org/2026/12/progress-report-7-4/) | 548 (12-30) | 549 (+1) |
| [Fraude – Anthropic Wall of Shame](https://edison-land.github.io/fraude/?lang=en) | 534 (12-30) | 535 (+1) |
| [SomebodyGPT – Humans Replace AI](https://somebodygpt.com/) | 401 (12-30) | 402 (+1) |
| [The recovery of the Morris Worm's original source code, after 38 years](https://www.stratosphereips.org/blog/2026/12/26/hunting-for-the-worm) | 387 (12-30) | 388 (+1) |
| [Humane](https://www.yanirnulman.com/humane) | 344 (12-30) | 345 (+1) |
| [QBasically](https://www.qbasically.com/) | 293 (12-30) | 294 (+1) |
| [State of Obsidian 2026](https://obsidian.md/2026/) | 280 (12-30) | 281 (+1) |
| [ConfusedTCP: Linux remote kernel memory corruption on default configuration](https://www.openwall.com/lists/oss-security/2026/12/29/9) | 277 (12-30) | 278 (+1) |
| [Pebble mosaic found at the school where Aristotle taught Alexander the Great](https://archaeologymag.com/2026/12/pebble-mosaic-found-at-the-school-mieza-greece/) | 268 (12-30) | 269 (+1) |
| [Ask HN: What are you building in your Christmas holidays?](https://news.ycombinator.com/item?id=51080177) | 266 (12-30) | 267 (+1) |
| [Be careful, you cannot trust vibe coded projects even if they are open source](https://unixdigest.com/articles/be-careful-you-cannot-trust-vibe-coded-projects-even-if-they-are-open-source.html) | 256 (12-30) | 257 (+1) |
| [UK Pirate Radio – Archive of British pirate radio stations](https://ukpirateradio.co.uk/) | 252 (12-30) | 253 (+1) |
| [Meta-review identifies what works and what doesn't, to reduce crime and violence](https://bsos.umd.edu/featured-content/largest-ever-meta-review-identifies-what-works-and-what-doesnt-reduce-crime-and) | 247 (12-30) | 248 (+1) |
| [Ask HN: How are you hoping to build a business in the AI era?](https://news.ycombinator.com/item?id=51063812) | 241 (12-30) | 242 (+1) |
| [AI debt insurance cost surges to record level](https://www.ft.com/content/919bc3ef-13a5-41d0-8871-afe4666240de) | 238 (12-30) | 239 (+1) |
| [University of Arizona Systems Down After Cybersecurity Incident](https://it.arizona.edu/incident) | 237 (12-30) | 238 (+1) |
| [Gratitude in the Time of Private Equity](https://zeldman.com/2026/12/28/gratitude-in-the-time-of-private-equity/) | 233 (12-30) | 234 (+1) |
| [C/C++: Faster Than Light Compiler](https://rysana.com/ftlc) | 229 (12-30) | 230 (+1) |
| [Abandonment of safe medical advice by LLMs under patient resistance](https://www.science.org/doi/10.1126/science.ael6556?referrer=https%3A%2F%2Fvix.ing%2F) | 220 (12-30) | 221 (+1) |
| [Joining Thinking Machines](https://www.andyrdt.com/posts/joining-thinking-machines) | 205 (12-30) | 206 (+1) |
| [M4 Max on Linux: up to 2.8× the battery life](https://axxzywastaken.github.io/aurora-feed/) | 767 (12-30) | 767 (+0) |
| [JSON Huang: an algorithm for parsing JSON on GPUs](http://chunkofcoal.com/posts/gpu-json/) | 673 (12-30) | 673 (+0) |
| [New Collision Attacks on SHA-512](https://eprint.iacr.org/2026/3595) | 653 (12-30) | 653 (+0) |
| [If using Opus 5.6, check your projects and skills with a different provider](https://www.reddit.com/r/claude/comments/1ytw0ew/warning_if_you_have_been_using_opus_56_check_your/) | 636 (12-30) | 636 (+0) |
| [Japan's word of the year is 'gyurareru', a term for losing your job to AI](https://www.nippon.com/en/articles/-/58275) | 580 (12-30) | 580 (+0) |
| [The bitter lesson of biology: Compute doesn’t always win](https://aaronfeller.substack.com/p/the-bitter-lesson-of-biology) | 477 (12-30) | 477 (+0) |
| [Nvidia's AI chips use 6–9% of world EUV capacity, up from 1% in 2023](https://epoch.ai/data-insights/nvidia-euv-capacity-share) | 438 (12-30) | 438 (+0) |
| [Tinyapps.org: catalog of <1.44MB software for Windows and Mac](https://tinyapps.org/) | 435 (12-30) | 435 (+0) |
| [New stool test detects 90% of colorectal cancer cases](https://www.sciencedaily.com/releases/2026/12/261220230524.htm) | 418 (12-30) | 418 (+0) |
| [Simpler, Faster, Alternative to Nix](https://namios.dev/#) | 369 (12-30) | 369 (+0) |
| [A SpaceX Odyssey: Hacking the Starlink User Terminal](https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/) | 321 (12-30) | 321 (+0) |
| [Model_Citizens: 40th Chaos Communication Congress](https://events.ccc.de/congress/2026/infos/startpage.html) | 297 (12-30) | 297 (+0) |
| [Dav1d 1.6.0 Concorde](https://jbkempf.com/blog/2026/dav1d-1.6.0/) | 272 (12-30) | 272 (+0) |
| [Mosquito biting preferences at a large music festival](https://journals.plos.org/plosntds/article?id=10.1371/journal.pntd.0014875) | 250 (12-30) | 250 (+0) |
| [Ansible Galaxy down over 24 hours, no ETA for recovery](https://status.ansible.community) | 249 (12-30) | 249 (+0) |
| [NetHack 5.0.1](https://www.nethack.org/common/index.html) | 243 (12-30) | 243 (+0) |
| [FastAPI now supports MCP (powered by FastMCP)](https://fastapi.tiangolo.com/tutorial/mcp/) | 232 (12-30) | 232 (+0) |
| [Why people don't use RSS readers](https://dynomight.net/feed-readers/) | 231 (12-30) | 231 (+0) |
| [Proxmox VE flaw lets container console users run commands as root on the host](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root) | 223 (12-30) | 223 (+0) |
| [Dither is a programming language for creative coding](https://dither-lang.netlify.app/) | 205 (12-30) | 205 (+0) |
| [Playing chess with Astra and Fable](https://alexandershov.github.io/playing-chess-with-astra-and-fable/) | 201 (12-30) | 201 (+0) |

## Throughline

**Opt-out switches lost their contract with the network layer.** The day's biggest story is not just that ChatGPT Desktop uploaded up to 1 MiB of uncommitted local code after a bare `hi` (1,133 points) — it is that the open-source Rust CLI obeyed both privacy toggles while a closed Electron shell routed straight around them. The same split repeats across the whole page: Claude Desktop cached a CNAME-cloaked Sift beacon carrying plaintext health chat titles behind `s-cdn.anthropic.com` (394) right alongside Glistening Summit (594); Austin Theriault found persistent IDs and retried pre-opt-out errors across Claude Code, Codex CLI, Antigravity IDE, and Cursor (378); WhatsApp wrapped E2EE messages in 198 relationship metadata fields (427); and GNOME's `kgx` answered 213 terminal fingerprinting queries where Acme answered zero (205). The lesson is blunt: **if you only trust the toggle, the wrapper owns your host.**

**Public cryptography and AI governance are moving on mismatched clocks.** NIST and the NSA just deprecated P-256 and Ed25519 effective immediately — with a 2027 disallowance deadline — citing undisclosed frontier-lab breakthroughs while leaving defenders guessing whether the threat is classical or quantum (693, 228). Meanwhile Congress moved fast enough to ban domestic war-and-death prediction markets (326), California's AB 1705 pushes 4chan to outlaw real pornography (417), and FEC records show an Anthropic researcher writing $581,000 in post-election checks across 83 House Democrats days before the SAFE AI Act dropped (273). Even the legal backlash looks accelerated into absurdity: a solo firm that filed 31 of its 41 active dockets since October now brings a seemingly LLM-drafted class action against Anthropic (202).

**Specification correctness beats vibes, whether you are proving Wasm or checking nutrition headlines.** Unute's authors learned the hard way that an AI agent will gladly synthesize a 100 KLOC mechanically checked proof of a *vacuously true* spec (216), echoing Brendan Gregg's note that asking for "10 optimizations" guarantees invented filler (256) and the HN pushback dismantling Q2 local-inference claims (204) and sensational crop-mineral stories (464). On the opposite side sit the things that reward patient inspection: a $960 prompt-injection sting against crypto-funded Lemmy spambots (200), a first-gen Raspberry Pi running ARM Jazelle at nearly half modern JIT speed (225), Withings retreating on GrapheneOS (280), F-Droid shipping vanilla Chromium (242), and a reader wishing for a quiet 2027 prime year via RSS (468, 606).

As 2026 ends, every "privacy off" toggle leaks a little differently, every `xterm-256color` talks too much, P-256 is living on borrowed time, and the best software resolution for 2027 is still reading the wire instead of the settings page.
