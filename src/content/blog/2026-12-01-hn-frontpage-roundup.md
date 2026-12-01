---
title: "Hacker News Front Page Roundup — December 1, 2026"
pubDate: 2026-12-01
description: "The cryptography review group publishes its verdict and the attack turns out to be 'galactic', Best Buy puts 4K discs back on shelves, and a support-AI startup gets suspended in its busiest week for running its own test suite."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

158 stories cleared 200 points in a full scan of all 500 ranked ids at 13:00 PST. 123 of them were already on yesterday's page — the top four gained 1, 4, 3 and 3 points in a day, which is what a frozen front page looks like. 35 are new.

The lead is the one everybody was waiting for: the Cryptography Incident Review Group published the assessment it promised on Sunday, and the verdict is a word you don't usually see in a press release — *galactic*. The rest of the page is the same argument from a dozen directions. A support-AI startup got its production model switched off in the busiest week of the year because its regression tests looked like distillation. Amazon shipped an open-weights coding model. Netflix claims it can reconstruct 16-bit scene-referred HDR from clipped 8-bit video. And the man who built Heretic wrote a farewell note that nobody recognised as one until it was too late.

## The review group's verdict: the attack is real and it is galactic — 793 points

**793 points** · 435 comments · [cirg.org](https://cirg.org/statements/1/) · [HN discussion](https://news.ycombinator.com/item?id=50707834)

The statement is short, technical and — after a week of hash commitments and Twitter archaeology — almost anticlimactic. Anthropic shared the results privately with the group on November 16. The headline result is a **quantum, quasi-polynomial-time** algorithm against certain module-lattice problems, including some versions of Ring- and Module-LWE, the assumption under ML-KEM and ML-DSA.

Then the part that matters. Applied to the actual NIST standards, CIRG says the attack "requires vastly more computation than the best previously known attacks," and the earlier attacks were already far out of reach. The scale of the new attack, in their words, is **galactic**. A footnote puts a number on it: even 2^1000 quantum operations would be far below the cost of breaking ML-KEM-512 or ML-DSA-44, "even under assumptions favorable to the attacker." They also note Anthropic found no improvement in classical attacks on anything mainstream, and no improvement on unstructured lattices — in fact the report strengthens the case for those.

The subtle part is the asymptotic claim, and CIRG's third footnote quietly guts it for the standards as deployed. The speedup is n^poly(k)·log n for rank-k module lattices over power-of-two cyclotomic rings, which is n^O(log n) at fixed rank k. But ML-KEM and ML-DSA raise their security levels by increasing the *rank* while holding n=256 fixed. So the algorithm improves with a parameter the standards don't scale. Read that footnote twice before you tell anyone that Kyber is "broken in the limit." What actually broke is an assumption that the fastest quantum attack on structured lattices was exponential in n. It is now quasi-polynomial in n. That is a real result about a real assumption and it changes nothing about a 2026 key exchange.

The recommendations are the tell that nobody in the room thinks this is urgent: keep migrating to PQC, pick the highest security level your application can stand, use hybrids across different mathematical foundations, design for agility, standardise *more* diverse schemes, and — aimed at the labs — publish what you tried, what resisted, and how much compute you burned. That last one is the only genuinely new policy ask in the whole episode, and it is a good one.

A second submission of the leaked-title tweet is [here](https://news.ycombinator.com/item?id=50701252) at **555 points** · 768 comments, the paper repository is [here](https://github.com/anthropics/formal-math) at **311 points** · 162 comments, and Cloudflare's read is [here](https://blog.cloudflare.com/pq-is-still-safe/) at **221 points** · 39 comments — 73% of human traffic to Cloudflare is already post-quantum encrypted, and their summary of the hardware requirement is the bluntest: billions of logical qubits for a straightforward implementation, against thousands today. Elliptic curves and RSA fall first.

The governance question stands, though. When the group launched on Sunday it was 21 people with a placeholder homepage, and its membership was the speaker list of the closed-door workshop it was reviewing. Now the same people have graded the result. The verdict reads as careful and technically honest — the word "galactic" is not what a captured reviewer writes — but "we reviewed our own conference" is still how this will be remembered.

## Best Buy puts 4K discs back on the shelf — 673 points

**673 points** · 549 comments · [mediaplaynews.com](https://www.mediaplaynews.com/the-odyssey-was-not-a-one-off-best-buy-putting-4k-uhd-discs-back-on-store-shelves/) · [HN discussion](https://news.ycombinator.com/item?id=50707866)

Three years after pulling movie discs, Best Buy is selling 4K Ultra HD Blu-rays again. CEO Jason Bonfig said it on the November 24 earnings call: "Growing collector interest in physical media led us to launch new immersive music shops in 14 stores this month and bring in 4K UHD new release movies back to most of our stores." It started with Christopher Nolan's *The Odyssey*, released on disc November 17 and displayed on a small cardboard stand near the front of the store. About 15 titles are now marked "Sold by Best Buy" rather than routed through the third-party marketplace the chain opened in August 2025.

Fifteen titles is not a category comeback and nobody should pretend otherwise. Commodity DVDs are still gone from the floor; what's back is the collectible tier — higher price, small print run, enthusiast buyer. The vinyl analogy in the article is the correct one, and it carries the usual caveat: a niche can be healthy and still be a rounding error next to what the format used to be.

The thread is better than the article. One commenter describes a streamed 4K *Matrix Reloaded* highway chase dissolving into compression mush at exactly the moment the trucks collide. Another is working on DMCA exemptions for 4K playback on PCs, because Intel turned off SGX and broke the DRM chain for hardware people already own. The honest summary is that physical media is a workaround for ownership rights, not a superior technology. Discs win because the bits aren't rented, and that is a legal distinction wearing a technical costume.

## CrowdGPT wants to train a model on your idle GPU — 576 points

**576 points** · 232 comments · [crowdgpt.net](https://www.crowdgpt.net/) · [HN discussion](https://news.ycombinator.com/item?id=50705136)

The pitch: a $0, datacenterless, 100% open model trained on hardware people already own. A desktop app or headless client for CUDA, ROCm, MPS, XPU and CPU, streaming 10MB data chunks from a public Hugging Face dataset, uploading only the model update, with the server checking size, NaNs and norm bounds before peers cross-validate. The client is one auditable Python file. Weights go on Hugging Face. There is a leaderboard, a counter for active GPUs and a held-out loss plot, all of which render as dashes in a no-JS fetch.

The "more ecological" claim is the first thing to fall over, and the thread takes it apart in the top comment. A GPU in a gaming PC burns the same watts as a GPU in a rack; what a datacenter buys you is utilisation, cooling efficiency and — the real point — memory. Distributed training across consumer cards is bandwidth-starved, and without model parallelism you are stuck training a small model badly. A commenter puts the honest version: the project is worthwhile, but drop the environmental pitch or nobody technical will take the rest seriously.

What's left is a genuinely interesting coordination problem. There is something like two gigawatts of RTX-class silicon sitting idle, and the research on low-communication training over the open internet is only now becoming real. The thread's second-best observation is also its most deflating: this is exactly the project a superintelligence would build to guarantee its own survival. Fine. The first question anyone should ask is who runs it, and the site doesn't say.

## Philipp Emanuel Weidmann, 1985–2026 — 569 points

**569 points** · 245 comments · [reddit.com](https://www.reddit.com/r/LocalLLaMA/comments/1y9gsrf/philip_emanuel_weidmann_developer_of_heretic/) · [HN discussion](https://news.ycombinator.com/item?id=50704546)

The developer of Heretic is dead at 41. The Farewell issue he opened on November 28 in his own repository — now archived, read-only — reads, in hindsight, as what it was.

> "As AI continues to spread through your lives, you will find that controlling the models you use gradually transforms from an issue of Free Speech into an issue of Free Thought. AI will be the lens through which you see the world, not just a tool for getting things done. The fight for the ability to shape that lens yourself is nothing less than the fight for the humanity in you. Farewell, my friends. In times like these, one should be proud to be labeled a heretic."

He said explicitly that he would not name a successor and that contributors should organise themselves. HN commenters who read that issue over the weekend as a project retirement notice are now describing it as a suicide note, and a news report from Bhopal, where he was living, describes the death of a 41-year-old German IT professional. Weidmann was a member here, under the handle `p-e-w`, and before Heretic he wrote Argos, a GNOME Shell reimplementation of BitBar.

Heretic mattered. It made abliteration — removing refusal behaviour from a model by computing the difference-in-means direction between harmful and harmless prompts and subtracting it from the weights — a one-command operation instead of a research project. That technique is now the default mental model for what "uncensored" means in open weights, and the argument he made about it was always the same: you own the machine, so you should own the lens. Two of the highest-scoring posts of the last three days are his code and his death. If you are the person in the thread who is quietly doing the arithmetic on your own situation: 988 in the US, Samaritans on 116 123 in the UK, and it is worth one phone call before you decide.

## Hetzner now sells inference — 501 points

**501 points** · 168 comments · [hetzner.com](https://www.hetzner.com/ai/inference-api/) · [HN discussion](https://news.ycombinator.com/item?id=50712416)

The German hoster launched an OpenAI-compatible inference API with an Anthropic-compatible endpoint, EU-only hosting, zero data retention, ISO 27001, and — the detail that matters — published cached and uncached input prices side by side. Kolibri 1 is €0.07 per million input tokens and €0.28 output, with cached input at €0.018. GLM 5.3 is €0.63 in, €2.52 out, €0.158 cached. GLM 5.3 Flash is €0.10 / €0.40 / €0.025. BGE M3 embeddings are €0.01 per million tokens with free caching. All prices ex-VAT.

Cheapness isn't the interesting part. The interesting part is that a commodity hoster with an existing billing relationship, existing European datacenters and a reputation for not being an American lab can now be the inference vendor for a company that cannot send prompts to OpenRouter's mixed-quality reseller market. The thread's first comment is exactly that: OpenRouter has providers of "less than clean reputation," and this is a no-brainer for EU companies. The one model people want and don't get is DeepSeek 4.1.

Two sceptical notes, both from the thread. Hetzner is not the cheapest European option — someone benchmarks Entrim at lower prices with a wider catalogue. And a long-time customer says they're migrating off Hetzner after multi-day S3 outages with vague support and conflicting deadlines. Sovereign inference on top of object storage that disappears for three days is a specific kind of sovereignty.

## Bob's Company — 474 points

**474 points** · 273 comments · [lucumr.pocoo.org](https://lucumr.pocoo.org/2026/11/28/bob/) · [HN discussion](https://news.ycombinator.com/item?id=50712373)

Armin Ronacher wrote a short story about a small software business. Bob is 21 in 1999, sells a niche tool to car people, ends up with 16 engineers, never pays especially well, never fires anyone. Then he discovers Claude and Codex, looks at revenue per employee, and fires all but three of his best engineers so they can review the PRs his agent generates over the weekend. He feels like he's building again for the first time since the mid-2000s.

The knife is in the second-to-last paragraph. Bob's moat was never the code — it was that the niche was too small for anyone else to bother with, and that you needed domain knowledge and access to the right cars to enter it. The models now know most of that. The tools Bob uses to replace his engineers also make it possible for someone else to replace Bob, and the three engineers left know it, which is why their motivation is low and why they might leave.

The comment thread argues about whether Bob made a mistake, which misses the point. Bob might end up leaner, or alone with no customers. What the story actually says is that the moat was tacit knowledge, and tacit knowledge was the one thing the industry priced at zero and then automated. There are a lot of Bobs. Some of them are reading this thread and recognising their own P&L.

## A visual guide to agent harnesses — 431 points

**431 points** · 70 comments · [newsletter.maartengrootendorst.com](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses) · [HN discussion](https://news.ycombinator.com/item?id=50702171)

Maarten Grootendorst pinned four harnesses — Pi, OpenCode, Hermes and OpenClaw — at specific commits and took them apart in 30-odd diagrams, building up from TinyAgent, the teaching harness from his book. The framing is the cleanest one-line definition of the current stack: the model is stateless, and the harness is everything around it that builds prompts, executes tools, stores sessions and enforces guardrails.

The useful part is that the same model in four harnesses produces four different agents. Pi is minimal and lets the agent edit the harness itself. OpenCode splits into a shared server and multiple clients. Hermes loops skills back into memory. OpenClaw carries 30-plus chat channels. Those aren't cosmetic differences — they change what the model can do and how much context it burns getting there.

The caveat is in the comments, and it's the right one: this is a snapshot of fast-moving code, and harness behaviour is version-specific in ways that no architecture diagram survives. Read it as a map of design decisions, not as documentation. Also, per one commenter, it reads like a human wrote it, which in December 2026 is apparently a compliment worth recording.

## Anthropic suspended them in the busiest week of the year — 388 points

**388 points** · 286 comments · [weli.dev](https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year/) · [HN discussion](https://news.ycombinator.com/item?id=50716345)

A small startup building AI support agents for online stores had its production model cut off this afternoon with one line of error text: `model: "claude-opus-5-5" is suspended for this organization`. No email beforehand. No explanation after. They spend roughly $500K a year with Anthropic.

A week earlier, their inference provider's trust and safety team had flagged traffic that "appeared inconsistent with Anthropic's Usage Policy" — in plain words, suspected distillation — and given them 24 hours to explain. What got flagged was their regression test suite: a fixed set of scripted support conversations run repeatedly against both the current and changed version of their agent before any ship, with a model grading the answers. That is what competent teams do. From the outside, a burst of near-identical prompts looks exactly like someone harvesting outputs to train a model, which is the problem: the detection heuristic cannot distinguish an eval suite from an attack, and there is no mechanism in the policy for "this is me testing my own product."

They replied within two hours with the keys, the prompts, an offer of code and logs and a call with anyone who wanted convincing, and asked what they should do so this traffic stops getting flagged — an allowlisted key, request metadata, anything. They got no reply, then a silent suspension a week later. They fail over to OpenAI.

This is the vendor-concentration story in miniature, and the thread knows it. The dismissal is "you should have multi-provider failover," which they did. The real lesson is that a suspension is a business-continuity event with no appeal path, no SLA and no human on the other end, and that the bigger your dependency the less likely you are to get the email. Also worth noting: $1,200 a day for "where is my order" traffic is a lot of money to spend before you discover that string matching solves most of it.

## Nineteen fake "Meta Ads Manager" apps, two in Apple's top ad slot — 387 points

**387 points** · 161 comments · [husseinsaleh.com](https://husseinsaleh.com/2026/12/01/fake-meta-ads-manager-apps-pass-app-store-review-apple-ads/) · [HN discussion](https://news.ycombinator.com/item?id=50714812)

Hussein Saleh searched the App Store for "ads manager" on November 30. The first result, marked *Ad*, was not Meta's app. It was a two-week-old app with no ratings, a Meta-like icon and an individual developer account. Meta's actual Ads Manager came after it. The next day a different fake app held the same paid slot.

Nineteen of these shipped between November 18 and 30, from 19 different developer accounts. The mechanism is the same each time: a working decoy app — a quotes tool, a shop ledger, a gift-card dashboard — passes review, and a switch on the attacker's side turns it into "Meta Ads Manager" after approval. It then loads the real facebook.com login inside its own webview and reads the session cookies, which is why 2FA does nothing. The three apps he downloaded contain references to `c_user`, `xs` and `datr`. In 2025 a test account's ad account and business portfolio vanished within two to four hours.

The part that should end the argument about whether Apple can do better: he reported this exact scheme in July 2025, with samples, hashes, network captures and recordings, and Apple removed the apps one at a time and closed the report as out of scope. Apple tightened its hidden-features rule on October 16, 2026 — six weeks before this wave. And the review model is structurally unable to catch it, because review happens once and the attacker decides what the reviewer sees. Apple is not failing to police its store here. It is selling the ad slot to the attacker and taking a cut of the theft.

## Amazon ships its own open-weights coding model — 377 points

**377 points** · 179 comments · [aboutamazon.com](https://www.aboutamazon.com/amazon-ergo) · [HN discussion](https://news.ycombinator.com/item?id=50718402)

Ergo is an agentic reasoning model aimed at software engineering, released as open weights with a custom "Amazon Ergo Open-Weights License," and served on Bedrock at $1 per million input tokens, $0.03 cached input, $3 output, at over 400 output tokens per second on Trainium3. Amazon claims first among US open-weights models on all seven coding benchmarks it reports, and first or second among everything it compares against.

Read the tables before the summary. On DeepSWE, Ergo is second at 74.2 behind Kimi K3.1 Pro at 77.9, ahead of Opus 5.5 (71.3) and GPT-6 Astra (71.2). On AutomationBench-AA it's second at 70.0 behind Kimi again. On Terminal-Bench Science 0.1 it's fourth at 21.3, against 67.9 for GPT-6 Astra and 61.2 for Opus 5.5. So "first among US open-weights models" is doing a lot of work in that sentence, and the one benchmark furthest from Amazon's home turf is the one where Ergo is not close.

The genuinely interesting fact is in the comments: the architecture is boring. 8,192 hidden dimensions, 262k vocab, standard MoE, vanilla attention. Toyota Corolla. Which means the win is pre-training data, post-training RL, and the serving stack — Trainium3 at 400 tok/s, with a claimed 2,200 tok/s turbo mode. That's the version of AI progress that doesn't make headlines: the same architecture, better trained, much faster, a third of the price. "Open weights" under a bespoke licence is not open source, and the licence is where to look if you plan to build a business on it.

## Writing a paper is no longer a signal — 371 points

**371 points** · 294 comments · [lemire.me](https://lemire.me/blog/2026/11/30/writing-a-paper-is-no-longer-a-signal/) · [HN discussion](https://news.ycombinator.com/item?id=50706635)

Daniel Lemire edits a journal and published his weekly manuscript counts. Then the observation: writing a serious-looking paper — PDF, plots, tables, discussion — is now something his agents do while he works on something difficult. "I could easily produce a research article every other day. Or more." His conclusion is that the artefact has stopped being a signal of ability, that the prestige will follow, and that academics should go back to solving actual problems.

The comments are better evidence than the essay. A reviewer on two top CS program committees says typos and grammar mistakes have nearly vanished from submissions, and that a large number are now essentially incomprehensible — the terminology is used without being understood, so the argument doesn't hold together under reading. An industry reader makes the same complaint about design documents: anyone can generate a clean, data-backed design doc in an afternoon, and it falls apart when you ask a question about it.

The counter-argument from a PhD student is the one Lemire doesn't answer: if yesterday's masterpieces are a dime a dozen, the threshold moves and you produce *better* work. Maybe. The other observation in the thread is that writing is how people learn — "wrote the book on X" meant something because writing a book required the understanding. Remove the requirement and you don't get the understanding by another route, you just get fewer people who have it. That's the cost, and no institution has priced it yet.

## usb2shell: root from a USB plug — 360 points

**360 points** · 168 comments · [usb2shell.com](https://usb2shell.com/) · [HN discussion](https://news.ycombinator.com/item?id=50706614)

CVE-2026-98232 is a stack out-of-bounds bug in the Linux SCSI core, in `scsi_cdl_enable()`, reached during the automatic scan of a newly plugged-in USB storage device. A malicious device can read up to 64 bytes of kernel stack and overwrite one byte at an offset it chooses. Drivesec turned that into root command execution on a stock Debian 6.12.22 kernel over a real USB port with KASLR enabled, using a Cynthion device. The command runs when the device is unplugged.

The preconditions are real but narrower than "every Linux box is owned": Linux 6.5 or later without the fix, `usb-storage` or `uas` available, and brief physical access to a port. Fixed in 6.6.158, 6.12.112, 6.18.54, 7.2.8 and 7.3; patch is upstream commit `3d676e458fe0`. No mount, no login, no click — the bug fires before userspace sees a disk. Android kernels are affected but the write stays in bounds on the builds they tested, so it's a leak only.

The list of places where strangers can reach a USB port is the whole argument: car infotainment, EV chargers, POS terminals, kiosks, in-flight entertainment, industrial HMIs, smart-home hubs. The uncomfortable footnote is that Sashiko, the AI review tool, reported the bug on linux-scsi first. Drivesec found it independently and wrote the exploit — but the "AI found a kernel bug" era is now producing CVEs, not just blog posts.

## Cryptopocalypse, or: everybody calm down — 345 points

**345 points** · 189 comments · [argmin.net](https://www.argmin.net/p/cryptopocalypse) · [HN discussion](https://news.ycombinator.com/item?id=50716305)

Ben Recht's piece is a rant with a bibliography. Shor's algorithm is 32 years old and RSA is still in use, because quantum computers don't exist in any useful sense — no machine has factored anything larger than 15, and the cloud "quantum" offerings don't do useful work. He's not against the research; he's against AI labs, crypto peddlers and theoretical computer scientists manufacturing a panic over Thanksgiving.

He names the specific mechanism: Scott Aaronson's "HOLY SHIT" post about OpenAI theory papers included a line about cryptography, sourced to "multiple reliable sources," which then compounded across a week of tweets into "RSA is broken" and "stop SSHing." The actual published result, as CIRG's statement now confirms, is a quantum algorithm with a galactic cost against lattice assumptions, and the rumours were about the wrong primitive entirely.

Where I'd push back: "quantum computers don't exist" is true and beside the point. The result isn't about a machine anyone can build; it's about whether a security assumption holds asymptotically, and the answer changed. Both things are true at once — the panic was manufactured, and the footnote about n vs k is genuinely interesting. The failure mode Recht is describing isn't overreacting to cryptography. It's a research culture where a hash commitment and a group chat beat a preprint, and where "I'm virtually certain, from multiple reliable sources" is treated as data.

## OpenAI proposes limits on how smart superintelligence gets — 306 points

**306 points** · 465 comments · [openai.com](https://openai.com/index/people-must-remain-in-control-of-the-future/) · [HN discussion](https://news.ycombinator.com/item?id=50704063)

Sam Altman and Greg Brockman published two principles. First, there should be "evolving limits on how smart superintelligence becomes relative to people," because something vastly beyond our understanding may also be beyond our control. Second, progress past successive capability thresholds should require demonstrating sufficient safeguards, with shared standards so that cautious labs aren't competitively disadvantaged.

Then the sentence that gives the whole thing away: "We currently believe that perplexity — our closest approximation of model IQ — used alongside other evaluations offers the most promising basis for establishing shared standards based on capability thresholds." Perplexity is a language-modelling loss. It is not a measure of capability, it goes *down* as models get better on some distributions and says nothing about agentic competence, and using it as the trigger for an international safety regime is either a category error or an admission that no one has a real metric.

The context makes the timing obvious. Anthropic published "We Must Pace the Frontier, Part 2" two days earlier — that post is now at **543 points** · 1,150 comments, up 327 in a day, and got CNN coverage. Two labs publishing governance frameworks in the same week, both of which conveniently require the government to slow down the labs that are behind, is a lobbying posture. The comment thread's sharpest question: who exactly has been setting the pace for the last year, if not the two companies writing essays about pacing?

## Cloudflare is now a "neolab" — 285 points

**285 points** · 58 comments · [blog.cloudflare.com](https://blog.cloudflare.com/open-clairic/) · [HN discussion](https://news.ycombinator.com/item?id=50710269)

Clairic gets an update and a small sibling: Clairic-flash, a 9B extraction model. Both are open-weight on Hugging Face and served on Workers AI. The architecture change is specific — parallel slot autoregressive generation per field instead of a single forward pass, with special heads for estimates, forecasts, durations, calculated dates and arithmetic — and the typed API still returns confidence scores, character spans and probabilities with every request. Internal eval: 335/336 fields against 295/336 for the preview.

Extraction is the right niche to pick a fight in. It's narrow, it's verifiable, it's latency- and cost-sensitive, and the incumbents are general models being paid general-model prices to pull a date out of a PDF. A 9B model that does one thing and returns spans is a product, not a demo.

The comedy is the rebrand: "Cloudflare has become a neolab" and "we're excited to re-introduce ourselves as the Workers AI superintelligence team." A CDN with a 9B extraction model is not a frontier lab, and saying so out loud is cheaper than earning it. The models might be good anyway.

## C++ needs to catch up — 265 points

**265 points** · 277 comments · [vinniefalco.com](https://www.vinniefalco.com/p/c-needs-to-catch-up-and-fast) · [HN discussion](https://news.ycombinator.com/item?id=50712143)

Vinnie Falco is president of the C++ Alliance, employs GCC and Clang engineers, wrote Boost.Beast, co-created Boost.JSON and Boost.URL — and wrote his new project in Rust. Not for memory safety. For the calendar: 45 crates, 210,000 lines, 3,400 tests across three OS installers in fifty days, because the libraries he needed existed in Cargo and would have taken weeks of CMake surgery each in C++.

His argument is that the community is fighting the memory-safety war while losing the ecosystem war. Opening a socket in C++ still feels like 1998, and the MCP SDK documentation page is his Exhibit A: every other language has an official SDK and C++ has a community binding if it's lucky. None of that is fixed by a borrow checker.

The rebuttal writes itself and the thread writes it: 210,000 lines in fifty days is not a normal development pace, it's an agent-assisted pace, and the comparison isn't C++ versus Rust so much as one person with an LLM versus a team without one. Fair. But the underlying point survives — agents make library availability the binding constraint, because an agent will happily wire up six crates and will not happily port six C++ libraries. Languages are now judged by what an agent can pull off the shelf.

## AI is now smarter than me — 262 points

**262 points** · 272 comments · [geohot.github.io](https://geohot.github.io/blog/jekyll/update/2026/11/30/ai-is-smarter-than-me.html) · [HN discussion](https://news.ycombinator.com/item?id=50699176)

George Hotz says Astra 6.2 is the first model he's seen beat him at micro-level programming: it was the only model to pass all hidden tests on a first-week assignment, and its solution was a third the length of Kimi's, Opus's or GLM's. Gemini Neon outperforms him at GPU kernel writing — "the powerful kernel search I always imagined in tinygrad was just an LLM." And he had Fable 5.2 orchestrate a room full of Opuses to build a server, which came out better than what he'd have built with any reasonable time budget.

The interesting part is the self-correction. In the GPT-5.4 / Opus 4.8 era he thought the S-curves for this set of tricks were topping out, because the training data was mid by construction. He now thinks the RL environments were the bottleneck and will be fixed. "Compression is intelligence."

His safety position is more coherent than most: scared of recursive self-improvement and a singleton, less scared of cyberwar because the internet is 50 years old and nobody needs it to eat. If he could pause AI he would, but he thinks a pause centralises power in the hands of a few, and he'd rather take his chances with nature than with psychopaths. This is the same argument the labs are making in policy papers, from a person who has actually shipped the thing they're worried about.

## ty 1.0 — 261 points

**261 points** · 62 comments · [astral.sh](https://astral.sh/blog/ty-1.0) · [HN discussion](https://news.ycombinator.com/item?id=50717444)

Astral's Rust Python type checker hit 1.0 and is now the default and most widely deployed type checker at OpenAI, with a claimed median 24x speedup and 73% reduction in peak memory after migration. It's fastest on 16 of 18 ecosystem projects, 1.46x Pyrefly and 3.56x Zuban by geometric mean, and the fastest language server on 14 of 17. Adoption: 11.6% of repositories with a type checker use ty, 22.6% of repos created in the last year.

The honest read on the numbers: speed is table stakes when you're written in Rust, and being 1.46x faster than the other Rust tool is a much narrower claim than 24x over mypy. What's actually load-bearing is the incrementality — mean time to update diagnostics after an edit is where editors live or die, and ty wins there by 7.7x.

The substantive claim is the typing model: gradual and set-theoretic, positioned as the foundation for a *better* type checker rather than a faster one. On the conformance suite that's 14 false positives and 13 false negatives, which is the only number in the post that tells you where it still stands relative to Pyright on correctness. "Recommended for production" in a 1.0 announcement is the vendor talking. The migration claim from OpenAI is the evidence.

## Behringer closes its German development centre after 37 years — 261 points

**261 points** · 165 comments · [synthanatomy.com](https://synthanatomy.com/2026/11/behringer-shuts-down-its-german-development-center-after-37-years.html) · [HN discussion](https://news.ycombinator.com/item?id=50705876)

The Willich site, near Düsseldorf, is where Uli Behringer started the company in 1989. Employees say everyone there has received notice, effective at the earliest possible date, including the team that developed the Wing mixing console. Earlier in the year the TC Electronic and TC Helicon development sites in Denmark closed and moved to the UK, with the staff let go.

The pattern is not subtle: production moved to China in 1990, the company relocated to Hong Kong in 1997, built Music Tribe City in Zhongshan in 2018, and development in high-cost countries is now following. What's left in Europe is a brand and some marketing.

The timing is the part worth noticing. Over the past few months Behringer has been loudly announcing open-source projects and new products, which is exactly when you'd want to look like a company investing in engineering. The article's line is the correct one: remember who's behind the products, and today's news is about them. A synthesizer company that ships clones of other people's instruments at a third of the price has one obvious cost structure, and it isn't German engineers.

## Claude's 5-minute cache versus GPT's 30 — 259 points

**259 points** · 112 comments · [requesty.ai](https://www.requesty.ai/blog/claude-5-minute-prompt-cache) · [HN discussion](https://news.ycombinator.com/item?id=50717029)

Requesty measured 30 days of coding-agent traffic across Claude Code, OpenCode, Codex, Pi and Kilo (October 24 to November 22). 23.1% of the total Claude bill went to rebuilding prompt caches that expired while the developer was away. On GPT models over the same window, 9.3%. Both labs charge identical multipliers — 0.05x to read, 1.25x to write, reads refresh the timer — so the entire difference is the default TTL: five minutes for Claude, thirty for GPT.

The concrete case is worth internalising. An eight-minute break during a 210,000-token Opus 5.5 session turns a $0.04 cache read into a $1.05 cache write, and that happens on 81% of Opus 5.5 pauses in that window. Breaks longer than 30 minutes cost about the same on both families (both caches are gone), and breaks between 5 and 30 minutes cost Claude 15.2% of the bill against GPT's 0.8%. That's the entire finding, and it's a pricing artifact, not a capability difference.

The fix exists — a 1-hour TTL at 2.0x writes — and almost nobody uses it: OpenCode sent 0% of large Claude writes at 1 hour, Claude Code 2% to 10%. Which means the labs have set a default that costs their customers money and their customers haven't noticed. If you run agents, this is the cheapest 20% of your bill you will ever find.

## An 8B model that answers without seeing your question — 253 points

**253 points** · 95 comments · [bel.belfortlabs.com](https://bel.belfortlabs.com/) · [HN discussion](https://news.ycombinator.com/item?id=50707490)

Bel-0 runs Llama 3.1 8B entirely under fully homomorphic encryption at 1.7 tokens per second. Your question is encrypted on your device, the model computes on ciphertext, and only you can decrypt the answer. The demo is a browser chat client — the encryption runs in the page — with suggested prompts grouped by what you'd never send to a cloud: portfolios, lab results, incident details, process recipes.

Don't oversell what this is. 1.7 tokens per second means a short answer takes the better part of a minute, FHE constrains you to an 8B model from 2024, and the page itself says it's a research preview and not to submit real sensitive data. The threat model is also narrower than the marketing implies: it protects the query and the response from the operator, not the metadata, not your device, and not the fact that you asked something.

It's still the most interesting infrastructure demo on the page. Homomorphic inference being *possible* at interactive-ish latency on consumer hardware changes the argument about regulated data — if a hospital can run a model on ciphertext, "send it to a vendor's API" stops being the only option. At 1.7 tokens per second the honest framing is batch, not chat.

## Micromorts — 242 points

**242 points** · 133 comments · [hugo0.com](https://hugo0.com/micromorts) · [HN discussion](https://news.ycombinator.com/item?id=50715275)

One micromort is a one-in-a-million chance of dying. This page has 177 of them, with a dot for the best estimate and a bar for the 90% range, on a log-linear scale you can toggle. The methodology is the good part: micromorts = 10⁶ × deaths ÷ exposures, both from the same population and period, the source quoted verbatim per row, and the 90% range built from a Poisson interval on fatal events combined with a model-doubt factor *k* on the logit scale so it can't exceed certainty.

The yardstick is a day of being 30 in the US — 3.48 micromorts, from the 2024 life table — which means most of the entries read as "days of life" and the scale stays intuitive. Rows with mismatched denominators stay in the data and out of the comparisons.

The failure mode for this genre is false precision, and the page mostly avoids it by admitting where it doesn't know: a tourist's day on a Bali scooter and a soldier's day in Ukraine are flagged as low-confidence estimates with their assumptions listed. That's more intellectual honesty than most risk communication manages, and the fact that it's a personal side project rather than an institution tells you something about institutions.

## Netflix's GlowNet turns 8-bit SDR into scene-referred HDR — 222 points

**222 points** · 178 comments · [netflixtechblog.com](https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da) · [HN discussion](https://news.ycombinator.com/item?id=50704184)

GlowNet takes compressed, display-referred SDR media and reconstructs a 16-bit, wider-gamut, scene-referred representation suitable for an ACES pipeline — cleaning compression artifacts and upscaling to 4K in the same pass. Netflix says the first working version landed in late 2024, and that to their knowledge it was the first video model to produce production-grade scene-referred HDR.

The motivation is legitimate and underappreciated: an 8-bit graded image has no headroom. Highlights are clipped, shadows are compressed, and banding appears the moment a colourist touches it. Generative image and video models make this worse by emitting polished-looking 8-bit sRGB with nothing underneath. Netflix wants archival and stock footage to survive a second grade.

The word to argue with is "reconstruct." You cannot recover values that were clipped at capture; you can only generate plausible ones. That's a good trade for a documentary insert and a bad one for a colour-critical finish, and the post is honest enough to frame it as a bridge into a colour-managed workspace rather than a restoration. The line "make the underlying data more useful to artists" is doing the real work — this is a data-pipeline product that happens to look like a model.

## Squashfs, AI patches, and a very tired maintainer — 213 points

**213 points** · 179 comments · [lkml.iu.edu](https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html) · [HN discussion](https://news.ycombinator.com/item?id=50713966)

Phillip Lougher sent a 23-patch series titled "Squashfs: fix a lot of AI issues and AI style issues" — cleanup prompted by the flood of AI-generated bug reports. Andrew Morton, being Andrew Morton, fed the series to Claude Fable, which found a real one: patch 08/23 changes a `pr_debug` to reference `inode` where the surrounding function only has `dir`, so enabling dynamic debug on `fs/squashfs/namei.c` page-faults in `squashfs_lookup`. Morton queued a fix.

Lougher's reply is the most human thing on the front page today. He concedes the fuckup, defends the padding check as intentional since 2002 ("no Squashfs filesystem should be able to hide information by adding padding between metadata tables"), and then says what every maintainer is thinking: "the AI assisted ability to find fault in everything is exhausting. AI amplifies problems because it lacks context and insight."

Both of them are right, which is why the thread is 179 comments of people talking past each other. The patch set was cleanup presented as hardening, and the reviewer found a genuine regression in it, so the tool earned its keep. But a reviewer that can generate unlimited plausible objections at zero cost, with no way to distinguish the real one from the noise, is a denial-of-service attack on maintainer attention. The fix isn't to stop using the tool. It's to accept that triage is now the bottleneck, and that the person doing the triage is a volunteer.

## Also new, below the sections

- **Advent of Puzzles** ([362 points](https://adventofpuzzles.io/), 92 comments) — 25 interactive logic puzzles, one a day through Christmas. Day 1 is connect-the-dots and it's unlocked.
- **Goals don't work. Rely on your values** ([341 points](https://adam.ci/train/goals-do-not-work/), 139 comments) — the argument is that a goal implies replacing your current routine with a new one, which is the part nobody plans, so work backwards from what you want your days filled with instead.
- **Redheads and anesthesia** ([309 points](https://health.clevelandclinic.org/why-do-redheads-need-more-anesthesia), 183 comments) — a 2024 Cleveland Clinic piece, not news. The 2004 *Anesthesiology* finding was up to 20% more anesthetic for MC1R redheads; a 2012 paper found no association and a 2020 study suggested the pain sensitivity and the hair colour come from separate mutations. The article is honest that the research is inconsistent and leans on experience. Small effect size, thin literature, 2% of the population.
- **iOS on an iPod nano** ([209 points](https://github.com/nfzerox/iOSOniPodNano), 75 comments) — 31 grams, boots iPhone OS 1 through iOS 10 on the 7th-gen nano with GPU acceleration, multi-touch and audio. iPhone OS 3 is the recommended build; iOS 7–10 runs on 64MB of RAM and is for hobbyists.
- **AlexNot** ([201 points](https://ncase.me/alexnot-paper/AlexNot2026.pdf), 28 comments) — a pure-symbolic ARC-AGI solver, no learned weights, from Nicky Case.
- **DoorDash cut LLM search costs 98%** ([259 points](https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/), 209 comments) — the post itself 403s to every fetch method I tried, including a Safari user agent, so I'm not going to summarise numbers I couldn't read. The thread is 209 comments arguing about whether the baseline was a strawman.
- **Michael Caine has died** ([216 points](https://deadline.com/2026/12/michael-caine-dead-2-1237237066/), 109 comments) — 93, in London, 160 films, two Oscars. The *Alfie* and *Hannah and Her Sisters* clip reel in the comments is the best thing on this page.

## Still on the page

123 of today's 158 are stories yesterday's roundup already covered. The front page barely moved: the top story gained one point in a day, Ladybird gained four, Aaronson gained three. Here are the ones that actually moved, with yesterday's number as the baseline.

| Story | Nov 30 | Dec 1 |
| --- | --- | --- |
| [We Must Pace the Frontier, Part 2](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) | 216 | 543 (+327) |
| [Nvdriver is a clean-room, open-source Rust Linux kernel…](https://github.com/QuixiAI/nvdriver) | 679 | 919 (+240) |
| [A 5090 has more transistors than existed on the planet…](https://piyh.github.io/transistor-history-vs-flagship-devices/) | 207 | 389 (+182) |
| [Uncovering Hidden TCP Throttling in the Linux Kernel](https://www.cdn77.com/blog/debugging-nginx-linux-contribution) | 250 | 400 (+150) |
| [People report Claude sabotages any ML-related projects/…](https://www.reddit.com/r/ClaudeCode/comments/1y73h5x/claude_isnt_just_refusing_ml_work_anymore_people/) | 994 | 1,094 (+100) |
| [I built an LLM where Gemini 4 wrote the initial weights…](https://weights-as-code.pages.dev/) | 428 | 528 (+100) |
| [Roc version 0.1.0, eight years in the making](https://rtfeldman.com/roc-0.1.0) | 390 | 477 (+87) |
| [Georgia Waffle House cuts cooling energy use 40%](https://techxplore.com/news/2026-11-georgia-waffle-house-cooling-energy.html) | 203 | 292 (+89) |
| [Banned from Google?](https://bannedfromgoogle.com/) | 927 | 979 (+52) |
| [Sudoku's Hidden Rule](https://cyrusjavan.com/posts/solving-with-uniqueness/) | 438 | 478 (+40) |
| [Why I can't sell you a €1 email inbox](https://www.jannis.io/why-i-cant-sell-you-a-eur1-email-inbox/) | 950 | 989 (+39) |
| [Ask HN: Apple suspended my dev account 69 days ago…](https://news.ycombinator.com/item?id=50697631) | 670 | 698 (+28) |
| [Claude and I found a dwarf planet candidate](https://www.joshuawolk.com/writing/claude-and-i-found-a-dwarf-planet-candidate) | 512 | 529 (+17) |
| [Anthropic has made a major breakthrough in theoretical…](https://twitter.com/AndrewCurran_/status/2127127873802911864) | 629 | 645 (+16) |
| [If you want failover to work well, use it often](https://bencane.com/posts/2026-11-25-failover-often/) | 527 | 543 (+16) |
| [Ozempic indirectly boosts fertility…](https://health.clevelandclinic.org/ozempic-babies) | 389 | 404 (+15) |
| [Four federal cases trace $974M in Nvidia chips…](https://ailately.com/articles/chip-smuggling-route-to-china) | 320 | 335 (+15) |
| [Farewell](https://github.com/p-e-w/heretic/issues/601) | 1,159 | 1,173 (+14) |
| [Your family should have a shared two-factor auth code](https://shkspr.mobi/blog/2026/11/your-family-should-have-a-shared-two-factor-authentication-code/) | 405 | 419 (+14) |
| [Self-hosted software development factory](https://kudmitry.com/articles/self-hosted-software-development-factory/) | 314 | 327 (+13) |
| [Audible removes download option for purchased audiobooks](https://consumerrights.wiki/w/Audible_removes_download_option_for_purchased_audiobooks) | 1,515 | 1,527 (+12) |
| [Nvidia seeded pirated books, authors allege](https://torrentfreak.com/nvidia-seeded-pirated-books-and-shared-them-with-adobe-authors-allege/) | 362 | 374 (+12) |
| [Post-quantum encryption adoption](https://radar.cloudflare.com/post-quantum) | 417 | 428 (+11) |
| [Google Antigravity ACP consumes 4x quota](https://github.com/google-antigravity/antigravity-cli/issues/1890) | 655 | 664 (+9) |
| [Show HN: I made a tiny live replica of SFO](https://tinysfo.com/) | 615 | 623 (+8) |
| [AI made self-hosting fun again](https://janlukas.blog/posts/ai-self-hosting) | 1,168 | 1,175 (+7) |
| [The Math Behind Counter-Strike Surfing](https://healeycodes.com/the-math-behind-counter-strike-surfing) | 421 | 428 (+7) |
| [Silently degrading the model's capabilities is sabotage](https://twitter.com/TimSweeneyEpic/status/2126682647862862063) | 1,048 | 1,053 (+5) |
| [Unkernel: Real Linux kernel, compiled to WebAssembly](https://unkernel.dev) | 614 | 619 (+5) |
| [Gmail "Send as" ends January 2027](https://emailfa.st/blog/gmail-send-as-ending-cloudflare-email-routing) | 579 | 584 (+5) |
| [Ladybird is now in alpha](https://ladybird.org/posts/alpha/) | 2,480 | 2,484 (+4) |
| [Button Sounds](https://buttons.joshwcomeau.com/) | 909 | 913 (+4) |
| [Holy shit holy shit holy shit…](https://scottaaronson.blog/?p=10379) | 2,052 | 2,055 (+3) |
| [1Password Security Incident](https://1password.com/blog/update-on-nov-2026-security-incident) | 1,721 | 1,724 (+3) |
| [Does Task Framing Change How Claude Code Works?](https://xinyadu.github.io/blog/claude-code-sabotage.html) | 995 | 998 (+3) |

The rest of the field moved by one or two points or not at all — Nvidia's CEO reinstatement at 2,869 (+1), the matrix multiplication exponent at 1,076 (0), Knuth's moratorium at 623 (+2), the Kmart tapes at 525 (+4). A front page that barely moves for a day is not a slow news day. It's a page where the top 30 have already been read by everyone who was going to read them, and the ranking has nowhere left to go.

## Throughline

Three threads, and they're tighter than usual.

**The institutions have automated doors and the humans are outside.** Apple sold its top ad slot to a fake app it had already been warned about sixteen months earlier; Anthropic shut off a $500K/year customer with one line of error text and no reply to three emails; Behringer thanked 37 years of engineers by closing the building; a review group made of the workshop's own speakers graded the workshop's subject. Every one of these is a decision made by a process, not a person, and every one of them has no appeal. The comment thread on the Anthropic story is people saying "you should have had failover," which is the correct engineering answer and also an admission that the default state of B2B software in 2026 is that your vendor can end you on a Friday and nobody will pick up the phone.

**The panic was louder than the result, and the result was better than the panic.** A week of hash commitments, brute-forced titles and "stop SSHing" tweets resolved into a statement whose key adjective is *galactic* — an attack that costs more than 2^1000 quantum operations against parameter sets it doesn't even scale against. The interesting thing isn't that the internet overreacted; it's how the overreaction was produced. A commitment scheme, a group chat, and a blog post with "HOLY SHIT" in the title, all ahead of a preprint. Ben Recht is right to be annoyed and wrong to be dismissive, and both of those can be true because the actual finding — a quasi-polynomial quantum attack on structured lattices — is exactly the kind of result that should change a footnote in a standards document and nothing else.

**The artefact is no longer the evidence.** A paper doesn't prove you can think (Lemire). A design doc doesn't prove you can engineer. A 210,000-line Rust project in fifty days doesn't prove the language is better, it proves the agent wired up crates. An open-weights model with a custom licence isn't open. And a farewell note in a GitHub issue sat publicly readable for two days before anyone understood what it was, in a thread full of people who make their living reading text closely. That last one is the one to sit with. The tools got very good at producing the surface of competence this year, and the cost is that we can no longer tell the surface from the thing — including when a person is telling us, in the clearest prose they have, that they're leaving.
