---
title: "Hacker News Front Page Roundup — December 10, 2026"
pubDate: 2026-12-10
description: "A maintainer reconciling his own books found GitHub had been paying out 6% of one-time donations, and the rest of the page spent the day arguing about who is allowed to hold the keys."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

165 of the 500 ranked ids cleared 200 points at 13:00 PST. 124 of them appear in the last four roundups. 41 are new by URL, and two of those 41 are follow-ons the last four posts already discussed — Soghoian's essay in passing, and a second submission of the LibreOffice numbers — so 39 are genuinely new items.

The top of the page barely moved. The NSA advisory sits at 2,783 after five days, Amazon Ergo at 1,839. But the second slot is new: a maintainer's blog post about GitHub paying out $60 on a $1,000 donation went to 2,697 points and 732 comments in a day. The movers underneath were the arguments, not the products — Theta 400 → 595, the AI-executives Ask HN 682 → 836, Solitaire 426 → 548.

Three stories today are about somebody discovering, after the fact, that a system they trusted was doing something else. GitHub's payout formula. A .NET runtime that ships enabled on the default IIS site. A backup provider's file browser shipping filenames to LinkedIn in a base64 blob. None of them were caught by the vendor.

## GitHub Sponsors took a $1,000 fee on a $1,000 donation — 2,697 points

**2,697 points** · 732 comments · [hyperknot.com](https://hyperknot.com/blog/github-sponsors-fee-bug/) · [HN discussion](https://news.ycombinator.com/item?id=50837118)

Hyperknot runs OpenFreeMap — 219 million monthly unique visitors, 2 PB served a month, funded entirely by GitHub Sponsors at about €1,100/month. Five months in, donations covered the servers. Then he noticed GitHub's "you received a one-time sponsorship" emails never turned into money.

The arithmetic is the whole story. A $1,000 one-time donation from an organization paid out $60. GitHub's processing fee for organization accounts is 6%. A $100 donation paid $6. A $50 donation paid $3. The payout was the fee, not the donation minus the fee. He exported the transactions: every one-time organizational donation paid exactly 6%, and every personal donation — 0% fee — paid nothing at all, because 0% of anything is what the formula computed.

GitHub showed up in the thread and said the right things: fewer than 20 maintainers affected, under $20k total, fix in progress. Take that at face value and the incident is still instructive. The bug is one sign error in a payout formula, and it survived two years because nothing on either side reconciles. GitHub's ledger recorded the transaction as settled. The maintainer's only channel to a sponsor is the public thank-you email address he scraped out of the notification, because the platform offers no way to message a donor. The thing that caught it was a single person doing his own bookkeeping — which is the same thing that caught the .NET vulnerability and the Backblaze pixel today.

A German commenter makes the sharpest point: a bank that did this would be hearing from BaFin, with the power to shut it down. Donation platforms sit outside that perimeter. The lesson isn't "audit GitHub," it's that a payments product with no reconciliation requirement and no regulator will eventually be wrong in a way only its least trusting user discovers.

## Two cryptographers disagree about how to read the NSA's list — 1,260 points

**1,260 points** · 523 comments · [soghoian.net](https://soghoian.net/blog/internet-needs-new-locks/) · [HN discussion](https://news.ycombinator.com/item?id=50826306)

**1,157 points** · 332 comments · [words.filippo.io](https://words.filippo.io/nsa-advisory/) · [HN discussion](https://news.ycombinator.com/item?id=50734452)

Chris Soghoian's essay is about the list, not the math. The NSA's approved set now contains only elliptic curves at 384 bits or more, Mozilla says it understands there has been a substantial advance against at least one widely deployed public-key system, and Chrome will stop trusting certificates on P-256 on March 15, 2027. Soghoian's argument is institutional: the agency that stayed silent through Logjam and ran the Dual_EC_DRBG campaign is now the primary source of advice on what the entire internet should replace its cryptography with, its recommendations arrive as hints rather than findings, and it is reportedly moving to keep the underlying research out of public view. The NYT reporting he cites has Anthropic researchers putting the attack cost at hundreds of millions to billions.

Filippo Valsorda reads the same advisory and reaches the opposite conclusion about what to do. His post is a line-by-line parse for people who have to ship something: 256-bit curves — P-256 and Curve25519/X25519/Ed25519 — are likely broken or much weaker than assumed; RSA at 3072 and P-384 are an interim answer with a shrinking window; ML-DSA and ML-KEM are fine and the migration is now urgent, including post-quantum *authentication*, which he says just moved from "later" to "now." No new concern about the lattices.

The thread does what the thread does. One commenter checks the historical record and finds NSA has recommended 384-bit curves since 2015 under CNSSP-15 and RSA-3k for a decade — the list hasn't changed, so an analysis built on the list changing is reading tea leaves. Another, an ops engineer, states the practical problem that neither essay solves: you can configure X25519MLKEM768 for TLS key exchange today, but Let's Encrypt doesn't offer post-quantum auth, and no commercial hardware SSH key supports ML-DSA or a hybrid. That's not a disagreement about cryptography. It's a disagreement about whether the constraint is trust or procurement, and both men are right about their own half.

## Dario Amodei approved torrenting 5M books from LibGen, lawsuit filings say — 1,115 points

**1,115 points** · 639 comments · [twitter.com](https://twitter.com/i/trending/2130681329087906197) · [HN discussion](https://news.ycombinator.com/item?id=50826766)

The submission points at a Twitter trending page, which is useless, but the thread carries the actual document: the third amended complaint in *Concord Music Group et al. v. Anthropic, Dario Amodei and Benjamin Mann*, filed December 4 and mirrored at torrentfreak.com/images/concord-anthropic-tac.pdf. Read the filing rather than the headline.

What it alleges, with deposition citations: Anthropic's founders used BitTorrent to pull from LibGen and its mirror PiLiMi, and — this is the part that makes officers defendants rather than the company — that Amodei "personally discussed, directed, and authorized" the torrenting, and that recently produced evidence shows him "planning and participating" in it. Paragraph 74 has Amodei sharing a Wikipedia entry with OpenAI colleagues that described LibGen as containing "more than 2.7 million books and 58 million science magazine files," with the paragraph above it explaining that the library is illegal. The named plaintiffs are music publishers — Concord, Universal, ABKCO — suing over lyrics, with 714 works in Exhibit A. The "5 million books" figure in the headline comes from the Bartz record, not this complaint.

The thread's best correction is temporal: this happened while Amodei was at OpenAI, so "Anthropic CEO" is wrong by about four years. The thread's worst take is that this is a copyright-reform debate. It isn't, legally. *Bartz* already settled that training on lawfully acquired books is fair use. The allegation here is acquisition — and the document is built so that the "we didn't know what LibGen was" defense dies at paragraph 74, in the defendant's own words.

## Cloudflare's forced withdrawal of 1.1.1.1 from Belgium — 972 points

**972 points** · 595 comments · [blog.cloudflare.com](https://blog.cloudflare.com/1111-withdrawal-from-belgium/) · [HN discussion](https://news.ycombinator.com/item?id=50836021)

On January 2, Cloudflare stops answering DNS queries from Belgian IP addresses on 1.1.1.1. The order came from the French-speaking Commercial Court of Brussels at the request of two rightsholders, DAZN and The 12th Player, directed at Cloudflare, Google and Cisco jointly, with penalties of €100,000 per day of noncompliance. Cloudflare is appealing and expects to lose the interim anyway.

The company's reasoning is worth reading rather than summarizing: filtering a public resolver per-jurisdiction requires building a geo-fenced censorship appliance with a rightsholder-maintained blocklist, and the day it's built, every other court in Europe queues up. Quad9 already left France rather than do it. So the users lose the resolver.

What's actually going to break is the long tail nobody administers. Routers, thermostats, and sensors ship with 1.1.1.1 hardcoded; the owner has no setting to change and no memory of configuring it. Those devices don't fail loudly. They fail as "the internet is down," and the person debugging it will not think to check which resolver their thermostat uses. A commenter calls DNS-level blocking what it is — punishing the postal service for the contents of the mail — but the deeper problem is that copyright enforcement has found a layer where the collateral damage is invisible to the enforcement mechanism.

## Danish nonprofit Facebook alternative passed its two-year goal in two days — 806 points

**806 points** · 359 comments · [maccus.fr](https://maccus.fr/en/theta-danish-social-network/) · [HN discussion](https://news.ycombinator.com/item?id=50836606)

Theta is a cooperative-run Danish social network, groups-first, funded by eight Danish foundations and operated by Os & Data. It opened its beta on December 6. Ritzau put it at 86,000 users by the morning of December 8; Os & Data told AFP it was 98,000 the next day. The stated goal was 50,000 users and 500 volunteer-run groups by the end of 2028.

Note the coincidence that will confuse anyone skimming: there is a second story called Theta on the page today, a model that edits neural network weights in latent space. Different project, different country, no relation.

The thread's skepticism is the useful part, because it's specific rather than reflexive. One commenter who has built something similar says donation-funded social networks get a launch spike and then a flat cost line, and the two don't have the same shape. Another makes the distinction that decides whether this works: the reason Danes are stuck on Facebook is not features, it's that the local football club, the school parents' group, and the scouts all live there. Groups-first is the right bet for exactly that reason — and the metric that matters in six months is not 98,000 accounts, it's how many of those groups stopped posting the same thing in two places.

## After Oakland installed classroom air purifiers, kids missed less school — 722 points

**722 points** · 342 comments · [oaklandside.org](https://oaklandside.org/2026/12/04/after-oakland-installed-classroom-air-purifiers-kids-missed-less-school/) · [HN discussion](https://news.ycombinator.com/item?id=50828982)

A study run in January and February 2025 across two Oakland schools found airborne bacteria down and illness-related absences down after air purifiers went into classrooms and common spaces. The district has since put units in every preschool, every special-education classroom, every nurse's office and every main office.

Two caveats, both fair. The pilot was two schools, and the hardware came from Protect/ED, a company the district already partners with — this is a district presentation, not a peer-reviewed trial, and the person presenting it works for the district. But the effect size is the argument: an absenteeism drop large enough to change a school's funding formula is not the kind of result a small sample produces by accident, and the mechanism is unglamorous enough that there's no incentive to fake it.

The comment thread is the best part, because half of it is people who already knew this. Airborne transmission was the settled science of 2021 and got quietly un-settled by institutional inertia. A second camp points at CO2 — classrooms fill up over the day, cognitive performance tracks the buildup, and nobody measures it. The honest summary is that we ran a global experiment in 2020, learned that air handling is public health infrastructure, and then stopped, because a purifier in every classroom has no vendor with a lobbying budget and no ribbon to cut.

## LibreOffice downloads and donations surge as Europe grows wary of US tech — 635 points

**635 points** · 270 comments · [theregister.com](https://www.theregister.com/software/2026/12/08/libreoffice-downloads-and-donations-surge-as-europe-grows-wary-of-us-tech/5315394) · [HN discussion](https://news.ycombinator.com/item?id=50827884)

This is the same story the last roundup covered from the Document Foundation's own blog at 351 points, resubmitted from The Register on the same numbers — so treat the 635 as a second audience, not a second data point. The numbers: roughly 4 million downloads a month in July and August, 4.5 million in September, 5.5 million in October, nearly 6 million in November. That's over 45% quarter-on-quarter growth.

Italo Vignoli's framing is the one to keep: "forty years of mistakes" that left Western digital infrastructure in a handful of US companies, all coming due at once. The Register's read is blunter — tariff threats and capricious policy are bad for business, and European procurement officers are now doing the arithmetic on switching costs against the risk of being cut off.

Downloads are not migrations, and a download is the cheapest possible signal of intent. But the donation line moving with it is a different kind of evidence, and it's the one that suggests this isn't just curiosity. Still, the number to watch next quarter is not downloads. It's whether any large public-sector body publishes a completed migration, because every "digital sovereignty" program in Europe has so far produced announcements rather than case studies.


## Olo — A whole desktop for Linux, in the spirit of BeOS — 575 points

**575 points** · 288 comments · [olo-desktop.com](https://olo-desktop.com/) · [HN discussion](https://news.ycombinator.com/item?id=50829167)

A Wayland window server and 24 native apps in Rust on one shared kit, for Fedora 44 and 45 on x86_64, MIT licensed, installing alongside GNOME without touching it. Tabs on the top-left of every window, a menu bar inside each window, a Deskbar, seven tiling layouts per workspace, and a spatial file manager. BeOS's windowing model, rebuilt.

The claim in the marketing copy that will make people close the tab: "every window is directly readable by AI agents." Underneath it is the thing that actually matters. Agent Armada keeps persistent fleets of Claude Code, Codex, Antigravity and Pi sessions with verified resume and a shared vault, and the command palette is ranked by a small model trained locally on your own choices. The author showed up in the thread to say what the site doesn't: it's his daily driver, expect bugs, and "I have my agents fix or add things as I hit them."

That sentence is the story. A desktop environment — window server, file manager, terminal, text editor, the most integration-heavy software category there is — built by one person with agent labour, and shipped at a quality that got 575 points from people who are hard to impress with UI. Commenters complained about the Claude-flavoured copy, and they're right that it reads as generated. It probably is. The build is the argument.

## Qwen-SVG — 543 points

**543 points** · 80 comments · [github.com](https://github.com/QwenLM/Qwen-SVG) · [HN discussion](https://news.ycombinator.com/item?id=50837516)

A specialist model for generating SVG rather than raster images, from the Qwen team. The thread explains why this is more interesting than it sounds: SVG is a code output, so a model that's good at it is a model that can draw things that are editable, scalable, and diffable — and the results don't have the tell-tale diffusion texture that makes generated images obvious at a glance.

The context is a running HN in-joke that turned into an informal benchmark. Somebody posted a 3D ASCII pelican on a bicycle last year, the format spread, and now there's a secondary market in testing models on vector art they were never trained for. A commenter notes they'd been fine-tuning general models for SVG with "limited result" and had been hoping for a specialist. This is that.

The skepticism worth keeping: a specialist model is also a narrower model, and "good at SVG" measured by humans looking at pelicans is not a benchmark. But the direction is right. The interesting frontier for image generation isn't photorealism, it's output formats a human can edit — and everyone building diffusion pipelines is on the wrong side of that.

## Run iOS 27 as an App on Android — 494 points

**494 points** · 169 comments · [github.com](https://github.com/tiann/iDroid) · [HN discussion](https://news.ycombinator.com/item?id=50833569)

tiann/iDroid packages iOS into an Android app. The thread's verdict from people who actually ran it: it boots, it's full of holes — swipe gestures get eaten by Android so there's no back navigation, camera doesn't work, wifi doesn't connect. Fine as a demo, not usable.

The technically literate comments are the valuable ones. This is the latest in a long line of XNU-based ports: Apple TV on Xiaomi boxes, watchOS on an iPod Nano, macOS in Linux user space. The reason it keeps happening is that "binary" and "source" stopped being meaningfully different once models could read machine code, and Darwin's kernel is public.

The use case nobody in the submission mentions is the one that might actually matter: automated iOS testing without owning a rack of Apple hardware. A commenter building an Android client for a task manager says running the decrypted IPA under PlayCover on a Mac works, and something like this could remove the Mac from the loop. That's a real cost centre. "iOS on your Pixel" is a stunt; "iOS CI on commodity ARM" is a product.

## The bitter lesson ate your AI factory — 455 points

**455 points** · 306 comments · [zmievsa.org](https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/) · [HN discussion](https://news.ycombinator.com/item?id=50727922)

Stanislav Zmiev's argument, published in October and resurfacing now: every workflow layer we build above a model gets eaten by the next model. Code completion, prompt engineering, harness engineering, spec-driven development, loop engineering, software factories — he lists them as tombstones, and says most of us keep using them for months after they've stopped helping.

The evidence he marshals is the part that makes this more than a hot take. Dan Luu ran 26 testing instructions and several popular testing skills against agents implementing Zstd, and "no additional instructions" beat the average while the popular skills underperformed. Kun Chen measured that instructing agents to do TDD makes them worse. On DeepSWE, a near-bare mini-swe-agent matched Claude Code and Codex CLI.

The thread's strongest objection is that "specs are unnecessary" is an unhinged claim if you've ever shipped anything in a regulated or domain-heavy environment — the model cannot infer requirements that nobody wrote down, and that's the whole job. A second objection is more interesting: the chess analogy cuts both ways, because it turns out 1997-era consumer hardware running 2026 engine logic would have beaten both Kasparov and Deep Blue. Improvement wasn't all search and scale. Some of it was understanding, and it survived.

## Kimi K3.1 Pro performs comparably to Claude Mythos 5 on our new cyber ranges — 446 points

**446 points** · 152 comments · [aisi.gov.uk](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges) · [HN discussion](https://news.ycombinator.com/item?id=50826435)

AISI's benchmark, and the headline finding is about the open-weight gap rather than either model. Kimi K3.1 Pro, released October 2026 with open weights in November, matches Claude Mythos 5 — the closed frontier of June 2026 — on three new cyber ranges. That holds the gap at the 4–7 months AISI estimated in July, while the absolute capability keeps climbing. Neither model finished the hardest range.

The detail that matters more than the score: Kimi refused none of the tasks. AISI did not need to jailbreak it, did not abliterate it, and used it as released through the API. For an open-weight model, "no refusals" is not a safety property, it's a statement about what's available to anyone who downloads it. AISI says the ranges now include hardened defenses rather than a planted attack path, which makes the comparison more meaningful than the earlier ones.

The thread splits between people extrapolating to nation-state swarms and people correctly noting these are internal benchmarks from an institute most commenters hadn't heard of. The honest reading sits in the middle. A number like this doesn't tell you a model will take down a company; it tells you the capability is no longer gated behind an API agreement, and that the timeline for policy to catch up has been set by the release schedule of a Chinese lab.

## A bill to provide for federal oversight of frontier AI — 418 points

**418 points** · 324 comments · [sarajacobs.house.gov](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf) · [HN discussion](https://news.ycombinator.com/item?id=50833479)

The SAFE AI Act, a discussion draft from Rep. Sara Jacobs, and it is a serious piece of legislative drafting rather than a press release — 113 pages, a table of contents, definitions that have been thought about. Read the definitions, because they're where these bills usually die.

Frontier model means 10^26 integer or floating-point operations, and — critically — that threshold is *cumulative*: original training plus any later fine-tuning, RL, or other modification. A model produced by modifying a frontier model, including by fine-tuning, distillation, quantization, pruning or merging, is itself a frontier model unless the modifier proves to the new Center for AI Standards and Innovation that it has no capability above the risk threshold. Title VII lets CAISI bar the release of weights pending an accepted remediation plan. Section 802 imposes liability on developers for reasonably foreseeable third-party injuries regardless of the degree of care exercised. Funding is $300M a year with $200M appropriated without further action, and Titles II–VII sunset after ten years.

The thread is unanimous on one point and it isn't partisan: as drafted, this ends open-weight model development in the United States. The derived-model clause reaches quantization and merges, the liability clause is strict, and the weights provision is a release ban. Whether or not that's the intent, it's the effect, and the comparison commenters keep making is to Chinese labs that face none of it. Worth noting too: the definition of "artificial intelligence" in §3 is the 2023 OECD boilerplate about systems making "predictions, recommendations, or decisions," which is broad enough to cover a spreadsheet.

## .NET Framework flaw lets unauthenticated attackers run code — 332 points

**332 points** · 135 comments · [radar.cloudflare.com](https://radar.cloudflare.com/zero-wire/dotnet-framework-aspnet-iis-rce) · [HN discussion](https://news.ycombinator.com/item?id=50828804)

Cloudflare's own writeup is behind a block that won't serve the body, so this section is written from the thread — where, unusually, the practitioners are more useful than the vendor. The flaw is in the old Framework's runtime compilation pipeline, reachable unauthenticated on IIS-hosted ASP.NET. .NET Core and .NET 5 and later are not affected.

Two operational details from people who got hit. The first: the default IIS website enables the .NET Framework by default, so shops that migrated everything to .NET Core still had an exposed attack surface they didn't know existed — one commenter says their probe hit came in through exactly that. The second: the Cloudflare page said no exploitation as of December 8, while the UK's NCSC was already aware of active exploitation, which is the kind of discrepancy that matters when you're deciding whether to patch tonight.

The larger point in the thread is about the economics of defense. Three separate people describe moving to managed services not because they're better but because "I can pass the accountability on to them." That's a real market signal: the maintenance burden of self-hosted infrastructure has crossed the line where a competent team can keep up, and the WAF bill is now cheaper than the on-call rotation.

## Meta's Universal Brain Model: one encoder for five brain devices, 113k hours — 324 points

**324 points** · 206 comments · [github.com](https://github.com/facebookresearch/universal-brain) · [HN discussion](https://news.ycombinator.com/item?id=50832741)

One foundation model that reads EEG, MEG, intracranial EEG, fMRI and fNIRS, pretrained on 113,000 hours of recordings and adapted to 74 tasks across NeuralBench, with per-device tokenizers feeding a shared encoder. MIT licensed, 1.1k stars, one commit. Weights and paper are out.

The most useful comment in the thread is a correction to the coverage rather than the paper: this is brain *activity*, not thoughts, and the distance between the two is the same as the distance between a CPU fan and the computation. The second is a hardware argument from someone who reconstructs cardiac activity from ECG — reading dipoles from outside the skull is underdetermined, and the inverse problem doesn't get easier because the model is bigger.

Both are right, and both miss why this matters anyway. A single encoder that generalizes across five very different recording modalities is the unglamorous prerequisite for everything else — clinical BCI, sleep staging, seizure prediction, and yes, the advertising applications a commenter immediately thought of. The science is a shared representation. The risk isn't mind reading. It's that a cheap, general brain-activity model makes "which content maximally stimulates" a measurable question, and only one company on earth has both the model and the ad auction.

## Backblaze customer found a tracking pixel that sent user file names to LinkedIn — 318 points

**318 points** · 75 comments · [arstechnica.com](https://arstechnica.com/information-technology/2026/12/backblaze-customer-found-a-tracking-pixel-that-sent-user-file-names-to-linkedin/) · [HN discussion](https://news.ycombinator.com/item?id=50828924)

A Bluesky user browsing B2's file interface noticed several trackers loaded, one of them LinkedIn's. Security researcher Simon Fondrie-Teitler traced it: clicking a filename fires a request to `px.ads.linkedin.com/wa/` with a payload that looks like noise, base64-decodes and gunzips into JSON, and at the bottom — under `attributes` — sits `data-file-details-name` with the clicked filename including its path, plus an upload timestamp.

Backblaze's CEO says the third-party tool has been removed from signed-in pages and that they're still investigating the cause. Ars Technica notes the company accidentally shipped a Facebook pixel on some website pages in 2021, which turns "isolated incident" into "recurring pattern."

The technical detail that should bother people isn't the filename. It's the encoding. A base64-and-gzip payload containing structured metadata is not an accident of a tag manager — somebody chose an opaque format for data they presumably knew shouldn't be leaving. And the vector is the most boring one available: a third-party script include on a page every paying customer sees. You cannot audit what you didn't write, and "we removed it" is not an answer to "how long, and who received it." For a backup company, the product is the promise that nobody sees your filenames.


## Looks like the intelligence explosion will happen in 2027 after all — 266 points

**266 points** · 445 comments · [lesswrong.com](https://www.lesswrong.com/posts/f9PajMLmBYzmWzyDv/q3-5-timelines-update-looks-like-the-intelligence-explosion) · [HN discussion](https://news.ycombinator.com/item?id=50822139)

The AI 2027 authors, plus Thomas Larsen and others, updating their timeline because METR estimated that Anthropic is now making AI progress about twice its historical rate — with a range of 1.3× to 3× — and guessed that roughly 80% of the current acceleration is attributable to AI. That puts their scenario five months ahead of where they had it. All of them now put Superhuman AI Researcher at some point in 2027, assuming no deliberate slowdown, and put 35–65% on top-expert-dominating AI that can automate all white-collar work.

Read the post as what it is: a public bet by the people with the most professional capital invested in being right about this, revised in the direction that costs them the least credibility. That doesn't make it wrong. It does mean the update deserves the same scrutiny as a vendor's benchmark.

The thread's best objection isn't "AI is overhyped," it's definitional. A commenter points out that a large fraction of white-collar work is navigating social and political relationships, and that if intelligence is partly emergent from those relations, then a model that automates "the work" while leaving the relations untouched hasn't automated the job — it's automated the part that was already documentable. The other good comment is from a working engineer who can see the benchmark numbers climbing and can't see it in his own day. Both observations are probably true at once, which is the least satisfying and most likely answer.

## How much water and electricity does AI use? — 258 points

**258 points** · 274 comments · [openai.com](https://openai.com/index/how-much-water-and-electricity-does-ai-use/) · [HN discussion](https://news.ycombinator.com/item?id=50828791)

OpenAI's own numbers, for July 2026, which is the first useful thing about them: real request logs from the data centers that served them, not a model of a model. The second useful thing is scope — they're reporting both water consumed at the data center and water consumed generating the electricity, which is the distinction that explains why published estimates have ranged over three orders of magnitude, from "a bottle of water per email" to "five drops per prompt."

The framing is also the part to be suspicious of. The post repeatedly describes the resource cost as a property of the query — "the amount of water and power it takes to answer a ChatGPT or Codex query" — and never as a procurement decision the company made. A commenter catches it precisely: the piece uses "we" when describing the infrastructure they built and drops the subject entirely when describing the resource use. That's not a lie. It's a grammatical choice that moves the accounting off the balance sheet and onto the user.

The thread adds the two comparisons that complicate the story in opposite directions. Golf courses use roughly 1.46 billion gallons a day in the US against 47.8 million for data centers — so in aggregate, AI is not the water problem. And the local question is nothing like the aggregate one: a data center drawing from a stressed watershed has an impact that the national average cannot see. Marginal versus average is the whole argument, and no vendor will publish the marginal number because it's the one that varies by site.

## Apple tests locking iPhone apps over missed device payments — 248 points

**248 points** · 242 comments · [geekspin.co](https://geekspin.co/apple-tests-locking-iphone-apps-over-missed-device-payments/) · [HN discussion](https://news.ycombinator.com/item?id=50835942)

Apple's support document, published December 7, describes "Managed Financing": buy an iPhone 15 or newer on iOS 27.2 through a participating reseller, the reseller enrolls the device, you install apps that can't be deleted until the phone is paid off, and if you miss a payment the lender can put it into Restricted Mode where apps go dim or show "App Not Allowed." When the balance clears, the lender removes the apps.

The framing is "easier to buy an iPhone." The mechanism is a remote kill switch on selected applications, administered by a third-party creditor, with the phone's owner unable to remove the software that administers it. Apple says some apps — Support, App Store — can't be restricted, which is the tell: the parts that keep you in the ecosystem stay on.

Commenters who have worked in device financing note this already exists in some markets via third-party MDM, so Apple is productizing something that was previously a workaround. The more interesting thread is about what it does to the second-hand market: a used iPhone becomes a device with an unknown financing state, and the buyer has no way to check. And the framing question answers itself. Nobody is financing a phone because it's easier to buy. They're financing because the price of entry passed their ability to pay it, and the product being built is a way to make default painful.

## Proofs for Free — 241 points

**241 points** · 77 comments · [elm-lang.org](https://elm-lang.org/news/proofs-for-free) · [HN discussion](https://news.ycombinator.com/item?id=50826406)

Elm's news post wouldn't render — the page is a JavaScript shell that returns 20 characters to every extractor — so this is written from the thread, which spent its energy on the word "correct." The argument, as commenters reconstruct it: a strong type system means a program that compiles has already proven a set of properties for free, in the tradition of Wadler's *Theorems for Free*. The top comment's objection is the one to keep: good functional languages give you *safety* — bad thing X can never happen — not *correctness*, and the post oversells the gap between them in a way that will mislead anyone who hasn't written a specification.

The other substantive comment is a taxonomy argument: "correct by construction" is a special case of "correct by proof" where the correctness statement happens to be provable by induction over the definitions, which is why immutability is easy and a distributed consensus protocol is not.

The reason this got 241 points on a page full of security vulnerabilities is the implicit pitch: at 20 or 30 pull requests per person per day, unit tests stop being a confidence mechanism and something closer to an incantation. Whether type-level proofs scale to that world is genuinely open. But the question — what certifies this code, and how much does the certification cost — is the same one being asked of every AI-generated diff, and nobody has a better answer than a compiler that refuses.

## Vevo Is Ending Operations, but the Music Videos Will Remain — 239 points

**239 points** · 122 comments · [rollingstone.com](https://www.rollingstone.com/music/music-news/vevo-ending-operations-music-videos-1235672327/) · [HN discussion](https://news.ycombinator.com/item?id=50817238)

Vevo launched December 8, 2009 as a joint venture between Google and three of the four major labels, to build "a premium home for music videos" at the moment YouTube was becoming one. Seventeen years later the board has called it: sales and video operations wrap by March 30, and the catalogue stays on YouTube, which is where everyone was watching it anyway.

The obituary writes itself — a premium brand that existed to solve a licensing problem YouTube had already solved by being the place people went. But the structural detail is more interesting than the nostalgia. Vevo's whole reason for existing was that labels wanted a controlled surface with better ad rates than a UGC platform. TikTok, Shorts, and the label's own channels all do that better now, and the middleman's margin went to zero.

One thing worth flagging for anyone who keeps local copies: the videos aren't going anywhere because YouTube is the distribution, not because Vevo's archive is being preserved somewhere. That's a single point of failure that has been a single point of failure for two decades, and the thread's tone suggests most people have made peace with it.

## DeepSeek reportedly seeks a $250B valuation in a Shanghai IPO — 237 points

**237 points** · 125 comments · [maccus.fr](https://maccus.fr/en/deepseek-ipo-250-billion/) · [HN discussion](https://news.ycombinator.com/item?id=50842707)

Reuters, December 10, two people with knowledge: DeepSeek wants around $250 billion, aims to file its Shanghai listing application by February 6, 2027, and to start trading around mid-2027. That would be nearly triple its October valuation. No price has been set and no document has been filed, so this is a leaked target, not a number.

The multiple is the argument. A commenter does the comparison the coverage mostly avoids: Anthropic listed at roughly $1.5 trillion on about $60 billion of annualized revenue, and DeepSeek is asking for $250 billion on revenue reported in the hundreds of millions, from a business whose inference is largely free to users. Whether that's a bubble or a strategic national asset being priced by a state that wants one is the real question, and reporting from Reuters can't answer it.

Worth noting where this story physically came from: maccus.fr, which the thread identifies as a marketing agency that publishes AI-summarized news. The facts trace back to Reuters and the attribution is honest about that, but it's the second story today where the top-voted link is an aggregator rather than a primary. That's not a scandal. It's what the front page looks like when wire services are paywalled and everyone else rewrites them.

## Anthropic tries to block Claude from being used to crack security systems — 233 points

**233 points** · 204 comments · [bbc.com](https://www.bbc.com/news/articles/cmg46px4gee7o) · [HN discussion](https://news.ycombinator.com/item?id=50825328)

**228 points** · 241 comments · [claude.com](https://claude.com/changelog/cyber-safeguards-cryptanalysis) · [HN discussion](https://news.ycombinator.com/item?id=50811208)

Anthropic's own changelog is more precise than the BBC's coverage, so read that. As of December 8, the Usage Policy prohibits using Claude to develop novel or improved methods to break widely used cryptography, or to solve the mathematical problems that cryptography's security relies on. The safeguards are live on Opus 5.5, Fable 5.2 and Mythos 5.2, apply to everyone including customers in the Cyber Verification Program, and are expected to touch under 0.006% of Opus sessions. Anthropic explicitly says the change may block legitimate work — the design of new cryptography, number theory, computational complexity theory.

That last sentence is the honest part and the damning part. A lab that believes its own model can advance a 25-year-old open problem in elliptic curves has decided the correct response is to prevent its customers from asking, including the ones who are trying to build the replacement. The thread's reports are already the natural consequence: users who tripped the classifier on firmware work and old iPads, moved to local abliterated models, or stopped using Claude for anything that touches a low-level system.

The strategic point a commenter makes is the one Anthropic should worry about. Restricting your own model while competitors — including open-weight Chinese models that refuse nothing, per AISI's benchmark two sections up — keep the capability doesn't reduce the capability. It reduces your market share among the people who understand it. That may be a defensible trade if you believe the capability is genuinely dangerous. It is not defensible if the restriction is meant to be the industry's answer, because the industry has no enforcement mechanism and no members who agree.

## AlphaFold Kinome: Mapping the internal wiring of the cell — 225 points

**225 points** · 32 comments · [deepmind.google](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/) · [HN discussion](https://news.ycombinator.com/item?id=50838361)

AlphaFold 3 predicted structures. Kinome predicts *function* — specifically, which kinase phosphorylates which site on which protein, which is how cells route signals. Confirming a single one of those relationships in a wet lab is a slow, expensive assay; there are tens of thousands of kinases, substrates and sites. DeepMind is releasing over 150 million predictions across six species with EMBL-EBI into the AlphaFold Database, plus a skill for Google Antigravity.

The thread's most useful comment comes from someone who works on exactly this and is appropriately careful: AlphaFold's structural predictions are unreliable enough that using them directly is a risk, but using the model as a blunt instrument to collapse the search space — generate 150 million hypotheses, test the ones that matter — is a different and much safer application. That's the correct way to read every protein-model result of the last four years, and almost nobody says it out loud.

The practical value is in the negative space. A predicted phosphosite that no known kinase is predicted to hit is either a modelling gap or a genuinely unassigned pathway, and either way it's a paper. That's what a good database release does: it doesn't answer the question, it tells you which experiments are no longer worth running.

## The cold sore virus is now a leading suspect in Alzheimer's disease — 206 points

**206 points** · 98 comments · [sciencealert.com](https://www.sciencealert.com/common-herpes-virus-linked-to-44-higher-odds-of-alzheimers-major-study-finds) · [HN discussion](https://news.ycombinator.com/item?id=50831834)

A meta-analysis in *Open Forum Infectious Diseases* finds HSV-1 infection associated with a 48 percent higher risk of Alzheimer's or dementia — and the article is careful to say that's relative, not absolute: 1 percent becomes 1.48 percent. (The URL slug still says 44; the body says 48. Trust the body.) The evidence base is observational, so it establishes association and not causation, which the authors say themselves.

The thread's structural objection is the best one and it isn't hostile. HSV-1 exposure is near-universal — roughly two-thirds of adults under 50 globally, per WHO — so a study that compares "exposed" to "unexposed" is mostly comparing people whose immune systems handle it to people whose immune systems don't. If that's the real variable, then the finding is about immune competence, and HSV-1 is a marker rather than a cause. Which would still be useful, and would point at a completely different intervention.

Worth noting what makes this a story now rather than in 2005: the amyloid hypothesis has spent a decade failing trials, and the field's willingness to look at pathogens went up as its confidence in the alternative went down. That's not a good reason for a hypothesis to be true. It is a good reason for one to finally get funded.

## Also new, below the sections

- **[Surviving the RAMpocalypse: swap, zram and zswap on Linux](https://blog.bosscher.ch/posts/linux_memory_hierarchy/)** · 318 points. The most useful systems post on the page: page types, what's reclaimable with and without swap, and why zram changes the calculus on a machine with 8GB and no disk.
- **[Ask HN: What are the best resources/examples for writing well?](https://news.ycombinator.com/item?id=50820868)** · 408 points, 239 comments. The perennial thread, and still better than most writing courses, mostly because people recommend specific sentences rather than rules.
- **[GPUI Has Its Own Repository](https://zed.dev/blog/gpui-own-repository)** · 290 points. Zed's Rust UI framework moves out of the editor repo, Apache 2.0, on crates.io. Nathan Sobo's post is a good short piece about why Electron was a ceiling.
- **[Gemini Transcribe 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/)** · 281 points. Google's speech-to-text release, third transcription model launch on the front page in a week.
- **[Private equity is making pet care worse, vets and owners say](https://www.berkeleyside.org/2026/12/07/private-equity-veterinarian-pet-care)** · 267 points. Four Berkeley clinics bought up; two vets left to open their own; one owner built a watchdog site after his dachshund died. Local reporting that generalizes.
- **[Transferring human thoughts into Qwen](https://ruxytrace.com/research/thought-transfer/)** · 266 points. A sub-1% adapter maps public intracranial recordings into layer 18 of Qwen2.5-7B; 21 of 100 sentences came back word for word. The authors are unusually clear that it needs implanted electrodes and a cooperative speaker.
- **[Launching S3 Wormhole](https://www.daemonology.net/blog/2026-12-02-Launching-S3-Wormhole.html)** · 264 points. Colin Percival's cross-AZ data transfer cost play. Read the comments for the argument about whether it's clever routing or a tariff arbitrage that AWS closes next quarter.
- **[Fortinet confirms FortiManager auth bypass exploited in the wild](https://www.fortiguard.com/psirt/FG-IR-26-290)** · 227 points, and **[Cisco Secure Email Gateway unauthenticated root RCE](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW)** · 214 points. Fortinet's advisory ships IOCs and a file path to check; Cisco's page 404s the advisory body, which is its own comment on the state of things. A commenter counts four root-level Cisco email vulnerabilities in under a year.
- **[SwiftCrossUI](https://swiftcrossui.dev)** · 226 points. SwiftUI-shaped API, native widgets on macOS, Linux, Windows, iOS, Android and tvOS. Not a drop-in replacement, and the honest framing on the site says so.
- **[Raspberry Pi 5 sees suspend to RAM support](https://blog.adafruit.com/2026/12/07/raspberry-pi-5-finally-sees-suspend-to-ram-support/)** · 220 points. Long-requested, finally in the firmware; the thread immediately asks about CM5 and about reverse-engineering the blob.
- **[All software sucks (2007)](https://harmful.cat-v.org/software/)** · 220 points. Uriel's list, resurfaced. Half the comments are arguing about whether "suckless" means reliable or just old.
- **[Plasma physics progress towards fusion energy](https://www.fusionenergybase.com/articles/fusion-physics-part-2-plasma-physics-progress-towards-fusion-energy-lawson-criteria)** · 200 points. Lawson criteria, confinement, and the comment that ruins the mood: breeding enough tritium for 1 GW of D-T fusion needs on the order of 500 GW of heavy-water fission.

## Still on the page

124 of the 200+ stories were covered in the last four roundups. 44 of them have moved by 8 points or more since last reported:

| Story | Last | Dec 10 |
| --- | --- | --- |
| [Theta – A foundation model trained on neural network weights directly](https://weightspacelabs.ai/theta/) | 400 (12-09) | 595 (+195) |
| [Why are we taking AI executives seriously?](https://news.ycombinator.com/item?id=50822944) | 682 (12-09) | 836 (+154) |
| [Solitaire shows ads on Windows 11, charges $19.99 a year to remove them](https://www.windowslatest.com/2026/12/09/solitaire-was-free-from-windows-3-0-to-windows-7-now-it-shows-mattress-ads-on-windows-11-and-wants-19-99-a-year-to-go-ad-free-on-one-pc-and-some-paying-players-say-ads-came-back/) | 426 (12-09) | 548 (+122) |
| [Anneal – Formal verification for Rust programs in Lean 4](https://github.com/google/anneal) | 713 (12-09) | 769 (+56) |
| [The EU is sneaking Chat Control through the backdoor](https://www.thomasfazi.com/p/the-eu-is-sneaking-mass-surveillance) | 1,029 (12-09) | 1,073 (+44) |
| [Kodak Revives Microfilm for Long-Term Records Preservation](https://www.kodak.com/en/company/press-release/kodak-revives-microfilm-for-long-term-records-preservation/) | 451 (12-09) | 495 (+44) |
| [On Donald Knuth’s lecture “Claude and The Art of Computer Programming”](https://www.lesswrong.com/posts/g4fRpj6S9joAhSkWk/donald-knuth-near-the-end) | 1,061 (12-09) | 1,101 (+40) |
| [I am curious about the anti-AI motivations](https://twitter.com/ID_AA_Carmack/status/2130364067005251907) | 477 (12-09) | 517 (+40) |
| [Ask HN: I'm burned out](https://news.ycombinator.com/item?id=50808749) | 1,098 (12-09) | 1,135 (+37) |
| [Tell HN: Ten years ago I asked HN for help](https://news.ycombinator.com/item?id=50805617) | 1,514 (12-09) | 1,543 (+29) |
| [Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) | 1,278 (12-09) | 1,307 (+29) |
| [State of AI, 2026](https://openrouter.ai/state-of-ai/2026) | 599 (12-09) | 625 (+26) |
| [Un cri de Cœur chiffré: restricting LLM usage for cryptography research is bad](https://web.eecs.umich.edu/~paulgrub/essay.html) | 480 (12-09) | 504 (+24) |
| [Local LLM development is here?](https://blog.klabbet.com/2026/12/07/local-llm-development-is-here/) | 492 (12-09) | 507 (+15) |
| [Life has seven secrets but I can only remember one at a time](https://www.experimental-history.com/p/life-has-seven-secrets-but-i-can) | 355 (12-09) | 370 (+15) |
| [Intel confirms hyper-threading flaw across multiple CPU generations](https://www.techpowerup.com/355512/intel-confirms-hyper-threading-flaw-across-multiple-cpu-generations-no-fix-planned) | 435 (12-08) | 449 (+14) |
| [Alpöge claims proofs for ABC, Vojta, and other major number theory conjectures](https://twitter.com/__alpoge__/status/2130080183470411888) | 776 (12-09) | 788 (+12) |
| [Rex is now available to everyone](https://www.superlogical.com/updates/rex-available-to-everyone) | 1,103 (12-06) | 1,114 (+11) |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | 1,024 (12-06) | 1,035 (+11) |
| [Ask HN: Is learning a waste of time?](https://news.ycombinator.com/item?id=50797973) | 1,013 (12-09) | 1,024 (+11) |
| [So all software is free as in money now?](https://matduggan.com/so-all-software-is-free-as-in-money-now/) | 682 (12-09) | 693 (+11) |
| [The bitter lesson for agent memory](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory) | 705 (12-08) | 715 (+10) |
| [How fast can you break an elliptic curve?](https://ecdlp.live/) | 291 (12-07) | 301 (+10) |
| [How far behind are open-weight models?](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) | 823 (12-06) | 832 (+9) |
| [CleanYourTV: Remove Ads and Bloat from Android TV and Google TV](https://cleanyour.tv) | 604 (12-06) | 613 (+9) |
| [Into which trinitarian heresy hath ye fallen?](https://blesswrong.com) | 589 (12-06) | 598 (+9) |
| [The need for at least a third mobile OS option](https://blog.ovalerio.net/archives/3359) | 467 (12-07) | 476 (+9) |
| [OpenSSH adds support for composite ML-DSA 87 / ECDSA p384](https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94) | 426 (12-07) | 435 (+9) |
| [21-year-old Linux kernel flaw enables firewall bypass via crafted IPv6 packets](https://orca.security/resources/blog/21-year-old-linux-kernel-flaw-enables-firewall-bypass-via-crafted-ipv6-packets/) | 355 (12-08) | 364 (+9) |
| [How to find and upgrade SSH and PGP keys using P‑256, ED25519, and Curve25519](https://sethmlarson.dev/how-to-find-and-upgrade-256-bit-curve-keys) | 355 (12-06) | 364 (+9) |
| [FreeCAD 26.3 released, moving to three releases a year](https://github.com/FreeCAD/FreeCAD/releases/tag/26.3) | 338 (12-08) | 347 (+9) |
| [Android 17 running in a browser tab on Linux compiled to WebAssembly](https://wasmdroid.dev/) | 336 (12-08) | 345 (+9) |
| [Frank Miller has died](https://www.hollywoodreporter.com/movies/movie-news/frank-miller-dead-batman-dark-knight-returns-sin-city-1236771716/) | 335 (12-09) | 344 (+9) |
| [How Hot Are Mitochondria?](https://matthewleighton.substack.com/p/how-hot-are-mitochondria) | 332 (12-07) | 341 (+9) |
| [GameStop exits its entire Bitcoin position at below purchase price](https://www.coindesk.com/business/2026/12/08/gamestop-exits-all-of-its-bitcoin-position-at-nearly-20-below-purchase-price) | 297 (12-09) | 306 (+9) |
| [DKIM was introduced at a unlucky time; or, happy 20 years of CVE-2008-0166](https://dreamstation.systems/personal/dkimdebian.html) | 235 (12-06) | 244 (+9) |
| [Lawmakers Probe Data Security at ID Verification Firms](https://krebsonsecurity.com/2026/12/lawmakers-probe-data-security-at-id-verification-firms/) | 208 (12-08) | 217 (+9) |
| [LLM UI smells and how to avoid them](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb) | 1,146 (12-09) | 1,154 (+8) |
| [Pelican Ride – a 3D ASCII pelican on a bicycle, rendered in a single pre](https://chetaslua.github.io/pelican-ride/) | 715 (12-08) | 723 (+8) |
| [Show HN: I found a dead Microsoft URL on a $3 shirt and registered it](https://defyallchallenges.com/) | 537 (12-09) | 545 (+8) |
| [After the Lead Detonation in Iowa](https://www.science.org/content/blog-post/after-lead-detonation-iowa) | 366 (12-09) | 374 (+8) |
| [Finding a zero-day RCE in Zoom's custom video codec](https://mrbruh.com/zoom/) | 336 (12-09) | 344 (+8) |
| [What AI math is like: a look into the sub-n-log-n multiplication algorithm](https://vitalik.eth.limo/general/2026/12/07/what_ai_math_is_like_a_look_into_the_sub-n-log-n_multiplication_algorithm.html) | 258 (12-08) | 266 (+8) |
| [Why did big pharmaceutical companies abandon antibiotics?](https://www.construction-physics.com/p/why-did-big-pharmaceutical-companies) | 237 (12-09) | 245 (+8) |

Three notes on the table. The top row is the day's most interesting number and not its biggest story: Theta — the weights-in-latent-space model, not the Danish social network — went 400 → 595 in a day, which for a research post with a demo is the signature of people trying it rather than reading it. The AI-executives Ask HN at 836 is the only thread on the page that grew by more than 150 points without a new artifact behind it, because the argument doesn't need one. And the crypto cluster is now visibly decelerating: the joint OpenAI/Anthropic statement is flat at 1,260, P-256's obituary at 498, OpenSSH's composite-key commit at 435, and the only thing still climbing is the essay about who should be allowed to work on the problem — which is the actual fight.

## Throughline

Three threads, and they braid.

**The reconciliation was done by the customer.** GitHub's payout bug was found by one maintainer exporting his own transactions. The .NET surface was found by a commenter noticing his default IIS site still had the old runtime enabled. Backblaze's pixel was found by a user watching the network tab on a page he pays for. Cloudflare's Belgian users will find out on January 2, when things stop resolving and nothing tells them why. In every case the vendor's monitoring said fine, because the vendor was measuring the thing it built rather than the thing it promised. The distinction between those two is the entire content of trust, and it is expensive to close, which is why nobody closes it until a customer does.

**The cryptography argument has finished being about mathematics and is now about institutional authority.** Two essays today take the same set of facts — 256-bit curves are compromised or close to it, migrate to ML-KEM and ML-DSA — and reach opposite conclusions, because one asks who wrote the list and the other asks what month you can ship. The thread answers both with the thing neither essay can fix: there is no commercially available hardware key that supports the algorithms everyone agrees you need. Meanwhile the SAFE AI Act would put the whole question under a new Commerce center with a compute threshold that reaches quantization and a strict-liability clause, and Anthropic has decided the right response to its own model's math ability is to refuse the question. Nobody disagrees about the capability any more. They disagree about who administers it, and every answer proposed today is a permissions system.

**And the price of certification is the only scarce thing left.** AISI's ranges say an open-weight Chinese model now matches a six-month-old closed frontier model at offensive cyber, and refused none of the tasks — which means the benchmark itself is now the scarce artifact, not the capability. AlphaFold Kinome is valuable because it tells you which experiment not to run. Olo exists because one person pointed agents at the boring 90% of a desktop environment. The bitter-lesson post argues the workflow layers are all dead, and the counter-argument in its own thread — that a 2026 engine on 1997 hardware would have beaten Deep Blue — is the one that survives: some of what looked like search and scale turned out to be understanding, and understanding is what you can't buy by the token.

Put together, the page is unusually coherent about one thing. Every story that got real engagement today involves a claim someone could check — a transaction export, a request log, a benchmark with a published range, a database release with 150 million falsifiable predictions, a complaint with paragraph numbers and deposition citations. The stories that got upvoted on vibes were the desktop screenshots and the pelican. Everything else came with a receipt, and the receipts are the point.
