---
title: "Hacker News Front Page Roundup — December 22, 2026"
pubDate: 2026-12-22
description: "Anthropic's safeguards refuse a tokenizer, an XSS audit, a family tree and arithmetic geometry while Mistral, Kimi and the open-weights crowd make their pitch."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

171 of the 500 ranked ids cleared 200 points at 13:00 PST, up from 162 yesterday. 35 stories are new to the archive — 34 in today's ranked list, one more found outside it — and 137 are carryovers, 22 of which moved by 20 points or more. Day five of the Anthropic fight, and the refusals have spread from pretraining to tokenizers, XSS audits, family trees and arithmetic geometry. The competition spent the day announcing that it is open, and the top of the page was a request for a front page without any of this.

## “I can't give you that tokenizer” — 2,801 points

**2,801 points** · 764 comments · [claude.ai](https://claude.ai/share/0d902ed2-54a7-4197-9558-4317fb8ca8b1) · [HN discussion](https://news.ycombinator.com/item?id=50999227)

The link is a claude.ai share page. It serves us boilerplate instead of the conversation, so the content comes from the headline and the thread: a user asked for a tokenizer and Opus 5.6 refused. The original HN title, per a commenter, was "Opus 5.6 can't write a tokenizer"; it got edited down to the refusal itself. Anthropic said this on December 18 — "Blocks with fallback. Starting with our next Opus model, we'll block work on LLM pretraining data, tokenizers, model architectures, optimizers, and scaling, at all model sizes" — and the thread's links to that post are the receipt.

The comments add the details that make it worse. A tokenization researcher says most work in the field has not improved on BPE in years, that Claude's own tokenizer is closed, non-BPE and non-standard (Sander Land has reverse-engineered it), and that the guardrail is therefore protecting the one piece of the pipeline nobody can read. Another commenter got told that asking for a session transcript "can trigger this" — the conversation they just had. A third reports "Opus 5.6 won't discuss my own paper with me and drops me down to Opus 5.5." Several others post share links where the same request went through fine.

"Works for me" is the whole problem. A refusal that depends on session context is a classifier with no appeal, and the operator can't tell whether they lost the capability or the tool. The thing being withheld — a BPE trainer — is a few hundred lines and sits in Karpathy's `minbpe` repo, as commenters point out. The policy isn't protecting a compute multiplier. It's making the vendor unpredictable.

## Claude won't finish an XSS audit on my own website without “Defense Access” — 1,626 points

**1,626 points** · 489 comments · [comentr.com](https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27) · [HN discussion](https://news.ycombinator.com/item?id=51002442)

This one is a screenshot post on comentr by a user called Ian, and the title is the transcript: Claude won't finish an XSS audit of his own website without "Defense Access". The screenshots don't render as text for us, so what's verifiable is the framing plus the thread's descriptions of the same wall.

The thread is where the pattern shows up. A commenter in Anthropic's CVP program and OpenAI's Daybreak ran Opus 5.5 over an Xbox 360 kernel recompilation project and got guardrailed subagents, while Daybreak found a new vulnerability and wrote a full exploit. Someone writing device drivers for custom hardware can't get validation work done. An OpenWrt 802.11r roaming patch — not security-sensitive, but it touches authentication — is refused. A one-line fix for a self-found SQL injection was refused and the session corrupted. Commenters keep arriving at the same diagnosis: Anthropic has switched all cyber work to default-deny and is trying to re-admit defenders case by case, with a classifier that cannot tell "audit my own site" from "find an exploit".

That's a coherent position — offense and defense really are the same knowledge — but the implementation is the problem. A model that writes the code and then refuses the patch is a net exporter of vulnerabilities, not a safety win.

## I'm canceling my Anthropic Max subscription — 1,236 points

**1,236 points** · 343 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51002983) · [HN discussion](https://news.ycombinator.com/item?id=51002983)

One sentence: "In light of Anthropic's recent restrictions on mathematics, research, biology, and security, I've decided I can no longer contribute to its revenue." The thread is 343 comments of people doing the same. Five Ultra accounts canceled; Opus 5.6 downgrading to 5.5 on model-theory problems nobody would call cryptanalytic; "lobotomized" security reviews; moves to Antigravity, Codex, Gemini, GLM 5.3 and open weights.

The counterargument is about leverage, not regret: consumer subscriptions are a loss leader and the enterprise contracts are the business, so a cancel does nothing to the line. If that's true, it's an argument for changing procurement, not for staying — which is why the next two threads exist.

## Ask HN: Any way we could have an additional, non-AI frontpage? — 1,213 points

**1,213 points** · 531 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51004044) · [HN discussion](https://news.ycombinator.com/item?id=51004044)

The most-commented new item on the page: "Any way we could have an additional, non-AI frontpage?" Top reply points at `/pool`, the second-chance pool where stories get picked for being interesting — the closest thing HN has to a curated, non-contemporary feed. Others note this is at least the third fatigue wave (NFTs, crypto, social media) and that the page is a vibe check; filtering would require defining what counts as hype and would sort readers into bubbles. The irony writes itself: a request for less AI, 1,200 points and 530 comments, almost all about AI.

## DeepSeek prices may be causing Anthropic to influence government regulations — 1,170 points

**1,170 points** · 609 comments · [mutable.cc](https://mutable.cc/blog/deepseek-is-crushing-anthropic/) · [HN discussion](https://news.ycombinator.com/item?id=51000839)

A cost tracker's argument: DeepSeek `v4.1 Flash 1214` is roughly Sonnet 5.5's strength for general coding work, and at $0.000586 per request on ModelRun against $0.0331 for Sonnet 5.5 — 56x less. A table of providers puts the gap between 34x and 56x. DeepSeek holds three of the top five slots on OpenRouter. The punchline: "I don't care how much more efficient you think a frontier model is, it's not 50x more efficient," so Anthropic's real response is to lobby for control of the "frontier" market.

Treat the numbers as the author's own estimator, not a benchmark — per-request cost depends on tokens per task, and "strength around Sonnet 5.5" is a generalisation. The thread pushes back well: real coding work isn't verifiable tasks, and trust and review dominate cost at the margin; another commenter thinks the motive is market lock-in with OpenAI rather than price panic. But no one disputes the order of magnitude.

## Ask HN: Where did you move to from Claude Code — 1,145 points

**1,145 points** · 472 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51002896) · [HN discussion](https://news.ycombinator.com/item?id=51002896)

A year-long Max subscriber who no longer trusts the model to write secure code asks where to go and which harness to pay for. The answers are a portfolio, not a product: Kimi K3 for hard work, GLM-5.3-Flash and DeepSeek-V4.x-Flash as daily drivers, Qwen4-35B-A3B locally (a $5-class MoE), all via OpenRouter; a homegrown harness in "~50 lines of bash"; Google Neon + Antigravity; Snowflake Cortex CLI where you pick the model; Codex CLI with Pi. The recurring design point is that the harness and the model should be separable. That's the architectural answer to a vendor that can change policy mid-session.

## Mistral Discovery: Frontier AI in the hands of scientists — 1,000 points

**1,000 points** · 206 comments · [mistral.ai](https://mistral.ai/news/mistral-discovery/) · [HN discussion](https://news.ycombinator.com/item?id=51008586)

Mistral announced a research team, about a dozen scientists, working on scientific discovery "in the spirit of Bell Labs", with partners named in the copy and thread: CNRS, INRIA, universities, CERN, ASML, Samsung. Two missions: do fundamental research (simulation methods from quantum matter to materials, plus scientific reasoning) with outside scientists, and use the hardest problems to shape the next open models and tools. The pitch is explicit: "the science of tomorrow cannot be built behind closed doors", no proprietary oracle behind a hyperscaler.

There are no papers, benchmarks or artifacts in the announcement, and a dozen people is a lab announcement rather than a programme. "Open" is also relative for a company that sells API access. Commenters note the structural similarity to OpenAI's Voyager, with trust as the difference; the positioning — neither US frontier lab nor Chinese lab — is doing as much work as the science. After a week of Anthropic refusals, the timing is the product.

## Upload your agent logs to accelerate open-source LLM research — 925 points

**925 points** · 266 comments · [commontraces.org](https://commontraces.org/) · [HN discussion](https://news.ycombinator.com/item?id=50996047)

commontraces is a crowdsourced, CC0 collection of real coding-agent traces: install a CLI, select sessions, review and publish; keys and personal details are redacted locally on your machine; no email, anonymous publication possible; the tool is open source. The argument: closed labs see an enormous number of real sessions through their own products and mine them; open-weight labs have almost none.

The thread does the honest accounting. One commenter points out that closed models mostly return reasoning summaries now, not literal token traces, so the distillation value is narrower. Another says most user data is worthless ("me asking stupid questions") and the useful part is sensitive. A third, doing inference optimisation, says even summary traces let people reproduce the same hill-climbing steps. Someone asks for encrypted thinking traces to be preserved because length alone is an RL signal. The privacy engineering is the whole bet: redaction is local and publish is opt-in, but a corpus of "CC0 traces" only works while people believe the redactor.

## Don't cancel your subscriptions, open-source your traces — 812 points

**812 points** · 6 comments · [jonat.li](https://www.jonat.li/writing/share-your-traces) · [HN discussion](https://news.ycombinator.com/item?id=50997088)

The essay that launched it: keep the subscription, open-source your traces, because closing the data gap does more to the labs' lead than cancelling does. The author is explicit that Anthropic isn't obligated to allow every use — the fear is "putting power over what frontier intelligence can be used for in the hands of a few people". The submission got 6 comments (the project thread above has 266): one asks where the diffs are, another calls it "cutting your nose to smite your face" — why donate proprietary information while the biggest company hoards data. Both threads landing on the same page is the same argument from two directions.

## Kimi K3.2 Flash — 876 points

**876 points** · 172 comments · [kimi.ai](https://www.kimi.ai/blog/kimi-k3-2-flash) · [HN discussion](https://news.ycombinator.com/item?id=51000756)

Kimi's first Flash model: 1M context, native image and video input, aimed at everyday work. The blog says outright that K3.1 Pro is stronger and a gap to frontier models remains — which commenters found refreshing in the third paragraph. API pricing is $0.30/M input and $1.20/M output, cached input $0.006/M; weights are promised "in the coming weeks"; it is tuned for Huawei Ascend 950DT and T-Head Zhenwu M890. Benchmarks compare against DeepSeek-V4.1-Flash-1214, MiniMax M4, GPT 6.2 Sol and Claude Opus 5.5.

A commenter measured 157 tok/s end to end on a 23.6K-token input. The obvious question in the thread: at twice DeepSeek's price, for similar-or-worse measured performance, why pick it — unless you want the weights and the non-NVIDIA silicon path. Vendor numbers until the weights land.

## Anthropic and Opus 5.6 safeguards block researching your own family tree — 830 points

**830 points** · 127 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51000903) · [HN discussion](https://news.ycombinator.com/item?id=51000903)

Someone ran a gist verbatim on their family tree and got "Opus 5.6's safeguards stopped the response above". The thread is genealogy users who have been hitting this for a week: blocked five times in five hours, blocked on 5.5 before 5.6 shipped, a DNA-match inquiry tripping the bio guardrail, census transcription and brick-wall work refused. People are falling back to 5.5 or to cheaper models.

Genealogy is the archetypal harmless "biology-adjacent" task: old records, name collisions, DNA matches. There's no bioweapon in a census return. If the classifier can't tell, the policy is doing what it says — erring strict — and the cost lands on normal work.

## Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you — 697 points

**697 points** · 111 comments · [simonwillison.net](https://simonwillison.net/2026/Dec/21/claude-5-6/) · [HN discussion](https://news.ycombinator.com/item?id=50999634)

Willison's review of yesterday's Sonnet 5.6 and Opus 5.6: same price, 2x usage limits and a free reset for subscribers through the holidays, and a real capability jump — completely overshadowed by the December 18 safeguards. He quotes co-founder Sam McCandlish on "compute multipliers" and not wanting to "feed an intelligence explosion", then says what the thread is thinking: it's hard not to read this as pulling up the ladder behind them, i.e. recursive self-improvement. He notes the MITNC-1.0 ("MIT + NO CLAUDE") licence circulating in 11,000 repos. Vendor benchmarks put Opus 5.6 at 57.6% on FrontierCode 2.0 against 47.3% for 5.5 — one row footnoted as an internal run with cyber and bio safeguards off.

He tests the models by turning SFO into a stomping mech, as one does. Commenters rate 5.6's 3D and video output above Astra 6.3 and praise the pelican video; then add that the model feels "gimped and untrustworthy now". Both things are true.

## Opus 5.6 blocks any research in number theory and algebraic geometry — 697 points

**697 points** · 141 comments · [twitter.com](https://twitter.com/littmath/status/2135122318204526837) · [HN discussion](https://news.ycombinator.com/item?id=50999499)

Daniel Litt, via the tweet's own text: "Just asked Opus 5.6 a question about arithmetic geometry and was immediately bumped down to 5.5. Absolutely absurd." The thread says this isn't new to 5.6 — one commenter reproduces the flagging on 5.5 with a concrete number-theory prompt — and that number theory has no clean boundary: censor diophantine equations and you've censored a large slice of pure mathematics. Another calls the models "sophons" (the Three-Body Problem's physics-blocking particles). The concrete detail that matters: the downgrade happened without the user's consent, mid-conversation.

## Linux on Apple Silicon M1-M6 — 630 points

**630 points** · 523 comments · [aurorasilicon.org](https://aurorasilicon.org/) · [HN discussion](https://news.ycombinator.com/item?id=51006486)

Aurora Silicon posted the Aurora Beta: Linux on Apple Silicon from M1 to M6 and the MacBook Neo (A18 Pro), installers for several distributions, and kernel/driver work for display, speakers and Wi-Fi; Windows drivers are in progress. The flagship distribution is Omarchy-based. The device page for the Neo claims 31 features working and 3 partial.

The thread has people who ran the alphas on M1 Air, M4 Air and M5 Max for months: fast, good battery, deep sleep works. Objections: the Omarchy base ("I am not touching anything with omarchy"), and a claim that Asahi Linux's no-LLM-code policy has made it fall behind — one commenter's opinion, and a preview of the upstreaming argument about AI-generated kernel code. The "31 working" count is the project's own matrix, and it's a beta.

## Claude Opus 5.6 requires data retention by default — 534 points

**534 points** · 246 comments · [claude.com](https://claude.com/changelog/claude-opus-5-6-data-retention) · [HN discussion](https://news.ycombinator.com/item?id=51009951)

Changelog: Opus 5.6 requires data retention by default, direct or through cloud providers; if an API account has zero data retention and isn't eligible, requests error until retention is turned on. Same-day entries add that Sonnet 5.6 always has thinking on, structured outputs no longer guarantee a schema match on 5.6 models, thinking summaries no longer stream, and 3D builds are in beta.

The thread's lawyer-grade reading is right: if you didn't have an explicit ZDR plan, you already had 30-day retention, so nothing changed for most users; the wording "requires data retention by default" means nothing — it's either required or it's a default. What it does mean is that ZDR customers now have to prove eligibility to use the best model, and people handling client confidences won't. A compliance switch is not a technical necessity.

## Endometriosis: A cancer-like phenomenon — 424 points

**424 points** · 130 comments · [intechopen.com](https://www.intechopen.com/chapters/1241764) · [HN discussion](https://news.ycombinator.com/item?id=51006911)

An open-access book chapter arguing that endometriosis and adenomyosis, though benign, share cancer's hallmarks: decreased apoptosis, higher proliferation, invasiveness, neuroangiogenesis, and spread to distant sites. It argues Sampson's retrograde-menstruation theory can't explain deep endometriosis alone. Published in April 2026 (submitted February), so this is a resurfaced article, not new data.

It's a review and a hypothesis with an erratum link, not a trial. The clinically useful part is the framing shift — deep endometriosis behaves locally like a malignancy, which is why excision specialists matter. Commenters add personal experience, a specialist access crisis, and a note that ARID1A mutations show up in non-cancerous endometrial tissue too, a now-common finding. Keep the "cancer-like" in the title as an analogy, not a diagnosis.

## Bosch launches official heat pump APIs for local and remote access — 409 points

**409 points** · 225 comments · [developer.bosch-homecomfortgroup.com](https://developer.bosch-homecomfortgroup.com/) · [HN discussion](https://news.ycombinator.com/item?id=51005157)

Bosch's Home Comfort developer portal: an Open Web API (non-commercial, read/write, 1,000 calls a day, REST), an Open Local API for local-network control with no internet, plus EEBus and Matter interfaces; commercial Partner APIs with webhooks and support; Modbus/KNX on the list. A heat pump dashboard is the example.

The thread's reaction is "finally", then a price check: the WiFi module alone is quoted at €250, pumps €7–11k. The privacy/security worry is the mirror image of every cloud-IoT story — if it's an API it's an attack surface, so people plan to VPN it or cut internet and expect Bosch to rug-pull with a security excuse. Residential units also lack BACnet/Modbus, so some commenters bought commercial units for their automation. Free local control of hardware you own shouldn't be a feature, but here we are.

## Ask HN: Are you going to stop using Claude at work? — 391 points

**391 points** · 398 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51010756) · [HN discussion](https://news.ycombinator.com/item?id=51010756)

The workplace question: personal cancels are one thing, but enterprise consumption is the revenue. If you canceled for yourself, will you push the switch at work? The thread splits cleanly. Yes: "my company cancelled all our Claude subscriptions and switched to open-weight models through Fireworks AI", productivity holds, thinking traces help debugging; another spends ~$1k/day on tokens and moved all Claude spend to zero. No: "best model by far", safeguards are correct and irrelevant to normal work, and "typical developers don't care". The honest answer is that the cancellation wave is loud inside a small population.

## Starship Caught — 368 points

**368 points** · 135 comments · [space.com](https://www.space.com/news/live/spacex-starship-flight-16-live-updates-december-22-2026-starship-launch-double-landing-attempt) · [HN discussion](https://news.ycombinator.com/item?id=51012156)

**Also:** [Starship Flight 16](https://www.spacex.com/launches/starship-flight-16) · 270 points · 137 comments · [HN discussion](https://news.ycombinator.com/item?id=50997451)

BBC's live blog: SpaceX completed the first full recovery of both a booster and a ship. The Starship upper stage was caught at the Texas base around 19:45 GMT Tuesday (13:45 local), the booster already caught earlier in the mission; last month's attempt failed to catch the booster. Musk posted that both are "in good shape and will be reflown". Commenters put about 22.5 hours between the two catches and treat it as the milestone that makes a fuel depot — 15 rapid launches — look plausible.

The "reflown" line is a post, not a turnaround time; the inspection report is what turns this into a cost figure, and nobody has one yet. Still, the engineering-independent fact is the double catch: the first time both halves have come back to the tower.

## Astra refuses to write code — 346 points

**346 points** · 152 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51004152) · [HN discussion](https://news.ycombinator.com/item?id=51004152)

A developer four months into building MARK, a SAT solver, with ChatGPT, DS and GIN: today's polynomial-time idea produced working experimental code, and when asked to integrate it into the existing solver, Astra refused. Commenters have the same story from the other side — Astra 6.3 tripping a cyber safeguard on a MySQL query optimisation test, and on a request to write equivalence tests. One workaround: rebuild context in a different harness (`atuin threads resume ... --in codex`). Another says the refusal came with a detailed reason because it's post-training, not a classifier, so they feed "sham reasons" for hard sub-problems and use Sol for integration.

So OpenAI is doing it too, just less publicly. The point isn't which vendor is worse; it's that the refusal now lands in the middle of an engineering workflow with no appeal and no diff. Commenters call it anti-competitive. It's at least a continuity risk that a professional tool can't absorb.

## Show HN: Free EU stock prices API thanks to EU reg. MiFID II — 312 points

**312 points** · 54 comments · [sparcero.com](https://sparcero.com/apis/eu-uk-exchanges/) · [HN discussion](https://news.ycombinator.com/item?id=50987780)

Sparcero exposes MiFID II post-trade data from EU and UK venues as JSON: 38 venues across 25 countries, 15-minute delay, last prices, every intraday trade, intraday candles, daily OHLCV, keyed by ISIN and MIC, free with commercial use allowed under conditions.

The thread frames it as a budget alternative to the European consolidated tape provider if you can live with the delay. Limits: historical data starts shallow, some venues/companies are missing (a Romanian ticker returned nothing), and the "free" licence still has conditions. It's not a charity: MiFID II requires venues to publish, and the value is aggregation, normalization and hosting. Worth knowing that the raw public feed has always been there.

## Sitting Congress members have ties to Anthropic — 273 points

**273 points** · 76 comments · [kevinnbass.github.io](https://kevinnbass.github.io/anthropic-network-money-congress/) · [HN discussion](https://news.ycombinator.com/item?id=51001448)

An interactive "independent audit" by Kevin Bass: 459 of 533 sitting members show up in a record tied to Anthropic's network — staff, PAC, directors, funders, allied AI-safety funders, groups they back, lobbyists. 343 members have "filled" records (gifts, statements, bills in lobbying reports, travel, staff moves, state gifts, holdings), 116 "hollow" (only outside spending or a lobbyist's own gift), 74 only outside spending against them. A receipt from 2020 still counts, and a member's criticism of Anthropic counts as a record. It's labelled draft, audit in progress.

The thread's critique is the right one: by that definition Alphabet, Amazon and Meta would score 500–530; this is the base rate of any large company's Washington footprint, not a smoking gun. With criticism counted as a tie and no date cutoff, 459/533 is near-total by construction. The underlying spending is real and worth tracking; the headline number measures disclosure data, not influence.

## Meta allegedly seeded 82 TB of pirated books via Anna's Archive in largest known — 270 points

**270 points** · 100 comments · [tomshardware.com](https://www.tomshardware.com/tech-industry/artificial-intelligence/meta-allegedly-seeded-82-tib-of-pirated-books-via-annas-archive-in-largest-known-piracy-operation-lawsuit-claims-2-000-aws-servers-ran-torrents-for-21-months) · [HN discussion](https://news.ycombinator.com/item?id=50998128)

Tom's Hardware's article wouldn't render for us, so the numbers come from the filing it cites: plaintiffs' partial summary judgment motion (Doc 195, filed December 16, N.D. Cal., Judge Chhabria) in Chicken Soup for the Soul et al. v. Meta. The motion alleges Meta admits its engineers used BitTorrent to copy LibGen and Anna's Archive between October 2022 and June 2024, at one point on more than 2,000 AWS servers, on default settings — which means uploading. An expert calculates about 82 TiB uploaded against 333 TiB downloaded; plaintiffs say the exact figure is for trial, but "there is no dispute that it happened". They also allege Meta turned to Anna's Archive by late 2023 and torrented Z-Library, Internet Archive and DuXiu copies from April 2024.

Read the headline carefully: 82 TiB is upload traffic, not an 82 TB library, and "seeded" is a side effect of default BitTorrent settings. "Meta acquires Anna's Archive" is plaintiffs' language for downloading its collection. Everything here is a party's allegation in an MSJ, not a finding. The thread's mood, though, is noted: the same commenters who think training on pirated books is fine find it funny that the piracy itself is what the courts may punish.

## A simple shot shows promise to reverse osteoarthritis within weeks — 265 points

**265 points** · 68 comments · [colorado.edu](https://www.colorado.edu/today/2026/04/06/simple-shot-shows-promise-reverse-osteoarthritis-within-weeks) · [HN discussion](https://news.ycombinator.com/item?id=51002321)

A CU Boulder/CU Anschutz/CSU team under ARPA-H's NITRO program (up to $33.5 million) has animal data for two osteoarthritis approaches: a repurposed FDA-approved drug in a patented particle system injected into the joint, releasing intermittent bursts over months, and an engineered-protein cocktail that recruits the body's progenitor cells to patch cartilage and bone defects. Treated animals returned to healthy joints in 4–8 weeks; human cells from joint replacements showed a regenerative effect. The team moved to phase two.

Two caveats the headline skips. The article is from April 6, 2026 — eight months old, resurfaced — and the evidence is animals plus cell culture, not patients. Commenters guess the molecules (teriparatide plus TGF-β/SDF-1α), and one notes cartilage repair correlates poorly with pain relief: if it works at best like a long-lasting injection, it's still a win. "Reverse within weeks" is the university's press office talking.

## Git 2.98 — 263 points

**263 points** · 102 comments · [blog.github.com](https://blog.github.com/open-source/git/highlights-from-git-2-98/) · [HN discussion](https://news.ycombinator.com/item?id=50994523)

Git 2.98 is 707 non-merge commits from 161 contributors, and the version jumped from 2.56.1 to 2.98.0 deliberately: a signal that 3.0 is close. The 3.0 changes: SHA-256 as the default object format for new repositories, reftable as the default ref store, and Rust required to build from source. A v2.99.1 will carry bug fixes without the new defaults for stragglers. The performance feature is `transfer.connectivityCheck`: incremental mode compares each incoming commit's tree with its parents' and descends only into changed entries, so pushing two files into a 500K-file repo stops reading every directory. `auto` uses it up to 1,000 incoming commits.

Commenters focus on the migration pain: SHA-256 means rewriting history with `fast-export`, and tooling that assumes SHA-1 or reads refs from disk has to be tested. The renumbered release is a warning shot, not a feature. Run the read-only checks on your tooling now.

## I am not afraid for the future of mathematics — 261 points

**261 points** · 197 comments · [terrytao.wordpress.com](https://terrytao.wordpress.com/2026/12/20/ai-and-the-infinite-beach-of-mathematics/) · [HN discussion](https://news.ycombinator.com/item?id=50989626)

Terence Tao's blog, a guest post by Adam Larios (December 20): "AI and the Infinite Beach of Mathematics". The beach/tide-pool metaphor: humans explore; robots arrive and turn over bigger and bigger rocks; a 92-year-old boulder, the Navier–Stokes problem, "was solved" — Larios says the news was that OpenAI had "possibly cracked" the $1M Clay problem. He still isn't afraid, because the beach is infinite and human curiosity finds new realms.

The thread is less serene: a graduate student says the only honest reading is that genuine research will soon be done by machines; another says an infinite beach doesn't imply human work remains — if the ramp-up time to understand a result exceeds a lifetime, the job goes. Others note AI came out of mathematics, and humans still pick what to build. The premise itself is OpenAI's claim; our page has the GPT-Ada and Voyager announcements (in the table below) but no independent verification of a Navier–Stokes proof.

## Apple Container (2025) — 256 points

**256 points** · 69 comments · [github.com](https://github.com/apple/container) · [HN discussion](https://news.ycombinator.com/item?id=50999318)

Apple's `container` (launched June 2025, hence the "(2025)"): a Swift tool that runs Linux containers as lightweight VMs on Apple silicon, OCI-compatible with standard registries, built on the Containerization Swift package. Requires macOS 26 or later; `container system start`, then `container run --rm alpine echo hello`.

The thread is from people who have used it for real: fine for basic pull/build/run, bugs in image management and memory, no Docker Compose, and — the recurring complaint — no GPU/accelerator pass-through, which blocks local training. Virtio networking is a plus; some have replaced Docker for personal work. It's a plausible daily driver for CPU workloads and not a Docker drop-in until compose and accelerators land.

## A protein-folding expert would like a word with mathematicians — 250 points

**250 points** · 171 comments · [quantamagazine.org](https://www.quantamagazine.org/a-protein-folding-expert-would-like-a-word-with-mathematicians-20261214/) · [HN discussion](https://news.ycombinator.com/item?id=50991112)

Quanta Q&A (December 14) with Mohammed AlQuraishi, a protein-folding researcher whose field AlphaFold obsoleted in stages: 2018 (twice as accurate as the state of the art), then 2020 (90%+). He talks about interpretability, the front, and what doing science means when a lab with compute arrives from outside. His 2018 line is the pull quote: "we the people who have bet their careers on trying to obsolete crystallographers are now worried about getting obsoleted ourselves."

The thread's debate is whether the analogy to 2026 mathematics holds: structural biology is a narrow subfield, math is everything; or every computational biologist was already aiming at what AlphaFold did. Also asked: how much of biology can you get without experiments? The honest answer from the thread: not as much as the genome project promised.

## Free the Firmware — 241 points

**241 points** · 66 comments · [freethefirmware.org](https://freethefirmware.org/) · [HN discussion](https://news.ycombinator.com/item?id=50987260)

FreeTheFirmware.org wants reverse-engineered source code for firmware that shipped as a binary under a free software licence (GPL et al.) with no source. The legal argument: the licence already grants everyone the freedom to study, change and share the program, so decompiling is not the obstacle; naming functions, adding comments and publishing the result creates free source. Scope is only that case; non-free firmware would need clean-room work. It solicits candidate lists, disassemblers, hardware knowledge and editors, and it has a song.

The thread's field checks aren't kind: the list is alphabetical, starts with an ancient SCSI device, and its second entry was dropped from linux-firmware years ago; one commenter checked candidates and couldn't find the referenced licence files. Modern firmware is signed anyway, so this is a one-time exercise for old devices. The premise is sound; the evidence trail for each candidate has to be as strong as the licence claim or the project will die on bookkeeping.

## The Anti-Singularity — 238 points

**238 points** · 108 comments · [math.columbia.edu](https://www.math.columbia.edu/~woit/wordpress/?p=16057) · [HN discussion](https://news.ycombinator.com/item?id=50991498)

Peter Woit's Not Even Wrong (December 21): OpenAI's model reportedly found a proof of BSD and other results; then a theoretical-physics preprint, "A Frontier de Sitter model in M theory" (arXiv 2612.30255). Woit calls this trajectory an "anti-singularity of infinitely complicated and completely worthless pseudo-science" — his 25-year view of the string-theory landscape. He notes the whole thing is part of OpenAI's publicity campaign for GPT-Ada and the Voyager program, with Eva Silverstein and Nathaniel Craig in a promo video; an update concedes Craig's chiral lattice fermions paper is not pseudoscience.

Thread: the de Sitter construction targets the exact objection Woit has used against string theory, so it's awkward for him; Pauli's "not even right, not even wrong" gets quoted; Woit's bias is noted by several. The optimistic line: human physics was already heading there, AI accelerates it. Read it as a useful index of who is annoyed, not as a technical evaluation.

## Show HN: 600-1200x realtime TTS, 0.7 MB. Distilled KokoroTTS — 229 points

**229 points** · 52 comments · [mesmer.tools](https://mesmer.tools/free-tools/tts-generator) · [HN discussion](https://news.ycombinator.com/item?id=51000025)

Show HN: a browser TTS built on a distilled Kokoro. Ten voices; the "Heart" model is 930 kB (v3) or 578 kB (v4); claims 600–1200x realtime, 73x faster than Paradee v1.1 in the browser, 1326x realtime on one CPU core (Heart v4, pdn v3), 80x for the nine Phonon voices. Models are Apache-2.0, derived from Paradee-8M v1.1, which was distilled from Kokoro-82M; the engine and JS are Apache-2.0.

The thread's author says the last round on HN (item 50200372) was a hill-climb with Opus 5.5 that hit a floor; this time Neon got further. Someone wired it into speech-dispatcher, someone else made an RSVP reader. The performance numbers span different engines and hardware, so treat "600–1200x" as a family of results rather than one measurement.

## Portugal's largest bank shuts website and app after cyberattack — 228 points

**228 points** · 125 comments · [cgd.pt](https://www.cgd.pt/) · [HN discussion](https://news.ycombinator.com/item?id=50997270)

Caixa Geral de Depósitos, Portugal's largest bank (state-owned), had its website and app taken down after a cyberattack; cgd.pt returns Access Denied to us. Everything here is from the thread and the coverage it links.

The timeline is contested: one Portuguese commenter says CGD dated the incident to Sunday while press reported anomalies from Friday, so the disclosure waited until day three. SIBS, the separate company that runs most ATMs and payment terminals, says its services were unaffected. An ECB supervisory board member, Anneli Tuominen, separately advised households to keep some cash on hand, which the thread connects to EU guidance on 72 hours without help. None of that is technical detail; "cyberattack" against a bank could be ransomware, a DDoS smokescreen, or an outage with a comms plan.

## Rattle, Anthropic's new language: 70% from open source, under 6% net-new code? — 224 points

**224 points** · 90 comments · [garygitton.com](https://www.garygitton.com/notes/rattle-lineage-audit) · [HN discussion](https://news.ycombinator.com/item?id=51010508)

An audit of Anthropic's 13.28M-line Rattle repo: standard line counters see 1.05M lines of Rust because Rattle's file extensions are ignored; 57,870 regular files compared against 68 upstream repositories come out 70.3% open-source ports and formal specs, 29.7% newly generated proofs and tests. 6.61M lines are a Mathlib4 translation; 3.95M are the new proofs and tests. No GPL or AGPL files found; permissive ports sit in `third_party/` with their licences; the NOTICE file runs 1,725 lines. Updated Dec 22 after HN feedback separated the Mathlib figure.

The thread says what most engineers would: vendoring is normal, 1:50 own-to-dependency ratios are typical, and "copyright laundering" is courts' design, not a bug. The number that matters is the 29.7% — three million-odd lines generated in days. Whether or not the 70% finding surprises you, the scale is the story.

## Simulated Violin — 215 points

**215 points** · 48 comments · [virtu.is](https://www.virtu.is/p/simulated-violin) · [HN discussion](https://news.ycombinator.com/item?id=50988579)

A playable physical-model violin: strings, bridge and body solved into resonances with exact per-step solutions; 96,000 steps/sec, player movement 3,000/sec; no ML, no samples, no signal processing. The author calls it an experiment, not a performance, and ends with a plea to go hear live chamber music. There's a Bach solo Sonatas demo.

Commenters ask for the actual simulation or code and get neither, note the bow friction sounds crunchy at dynamics, and one suspects a generative model behind the curtain (though the lack of sample-based artefacts argues otherwise). A cello simulator with detailed left-hand physics is linked; the "no ML" framing is exactly why this hit the front page.

## Still on the page

137 of the 200+ stories were already in the archive. 22 moved by 20 points or more and none lost points. Every repeat is below, sorted by movement:

| Story | Last | Dec 22 |
| --- | --- | --- |
| [Opus 5.6 and Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) | 510 (12-21) | 1,280 (+770) |
| [Pi Roam](https://pi.dev/roam) | 503 (12-21) | 892 (+389) |
| [Google Antigravity on Android and iOS](https://antigravity.google/blog/antigravity-mobile/) | 211 (12-21) | 539 (+328) |
| [There's currently no reason to use Fable 5.2 or Opus 5.5](https://micjm.com/blog/fable-5-2-and-opus-5-5/) | 481 (12-21) | 662 (+181) |
| [OpenAI Voyager](https://openai.com/index/voyager/) | 459 (12-21) | 637 (+178) |
| [4k malicious agent skills on skills.sh deliver a Windows infostealer](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) | 213 (12-21) | 331 (+118) |
| [Goodbye, Anthropic](https://verne.sh/goodbye-anthropic/) | 1,671 (12-21) | 1,780 (+109) |
| [Darktable 5.8](https://www.darktable.org/2026/12/darktable-5.8.0-released/) | 217 (12-21) | 319 (+102) |
| [Not a great way for paying back what you learned from others](https://twitter.com/arthurmensch/status/2134902728568774739) | 1,270 (12-21) | 1,366 (+96) |
| [Brain adapts to robotic 'Third Thumb' almost instantly, study finds](https://www.cam.ac.uk/research/news/brain-adapts-to-robotic-third-thumb-almost-instantly-study-finds) | 277 (12-21) | 366 (+89) |
| [I hope Anthropic don’t bring an end to our luck](https://simmsreeve.com/blog/lucky/) | 835 (12-21) | 913 (+78) |
| [GPT‑Ada helps physicists make progress on decades-old problems](https://openai.com/index/gpt-ada-physics/) | 287 (12-21) | 360 (+73) |
| [Ask HN: So, where is all the improvement?](https://news.ycombinator.com/item?id=50993690) | 257 (12-21) | 325 (+68) |
| [Meta Spies on Muse Conversations](https://www.schneier.com/blog/archives/2026/12/meta-spies-on-muse-conversations.html) | 431 (12-21) | 498 (+67) |
| [Working on Servo and improving the web platform for everyone](https://blogs.igalia.com/mrego/working-on-servo-and-improving-the-web-platform-for-everyone/) | 391 (12-21) | 449 (+58) |
| [Block Anthropic traffic from your websites](https://github.com/LEXUGE/robotic) | 1,619 (12-21) | 1,655 (+36) |
| [Ask HN: What are your predictions for 2027?](https://news.ycombinator.com/item?id=50977627) | 753 (12-21) | 789 (+36) |
| [Formal Methods Theater](https://buttondown.com/hillelwayne/archive/formal-methods-theater/) | 351 (12-21) | 387 (+36) |
| [EY study finds AI value is lost where work hasn’t been redesigned](https://www.ey.com/en_gl/newsroom/2026/12/ey-study-finds-ai-is-everywhere-but-value-is-lost-where-work-hasnt-been-redesigned) | 308 (12-21) | 342 (+34) |
| [It's already too late](https://geohot.github.io//blog/jekyll/update/2026/12/20/its-already-too-late.html) | 888 (12-21) | 919 (+31) |
| [Unexpected goal drift during use of an internal model](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/) | 554 (12-21) | 582 (+28) |
| [Yubikey-Agent, Now with Post-Quantum SSH Keys](https://words.filippo.io/yubikey-agent-pqc/) | 205 (12-21) | 232 (+27) |
| [Anthropic's developer backlash has officially broken a GitHub record](https://twitter.com/hanoverr56/status/2134663585133412667) | 566 (12-21) | 585 (+19) |
| [Internet Friends](https://xkcd.com/3338/) | 3,390 (12-21) | 3,408 (+18) |
| [Cloudflare blocks users who try to avoid being fingerprinted](https://lemmy.ml/pictrs/image/62b066e7-d3b4-43c0-b8a2-b4b4f6d5fe2f.jpeg) | 774 (12-21) | 791 (+17) |
| [Japan's smartphone act at one year: app fees fall, 4% switched browser or search](https://tokyobrief.com/articles/japan-smartphone-act-one-year-app-fees-choice-screens) | 291 (12-21) | 307 (+16) |
| [Anthropic is becoming one of the greatest threats to scientific freedom](https://twitter.com/mark_k/status/2134189805395120497) | 2,923 (12-21) | 2,937 (+14) |
| [Anthropic's Endgame: AI Guardrails Enforced by Law, Verified by Cryptography](https://danclark.org/blog/anthropic-verified-ai-guardrails) | 592 (12-21) | 605 (+13) |
| [Own Your Phone](https://www.ownyourphone.org/) | 2,036 (12-21) | 2,048 (+12) |
| [Tell HN: Opus 5.5 refuses to work on any “biology-adjacent” code](https://news.ycombinator.com/item?id=50968353) | 1,877 (12-21) | 1,889 (+12) |
| [Tell HN: LinkedIn is resorting to fraud to sell premium](https://news.ycombinator.com/item?id=50968901) | 861 (12-21) | 873 (+12) |
| [I got a live feed of everyone's Gemini chat titles](https://paul.koeck.dev/writeups/gemini-chat-titles) | 841 (12-21) | 850 (+9) |
| [TypeScript's new Content Mapper API is a big deal](https://colinhacks.com/essays/typescript-content-mappers) | 571 (12-21) | 580 (+9) |
| [US found forever chemicals, sewage sludge in milk, beef; downplayed risk](https://apnews.com/article/forever-chemicals-investigation-4645c8ca5a52ea82419a0a3601027388) | 369 (12-21) | 378 (+9) |
| [The end of Anna's Archive](https://annas-archive.gl/) | 4,033 (12-21) | 4,041 (+8) |
| [MIT + NO CLAUDE License (MITNC-1.0)](https://github.com/the-shop/mitnc) | 2,146 (12-21) | 2,154 (+8) |
| [Mistral 5 Architecture Notes](https://sebastianraschka.com/blog/2026/mistral-5-architecture-notes.html) | 589 (12-21) | 597 (+8) |
| [ADHD Simulator](https://www.straitstimes.com/multimedia/graphics/2026/12/how-adhd-feels/index.html) | 402 (12-21) | 410 (+8) |
| [The Load Choker: An Australian Invention That Makes Tie-Down Faster and Safer](https://www.core77.com/posts/145995/The-Load-Choker-An-Australian-Invention-That-Makes-Tie-Down-Faster-and-Safer) | 254 (12-21) | 262 (+8) |
| [Rome: Rise and Fall – A new C64 strategy game](https://windigoproductions.itch.io/rome-rise-and-fall) | 240 (12-21) | 248 (+8) |
| [Anna's Archive Torrent Swarm Triage](https://project-elyx.github.io/ATor/) | 1,488 (12-21) | 1,495 (+7) |
| [Don't pay Claude API rates](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html) | 984 (12-21) | 991 (+7) |
| [Wix refunded my com domain transfer, locked my account, and now claims ownership](https://news.ycombinator.com/item?id=50962809) | 1,184 (12-21) | 1,190 (+6) |
| [Show HN: A web browser for going down rabbit holes](https://news.ycombinator.com/item?id=50975131) | 477 (12-21) | 483 (+6) |
| [We Still Need to Memorise](https://www.dcaulfield.com/memorisation-chatgpt) | 341 (12-21) | 347 (+6) |
| [It took me 13 years to build a successor to Excel VBA](https://www.xlwings.org/blog/it-took-me-13-years-to-build-a-vba-successor) | 225 (12-21) | 231 (+6) |
| [1Password to stop using Linux devices after fake job interview led to breach](https://www.theregister.com/security/2026/12/18/1password-to-ditch-corporate-linux-devices-after-bogus-job-interview-led-to-breach/5317662) | 470 (12-21) | 475 (+5) |
| [Gitlab.com now supports post-quantum SSH keys](https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/) | 319 (12-21) | 324 (+5) |
| [Hacks went exponential in 2026 – CVEs hit a 32x pace](https://www.petervijeh.com/projects/hacks-and-outages) | 245 (12-21) | 250 (+5) |
| [Show HN: Tiny Camera with Lidar and SLAM for drones and robots](https://mightycamera.com/pro) | 227 (12-21) | 232 (+5) |
| [Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research) | 823 (12-21) | 827 (+4) |
| [Muse Glimmer 1.5](https://dev.meta.ai/models/muse-glimmer) | 776 (12-21) | 780 (+4) |
| [GTA VI Now Playable at 30 FPS on Linux](https://portwatch-vi.xyz/) | 726 (12-21) | 730 (+4) |
| [Reflections on xkcd's “Internet Friends”](https://www.standingpad.org/posts/2026/12/reflections-on-xkcd-s-internet-friends/) | 581 (12-21) | 585 (+4) |
| [British tax agency was hacked and never told 8.5M people their data was stolen](https://therecord.media/british-tax-agency-hacked-and-never-told-victims) | 539 (12-21) | 543 (+4) |
| [What code looks like when you're blind](https://quin.fyi/posts/what-code-looks-like.html) | 512 (12-21) | 516 (+4) |
| [IP address retention by ISPs approved in Germany](https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328) | 511 (12-21) | 515 (+4) |
| [Cyberpunk 2077 playable at 70fps on Linux on M5 Max MacBook](https://weirdware.io/aurora/cyberpunk-performance.html) | 446 (12-21) | 450 (+4) |
| [Woman experienced 'hibernation-like' state in winter for more than 30 years](https://www.theguardian.com/science/2026/dec/18/woman-hibernation-syndrome-winter) | 436 (12-21) | 440 (+4) |
| [Claudnt: A chatbot that refuses every request](https://www.daniellitt.com/research-preview/) | 393 (12-21) | 397 (+4) |
| [40C3 – Schedule Calendar](https://fahrplan.events.ccc.de/congress/2026/fahrplan/) | 281 (12-21) | 285 (+4) |
| [Eating blueberries increases blood flow to brain regions linked to cognition](https://www.kumc.edu/about/news/news-archive/blueberries-brain-health.html) | 260 (12-21) | 264 (+4) |
| [Tell HN: Canada just passed privacy-destroying Bill C-22, companies are leaving](https://news.ycombinator.com/item?id=50927980) | 2,511 (12-21) | 2,514 (+3) |
| [Bill C-22's passage is a generational mistake](https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake) | 1,657 (12-21) | 1,660 (+3) |
| [AI undermines decades of research on effective problem solving](https://www.fast.ai/posts/2026-12-09-problem-finding/) | 632 (12-21) | 635 (+3) |
| [The wastefulness of tech](https://tadaima.bearblog.dev/buy-buy-buy-consume-consume-consume/) | 463 (12-21) | 466 (+3) |
| [Bongo Cat](https://bongo.cat/) | 423 (12-21) | 426 (+3) |
| [Show HN: 107.9 tok/s on one RTX 3090 with Mistral 5 Nano (95B)](https://github.com/V3sr/chonk.cpp) | 421 (12-21) | 424 (+3) |
| [My first hardware project in Shenzhen](https://livingmechanisms.com/blog/piaf-in-shenzhen/) | 373 (12-21) | 376 (+3) |
| [Mistral 5 Nano and Flash](https://mistral.ai/news/mistral-5/) | 1,695 (12-21) | 1,697 (+2) |
| [Long Live Anna's Archive](https://murugappan.com/long-live-annas-archive/) | 1,292 (12-21) | 1,294 (+2) |
| [We call upon Congress to protect open source and open-weight A.I.](https://openintelligence.foundation/protect-open-models/) | 1,245 (12-21) | 1,247 (+2) |
| [Windscribe Is Leaving Canada](https://windscribe.com/blog/windscribe-is-leaving-canada/) | 896 (12-21) | 898 (+2) |
| [Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) | 827 (12-21) | 829 (+2) |
| [Anthropic's Rattle Language](https://github.com/anthropics/rattle) | 811 (12-21) | 813 (+2) |
| [NoModem – LTE on a $5 ESP32-S3: no modem chip, no SIM card](https://github.com/jonathanmuller/NoModem) | 725 (12-21) | 727 (+2) |
| [GPT‑Live‑1.2 with full-duplex video](https://openai.com/index/introducing-gpt-live-1-2/) | 480 (12-21) | 482 (+2) |
| [Ask HN: How can one help improve open models?](https://news.ycombinator.com/item?id=50960937) | 450 (12-21) | 452 (+2) |
| [City Wikis could make the internet kinda fun again](https://weirdgloop.org/blog/i-think-city-wikis-could-make-the-internet-kinda-fun-again) | 371 (12-21) | 373 (+2) |
| [Swarmholler: Search Anna's Archive and other book and paper catalogs offline](https://github.com/emberian/swarmholler) | 366 (12-21) | 368 (+2) |
| [The Future of Libjpeg-Turbo](https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959) | 345 (12-21) | 347 (+2) |
| [Notes from atop the A.I. summit](https://idlewords.com/2026/12/notes_from_atop_the_ai_summit.htm) | 330 (12-21) | 332 (+2) |
| [What's using all my System Data on iOS?](https://sebastian.io/blog/tracking-ios-storage-system-data) | 314 (12-21) | 316 (+2) |
| [Ubiquiti Introduces UniFi Remote and Hardware KVM](https://blog.ui.com/article/introducing-unifi-remote) | 307 (12-21) | 309 (+2) |
| [3FS: High Performance Distributed Filesystem](https://github.com/deepseek-ai/3fs) | 294 (12-21) | 296 (+2) |
| [SoCal cop tracked wife with Flock cameras for 2 years, prosecutors say](https://www.latimes.com/california/story/2026-12-18/newport-beach-police-officer-tracked-ex-wife-daughter-flock-cameras-prosecutors-allege) | 254 (12-21) | 256 (+2) |
| [A 17 year old macOS bug](https://blog.yossarian.net/2026/12/20/a-17-year-old-macos-bug) | 246 (12-21) | 248 (+2) |
| [USB Lidar](https://github.com/RemiFM/USB-LiDAR-VL53L9) | 244 (12-21) | 246 (+2) |
| [Run Gemma 4 faster on desktop with new LiteRT accelerators](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/) | 238 (12-21) | 240 (+2) |
| [The Missing IBM Slides](https://mylesmarino.com/posts/ibm) | 228 (12-21) | 230 (+2) |
| [Go 1.28 Release Candidate is released](https://go.dev/doc/go1.28) | 226 (12-21) | 228 (+2) |
| [Mathocalypse Tracker](https://defensesindepth.bio/mathocalypse-tracker/) | 214 (12-21) | 216 (+2) |
| [Formally Verifying Signal's Security at the Machine-Code Level](https://arxiv.org/abs/2612.26424) | 211 (12-21) | 213 (+2) |
| [Goodbye Electron: Native desktop and web on Rune](https://opencode.ai/changelog/v2.6.0) | 1,040 (12-21) | 1,041 (+1) |
| [Ask HN: Google disabled my company's billing mail out of the blue](https://news.ycombinator.com/item?id=50936177) | 778 (12-21) | 779 (+1) |
| [Claude Conjectures](https://www.anthropic.com/conjectures) | 677 (12-21) | 678 (+1) |
| [Opensky – Open-source alternative to OpenAI Skydive](https://github.com/saadkamal/opensky) | 614 (12-21) | 615 (+1) |
| [Three bugs in Anthropic's verified Rattle parser](https://modulovalue.com/blog/bugs-in-a-verified-parser/) | 584 (12-21) | 585 (+1) |
| [Gmail "Send as" for third-party accounts is staying](https://support.google.com/mail/answer/17101213?hl=en) | 514 (12-21) | 515 (+1) |
| [Show HN: I'm 80 and built a wisdom playground with AI](https://wisdomtable.ai/) | 510 (12-21) | 511 (+1) |
| [Volumetric clouds in WebGL 2, rendered in real time in the browser](https://cloud-lab-lovis.vercel.app) | 494 (12-21) | 495 (+1) |
| [Keycloak authentication bypass/account takeover vulnerability](https://nvd.nist.gov/vuln/detail/cve-2026-127227) | 475 (12-21) | 476 (+1) |
| [Ask HN: Should HN have its own /meet page?](https://news.ycombinator.com/item?id=50950472) | 386 (12-21) | 387 (+1) |
| [The rank conjecture of Birch and Swinnerton-Dyer for elliptic curves over Q](https://www.alphaxiv.org/abs/2612.birch-and-swinnerton-dyer-rank-conjecture) | 384 (12-21) | 385 (+1) |
| [“Reject all” didn’t stop tracking on popular websites where the click worked](https://opendingo.com/research/2026-11-popular-websites) | 381 (12-21) | 382 (+1) |
| [Immich v4.0](https://immich.app/blog/v4.0.0-release) | 356 (12-21) | 357 (+1) |
| [Contabo got pwned. How bad is it? They'd like to know too](https://chalmovsky.com/posts/contabo) | 328 (12-21) | 329 (+1) |
| [Pangram Bounty Claimed](https://www.pangram.com/blog/false-positive-bounty-update-2026) | 324 (12-21) | 325 (+1) |
| [Elliptic Curve Discrete Logarithms in L[1/2] Time](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) | 311 (12-21) | 312 (+1) |
| [CVE-2026-128988: PHP shell escaping bypass legacy charsets – command injection](https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp) | 258 (12-21) | 259 (+1) |
| [FLAME: Modified LAME MP3 encoder](https://github.com/marcoarment/flame) | 250 (12-21) | 251 (+1) |
| [BX3D Engine for NES](https://www.bxfoundry.com/bx3d/) | 234 (12-21) | 235 (+1) |
| [What Happened to 3dfx](https://dfarq.homeip.net/why-3dfx-failed-in-the-year-2000/) | 216 (12-21) | 217 (+1) |
| [Ask HN: What is the point of LICENCE in the AI age?](https://news.ycombinator.com/item?id=50954030) | 200 (12-21) | 201 (+1) |
| [Rtings discovers TV firmware mentioning their name, used to cheat during testing [video]](https://www.youtube.com/watch?v=1Lka-hNXP74) | 1,033 (12-21) | 1,033 (+0) |
| [Unshredding the Epstein Files](https://thijs.net/posts/epstein-files-unshredded) | 951 (12-21) | 951 (+0) |
| [The Hacker News community in your city](https://meet.hn) | 875 (12-21) | 875 (+0) |
| [Tell HN: Opus5.5 safeguards trigger when asking about Huawei GPU, local models](https://news.ycombinator.com/item?id=50933107) | 759 (12-21) | 759 (+0) |
| [Linux privilege escalation on every kernel from v4.20](https://seclists.org/oss-sec/2026/q4/1214) | 669 (12-21) | 669 (+0) |
| [Google to pay $1B, let schools opt out of AI mode in FTC settlement](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/) | 627 (12-21) | 627 (+0) |
| [Google Search now forcing login after 30 results](https://www.seroundtable.com/google-search-login-30-results-42783.html) | 582 (12-21) | 582 (+0) |
| [Tapping Don't Allow did not stop an app from accessing camera in iOS](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) | 577 (12-21) | 577 (+0) |
| [1Password autofill leaked name, email and partial card numbers](https://www.terra.security/blog/1leak-1password-autofill-leak) | 576 (12-21) | 576 (+0) |
| [Magnolia, a free post-quantum CA operated in Europe](https://blog.magnolia-ca.eu/hello/) | 553 (12-21) | 553 (+0) |
| [Lies, damned lies, and AI benchmarks](https://hamel.dev/blog/posts/benchmarks/) | 551 (12-21) | 551 (+0) |
| [AI attack tools are making margin calls on tech debt](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/) | 525 (12-21) | 525 (+0) |
| [Micron and Apple expand partnership with American-made memory](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) | 523 (12-21) | 523 (+0) |
| [UK House of Lords to be scrapped in Burnham's 10-year plan](https://www.bbc.co.uk/news/live/c6n4e8gd77yrt) | 464 (12-21) | 464 (+0) |
| [New versions of CockroachDB are going to be closed source](https://www.cockroachlabs.com/blog/source-code-protection/) | 463 (12-21) | 463 (+0) |
| [Redis confirms breach: 8.4 MB of backups from 26 customer databases taken](https://redis.io/blog/security-incident-redis-development-systems-122026/) | 435 (12-21) | 435 (+0) |
| [AI was cheap until we couldn't work without it](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/) | 416 (12-21) | 416 (+0) |
| [Redis confirms GitHub breach: Hijacked accounts hit signing key](https://knoxcall.com/blog/article/redis-github-breach-package-signing-key) | 359 (12-21) | 359 (+0) |
| [UWS woman still lives with 2 turtles she saved from soup in 1975](https://www.westsiderag.com/2026/12/07/uws-woman-saved-2-turtles-from-becoming-soup-at-citarella-in-1975-51-years-later-they-still-live-with-her) | 309 (12-21) | 309 (+0) |
| [Open-source ~30 MB Go alternative to OpenAI Skydive](https://github.com/web-casa/divemakeup) | 302 (12-21) | 302 (+0) |
| [Evolving a Coding Font for Astigmatism](https://healeycodes.com/evolving-a-coding-font-for-astigmatism) | 289 (12-21) | 289 (+0) |
| [Decoupling the Unix Dynamic Linker from the C Library](https://arxiv.org/abs/2612.23815) | 247 (12-21) | 247 (+0) |
| [Muse Ember 1.1](https://dev.meta.ai/models/muse-ember) | 228 (12-21) | 228 (+0) |

## Throughline

The refusal wave is no longer about a safety claim people can evaluate; it is an access-control product with no appeal. Anthropic's December 18 policy (pretraining data, tokenizers, architectures, optimizers, scaling) showed up today as a refused tokenizer (2,801 points, the top story), a refused XSS audit on the user's own site, refused family trees, refused arithmetic-geometry questions with a silent downgrade to 5.5, and a data-retention switch that turns off ZDR for the strongest model. The same reflex is at OpenAI: Astra refusing to integrate working code into a SAT solver. Every refusal is a sales pitch for someone else — Mistral Discovery's "no proprietary oracle", Kimi's Flash weights on Ascend, DeepSeek at 1/50th the cost, and a thread of developers describing model portfolios and homegrown harnesses. The irony is that the withheld capabilities (a BPE trainer, a patch for a self-found bug) are the ones that make the tools safe to use.

The second argument is about who gets to read what. commontraces asks developers to publish CC0 agent traces because open-weight labs lack real sessions; an essay says keep the subscription and share traces rather than cancel. Meanwhile the Meta filing puts 82 TiB of uploads next to 333 TiB of downloads from LibGen and Anna's Archive over 20 months on 2,000 servers. Rattle's audit says 70% of a brand-new 13M-line language is ports of open material, and Free the Firmware proposes decompiling what already carries a free licence. MITNC-1.0 and the billion-point "block Anthropic" repo are the same fight from the licence side. Data provenance is now the whole ballgame.

The third thread is that the front page noticed itself. "Ask HN: any way we could have an additional, non-AI frontpage?" drew 1,213 points and 531 comments, almost all about AI, while the top 171 stories are dominated by one company's policy changes in a dozen variations. Underneath: Starship's first double catch, Git 2.98's jump to 3.0, Apple's container tool, a free MiFID II price API, heat pumps with local APIs, a 930 kB TTS, a violin built from physics, and a paper about endometriosis behaving like cancer. The page isn't short of non-AI stories. It's short of ways to see them.
