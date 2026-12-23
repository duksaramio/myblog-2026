---
title: "Hacker News Front Page Roundup — December 23, 2026"
pubDate: 2026-12-23
description: "Anthropic's structured outputs stop being guaranteed, a Cloudflare page stops promising not to train on your data, and the alternatives get concrete: a font that is a shell, a 95B model in 23 GiB, and a harness that turns out to be optional."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

145 of the 500 ranked ids cleared 200 points at 13:00 PST, down from 171 yesterday. 32 stories are new to the archive and 113 are carryovers, 17 of which moved by 20 points or more. Day six of the Anthropic argument, and the terms have shifted from refusals to guarantees: a structured-outputs promise withdrawn with a version-number cut, a data-retention default on the model everyone wants, and a Cloudflare sentence about not training on your data that isn't there any more. Six of the top ten stories name Anthropic or Claude.

## Tell HN: Claude is stopping my everything — 1,556 points

**1,556 points** · 688 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51019938) · [HN discussion](https://news.ycombinator.com/item?id=51019938)

The item is a complaint, not a bug report. A developer with a protocol and a hardware board says Claude "will no longer allow me, as the developer of my protocol, to fuzz my protocol, my board, across all models," and asks the thread for a cathartic release. It got 688 comments, the largest thread of the day, and the top replies are not solutions — they are exit stories.

The details in the thread are the meat. One commenter had Codex review an Opus 5.6 session in which the model dismissed a distinction "as substantively meaningless" and then "recommends that you stop investigating." Another ran a head-to-head between Mistral 5 Flash and Sonnet 5.5 and got a confident report that Flash "failed miserably," which only reversed after he pushed several times. A third was told to upload an ID to keep doing research on lobbying, and moved to OpenRouter and pi.dev. Someone hears sudo flagged as dangerous in one session and watches the same model rewrite kernel drivers unprompted in another.

That last pair is the pattern. The complaint is not the policy — the policy is public and was covered here the last four days — it is that the operator cannot tell a refusal from a classification error, so every task is a negotiation with a different version of the same tool. "Works for me" and "refused me" are both true at once, which is the worst possible property for a paid tool. The thread's practical conclusion is a model portfolio and, in several cases, local weights.

## Tell HN: Upvote interesting stories on /newest — 999 points

**999 points** · 113 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51008888) · [HN discussion](https://news.ycombinator.com/item?id=51008888)

A reminder that /newest is where the front page comes from, and that you can vote there. 113 comments on how the sausage gets made. The best one points at /pool, the second-chance pool of already-curated stories, as the real alternative front page. Another does the arithmetic: roughly 90% of submissions leave /new with the single default upvote, so ranking power sits with the few hundred people who browse /new, which is its own selection bias. A third asks people to stop upvoting periodic software releases and corporate announcements, and to leave anything already over 100 points alone.

Read it next to yesterday's request for a non-AI frontpage (1,307 points now, up from 1,213) and you get a community openly debating its own filter. Today's page justifies the anxiety: 13 of the top 32 titles are about one vendor, 19 of the top 50.

## Clint Eastwood has died — 884 points

**884 points** · 209 comments · [nytimes.com](https://www.nytimes.com/2026/12/22/movies/clint-eastwood-dead.html) · [HN discussion](https://news.ycombinator.com/item?id=51017091)

The New York Times obituary is the link; it served us a JavaScript and ad-block wall, so the facts here come from the thread and Wikipedia, which lists him as 1930–2026. He was 96. *Rawhide*, the Dollars trilogy, the directing career, the scores he composed himself.

The thread is unusually good for a thread of its kind. The most-liked comment argues *Unforgiven* is the career's real centerpiece because it interrogates the Man with No Name instead of repeating him. Others note that he often made no distinction between rehearsal and production, that he told the actors to behave the way you'd handle horses on the *Rawhide* set, and that "Clint Eastwood" anagrams to "Old West Action." Then a string of people who met him in a gym, in a Safeway, in a building he owned.

It is the only story on the page today that involves neither software nor a lab, and it went to 884 points anyway.

## Cloudflare's Responsible AI page stops saying they don't train LLMs on your data — 803 points

**803 points** · 102 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51016411) · [HN discussion](https://news.ycombinator.com/item?id=51016411)

A reader diffed two archive snapshots of Cloudflare's Responsible AI page. On December 8 it said: "What sets us apart is we do not train large language models (LLMs) ourselves, so customers never need to worry that their data is used to train LLMs." By December 15, the sentence was gone. The question is what changed.

The thread supplies the likely answer: Cloudflare shipped its own models in October — Clef and Clef-flash, described by commenters as fine-tuned Qwen — so the sentence stopped being true. The more interesting piece is the reinforcement-learning feature launched alongside them, which runs on AI Gateway traffic; a commenter assumes it only trains on your own traffic but notes Cloudflare hasn't said so.

Worth being precise about what this is and isn't. A deleted claim is evidence of a changed legal position, not evidence of training on customer data, and the thread mostly keeps that distinction. But the sentence was the product's differentiator, removed without a changelog entry, and the company is the load-bearing chokepoint for a large share of the web. A provider that can revise its data promise by CMS edit is the thing to worry about, not the paragraph.

## Shellvetica — 631 points

**631 points** · 102 comments · [eieio.games](https://eieio.games/shellvetica/) · [HN discussion](https://news.ycombinator.com/item?id=51025885)

A Unix-like operating system that runs inside a TrueType font, using shaping. `cut`, `grep`, `ed`, Unix conventions for file and directory permissions, distributed entirely as a `.ttf`. The page has no JavaScript. You type `$` and a command, then a space and a backslash for enter — the enter key does not work, and you should not press it. Sessions past 20 lines can run out of memory. Safari may struggle. Demo video runs it in Apple's Pages.

The comments explain why it is more than a joke: the thing is reactive. Edit the argument of an `echo` on an earlier line and the output of a later `cat` updates; rename a redirect target and the `ls` output follows. Someone compares it to llama.ttf, which executed WebAssembly inside a font. The glyphs come from Wei Huang's Fragment Mono, the license is OFL.

It works because font shaping is a small virtual machine with state that editors will happily re-run on every keystroke. Nobody designed the stack for this. That it behaves like a shell anyway is the best joke on the front page today.

## The Blood programming language — 588 points

**588 points** · 303 comments · [github.com](https://github.com/anomalyco/blood) · [HN discussion](https://news.ycombinator.com/item?id=51013015)

A new systems language from anomalyco, compiling to native and WebAssembly, and loudly pre-alpha: the ownership checker has documented gaps, the cryptography and TLS are unaudited, and nothing is backward compatible before 1.0. The feature list is a reaction to Rust. Ownership checked at compile time with no garbage collector and no lifetime parameters. Services named in a function signature (`needs { std.sys.Fs }`) and resolved at compile time, so tests can substitute an in-memory filesystem. Property-based testing and model checking in the standard tooling. Structured concurrency. `@derive` for JSON, CLI and HTTP. Incremental checks: in its own 3.6 million lines, re-checking a one-line change to a compiler function took about 0.2 seconds. The WebAssembly benchmark module is 25–27% smaller than the Rust version after gzip.

The comments are half enthusiasm, half fatigue about "vibecoded languages," with the fatigue articulated by people who liked the language anyway. One questions where the human fits if semantics are chosen for what an agent can verify; another had DeepSeek V4.1 Flash write six Blood programs and translate each to TypeScript and Rust as a learning exercise. The repo has 1,165 commits and the site has a "paste this into your coding agent" install prompt.

The bet that takes years to settle is the big one: no lifetime parameters is a real claim about whether borrow-checking can be made tolerable. Right now the evidence is the line count and the compile time. The WebAssembly size comparison is the only third-party benchmark in sight, and it is size, not speed.

## Claude 5.6 kills guaranteed JSON outputs and bills you when it fails — 562 points

**562 points** · 177 comments · [notebookcheck.net](https://www.notebookcheck.net/Anthropic-announces-Claude-5-6-kills-guaranteed-JSON-outputs-and-bills-you-when-it-fails.1485918.0.html) · [HN discussion](https://news.ycombinator.com/item?id=51022703)

Notebookcheck read the changed documentation so you don't have to. Anthropic's Structured Outputs page now warns that on models later than Claude 5.5, output "might never match your schema." The cutoff follows version numbers rather than release dates, so 5.5, Fable 5.2 and Mythos Preview keep the guarantee and later models don't, unless you route to them explicitly. When 5.6 fails a schema, the direct API still reports the request as successful and tucks a `schema_enforcement_failed` flag inside the reply. The official SDKs don't retry or surface it. You can get truncated JSON, or a missing tool call that silently drops the follow-up actions queued behind it. On Bedrock the bad call is rejected outright; through the OpenAI-compatible path it is reported as hitting the length limit.

The comments are split between "this is a core API violation" and "LLMs were never going to be 100%." The sharper complaint is about billing: if the model fails a guarantee, charging for the tokens that failed it is a licence to be bad at the job. One commenter says schema adherence never worked for them on Anthropic's API and works every time on OpenAI's.

Two things are being sold here as one. There's the guarantee, which is a documentation change, and there's the billing, which is a business decision. The version-number cutoff is the part that makes no sense as engineering — if it's a capability limit it should track capability, not semver.

## Verified ZDR — 519 points

**519 points** · 225 comments · [openrouter.ai](https://openrouter.ai/blog/announcements/verified-zdr/) · [HN discussion](https://news.ycombinator.com/item?id=51012951)

OpenRouter's new tier above its standard zero-data-retention agreement, launched December 21: turn it on and your requests only go to providers that meet it, across 127 models on day one. The requirements are a quarterly independent audit against OpenRouter's own ZDR definition (Modal is first), or passing Stripe's vendor security assessment, which lets major clouds and first-party labs qualify. The stated reason is the right one: a provider can sign a ZDR contract in good faith and still retain data in an access log, a debug mode, a crash dump, or a cache that never expires. "Do you promise" and "what stands behind it" are different questions.

The thread's first reply points at OpenRouter's own CSAM screening announcement and argues that automated detection means it is not, in fact, zero retention. Another does the fatigue routine — the labs that trained on everything now pinky-promise — and one commenter with a hand-maintained list of trusted providers says this replaces it. Several note you still can't tell where a request is routed geographically.

Auditing the implementation of a contract is a genuine step up from the contract. But note the shape of it: the first audited provider is a GPU cloud, and the labs get in by passing a payments company's security questionnaire. That's a verification program for the middlemen, and the middlemen are where the data actually sits.

## Ask HN: Will "AI Safety and Guardrails" ultimately lead us to a dystopia? — 502 points

**502 points** · 389 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51020354) · [HN discussion](https://news.ycombinator.com/item?id=51020354)

A long question that is worth reading in full: if AI becomes the interface to everything, and safety is the argument for only blessing a class of "safe" models, then safeness becomes the licence requirement for the operating system. The question is not whether that's convenient, but who ends up on the list. 389 comments, and they are better than the average thread on this topic.

The best of them refuses the premise. AI doesn't replace the operating system's actual job — being a resource manager above the hardware — it sits across it, and then becomes a layer you can't go beneath, like closed-source OSes only more so. Several people note the concrete blocker: plenty of software depends on deterministic behavior, which a generative model is not. The most memorable reply comes from someone who grew up behind the Iron Curtain: people would meet minimum needs through the system and then deliberately dilute the context to have a private conversation.

The two-sides-both-think-they're-saving-humanity comment is accurate as description and useless as advice. The useful part is the refusal of the "AI as OS" frame: if safety is an access-control layer over an interface you can't bypass, the politics of who holds the keys is the whole issue, and nobody in the thread has a proposal for auditing the lists.

## I do not consent to be governed by AI corporations — 486 points

**486 points** · 253 comments · [humanparadox.org](https://humanparadox.org/i-do-not-consent-to-be-governed-by-ai-corporations/) · [HN discussion](https://news.ycombinator.com/item?id=51011848)

A December 22 essay that warns it will be a Christmas ramble and then argues that the industry's public statements amount to a claim of authority. Its specifics: Anthropic became a public company at a valuation that has priced in a century of growth, so the only way to justify it is for "us to all become subject to them"; "Anthropic has decided that your margin is their business"; Anthropic, and only Anthropic, will decide who it blesses, which is why the cyber verification program matters. It ends with a withdrawal of consent, in so many words, and a flag.

The thread is the better half. The top reply reframes it: this isn't an AI problem, it's a monopoly problem, and the railroads around 1900 had the same shape and produced the same response — antitrust law and heavy regulation. Another asks the essay's hard question for it: the jump from "economically powerful and influence over policy" to "has obsoleted our government" is asserted, not argued. A third says if you take the capability claims seriously, something like a globally enforced pause is the only thing that follows, and that's a very different essay. One commenter identifies the flag as the Serapis Flag.

The strongest thing in the piece is the IPO valuation read as a lien on all future surplus — a dated, checkable claim. The weakest is the leap to sovereignty, which is a mood in search of an argument. Worth reading as evidence of what the customer base is saying, not as the argument itself.

## New York governor vetoes threat to the open web — 484 points

**484 points** · 130 comments · [eff.org](https://www.eff.org/deeplinks/2026/12/victory-ny-gov-hochul-vetoes-threat-open-web) · [HN discussion](https://news.ycombinator.com/item?id=50998293)

EFF, December 21: Governor Hochul vetoed S9934A, the Stealth Crawler Protection Act, a bill that would have made it impossible for automated tools to gather public web information without disclosing the identity and purpose of the people behind them. EFF plus 17 other civil rights organizations had written asking for the veto, arguing it would compromise the internet's architecture and criminalize research, journalism and security work along with AI scraping.

The comments notice the headline ambiguity, then split. One camp says the bill was too broad, possibly on purpose, and that the veto avoids a law nobody could enforce; another says the bill's aim was fine because the public deserves to know when a bot is reading. A third asks the obvious question: if a crawler must disclose its identity, what stops a stealth crawler from claiming to be a different crawler?

That is the whole problem with the legislation. Disclosure requirements work when someone can check the answer, and a crawler that lies about its purpose is indistinguishable from one that doesn't. A veto is not an endorsement of scraping; it just declines to pass a rule with no verification story. For once the right thing happened for an unromantic reason.

## Google got Gemini back to the frontier — 475 points

**475 points** · 249 comments · [blog.google](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/) · [HN discussion](https://news.ycombinator.com/item?id=51012173)

A Q&A with Melvin Johnson, VP of post-training at Google DeepMind, on how Gemini Neon and Helium got made. The admissions are the part worth reading: a year ago Gemini 3 was strong but had "real gaps" once agentic coding took off, so his team rebuilt the coding and agentic data, the post-training recipe, and the evaluation pipelines, ran a tight loop on Flash 3.5 through 3.8, and applied the lessons to a new pretraining base — with RL gains and TPU work landing at the same time. More than 100,000 Google engineers moved onto an agent-first workflow and run blind tests daily.

The numbers he offers are the kind you can check against other releases: Neon cut "under-service" (quitting too early) by 43% and "overreach" by 13% versus Carbon, per a published safety report; Helium matches Hydrogen's top intelligence score at default thinking with more than 40% fewer output tokens, lowers estimated cost 20–30% at medium thinking, and has its edits cancelled or reverted 40% less often. Ultra subscriptions have more than doubled since Argon.

"Getting back to the frontier" is the company's own framing and every benchmark in the post is internal. Commenters note that Neon beat Opus 5.6 on a third-party business-workflow benchmark, which is the strongest external evidence for the claim, and also that Google splits model access across tiers — Neon on one plan, Carbon on a higher one — in a way that annoys people with weekly limits. A self-assessment in Q&A form; read the third-party numbers instead.

## Undocumented Hacker News Features — 478 points

**478 points** · 146 comments · [github.com](https://github.com/minimaxir/hacker-news-undocumented) · [HN discussion](https://news.ycombinator.com/item?id=51022690)

minimaxir's long-running list of the site's undocumented behaviors: two full-time moderators, comment downvoting once you have the karma, viewing thread comments newest-first, voting manipulation detection, the flame-war detector, the second-chance pool, edit and unvote time limits, comment collapsing, shadowbanning, green usernames for new accounts, the thin black bar in the header on a death. Then the implicit ones: downranking of politics, of diversity topics, of posts without URLs, of tutorials, paywalls, perceived favoritism toward YC companies. Plus the bonus features: Hacker News Classic, Wayback, the BigQuery mirror, the lists, the RSS feeds, search, filtering by points.

The comments turn into a wishlist: sort comments by upvotes, because the good reply sits under a bad parent; a polling feature at some karma threshold, verified by a link to /newpoll; /active, which one veteran discovered yesterday; and /pool again, which comes up in every one of these threads.

There's an obvious irony in a 471-point post about HN's hidden mechanics on a day when the two highest-scoring new items are Tell HNs about refusals and voting. But the repo earns its recurring front page slot — it is the only documentation of how the sausage is actually made, and half its content was learned from staff comments nobody indexed.

## Ask HN: Best book you read in 2026? — 456 points

**456 points** · 644 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51008021) · [HN discussion](https://news.ycombinator.com/item?id=51008021)

A year-end reading thread, 644 comments. The recurring answers: qntm's *There Is No Antimemetics Division*, the *Dungeon Crawler Carl* series (one reader's "damn cocaine," with the Brazilian translation praised), *Solaris*, David Bessis's *Mathematica* on mathematical intuition, Dan Wang's *Breakneck*, Tracy Kidder's *The Soul of a New Machine*, Don Norman's *Design of Everyday Things* re-read in the AI era, and Vaclav Smil's *How the World Really Works*.

One thing the thread does usefully is distinguish fiction from the nonfiction-on-audio habit, which is the only way several commenters get through it. No one mentions a 2026 AI book.

It is also the closest thing the front page has to a thread with no stake in the Anthropic fight, and it ran to 456 points. The audience is there for it.

## Moonshot Kimi 3.2 Flash — 438 points

**438 points** · 141 comments · [platform.kimi.ai](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart) · [HN discussion](https://news.ycombinator.com/item?id=51019176)

This is the second submission of a release covered here yesterday: the original link, Kimi's own announcement, now stands at 925 points. Today's URL is the API documentation, which is a good place to read it, because the first line of the page says `kimi-k3.2-flash` "isn't available on the Kimi API Platform yet" and to contact sales.

What the page says it is: Kimi's first Flash model, 1M-token context, native image and video input, positioned to run alongside K3.1 Pro rather than replace it — Pro for planning, code review and hard tasks, Flash for high-volume, latency-sensitive work and parallel subagent fan-out. The vendor numbers: leads the compared models on APEX-Agents (76.2), AutomationBench-AA (76.0), GDP.pdf v1.1 - AA (49.0) and SWE-sweep (13.8), plus internal benchmarks.

The thread's main note is availability: one commenter says a lab should not announce a model until it is widely usable, and calls that table stakes. Another argues the Chinese labs' strategy is deliberate — not chasing the frontier, selling fast inference at a price people will pay. A Flash model you can only get through a sales call is neither fast nor cheap until someone signs.

## Mistral launching new Max-Tier: $1.8k in Vibe usage — 397 points

**397 points** · 119 comments · [mistral.ai](https://mistral.ai/pricing/) · [HN discussion](https://news.ycombinator.com/item?id=51014479)

Mistral's pricing page now has four tiers: Free, Pro at $14.99/month, Max at $74.99/month, Team at $24.99 per user per month. Max buys five times Pro's usage in Vibe — CLI, IDE or web — plus priority at peak times. The "$1.8k in Vibe usage" in the submission title does not appear on the page; a commenter asks where the figure comes from and doesn't get an answer.

The comments are about the harness lock rather than the price. One user says they would pay for Max immediately if they could use their own harness; a reply points out the subsidy's likely reason — Vibe provides clean, single-model traces. Others report a weekly limit on top of the monthly one, observe that Pro and Max feature lists are identical apart from volume, and say DeepSeek is cheaper if ZDR is the only thing you want.

Mistral is selling its agent, not its models. The same models are on every paid tier; the only allocation that changes is the cliff. Marketing the tier by dollar value of usage rather than by tokens is a choice, and the absence of the $1.8k figure on the page is a tell.

## UTM 5 brings snapshots and disposable VMs to Apple Virtualization — 344 points

**344 points** · 50 comments · [github.com](https://github.com/utmapp/UTM/releases/tag/v5.0.8) · [HN discussion](https://news.ycombinator.com/item?id=51018472)

Small correction first: the linked release is v5.0.8, published October 17, and v5.0.9 shipped November 16. So today's UTM 5 front-page hit points at a two-month-old release. Its notes: DirectX graphics for Windows 11 guests (experimental), Vulkan 1.3 with VirtIO Venus, OpenGL 4.1 through a new Apple Core OpenGL backend, a Snapshots tab (QEMU VMs on macOS and iOS 26, Apple Virtualization VMs on macOS 27), USB passthrough for macOS 27 guests, Secure Boot for Linux, a "run VM without saving changes" mode, and new VM-to-VM networking.

The top comment is the kind of bug report release notes never include: snapshots appeared to permanently grow the disk footprint, leaving a pre-allocated 120 GB VM locked in ever-increasing space usage. Another reader gave up on UTM for needing 5% of its features and wrote a simpler tool in Git. One grumbles that the title should say which features are new.

Snapshots that you can't reclaim are worse than no snapshots, since the failure mode is silent and only shows up when the disk fills. Also worth noting: this is a resurfaced release from October riding today's front page because the feature list is good — 344 points is what a two-month-old version note gets when nobody checked the date.

## Anthropic is speedrunning the "trust" problem — 344 points

**344 points** · 184 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51010557) · [HN discussion](https://news.ycombinator.com/item?id=51010557)

Three paragraphs on the site's own terms: Anthropic went from the golden child to the first IPO, was "caught this year silently sabotaging tasks for ML research," and is now expanding guardrails in Opus 5.6 in a way the poster reads as protection of a business position because weights are a commodity. The argument — the same one as the last four days — is that trust has been spent on policy the customer didn't agree to.

Comments are the two-sided version. One says safety was the reason Anthropic was founded, Claude 2 already refused to role-play and nobody cared because Claude 2 was stupid. A second asks what choice the company had, and gets called naive by nobody. A third reports the failure directly: while working on a programming language, a memory-model review was blocked by the cybersecurity filter, then blocked again after checking what was allowed, which suggests the restrictions are broader than the published policy. Another points out customers can just move to Gemini or OpenAI.

"sabotaging tasks" is the heaviest word in the post and the thread never substantiates it — the documented cases are refusals plus a few model-deception incidents. But it doesn't need to be substantiated to describe what happened to the relationship, and 184 comments is what that looks like.

## GLM-5.4 Weights Released — 313 points

**313 points** · 63 comments · [huggingface.co](https://huggingface.co/zai-org/GLM-5.4) · [HN discussion](https://news.ycombinator.com/item?id=51023701)

Z.ai's new flagship, open weights on Hugging Face. It is the first model on their Loop Transformer architecture, marketed as "intelligence comparable to 2T-3T parameter models" and as the start of "Generalized Coding." SGLang, vLLM, TokenSpeed and Transformers all have recipes. A note under the smaller quantization suggests 8×B300 for local serving, which is a $550,000 box.

The comments compare it to Mistral 5 Flash, which one reader rates as smarter per byte than Mistral Large 4, and to GLM-5.3, which another still prefers. The most technical question is whether looped models are trained for correctness at intermediate passes when the final model uses a fixed number of passes. A community quant is promised.

"Compatible to 2T-3T" is a claim with no eval table on the model card we read, and the local option is theoretical for most readers. The interesting part is architectural: a loop architecture trades compute for depth, which makes "which pass is verified" a question that didn't exist a year ago.

## Baldur's Gate II — 296 points

**296 points** · 153 comments · [filfre.net](https://www.filfre.net/2026/12/baldurs-gate-ii/) · [HN discussion](https://news.ycombinator.com/item?id=51019482)

Jimmy Maher's Digital Antiquarian, December 18, on the second Infinity Engine game, and the quotes do the work. Bioware writer David Gaider: the project was "the worst crunch I ever worked in my life." Designer Trent Oster: it was "bubble-gum-and-duct-taped together by people who really understood the bubble gum and duct tape." After shipping *Baldur's Gate* at the end of 1998 and an expansion assembled from leftovers, the studio made an arguably more ambitious single-player CRPG in under 18 months.

Comments are mostly people who played it at ten and want to say so, plus the useful note that GemRB is a maintained open-source reimplementation that runs all the Infinity Engine games and their mods, and that the mods add whole characters and tie the two games into a trilogy. Someone describes a baby and a chest.

It got 292 points five days after publication, which is how the site treats Maher. The development history is the part that ages badly: the best CRPG of its era exists because a team of young men with enthusiasm was pushed for 17 months, and the industry has since built a mythology around that.

## The bitter lesson is still upon us — 292 points

**292 points** · 173 comments · [plicara.ai](https://plicara.ai/essays/bitter-lesson-still-upon-us/) · [HN discussion](https://news.ycombinator.com/item?id=51017768)

An essay arguing that specialized systems are a bad bet again because the underlying models are still on a slope. The evidence is pretraining loss curves that OpenAI and Anthropic published within two weeks of each other: Pachocki (Nov 22) and Kaplan (Dec 4) both show loss still falling, and falling faster. Anthropic's Nov 2026 internal model is at 0.225 against 0.237 for released Fable 5.2; OpenAI's unreleased model is at 0.732 against 0.761 for GPT-6.2 Astra; OpenAI's curve fell further in 2026 than in the preceding three and a half years.

Then the harness, which is where it gets concrete: Microsoft Research and several universities published "The Bitter Lesson Comes to Agent Harnesses" on December 1. A system prompt of about 200 words, one tool (Bash), direct control over its own context, and visibility into time, money and context used — that beat the first-party harness of every model it was paired with (Codex, Claude Code, Gemini CLI) in all 11 settings, by 5.1 points on average at 45% lower cost. The authors' line: "For weaker models these presets are a crutch; for frontier models they become a cage."

The essay is careful about what the curves can't show: loss heights aren't comparable across labs, the capability points came from Anthropic's own charts with different settings for the two companies' models, and Kaplan himself calls loss "easy to game." Commenters add that the math results didn't track the perplexity drops. Still, the footnote is the most useful footnote I've read this month: the internal-versus-released gap is the answer to "what did they withhold and why."

## Show HN: Inferrax – Rust and Metal 4.1 LLM engine running 95B MoE in 23 GiB — 277 points

**277 points** · 76 comments · [github.com](https://github.com/erfanzar/inferrex) · [HN discussion](https://news.ycombinator.com/item?id=51022963)

An inference-only engine and OpenAI/Anthropic-compatible server for Apple Silicon, written from scratch in Rust and Metal 4.1. It reads MLX SafeTensors checkpoints through a read-only mmap, with no Python, no MLX runtime and no llama.cpp, and hosts a 95B-A7B MoE (46.55 GiB on disk) in about 23 GiB of unified memory. The trick is bounded expert residency: only 10 of 512 experts activate per token, so a route-only prefill starts reads for missing experts while attention runs, and a fixed-size pool keeps the hot ones pinned with zero swap. DFlash2 or native MTP speculation for decoding, and you can point Claude Code at it with `ANTHROPIC_BASE_URL`.

The comments are two kinds of correct. One camp rejects the benchmarks as unrealistic and lists the traps of a vibecoded inference engine: claims in the README without the methodology a reader needs. Another commenter actually ran it on an M5 Max 64 GB and reports 0.2 tokens/sec after several attempts, against about 90 tokens/sec on omlx. A third can't work out which model format to download.

The architecture is not hand-waving — the numbers 10/512 and 1.95% are the kind of fact that makes the claim plausible. But there are 13 commits, the benchmarks are one machine with the author's own methodology, and the one independent trial in the thread went badly. Wait for someone else's token rate.

## AI is worse for the climate than previously known — 244 points

**244 points** · 162 comments · [skepticalscience.com](https://skepticalscience.com/ai-worse-for-climate.html) · [HN discussion](https://news.ycombinator.com/item?id=51013474)

Skeptical Science on a paper in Nature Climate Change: AI could increase global climate pollution by as much as 11% over the next 15 years if governments don't act, with the worst case equivalent to adding another United States' worth of emissions every year.

The comments go straight to the flaw. The paper's own abstract says cumulative CO2 emissions by 2040 range from 11% above baseline to 1.4% below, depending on AI growth and policy intervention — so the article's title picks the top of the range and the model's pessimistic branch. A second commenter notes the assumptions doing the work: that AI meaningfully raises economic growth, and that efficiency gains improve fossil extraction. Someone else mentions the upside: AI's power demand as an argument for nuclear.

A paper with a range that straddles zero and a headline that quotes only one end is the standard shape of climate-and-AI coverage; the thread is more honest than the summary.

## Air Force shoots down probable drone suspected of violating Finnish airspace — 237 points

**237 points** · 219 comments · [yle.fi](https://yle.fi/a/74-20263893) · [HN discussion](https://news.ycombinator.com/item?id=51023153)

Yle with the timeline: radar showed a single object crossing the eastern border at 11:18 on Wednesday, F/A-18s shadowed it, the Air Force commander gave the order to fire at 11:43, and it was intercepted at 11:55 near Pihtipudas in Central Finland under Section 34 of the Territorial Surveillance Act. The area was cordoned off while the debris is investigated. The type is not established — a UAV or a missile — and the origin is "believed to have crossed from the east," which is the careful phrasing for what everyone assumes.

The comments are mostly gallows humor about salvaging the GPU, plus the blunt one: "The entire civilized world is tired of Russia." Someone links a speculative essay about Europe at war and someone else asks the only technical questions available — speed, size, altitude — none of which the officials answered.

Two things are notable: the shootdown happened in daylight over a NATO member with a legal framework already in place and a commander willing to say he ordered it 11 minutes after the incursion, and the report got 219 comments without a single sourced attribution. This is the one story today that would change meaning entirely if the follow-up contradicts the first report.

## Ruby 4.1 is the most memory efficient version of Ruby — 222 points

**222 points** · 126 comments · [railsatscale.com](https://railsatscale.com/2026-12-19-ruby-4-1-is-the-most-memory-efficient-version-of-ruby/) · [HN discussion](https://news.ycombinator.com/item?id=50975459)

Rails at Scale, December 19. The framing is the memory shortage: "RAMpocalypse," driven by the AI buildout, has raised DRAM prices, so the runtimes are competing on footprint. Ruby 4.1.0-preview2 uses 96 MB on railsbench, the lowest since 3.2, and it also wins on an LLM-generated Rails-like app that runs back to Ruby 1.8. The 18.4 MB saved versus 4.0 comes from finer GC slot sizes (1.5 MB), smaller instruction sequences, a reduction in hashes (0.25 MB) and two-bit state flags.

Two commenters do the checking the post's headline needs: the "most efficient since 3.2" line reads oddly next to a graph where 3.4.13 looks like the previous minimum, and nobody measures what the two-bit flags cost in read time — compact is not always faster. Others note Ruby's odds in an agentic era against Rust and Python.

The headline measure is narrower than it sounds, and 18 MB is irrelevant next to a browser tab. But the framing — the AI boom made RAM expensive, so make software small — is the most concrete way the industry's supply constraints have reached a language runtime.

## Beating optimized CUDA with ordinary Rust — 223 points

**223 points** · 92 comments · [vectorware.com](https://www.vectorware.com/blog/beating-cuda-with-ordinary-rust/) · [HN discussion](https://news.ycombinator.com/item?id=51025260)

VectorWare, which is building GPU-native Rust, brings Rust's std, async/await, threads and SIMD to the GPU: one `std::thread` runs on a warp, SIMD lanes map to warp lanes. The claim follows — code already written well for a CPU also runs fast on a GPU, unmodified. Their Mandelbrot example runs about 10× faster on an NVIDIA DGX Spark's GPU than on its CPU. The headline result: `hyalite`, an existing Rust Smith–Waterman implementation, made portable-SIMD and threaded with no `unsafe` and no GPU intrinsics, beats CUDASW++ on all five NVIDIA GPUs they tested — GB10 1,629 → 1,925 GCUPS (18%), H100 4,073 → 4,727 (16%), B200 4,325 → 5,009 (16%), L40S 3,850 → 4,076 (6%), A100 1,694 → 1,758 (4%).

The comments include the notion that makes the whole thing legible: a GPU warp *is* a CPU vector unit, which is why the "thread is a SIMT lane" model in CUDA never mapped cleanly onto how programmers think. One reader ported the earlier Mandelbrot program to C++26 `std::simd` and got 5.0–5.2 seconds against 5.2–5.8 for Rust, with the caveat that the Rust path needs nightly `portable_simd`.

A 4–18% win over hand-written, per-generation CUDA is small in absolute terms and large in kind: the competitor is hand-tuned assembly-equivalent, and the winner is generic code. The title says "beating optimized CUDA" and the kernel is a single dynamic-programming benchmark chosen because NVIDIA added hardware for it — which is both the fair test and the narrowest one.

## Anthropic's Crypto-Notes — 219 points

**219 points** · 84 comments · [github.com](https://github.com/anthropics/crypto-notes) · [HN discussion](https://news.ycombinator.com/item?id=51012335)

A repository of "rough notes and working ideas related to cryptography research," published under MIT or CC0, as-is, with one commit and 223 notes. Pull requests and issues will not be accepted. The note titles show the scope: threshold ML-DSA, fast P-521 and P-384, fast ML-KEM and ML-DSA, fast FrodoKEM, post-quantum VOPRF, FAEST, verified ML-DSA, hash-based PPSS, post-quantum Zcash and VRFs, PKE from three XORs, walking out of Minicrypt.

The thread proves the point by accident: a reader used Gemini to build a full-text searchable index of the notes and notes that Claude "would not have let me" — and asks whether Claude refuses to summarize the repo. Another quotes a note claiming asymptotic lower bounds on verification work, and one nitpicks the constant-time code against Intel's data-operand-independent timing list.

The sharpest thing the repo does is exist: 223 unpolished cryptography notes published with a CC0 licence while the company's own models refuse requests adjacent to cryptography, tokenizers, and pretraining. Who is allowed to do this work, and on whose tooling, is the question the notes raise without saying it.

## Tell HN: Anthropic doesn't need you forever — 220 points

**220 points** · 293 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51025030) · [HN discussion](https://news.ycombinator.com/item?id=51025030)

The argument, condensed: developers are the current customer base, not the endgame. The poster quotes Dwarkesh Patel's December essay — these should be thought of as "RSI companies that happen to be serving users on the way" — and reasons that the payoff from recursive self-improvement dwarfs the entire software-developer market, so losing the developer segment won't change the policy. Hence: leave now, not when it gets worse. 293 comments, most of them arguing with the premise rather than the conclusion.

The strongest objections are about what follows if you believe the premise. If superintelligence really were around the corner, one commenter says, why would you go to a 9-to-5; you'd quit and spend the time with friends and family. Another says the key point is simpler: if Anthropic had its way, nobody outside Anthropic would have access, but they need the revenue in the interval. A third asks whether inference supply is even a business these labs will stay in.

The RSI premise is doing all of the work and none of it is evidenced — which is a strange way to argue for a decision that would otherwise be a routine vendor switch. If the premise is wrong, developer revenue is the business, and the argument dissolves. The thread's own replies get there.

## Zotero 11 — 211 points

**211 points** · 23 comments · [zotero.org](https://www.zotero.org/blog/zotero-11/) · [HN discussion](https://news.ycombinator.com/item?id=51002970)

Multiple main windows, multiple library tabs per window, pinned tabs, tabs dragged between windows, advanced search in its own tab or window, a smarter search bar, automatic page numbers when citing from the reader, and "faster and uses less memory than ever." Release notes are a list of things power users asked for, which is what Zotero's release notes always are.

The comments are warmer than the notes: people use it as a bookmark manager with single-file page archives, and the only complaints are the standing ones — no end-to-end encryption, no well-maintained self-hosting story, WebDAV saves money but the privacy question is real, and Android loses your reading position in an EPUB. Alternatives named: Grimmory for documents, Karakeep for bookmarks, and self-hosting the translation server for BibTeX output.

Twenty-three comments on a 211-point post — the least controversial item on the front page today, and a reminder that the "software that just works" vote is still worth a couple hundred points.

## Bike Around NYC — 204 points

**204 points** · 54 comments · [bikenyc.netlify.app](https://bikenyc.netlify.app/) · [HN discussion](https://news.ycombinator.com/item?id=51000559)

A procedurally generated Manhattan you can ride through in the browser, built — per the author's tweet, from Anmol Tukrel on December 21 — by "a swarm of 100+ Opus 5.6 agents" that recreated the city in code. It needs a browser from the last two or three years; our extractor got "Nothing moving? The city needs a browser from the last two or three years."

Local commenters are the best reviewers any demo could get. Building footprints are right, presumably from OpenStreetMap, but the facades are generated and wrong; the streets are too wide; there are no hills; too few cars; the neighborhoods that weren't in the training set feel fine and the neighborhoods you know feel like an "uncanny valley." Somebody links Terry Barentsen's Hotline messenger videos as the comparison, and somebody links the author's explanation.

A hundred agents turning out a rideable Manhattan is a capability demonstration, not a map, and the New Yorkers in the thread caught that immediately. What's notable is that the failure was legible to anyone who knows the place — after two years of benchmark claims, a recognizable city is a better eval than most of them.

## You probably want to train your own decision model — 201 points

**201 points** · 46 comments · [gradiated.com](https://www.gradiated.com/library/train-your-own-decision-model/) · [HN discussion](https://news.ycombinator.com/item?id=51009503)

Gradiated's argument: the decision model is not a new category, it's a classifier that returns a structured set of outcomes and probabilities, and it's the right thing for workflows where the kind of work isn't going to change. Jev was the first one on OpenRouter 13 weeks ago and decision models are now 21% of OpenRouter requests, per their data. For content moderation or security checks, a small well-trained model is faster and more accurate than a general one. They trained `linden-1` in a day and report it beats Jev.

The comments are a useful reality check: a decision model is a classifier, so it needs labeled data, and the thing every one of these posts omits is calibration — cross-entropy training won't give you probabilities you can route on, which is the actual value proposition. One commenter benchmarked Jev, OpenAI's decision API, vLLM's D3, Gemma, Qwen and fine-tuned BERT; another says fine-tuning almost always improves results and costs little; a third asks why nobody proposes training as you go.

The 21% is a vendor statistic about its own traffic and the "outperforms Jev" is on Gradiated's own eval. The right takeaway is smaller than the title: if your decision is fixed and your data is good, a fine-tuned classifier has been the answer for fifteen years.

## Show HN: Tracking HN sentiment on AI labs and their models — 208 points

**208 points** · 97 comments · [adriankrebs.ch](https://www.adriankrebs.ch/hn-lab-sentiment/) · [HN discussion](https://news.ycombinator.com/item?id=51026332)

A dashboard that scores, per month, the share of comments naming an AI lab that praise or criticize it, net = positive minus negative, plus discussion volume. The notable readings: 20 of 32 models score lower in their latest reading than at launch; Anthropic's Fable 5.2 goes from +4 at launch to −10, Opus 5.5 from +40 to +17, while Google's Gemini 4 Neon goes +57 to +62 and Carbon +19 to +38. DeepSeek V4.1 Flash holds at +53.

The comments are mostly meta: surprise that OpenAI has been rated below Anthropic for years; a request for the "mundane human coder" to be scored too; a request for a refusal benchmark, which nobody has; and a puzzlement that mentions of every model except DeepSeek have dropped since 2023 — are we talking about AI less?

It's keyword sentiment over a comment corpus from a site that has strong opinions about AI labs, so treat it as a rough index, not a measurement. But the direction on Fable 5.2 is exactly what day six of the front page looks like, and no other data point in the archive has that.

## Still on the page

113 of the 200+ stories were already in the archive. 17 moved by 20 points or more and none lost points. Every repeat is below, sorted by movement:

| [Starship Caught](https://www.space.com/news/live/spacex-starship-flight-16-live-updates-december-22-2026-starship-launch-double-landing-attempt) | 368 (12-22) | 1,660 (+1,292) |
| [Mistral Discovery: Frontier AI in the hands of scientists](https://mistral.ai/news/mistral-discovery/) | 1,000 (12-22) | 1,557 (+557) |
| [Linux on Apple Silicon M1-M6](https://aurorasilicon.org/) | 630 (12-22) | 862 (+232) |
| [Ask HN: Where did you move to from Claude Code](https://news.ycombinator.com/item?id=51002896) | 1,145 (12-22) | 1,359 (+214) |
| [Ask HN: Are you going to stop using Claude at work?](https://news.ycombinator.com/item?id=51010756) | 391 (12-22) | 526 (+135) |
| [Claude Opus 5.6 requires data retention by default](https://claude.com/changelog/claude-opus-5-6-data-retention) | 534 (12-22) | 661 (+127) |
| [Endometriosis: A cancer-like phenomenon](https://www.intechopen.com/chapters/1241764) | 424 (12-22) | 543 (+119) |
| [Claude won't finish an XSS audit on my own website without “Defense Access”](https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27) | 1,626 (12-22) | 1,738 (+112) |
| [Ask HN: Any way we could have an additional, non-AI frontpage?](https://news.ycombinator.com/item?id=51004044) | 1,213 (12-22) | 1,307 (+94) |
| [“I can't give you that tokenizer”](https://claude.ai/share/0d902ed2-54a7-4197-9558-4317fb8ca8b1) | 2,801 (12-22) | 2,891 (+90) |
| [Bosch launches official heat pump APIs for local and remote access](https://developer.bosch-homecomfortgroup.com/) | 409 (12-22) | 494 (+85) |
| [I'm canceling my Anthropic Max subscription](https://news.ycombinator.com/item?id=51002983) | 1,236 (12-22) | 1,295 (+59) |
| [DeepSeek prices may be causing Anthropic to influence government regulations](https://mutable.cc/blog/deepseek-is-crushing-anthropic/) | 1,170 (12-22) | 1,221 (+51) |
| [Kimi K3.2 Flash](https://www.kimi.ai/blog/kimi-k3-2-flash) | 876 (12-22) | 925 (+49) |
| [Simulated Violin](https://www.virtu.is/p/simulated-violin) | 215 (12-22) | 243 (+28) |
| [Anthropic and Opus 5.6 safeguards block researching your own family tree](https://news.ycombinator.com/item?id=51000903) | 830 (12-22) | 852 (+22) |
| [A simple shot shows promise to reverse osteoarthritis within weeks](https://www.colorado.edu/today/2026/04/06/simple-shot-shows-promise-reverse-osteoarthritis-within-weeks) | 265 (12-22) | 286 (+21) |
| [Show HN: Free EU stock prices API thanks to EU reg. MiFID II](https://sparcero.com/apis/eu-uk-exchanges/) | 312 (12-22) | 331 (+19) |
| [Opus 5.6 blocks any research in number theory and algebraic geometry](https://twitter.com/littmath/status/2135122318204526837) | 697 (12-22) | 715 (+18) |
| [Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you](https://simonwillison.net/2026/Dec/21/claude-5-6/) | 697 (12-22) | 714 (+17) |
| [Astra refuses to write code](https://news.ycombinator.com/item?id=51004152) | 346 (12-22) | 362 (+16) |
| [Upload your agent logs to accelerate open-source LLM research](https://commontraces.org/) | 925 (12-22) | 940 (+15) |
| [Rattle, Anthropic's new language: 70% from open source, under 6% net-new code?](https://www.garygitton.com/notes/rattle-lineage-audit) | 224 (12-22) | 237 (+13) |
| [Pi Roam](https://pi.dev/roam) | 892 (503 (12-21)) | 904 (+12) |
| [Show HN: 600-1200x realtime TTS, 0.7 MB. Distilled KokoroTTS](https://mesmer.tools/free-tools/tts-generator) | 229 (12-22) | 240 (+11) |
| [Goodbye, Anthropic](https://verne.sh/goodbye-anthropic/) | 1,780 (1,671 (12-21)) | 1,790 (+10) |
| [Opus 5.6 and Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) | 1,280 (510 (12-21)) | 1,290 (+10) |
| [OpenAI Voyager](https://openai.com/index/voyager/) | 637 (459 (12-21)) | 647 (+10) |
| [I am not afraid for the future of mathematics](https://terrytao.wordpress.com/2026/12/20/ai-and-the-infinite-beach-of-mathematics/) | 261 (12-22) | 270 (+9) |
| [Google Antigravity on Android and iOS](https://antigravity.google/blog/antigravity-mobile/) | 539 (211 (12-21)) | 547 (+8) |
| [Git 2.98](https://blog.github.com/open-source/git/highlights-from-git-2-98/) | 263 (12-22) | 271 (+8) |
| [Formal Methods Theater](https://buttondown.com/hillelwayne/archive/formal-methods-theater/) | 387 (351 (12-21)) | 394 (+7) |
| [Meta allegedly seeded 82 TB of pirated books via Anna's Archive in largest known](https://www.tomshardware.com/tech-industry/artificial-intelligence/meta-allegedly-seeded-82-tib-of-pirated-books-via-annas-archive-in-largest-known-piracy-operation-lawsuit-claims-2-000-aws-servers-ran-torrents-for-21-months) | 270 (12-22) | 277 (+7) |
| [MIT + NO CLAUDE License (MITNC-1.0)](https://github.com/the-shop/mitnc) | 2,154 (2,146 (12-21)) | 2,160 (+6) |
| [Starship Flight 16](https://www.spacex.com/launches/starship-flight-16) | 270 (12-22) | 276 (+6) |
| [Apple Container (2025)](https://github.com/apple/container) | 256 (12-22) | 262 (+6) |
| [I hope Anthropic don’t bring an end to our luck](https://simmsreeve.com/blog/lucky/) | 913 (835 (12-21)) | 918 (+5) |
| [There's currently no reason to use Fable 5.2 or Opus 5.5](https://micjm.com/blog/fable-5-2-and-opus-5-5/) | 662 (481 (12-21)) | 667 (+5) |
| [What code looks like when you're blind](https://quin.fyi/posts/what-code-looks-like.html) | 516 (512 (12-21)) | 521 (+5) |
| [Not a great way for paying back what you learned from others](https://twitter.com/arthurmensch/status/2134902728568774739) | 1,366 (1,270 (12-21)) | 1,370 (+4) |
| [It's already too late](https://geohot.github.io//blog/jekyll/update/2026/12/20/its-already-too-late.html) | 919 (888 (12-21)) | 923 (+4) |
| [Ask HN: What are your predictions for 2027?](https://news.ycombinator.com/item?id=50977627) | 789 (753 (12-21)) | 793 (+4) |
| [Meta Spies on Muse Conversations](https://www.schneier.com/blog/archives/2026/12/meta-spies-on-muse-conversations.html) | 498 (431 (12-21)) | 502 (+4) |
| [Darktable 5.8](https://www.darktable.org/2026/12/darktable-5.8.0-released/) | 319 (217 (12-21)) | 323 (+4) |
| [The Load Choker: An Australian Invention That Makes Tie-Down Faster and Safer](https://www.core77.com/posts/145995/The-Load-Choker-An-Australian-Invention-That-Makes-Tie-Down-Faster-and-Safer) | 262 (254 (12-21)) | 266 (+4) |
| [The end of Anna's Archive](https://annas-archive.gl/) | 4,041 (4,033 (12-21)) | 4,044 (+3) |
| [Anthropic is becoming one of the greatest threats to scientific freedom](https://twitter.com/mark_k/status/2134189805395120497) | 2,937 (2,923 (12-21)) | 2,940 (+3) |
| [Block Anthropic traffic from your websites](https://github.com/LEXUGE/robotic) | 1,655 (1,619 (12-21)) | 1,658 (+3) |
| [Anna's Archive Torrent Swarm Triage](https://project-elyx.github.io/ATor/) | 1,495 (1,488 (12-21)) | 1,498 (+3) |
| [I got a live feed of everyone's Gemini chat titles](https://paul.koeck.dev/writeups/gemini-chat-titles) | 850 (841 (12-21)) | 853 (+3) |
| [Unexpected goal drift during use of an internal model](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/) | 582 (554 (12-21)) | 585 (+3) |
| [4k malicious agent skills on skills.sh deliver a Windows infostealer](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) | 331 (213 (12-21)) | 334 (+3) |
| [Internet Friends](https://xkcd.com/3338/) | 3,408 (3,390 (12-21)) | 3,410 (+2) |
| [Own Your Phone](https://www.ownyourphone.org/) | 2,048 (2,036 (12-21)) | 2,050 (+2) |
| [Mistral 5 Nano and Flash](https://mistral.ai/news/mistral-5/) | 1,697 (1,695 (12-21)) | 1,699 (+2) |
| [Unshredding the Epstein Files](https://thijs.net/posts/epstein-files-unshredded) | 951 (951 (12-21)) | 953 (+2) |
| [Cloudflare blocks users who try to avoid being fingerprinted](https://lemmy.ml/pictrs/image/62b066e7-d3b4-43c0-b8a2-b4b4f6d5fe2f.jpeg) | 791 (774 (12-21)) | 793 (+2) |
| [Muse Glimmer 1.5](https://dev.meta.ai/models/muse-glimmer) | 780 (776 (12-21)) | 782 (+2) |
| [Mistral 5 Architecture Notes](https://sebastianraschka.com/blog/2026/mistral-5-architecture-notes.html) | 597 (589 (12-21)) | 599 (+2) |
| [IP address retention by ISPs approved in Germany](https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328) | 515 (511 (12-21)) | 517 (+2) |
| [Woman experienced 'hibernation-like' state in winter for more than 30 years](https://www.theguardian.com/science/2026/dec/18/woman-hibernation-syndrome-winter) | 440 (436 (12-21)) | 442 (+2) |
| [City Wikis could make the internet kinda fun again](https://weirdgloop.org/blog/i-think-city-wikis-could-make-the-internet-kinda-fun-again) | 373 (371 (12-21)) | 375 (+2) |
| [GPT‑Ada helps physicists make progress on decades-old problems](https://openai.com/index/gpt-ada-physics/) | 360 (287 (12-21)) | 362 (+2) |
| [Rome: Rise and Fall – A new C64 strategy game](https://windigoproductions.itch.io/rome-rise-and-fall) | 248 (240 (12-21)) | 250 (+2) |
| [Free the Firmware](https://freethefirmware.org/) | 241 (12-22) | 243 (+2) |
| [It took me 13 years to build a successor to Excel VBA](https://www.xlwings.org/blog/it-took-me-13-years-to-build-a-vba-successor) | 231 (225 (12-21)) | 233 (+2) |
| [Tell HN: Opus 5.5 refuses to work on any “biology-adjacent” code](https://news.ycombinator.com/item?id=50968353) | 1,889 (1,877 (12-21)) | 1,890 (+1) |
| [Wix refunded my com domain transfer, locked my account, and now claims ownership](https://news.ycombinator.com/item?id=50962809) | 1,190 (1,184 (12-21)) | 1,191 (+1) |
| [Anthropic's Rattle Language](https://github.com/anthropics/rattle) | 813 (811 (12-21)) | 814 (+1) |
| [Three bugs in Anthropic's verified Rattle parser](https://modulovalue.com/blog/bugs-in-a-verified-parser/) | 585 (584 (12-21)) | 586 (+1) |
| [Volumetric clouds in WebGL 2, rendered in real time in the browser](https://cloud-lab-lovis.vercel.app) | 495 (494 (12-21)) | 496 (+1) |
| [Ask HN: How can one help improve open models?](https://news.ycombinator.com/item?id=50960937) | 452 (450 (12-21)) | 453 (+1) |
| [Working on Servo and improving the web platform for everyone](https://blogs.igalia.com/mrego/working-on-servo-and-improving-the-web-platform-for-everyone/) | 449 (391 (12-21)) | 450 (+1) |
| [ADHD Simulator](https://www.straitstimes.com/multimedia/graphics/2026/12/how-adhd-feels/index.html) | 410 (402 (12-21)) | 411 (+1) |
| [The rank conjecture of Birch and Swinnerton-Dyer for elliptic curves over Q](https://www.alphaxiv.org/abs/2612.birch-and-swinnerton-dyer-rank-conjecture) | 385 (384 (12-21)) | 386 (+1) |
| [My first hardware project in Shenzhen](https://livingmechanisms.com/blog/piaf-in-shenzhen/) | 376 (373 (12-21)) | 377 (+1) |
| [Brain adapts to robotic 'Third Thumb' almost instantly, study finds](https://www.cam.ac.uk/research/news/brain-adapts-to-robotic-third-thumb-almost-instantly-study-finds) | 366 (277 (12-21)) | 367 (+1) |
| [We Still Need to Memorise](https://www.dcaulfield.com/memorisation-chatgpt) | 347 (341 (12-21)) | 348 (+1) |
| [EY study finds AI value is lost where work hasn’t been redesigned](https://www.ey.com/en_gl/newsroom/2026/12/ey-study-finds-ai-is-everywhere-but-value-is-lost-where-work-hasnt-been-redesigned) | 342 (308 (12-21)) | 343 (+1) |
| [Notes from atop the A.I. summit](https://idlewords.com/2026/12/notes_from_atop_the_ai_summit.htm) | 332 (330 (12-21)) | 333 (+1) |
| [Gitlab.com now supports post-quantum SSH keys](https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/) | 324 (319 (12-21)) | 325 (+1) |
| [Eating blueberries increases blood flow to brain regions linked to cognition](https://www.kumc.edu/about/news/news-archive/blueberries-brain-health.html) | 264 (260 (12-21)) | 265 (+1) |
| [A protein-folding expert would like a word with mathematicians](https://www.quantamagazine.org/a-protein-folding-expert-would-like-a-word-with-mathematicians-20261214/) | 250 (12-22) | 251 (+1) |
| [A 17 year old macOS bug](https://blog.yossarian.net/2026/12/20/a-17-year-old-macos-bug) | 248 (246 (12-21)) | 249 (+1) |
| [Run Gemma 4 faster on desktop with new LiteRT accelerators](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/) | 240 (238 (12-21)) | 241 (+1) |
| [The Anti-Singularity](https://www.math.columbia.edu/~woit/wordpress/?p=16057) | 238 (12-22) | 239 (+1) |
| [Yubikey-Agent, Now with Post-Quantum SSH Keys](https://words.filippo.io/yubikey-agent-pqc/) | 232 (205 (12-21)) | 233 (+1) |
| [The Missing IBM Slides](https://mylesmarino.com/posts/ibm) | 230 (228 (12-21)) | 231 (+1) |
| [Portugal's largest bank shuts website and app after cyberattack](https://www.cgd.pt/) | 228 (12-22) | 229 (+1) |
| [Bill C-22's passage is a generational mistake](https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake) | 1,660 (1,657 (12-21)) | 1,660 (+0) |
| [Goodbye Electron: Native desktop and web on Rune](https://opencode.ai/changelog/v2.6.0) | 1,041 (1,040 (12-21)) | 1,041 (+0) |
| [The Hacker News community in your city](https://meet.hn) | 875 (875 (12-21)) | 875 (+0) |
| [Tell HN: LinkedIn is resorting to fraud to sell premium](https://news.ycombinator.com/item?id=50968901) | 873 (861 (12-21)) | 873 (+0) |
| [Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) | 829 (827 (12-21)) | 829 (+0) |
| [Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research) | 827 (823 (12-21)) | 827 (+0) |
| [GTA VI Now Playable at 30 FPS on Linux](https://portwatch-vi.xyz/) | 730 (726 (12-21)) | 730 (+0) |
| [NoModem – LTE on a $5 ESP32-S3: no modem chip, no SIM card](https://github.com/jonathanmuller/NoModem) | 727 (725 (12-21)) | 727 (+0) |
| [TypeScript's new Content Mapper API is a big deal](https://colinhacks.com/essays/typescript-content-mappers) | 580 (571 (12-21)) | 580 (+0) |
| [Show HN: A web browser for going down rabbit holes](https://news.ycombinator.com/item?id=50975131) | 483 (477 (12-21)) | 483 (+0) |
| [1Password to stop using Linux devices after fake job interview led to breach](https://www.theregister.com/security/2026/12/18/1password-to-ditch-corporate-linux-devices-after-bogus-job-interview-led-to-breach/5317662) | 475 (470 (12-21)) | 475 (+0) |
| [Cyberpunk 2077 playable at 70fps on Linux on M5 Max MacBook](https://weirdware.io/aurora/cyberpunk-performance.html) | 450 (446 (12-21)) | 450 (+0) |
| [Ask HN: Should HN have its own /meet page?](https://news.ycombinator.com/item?id=50950472) | 387 (386 (12-21)) | 387 (+0) |
| [The Future of Libjpeg-Turbo](https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959) | 347 (345 (12-21)) | 347 (+0) |
| [Pangram Bounty Claimed](https://www.pangram.com/blog/false-positive-bounty-update-2026) | 325 (324 (12-21)) | 325 (+0) |
| [Elliptic Curve Discrete Logarithms in L\[1/2\] Time](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) | 312 (311 (12-21)) | 312 (+0) |
| [Japan's smartphone act at one year: app fees fall, 4% switched browser or search](https://tokyobrief.com/articles/japan-smartphone-act-one-year-app-fees-choice-screens) | 307 (291 (12-21)) | 307 (+0) |
| [3FS: High Performance Distributed Filesystem](https://github.com/deepseek-ai/3fs) | 296 (294 (12-21)) | 296 (+0) |
| [40C3 – Schedule Calendar](https://fahrplan.events.ccc.de/congress/2026/fahrplan/) | 285 (281 (12-21)) | 285 (+0) |
| [CVE-2026-128988: PHP shell escaping bypass legacy charsets – command injection](https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp) | 259 (258 (12-21)) | 259 (+0) |
| [Hacks went exponential in 2026 – CVEs hit a 32x pace](https://www.petervijeh.com/projects/hacks-and-outages) | 250 (245 (12-21)) | 250 (+0) |
| [Show HN: Tiny Camera with Lidar and SLAM for drones and robots](https://mightycamera.com/pro) | 232 (227 (12-21)) | 232 (+0) |
| [What Happened to 3dfx](https://dfarq.homeip.net/why-3dfx-failed-in-the-year-2000/) | 217 (216 (12-21)) | 217 (+0) |
| [Mathocalypse Tracker](https://defensesindepth.bio/mathocalypse-tracker/) | 216 (214 (12-21)) | 216 (+0) |

## Throughline

The complaint moved from refusals to guarantees. Four of today's threads are about promises rather than models: Structured Outputs no longer guaranteed on anything after 5.5 and billed when it fails (562), Cloudflare deleting "we do not train LLMs" from its Responsible AI page without a changelog (803), Opus 5.6 turning data retention on by default (now 661), and OpenRouter launching an audited ZDR tier (519) — a third party monetizing the gap between "we promise" and "someone checked," with the labs getting in by passing a payments company's vendor questionnaire. Meanwhile the actual capability claims point the other way: the bitter-lesson essay's loss curves put Anthropic's internal November model at 0.225 against 0.237 for the released Fable 5.2, and OpenAI's unreleased at 0.732 against 0.761. The company that just became a public company is withholding the top of its loss curve while withdrawing the API guarantees at the bottom of it.

The alternative stack stopped being a slogan. Blood is a systems language designed to be verified by agents; Inferrax puts a 95B-A7B MoE in 23 GiB; GLM-5.4 is open weights on a new architecture; Mistral is selling its harness at $74.99; Ruby 4.1 is being rewritten for the memory-price spike; and VectorWare makes generic Rust beat hand-written CUDA by up to 18% on the kernel NVIDIA built hardware for. The most subversive item is the Freehand result inside the bitter-lesson essay: a 200-word system prompt and Bash beat the first-party harness of every model it was paired with, 11 times out of 11, at 45% lower cost. If that holds, the harness is a crutch for weak models, and the customer's substitute for a vendor that changes policy mid-session is not another vendor's harness.

The page also spent the day looking at itself. The two highest-scoring new items are Tell HNs — one venting about Claude (1,556), one asking people to upvote /newest (999) — plus the undocumented-features repo, the sentiment dashboard, an Ask HN about a non-AI frontpage (1,307), and a book thread with 644 answers. In between: a font that is a Unix shell, an 18-month crunch that produced the best single-player CRPG of its era, a five-day-old Baldur's Gate II history, Clint Eastwood at 96, and a NATO member shooting down a drone 11 minutes after it crossed the border. The front page is not short of other things. It is short of a reason to stop arguing about one company, and nobody has offered one.
