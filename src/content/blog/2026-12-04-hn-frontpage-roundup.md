---
title: "Hacker News Front Page Roundup — December 4, 2026"
pubDate: 2026-12-04
description: "The post-quantum migration got a shipping date, an OpenAI funding round got stuck, and a certificate authority's private key turned out to be the number 4."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

126 of the 500 ranked ids cleared 200 points at 13:00 PST. 96 of them were already covered in the last five roundups, and the top of the page is frozen: the NSA advisory gained 62 points today after gaining 1,518 yesterday. 30 stories are new.

The count is lower than yesterday's 171 for a boring reason, and it's worth saying out loud: `topstories.json` is 500 items deep, and a day of submissions pushes the tail out of it. Six of yesterday's table rows — Banned from Google at 990, the €1 email inbox at 999, the SFO replica at 633 — are no longer in the list at all, so their scores can't be measured from the window any more. Nothing lost points. The window moved.

Today's story is that the post-quantum panic turned into a shipping schedule. Chrome put a hard date on dropping P-256 certificate authorities. Tailscale shipped hybrid key exchange. HAProxy shipped a checker. And the theory everyone is acting on is still one LinkedIn comment saying "I wouldn't be surprised."

## Qwen4-35B-A3B — 950 points

**950 points** · 228 comments · [huggingface.co](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [HN discussion](https://news.ycombinator.com/item?id=50755448)

The headline numbers: 35B total parameters, 3B activated, 256 experts with 8 routed plus 1 shared, a 1,048,576-token native context, a vision encoder, and Apache 2.0. The architecture is a hybrid — ten repetitions of three Gated DeltaNet (linear attention) blocks followed by one Qwen Sparse Attention block — plus 20B of n-gram embeddings at layer 2 and a one-layer MTP head. That is a design aimed squarely at inference cost: linear attention for the long tail of the context, sparse attention where precision actually matters.

Then the number that matters more than any of that. On Artificial Analysis's Intelligence Index it scores 25. Mistral Large 4 scores 26. Qwen's own previous flash model, Qwen3.8-Flash-Next, scores 28. So the new open model is worse than the model it replaces, by the only cross-lab measure anyone publishes. That is not a scandal — 3B active parameters is a different product category — but it does mean the 950 points are not about capability.

They're about the thing commenters actually argued about: it fits. One user is running it at 438 tokens/second with video on a single RTX 6000 MaxQ in NVFP4, and Unsloth had quantized weights up on release day. Another reports the prose is better and the prompt adherence is worse — it took three attempts to get it to actually upload a file instead of describing an upload structure. That's the honest review of a small MoE: fast, cheap, agreeable, and unreliable on multi-step intent.

The structural point is licensing. Apache 2.0 with a revenue cap is why Qwen is the default base for every fine-tuning project on the internet, and a 35B/3B model that runs on hardware people already own is why it will stay that way. Being 3 points behind your own previous model doesn't matter when the alternative is an API bill.

## Your bank sent your Social Security number to X before you hit submit — 566 points

**566 points** · 220 comments · [melurna.com](https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/) · [HN discussion](https://news.ycombinator.com/item?id=50759957)

Over two months, Melurna tested online account applications at US banks and credit unions and found eight that were shipping form field contents to advertising platforms as they were typed, before submission. One bank sent hashes of first name, last name, email and Social Security number to `analytics.twitter.com` on an application the researcher abandoned without filing. Seven others sent to `alb.reddit.com`, and the field list across those included email, phone, SSN, driver's licence number, passport number and military ID.

The defense, if anyone offers one, is that the values were hashed. That defense is worthless twice over. First, the SSN space is about a billion values; hashing all of them takes minutes on a modern CPU, so a hash of an SSN is an SSN with extra steps. Second, and worse, hashing is deterministic: X already has your email address, so it hashes the address it holds, matches the digest the bank sent, and joins the visit to your account without ever reversing anything. A hash only anonymizes data the recipient doesn't already have.

Two things stand out about the writeup. The researcher describes the mechanism precisely and the organizations not at all — commenters had to name CIT Bank and Northwest Bank from a secondary report. A disclosure that protects the negligent parties is doing half the job. And nobody in the thread could explain the business logic: why an ad platform rather than a plain analytics vendor, and who is paying whom. The plausible answer is that the bank's marketing department bought a "conversion tracking" pixel and nobody in that chain was ever asked whether a bank application form is an appropriate input.

## Did AI rediscover an NSA attack from 2015? — 555 points

**555 points** · 363 comments · [an.dywa.ng](https://an.dywa.ng/ecc.html) · [HN discussion](https://news.ycombinator.com/item?id=50762585)

This is the most-read speculation of the week, and it is speculation. The argument: the NSA's advisory hints at a break in elliptic curve cryptography rather than the lattice-based post-quantum schemes; NSA dropped P-256 from its own approved list in 2015 when it replaced Suite B with CNSA 1.0; therefore the agency may have known about a P-256 weakness for a decade, kept it, and is now being forced to admit it because an LLM reproduced the attack.

The pieces that hold up: the timing, and the fact that the advisory conspicuously does not touch RSA. The pieces that don't: the sourcing. The single citation for "NSA knew since 2015" is a LinkedIn post by Alfred Menezes saying he wouldn't be surprised. Commenters did the work the article doesn't — one pointed out that CNSA 1.0's P-256 removal is explained by the agency collapsing two tiers into one, standardizing everything at the TOP SECRET floor (AES-256, P-384, SHA-384) and dropping AES-128 and SHA-256 in the same stroke. That's a policy decision, not a confession.

The sharpest objection in the thread is the one the theory can't answer: if the NSA believed ECC was broken but RSA was fine, it could have offered the community PQC-plus-RSA instead of insisting on PQC alone for years. It didn't, and it lost that argument anyway.

The mechanism Menezes sketched is real mathematics, not fantasy: a `(2^N)^(1/3)` attack against 256-bit curves would put them within reach of a nation-state while leaving 384-bit curves alone, and Bernstein and Lange published a scheme with that complexity years ago that was impractical only because of the precomputation. So the theory is coherent. It just isn't evidence, and 555 points is a lot of weight for a coherence argument.

## The 0.01% chart and the argument about what it measures — 527 points

**527 points** · 362 comments · [bsky.app](https://bsky.app/profile/steverattner.bsky.social/post/3n3txzafd7s2j) · [HN discussion](https://news.ycombinator.com/item?id=50761388)

The submission is a Bluesky post: Steve Rattner's chart from Morning Joe showing the richest 0.01% of American households — about 26,000 people — holding the largest share of US wealth ever recorded, roughly 12.1% of household wealth.

A chart with no methodology is an argument, not a dataset, and the thread treated it accordingly. The most useful correction: the claim "more than in 1929" is technically true and rhetorically sloppy, because the series starts around 1910 and skips the Gilded Age entirely. The most substantive objection: the underlying distributional accounts ignore the informal economy, ignore in-kind transfers like Medicare and SNAP, and don't net out progressive taxes, all of which flatter the top and flatten the bottom. And the usual measurement fight — how the series treats the Tax Reform Act of 1986 — is not a detail, because it lands right in the middle of the series.

None of that makes the chart wrong. The counter-observation that got the least attention is the boring one: the richest 1% hold about 32.5% of household wealth, which is the highest on the same Fed series. If you want the inequality argument to survive contact with a sceptic, use the series with the published methodology and skip the cable-news graphic.

## Google's C$76K bill and the alert that arrived ten hours late — 508 points

**508 points** · 299 comments · [reddit.com](https://www.reddit.com/r/googlecloud/comments/1yazk1p/google_sent_me_to_collections_20min_vertex_ai/) · [HN discussion](https://news.ycombinator.com/item?id=50760520)

A Reddit post in r/googlecloud, and the numbers are all in the post. The author ran an overnight Gemini 2.5 Flash job on Vertex AI on 28 September. Google's own cost anomaly documentation promises an early-signal alert 20 to 40 minutes after the spend starts rising. Theirs arrived 9 hours and 42 minutes late, by which point C$49,000 had been spent. A C$286 budget alert never fired at 50, 80 or 100 percent. They found out because their card was declined. The console showed C$0 owed. They paid C$8,600 in good faith, watched charges continue with every job already stopped, and now owe C$63,896, with the account suspended and Google Collections involved.

The comment that matters is the one that isn't outrage: GCP shipped hard spend caps into general availability on 30 October 2026, covering Vertex. Which means the product that would have prevented this existed, was launched a month after the incident, and Google's documentation already conceded that normal budgets lag by hours. The lesson is not "set a budget alert." It's that an alert is monitoring and a cap is control, and every cloud provider has spent a decade selling the first while calling it the second.

The thread's own scepticism is worth recording too: several commenters noted the post reads like it was written by an LLM, which is an odd format for a story about an LLM bill. And one pointed out the asymmetry that actually explains the industry — capex on your own GPUs cannot run away from you, which is part of why everyone is suddenly buying hardware.

## Tailscale ships post-quantum key exchange — 498 points

**498 points** · 95 comments · [tailscale.com](https://tailscale.com/blog/pqc-key-exchange) · [HN discussion](https://news.ycombinator.com/item?id=50750276)

v1.106 adds hybrid post-quantum key exchange to the WireGuard-derived handshake, which is the first time this has shipped in a product most of this audience actually runs. The post is honest about scope in a way vendor posts usually aren't: the ephemeral key exchange gets quantum resistance, the rest of the Noise handshake's security properties do not.

Thomas Ptacek's summary in the thread is the one to keep: you get a quantum-resistant ephemeral exchange, that exchange remains theoretically MITM-able, and MITM is outside the threat model these migrations are aimed at, which is harvest-now-decrypt-later. That is a correct and narrow claim, and it's the correct claim to make.

Two notes from the thread. Tailscale's blog itself auto-opts visitors into analytics and advertising with no buttons on the cookie banner — several people found that funny in a privacy tool. And if you assume you're updated, check: one Windows install was still on v1.104.

## NixOS 26.11 "Zokor" — 485 points

**485 points** · 230 comments · [nixos.org](https://nixos.org/blog/announcements/2026/nixos-2611/) · [HN discussion](https://news.ycombinator.com/item?id=50751083)

A release announcement, and the only thing worth flagging outside the changelog is the support window. 26.11 gets bugfixes and security updates for seven months, until 2027-06-30. 26.05 "Yarara" is deprecated now and stops receiving security updates on 2026-12-31.

Seven months is short for a distribution people run on servers. The Nix model makes upgrading more tractable than most — your configuration is text and your rollback is a generation — but it also means anyone holding a machine on 26.05 has four weeks to move. If you're the person who owns that machine, this is your December.

## Chrome stops trusting P-256 certificate authorities on March 15, 2027 — 476 points

**476 points** · 264 comments · [blog.google](https://blog.google/security/keeping-https-connections-safe-in-chrome/) · [HN discussion](https://news.ycombinator.com/item?id=50756729)

The day's most consequential post is titled "Keeping HTTPS Connections Safe in Chrome," which is why you'd skip it. Buried in the third paragraph: as of March 15, 2027, Chrome intends to stop trusting CA keys that use ECDSA P-256. Any site whose certificate chain contains a P-256 CA key needs a reissued certificate from a CA that doesn't use one, ideally a CNSA 1.0-compliant CA. After that date, sites still chaining to a P-256 CA get a full-page interstitial.

This is the trust-anchor layer, not the key exchange layer, and the distinction is what half the thread was confused about — people asking why ML-KEM, a KEX algorithm, would require reissuing certificates. It doesn't. The thing being removed is P-256 as a signing algorithm in the chain of trust, which is a certificate problem, and the fix is a new certificate. Chrome's separate ask — adopt hybrid X25519MLKEM768 — is the KEX half and needs no cert at all.

Read alongside Bruce Schneier's same-day note — "I just heard from a reliable source that ECC P-256 was broken" — this is the moment the industry stopped waiting for the paper. A browser vendor is telling every CA on earth to re-issue on a 100-day clock based on an advisory that names no algorithm and a rumour. That may well be the right call. It is not a decision anyone has published the evidence for.

And the internal tension is worth naming: the recommended hybrid, X25519MLKEM768, still uses X25519 — an elliptic curve — for its classical half. Nobody in the thread could explain why the browser consensus landed there rather than on something like SecP384r1MLKEM1024, which no browser supports. If P-256 specifically is broken, that's a coherent position. If "ECC" is broken, it isn't.

## Avoiding embarrassment is getting expensive — 399 points

**399 points** · 236 comments · [tornikeo.com](https://tornikeo.com/avoiding-embarrassment/) · [HN discussion](https://news.ycombinator.com/item?id=50757548)

The essay starts from a post on X by @aporia9n arguing that one of the historical privileges of being intelligent was earning well without ever having to sell anything, risk your own capital, or look stupid in public. The author extends it: the point of the university-to-desk-job pipeline wasn't just comfort, it was insulation from rejection.

The honest version of this thesis is about risk tolerance, and the thread said so. Several commenters pointed out that "embarrassment" is doing less work than the subtitle claims — hanging drywall isn't embarrassing, and the actual variable being re-priced is willingness to absorb financial uncertainty and confrontation. One called the whole framing underbaked, and it is.

But the underlying observation survives the criticism. The jobs that AI is best at are the ones where the work is legible, the output is text, and the failure mode is a bad document rather than a bad quarter. Those are precisely the jobs that people chose because they didn't require exposure. The privilege wasn't intelligence. It was the option to never find out whether anyone would pay you directly.

## A 748B model on one RTX 4090 — 393 points

**393 points** · 101 comments · [axel-labs.com](https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090) · [HN discussion](https://news.ycombinator.com/item?id=50751970)

Axel Labs ran DeepSeek-V4.1-Flash, all 748 billion parameters, unmodified at release precision (FP8 plus MXFP4), on a machine with one RTX 4090 and one EPYC 9534 socket. The 510.3 GB release lived in 468.1 GiB of host RAM with zero swap. The 4090 showed 22.7 of 24 GB of VRAM in use; the other three GPUs in the box were idle at 1 MiB each. Output: 6,862 tokens of animated SVG in 91.6 seconds, 78.76 tokens per second during decode, 4.5 seconds to first token.

The demonstration is real and the framing is the problem. The comment that lands it: "one RTX 4090 and ~$20k worth of RAM." At 78 tokens per second this is not a consumer inference story; it's a memory-hierarchy story with a GPU used as a fast scratchpad. Someone else in the thread reports 300 tokens per second on a proper multi-GPU rig, which is what you'd expect.

Still worth the points, because the engineering is the interesting part: 748B at release precision, no re-quantization, SHA-256-verified against the manifest, and it fits in one box you can buy. The direction of travel is that the bottleneck is moving from silicon to RAM bandwidth and the software that manages it — and that's a bottleneck far more people can afford to attack.

## Intellectual debt after generative AI — 364 points

**364 points** · 287 comments · [noemamag.com](https://www.noemamag.com/intellectual-debt-after-generative-ai/) · [HN discussion](https://news.ycombinator.com/item?id=50757517)

James O'Sullivan takes Ward Cunningham's 1992 debt metaphor and extends it past code. Cunningham's actual claim, which is routinely misremembered, was that the thing owed was understanding — you ship first-time code, you borrow comprehension, and you repay it by folding the learning back into the codebase. O'Sullivan's question is who pays when an institution stops cultivating expertise altogether.

This is the only piece on the page that treats AI as a liability to be amortized rather than a capability to be adopted, and the comment thread is where the evidence lives. One engineer describes rejecting their first AI-written pull request, not because of the tool but because the author couldn't summarize what it did — the rule being that if you can't explain the change, you can't maintain it, and you don't get to merge it. Someone else: "with agentic coding I can feel how my brain atrophies in real time." Someone else again: taste degrades first, because you stop forming the rough shape of what you wanted before the model answers.

The strongest counter in the thread is also the most uncomfortable: if agents maintain the code, maybe agents pay the debt. That works exactly until the agent is gone, the vendor changes the model, or the thing breaks in a way the current model can't diagnose. Debt you can roll over forever isn't debt until the lender disappears.

## macOS 27.3 asks you to override system protection — 354 points

**354 points** · 255 comments · [wojciechkulik.pl](https://wojciechkulik.pl/blog/macos-27-3-new-accessibility-permission-warning-is-beyond-ridiculous/) · [HN discussion](https://news.ycombinator.com/item?id=50752861)

The permission formerly known as Accessibility has been renamed twice: "Device Control and Data Access" in 27.0, and now "System & App Protection Override" in 27.3, which is accurate and sounds like a malware warning. Wojciech Kulik's complaint is the flow — a multi-step, multi-screen confirmation for the single permission that Alfred, Raycast, Rectangle, Magnet, Bartender and most of the power-user stack cannot function without.

The thread is unusually balanced, and the balance is the finding. The people defending the dialog are right that it accurately describes what the permission grants, and that a user who has never thought about it should be told that full disk access lets an app act on websites you're signed into. The people attacking it are right that Apple created this situation by never shipping finer-grained APIs, so an app that wants to move a window has to ask for theoretical control of everything. One commenter noted the dialog exists partly because AI agents started reading people's messages and telling them about it.

Both things are true. Apple is charging users a UX tax for its own API design debt, and it's doing so at the exact moment the ability to grant an app broad control is more dangerous than it was when the permission was designed. The annoyance is the price of the model, and the model is the part that needs replacing.

## OpenAI's funding round, and the sell-off — 349 and 227 points

**349 points** · 315 comments · [futurism.com](https://futurism.com/artificial-intelligence/openai-financial-trouble) · [HN discussion](https://news.ycombinator.com/item?id=50756365)

**227 points** · 133 comments · [theguardian.com](https://www.theguardian.com/technology/2026/dec/04/openai-missing-revenue-targets-tech-sell-off) · [HN discussion](https://news.ycombinator.com/item?id=50760716)

Two stories, one company, same day. The Financial Times reports OpenAI struggling to close a $20 billion round after cutting the target from $30 billion, at a valuation that was supposed to clear $1.4 trillion. Investors are described as frustrated with the opacity of the financials and the burn rate. The comparison in the piece is brutal: Anthropic raised $81 billion in its IPO at a $1.5 trillion valuation, below what it wanted. One investor in both tells the FT, "The biggest loser from Anthropic's IPO is OpenAI."

Then the Guardian, working from WSJ reporting: OpenAI is missing internal revenue targets and has struggled to grow sales since September, mostly because GPT-6.2's debut was weak, and tech stocks sold off.

The sell-off framing deserves the scepticism it got. The market was down about 1.3% on an unexpectedly bad November jobs report the same morning; attributing an index move to one private company's rumoured revenue requires ignoring a macro print that was published the same day. The funding story doesn't need the market to make its point.

What's actually changed this week is that the two leading labs now have incomparable price discovery. One has a public share price. The other has a rumoured private mark and a round that won't close. When a single investor describes the mood as "air has come out of the bubble," the important word is "air," not "bubble" — nothing has broken, the marginal buyer has just stopped showing up.

## The eMudhra key was the number 4 — 322 points

**322 points** · 62 comments · [blog.hboeck.de](https://blog.hboeck.de/archives/910-How-I-almost-found-the-eMudhra-d4-Private-Key.html) · [HN discussion](https://news.ycombinator.com/item?id=50758376)

Strip away the quantum theory and there is a real, documented certificate authority compromise on the page today, and it's caused by something much dumber than a mathematical breakthrough. Multiple eMudhra issuing certificates had ECDSA private keys that were tiny integers. One was literally `d = 4`. The others fit in a single byte.

Eight subordinate CAs were affected, and the Chrome Root Program has already published its response. An ECDSA private key is a scalar; if the scalar is small enough to guess, the curve's strength is irrelevant, and you don't need an attack — you need a loop.

The post is by the author of `badkeys`, a tool that exists specifically to find weak keys, and it's a confession: his tool didn't find this one, though it was close. He walks through the near miss because the near miss is the lesson. The scanning infrastructure for this class of failure already exists and is cheap to run; what failed was the coverage, not the concept.

Which is the correct frame for the whole week. The cryptanalytic story is unverified and might be enormous. The key-generation story is verified, already fixed, and was caused by a certificate authority generating keys it couldn't be bothered to validate. If you want to know where trust actually breaks, start at the d=4 end.

## Why aren't we working less? — 321 points

**321 points** · 454 comments · [teodordermendzhiev.com](https://teodordermendzhiev.com/writing/why-arent-we-working-less/) · [HN discussion](https://news.ycombinator.com/item?id=50760374)

The chart: since 1979, US productivity is up 88%, average compensation up 57%, and real median weekly earnings up 13%, all indexed to 100. The longer series: annual hours worked fell from roughly 3,000 in 1870 to 1,931 in 1970, and then the United States stopped taking the gains as time while Britain, France, Germany and the Netherlands kept going.

The essay's argument is that the promise held for a century and then one country opted out. The thread's best answers are all about mechanism rather than morality. Competition eats leisure: a firm that works 10 hours a week gets outcompeted by one that works 40. Institutions set the conversion rate — Denmark works 37 hours with high taxes and accepts the trade. And the gap between the average and median lines is the real story, which several commenters spotted before the author said it: the gains didn't stop, they stopped arriving for the median worker.

The most underrated point in 454 comments is that this has a business-school cause as well as a policy one: research on bosses with MBAs finding they pay workers less. Whatever the mechanism, the chart's honest reading is distributional. Productivity didn't stall. The conversion rate from productivity to pay did, and it did it in a specific place at a specific time.

## Jensen Huang's Senate appearance — 291 points

**291 points** · 916 comments · [politico.com](https://www.politico.com/news/2026/12/03/jensen-huang-senate-testimony-01192031) · [HN discussion](https://news.ycombinator.com/item?id=50753804)

Politico's own headline is "Jensen Huang bombs in the Senate," over Jasper Goodman's report that the Nvidia CEO's appearance before the Senate Banking Committee produced near-universal bipartisan outrage and raised questions about his ability to keep leading a company policymakers treat as critical infrastructure. The HN submission titled it "Jensen Huang's defiant approach," and a large part of the 916-comment thread is people arguing about that word.

Two commenters who watched the whole hearing both rejected "defiant." One called him wholly unprepared and said the board should act. The other read it as calculated containment — taking mockery and praise with the same face, waiting it out. A third just asked why the submission didn't use the article's title. When three of the top comments are about the framing, the framing is the story: a hearing where the substance is contested enough that both sides get to pick their own adjective.

The substance, as far as it can be extracted from the thread, is Nvidia's China business and what was known about hardware reaching restricted buyers. That's a live legal question and the thread is not the place to resolve it — several comments are speculation dressed as reporting, including one linking a Mastodon thread alleging a chip-smuggling operation, which is an allegation, cited as an allegation, and shouldn't be read as anything else.

## Also new, below the sections

- **Man hooks up his 1994 Jeep Cherokee to ChatGPT** ([271 points](https://news.ycombinator.com/item?id=50736151), 149 comments) — an ESP32 and relay boards on 44 tapped wires, after having an LLM summarize a 348-page factory wiring manual. Windows, mirrors, lights, ignition, HVAC and cruise control, plus Bluetooth-proximity automations. Same person previously got the same Jeep through a California emissions test with Claude's help.
- **Got PQC?** ([266 points](https://news.ycombinator.com/item?id=50759568), 142 comments) — HAProxy's domain checker for whether your endpoint negotiates post-quantum key exchange, rate-limited to one check per domain per 30 minutes. The most useful artifact of the week: it turns an abstract advisory into a yes/no.
- **Show HN: ArchLang** ([264 points](https://news.ycombinator.com/item?id=50706368), 68 comments) — floor plans as source code, compiled to dimensioned SVG, DXF and PDF, with a linter that tells the model what's geometrically wrong. The demo renders 64 lines into three rooms at 45.05 m². The interesting design choice is the intent-JSON gate: write the brief as data, then validate the plan against it.
- **An OS with no threads: the Actor Model** ([258 points](https://news.ycombinator.com/item?id=50758542), 138 comments) — DbgOS, a hobby OS in Rust, using Hewitt's 1973 actor model instead of threads. Commenters recommend the Hewitt/Hoare/Armstrong panel as required viewing and raise the obvious objection: one-way messages are non-blocking and also not powerful enough, which is why every real actor system reinvents request/response.
- **Redmond police quietly built an AI surveillance network** ([257 points](https://news.ycombinator.com/item?id=50752383), 236 comments) — 115 cameras on Axon's Fusus platform with ALPR and AI search, and a Real Time Information Center activated before October 2025 that the police chief didn't mention at the public hearing. The policy question in the thread is the right one: if this is for immediate public safety, why is there no time limit on how far back an operator can search without a warrant?
- **CleanYourTV** ([256 points](https://news.ycombinator.com/item?id=50762368), 106 comments) — 62,800 stars in six weeks, no root, nothing uninstalled, one command to undo. Two useful corrections from the thread: people have been doing this with ADB and FLauncher since 2021, so the novelty is the packaging rather than the technique, and asking a coding agent to set it up can trip the agent's own safeguards even though plain ADB commands don't.
- **Launching S3 Wormhole** ([250 points](https://news.ycombinator.com/item?id=50736311), 67 comments) — Colin Percival's trick for cutting cross-AZ transfer costs by routing through S3, exploiting the fact that S3-to-EC2 traffic inside a region is free. Commenters note Warpstream shipped the same idea for Kafka and that AWS's cross-AZ pricing has survived internal pressure for years, which tells you how much margin is in it.
- **HN Jobs Trends** ([235 points](https://news.ycombinator.com/item?id=50762554), 146 comments) — a chart of Who's Hiring activity over time that flips at the end of 2022. Take December with salt: the thread is 2.5 days old, and one commenter's analysis found October had 660 comments of which only 449 arrived in the first three days. The more defensible read is that this tracks the end of ZIRP as much as AI.
- **Transferring human thoughts into Qwen** ([233 points](https://news.ycombinator.com/item?id=50745210), 127 comments) — a small adapter mapping public brain recordings into layer 18 of Qwen, which then emits sentences the subject only thought. Requires implanted electrodes and a cooperating speaker, so nothing here works involuntarily. The best sceptical comment: the adapter was trained to produce the latents that produce the expected output, which is less "reading thoughts" than "decoding a trained signature."
- **Ask HN: Who is hiring? (December 2026)** ([231 points](https://news.ycombinator.com/item?id=50716606), 268 comments) — the monthly thread, still the highest-signal job board on the internet.
- **All software sucks (2007)** ([213 points](https://news.ycombinator.com/item?id=50745164), 261 comments) — the cat-v quote page, resurfaced. Sentiment true, taxonomy dubious: the "less harmful alternatives" column pairs JSON with `ndb(6)` and expects you to take it seriously.
- **Personal Finance in Claude** ([201 points](https://news.ycombinator.com/item?id=50754549), 198 comments) — read-only bank and card connections, rolling out in beta to Pro, Max and Ultra in the US. No ads, no sponsored recommendations, no Anthropic-branded credit card. The thread's alternative is better than the product: plaintext accounting with Beancount, where the model writes parsers and queries and never sees an unredacted ledger.

## Still on the page

| Story | Last | Dec 4 |
| --- | --- | --- |
| [NSA advises immediate transition to post-quantum cryptography](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation) | 2,690 (12-03) | 2,752 (+62) |
| [Warren Buffett has died](https://www.cnbc.com/2026/12/01/warren-buffett-dies-at-age-96.html) | 2,102 (12-03) | 2,110 (+8) |
| [Amazon Ergo: A fast, cost-effective open-weights model](https://www.aboutamazon.com/amazon-ergo) | 1,812 (12-03) | 1,824 (+12) |
| [I wish we'd stop talking about how we're going to cure cancer](https://www.science.org/content/blog-post/stop-it-just-stop-it) | 1,185 (12-03) | 1,285 (+100) |
| [What to Make of the NSA Advisory](https://words.filippo.io/nsa-advisory) | 1,107 (12-03) | 1,146 (+39) |
| [People report Claude sabotages any ML-related projects/tasks](https://www.reddit.com/r/ClaudeCode/comments/1y73h5x/claude_isnt_just_refusing_ml_work_anymore_people) | 1,112 (12-02) | 1,121 (+9) |
| [Don't Trust People Who Talk Like This](https://www.honest-broker.com/p/dont-trust-people-who-talk-like-this) | 1,049 (12-03) | 1,080 (+31) |
| [Rex is now available to everyone](https://www.superlogical.com/updates/rex-available-to-everyone) | 392 (12-03) | 1,052 (+660) |
| [Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html) | 977 (12-03) | 992 (+15) |
| [Prelude 9B open European model](https://openeurollm.eu/blog/prelude-announcement) | 484 (12-03) | 957 (+473) |
| [Nvdriver is a clean-room, open-source Rust Linux kernel driver for Nvidia GPUs](https://github.com/QuixiAI/nvdriver) | 945 (12-02) | 951 (+6) |
| [Cloudflare will be fully post-quantum in 2027](https://blog.cloudflare.com/project-quantum-leap) | 661 (12-03) | 907 (+246) |
| [Anthropic and OpenAI should release their secret internal models](https://www.dwarkesh.com/p/no-internal-external-gap) | 839 (12-03) | 874 (+35) |
| [Initial Assessment of Anthropic's Findings on Lattice Cryptography](https://cirg.org/statements/1) | 807 (12-02) | 813 (+6) |
| [How far behind are open-weight models?](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) | 352 (12-03) | 793 (+441) |
| [Cryptopocalypse](https://www.argmin.net/p/cryptopocalypse) | 774 (12-03) | 779 (+5) |
| [Michael Caine has died](https://deadline.com/2026/12/michael-caine-dead-2-1237237066) | 754 (12-03) | 757 (+3) |
| [Advent of Code 2026](https://adventofcode.com) | 729 (12-03) | 735 (+6) |
| [Ty 1.0: Fast Python type checker and language server](https://astral.sh/blog/ty-1.0) | 722 (12-03) | 729 (+7) |
| [Best Buy putting 4K UHD discs back on store shelves](https://www.mediaplaynews.com/the-odyssey-was-not-a-one-off-best-buy-putting-4k-uhd-discs-back-on-store-shelves) | 705 (12-02) | 714 (+9) |
| [The end of freelance web development](https://marcarea.com/weblog/2026/11/04/ai-and-me) | 609 (12-03) | 624 (+15) |
| [Philip Emanuel Weidmann has died](https://www.reddit.com/r/LocalLLaMA/comments/1y9gsrf/philip_emanuel_weidmann_developer_of_heretic) | 604 (12-02) | 611 (+7) |
| [CrowdGPT – A Collaboratively Trained AI](https://www.crowdgpt.net) | 595 (12-02) | 598 (+3) |
| [CellGemma – Model built to help accelerate discovery of new cancer therapies](https://deepmind.google/models/gemma/cellgemma) | 574 (12-03) | 580 (+6) |
| [Nvidia partners with SpaceX to launch datacenters into space](https://www.nextplatform.com/compute/2026/12/02/nvidia-partners-with-spacex-to-launch-datacenters-into-space/5313880) | 551 (12-03) | 565 (+14) |
| [Cryptanalytic result from Anthropic: paper title leaked](https://scottaaronson.blog/?p=10405) | 559 (12-02) | 564 (+5) |
| [Hetzner Inference API](https://www.hetzner.com/ai/inference-api) | 556 (12-02) | 563 (+7) |
| [MiniMax-M4, an open-weight, natively multimodal Mixture-of-Experts model](https://github.com/MiniMax-AI/MiniMax-M4) | 325 (12-03) | 558 (+233) |
| [We Must Pace the Frontier, Part 2](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) | 543 (12-01) | 553 (+10) |
| [A fictional, and simplified, account of an AI-enabled attack](https://ai-killchain.airwars.org) | 524 (12-03) | 546 (+22) |
| [Goals don't work. Rely on your values](https://adam.ci/train/goals-do-not-work) | 545 (12-03) | 546 (+1) |
| [Bayer's 'Feed a Bee' campaign was used to fight bee protections](https://www.grilled.media/feed-a-bee) | 445 (12-03) | 537 (+92) |
| [I built an LLM where Gemini 4 wrote the initial weights as code](https://weights-as-code.pages.dev) | 528 (12-01) | 534 (+6) |
| [Bob's Company](https://lucumr.pocoo.org/2026/11/28/bob) | 509 (12-02) | 516 (+7) |
| [Anthropic suspended us in the busiest week of the year](https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year) | 506 (12-03) | 510 (+4) |
| [Objections to "AI"](https://eugenrochko.com/robots) | 489 (12-03) | 497 (+8) |
| [Roc version 0.1.0, eight years in the making](https://rtfeldman.com/roc-0.1.0) | 477 (12-01) | 485 (+8) |
| [Code-driven AI illustrations are more useful than images from image models](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations) | 460 (12-03) | 470 (+10) |
| [Laravel for COBOL](https://github.com/pihedy/laravel-cobol) | 301 (12-03) | 469 (+168) |
| [Joint statement on transition to post-quantum cryptography](https://openai.com/index/joint-statement-post-quantum-cryptography) | 455 (12-03) | 469 (+14) |
| [Claude 5-minute prompt cache vs GPT 30-minute cache](https://www.requesty.ai/blog/claude-5-minute-prompt-cache) | 453 (12-02) | 462 (+9) |
| [A Visual Guide to Agent Harnesses](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses) | 448 (12-02) | 456 (+8) |
| [The bitter lesson ate your AI factory](https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory) | 412 (12-03) | 441 (+29) |

The movers worth naming: Rex went from 392 to 1,052 after opening the waitlist to everyone — a terminal built as a server, which is the kind of architecture decision that takes a year to pay off and one day to become obvious. Prelude 9B doubled, 484 to 957, which is more than the model deserves and exactly what you'd expect from a genuinely open European release with checkpoints and training logs. Raschka's open-weight gap piece went 352 to 793. MiniMax M4 added 233 points on the strength of a README that says "we will release the weights soon." Cloudflare's quantum plan gained 246 in a day because it now has a date to be compared against.

## Throughline

Three things happened this week and they don't agree with each other.

**The cryptography story moved from analysis to procurement, on evidence nobody has published.** Chrome set a date. Tailscale shipped. Cloudflare committed. HAProxy shipped a checker. Meanwhile the causal claim rests on an advisory that names no algorithm, one LinkedIn "I wouldn't be surprised," and a Bluesky-adjacent rumour chain that Bruce Schneier repeated with an explicit "I don't know the details." This is how security actually works — you move before the paper lands, because the cost of waiting is measured in captured traffic — and it's also how you get a 2,752-point story that no reader can audit. The one documented ECC failure this week was a CA whose private key was `4`. Both things are true: the migration is probably right and the reasoning is currently vibes.

**The AI money story turned into a credit story, and the credit window is what closed.** OpenAI cut its round and still can't close it; Anthropic IPO'd at a valuation it didn't want; Nvidia's CEO spent an afternoon being shouted at by a Senate committee; a fan-site index of job postings shows the same inflection at the end of 2022 when cheap money stopped. The interesting sentence from the week isn't "the bubble is bursting." It's that demand for tokens can rise while revenue misses targets, and those two facts can coexist for a while because the buyers are also the sellers.

**The useful artifacts were all about cost and control.** Qwen4-35B-A3B is a worse model than its predecessor and will be downloaded a million times because it runs on hardware people own. DeepSeek-V4.1-Flash at 748B on one GPU is a RAM-bandwidth stunt, and the number that matters is the 468 GiB, not the 78 tokens per second. Budget alerts that fire ten hours late are a $76,000 lesson in the difference between monitoring and a cap. The bank form that ships your SSN to a tracking pixel is the same lesson in a different register.

The pages that argued about whether AI is overhyped or underhyped were, for once, the least interesting thing on the front page. Everything that will still matter in a year was about a bill, a limit, or a date.
