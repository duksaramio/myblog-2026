---
title: "Hacker News Front Page Roundup — December 6, 2026"
pubDate: 2026-12-06
description: "The crypto migration acquired numbers, a used 5G router arrived with someone else's VPN already installed, and 109 of the 141 stories above 200 points were things this page already read."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

141 of the 500 ranked ids cleared 200 points at 13:00 PST. 109 of them appeared in the last six roundups. 32 are new.

The top three did not move much: the NSA advisory at 2,776 (+6), Buffett at 2,114 (+3), Amazon Ergo at 1,829 (+2). The stories underneath them did. The Anthropic/OpenAI cryptography statement went 563 → 1,209, "Your Attention Costs $100k" 928 → 1,221, Mistral Vibe 220 → 476, and OpenSSH's default key-type change 461 → 621. When the top is frozen and the second tier keeps climbing, the page is telling you which story people are still arguing about and which ones they have finished reading.

Today's new material falls into four piles. The cryptography story acquired arithmetic — a rumour with an actual security-loss estimate, a commit that lands hybrid ML-DSA in OpenSSH, and a twenty-year-old Debian bug that turns out to sit exactly under DKIM. Agent engineering keeps producing the best writing on the site: memory systems measured against a raw event log, a catalogue of the visual tics models emit when asked to build a UI, and a drone flown by a frontier model with a six-second reaction time. The third pile is institutional: Anthropic accused of not believing its own doom numbers, OpenAI's CFO annualising one day of ad revenue, Intel's errata notes. And then there is a photograph site about owls in towels at 589 points, which is the correct response to all of it.

## Tencent's open models solved 65 of 140 open maths problems — 631 points

**631 points** · 244 comments · [hy.tencent.ai](https://hy.tencent.ai/research/hymath?langVersion=en) · [HN discussion](https://news.ycombinator.com/item?id=50784883)

Tencent's Hunyuan team published a research page claiming that its systems solved 65 of 140 open mathematical problems: 52 by the standalone Hy4 model, 13 more when Hy4 was paired with HyProver, their multi-agent theorem-proving harness. The landing page is a JavaScript shell that serves ten characters to anything that isn't a browser, so the numbers here come from the thread and the linked results repository rather than the announcement itself.

The framing that matters is in the first comment, not the press page. These models are not solving anything by reasoning in the way the word implies. They are running Lean as a trial-and-error feedback loop, generating proofs, letting the compiler reject them, and trying again for as long as the token budget holds. The star of the release is Lean plus a well-built harness, not the model. That is a real achievement and a much narrower one than "open models do mathematics" — it means the result is bounded by how much compute an organisation is willing to spend per problem, and by whether the problem can be formalised at all.

Two details worth keeping. A commenter running his own Lean formalisation benchmark reports Hy4-Flash at 32% on a 74-question subset against Astra 6.2 at 74%, so the base model is good at Lean but not frontier. Another notes Hy4 is 800B parameters with 50B active — a third the size of the models it is being compared to. And the repository has no index: 65 folders, each requiring you to open `Problem.md` to find out what was solved. If you want the claim checked, you are doing the checking yourself.

## Owls in Towels — 589 points

**589 points** · 56 comments · [owlsintowels.org](https://owlsintowels.org/) · [HN discussion](https://news.ycombinator.com/item?id=50761662)

Wildlife rehabilitators wrap owls in fabric so they can be weighed, treated, and fed without the bird injuring itself or the handler. Someone made a website of the photographs. That is the entire site: a grid of owls in towels, each with a name, some with a one-line note. Rocket, Melter of Hearts. A saw-whet with a broken wing. A snowy owl pair that looks exactly as indignant as you would expect.

The thread is not about owls. It is about the fact that a website can still be exactly what it says it is, and that this is now remarkable enough to reach the front page. One commenter has been keeping the link since it appeared in 2021 to send to people having a bad day. Another says it reminds them of the early internet. Both are right, and neither is a small thing.

## The bitter lesson for agent memory — 510 points

**510 points** · 158 comments · [hatchery.build](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory) · [HN discussion](https://news.ycombinator.com/item?id=50779419)

Hatchery, which sells an agent runtime, argues that the entire genre of specialised memory systems — the summarisers, the graph stores, the consolidation pipelines — is a mistake, and that giving an agent SQL and full-text search over its own verbatim event log beats all of it. Their benchmark numbers, on their own blog, are hard to dismiss: 85.7% on DolphinBench at $4.73 per run, against Graphon at 84.0% for $11.84 and Mem0 at 70.7% for $96.21. LongMemEval V1 comes in at 94.6% and 92.2%, and they lead all four BEAM context sizes up to 10M tokens. On LongMemEval V2 they score 79.8%, behind AgentRunbook-C at 81.2%, which is also just grep over transcripts.

The mechanism they propose is compression timing. Every memory system compresses on write, with a schema designed before anyone knows what will be asked. Search over the raw log defers that decision to query time, when the question is actually known. They sketch a three-tier hierarchy — materialised views, index, immutable log — and it is essentially a cache hierarchy, which is why it sounds obvious in retrospect.

The scepticism has to be about the benchmarks, not the argument. These tests reward retrieving facts that were stated; they do not test the case where the right answer requires noticing that two sessions twelve months apart contradict each other. A commenter makes exactly that objection, and it lands: the claim is that event processing has no advantage over raw logs *in advanced models*, which is a claim about the tested distribution, not about memory. The other tell is the scaling result — 87.2% to 90.5% to 93.8% as the model improves — which is both the paper's best evidence and its weakness, since it means the method's value tracks model capability, and the benchmark is being run by the company selling the log.

## LLM UI Smells and How to Avoid Them — 498 points

**498 points** · 234 comments · [gist.github.com](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb) · [HN discussion](https://news.ycombinator.com/item?id=50783703)

A gist that names the thing you have been looking at for two years. The opening analogy is from film: the worst thing you can have is an unmotivated camera move. Models do the digital equivalent — parallax for the sake of parallax, ambient purple glow, a pulsing green dot to indicate that something, somewhere, is alive. If an element does not tell the user what the tool does, where they are, or what to do next, it is noise.

The taxonomy is the useful part, because naming a smell is how you get it out of a code review: monospace "eyebrows" and tactical furniture (the little `SYSTEM / ONLINE` label above every heading), context leakage where the agent's internal reasoning ends up in user-facing copy, pulsing badges and fake telemetry, the generic purple aurora monoculture, "fingernail" cards with a card inside a card, emoji over-decoration, and performative marketing copy the author calls study-group slop.

The diagnosis of cause is where it gets interesting: distributional convergence (every model has seen the same shadcn dashboard), RLHF rewarding flamboyance because raters prefer the flashier answer, and context leakage from the agent thinking out loud on the canvas. The last one explains a specific failure that anyone who has shipped with an agent will recognise — the model narrates its own design process into the product. The fix is not a better model. It is a rule in the prompt and a reviewer who will delete things.

## OpenBridge is a design system for industrial HMI — 489 points

**489 points** · 111 comments · [openbridge.no](https://www.openbridge.no) · [HN discussion](https://news.ycombinator.com/item?id=50778049)

A Norwegian open design system for maritime and industrial operator interfaces: Figma library, web components, an icon set built for glanceable reading at distance, and published design cases. It has been running since 2017 on Norwegian Research Council and EU funding, which is roughly the only way a design standard for control-room software gets funded.

The reason it is on the front page is that everyone who has sat in front of an HMI recognises the problem. Industrial interfaces are built by control engineers, sold on feature checklists, and validated against a functional spec that says nothing about whether an operator can find the alarm reset at 3am. OpenBridge is a free, researched baseline for the visual layer, and a free baseline is worth more than it sounds — it gives a reviewer something to point at that isn't personal taste.

What it does not do is the hard part. A design system cannot fix an alarm philosophy that floods the operator with 400 standing alarms, cannot substitute for ISA-18.2 rationalisation, and does not produce the traceability evidence a regulated site needs for computerised system validation. Treat it as the UI layer of a validated system, not as validation. The components are also only as good as their conformance: check the accessibility and keyboard-navigation claims on the storybook before you put them in front of an operator who is wearing gloves.

## Local models are good enough now — 440 points

**440 points** · 371 comments · [potluria.com](https://www.potluria.com/blog/local-models-are-good-enough-now) · [HN discussion](https://news.ycombinator.com/item?id=50783316)

Alec Potluri cancelled his Claude subscription a few months ago when Qwen3.8-27B shipped, on the grounds that it solves nearly every task in his problem space. The post is deliberately scoped to people who already use LLMs heavily and only care about who owns the compute — no attempt to convert anyone.

The thread's pushback is better than the essay. The most-upvoted reply is a flat warning that this experience is not normal: Qwen3.8-27B is impressive *for its size*, and someone reading this should not go buy a GPU on the strength of one developer's anecdotes. Another commenter points out that this exact essay gets written every six months — the same post in June nominated Gemma 4 26B — which is either evidence of steady progress or evidence that "good enough" is measured against whatever you last used. And the economics objection is the one nobody answers: cloud inference keeps getting cheaper while RAM and GPUs do not, so local only pays back if you sustain heavy daily use for years on hardware that depreciates faster than the models improve.

The defensible version of the claim is narrower and more useful than the headline: build an eval for your own work, and if a 27B model plus a decent harness passes it, you have removed a vendor from your dependency graph. That is a privacy and resilience argument. It is not a cost argument yet.

## A third mobile OS is needed and nobody can build one — 436 points

**436 points** · 394 comments · [blog.ovalerio.net](https://blog.ovalerio.net/archives/3359) · [HN discussion](https://news.ycombinator.com/item?id=50776982)

Gonçalo Valério moved his daily phone from Android to Ubuntu Touch, expected a weekend project, and was done inside an hour. The essay that came out of it is dated October 25 — this is a six-week-old post that resurfaced today, which is itself the finding: people keep rediscovering that the alternative is closer than it was and still not close.

His argument is not that Ubuntu Touch is ready. It is that the components now exist, the hardware support is the only missing piece, and the only actor who can supply it is a regulator or a state. The thread mostly agrees and then splits on mechanism. One camp says you need to be a vertical company — build the OS and the phone together, as Apple and Google did — and that grafting onto someone else's hardware will never work. Another says the bootloader and driver situation is a legal problem, not an engineering one, and that postmarketOS on unsupported devices is now a few hours of work with an AI assistant doing the driver archaeology.

Both are describing the same wall from different sides. A third mobile OS needs apps, which need users, which need hardware support, which needs a manufacturer to bet against the two companies that own the distribution. That loop has been closed for fifteen years and no amount of enthusiasm has opened it. The honest read of the thread is that HarmonyOS is the only third OS with a real user base, and it exists because an industrial policy built it.

## Yes, P-256 is probably cooked — 397 points

**397 points** · 216 comments · [int08h.com](https://www.int08h.com/post/how-cooked-are-your-keys/) · [HN discussion](https://news.ycombinator.com/item?id=50775795)

The week's cryptography rumour finally got a number. The claim circulating is that a new algorithm reduces the security of an *N*-bit elliptic curve key from *N*/2 bits to *N*/3 bits. For the 256-bit curves everything uses, that is 85 bits of security instead of the 128 everyone assumed — a loss of 43 bits, which in a logarithmic unit is not a rounding error.

The author of this post is careful to say he has no idea how bad it is, and that no public paper spells out what is happening. What he does is assemble the timeline of the week — the NSA advisory, the joint statement, the OpenSSH commits, the researchers being told to steer clear of cryptography-breaking mathematics — and conclude that the consensus reading is a significant reduction, with unknown scope: other curves, FROST, VOPRFs, BLS signatures, pairings. Part two, where he models scenarios, is not written yet.

John D. Cook, in [a separate post](https://www.johndcook.com/blog/2026/12/05/dlp-attack/) published the same day, does the part everyone wants: what 85 bits means in practice. It does not mean broken. It means an attack costs roughly the energy to boil a lake — his back-of-envelope range is $10 million to $1 billion, with the caveat that the assumptions about specialised hardware dominate the answer. Bitcoin researcher Justin Drake's line, quoted approvingly, is that if you hold under $10 million in assets no action is required yet.

The part to hold onto is that "broken" in cryptography means "weaker than believed", not "attackable this afternoon". The migration is expensive, it is being driven by a government advisory that does not cite a paper, and the actual numbers are being reconstructed from rumour by people who read the commits. That is a strange way to run the infrastructure of the internet, and it is what is happening.

## Anthropic is not living up to its ideals — 396 points

**396 points** · 276 comments · [lesswrong.com](https://www.lesswrong.com/posts/Drj97tmuiWF3e9Xya/anthropic-is-not-living-up-to-its-ideals) · [HN discussion](https://news.ycombinator.com/item?id=50777628)

Nate Soares wrote this on 19 November as a linkpost to his Substack, and it took two and a half weeks to reach the front page. The argument: Anthropic's leadership says a sizeable chance exists that superintelligence kills everyone, and uses that as the reason to build it — the train cannot be stopped, so the safest thing is to drive it better than the competition would. Soares' response is not that the premise is wrong, but that taking the responsibility onto yourself carries an obligation to change the circumstances, not merely to be the least bad actor inside them.

The specific charge is about comms. The example given is Dario Amodei on Anderson Cooper being asked directly whether he earnestly believes AI could kill all humans, and answering by attacking the motivations of a former employee instead — a claim that employee immediately disavowed — then offering that the chance of things going wrong is "not all that high", which does not square with his own 25% estimate. Soares contrasts that with what the honest answer would have sounded like: yes, and here is the risk I am personally taking with your life.

Two things to discount. Soares runs MIRI, which has an institutional interest in AI labs being either stopped or at least embarrassed. And the piece is about rhetoric, not capability — nothing in it shows Anthropic's models are more dangerous than anyone else's. But the rhetoric is the whole product when a company's licence to build rests on being the responsible one, and a public transcript where the CEO declines to restate his own probability estimate is a fact, not a framing.

## MAI Transcribe 2.5 — 392 points

**392 points** · 120 comments · [microsoft.ai](https://microsoft.ai/news/mai-transcribe-2-5/) · [HN discussion](https://news.ycombinator.com/item?id=50780836)

Microsoft's speech model now handles 10,000 keyword hints in a single request, covers 65 languages, does an hour of audio in under six seconds, and costs $0.10 per hour. The pitch is specifically about jargon: drug names, SKUs, tickers, street names, product catalogues. Anyone who has watched a transcription model turn a chemical name into three unrelated words will understand why keyword biasing is the feature that matters, and the claim of ten times more keywords than competitors is the kind of number that is trivially checkable and therefore probably true.

The comments are more useful than the launch post. One team runs it over Microsoft Graph meeting audio into S3 and reports it beating everything they tested on speaker attribution. Others ask the two questions the post does not answer: does it handle dialects, and can they run it on-premise. A Swiss German user notes that dialect handling is the entire business case and that the model is untested there; a team that transcribes meetings locally with Whisper at 15x realtime says they will never send audio to a cloud service, which makes the price irrelevant to them.

That is the actual competitive map for speech models. Cost per hour and word error rate on clean English are solved enough that they are no longer the deciding factors. Data residency and heavy-accent accuracy are.

## OpenSSH lands hybrid ML-DSA-87 — 387 points

**387 points** · 137 comments · [github.com](https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94) · [HN discussion](https://news.ycombinator.com/item?id=50781297)

A commit in openssh-portable adds `KEY_MLDSA87_P384` and `KEY_MLDSA87_ED25519` — composite keys that pair a post-quantum ML-DSA-87 signature with a classical ECDSA P-384 or Ed25519 one — plus new key file paths, `ssh-mldsa-eddsa.c`, and a vendored `libcrux-mlkem-mldsa.c`. This is the follow-through on OpenSSH's post-quantum page from earlier in the week, and it arrived as code rather than an announcement, which is the right order.

Composite, not pure post-quantum, and that is the point worth understanding. A hybrid signature is valid only if both halves verify, so the scheme survives a break in the new lattice maths *or* in the old elliptic-curve maths. Given that this week's rumour is that elliptic-curve security margins have shrunk, shipping the classical half alongside the post-quantum half is not belt-and-braces paranoia, it is the only configuration that is safe against both failure modes.

The cost is real: hybrid keys and certificates are much larger, handshake messages get bigger, and the file paths mean a new key type rather than a migration of existing ones. Anyone planning a fleet-wide rollout should count the packet sizes before assuming this is free. And the commit has no release notes attached yet, so treat it as the direction of travel rather than something to deploy on Monday.

## Apple put Warren Buffett on its homepage — 341 points

**341 points** · 206 comments · [apple.com](https://www.apple.com) · [HN discussion](https://news.ycombinator.com/item?id=50732263)

For a few days Apple's homepage carried a tribute to Warren Buffett, who died on 1 December at 96. It has since rotated off; the archive link is in the thread. Apple does not do this. The commenters who noticed were surprised less by the sentiment than by the fact of it.

The reason it landed: Berkshire's Apple position was the trade Buffett was most publicly delighted by, and he said so in 2025 — that Tim Cook had made Berkshire more money than he ever made for Berkshire himself. A company that markets on taste and design put its largest outside shareholder on the front page, and then took it down, which is exactly how a corporate gesture should work if it is a gesture and not a campaign.

There is a less sentimental read available. Apple's homepage is the most valuable retail space on the internet, and giving it away for a few days is a choice about what the brand is for. It is also the kind of thing you do for the family of a shareholder, not for shareholders.

## OpenAI's CFO annualised one day of ad revenue — 320 points

**320 points** · 174 comments · [twitter.com](https://twitter.com/ns123abc/status/2128911006709457268) · [HN discussion](https://news.ycombinator.com/item?id=50784182)

A clip from an interview with OpenAI's CFO has her explaining that the "$3 billion ad run rate" figure came from annualising a single day's revenue, and that she does not expect it to hold in the short term. The WSJ write-up that started it says only that ChatGPT's ad business "recently hit $3 billion in annualised revenue"; the clip is where the denominator becomes visible.

The fair reading, and one commenter makes it, is that she disclosed it rather than hid it. The unfair reading is also the obvious one: annualising one day is not a run rate, it is a projection with a convenient unit, and it is being said out loud by a company in the middle of raising money while stories circulate about missed revenue targets. Both things are true. The number is not a lie; it is a number chosen to be quotable.

The thread's better question is the boring one: what happens when this framing meets an S-1. If the company had listed and then described one day of revenue as an annual run rate, the sentence would be Exhibit A. Private companies get to talk like this. Public ones do not, and the gap between those two vocabularies is where a lot of AI finance currently lives.

## Gaia's fourth data release — 317 points

**317 points** · 112 comments · [esa.int](https://www.esa.int/articles/about-us/directorates/science/gaia/gaia-unveils-two-billion-star-map-of-our-galaxy-and-beyond) · [HN discussion](https://news.ycombinator.com/item?id=50780204)

Gaia's Data Release 4 is the mission's first *principal* release rather than an intermediate preview, and it contains half of everything the spacecraft observed across eleven years: two billion stars, positions, motions, and the largest survey yet of the galaxy and its neighbourhood.

The two numbers worth carrying: thousands of new exoplanet candidates, and the dormant black hole count going from 3 to 23. All of the new ones are more than five solar masses, found by the wobble they induce in a companion star rather than by anything emitting. Two are records — the most massive dormant black hole known at 37 solar masses, and the closest one to Earth. "Candidate exoplanets" means candidates; the confirmation work is someone else's decade.

The reason this matters beyond astronomy is that Gaia is the reference frame. Every distance measurement in the galaxy is calibrated against it, so a principal release resets the error bars on a large fraction of published astrophysics. The arguments in the comments are about exactly that — which distances change, and which papers are now wrong by a few per cent.

## I gave Claude a $100 drone — 312 points

**312 points** · 118 comments · [oleksgorpynich.com](https://oleksgorpynich.com/blog/claude-drone) · [HN discussion](https://news.ycombinator.com/item?id=50778976)

The build is minimal by design: a cheap indoor drone streaming 960×720 H.264 at 30fps, telemetry ten times a second over UDP, and Claude deciding what to do next from the latest frame. The prompt is one sentence — somewhere in this room a picture hangs on a wall, take off, look around, move until it is centred, then finish. The harness does the safety: Depth Anything V2 turns each frame into metres, a collision guard refuses any move that ends within 0.35m of something, and a frame matcher stops the model from claiming it has found the target when it hasn't.

The latency numbers are the story. Half a second for the frame, a tenth for the depth model, and 5.6 seconds for Claude, plus two to three seconds for the drone to execute. About nine seconds per step, of which the model is most of it. That is not a flight controller; it is a very slow supervisor giving waypoints to something that has to hold position while it thinks.

No success rate is reported and one run in one room is not evidence, so the honest claim is narrower than the headline: a general model plus a depth estimator plus a guard rail is now enough to attempt indoor spatial tasks that used to need a lot of bespoke geometry. The comments make the useful comparison — DARPA ran subterranean and indoor drone challenges for years, and the pipeline that won them was a funded research programme. Here it is a weekend and a video stream. And the equally useful caveat, from the comments: Depth Anything outdoors is roughly ±10 metres, so none of this transfers to the flying-robot future the post gestures at.

## Cracking the cryptogram in a Zürich law firm's window — 292 points

**292 points** · 52 comments · [dogatekin.com](https://www.dogatekin.com/blog/zurich-cryptogram/) · [HN discussion](https://news.ycombinator.com/item?id=50785014)

Six panels of invented symbols in the window of a building next to the Höschgasse tram stop, transcribed by hand from photographs, treated as a simple substitution cipher. The author solved the short panel first, which turned out to be the colophon telling him what he was looking at: "By order of Silvanus and Albanus, legal experts of Zürich", dated 2015. Silvanus is *silva*, forest, Wald. Albanus is *alba*, white, Weiss. The building belongs to Walder Wyss.

The other five panels decrypt to Ovid's *Metamorphoses* I, the passage on the four ages, verses 89 to 150 — starting from *Aurea prima sata est aetas, quae vindice nullo* and ending on *ultima caelestum terras Astraea reliquit*. A law firm commissioned a Latin poem about the ages of man, encoded it, and put it in a window at tram height, where it sat for a decade until someone with a notebook and patience walked past.

The write-up is worth reading for the method rather than the answer, because it is a clean demonstration of how far frequency analysis and pattern-matching get you when the ciphertext is short, the alphabet is small, and the plaintext is a text you can guess.

## Intel's Hyper-Threading errata — 280 points

**280 points** · 130 comments · [tldrdailynews.com](https://tldrdailynews.com/news/technology/technology/intel-confirms-unfixable-hyper-threading-flaw-in-alder-raptor-and-meteor-lake-cpus-blwieqih1m) · [HN discussion](https://news.ycombinator.com/item?id=50781892)

The linked article would not load — the aggregator's URL 404s — so this is written from the thread, which did the work: the original is at TechPowerUp, and the source of record is Intel's own errata documents. What they say, in Intel's language, is that with Hyper-Threading enabled one logical thread may experience delayed instruction execution when the other thread on the same core executes long-latency instructions under certain microarchitectural conditions.

That is the entire claim. It is an erratum, which means it is a documented deviation from the spec with a documented workaround (disable HT), not a vulnerability disclosure. The gap between those two things is where the headline lives: "unfixable" is correct in the sense that a microcode update cannot change the scheduler's timing behaviour, and "flaw" is doing a lot of work in a sentence that does not say the delay is attackable. Commenters ask the right question — whether "certain microarchitectural conditions" means a shared-resource side channel — and nobody in the thread has an answer, because the erratum does not give one.

Affected parts are Alder Lake, Raptor Lake and Meteor Lake. For anyone running these in a shared or multi-tenant context, the mitigation is the same one it has been since 2018 and it costs you throughput. For everyone else, this is a reminder that SMT has always been a performance trick with a security surface, and that the vendor's documentation of it arrives through errata rather than announcements.

## Why not rewrite ESLint in Rust — 267 points

**267 points** · 255 comments · [github.com](https://github.com/eslint/eslint/discussions/21626) · [HN discussion](https://news.ycombinator.com/item?id=50773224)

Nicholas Zakas answered the question he keeps getting asked, and the answer is organisational rather than technical. ESLint has never had a full-time maintainer. The most prolific team members put in around ten hours a week; most do less. A rewrite in any language is a multi-year project layered on top of the maintenance work that already consumes the available hours, and there is no version of the plan where the existing product keeps shipping while it happens.

The second reason is who contributes. The team and the contributor pipeline are JavaScript developers who enjoy writing JavaScript; a new contributor who hits a gap can fix it in the language they already use, with no context switch. Moving to Rust narrows that pool to people who know Rust well enough to write a parser for it, which is a much smaller set, and it alienates the volunteers who are the project.

The obvious counter is that Biome and oxlint exist and are fast, so the ecosystem can route around ESLint. That is fine, and Zakas says so — the maintainers' job is not to win a language argument, it is to keep a tool that millions of builds depend on working with volunteer labour. The honest takeaway for anyone who has ever said "just rewrite it" in a code review: the rewrite is the easy half. The staffing is the whole thing.

## A used 5G router arrived with someone else's VPN on it — 252 points

**252 points** · 116 comments · [blog.euhe.eu](https://blog.euhe.eu/posts/second-hand-router-backdoor/) · [HN discussion](https://news.ycombinator.com/item?id=50772179)

The author bought a second-hand Telstra 5G Modem 2 (an Arcadyan AW1000 Ultra) on a Czech classifieds site, SSH'd in, and found it already joined to a Tailscale network, configured as an exit node, advertising his own LAN — 192.168.1.0/24 — as a subnet route, with key expiry turned off. The machine name in that tailnet was `telstra-black-` followed by his surname. The node was created on 25 November at 13:59, the day he first messaged the seller and a day before they agreed on a price.

That timestamp is the part that should make you sit up. The router was provisioned into someone's tailnet before the sale was agreed, named after the buyer, and pointed at the buyer's network range. Whatever the seller's explanation, the device was prepared for the person who was about to own it. The post also documents a passwordless root shell listening on every interface, which is a separate and more mundane kind of awful.

The follow-up is the useful part: part two ports Linux 6.12 and OpenWrt to the board. Buying used carrier hardware is cheap because it is e-waste with a modem in it; the firmware is whatever the carrier shipped, the admin credentials are often shared across a batch, and nobody has audited any of it. Treat a second-hand router as an untrusted computer that happens to route packets.

## How hot are mitochondria — 248 points

**248 points** · 99 comments · [matthewleighton.substack.com](https://matthewleighton.substack.com/p/how-hot-are-mitochondria) · [HN discussion](https://news.ycombinator.com/item?id=50716565)

In 2018 a group measured mitochondrial temperature at 50°C against 38°C for the rest of the cell, using a fluorescent probe called MitoThermo Yellow that concentrates inside the organelle and reports temperature by emission intensity. The claim should have been impossible: a back-of-the-envelope heat-transfer calculation says a temperature difference that large inside a living cell is off by about eight orders of magnitude. The discrepancy has a name, the hot mitochondria paradox, and it has survived eight years.

This essay is the best explanation of the paradox I have read, because it does the thing most pop-science versions skip: it asks what temperature means when you are measuring it with a molecule instead of a thermometer. Equilibrium definitions of temperature agree with each other. A fluorescent probe in a living cell is not at equilibrium, and the author's hypothesis is that nonequilibrium fluctuations inside the mitochondrion make the probe report hotter than the local mean — the thermometer is the artefact.

That is stated as a hypothesis, not a result. But the reasoning is checkable, the fluctuation physics is established, and it reframes the finding: if the probes over-read, then a decade of "mitochondria run hot" claims need re-examination, and if they do not, the heat-transfer estimate is wrong in a way nobody has explained. Either outcome is more interesting than the headline number.

## Ninety-six domains still sign mail with a Debian 2008 key — 235 points

**235 points** · 38 comments · [dreamstation.systems](https://dreamstation.systems/personal/dkimdebian.html) · [HN discussion](https://news.ycombinator.com/item?id=50776787)

The Debian OpenSSL bug behind CVE-2008-0166 dates to 2006: for two years, Debian's OpenSSL package fed almost no entropy into the RNG, leaving the process ID as the only varying input, which meant 32,768 possible keys per architecture and per key type. The keyspace was enumerated within days of disclosure. Everyone patched. That was supposed to be the end of it.

DKIM arrived at exactly the wrong moment — RFC 4871 was published in 2007, early adopters generated their domain keys in 2007, and a lot of those keys were generated on Debian. DKIM does not require key rotation. The author scraped the DKIM DNS records for the Tranco top million domains and found 96 that still publish a CVE-2008-0166 key, down from 101 after he emailed them. He does not name them, but says the list includes a major standards organisation and a government health department, and that anyone can forge validly signed mail for those domains.

This is the cleanest illustration of the week's theme that you could ask for. The cryptography story is not about an algorithm being broken by a quantum computer; it is about key material that was weak when it was generated, deployed into a protocol with no rotation requirement, and left in DNS for two decades because nothing forced anyone to look. The migration to post-quantum signatures will inherit the same failure mode unless somebody builds the rotation into the protocol.

## Also new, below the sections

- **Snakes can cartwheel** ([452 points](https://news.ycombinator.com/item?id=50722008), 77 comments, [sciencefocus.com](https://www.sciencefocus.com/news/snakes-cartwheel-footage)) — dwarf reed snakes from Southeast Asia roll at 3.7 m/s, about four times their fastest slither, and hold their heads still while doing it. Toho University filmed it; the slow motion is why it is on the page.
- **RSS Still Works** ([340 points](https://news.ycombinator.com/item?id=50778105), 122 comments, [toolbox.rss.here.now](https://toolbox.rss.here.now/)) — a hand-maintained directory of readers, sync services and self-hosted options, updated this week with a single new entry. The list is the argument: the ecosystem is unglamorous and alive.
- **Website where an animated cat generates your password** ([262 points](https://news.ycombinator.com/item?id=50773516), 78 comments, [catpassword.com](https://www.catpassword.com)) — Web Crypto API, 8 to 48 characters, no network calls, passwords never leave the tab. The cat animation is the product; the randomness is correct.
- **Open Music Theory** ([241 points](https://news.ycombinator.com/item?id=50780145), 87 comments, [viva.pressbooks.pub](https://viva.pressbooks.pub/openmusictheory/)) — a free, complete music theory textbook on Pressbooks. The comments are teachers explaining what they have replaced with it.
- **What broke when I enabled PQC for Git and SSH** ([215 points](https://news.ycombinator.com/item?id=50770294), 80 comments, [nordlenord.github.io](https://nordlenord.github.io/my-shared-notes/?id=f86ed9e6f4ac17225617717a5a14255f)) — a shared note that renders only with JavaScript, so I couldn't read it. The thread is the field report: key sizes, agent support, and which tools silently fall back to classical algorithms.
- **Congress could put encrypted messaging at risk** ([213 points](https://news.ycombinator.com/item?id=50775540), 54 comments, [eff.org](https://www.eff.org/deeplinks/2026/12/congress-could-put-encrypted-messaging-risk-next-weeks-defense-vote)) — EFF on the STOP CSAM Act (S.1829), which Hawley negotiated into the NDAA. Must-pass legislation is how client-side scanning gets enacted without a standalone vote.
- **Repository Is Maintained by the New Official Heretic Community** ([206 points](https://news.ycombinator.com/item?id=50724245), 30 comments, [github.com](https://github.com/Vinay-Umrethe/heretic)) — a fork of the abliteration tool claiming to be its new home, after the death of the developer whose name the project carried. The thread is people working out who actually holds the project.
- **Stanford lecture: Knuth on Claude and the Art of Computer Programming** ([208 points](https://news.ycombinator.com/item?id=50755200), 75 comments, [youtube.com](https://www.youtube.com/watch?v=-1AajkwngqM)) — the video would not render for me, so all I can report is that a Knuth lecture with that title is the least surprising 208 points of the week.
- **Plain Text Accounting** ([202 points](https://news.ycombinator.com/item?id=50756452), 78 comments, [plaintextaccounting.org](https://plaintextaccounting.org/)) — the hub for ledger, hledger and beancount. Plain-text ledgers in version control, which is what most finance software should have been.
- **NSA, NIST, and post-quantum cryptography (2022)** ([200 points](https://news.ycombinator.com/item?id=50770896), 23 comments, [blog.cr.yp.to](https://blog.cr.yp.to/20220805-nsa.html)) — Bernstein's 2022 post, resurfaced because the current advisory makes his old argument about NSA influence over NIST look prescient.

## Still on the page

109 repeat stories, of which 77 moved by three points or more. The rest are flat — the front page has read them and moved on.

| Story | Last | Dec 6 |
| --- | --- | --- |
| [Joint statement from Anthropic and OpenAI on recent advances in crypto](https://www.anthropic.com/news/joint-statement-cryptography) | 563 (12-05) | 1,209 (+646) |
| [Your Attention Costs $100k](https://tornikeo.com/your-attention-costs-100k/) | 928 (12-05) | 1,221 (+293) |
| [Mistral Vibe: The coding agent for chonky codebases](https://mistral.ai/products/vibe/) | 220 (12-05) | 476 (+256) |
| [OpenSSH: "switch default key type generated to ECDSA NISTP384"](https://github.com/openssh/openssh-portable/commit/5b63da24d393ec5f08ec4371e09b692fc86587a8) | 461 (12-05) | 621 (+160) |
| [Google Play Integrity locks out alternative operating systems](https://consumerrights.wiki/w/Google_Play_Integrity_locks_out_alternative_operating_systems) | 721 (12-05) | 861 (+140) |
| [Adobe Acrobat Pro 2020 perpetual license no longer supported](https://community.adobe.com/questions-9/adobe-acrobat-pro-2020-perpetual-license-won-t-active-since-today-1658778) | 233 (12-03) | 343 (+110) |
| [California to require businesses to provide customers with human suppo](https://calmatters.digitaldemocracy.org/bills/b-29278) | 595 (12-05) | 702 (+107) |
| [FreeHand](https://microsoft.github.io/FreeHand/) | 326 (12-05) | 427 (+101) |
| [Show HN: misa77 – Up to 3x faster decompression than zstd, with better](https://github.com/welcome-to-the-sunny-side/misa77/tree/main) | 233 (12-03) | 287 (+54) |
| [Intellectual Debt After Generative AI](https://www.noemamag.com/intellectual-debt-after-generative-ai/) | 673 (12-05) | 714 (+41) |
| [Why the NSA Wants You to Hurry](https://unmitigatedrisk.com/2026/12/why-the-nsa-wants-you-to-hurry/) | 222 (12-03) | 250 (+28) |
| [Agent harnesses need their eBPF](https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/) | 273 (12-03) | 299 (+26) |
| [My OpenAI Dot made a discovery without me asking](https://echo.ls/dots-cwc/) | 788 (12-05) | 811 (+23) |
| [Make Me a Million-Bench: a benchmark where AIs build companies in the ](https://andonlabs.com/evals/mmm-bench) | 257 (12-05) | 279 (+22) |
| [Did AI rediscover a cryptographic attack NSA had known since 2015?](https://an.dywa.ng/ecc.html) | 974 (12-05) | 993 (+19) |
| [CleanYourTV: Remove Ads and Bloat from Android TV and Google TV](https://cleanyour.tv) | 585 (12-05) | 604 (+19) |
| [I just heard from a reliable source that ECC P-256 was broken](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html) | 498 (12-05) | 516 (+18) |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | 1,008 (12-05) | 1,024 (+16) |
| [How to find and upgrade SSH and PGP keys using P‑256, ED25519, and Cur](https://sethmlarson.dev/how-to-find-and-upgrade-256-bit-curve-keys) | 340 (12-05) | 355 (+15) |
| [OpenSSH Post-Quantum Cryptography](https://www.openssh.org/pq.html) | 271 (12-03) | 286 (+15) |
| [Forms at U.S. banks sending hashed data, including SSNs, to X or Reddi](https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/) | 701 (12-05) | 715 (+14) |
| [Into which trinitarian heresy hath ye fallen?](https://blesswrong.com) | 575 (12-05) | 589 (+14) |
| [BetterSPICE is a free SPICE circuit simulator](https://bspicesim.com/) | 236 (12-05) | 250 (+14) |
| [Show HN: Weavon, 99.93% Pandoc in 9.3 MB of Rust, 15-50x faster, PDF w](https://github.com/weavon/weavon) | 335 (12-05) | 348 (+13) |
| [Show HN: A GUI for polishing the text your coding agent writes](https://draftmux.raine.dev/) | 224 (12-02) | 236 (+12) |
| [Rex is now available to everyone](https://www.superlogical.com/updates/rex-available-to-everyone) | 1,092 (12-05) | 1,103 (+11) |
| [I quit big tech to build with AI](https://drawsolve.com/blog/building-with-ai) | 865 (12-05) | 875 (+10) |
| [Google sent me to collections: GCP's 20-min AI alert fired 10h late ($](https://www.reddit.com/r/googlecloud/comments/1yazk1p/google_sent_me_to_collections_20min_vertex_ai/) | 610 (12-05) | 620 (+10) |
| [Richest 0.01% of Americans now hold more than in 1929](https://bsky.app/profile/steverattner.bsky.social/post/3n3txzafd7s2j) | 582 (12-05) | 592 (+10) |
| [Bacteria linked to inflammatory bowel disease identified with help fro](https://today.ucsd.edu/story/bacteria-linked-to-inflammatory-bowel-disease-identified-with-help-from-millions-of-gamers) | 375 (12-02) | 385 (+10) |
| [After a year of tinkering, my factory is finally running smoothly](https://twitter.com/Steve_Yegge/status/2127977854944288923) | 328 (12-03) | 338 (+10) |
| [The Michigan Left is a clever highway fix for cutting left-turn crashe](https://www.jalopnik.com/2329199/highway-michigan-left-turn-crashes-median-u-turn/) | 282 (12-03) | 292 (+10) |
| [Avoiding embarrassment is getting expensive](https://tornikeo.com/avoiding-embarrassment/) | 484 (12-05) | 493 (+9) |
| [Fake Meta Ads Manager apps passed App Store review; two ran as Apple's](https://husseinsaleh.com/2026/12/01/fake-meta-ads-manager-apps-pass-app-store-review-apple-ads/) | 427 (12-02) | 436 (+9) |
| [TinyGo 0.45.0](https://github.com/tinygo-org/tinygo/releases/tag/v0.45.0) | 297 (12-02) | 306 (+9) |
| [Micromorts – visualizing your chances of dying doing everyday activiti](https://hugo0.com/micromorts) | 420 (12-02) | 428 (+8) |
| [Claude still falls for old jailbreak exploits](https://spectrum.ieee.org/anthropic-ipo-security) | 398 (12-05) | 406 (+8) |
| [OpenMono: The open-source mono font](https://openmono.com/) | 364 (12-03) | 372 (+8) |
| [Michael Levin's "Platonic Space Hypothesis" aims to explain emergent b](https://www.quantamagazine.org/does-behavior-emerge-from-beyond-the-physical-world-20261130/) | 263 (12-02) | 271 (+8) |
| [The spectrum between coding and vibe coding](https://dmitryfrank.com/articles/ai_for_coding_in_2026) | 230 (12-05) | 238 (+8) |
| [Keeping HTTPS Connections Safe in Chrome](https://blog.google/security/keeping-https-connections-safe-in-chrome/) | 517 (12-05) | 524 (+7) |
| [An OS with no threads: The Actor Model](https://www.timdbg.com/posts/dbgos-actor-model/) | 351 (12-05) | 358 (+7) |
| [The Moat Is Sinking](https://sharamp.com/personal/moat/) | 331 (12-03) | 338 (+7) |
| [Laravel Go](https://github.com/laravel/go) | 294 (12-03) | 301 (+7) |
| [Squashfs: Fix a lot of AI issues and AI style issues](https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html) | 241 (12-03) | 248 (+7) |
| [Our next chapter: Thunderbird Technologies Corporation](https://blog.thunderbird.net/2026/12/our-next-chapter-thunderbird-technologies-corporation/) | 238 (12-05) | 245 (+7) |
| [GameMaker adopts Godot's AI policy, hoping to establish consistency](https://gamemaker.io/en/blog/gamemaker-ai-contributions) | 236 (12-03) | 243 (+7) |
| [Icewind Dale](https://www.filfre.net/2026/12/icewind-dale/) | 207 (12-05) | 214 (+7) |
| [NSA advises immediate transition to post-quantum cryptography](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) | 2,770 (12-05) | 2,776 (+6) |
| [Backblaze sending the names of files on B2 to an ad tracker again](https://bsky.app/profile/simon.overgrown.garden/post/3n2wkmsxzik2b) | 374 (12-03) | 380 (+6) |
| [OpenAI's matrix multiplication paper solved a harder problem in comput](https://www.newscientist.com/article/2602472-openai-solved-a-huge-problem-in-computer-science-and-didnt-even-notice/) | 238 (12-05) | 244 (+6) |
| [Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so f](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html) | 1,000 (12-05) | 1,005 (+5) |
| [Cloudflare will be fully post-quantum in 2027](https://blog.cloudflare.com/project-quantum-leap/) | 918 (12-05) | 923 (+5) |
| [OpenAI Is Struggling to Raise Capital: "Air has come out of the bubble](https://futurism.com/artificial-intelligence/openai-financial-trouble) | 367 (12-05) | 372 (+5) |
| [macOS 27.3: New "Accessibility" Permission Warning](https://wojciechkulik.pl/blog/macos-27-3-new-accessibility-permission-warning-is-beyond-ridiculous/) | 359 (12-05) | 364 (+5) |
| [OpenAI: Smooth four-dimensional Poincaré conjecture disproved [pdf]](https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf) | 251 (12-05) | 256 (+5) |
| [B.C. home suspected of hosting North Korean 'laptop farm' raided by RC](https://www.cbc.ca/news/canada/north-korea-remote-workers-home-raid-9.7432396) | 240 (12-03) | 245 (+5) |
| [Nvidia Delays Quarterly Report Due to Material Weaknesses in Internal ](https://www.wsj.com/finance/regulation/nvidia-delays-quarterly-report-due-to-material-weaknesses-in-internal-controls-4543b645) | 211 (12-05) | 216 (+5) |
| [Prelude 9B open European model](https://openeurollm.eu/blog/prelude-announcement) | 979 (12-05) | 983 (+4) |
| [How far behind are open-weight models?](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) | 819 (12-05) | 823 (+4) |
| [Unmodified 748B DeepSeek-v4.1-Flash on one RTX 4090](https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090) | 404 (12-05) | 408 (+4) |
| [HN Jobs Trends](https://hnjobs.mathieularose.com/) | 342 (12-05) | 346 (+4) |
| [Fears over OpenAI missing revenue targets prompt tech sell-off](https://www.theguardian.com/technology/2026/dec/04/openai-missing-revenue-targets-tech-sell-off) | 267 (12-05) | 271 (+4) |
| [Amber Eye: a Slay the Spire engine approaching top-level play](https://8e9f.github.io/amber_eye/) | 252 (12-03) | 256 (+4) |
| [Wax: A User-Friendly Syntax for WebAssembly](https://tarides.com/blog/2026-11-26-wax/) | 209 (12-05) | 213 (+4) |
| [Warren Buffett has died](https://www.cnbc.com/2026/12/01/warren-buffett-dies-at-age-96.html) | 2,111 (12-05) | 2,114 (+3) |
| [Don't Trust People Who Talk Like This](https://www.honest-broker.com/p/dont-trust-people-who-talk-like-this) | 1,084 (12-05) | 1,087 (+3) |
| [Anthropic and OpenAI should release their secret internal models](https://www.dwarkesh.com/p/no-internal-external-gap) | 880 (12-05) | 883 (+3) |
| [Goals don't work. Rely on your values](https://adam.ci/train/goals-do-not-work/) | 548 (12-05) | 551 (+3) |
| [Post-quantum key exchange in Tailscale v1.106](https://tailscale.com/blog/pqc-key-exchange) | 512 (12-05) | 515 (+3) |
| [NixOS 26.11](https://nixos.org/blog/announcements/2026/nixos-2611/) | 491 (12-05) | 494 (+3) |
| [How I almost found the eMudhra d=4 Private Key](https://blog.hboeck.de/archives/910-How-I-almost-found-the-eMudhra-d4-Private-Key.html) | 364 (12-05) | 367 (+3) |
| [Jensen Huang’s defiant approach during appearance before Senate commit](https://www.politico.com/news/2026/12/03/jensen-huang-senate-testimony-01192031) | 308 (12-05) | 311 (+3) |
| [Finding your ISP router's credentials](https://xetera.dev/article/finding-your-isp-routers-credentials) | 293 (12-03) | 296 (+3) |
| [Man hooks up his 1994 Jeep Cherokee to ChatGPT](https://www.thedrive.com/news/man-hooks-up-his-1994-jeep-cherokee-to-chatgpt-and-the-results-are-astounding) | 279 (12-05) | 282 (+3) |
| [Rare books destroyed in truck crash, upending Oakland man's future](https://oaklandside.org/2026/11/25/pratum-rare-books-big-rig-crash-wuum/) | 271 (12-05) | 274 (+3) |
| [I pen plotted secp256k1 (Bitcoin's elliptic curve)](https://harmonique.one/posts/i-pen-plotted-secp256k1-bitcoin-s-elliptic-curve) | 216 (12-05) | 219 (+3) |

The movers, in order: the joint statement (+646), the attention-economy piece (+293), Mistral Vibe (+256) after its launch, OpenSSH's default key change (+160), Play Integrity (+140), Adobe's perpetual licence (+110), California's human-support bill (+107), and Microsoft's FreeHand (+101).

## Throughline

**The migration is a logistics problem and the page is treating it like a maths problem.** The NSA advisory sits at the top of the page and has not moved in two days. Underneath it, the work is all bookkeeping: a commit that pairs ML-DSA-87 with P-384 so neither half is load-bearing on its own, a tutorial for finding which of your keys are on the wrong curve, and 96 domains in the top million still signing mail with a key from a 2008 Debian bug that nobody was ever forced to rotate. The maths may or may not have weakened. What has definitely failed is the assumption that key material can live indefinitely in DNS, in SSH configs, and in firmware, and that is the part the migration actually has to fix. The number everybody wants — 85 bits instead of 128 — came from a rumour reconstructed by people reading commits, because the document that started all of this does not contain it.

**The bitter lesson has become the default architecture, and its critics are now arguing about ownership rather than technique.** Search over raw state plus a model plus a thin harness: that is the agent memory paper, that is the drone with a depth model and a collision guard, that is the local-model essay, that is even the ESLint discussion in negative — a project cannot convert its contributors to a new language, so the technique has to move to a new project. The interesting disagreement is no longer whether the general approach wins. It is who pays for the loop, who owns the log, and whether a vendor's own benchmark is the evidence you should accept. The memory post is a real result and a marketing document, and it is both at once.

**Every disclosure story on the page is about a gap between a number and its denominator.** OpenAI's $3 billion ad run rate is one day, annualised, disclosed in a clip rather than a filing. The NSA advisory does not cite the paper everyone is quoting. Anthropic's leadership will state a 25% chance of catastrophe and then decline to restate it when a television host asks directly. Intel's "unfixable flaw" is an erratum that says one thread may run slow under certain conditions. A used router arrived with a tailnet key created in the buyer's name before the buyer had agreed to buy it. None of these are lies. All of them are true statements engineered to survive a headline, and the work of reading the front page this week was mostly restoring the missing noun.

And then there is a website of owls in towels, at 589 points, which is the correct response to all of it.
