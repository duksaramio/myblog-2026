---
title: "Hacker News Front Page Roundup — December 3, 2026"
pubDate: 2026-12-03
description: "The post-quantum migration became a procurement order, Derek Lowe tells an IPO roadshow to stop promising a cancer cure, and NVIDIA puts a datacenter in orbit."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

171 stories cleared 200 points in a full scan of all 500 ranked ids at 13:00 PST. 137 were already covered by the last four roundups, and the frozen top barely moved: NVIDIA's reinstated CEO gained 3, Ladybird gained 1, Buffett's obituary gained 49. 34 stories are new.

The one number that broke the pattern was the NSA's post-quantum advisory, which went 1,172 → 2,690 in 24 hours — not because the cryptography changed, but because eight of the largest companies on the internet signed their names to it yesterday. That is the day's actual story: a technical assessment that says nothing is broken got converted into a migration mandate, a vendor statement, and a protocol rewrite, all inside a week.

The other half of the page is a single argument in four incompatible versions about what AI is for: a lab CEO promising cancer is solved within a decade, a 30-year drug discovery blogger telling him to stop, a podcaster proposing that labs be forced to ship their models, and a freelancer shutting down the business he built over 17 years.

## Derek Lowe tells the IPO roadshow to stop — 1,185 points

**1,185 points** · 701 comments · [science.org](https://www.science.org/content/blog-post/stop-it-just-stop-it) · [HN discussion](https://news.ycombinator.com/item?id=50744748)

The piece is two minutes long and mostly links, which is itself the point: Derek Lowe has been making this argument since 2007 and can now cite himself. The trigger is Dario Amodei, in a video ahead of Anthropic's planned IPO, saying that "cancer, Alzheimer's, heart disease, mental illness — these will be relics of the past in, I think, less than a decade."

Lowe's receipts are the part worth keeping. In 2003 the head of the FDA wanted to "eliminate suffering and death" from cancer by 2015. In 2015 the head of the Fred Hutchinson Cancer Institute said it was "actually plausible that in ten years we will have cures and therapies for most, if not all, human cancers." In 2016 Microsoft was going to cure cancer in five to ten years. Demis Hassabis got the same treatment in 2025. Every one of those predictions had a funding cycle behind it, and every one of them expired quietly.

The quote to steal is the closing one: "Stop talking about how we're going to cure cancer and everything else in X number of years... and spend more time going out and doing it. I realize that's not as much fun, nor does it grab the headlines nor juice up an upcoming IPO." The thread's best contribution is the tuberculosis comparison at the top — we have had a cheap, effective TB cure for 70 years and 1.1 million people died of it last year, because the bottleneck is delivery, not discovery, and delivery is not a thing you can RLHF toward a verifiable outcome in a datacenter.

The counter-argument in the thread is weaker than it looks: that Lowe is just being a crank about timelines and that the current wave is different because models can search hypothesis space. Maybe. But the people making the ten-year promise are the same people who need the share price to hold through a roadshow, and the person disputing it has no financial interest in being wrong.

## The NSA advisory, read by someone who has to implement it — 1,107 points

**1,107 points** · 317 comments · [words.filippo.io](https://words.filippo.io/nsa-advisory/) · [HN discussion](https://news.ycombinator.com/item?id=50734452)

Filippo Valsorda read the seven-page advisory the way an operator would, and his conclusion is the one that matters: this is not a general "quantum computers are coming" document. It is a get-off-256-bit-elliptic-curves document. He points at one line — inventory everything "not approved in CNSA 2.0 or CNSA 1.0 (e.g., DSA, elliptic curves other than P-384 or P-521...)" — and notes that by exclusion this implicates P-256, X25519, Curve25519 and Ed25519, while RSA is not called out as broken at all.

His second read is that the same line tells you ML-DSA and ML-KEM are fine: the advisory's top-level message is "PQC," not "CNSA 2.0," which is relegated to a footnote, so there is no new concern about the lattices. Given that the panic started with a lattice paper, that inversion is the whole content of the advisory. He also flags the policy reversal nobody expected: the NSA now explicitly blesses the X25519MLKEM768 hybrid under RFC 10024, after years of telling people hybrids were unnecessary.

The thread does its job on the weakest parts. One commenter adds the deadline that Valsorda leaves out — starting in 2027 no new National Security Systems product may ship with a burned-in root of trust on a non-quantum-resistant primitive, and by end-2030 everything has to support PQC — which makes RSA-3072 a stopgap with an expiry date, not a refuge. Another commenter argues the analysis is too clever by half: the list of permitted classical algorithms has not changed since CNSSP-15 in 2016, the NSA has recommended P-384 since 2015, and nothing in the document says anything it hasn't been saying for a decade. Both can be true. The tell is that everyone downstream behaved as if it were new.

## Eight companies signed the statement — 455 points

**455 points** · 422 comments · [openai.com](https://openai.com/index/joint-statement-post-quantum-cryptography/) · [HN discussion](https://news.ycombinator.com/item?id=50740554)

Three sentences, no numbers: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle "strongly support the guidance" and are "working to support organizations and governments in implementing this change across the internet." That is the entire document.

Consider what it is. The people who will sell the migration — cloud capacity, certificates, HSMs, TLS termination, key management — have jointly endorsed a government instruction to migrate, six days after an AI lab dropped a paper that made the migration urgent. None of them disclosed what they know about the paper. None of them committed to a date. The signature list is the message: this is now an industry program with a budget, not a research result.

The thread's sharpest observation is that the eight signatories are also the eight largest holders of the ciphertext that "harvest now, decrypt later" applies to. A mandate to re-encrypt everything is a mandate to buy new infrastructure from the people who signed it.

## Cloudflare moves its own deadline to 2027 — 661 points

**661 points** · 368 comments · [blog.cloudflare.com](https://blog.cloudflare.com/project-quantum-leap/) · [HN discussion](https://news.ycombinator.com/item?id=50744609)

Cloudflare had committed to being fully post-quantum by 2029. It is now 2027, announced as Project Quantum Leap, and the post is unusually concrete about why: 73% of browser-generated connections to Cloudflare are already post-quantum encrypted, the remaining work is certificates and authentication, and the Merkle Tree Certificate work it has been standardizing is what makes the certificate side tractable at its scale.

Two things are worth separating. The engineering is real and predates the panic — post-quantum TLS available to all customers for free since 2023, a decade of blog posts, an actual open-source implementation. The acceleration is not: it cites "yesterday's joint statement" and AI-accelerated research as the reason to bring the date forward by two years. A company that spent ten years being early gets to look prescient either way, which is precisely why you should discount the framing and keep the facts: 73% today, certificates next, 2027 for the whole stack.

## WireGuard v2, and the pre-shared key escape hatch — 977 points

**977 points** · 223 comments · [lists.zx2c4.com](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html) · [HN discussion](https://news.ycombinator.com/item?id=50736464)

The most useful post of the day, and it is four paragraphs on a mailing list. The WireGuard maintainer points out that WireGuard has a 256-bit pre-shared key option, and if you can pre-share that key offline, the protocol's security reduces to breaking a 256-bit ChaCha20 key — "which isn't going to happen" — rather than any asymmetric primitive. If you can't, you can run one or more PQ key exchanges through an established tunnel and stuff the result into the PSK slot.

Then the admission: he has started work on WireGuard v2, because "ECC was really in an ergonomic sweet spot, which we'll have to move on from," and designing something equally elegant on current PQ primitives is "challenging (though hopefully not impossible)." He also names what "PQ" has quietly come to mean in this discourse: "primitives that are not yet broken by AI."

That sentence is the most honest line published all week, including in the advisory itself. Every PQ algorithm in the standards is a bet that the lattice problems hold. The paper that started this does not say they don't.

## OpenSSH has been ready since 2022 — 271 points

**271 points** · 31 comments · [openssh.org](https://www.openssh.org/pq.html) · [HN discussion](https://news.ycombinator.com/item?id=50734745)

The OpenSSH project's post-quantum page is a reminder that the key-exchange half of this problem was solved years ago and shipped by default: sntrup761x25519 from 9.0 in April 2022, mlkem768x25519-sha256 added in 9.9 and made the default in 10.0 in April 2025. From 10.1 every connection that doesn't negotiate a PQ scheme prints a warning about store-now-decrypt-later.

What's missing is authentication, which is the half that is genuinely hard — and the thread has the concrete blocker: `ssh-mldsa44-ed25519` keys work in current OpenSSH but GitHub does not accept the key type yet. So the operator path is: update the server, update the client, generate the new key, and then discover that every service you push to doesn't take it. That is what an honest migration looks like, and it is happening on a schedule that the advisory just shortened.

## Anthropic's own paper says the attack is galactic — 313 points

**313 points** · 163 comments · [github.com](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf) · [HN discussion](https://news.ycombinator.com/item?id=50707904)

The paper everyone has been reacting to is finally on the front page under its own name, and the abstract is more careful than the coverage was. It gives quasi-polynomial-time quantum algorithms for several lattice problems, including, "for module lattices of polylogarithmic rank over power-of-two cyclotomic rings," approximations of SVP, SIVP and CVP, random search Module-LWE with short secret and error "for suitable moduli of polynomial size," and a density attack on NTRU.

Then the sentence nobody quoted: "The algorithms are galactic: the bounds on their running times are asymptotic, and the algorithms are not practical for the parameter sets of ML-KEM and ML-DSA."

Read the qualifiers. Polylogarithmic module rank is not the rank ML-KEM ships with. Asymptotic bounds are not a cost estimate. "Not practical for the parameter sets" is the authors telling you what the last week of commentary assumed away. The result is genuinely interesting — it attacks the structure ML-KEM is built on, not just a generic lattice — and it is also, by the authors' own description, nowhere near a break. Both of those facts fit in one sentence, and almost nobody wrote that sentence.

## Dwarkesh proposes a waiting period that requires shipping — 839 points

**839 points** · 547 comments · [dwarkesh.com](https://www.dwarkesh.com/p/no-internal-external-gap) · [HN discussion](https://news.ycombinator.com/item?id=50735572)

Amodei's pacing essay proposed a 60-to-90-day waiting period before a lab could use a new model to train its successor. Dwarkesh Patel's amendment: during that window the model must be publicly deployed, and no model may be used to build its successor until it has been out for at least 90 days.

The argument is tight. If your alignment and monitoring are too shaky to let the public touch a model, they are far too shaky to let it run an intelligence explosion inside your datacenter — his line is that this is like deciding the pit bull is too dangerous for the park so you leave it home alone with the baby. The failures you have to solve for public deployment are a subset of the failures you have to solve before trusting the model to build the next one, and the second failure mode is strictly worse because the successor can do everything the current model can plus more.

The comments are better than the usual faction fight. One pulls the sentence that should worry people: labs should be thought of as "RSI companies that happen to be serving users on the way," and there will come a time when serving users is no longer necessary. Another points out the incentive math — API gross margins reportedly 80-90% mean the lab buys its own models at cost — so "deploy or don't" is a policy fight over who gets to hold the only copies. A third notes that the release process is schlep plus liability, which is exactly why it will never happen voluntarily.

## NVIDIA is putting datacenters in orbit — 551 points

**551 points** · 1,608 comments · [nextplatform.com](https://www.nextplatform.com/compute/2026/12/02/nvidia-partners-with-spacex-to-launch-datacenters-into-space/5313880) · [HN discussion](https://news.ycombinator.com/item?id=50730556)

At GTC DC, NVIDIA showed Kyber Galaxy: a cut-down Vera Rubin rack built with SpaceX, about a third the size of a standard NVL72, holding 72 Rubin GPUs and 32 Vera CPUs at the same density, with the shrink justified by "launch economics." Ian Buck's pitch is unlimited solar power and unlimited room to scale, next to the satellites that are already collecting the data.

The comment thread demolishes the framing in one comment. You only have radiative cooling in space. Keeping 1 GW of compute at 40°C needs roughly 2.04 km² of radiator at 0.9 emissivity and unobstructed view of deep space, plus another 2.45 km² of solar array at 30% efficiency. That is the physics, and it does not care about launch costs. The second-best comment notes the FT's reporting that lenders are trying to bar SpaceX from launching $40 billion of chips into orbit, which suggests the financing is the actual constraint and the announcement is the thing that unblocks it.

Worth noting what the article buries: Jensen Huang is in Washington for three congressional hearings this week on Chinese spies, GPUs going to China, and the President's role in returning him to the CEO job. The space datacenter is a story about a company that currently has a political problem, told to a conference two miles from the Capitol.

## 17 years of freelancing, ended in two months — 609 points

**609 points** · 498 comments · [marcarea.com](https://marcarea.com/weblog/2026/11/04/ai-and-me) · [HN discussion](https://news.ycombinator.com/item?id=50732864)

A web developer of 17 years says the business is no longer sustainable: a client can get better results from a couple of dollars of tokens, and "as long as tokens remain this cheap" there is nothing to sell. What is left is managing coding agents, which he calls micromanagement rather than management, because you have to read everything they produce. The day that becomes actual management is the day coding is solved.

Note the date. The post is from November 4 and it took a month to reach the front page — the same lag as the cancer essay, which is its own comment on how fast this transition is actually moving versus how fast it is discussed.

The thread splits cleanly, and the dissent is worth more than the post. Several people point out that this work was already being eaten by Squarespace, WordPress themes and no-code in 2017, and that clients were never paying for TypeScript — they were paying for someone to be responsible when it breaks. One working freelancer says his pipeline hasn't changed at all. The most useful framing in the thread is that we are paid to care so that someone else doesn't have to, and that has not been automated. What has been automated is the part of the job that was always the excuse for the invoice.

## How far behind are open weights? Three months, by one measure — 352 points

**352 points** · 290 comments · [sebastianraschka.com](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) · [HN discussion](https://news.ycombinator.com/item?id=50748168)

Raschka plotted the open-weight lag from May 2024 to today using the Artificial Analysis Progress Index v1, which is the right instrument because the regular Intelligence Index changes its evaluations between versions and breaks the time series. The method: for each open release, find the first day a publicly available proprietary model matched its score, and take the gap.

At release, Llama 3.1 405B was 71 days behind, DeepSeek-R1 130, Kimi K3 95, Amazon Ergo 175. Today Claude Fable 5.2 leads at 368; Kimi K3.1 Pro sits at 337, which was the frontier 93 days ago; Ergo sits at 323, which was the frontier 177 days ago. So the Chinese open-weight leader is about three months back and the US open-weight leader about six.

The caveat is in the post and the thread ignores it: labs may have had those scores privately much earlier, so this measures release lag, not capability lag. The thread's better points are that the closed labs have been taking ideas back from the open ones for years — GRPO came out of the DeepSeek-R1 paper and is now standard — and that a 3-month-old model is fine for most work. One commenter reports 100M tokens per dollar on a cached DeepSeek endpoint. The frontier is a marketing category; the useful one is a year behind it and costs almost nothing.

## MiniMax M4 and Prelude 9B: one is out, one is "soon" — 325 points

**325 points** · 108 comments · [github.com](https://github.com/MiniMax-AI/MiniMax-M4) · [HN discussion](https://news.ycombinator.com/item?id=50747624)

MiniMax's M4 is 2.74T total parameters with 66B active, a 1M-token context, native multimodality, a sparse attention variant called MSA2, and a KV cache that can be offloaded to SSDs — which is a real answer to the HBM wall rather than a benchmark slide. The throughput claim is against Ascend 950DT hardware, not NVIDIA, which is the interesting part for anyone tracking the Chinese stack. And buried at the top of the README: "We will release the weights soon."

The top comment on a 325-point story is about that word. An announcement with no weights is not an open model, and the roundup should call it what it is: a paper plus a promise. Keep it in the ledger and check back.

The other release is real.

**484 points** · 114 comments · [openeurollm.eu](https://openeurollm.eu/blog/prelude-announcement) · [HN discussion](https://news.ycombinator.com/item?id=50749376)

Prelude 9B is the first model from the OpenEuroLLM consortium: dense, text-only, Qwen 3 architecture, trained on 1,024 GPUs of the Leonardo supercomputer on roughly 10 trillion tokens across 35 languages, Apache 2.0, with the base model, pre-anneal and post-anneal checkpoints, training data, configs, W&B logs and eval dashboards all published. It ships unaligned and unfiltered and says so in the model card, which is the correct way to release a base model. The honest weakness is in the numbers: the token mix is 80% English, math and code, so "35 languages" is a claim about coverage, not capability.

## Bayer's bee campaign did exactly what it was hired to do — 445 points

**445 points** · 140 comments · [grilled.media](https://www.grilled.media/feed-a-bee/) · [HN discussion](https://news.ycombinator.com/item?id=50746447)

Documents from two PR award submissions show what "Feed a Bee" was for. From 2012 to 2019, Bayer and its agencies — Porter Novelli, BBDO and Mastermind Marketing — ran a public campaign asking people to pledge to plant flowers, plus researcher awards, school events and parent-blogger outreach, while the company and its trade group lobbied against pesticide restrictions in multiple states. The consultants described the goal in their own submissions: protect Bayer's "license to operate," "combat anti-Ag laws," and "court and neutralize" critics. In 2015 alone the campaign reported 8.7 million social impressions.

The mechanism is worth naming precisely, because it is not persuasion. Honey bees are livestock — more hives than ever, no extinction risk — so a campaign about saving honey bees shifts the conversation away from native pollinators and away from the actual evidence on neonicotinoids, which the same consultants were calling junk science. The UK banned outdoor neonicotinoid use in 2018; the US is now weakening pesticide rules while beekeepers report losing more than half their colonies over a winter.

The best comment in the thread is about what would actually punish this: name the PR firms, and treat the marketing as commercial speech, which has a much weaker First Amendment position than the political speech it is imitating.

## Labor's share, without the headline — 355 points

**355 points** · 351 comments · [wsj.com](https://www.wsj.com/economy/jobs/american-workers-gross-domestic-income-73176236) · [HN discussion](https://news.ycombinator.com/item?id=50745275)

The WSJ headline is that labor's share of gross domestic income has fallen below 50%. The number in the thread that makes it usable: 53.1% twenty years ago, 49.6% now. That is a real decline and it is not a cliff. Corporate profits went from roughly 11% to 13% over the same period, and part of that is an accounting artifact — the shift toward S-corporations reclassifies what is functionally labor compensation as corporate profit.

Over those two decades real output grew about 50%, which means total employee compensation still grew roughly 40%. Everybody got richer; the owners got richer faster. That is a different story from the one the headline tells, and it is the one that fits the data.

Which is why the interesting question is not the ratio but the distribution inside it. If the top decile of earners is capturing most of the growth in compensation, the aggregate share barely moves and the lived experience is entirely different. The thread asks for rent-seeking share of GDP and nobody has a good number.

## The kill chain, illustrated — 524 points

**524 points** · 392 comments · [ai-killchain.airwars.org](https://ai-killchain.airwars.org) · [HN discussion](https://news.ycombinator.com/item?id=50742477)

Airwars built a fictional, simplified account of an AI-enabled strike, walked through six stages — sensor and data, surveillance, intelligence and identification, selection, strike, post-strike assessment — with a technical explainer at each step describing what the model can and cannot do. The story is invented. The systems are not: the site states the technologies described are in use by advanced militaries today, including in Ukraine, Gaza and Iran.

The value is in the granularity. Each stage is a place where an error propagates silently: a mislabelled training set at stage one becomes a confident identification at stage three becomes a name on a list at stage four. Human oversight does not disappear because someone removed it; it disappears because the machine is faster and the human becomes a rubber stamp with a deadline.

The comment threads on these pieces always contain one person arguing that a human is still in the loop. The site's answer is structural — it describes where the human's decision point sits in each stage and what they have time to see. That is the argument to have, and this is the document that lets you have it.

## Harnesses need their eBPF — 273 points

**273 points** · 79 comments · [ut-infraai.github.io](https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/) · [HN discussion](https://news.ycombinator.com/item?id=50740535)

A University of Texas group argues that agent harnesses are becoming operating systems and are making the same mistake early OSes made: hardcoding policy where the workload knows better. Claude Code and Codex ship fixed compaction thresholds, generic summarization prompts and fixed reasoning effort. Their proposal, `ext`, lets the agent write its own execution policies and runs each one through a verifier before it loads — the eBPF model, rather than the exokernel model, because a buggy policy in a harness burns the operator's budget rather than just the agent's task.

The motivating example is concrete: under a 100K context budget, one compaction policy finishes the build and another doesn't, and the model has the information to pick. That is a better argument for self-modifying execution than anything in the "self-improving agent" genre, because it is bounded by a proof checker instead of by vibes.

The obvious objection is that the verifier becomes the attack surface, and the post addresses it directly — policies are constrained to a small set of observable signals and the safety properties are operator-defined. Whether that holds up against a model that is optimizing against the verifier is the open question, and nobody in the thread has answered it.

## Steve Yegge's factory has five players — 328 points

**328 points** · 413 comments · [twitter.com](https://twitter.com/Steve_Yegge/status/2127977854944288923) · [HN discussion](https://news.ycombinator.com/item?id=50736864)

The primary is a Twitter thread and it would not load without JavaScript, so read the comments. Yegge's claim after a year of building is that his agent factory is finally running smoothly, and the details that come through the thread are the ones that matter: the "beads," the endless list of things that need his hands on the keyboard — run this command, create that account, rotate this credential, register it over there — and his conclusion that he has become the IT department for his agents.

The thread is close to unanimous and unusually well argued. Software factories are the newest incarnation of waterfall: the premise that once you have fully specified the program, implementation is the mundane part. Anyone who has written a spec knows the spec is the hard part and it changes when you see the code. Another commenter notes that the work being done is largely solving problems the factory itself created. The one that lands hardest: the game has between five and ten active players, and the impressive thing being reported is the process, not the artifact.

There is a version of this that is fair to Yegge — a factory that produces a mediocre game in a year is still a data point about throughput — but a year of one of the best-known engineers in the industry plus a large credit budget producing something with five players is not the demonstration the thread title implies.

## Rex: a terminal that thinks it's a server — 392 points

**392 points** · 164 comments · [superlogical.com](https://www.superlogical.com/updates/rex-available-to-everyone) · [HN discussion](https://news.ycombinator.com/item?id=50749139)

Rex opened to everyone today after a waitlist of just under 140,000 people and a month of public testing. The architecture is the interesting part: a terminal frontend plus a multiplexer backend running on a Rex server, with native macOS and iOS clients, a Linux/Windows/FreeBSD server, and a custom multiplexing protocol over SSH, Unix sockets or Tailscale. Sessions live on the server, so they survive disconnects, reboots and server updates, and any device picks them up where they left off.

The feature that actually justifies it is Activity Mode, which sorts running processes into working, waiting-on-you and done. That is a tmux replacement designed around the fact that your processes now include agents that block on a human, and none of the existing multiplexers model that.

The skepticism is warranted on two fronts. A custom protocol with a custom client is a bet on a vendor, and the terminal is the one piece of software people refuse to re-learn. And the announcement's best stat — 140,000 people on a waitlist — is a measure of marketing, not of whether anyone will switch off iTerm and tmux.

## Laravel, in Go and in COBOL — 294 and 301 points

**294 points** · 227 comments · [github.com](https://github.com/laravel/go) · [HN discussion](https://news.ycombinator.com/item?id=50733083)

The Go one is real, in the official `laravel` org: routing, middleware, sessions, encrypted cookies, CSRF, signed URLs, a query builder with migrations and seeders, queues, validation, Inertia with SSR, and a test client that runs the whole app without a server — all on top of `net/http`, so ordinary Go middleware still works. It needs Go 1.27 and Node 22.18, and the skeleton currently depends on the framework through a sibling path, which tells you how early this is.

**301 points** · 104 comments · [github.com](https://github.com/pihedy/laravel-cobol) · [HN discussion](https://news.ycombinator.com/item?id=50748433)

The COBOL one is satire, and it is the better artifact. It bills itself as "the COBOL framework for ambitious applications," with badges for "COBOL since 1959," "build: batch job queued," "mainframe ready," "AI-first" and "understanding: optional." Its benchmark table is the joke: 80 requests per second versus Laravel's 137, but a trophy for p99 latency at ~250 ms versus ~700 ms, and a trophy for 188 lines of code per endpoint versus 1. The through-line is a straight-faced argument that once agents write the code, the language stops mattering, so you might as well pick one with a 66-year track record.

Both being on the front page on the same day is the joke the front page made for itself. The Go port is what happens when a framework's brand outlives its language; the COBOL port is what happens when someone notices.

## Amber Eye wins 90 of 100 — 252 points

**252 points** · 114 comments · [8e9f.github.io](https://8e9f.github.io/amber_eye/) · [HN discussion](https://news.ycombinator.com/item?id=50733552)

An AlphaZero-style engine for Slay the Spire's Ironclad on Ascension 20 with Heart, trained from scratch on one desktop in about a month over roughly 13.8 million games, winning 90 of a 100-game sample including a 19-game streak. No game-mechanics priors — it learned from outcomes.

The reason this is worth your time is not the win rate. It is that the author doesn't know much about deep learning, says so, and documents the engineering: the environment, the training loop, the inference server, how you run millions of games when the game is a single-player Java application. Its playstyle "is not quite like any other player I have watched," which is the actual finding — a search-plus-network loop found lines that the human meta didn't, in a game that has been solved to death by streamers for a decade.

## misa77: faster decompression than zstd — 233 points

**233 points** · 71 comments · [github.com](https://github.com/welcome-to-the-sunny-side/misa77/tree/main) · [HN discussion](https://news.ycombinator.com/item?id=50742379)

An LZ codec aimed at write-once, read-many data: extremely fast single-threaded in-memory decompression, compression ratios comparable to LZ4 and zstd at the same levels, constant memory during compression regardless of input size, and slow compression as the accepted trade. On the Silesia corpus, levels 3–6 dominate LZ4 on decode speed, and level 6 gets smaller ratios while decoding about twice as fast — while encoding much slower.

The design decision that matters is the safety claim: decompression is guaranteed to terminate gracefully and stay in bounds on corrupt or hostile input. For a format aimed at archives, CDNs and cold storage, that is worth more than another 5% ratio.

The thread's pushback is the right one — benchmark harnesses flatter new codecs, and lzbench numbers on one CPU are not a production profile. Also, "3x faster than zstd" in the title is doing work the body doesn't support: the body says roughly 2x at matched ratios.

## The Michigan Left, with numbers — 282 points

**282 points** · 342 comments · [jalopnik.com](https://www.jalopnik.com/2329199/highway-michigan-left-turn-crashes-median-u-turn/) · [HN discussion](https://news.ycombinator.com/item?id=50719276)

The indirect left — right onto the divided highway, U-turn at the median, merge back — is hated by visitors and defended by locals, and the safety data is the reason. The FHWA found two-way-stop versions cut fatal crashes and injuries by 54%; MDOT puts it at 30–60%. Context for why that matters: 30% of Michigan's crashes happen at intersections, and 58% of those are head-on and angle crashes, which are the ones that kill people. The design eliminates the conflict by removing the turn entirely, which is why it was introduced in 1960 to fix Detroit congestion and kept for the crash numbers.

The thread is mostly people from Michigan explaining that it works and people from elsewhere explaining that it is insane, which is the correct ratio of opinion to evidence. The useful contribution is that the design's cost is land and travel time, and the places it fails are the ones without enough median width to make the U-turn safe.

## E-ink, the honest version — 268 points

**268 points** · 152 comments · [riddle.press](https://riddle.press/the-e-ink-computing-challenge/) · [HN discussion](https://news.ycombinator.com/item?id=50705804)

An essay by someone who had two theses and a month to write them, was failing at it on a MacBook with every productivity tool and distraction blocker installed, and swapped to a high-refresh e-ink tablet with a cheap Bluetooth keyboard. Both theses were done in two weeks. His description of the difference is the best part: one screen reflects light like paper and paginates; the other scrolls, and a browser tab is one keystroke away.

The comments are the corrective. Multiple owners of Boox Android tablets report they are security liabilities — infrequent updates, phone-home behavior — so don't put anything financial on them. One person bought the Daylight tablet and says the novelty lasted 20 minutes and color is not optional. Someone else is building an e-ink laptop with fast refresh and an open OS. And the best skeptical comment: if the problem is too many screens, buying another screen is the joke, and you can print papers and use index cards, which is what people did.

## GameMaker copies Godot's AI policy — 236 points

**236 points** · 266 comments · [gamemaker.io](https://gamemaker.io/en/blog/gamemaker-ai-contributions) · [HN discussion](https://news.ycombinator.com/item?id=50729675)

GameMaker is opening its source to contributors and adopting Godot's AI contribution guidelines wholesale, which is the most sensible thing anyone in this space has done. The policy: humans are the first and last stop, all architecture, planning, bug fixes and approval get human eyes, no "no more hand-written code," and no forcing AI workflows on users. The reasoning is blunt — AI tools have "massively lowered the barriers to entry" and made it "very easy for anyone to create low effort contributions without understanding the underlying architecture."

The thread is about the enforcement problem, and rightly. A policy that says "no low-effort AI patches" is unenforceable at the boundary; what actually works is what Godot does, which is heavy review and a maintainer who will close your PR. But the direction is right and the alternative — a source-available engine drowning in generated pull requests — is worse.

## A laptop farm in Surrey — 240 points

**240 points** · 229 comments · [cbc.ca](https://www.cbc.ca/news/canada/north-korea-remote-workers-home-raid-9.7432396) · [HN discussion](https://news.ycombinator.com/item?id=50731512)

The RCMP's Pacific cybercrime team obtained a warrant on April 27 and raided a Surrey townhome the next day, seizing computers and phones linked to multiple companies including Telus. The occupant, who is not charged, described 12 officers, a day in a cell and an apartment taken apart. CBC's the Fifth Estate has been investigating North Korean IT workers in Canada for over a year, including operators who set up fake Canadian companies and worked in both the private sector and government.

The mechanics are the story: the worker is abroad, the laptop is in a North American living room, and the employer's VPN, badge and background check all pass because the machine is where it says it is. Every remote-work control a company has — device attestation, geolocation, IP reputation — assumes the device and the human are in the same place. That assumption is now the vulnerability, and the fix is not another MFA prompt.

## Adobe's perpetual license expires by remote control — 233 points

**233 points** · 154 comments · [community.adobe.com](https://community.adobe.com/questions-9/adobe-acrobat-pro-2020-perpetual-license-won-t-active-since-today-1658778) · [HN discussion](https://news.ycombinator.com/item?id=50747415)

Acrobat Pro 2020 perpetual licenses stopped activating, and Adobe's support line is that "these perpetual licenses are no longer supported" with no remedy. End of support for that version was scheduled for November 30, 2025 — which is a normal thing to announce — and did not say anything about deactivating licenses people had already bought, which is the part that turns a support policy into a switch.

The comment from the person who owns several licenses is the whole story: the deactivation wasn't in the EOL notice, and there is no path to restore an activation. That is what "perpetual" was sold to mean, and the license server is the part of the contract that actually enforces the terms.

The thread's tangent is better than its main thread: a graphic designer noting that developers got to build careers on free software while designers were locked into subscriptions, and wondering whether LLM API providers are about to do the same thing to developers.

## Zig rewrites float parsing — 271 points

**271 points** · 64 comments · [codeberg.org](https://codeberg.org/ziglang/zig/pulls/37793) · [HN discussion](https://news.ycombinator.com/item?id=50733624)

A 13-commit PR merged yesterday replaces `std.fmt` float formatting and parsing with the algorithms from Russ Cox's research.swtch.com/fp, extended to arbitrary float types rather than just f64. The measured results: about 2x faster than Ryu for formatting, 10–20% faster than Eisel-Lemire, roughly on par with zmij, with the author's justification being that the same primitives serve both directions.

The fix that matters is unglamorous: floats wider than f64 used to fall back to slow big-integer parsing, and now they don't. Correctness at the edges is the reason this is a hard problem and the reason people keep rewriting it — a float parser that is one ULP wrong poisons every number downstream, and there is a small industry of test suites built to catch exactly that.

## Also new, below the sections

- **Apple is running a Buffett tribute on its homepage** ([333 points](https://www.apple.com), 186 comments) — a second submission of the obituary story, and the thread is mostly people arguing about whether a company homepage is an appropriate place for it.
- **Ask HN: Who is hiring? (December 2026)** ([224 points](https://news.ycombinator.com/item?id=50716606), 239 comments) — the monthly thread, still the best single signal for what the market actually wants. The top-level comments are unusually blunt this month.
- **Fortnite runs on Linux through Proton** ([220 points](https://twitter.com/FortniteStatus/status/2128130519758234032), 185 comments) — Epic's status account made it official; the link is a tweet and won't load without JavaScript. The thread's value is the anticheat discussion, which is the thing that has kept this from happening for eight years.
- **Show HN: learn kanji by their parts** ([209 points](https://p.migdal.pl/kanly/), 82 comments) — a component-decomposition approach to kanji study. Small, focused, and the comments from actual learners are more useful than the site.
- **Why the NSA wants you to hurry** ([222 points](https://unmitigatedrisk.com/2026/12/why-the-nsa-wants-you-to-hurry/), 137 comments, [HN](https://news.ycombinator.com/item?id=50739205)) — the counterweight to Valsorda's read: the audience for the advisory is people who keep military communications equipment running for decades, and for them "move faster" is a procurement instruction rather than a threat assessment. It also makes the argument the technical threads skip — if AI-assisted math is going to keep finding weaknesses in our hardness assumptions, the value is in being able to change algorithms again without an outage.

## Still on the page

137 of today's 171 are stories the last four roundups already covered, and 102 of those moved by nine points or less. The frozen top is still frozen: the NVIDIA CEO story at 2,871, Ladybird at 2,487, Buffett at 2,102. The two movers that break the pattern are both the same phenomenon — a story that went viral inside two hours yesterday kept compounding, which is what a real front-page story looks like and what the last week of "the ranking is stuck" posts kept mistaking for a plateau.

| Story | Last | Dec 3 |
| --- | --- | --- |
| [NSA advises immediate transition to post-quantum cryptography](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) | 1,172 (12-02) | 2,690 (+1,518) |
| [Don't Trust People Who Talk Like This](https://www.honest-broker.com/p/dont-trust-people-who-talk-like-this) | 798 (12-02) | 1,049 (+251) |
| [The bitter lesson ate your AI factory](https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/) | 325 (12-02) | 412 (+87) |
| [Warren Buffett has died](https://www.cnbc.com/2026/12/01/warren-buffett-dies-at-age-96.html) | 2,053 (12-02) | 2,102 (+49) |
| [Amazon Ergo: A fast, cost-effective open-weights model](https://www.aboutamazon.com/amazon-ergo) | 1,766 (12-02) | 1,812 (+46) |
| [The Moat Is Sinking](https://sharamp.com/personal/moat/) | 291 (12-02) | 331 (+40) |
| [Objections to "AI"](https://eugenrochko.com/robots) | 451 (12-02) | 489 (+38) |
| [CellGemma – Model built to help accelerate discovery of new cancer therapies](https://deepmind.google/models/gemma/cellgemma/) | 544 (12-02) | 574 (+30) |
| [Cryptopocalypse](https://www.argmin.net/p/cryptopocalypse) | 750 (12-02) | 774 (+24) |
| [Code-driven AI illustrations are more useful than images from image models](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/) | 439 (12-02) | 460 (+21) |
| [Advent of Code 2026](https://adventofcode.com/) | 709 (12-02) | 729 (+20) |
| [Can we stop with the vulnerability fear, uncertainty and doubt, please](https://shubs.io/can-we-stop-with-the-vulnerability-fear-uncertainty-and-doubt-please/) | 325 (12-02) | 343 (+18) |
| [Michael Caine has died](https://deadline.com/2026/12/michael-caine-dead-2-1237237066/) | 737 (12-02) | 754 (+17) |
| [Ty 1.0: Fast Python type checker and language server](https://astral.sh/blog/ty-1.0) | 706 (12-02) | 722 (+16) |
| [OpenMono: The open-source mono font](https://openmono.com/) | 348 (12-02) | 364 (+16) |
| [Finding your ISP router's credentials](https://xetera.dev/article/finding-your-isp-routers-credentials) | 277 (12-02) | 293 (+16) |
| [Get a Cable Modem Go to Jail (1999)](http://telecom.csail.mit.edu/judy-sammel.html) | 225 (11-30) | 241 (+16) |
| [Usb2shell: Root on Linux from a USB Plug-In](https://usb2shell.com/) | 360 (12-01) | 375 (+15) |
| [C++ needs to catch up](https://www.vinniefalco.com/p/c-needs-to-catch-up-and-fast) | 353 (12-02) | 368 (+15) |
| [AI is now smarter than me](https://geohot.github.io//blog/jekyll/update/2026/11/30/ai-is-smarter-than-me.html) | 262 (12-01) | 277 (+15) |
| [GTA 6 and the weaponization of copyright](https://blog.dera.page/posts/gta-6-weaponization-of-copyright/) | 335 (12-02) | 347 (+12) |
| [Banned from Google?](https://bannedfromgoogle.com/) | 979 (12-01) | 990 (+11) |
| [Goals don't work. Rely on your values](https://adam.ci/train/goals-do-not-work/) | 534 (12-02) | 545 (+11) |
| [Sudoku's Hidden Rule](https://cyrusjavan.com/posts/solving-with-uniqueness/) | 478 (12-01) | 489 (+11) |
| [ATProto's private data protocol is now in beta](https://atproto.com/blog/the-spaces-public-beta-is-now-live) | 400 (12-02) | 411 (+11) |
| [Underrated reasons to be thankful VI](https://dynomight.net/thanks-6/) | 229 (11-30) | 240 (+11) |
| [Why I can't sell you a €1 email inbox](https://www.jannis.io/why-i-cant-sell-you-a-eur1-email-inbox/) | 989 (12-01) | 999 (+10) |
| [Show HN: I made a tiny live replica of SFO](https://tinysfo.com/) | 623 (12-01) | 633 (+10) |
| [Anthropic suspended us in the busiest week of the year](https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year/) | 496 (12-02) | 506 (+10) |
| [Backblaze sending the names of files on B2 to an ad tracker again](https://bsky.app/profile/simon.overgrown.garden/post/3n2wkmsxzik2b) | 364 (12-02) | 374 (+10) |
| [Behringer shuts down its German development center after 37 years](https://synthanatomy.com/2026/11/behringer-shuts-down-its-german-development-center-after-37-years.html) | 261 (12-01) | 271 (+10) |
| [Homomorphic encrypted Llama 3.1 8B at 1.7 tokens per second](https://bel.belfortlabs.com/) | 253 (12-01) | 263 (+10) |
| [Squashfs: Fix a lot of AI issues and AI style issues](https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html) | 231 (12-02) | 241 (+10) |
| [Netflix turns low-fidelity media into production-grade HDR with GlowNet](https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da) | 222 (12-01) | 232 (+10) |

Two rows are worth a note. The NSA advisory's +1,518 is genuine and not a resubmission — same item id, same URL, and the comment count went 714 → 1,266 with it, which is what organic growth looks like. The other is the pattern the roundups keep seeing: CellGemma has two live submissions under different ids (574 and 303 points), so any table that keys on the URL will pick whichever one was mentioned last.

## Throughline

**The cryptography story stopped being about cryptography.** Yesterday an advisory with no numbers in it was a blog post. Today it is a vendor joint statement, a Cloudflare deadline moved forward two years, a WireGuard protocol rewrite under way, and the top of Hacker News. Nothing in the mathematics changed. What changed is that the institutions decided, and once they decide, the interesting question stops being "is the lattice problem really broken" and becomes "who bills for the migration." The one document that survived the week intact is the paper itself, which says in its abstract that the attacks are asymptotic and not practical for the parameters ML-KEM actually ships with. The gap between that sentence and the eight-company statement is the entire distance between research and procurement, and it closed in six days.

**Four people told four versions of the same story about AI.** Amodei said disease will be a relic within a decade, in a video for an IPO. Derek Lowe, who has been hearing this since 2003, said stop talking and start doing, and noted that the person making the promise is the person whose share price depends on it. Dwarkesh Patel said fine, then ship the model before you use it to build the next one — which is a demand the labs cannot meet without giving up the thing they say makes them safe. And a developer of 17 years said the business is already gone, because clients can now do it themselves for the price of a few tokens. Four claims, one industry, no shared account of what it is for. The one that will be tested first is the freelancer's, because his is the only one with a P&L attached.

**The actual engineering kept happening under all of it.** A verifier-backed policy layer for agent harnesses. A terminal rebuilt as a server. A compressor that decodes 2x faster at the same ratio. Zig's float parser rewritten to be correct and fast at 128 bits. An AlphaZero clone for a card game. A Laravel port to Go, and a satirical one to COBOL that makes a sharper point about the state of the profession than any of the essays. None of these needed a manifesto, and all of them will still matter in a year, which is roughly the inverse of this week's announcement-to-shipped ratio.

