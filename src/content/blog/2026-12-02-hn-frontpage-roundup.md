---
title: "Hacker News Front Page Roundup — December 2, 2026"
pubDate: 2026-12-02
description: "The NSA tells national security systems to move to post-quantum crypto immediately, GitHub processes 10,100 takedowns for Take-Two, and Advent of Code measures how much rust a year of agents left on everyone."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

160 stories cleared 200 points in a full scan of all 500 ranked ids at 13:00 PST. 133 of them were already covered by the last four roundups, and the top three moved by 3, 2 and 2 points — that is what a frozen ranking looks like. 26 are new, across 27 submissions, since Google filed CellGemma twice.

The strange thing is that the freeze and the explosion happened on the same page. Amazon's open-weights coding model went 377 → 1,766 overnight. ty went 261 → 706. Michael Caine's obituary went 216 → 737. The rankings suddenly released stories they had been holding, which is what happens when a day's arrivals push the decay curve around. What's actually new is a single argument in three parts (the NSA, Scott Aaronson, Cloudflare all filed on quantum), a 10,100-repository takedown campaign, and a strong signal that a lot of developers have quietly got worse at their jobs.

## Warren Buffett died at 96 — 2,053 points

**2,053 points** · 829 comments · [cnbc.com](https://www.cnbc.com/2026/12/01/warren-buffett-dies-at-age-96.html) · [HN discussion](https://news.ycombinator.com/item?id=50722317)

He died Tuesday, announced by Berkshire Hathaway. He had already handed over: Greg Abel took the CEO job at the end of 2025, Buffett moved to chairman emeritus in September, and his son Howard is chairman. The record: roughly 20% compounded annually for six decades, about double the S&P 500, a $160 billion personal fortune, more than $60 billion donated against a 99% pledge, and a Thanksgiving week where he quadrupled his annual giving to $5.5 billion and said he wants the rest distributed by 2034.

The obituaries are hagiography and the thread is better than the obituaries. The best comment makes the argument the coverage won't: Buffett's edge wasn't "understanding businesses" in a way that transfers to anyone else. It was insurance float, six decades of it, plus concentrated positions in things that behave like regulated monopolies — rail, energy, utilities, Coca-Cola, Apple, DaVita. He told Bill Gates to diversify, which cost Gates an enormous amount, and he refused technology for decades because he didn't understand it, which cost him a trillion. Both of those are the same trait.

The honest summary is that his method was unremarkable and his holding period was not. Nobody in the thread can name a lesson from it that a 30-year-old can act on in 2026, and several of them say so.

## The NSA tells national security systems to move to post-quantum now — 1,172 points

**1,172 points** · 714 comments · [nsa.gov](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) · [HN discussion](https://news.ycombinator.com/item?id=50730738)

Two days after the Cryptography Incident Review Group said the lattice attack was *galactic* in cost, the NSA published a seven-page advisory, [Immediate Actions to Push Toward Post-Quantum](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF) (PP-26-4956), telling National Security Systems owners, operators and vendors to accelerate immediately. Note the direction of that: the technical assessment said nothing is broken, and the policy response was to move faster anyway.

The advisory is more concrete than the press release. Six actions, ordered by reach: inventory every place cryptography lives and flag anything not in CNSA 2.0 or 1.0; move TLS to 1.3 and use RFC 10024 hybrids where you need them; stand up PQC certificate authorities and roots at RSA-3K or P-384 base; reissue certificates and re-sign software and firmware; update products to unlock PQC features and then *remove the non-PQC defaults*; and for everything that can't be fixed, isolate it and run live detection for residual weak crypto. It cites Executive Order 14412. The appendix is the useful part — CNSA 2.0 mandates ML-KEM-1024 and ML-DSA-87 at every classification level, with LMS/XMSS for firmware signing and SHA-3 only for hardware boot integrity.

Notice what isn't in the document: a technical justification. There is no threat assessment, no timeline, no statement about what changed. The stated rationale is in the advisory's framing and in the comment thread's read of it — adversaries collect ciphertext now and decrypt later — plus one sentence in the purpose paragraph that refers to NSA's "super intelligence (SI) missions," which is a term that did not exist in a public NSA document a year ago. The UK's NCSC put out its own statement the same day and did not move its 2031 deadline.

The comment thread splits exactly where you'd expect. One camp reads urgency from an agency that is usually slow as a signal worth acting on. Another points out that "transition" and "must prioritize implementation" is not "stop using RSA," and that an advisory with no numbers attached is a procurement document, not a warning.

## "Don't Trust People Who Talk Like This" — 798 points

**798 points** · 373 comments · [honest-broker.com](https://www.honest-broker.com/p/dont-trust-people-who-talk-like-this) · [HN discussion](https://news.ycombinator.com/item?id=50728302)

Ted Gioia watched David Ellison on CNBC after taking control of Warner Bros for $111 billion — with $40 billion of personal guarantees from his father — and counted the vocabulary: *win in every vertical*, *greatest content engine*, *marquee intellectual properties*, *incredibly profitable linear portfolio*. His point is that this is a language nobody in the creative industries spoke a few years ago, that it came out of the dotcom era, and that the people who spoke it then were unemployed within weeks.

Read the date before you read the piece: this was published October 14. It resurfaced today at 798 points, which is its own data point about how much appetite there is for the argument. The essay is a vibe rather than evidence — "Picasso didn't win in every vertical" is a good line and not an argument — and the thread's objection is fair: some executives have always talked like this, and the ones who say "content engine" are describing a balance sheet, not a creative philosophy.

But the tell Gioia identifies is real and worth naming precisely. The vocabulary isn't a sign of stupidity. It's what you say when the thing you're buying is distribution and the thing you're selling is access. Ellison didn't buy Warner to make films; he bought the largest remaining library of things people will pay to re-watch, and he's describing it the way you describe an asset. The people who make films are a line item in that description, and the language tells you which one.

## Advent of Code 2026, and the rust — 709 points

**709 points** · 654 comments · [adventofcode.com](https://adventofcode.com/) · [HN discussion](https://news.ycombinator.com/item?id=50698717)

Day 1 went live December 1. The puzzles are the same as they've always been — 25 days, two parts, one shared input per person — and the site is still a single page of ASCII art with a sponsors list.

The thread is the most useful thing on the front page today, because it accidentally became a self-report on skill decay. "That took me far longer than it should have. I can't believe how rusty I've gotten after relying so heavily on AI for the past 4 to 6 months. Definitely considering 1 or 2 days a week of only hand-rolled code." Another: "First time I coded without an AI agent in a year. I even visited Stack Overflow to look up how to sort a list." A third is happy he could still do it by hand and expects the later puzzles to destroy him, "but that has always been the case anyways."

There's a good anecdote buried in there too, from someone who used AoC as a security exercise at a previous employer: wait for a hard day, take a working solution from the Reddit megathread, add credential-stealing code with mild obfuscation, publish it to a plausible repo, and get a colleague to recommend it in the office. Nobody in that story was compromising a compiler. They were compromising the thing developers do when they're behind and looking for code to borrow — which is also the thing agents now do at scale.

## Scott Aaronson's correction is the best paragraph on the quantum story — 559 points

**559 points** · 775 comments · [scottaaronson.blog](https://scottaaronson.blog/?p=10405) · [HN discussion](https://news.ycombinator.com/item?id=50701252)

His post, "Now It Can Be Told," is the one that opens with Charles Hoskinson tweeting a hash of the paper title and Michael DeBono brute-forcing the title with Gemini and Fable, and it now carries an update written after the paper landed. Read the update and skip the rest.

The technical addition that the press coverage missed: the attack scales as n^O(log n) in the structure degree n *at fixed rank r*, but it is exponential in poly(r). ML-KEM and ML-DSA raise their security levels by increasing the rank while holding n at 256. So the algorithm improves with a parameter the standards don't scale — which is exactly what I wrote yesterday, and Aaronson adds the half I left out: for any *fixed* rank, the rank term is still exponential, so the rank dependence is the thing that decides whether this matters.

Then Noah Stephens-Davidowitz's comment in his thread supplies the number that makes it uncomfortable. ML-KEM-512 uses rank 2. At that rank the new attack is impractical "merely" because the constant factors are galactic. Aaronson's response is the most honest sentence published on this all week: he is "deeply uncomfortable with any cryptosystem whose security rests only on constant factors, rather than on the hypothesis that any attack takes time that scales exponentially with some parameter." Astronomical constants get improved. That's the whole history of cryptanalysis in one line.

He also draws the process lesson, at his own expense: the informational void — talk schedules, teaser statements, a hash, weeks of open-secret rumor — is what caused him to miss the rank dependence while relaying what he was hearing. Either disclose everything immediately, he says, or brief at most three outside experts under secrecy. The middle path produced a week of speculation and a correction from the person doing the speculating.

## CellGemma predicts cell responses, and the baseline is the argument — 544 points

**544 points** · 108 comments · [deepmind.google](https://deepmind.google/models/gemma/cellgemma/) · 302 points · 80 comments · [blog.google](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/) · [HN discussion](https://news.ycombinator.com/item?id=50726701)

DeepMind's new open model predicts how human cells respond to four kinds of intervention — small molecules, cytokines, CRISPR perturbations, and real patient treatments — trained on more than 564 million cell states. It's built on Gemma 4 E4B, runs on a single workstation GPU, gives each of ~20,000 human genes its own token instead of splitting gene names into fragments, and is one-sixth the size of last year's 27B model. In collaboration with academic partners it flagged drugs that sensitize resistant tumor cells to CAR T therapy, and the lab confirmed the effect.

The headline claim is "captures nearly 50% more true biological signal than a simple statistical average." That phrasing is doing a lot of work, and the top comment — from someone who read the paper — takes it apart properly. Several of the seven models CellGemma is compared against don't beat the mean-shift baseline at all, which is embarrassing for the field. And CellGemma gets the mean expression for each context inside its context window, so "beat the average" is a lower bar for it than for the models that weren't given that input. A second commenter adds the fair correction: the bar isn't as low as it sounds, because predicting the average shift only scores 33% and the best published competitor is at 31%, against CellGemma's 49%.

Both of those can be true. The model is a real advance over a field that mostly fails to beat a mean, and the benchmark is a relative improvement over a weak reference class rather than evidence that it understands a cell. For anyone in regulated work, the useful framing is the third commenter's: the value today is triage — telling you whether your -omics result is known biology or something new — not discovery.

## Eugen Rochko's list of objections — 451 points

**451 points** · 646 comments · [eugenrochko.com](https://eugenrochko.com/robots) · [HN discussion](https://news.ycombinator.com/item?id=50729515)

The Mastodon founder, who stepped down in 2025, published a living document of his personal objections to LLMs, sorted into ethics, epistemology and society. Training on work nobody consented to give; energy burn on results that then have to be verified; concentration of economic and informational power in the hands of the people who own the means of production, which are now also the means of information; digital pollution making genuine material harder to find; flattening of culture; incentive to do everything alone.

The predictable objection arrived in the top comment: "there's nothing new here." That's true and it's beside the point, because the document doesn't claim novelty — its first sentence says it's a living document of personal objections. The more interesting critique is in the middle of the thread: items two and three describe pre-AI technology perfectly. Datacentres are not the first industry to burn irreplaceable resources, and concentration of media power predates the transformer by a century.

The objection that survives all of that is the epistemic one, and it's the one the thread keeps circling: people accepting a chatbot as an oracle, and professionalism losing to whoever has a more convenient answer. That isn't a complaint about a tool. It's a complaint about what your neighbours do when the tool is cheap, and there is no configuration flag for it.

## Code beats pixels for AI illustration — 439 points

**439 points** · 195 comments · [simonwillison.net](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/) · [HN discussion](https://news.ycombinator.com/item?id=50724017)

Simon Willison's observation: the 2026 text models are much better at visual design than their predecessors, and asking them for SVG or 3D code produces something more useful than asking an image model for a picture. He made a 1970s-style poster for the Kakapo recovery project with Gemini 4 Neon, iterated on it — make the face more realistic, fix the text overflowing the pill — and ended up with an SVG he could edit directly in Inkscape or Illustrator.

The advantage isn't quality. It's that everything stays editable, in a format a designer can open, with the layout expressed as numbers instead of as a fresh roll of the dice. He also checked the numbers the model put on the poster against the sources it found, and they were right.

The caveat is in his own transcript: AI Studio doesn't render SVGs, so the model couldn't see its own mistakes and needed him to describe them. That's the current state of the art — a very good layout engine that is blind to its output until a human or a rendering step tells it what went wrong.

## ATProto Spaces is in public beta — 400 points

**400 points** · 159 comments · [atproto.com](https://atproto.com/blog/the-spaces-public-beta-is-now-live) · [HN discussion](https://news.ycombinator.com/item?id=50719485)

Bluesky's protocol gets its biggest expansion since launch: spaces, a way to define a social context smaller than the public internet, from a personal journal to a group of millions. Data still lives in an individual's PDS and is defined by lexicons; a space is a boundary around a set of records with an access list. Existing accounts work, apps can be built against it today, and over 1,300 PDS hosts had support enabled within 24 hours. There's a new sync mechanism, TypeScript and Go SDKs, and a Jetstream utility.

Read the post carefully and note what it doesn't say. The word "encryption" does not appear. A space is an access boundary on a protocol whose entire design is public repositories replicated across hosts — so "private" here means not publicly indexed and not accessible to apps without a grant, not unreadable by the server holding your data. That is a coherent design and a very different trust model from Signal, and the post doesn't draw the distinction because the post is a product announcement.

The honest question for the beta is the one Bluesky has never fully answered: what stops the access list from becoming a platform policy, and what happens to a space when the PDS host decides it doesn't want it. The protocol docs may answer that. The announcement doesn't.

## Twenty thousand Borderlands players found an IBD signal — 375 points

**375 points** · 135 comments · [today.ucsd.edu](https://today.ucsd.edu/story/bacteria-linked-to-inflammatory-bowel-disease-identified-with-help-from-millions-of-gamers) · [HN discussion](https://news.ycombinator.com/item?id=50720734)

UC San Diego and McGill trained a model on citizen-science data from Borderlands 3 — a microbiome minigame, Borderlands Science, that shipped inside the game — and identified two microbial signatures of inflammatory bowel disease: levels of *Alistipes* and *Pseudoruminococcus*. More than 20,000 players contributed. Rob Knight and Jérôme Waldispühl are the senior authors, which is about as credible as this field gets.

Keep the claim size right. This is an association found in a convenience sample of gamers, not a mechanism, and the paper says follow-up work in mice and humans is needed. *Alistipes* in particular has a literature full of contradictions — both protective and pro-inflammatory effects have been reported — so a new association with it is a hypothesis, not a finding you can act on.

What's genuinely interesting is the method, and it's underrated: the constraint in microbiome research isn't sequencing cost any more, it's human attention on alignment and curation. Putting the puzzle inside a game people already play gets you 20,000 curators for free. That trick generalizes well beyond gut bacteria, and it works precisely because the players aren't being asked to do science.

## Backblaze is leaking B2 filenames to an ad tracker again — 364 points

**364 points** · 66 comments · [bsky.app](https://bsky.app/profile/simon.overgrown.garden/post/3n2wkmsxzik2b) · [HN discussion](https://news.ycombinator.com/item?id=50717723)

Simon Fondrie-Teitler checked Backblaze's site after a privacy policy change and found B2 sending the names of users' files to a LinkedIn ad tracker. In 2021 Backblaze admitted doing the same thing with Facebook.

Filenames are the metadata that matters. A backup of client work, medical documents, or source code leaks its entire structure through names alone, and no amount of encryption at rest helps, because the provider has to know what it's storing to serve it. The mitigation is client-side encryption with a tool that encrypts names as well as contents — restic and borg both do — which is what the thread recommends within four comments.

The thing to note is that this is the second time. The first incident produced an apology and a promise. Six years later the same data is going to a different ad network, which tells you the default at the company level never changed, only the specific integration that got caught.

## Take-Two had 10,100 repositories taken down — 335 points

**335 points** · 274 comments · [blog.dera.page](https://blog.dera.page/posts/gta-6-weaponization-of-copyright/) · [HN discussion](https://news.ycombinator.com/item?id=50720975)

Mubelotix forked a GTA 6 recompilation project out of curiosity, never wrote a line of it, never compiled it, and got a DMCA notice from Take-Two anyway. His fork was one of about 1,000 repositories in the `fxceless/victory-fork` network. Across four notices, GitHub removed about 10,100 repositories: 3,007 in the Leonida network on November 24, then roughly 2,700 in VIctory and 3,400 in VIctory-NVIDIA a week later.

The notice is where the argument is. Take-Two explicitly acknowledges that users must supply their own game files — "the instruction to 'bring your own files' attempts to shift the responsibility" — so the claimant knew the distinction between the software and the copyrighted material it operates on. The notice doesn't identify a single file containing Rockstar code, a texture, a model, or a sound. GitHub's own note says it "did not find sufficient information to determine a valid anti-circumvention claim" and then disabled the repositories on other copyright grounds anyway.

The precedent that makes this worse is one the post spends a section on. In September, a Microsoft employee acting for Mojang filed a DMCA notice against AnarchyMod, a Fabric mod for a Minecraft anarchy server that contained no Minecraft code, no art, and no authentication bypass. GitHub disabled the whole network. The developers filed a counter-notification and say they had no human response after 40 days. Sega v. Accolade and Sony v. Connectix established that reverse engineering for interoperability can be fair use; nothing about that changed. What changed is that the party receiving the notice now owns the host.

## The bitter lesson ate your AI factory — 325 points

**325 points** · 259 comments · [zmievsa.org](https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/) · [HN discussion](https://news.ycombinator.com/item?id=50727922)

Stanislav Zmiev's argument, from October 26: every layer of workflow you build on top of a model gets eaten by the next model. Code completion, prompt engineering, harness engineering, spec-driven development, loop engineering, software factories, dark factories — all of them, and the deaths are datable. o1 made few-shot and chain-of-thought prompting irrelevant. Sonnet 3.5 started vibe coding. Sonnet 3.7 made careful prompts unnecessary. Opus 4 and 4.5 made agentic coding viable, which killed tab-complete. GPT-5.4 tracked a long task list without a plan mode, which killed plan mode, spec-driven and the Ralph loop.

He cites evidence rather than asserting it, which is what makes the piece more than a hot take: Dan Luu's 26 testing instructions and popular testing skills did worse than no instructions on a Zstd implementation; Kun Chen measured TDD making agents worse; near-bare mini-swe-agent matched Claude Code and Codex CLI on DeepSWE.

The overreach is in the title. Workflows are dead for *peak score on benchmarks*, and they are very much alive for reproducibility, audit trails, and the thing regulated industries actually need, which is a process you can show someone. A harness that lowers the average and narrows the variance is worth having when a bad run costs a validation package. But his core observation holds and it's uncomfortable: the skills and scaffolds people invested in this year have a half-life measured in model releases, and the rational response is to defend the parts that are about your domain rather than the parts that compensate for a model's weaknesses.

## Please stop the vulnerability FUD — 325 points

**325 points** · 249 comments · [shubs.io](https://shubs.io/can-we-stop-with-the-vulnerability-fear-uncertainty-and-doubt-please/) · [HN discussion](https://news.ycombinator.com/item?id=50723511)

Shubs (co-founder of Assetnote) argues that the frontier-model vulnerability announcements of the last three months — php2shell, nginx2shell, java4shell — are being marketed as internet-breaking when most require preconditions that make mass exploitation impractical. His comparators are log4shell, react2shell and wp2shell, which were trivially exploitable with minimal preconditions and did lead to mass compromise. The cost of the confusion is defender fatigue: teams that chase every "oh shit" headline will be slower on the one that's real.

He is not a neutral party — he sells attack surface management, and the post is partly an argument that his own category of careful, boring scanning is the one that matters. That doesn't make the observation wrong. He also cops to a specific miss: his team identified the java4shell flaw as early as September 22 and didn't report it to Oracle at the time.

The thread is mostly security people agreeing while arguing about which of the recent bugs would have been exploitable in practice, which is the right argument to have and almost never happens in public. The measurable version of his claim is patch latency — if the median time-to-patch is rising while the number of critical advisories rises faster, he's right and nobody needs to trust his motives.

## TinyGo 0.45.0 — 297 points

**297 points** · 46 comments · [github.com](https://github.com/tinygo-org/tinygo/releases/tag/v0.45.0) · [HN discussion](https://news.ycombinator.com/item?id=50724771)

The biggest release in the project's history: more than 560 commits, and a new floor of Go 1.26. The headline for anyone writing real programs is that `reflect` is now much closer to complete — `StructOf`, `FuncOf`, `MapOf`, `Value.Call`, `MakeFunc` and channel support all work, which is the class of feature that turns "TinyGo can't run this library" into "TinyGo can."

Embedded side: initial ESP32-P4 support, the cores scheduler now running on the original ESP32, PSRAM on ESP32 WROVER and S3 Octal, a new `machine/watchdog` package, capacitive touch on ESP32 and S3, WiFi plus PWM/SPI/flash on the C6, and new board definitions for the Waveshare and Elecrow P4 boards and the Arduino Nano R4. On Linux, `os` now starts processes with `posix_spawn`, so `Process.Wait`, `Kill` and `Signal` exist.

Worth saying plainly: this is what a healthy small-language-runtime project looks like in year eight. No funding announcement, no foundation, no rebrand — a changelog where every line is a bug someone hit.

## The moat is sinking — 291 points

**291 points** · 314 comments · [sharamp.com](https://sharamp.com/personal/moat/) · [HN discussion](https://news.ycombinator.com/item?id=50721809)

The argument, from November 24: every time you work out a way to orchestrate agents, you're doing free R&D for Anthropic, which will fold the technique into the next model. Wrappers already got eaten. Engineers and their personal workflows are next. The analogy is the hyperscaler model — servers on demand, nothing wasted, no severance — except the thing being rented is engineering capacity.

The post is short on evidence and long on grievance, and the opening line ("You're all doing free work for Anthropic, you know") is the kind of thing that reads as insight at 2 a.m. and as resentment at noon. The unfalsifiable parts deserve the skepticism they get in the thread.

But one claim in it is testable and already tested: the wrapper layer did get absorbed. Every product that was a prompt plus a UI in 2024 is a feature in a model in 2026, and nobody who built one got paid for the transition. The extension of that to workflows is a prediction, not a fact, but it's the prediction with the best track record on this page.

## How to recover your ISP router's PPPoE password — 277 points

**277 points** · 110 comments · [xetera.dev](https://xetera.dev/article/finding-your-isp-routers-credentials) · [HN discussion](https://news.ycombinator.com/item?id=50723105)

xetera moved apartments, got downgraded from gigabit to 100 Mbps, and learned that "fiber internet" in his building means fiber to the basement and VDSL to the flat. That's the rant half of the post, and it's the part most people will recognize: the marketing calls the cable material a technology.

The technical half is a clean little piece of work. The ISP won't give him the PPPoE credentials for his own line, so he runs a PPPoE server on pfSense, points the ISP router at it, captures the CHAP exchange with tcpdump and Wireshark, and cracks it — CHAP uses MD5, sometimes DES, and the challenge-response is grindable on modern hardware. He's careful about the threat model: you need physical access to the router, and there's no meaningful record of customers being hijacked this way, which is exactly why the refusal to hand over the password is security theatre rather than security.

If you want to do this yourself, the article documents the whole PADI/PADO/PADR/PADS sequence and links an automated tool. The genuinely useful detail is at the end of his ISP hunt: the technician on the phone told him the truth about FTTB in thirty seconds, after three weeks of web pages that didn't.

## Michael Levin's Platonic space hypothesis — 263 points

**263 points** · 214 comments · [quantamagazine.org](https://www.quantamagazine.org/does-behavior-emerge-from-beyond-the-physical-world-20261130/) · [HN discussion](https://news.ycombinator.com/item?id=50718594)

Natalie Wolchover interviews Levin about the paper he published in *Philosophies*, "Ingressing Minds: Causal, Non-Physical Patterns In-Form Natural, Synthetic, and Hybrid Embodiments." The thesis: the forms and goal-directed behaviors we see in cells, organisms and AI agents are not produced by their physical substrate. They exist as patterns in a nonphysical "Platonic space" and *ingress* into physical embodiments. Numbers and shapes are the fixed rocks of that space; salamander legs, biological goals and thought processes are the moving parts.

Levin has the standing to be taken seriously, which is why this is on the front page rather than dismissed. Anthrobots that swim and repair neural tissue, planaria that grow two heads and pass the memory of it to their severed pieces, a working eye grown on a tadpole's tail, a grafted tail that reshapes itself into a leg. Those results are real and none of them are explained by "the genome says so."

The problem is that a hypothesis which can't be wrong isn't doing work. Levin says his experimental program will probe the structure of Platonic space, and that's the only part of this that can be evaluated — but the neuroscience response quoted in the piece is the right one: "I think there is at most one world." Developmental biology already has physical mechanisms — bioelectric gradients, mechanotransduction, tissue-level feedback — that produce exactly these results without invoking a realm. The enthusiasm in the piece comes from technologists (Packy McCormick calls him the most important scientist of the era) and the skepticism comes from biologists, and that split is itself informative about who wants this to be true.

## The FAA finally explained the November 13 ground stop — 226 points

**226 points** · 215 comments · [local3news.com](https://www.local3news.com/regional-national/cause-of-faa-systems-failure-that-grounded-flights-nationwide-identified-contractor-says/article_194bc6e5-67cd-57e0-9cf9-ee66f381e067.html) · [HN discussion](https://news.ycombinator.com/item?id=50710127)

Administrator Bryan Bedford testified before a House aviation subcommittee, and L3Harris released its own finding. On October 21 a technician tried to install a new telecom router at an FAA facility in El Dorado, Arkansas, and failed; the work was suspended. On November 13 he came back. The primary fiber line he was connecting to had a fault, which destabilised the router's self-configuration, and when he forced it through, the misconfiguration cascaded onto a backup copper line and flooded the network with signalling — "1,000 connection attempts every 4 to 5 seconds," per the FAA. Radio and radar feeds went unstable at 17 of the 22 en route centres, which is why every flight in the country stopped.

L3Harris's version is "incompatibility between two different types of network routers, compounded after a recent copper-to-fiber upgrade." The FAA had already paused installs of Juniper Networks routers while the investigation ran, and neither Bedford nor L3Harris would name the router vendor or say what the immediate fix was.

The part to sit with isn't the vendor. It's that a single field technician, retrying a job that had already failed once, could take down the air traffic control system in a country of 340 million people — no lockout, no canary, no second pair of eyes on a change to the network that carries radar feeds. Bedford's conclusion was a request for $50 billion, up from the $30 billion the agency asked for originally. Money may well be part of the answer. It isn't the lesson.

## Also new, below the sections

- **OpenMono** ([348 points](https://openmono.com/), 107 comments) — an open-source monospace font built on Iosevka, commissioned by Anomaly for OpenCode: nine weights, five widths, 55 ligatures, 3,527 characters across six scripts, OFL licensed. Ninety styles with a Nerd Font variant included, which is the detail that decides whether anyone switches.
- **Amazon S3 can read parts of an upload in progress** ([265 points](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-supports-reading-parts-multipart-uploads/), 69 comments) — a new `GetPart` API plus an `s3:MultipartUpload:PartUploaded` event lets a pipeline start transcoding or transcribing the first 5 GB while the rest is still arriving. Boring, genuinely useful, and the kind of feature that removes a homegrown workaround from a thousand codebases.
- **A GUI for polishing what your coding agent writes** ([224 points](https://draftmux.raine.dev/), 100 comments) — Show HN: a diff-and-edit surface for agent prose, on the theory that the model's output is a draft and the human's job is the last 10%.
- **British Airways had no WiFi because a certificate expired** ([223 points](https://twitter.com/andrewjscott/status/2127358922671497266), 149 comments) — the certificate on `shop.ba.com` was valid from October 25, so it auto-renewed a month early and the webserver was never reloaded. An in-flight connectivity engineer in the thread points out the more interesting possibility: if the portal is served from a box on the aircraft, a broken uplink makes the certificate go stale too, and "the CTO should be fired" is not the diagnosis.
- **Heretic has a new maintainer** ([204 points](https://github.com/Vinay-Umrethe/heretic), 30 comments) — the community repo for the abliteration tool, four days after its author's death. The thread is mostly people being decent about the timing, plus one genuinely useful note: targeted abliteration for the refusals you actually hit degrades a model much less than the maximal uncensored variants.
- **TCP/IP over the air on ham radio** ([204 points](https://m17project.org/2026/11/27/tcp-ip-over-the-air-with-linht/), 35 comments) — two laptops exchanged packets over 162 km using LinHT handhelds and a protocol called FART (Fast Amateur Radio Transport), from idea to field test in six days. 14–88 kbit/s in 25 kHz channels, up to 400 kbit/s in the wide profiles. They wanted to play Quake over it.
- **Show HN: Device, a free open-source DAW** ([204 points](https://devicedaw.github.io/), 96 comments) — AGPL, pre-alpha, 44 instruments and effects, VST3/CLAP/AU, exports to Ableton Live sets. The top comment is the correct one and worth reading before you download: if you're shipping an agent-built clone of an established tool, don't sell it on features — say what makes it different and who will maintain it after you stop.

## Still on the page

133 of today's 160 are stories the last four roundups already covered. The frozen top of the page is the same frozen top: Jensen Huang 2,868 → 2,871, Ladybird 2,484 → 2,486, Aaronson's "HOLY SHIT" post 2,055 → 2,057. Then there are the ones that moved, and the list is unusually top-heavy in the 200–400 band, where yesterday's also-rans doubled.

| Story | Last | Dec 2 |
| --- | --- | --- |
| [Amazon Ergo: A fast, cost-effective open-weights model](https://www.aboutamazon.com/amazon-ergo) | 377 (12-01) | 1,766 (+1,389) |
| [Michael Caine has died](https://deadline.com/2026/12/michael-caine-dead-2-1237237066/) | 216 (12-01) | 737 (+521) |
| [Ty 1.0: Fast Python type checker and language server](https://astral.sh/blog/ty-1.0) | 261 (12-01) | 706 (+445) |
| [Cryptopocalypse](https://www.argmin.net/p/cryptopocalypse) | 345 (12-01) | 750 (+405) |
| [Claude 5-minute prompt cache vs GPT 30-minute cache](https://www.requesty.ai/blog/claude-5-minute-prompt-cache) | 259 (12-01) | 453 (+194) |
| [Goals don't work. Rely on your values](https://adam.ci/train/goals-do-not-work/) | 341 (12-01) | 534 (+193) |
| [Micromorts](https://hugo0.com/micromorts) | 242 (12-01) | 420 (+178) |
| [Anthropic suspended us in the busiest week of the year](https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year/) | 388 (12-01) | 496 (+108) |
| [C++ needs to catch up](https://www.vinniefalco.com/p/c-needs-to-catch-up-and-fast) | 265 (12-01) | 353 (+88) |
| [Hetzner Inference API](https://www.hetzner.com/ai/inference-api/) | 501 (12-01) | 556 (+55) |
| [Fake Meta Ads Manager apps passed App Store review](https://husseinsaleh.com/2026/12/01/fake-meta-ads-manager-apps-pass-app-store-review-apple-ads/) | 387 (12-01) | 427 (+40) |
| [Philip Emanuel Weidmann has died](https://www.reddit.com/r/LocalLLaMA/comments/1y9gsrf/philip_emanuel_weidmann_developer_of_heretic/) | 569 (12-01) | 604 (+35) |
| [Bob's Company](https://lucumr.pocoo.org/2026/11/28/bob/) | 474 (12-01) | 509 (+35) |
| [Clairic and Clairic-flash are now open-weight](https://blog.cloudflare.com/open-clairic/) | 285 (12-01) | 318 (+33) |
| [Best Buy putting 4K UHD discs back on store shelves](https://www.mediaplaynews.com/the-odyssey-was-not-a-one-off-best-buy-putting-4k-uhd-discs-back-on-store-shelves/) | 673 (12-01) | 705 (+32) |
| [Nvdriver: clean-room Rust kernel driver for Nvidia GPUs](https://github.com/QuixiAI/nvdriver) | 919 (12-01) | 945 (+26) |
| [Redheads are linked to a mutation that makes them resistant](https://health.clevelandclinic.org/why-do-redheads-need-more-anesthesia) | 309 (12-01) | 330 (+21) |
| [CrowdGPT – A Collaboratively Trained AI](https://www.crowdgpt.net/) | 576 (12-01) | 595 (+19) |
| [A 5090 has more transistors than existed on the planet in 1995](https://piyh.github.io/transistor-history-vs-flagship-devices/) | 389 (12-01) | 408 (+19) |
| [People report Claude sabotages ML-related projects](https://www.reddit.com/r/ClaudeCode/comments/1y73h5x/claude_isnt_just_refusing_ml_work_anymore_people/) | 1,094 (12-01) | 1,112 (+18) |
| [Squashfs: fix a lot of AI issues and AI style issues](https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html) | 213 (12-01) | 231 (+18) |
| [A Visual Guide to Agent Harnesses](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses) | 431 (12-01) | 448 (+17) |
| [Nvidia reportedly cuts gaming GPU supply another 20-30%](https://videocardz.com/newz/nvidia-reportedly-cuts-gaming-gpu-supply-by-another-20-30-for-q4) | 273 (11-30) | 290 (+17) |
| [Post-quantum cryptography is still safe](https://blog.cloudflare.com/pq-is-still-safe/) | 221 (12-01) | 238 (+17) |
| [The state of Rust allocators in 2026](https://cetra3.github.io/blog/state-of-allocators-2026-finally-stabilised/) | 203 (11-30) | 218 (+15) |
| [Initial Assessment of Anthropic's Findings on Lattice Cryptography](https://cirg.org/statements/1/) | 793 (12-01) | 807 (+14) |
| [Writing a paper is no longer a signal](https://lemire.me/blog/2026/11/30/writing-a-paper-is-no-longer-a-signal/) | 371 (12-01) | 385 (+14) |
| [Advent of Puzzles](https://adventofpuzzles.io/) | 362 (12-01) | 375 (+13) |
| [The matrix multiplication exponent is nine fourths](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf) | 1,076 (11-30) | 1,078 (+2) |

The rest of the field moved by one to five points, including several stories that only arrived yesterday and are already done: the CIRG assessment gained 14, the Cloudflare post 17, the leaked-paper repository 2. The one number that doesn't fit any pattern is Ergo at 4.7× — same item id, same URL, no resubmission — which is the ranking reshuffling under it rather than a second wave of interest.

## Throughline

Two threads today, and they're not about AI in the abstract.

**The policy is moving faster than the threat model, and nobody will say so on the record.** The NSA published a seven-page advisory two days after the technical community concluded that the lattice attack costs more than 2^1000 quantum operations against the parameters that matter. Aaronson, reading the same paper, came away uncomfortable for the opposite reason: the standards' security now rests on constants rather than on asymptotics, and constants have a way of improving. Cloudflare published, again, that its traffic is 73% post-quantum encrypted and the hardware requirement is billions of logical qubits. All three are honest. Only one of them is a warning, and it's the one from the blogger who corrected himself.

**Ownership got a lot more literal this year.** Take-Two deleted 10,100 repositories and named no infringing file; the receiving party owns the platform, and its human counter-notification queue appears to be a rumour. Backblaze is selling the names of your files to LinkedIn, again, because the first apology didn't change the default. ATProto's idea of private is an access list on a server you don't run. And the sharpest version of the argument is the one buried in a 291-point blog post: you build a workflow, the model absorbs it, and the thing you were paid for becomes a feature in someone else's product. None of these are the same story, but they share a shape — the thing you thought you held turns out to be licensed, and the licence terms were written by whoever runs the infrastructure.

The third thread is quiet and possibly the most important: a thousand people spent yesterday writing Advent of Code by hand and discovering they were slower than they were in January. That's not nostalgia. It's the first broad measurement of what a year of delegation cost, and the number is worse than anyone wants to put in a headline.
