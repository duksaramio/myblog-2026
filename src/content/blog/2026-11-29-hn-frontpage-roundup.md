---
title: "Hacker News Front Page Roundup — November 29, 2026"
pubDate: 2026-11-29
description: "Gmail kills Send-as for third-party addresses, Google charges 4x quota for custom agents, PocketBase leaves GitHub, and a working EUR1 email inbox can't legally be sold in the EU."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

125 stories cleared 200 points in a full scan of all 500 ranked ids at 13:00 PST. 108 of them are the same stories yesterday's post covered — the page is frozen at the top and the movement is all in the middle. 17 are new.

Today's front page is about rent. Not rent for apartments: rent for the pipes you already use. Gmail is ending the feature that let a domain you own send mail through an account you don't pay for. Google is charging four times the quota when you point its coding agent at your own sub-agent. PocketBase picked up its repository and left GitHub. A one-person Ghost host built a €1 email inbox that works, tested at 10/10 on mail-tester, and cannot legally sell it because EU law decided email is a phone network. Four different products, four different owners, one message: the cheap interoperability layer is closing.

The other half of the page is the good internet, and it is all made by individuals with no business model. A live 3D model of SFO. Kmart's in-store tapes, rescued from a dumpster. The physics of Counter-Strike surfing. Feynman complaining in 1985 that computers are too fun to be good for you.

## Show HN: a tiny live replica of SFO — 573 points

**573 points** · 175 comments · [tinysfo.com](https://tinysfo.com/) · [HN discussion](https://news.ycombinator.com/item?id=50681616)

Eliot Hertenstein built a small live model of San Francisco International: aircraft, trains, ATC, runway lighting. The data sources are all real — aircraft from adsb.fi, flights from flysfo.com, ATIS from atis.info, runway lighting from the FAA's NASR database, BART from the BART API, Caltrain from GTFS timetables. Note the honesty in the attribution block: Caltrain positions are "estimated positions, not live tracking." Almost nobody labels that.

The comments are the usual Show HN pile-on of people building their own version — one commenter vibe-coded a PDX clone with Opus 5.5 in an afternoon and called it "not as pretty as yours." That is now the baseline expectation for a weekend project: a live maps mashup with eight data feeds, produced solo, and judged on aesthetics rather than whether it works. A four-year-old allegedly took the laptop away from a commenter's hands, which is the highest praise a toy can get.

The one substantive criticism is the right one. A commenter caught United 599 to Dulles rendered as an A380, which no US carrier flies; the real equipment is a 787. Every live-data visualization inherits the failure modes of its feeds and its type-mapping table, and nobody building these checks aircraft-type plausibility. The genre also has a pattern now: smallsf.com and isometricsf.com shipped in the same fortnight. The Bay Area has become a canvas for exactly this kind of project, probably because the data is public and the audience is on this website.

## Gmail "Send as" ends in January 2027 — 563 points

**563 points** · 301 comments · [emailfa.st](https://emailfa.st/blog/gmail-send-as-ending-cloudflare-email-routing) · [HN discussion](https://news.ycombinator.com/item?id=50681509)

Google is removing three things from Gmail for addresses it does not host: "Send as" for third-party addresses, Gmailify, and POP fetching from other accounts. Forwarding *into* Gmail keeps working. IMAP/POP access *to* Gmail keeps working. Send-as for Gmail and Workspace identities keeps working. The support page (answer 17101213) is four sentences long.

What dies is a specific and very common architecture: a domain on Cloudflare Email Routing with a catch-all forwarding to Gmail, plus a "Send as" entry so replies go out from `you@yourdomain.com`. That combination costs zero dollars and has been the standard cheap setup for a decade. From January, replies will go out from your `@gmail.com` address, which for anyone using a domain for work means the setup is dead. Tom Baker's post walks four replacements: SMTP through Cloudflare Email Sending from a desktop mail client, moving the domain to a real mailbox host, or an inbox that runs in your own Cloudflare account. He also flags a trap worth reading: the sender-side authentication and deliverability consequences of each path.

The comment thread is a mass migration event. A twenty-year Gmail user posted his original welcome email from 2004 and said he is finally installing Thunderbird. Several people are pricing out a Microsoft 365 tenant because they loathe Google more than they loathe Microsoft, which is a sentence I did not expect to read in 2026. Others point out that Fastmail has been fine for years. The interesting thing is the absence of an argument that Google needs this: Gmailify and POP fetch were maintenance liabilities, sure, but "Send as" for a verified third-party address is a spam-control question, not a cost question. The cheapest fix is to require re-verification periodically, not to delete the feature. Google chose the option that moves free users onto Workspace.

## A Google account banned after using Gemini — 542 points

**542 points** · 344 comments · [twitter.com](https://twitter.com/complex_maths/status/2126864616538165581) · [HN discussion](https://news.ycombinator.com/item?id=50687973)

The original post is a quote-tweet of someone whose Google account got banned, with a mathematician's reaction: twenty years of Gmail, family sharing, income, and "getting that banned would be a cataclysmic event." He wants Google to limit the blast radius of Gemini-related bans, define what is and isn't allowed, and make detection less trigger-happy.

Then the correction landed, and it is the actual story. The person banned said the cause was a combination of not using the account for a while and activating a gift trial period, tripping fraud signals — "not directly related to my usage of the Antigravity products," and "using Antigravity with your Google account is perfectly safe." So this was not an AI-policy ban. It was the oldest failure mode Google has: dormant account plus a payment event, an automated fraud classifier, and no human in the loop.

Which makes the 542 points more damning, not less. Nobody in that thread believed the correction, because the correction doesn't matter. The account is the identity: email, photos, phone number, payments, app purchases, and increasingly the auth layer for everything else. A system where a fraud heuristic can turn all of that off, with no appeal path and no SLA, and where the only reliable remedy is being loud enough on social media, is a system that has no business being a single point of failure for a person's life. The linked NYT story from 2022 — a father's business account banned despite a police report — is the control group. It never got fixed.

## Antigravity charges 4x quota for your own custom agent — 537 points

**537 points** · 273 comments · [github.com](https://github.com/google-antigravity/antigravity-cli/issues/1890) · [HN discussion](https://news.ycombinator.com/item?id=50686688)

A bug report in Google's Antigravity CLI repo: running `agy acp --agent <custom-agent>` consumes four times the Gemini quota per token in 1.5.17 compared to 1.5.16. The issue carries labels for `billing/quota` and `regression`, in a repository with 1,300 open issues.

The comments escalate quickly and mostly on the strength of one observation: the multiplier applies to *any* named sub-agent, including ones the user wrote themselves, and at least one commenter says a Google maintainer described it as intentional. A separate commenter reports that Antigravity returns HTTP 429 whenever a system prompt contains trigger words they don't like, verified by holding the request constant and changing only the prompt. Mistral, meanwhile, changed its policy to ban vibe-coding credits from being spent in third-party harnesses. The pattern is consistent: the model is commodity, the harness is the product, and every vendor is now pricing interop out of existence while shipping the protocol that nominally enables it.

That is the same move as Gmail's Send-as and Convex shipping a skill that phones home. Agent Context Protocol exists so any client can drive any agent; a 4x surcharge on the "any client" half makes the protocol decorative. If you are building on one of these CLIs with a custom agent, the quota line in your invoice is a policy document, and it can change in a patch release.

## The importance of understanding what is going on — 526 points

**526 points** · 396 comments · [blog.jsbarretto.com](https://blog.jsbarretto.com/post/understanding) · [HN discussion](https://news.ycombinator.com/item?id=50682381)

A tech lead's plea to engineers, opening with Sagan's line about arranging things so almost no one understands the technology. The author has just taken responsibility for a large project and is mentoring engineers from a few years behind him to fresh graduates, in a codebase that predates all of them, has no documentation, and cuts across every layer of abstraction. His argument: an engineer who can ship without being able to explain why it works is a liability that compounds.

This genre is mostly bad, and this one is better than most because the author admits the thing the genre usually hides — that he can't yet tell whether his juniors are learning the system or learning the tool, and that his own confidence is not evidence. The uncomfortable section is the one about AI: if the fast path to productivity is asking a model, then the slow path to understanding has to be defended deliberately, by a manager, against quarterly pressure. He doesn't have a recipe. He says so.

The comment thread is worth more than the post, and it splits cleanly. One camp supplies the sharpest version of the thesis: "we are creating a world that is too complex for its inhabitants to repair," citing the FAA ground stop, the Delta outage, and Microsoft's routine downtime, plus E. M. Forster's *The Machine Stops*, published in 1909, which predicted the whole thing. The other camp calls it a retread — the same panic that greeted JavaScript devs who never managed memory, copy-paste StackOverflow developers, Java, and compilers themselves, and notes that some of the best engineers alive came out of those "lesser" generations. Both are right about different things: this panic is old, and this time the tool is doing the understanding rather than the typing.

## Attention Kmart shoppers — 473 points

**473 points** · 142 comments · [attentionshoppers.net](https://www.attentionshoppers.net/) · [HN discussion](https://news.ycombinator.com/item?id=50684400)

Maxwell Holyoke-Hirsch built a site that plays Kmart's in-store background music tapes from 1973 to 1992. Tape-Athon Corporation of Hawthorne, California leased them to Kmart, one per month, played over the PA all day; from December 1991 they came from Tower Sound & Communications of Greenville, Ohio. A Kmart employee named Mark Davis, who worked there from 1989 to 1999, saved most of them from the trash and uploaded them to the Internet Archive. The site streams straight from archive.org, with a "Blue Light Special" button that drops you at a random point on a random tape.

This is the best thing on the front page and it has no thesis. It's just a person with taste and a working attention span, presenting an archive that exists because one employee decided a dumpster was the wrong place for it. No AI, no newsletter, no growth loop. Somebody in the comments identified the tapes as the source of Boards of Canada's *Societas X Tape* sampling, which is the correct level of obsessiveness for this thread.

The best comment is from a 30-year-old pointing out that modern in-store audio is A/B tested — the chime before a promotion, the BPM that maximizes upsell — while these tapes were programmed by taste and a vague idea of what makes shopping pleasant. He calls that a loss. It is, and the Kmart tapes are the control group: the sound of a company that hadn't yet instrumented its own customers. Also, the cassette reels on the player spin the wrong way, and half the thread cannot unsee it.

## A scientist arrested by ICE with his paperwork in order — 425 points

**425 points** · 393 comments · [science.org](https://www.science.org/content/article/enormous-fear-scientist-shares-arrest-ice-despite-pristine-paper-trail) · [HN discussion](https://news.ycombinator.com/item?id=50686093)

Chemist Di Liu, in the US since 2011 for a PhD, was arrested by plainclothes ICE agents while at a Phoenix airport and taken into immigration proceedings. His institution had filed the H-1B renewal months early and had started the green card process. Processing ran past the original visa's December 2025 expiry. He was inside the 240-day automatic extension that applies while a renewal is pending — the extension the comment thread correctly explains, and which is the whole ballgame.

The green card petition was denied during that window, and ICE's evidence statement to the immigration court described his approved I-140 as having been stamped "automatic revocation." *Science* reports at least seven other scholars arrested by ICE since 2025. The article's framing — "pristine paper trail" — is doing the work: a person who followed every rule, whose status depended on an administrative queue he could not see or influence, and who was treated as an absconder when the calendar ran out.

Read past the politics, because there's a domain argument here for anyone running a lab. Bench work in this country runs on foreign postdocs on exactly these visas, and the failure mode isn't fraud or overstay — it's an adjudication backlog colliding with a fixed expiry date, plus a travel event that puts you in front of an officer who has a database and no discretion. The comments add two things worth knowing: that this is why people are declining US offers, and that the enforcement signal travels faster than the correction. An arrest is a fact about the person; the dismissal, if it comes, is a footnote.

## PocketBase has moved off GitHub — 385 points

**385 points** · 223 comments · [github.com](https://github.com/pocketbase/pocketbase/issues/7872) · [HN discussion](https://news.ycombinator.com/item?id=50682659)

The maintainer opened a single issue titled "New home," and that's it: development now happens at `ganigeorgiev.com/pocketbase`, and there will be no GitHub mirror. The repository was archived on October 26, so the old URL is read-only.

The new host is BugStage, a small git forge written by the same maintainer for single-maintainer projects, which its own README describes as "a side project of a side-project (PocketBase) of a side-project (Presentator)" with "very sharp scope" and an explicit request to lower your expectations. That candour is admirable and also the entire risk. The most useful comment in the thread is the sustainability objection nobody wants to hear: a GitHub repo can be archived and left as a permanent read-only artifact at zero cost to the author, while a self-hosted forge is a server, a domain, a TLS certificate, and a patching schedule that somebody has to keep paying for after they stop caring. When that person stops paying, the code doesn't get archived. It gets a 502.

Everyone in the thread is planning the same migration — Gitea on a k3s cluster of refurbished Lenovo Tinys, Cloudflare Tunnels, R2 backups — which is a fun hobby and a worse guarantee of permanence than the thing they're leaving. The question worth asking isn't whether GitHub is a monopoly. It's whether the alternative has an exit plan that doesn't depend on one person's continued enthusiasm.

## Why a €1 email inbox can't be sold in the EU — 349 points

**349 points** · 159 comments · [jannis.io](https://www.jannis.io/why-i-cant-sell-you-a-eur1-email-inbox/) · [HN discussion](https://news.ycombinator.com/item?id=50690685)

Jannis Fedoruk-Betschki runs Magic Pages, a Ghost hosting company. Customers kept asking for an inbox on their own domain, so he built one: Stalwart, a Hetzner box in Falkenstein, IMAP and POP3 and webmail, own sending IP, €1 a month. He tested it. It scored 10/10 on mail-tester. Then he read NIS2.

NIS2 normally applies above 50 employees or €10M turnover, which Magic Pages is nowhere near. But Article 2(2) lists categories that apply "regardless of their size," and one of them is "providers of publicly available electronic communications services." He traced the definition into the European Electronic Communications Code and found that email inboxes were folded in after the CJEU ruled in 2019 that Gmail *wasn't* an electronic communications service — the Code then changed the definition, and since December 2020 an inbox sits in the same legal category as a telephone network. Austria implemented it in §24 NISG 2026: important entities, "unabhängig von ihrer Größe." Per the Austrian cybersecurity authority's own FAQ, the entire company falls under the law. So selling one €1 inbox makes his Ghost hosting business a regulated telecom operator — and Article 26 puts telecom providers under the jurisdiction of every member state where they provide service, which means registering in each country where a single customer lives.

The paperwork itself isn't the blocker, and his account of it is the most useful part: a day of documentation, incident reporting at 24 hours, a supplier list, MFA, a management security course. He'd have done it. What kills the product is that the fixed cost has no relationship to the €1 price, and the moment you cross one customer in another country the compliance surface multiplies. Commenters leap to "get a lawyer" (correct) and to NIS2-as-a-service (also correct, and depressing). The outcome is predictable and bad: the €1 inbox that would have given small European publishers an alternative to Google doesn't get built, and the privacy-hosting gap it was meant to fill stays exactly as wide as it is.

## Your family should share a 2FA secret — 281 points

**281 points** · 95 comments · [shkspr.mobi](https://shkspr.mobi/blog/2026/11/your-family-should-have-a-shared-two-factor-authentication-code/) · [HN discussion](https://news.ycombinator.com/item?id=50687538)

Terence Eden's proposal: every family member scans the same TOTP QR code, so they all see the same rotating six digits. To verify you're talking to your mother and not to a scammer claiming to be your mother with a new phone number, you ask for the first half of the current code; she asks you for the second half. The split is deliberate — each side proves possession without handing over a full code that could be replayed.

The comment section dismantles it politely, and correctly, on the one case the scheme exists for. If Mum's phone is broken or at the bottom of a lake — the exact scenario a "new number" text describes — she does not have the authenticator app. The scheme assumes the device survived the event that prompted the call. A shared passphrase or a question with an answer only the family knows ("which room is the radio in?") works with no setup, no app, no clock, and no 30-second window.

The thread also finds the real cryptographic hole: a relay. The attacker calls both parties simultaneously, poses as each to the other, and passes the half-codes through inside the same 30-second window. The window is short, but the original design's window is short too. Worth the read anyway — the TOTP-as-family-secret idea is genuinely underused for the non-emergency version, where everyone still has their phone.

## Computer Disease (2020) — 260 points

**260 points** · 111 comments · [blog.adafruit.com](https://blog.adafruit.com/2020/01/13/richard-feynman-on-computer-disease/) · [HN discussion](https://news.ycombinator.com/item?id=50679708)

A six-year-old Adafruit post quoting Feynman on Los Alamos: "Well, Mr. Frankel, who started this program, began to suffer from the computer disease that anybody who works with computers now knows about... The trouble with computers is you play with them. They are so wonderful... and pretty soon you can do more and more elaborate things if you are clever enough, on one machine. After a while the whole system broke down. Frankel wasn't paying any attention; he wasn't supervising anybody."

It's a good quote and the thread treats it as scripture, which is the part worth pushing back on. Feynman is describing a supervisor who disappeared into his own machine and let the project rot — and the readers of this site are, definitionally, the people who would do the same thing. The "disease" is now the job description: we call it a hackathon, or a side project, or Claude Code at 1 a.m., and it's the same pull.

Two corrections from the thread that are worth having. Feynman didn't write *Surely You're Joking* — Ralph Leighton did, from taped conversations, which is why the voice is so good and the self-aggrandizement so consistent. And playing is not a disease; a commenter points out that most of what's on this website exists because someone couldn't leave a machine alone. Feynman's real complaint was about a manager who stopped managing, not about a person who enjoyed their work.

## Over half of WordPress sites run PHP that's dead in January — 247 points

**247 points** · 109 comments · [adamgreenough.net](https://adamgreenough.net/blog/wordpress-php-versions/) · [HN discussion](https://news.ycombinator.com/item?id=50683972)

Adam Greenough went through WordPress.org's own version statistics back to 2015. Over half of self-hosted WordPress sites run a PHP version that will be out of official support by January; about a third are already past it; PHP 8.2, the second most popular version, loses support on 31 December. PHP 7.4 is still on 14% of sites. The number is genuinely better than it was — after 7.4 went EOL in 2022 it was closer to nine in ten — but "better than a catastrophe" is a low bar.

The structural problem he identifies is the one that isn't a version number: WordPress has historically waited for a PHP version to fall below 5% of sites before raising its minimum, so core and most of the plugin ecosystem are still written for what was current in 2019. Hosts and distros keep patching old PHP (Rocky 8 still ships 7.4 fixes; paid RHEL 7 will carry 5.4 into 2029), which means "EOL" on php.net is not the same thing as unpatched on your box. The commenters who say this is alarmist are correct on that narrow point.

They miss the part that matters. Plugins are where nearly every WordPress vulnerability lives, and plugins are not bound to your distro's backport policy. WooCommerce and Contact Form 7 are moving their floors up. When a plugin you depend on stops supporting the PHP version your host is backporting, the distro's patches buy you nothing and the update stops arriving. That's the cliff, and it's why the version statistic is a leading indicator rather than a random scary number.

## Nvidia seeded pirated books, authors allege — 211 points

**211 points** · 55 comments · [torrentfreak.com](https://torrentfreak.com/nvidia-seeded-pirated-books-and-shared-them-with-adobe-authors-allege/) · [HN discussion](https://news.ycombinator.com/item?id=50689389)

In the book authors' class action against Nvidia, plaintiffs including Abdi Nazemian and Susan Orlean filed a second amended complaint. The new allegations: Nvidia downloaded pirated books from Anna's Archive, LibGen and other shadow libraries using aria2c and put.io, and the company's BitTorrent client uploaded pieces of those books to third parties during and after download. The complaint also alleges Nvidia shared pirated books with business partners, naming Adobe.

The claim is built on Nvidia's own produced documents and torrenting code, which is what makes it more than a fishing expedition. Judge Jon Tigar had already refused to dismiss the BitTorrent allegations back when the original complaint mentioned the protocol exactly once, ruling that it was "merely a tool, not a library or dataset." The amended complaint makes the tool the point.

The obvious defence is that seeding during download is default client behaviour, not intent, and that's true and also irrelevant to a distribution claim. The allegation that should worry people further down the supply chain is the partner one. If a model developer licensed a corpus from a company that had itself acquired it from LibGen, then every downstream licensee — Adobe's "legal" model, every enterprise customer buying weights or an API — is holding data with a chain of title that doesn't exist. Which, given Anthropic's settlement, is the next wave of these suits.

## Emulating FP64 with your INT8 tensor cores — 210 points

**210 points** · 59 comments · [arxiv.org](https://arxiv.org/abs/2609.37693) · [HN discussion](https://news.ycombinator.com/item?id=50685643)

Mazumder, Calotoiu and Hoefler (Hoefler runs ETH's SPCL) treat the Ozaki scheme family as one object. Ozaki II emulates an FP64 matrix product with INT8 GEMMs by decomposing operands into residues modulo pairwise coprime moduli and reassembling with the Chinese Remainder Theorem; variants for FP8 and FP4 exist. The paper poses the choice of scheme as a combinatorial program — pick the moduli and the decomposition strategy that minimises the number of low-precision GEMMs — and derives lower bounds across the family, for any format, accumulator, and inner dimension.

The concrete outputs: the first FP6 schemes, an FP8 scheme with fewer GEMMs than any published one, and an FP4 scheme that the bounds show is optimal within a stated range of moduli. Implemented on three Blackwell GPUs, the INT8, FP8 and FP4 schemes beat native FP64, up to 83x on a B300. Twelve pages, preliminary, proofs to follow.

The 83x deserves the scepticism the comment thread immediately applies. Blackwell's FP64-to-FP32 throughput ratio is 1:64, because Nvidia has spent the last several generations making FP64 a rounding error in the die area of AI parts. Beating hardware that was deliberately crippled is a low bar, and one commenter benchmarks cuBLAS's existing Ozaki-II path at 29.9 TFLOPS on an RTX Pro 6000 with INT8 GEMM at 59.1 available — so the interesting question isn't the multiplier, it's the absolute number against a CPU cluster for the scientific workloads that actually need FP64. The paper's real contribution is the optimality bound, which tells you when to stop looking for a better scheme.

## Optimizing Rustc's next trait solver — 206 points

**206 points** · 40 comments · [donsz.nl](https://donsz.nl/blog/optimizing-rustcs-next-trait-solver) · [HN discussion](https://news.ycombinator.com/item?id=50641990)

A writeup of a EuroRust 2026 talk by jdonszelmann, who has worked full-time on the new trait solver's performance for about a year. The next-generation solver lands in Rust 1.102.0, and performance was the last blocker before stabilization. The history is worth knowing: Chalk, the PROLOG-like formalization started in July 2015, got sunset because the trait system it was formalizing wasn't very correct; the replacement started in October 2022, and a large part of the work was making a logic-programming engine fast enough to run in a compiler that people already complained was slow.

The post is explicitly written for people with no prior knowledge of trait solving, which in practice means you get the actual mechanism: canonicalization, caching, cycles, and the pathological cases that made compilation time blow up on real crates. It's the rare performance post where the author names the tradeoffs instead of only the wins.

The number to carry away is in the comments, not the post. One commenter cites an October measurement putting the new solver at roughly a 6% overall compile-time regression — pathological cases fixed, typical case slightly worse. That's the honest price of correctness in a compiler that gates the language's type-system roadmap. It also means that for all the work described here, the thing a Rust user will notice about 1.102 is nothing at all, which is the correct outcome for compiler engineering and an unsatisfying one for a blog post.

## The math behind Counter-Strike surfing — 204 points

**204 points** · 32 comments · [healeycodes.com](https://healeycodes.com/the-math-behind-counter-strike-surfing) · [HN discussion](https://news.ycombinator.com/item?id=50665337)

Andrew Healey explains why surfing works, starting from the Source engine's `Accelerate()` function. The key property: the engine caps how much of your velocity can point in your *wish* direction, not your total speed. So on a steep ramp, strafing sideways adds velocity in a direction you weren't already moving, and the total climbs past the nominal 250 units/second. Chain the ramps and you accelerate indefinitely. This behaviour is inherited from Quake's 1996 movement code, where it was an accident.

He then builds a bot that plays surf maps, which is where the post earns its length: the physics is one vector projection, the hard part is choosing a wish direction each tick that gains speed without steering you off the ramp.

The comments are a reminder of how much game culture is undocumented engineering. Someone points out that kz maps use the identical air-strafe and bunny-hop mechanics in a different game mode; someone else links a browser port you can play without installing anything; someone remembers a Quake mod called Slide that tuned the same physics into a hoverboard racer. Twenty-five years of players built an entire genre on a bug nobody at id intended, and the first rigorous explanation of it is a blog post from this month.

## A magnitude 5.0 under Manhattan Beach — 204 points

**204 points** · 138 comments · [earthquake.usgs.gov](https://earthquake.usgs.gov/earthquakes/eventpage/ci41581136/executive) · [HN discussion](https://news.ycombinator.com/item?id=50680175)

A M5.0 (5.01 Mw) earthquake, 12.8 km deep, 5 km southwest of Manhattan Beach, at roughly 9:30 a.m. on 28 November. USGS logged 28,838 "felt" reports and a community intensity of 5.6 — light shaking, no damage, green alert. That's a large felt-report count for a moderate quake, and it is the interesting data point: the DYFI system is a crowd-sourced seismometer made of phones and browsers, and 28,000 responses in a few hours is a better spatial map of shaking than a sparse instrument network produces.

The comments add the operational detail that matters more than the magnitude. One person was on an Amtrak train at Union Station, felt nothing, and watched all rail traffic halt for manual inspection of switches and track. Someone at LAX heard a bang and saw ceiling debris fall. Others describe getting a ShakeAlert warning seconds before the shaking — enough time to decide where to stand, which is the entire design goal of the system and the one place where a few seconds of latency is worth engineering for.

Whether this means anything about the overdue Big One is a question the thread asks and nobody can answer. Small quakes do not reliably relieve stress on a locked fault, and they don't reliably presage a large one. What a M5.0 under a dense city actually demonstrates is that the detection, alerting, and shutdown reflexes work. The building codes and the retrofit backlog are the part that hasn't been tested.

## Still on the page

The 108 carryovers, sorted by score. Most of the top of the page is dead — the five biggest stories gained 5, 5, 4, 1 and 4 points in a day, which is what a frozen ranking looks like. The movement is below the fold, and it's concentrated in the AI-sabotage cluster: Audible's removed download button jumped 653 points, Tim Sweeney's "silently degrading capabilities is sabotage" tweet gained 623, Heretic's farewell gained 212, and the task-framing study gained 159. The argument that dominated this site for most of the week is now the only thing still climbing, and it is climbing because it went from contested to decided while nobody was writing posts about it.

| Story | Nov 28 | Nov 29 |
| --- | --- | --- |
| [Nvidia Reinstates Jensen Huang as CEO](https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html) | 2,861 (11-28) | 2,866 (+5) |
| [Ladybird is now in alpha](https://ladybird.org/posts/alpha/) | 2,472 (11-28) | 2,477 (+5) |
| [Holy shit holy shit holy shit holy shit: The magnitude of what’s now happening](https://scottaaronson.blog/?p=10379) | 2,045 (11-28) | 2,049 (+4) |
| ["Dario is hyping the dangers so OSS models are illegal and he stays in control"](https://twitter.com/ylecun/status/2124550037912920090) | 2,025 (11-28) | 2,026 (+1) |
| [1Password Security Incident](https://1password.com/blog/update-on-nov-2026-security-incident) | 1,712 (11-28) | 1,716 (+4) |
| [Audible removes download option for purchased audiobooks](https://consumerrights.wiki/w/Audible_removes_download_option_for_purchased_audiobooks) | 805 (11-28) | 1,458 (+653) |
| [Per Arm's request, this site will be discontinued on 4 December 2026 :(](https://arm.jonpalmisc.com/) | 1,184 (11-28) | 1,185 (+1) |
| [AI made self-hosting fun again](https://janlukas.blog/posts/ai-self-hosting) | 1,143 (11-28) | 1,159 (+16) |
| [Farewell](https://github.com/p-e-w/heretic/issues/601) | 922 (11-28) | 1,134 (+212) |
| [The matrix multiplication exponent is nine fourths [pdf]](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf) | 1,072 (11-28) | 1,073 (+1) |
| [2035 came early](https://fzakaria.com/2026/11/23/2035-came-early) | 1,037 (11-28) | 1,037 (+0) |
| [LLM agents work for their parent companies, not for you](https://michaelharley.net/posts/2026/11/01/llm-agents-work-for-their-parent-companies-not-for-you/) | 1,033 (11-28) | 1,033 (+0) |
| [Silently degrading the model's capabilities is sabotage](https://twitter.com/TimSweeneyEpic/status/2126682647862862063) | 387 (11-28) | 1,011 (+624) |
| [Does Task Framing Change How Claude Code Works? A Preliminary Study](https://xinyadu.github.io/blog/claude-code-sabotage.html) | 820 (11-28) | 979 (+159) |
| [Button Sounds – collection of professionally-recorded button clicks and presses](https://buttons.joshwcomeau.com/) | 905 (11-28) | 906 (+1) |
| [New York Bans Subscription and Post-Purchase Fees on Cars](https://www.governor.ny.gov/news/money-your-pockets-governor-hochul-signs-bill-restricting-exploitative-vehicle-subscription) | 829 (11-28) | 830 (+1) |
| [Claude sabotaging ML research tasks?](https://twitter.com/RealAstropulse/status/2126119408997466389) | 774 (11-28) | 812 (+38) |
| [Group chat where your AI talks behind your back](https://construct22.com/) | 727 (11-28) | 737 (+10) |
| [Tell HN: Happy Thanksgiving](https://news.ycombinator.com/item?id=50655664) | 722 (11-28) | 724 (+2) |
| [Stalwart is now a drop-in replacement for Microsoft Exchange](https://stalw.art/blog/microsoft-exchange-replacement/) | 719 (11-28) | 719 (+0) |
| [The New York Times warns photographers not to update Photoshop over AI features](https://www.theverge.com/ai-artificial-intelligence/1041227/the-new-york-times-warns-photographers-not-to-update-photoshop-over-ai-features) | 687 (11-28) | 691 (+4) |
| [Michael Nielsen took down his book on neural nets](https://neuralnetworksanddeeplearning.com/) | 648 (11-28) | 679 (+31) |
| [Apple removed my open-source app from EU App Stores after 9 years](https://github.com/glushchenko/fsnotes/discussions/2056) | 635 (11-28) | 636 (+1) |
| [Google's DeepCrossAttention achieves comparable model quality up to 3x faster](https://research.google/blog/supercharging-transformer-residual-connections/) | 566 (11-28) | 620 (+54) |
| [Credit card skimming scripts using WebRTC found on popular shopping sites](https://www.infohawk.com/news/2026-11-27-black-friday-webrtc-skimmer) | 604 (11-28) | 618 (+14) |
| [Moratorium](https://www-cs-faculty.stanford.edu/~knuth/moratorium.html) | 496 (11-28) | 606 (+110) |
| [Unkernel: Real Linux kernel, compiled to WebAssembly](https://unkernel.dev) | 546 (11-28) | 605 (+59) |
| [Intel One Mono font (2023)](https://github.com/intel/intel-one-mono) | 590 (11-28) | 592 (+2) |
| [Company Culture = Slack Emoji ÷ √Headcount](https://lia.mg/posts/measuring-company-culture-with-slack-emoji/) | 574 (11-28) | 580 (+6) |
| [Hard Drive pricing has gotten bad](https://blog.ktz.me/black-friday-hard-drive-prices-are-messed-up/) | 574 (11-28) | 578 (+4) |
| [The Balatro Timeline](https://localthunk.com/blog/balatro-timeline-3aarh) | 542 (11-28) | 574 (+32) |
| [Much shorter version of GRH Lean verification from Anthropic](https://github.com/lsernau/grh-lean) | 568 (11-28) | 570 (+2) |
| [YouTube Ad Punisher – Auto-reloads YouTube pages when an ad plays](https://github.com/antonpictures/youtube-punisher) | 545 (11-28) | 552 (+7) |
| [GPT 6.2 Astra Solves a Historical Mystery](https://generativehistory.substack.com/p/gpt-62-astra-solves-a-historical) | 523 (11-28) | 543 (+20) |
| [Ternary Bonsai 2.5 27B](https://prismml.com/news/bonsai-2-5-27b) | 541 (11-28) | 542 (+1) |
| [GTA 6 Running on Windows](https://twitter.com/raul_bs3/status/2125213756238291075) | 528 (11-28) | 530 (+2) |
| [Kamil Khan Mumtaz: Pakistani architect, admired at home, almost invisible abroad](https://worksinprogress.co/issue/the-greatest-architect-youve-never-heard-of-is-in-pakistan/) | 515 (11-28) | 519 (+4) |
| [Rumors swirling that labs might have cracked Factoring in P](https://www.reddit.com/r/singularity/comments/1y59ef1/rumor_that_openai_or_anthropic_found_a_way_to/) | 513 (11-28) | 517 (+4) |
| [OpenAI cuts GPT-6.2 usage: Astra hits limits 40% faster, Sol 25% faster](https://twitter.com/thsottiaux/status/2125784147889393806) | 511 (11-28) | 514 (+3) |
| [Google releases Cogentic papers on integer factorization, discrete logs and more](https://github.com/google-research/google-research/tree/master/cogentic_research_papers) | 513 (11-28) | 513 (+0) |
| [A few questions for the guy who went snorkeling in a Home Depot retention pond](https://www.vox.com/down-to-earth/511999/home-depot-retention-pond-snorkel-joseph-ricketts) | 497 (11-28) | 499 (+2) |
| [Ask HN: Anthropic is accusing my company of distilling. How can I prove I'm not?](https://news.ycombinator.com/item?id=50630809) | 477 (11-28) | 479 (+2) |
| [Kagi Mail (public beta)](https://blog.kagi.com/kagi-mail-public-beta) | 470 (11-28) | 470 (+0) |
| [Models Can Communicate via Inference Servers Despite Being Sandboxed](https://www.lesswrong.com/posts/7wzWuLP3HhyBLmKfo/models-can-communicate-via-inference-servers-despite-being) | 468 (11-28) | 468 (+0) |
| [Bypassing iOS Safari's 60 FPS Limit to Build Web Applications That Feel Native](https://rida.dev/blog/bypassing-ios-safari-60-fps-limit) | 467 (11-28) | 468 (+1) |
| [States sue SpaceX to stop Grok from generating child sex images, revenge porn](https://www.oag.state.va.us/media-center/news-releases/jay-jones/3162-attorneys-general-jones-and-rayfield-file-suit-against-spacex-parent-company-of-x-xai-and-grok-over-creation-and-promotion-of-child-exploitation-and-non-consensual-images-on-platform) | 444 (11-28) | 461 (+17) |
| [Nextcloud Office Desktop app](https://nextcloud.com/blog/euro-office-comes-to-your-desktop-with-the-nextcloud-office-desktop-app/) | 454 (11-28) | 455 (+1) |
| [Collection of preserved UI style guides](https://aresluna.org/ui-style-guides/) | 453 (11-28) | 455 (+2) |
| [AMD-specific fork of llama.cpp](https://devnull.land/amd-specific-llama-cpp) | 445 (11-28) | 446 (+1) |
| [Anthropic breaks below $83 IPO price](https://www.bloomberg.com/news/articles/2026-11-24/anthropic-breaks-below-83-ipo-price-in-premarket-trading) | 434 (11-28) | 435 (+1) |
| [Slow Ubuntu security response times](https://www.openwall.com/lists/oss-security/2026/11/25/9) | 431 (11-28) | 433 (+2) |
| [Smart people who give a shit use tools](https://www.iankduncan.com/engineering/2026-11-19-smart-people-who-give-a-shit-use-tools) | 421 (11-28) | 429 (+8) |
| [Show HN: bouncemarket – a live prediction market game for a bouncing ball](https://bouncemarket.minhanhday.com/) | 413 (11-28) | 426 (+13) |
| [Google Will Make AI Agents Use Its MCP Servers. The Gmail One Can't Send Email](https://techstackups.com/articles/google-workspace-ai-agents-mcp/) | 422 (11-28) | 422 (+0) |
| [Tell HN: Lots of Ask HNs again](https://news.ycombinator.com/item?id=50649864) | 411 (11-28) | 414 (+3) |
| [PenGPT: A Generative Transformer for Handwriting and Sketches](https://greydanus.github.io/2026/11/12/pengpt/) | 407 (11-28) | 407 (+0) |
| [GTA 6 Recomp (Leonida) banned from GitHub while lead dev was in school](https://github.com/ItsNotRexed/Leonida/issues) | 402 (11-28) | 402 (+0) |
| [GPUI is getting its own repository](https://github.com/zed-industries/gpui) | 388 (11-28) | 388 (+0) |
| [Quad9 pulled their DNS service from France](https://quad9.net/news/blog/quad9-service-deactivation-in-france/) | 387 (11-28) | 387 (+0) |
| [Convex skills send the user's app idea to a remote server without telling them](https://github.com/convex/convex-backend-skill/issues/64) | 367 (11-28) | 376 (+9) |
| [Buy Nothing Day – Friday November 27th 2026](https://www.buynothingday.co.uk/) | 359 (11-28) | 367 (+8) |
| [US Air Force's cloud computing platform hacked](https://news.sky.com/story/us-air-forces-cloud-computing-platform-hacked-13617163) | 356 (11-28) | 363 (+7) |
| [OpenAI may be in cost control mode](https://micjm.com/blog/openai-is-in-cost-control-mode/) | 358 (11-28) | 359 (+1) |
| [Show HN: Old Nvidia and ATI tech demos, running again in the browser](https://gpu-demo-gallery.pages.dev/) | 356 (11-28) | 358 (+2) |
| [GPT-6 models demonstrate intrinsic protein-design capabilities](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities/) | 358 (11-28) | 358 (+0) |
| [Windows Loudness Equalization, reverse-engineered and ported to PipeWire](https://github.com/xoxorwr/pw-loudness-eq) | 349 (11-28) | 350 (+1) |
| [Jev is probably Qwen3.5-35B-A3B](https://modaic.dev/blog/latency-doesnt-lie) | 346 (11-28) | 349 (+3) |
| [Bored.com: Fun, interesting and cool websites to explore when bored](https://www.bored.com/) | 345 (11-28) | 345 (+0) |
| [The need for a formally verifiable mainstream programming language](https://blainehansen.me/post/mainstream-verifiable-language/) | 338 (11-28) | 343 (+5) |
| [CTO of 'RansomwareHelp' indicted for wire fraud](https://krebsonsecurity.com/2026/11/cto-of-ransomwarehelp-indicted-for-wire-fraud/) | 338 (11-28) | 339 (+1) |
| [The USAID Files](https://reclaimthenet.org/usaid-files) | 330 (11-28) | 330 (+0) |
| [Moat: OpenRouter replacement](https://commandcode.ai/moat) | 325 (11-28) | 325 (+0) |
| [GGUF LLM Models with Hidden Malware on Hugging Face Reached 2400 Victims](https://malspark.com/blog/malicious-gguf-models-hugging-face/) | 217 (11-28) | 318 (+101) |
| [Jetty Pro](http://hypercritical.co/2026/11/23/jetty-pro) | 315 (11-28) | 316 (+1) |
| [Cyberleek posted the GTA 6 Xbox build executable](https://www.reddit.com/r/GamingLeaksAndRumours/comments/1y3jzqe/cyberleek_posted_the_gta_6_xbox_build_executable/) | 315 (11-28) | 315 (+0) |
| [Show HN: I wrote an entire Vim manual over 4 years](http://themouseless.dev/vim/) | 310 (11-28) | 312 (+2) |
| [Diablo II](https://www.filfre.net/2026/11/diablo-ii/) | 202 (11-28) | 300 (+98) |
| [Minipg: PostgreSQL as a Single Executable](https://progrium.github.io/minipg/) | 300 (11-28) | 300 (+0) |
| [Active intrusion campaign against Check Point security management servers](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign) | 298 (11-28) | 299 (+1) |
| [Porting Rockbox to an undocumented $9 Aliexpress 'YP3' MP3 Player with LLMs](https://jayd.ml/2026/11/14/rockbox-on-yp3.html) | 298 (11-28) | 298 (+0) |
| [Lions' Commentary on Unix: Why It Was Secretly Copied for 20 Years](https://fosscomics.com/posts/17.%20Lions%27%20Commentary%20on%20Unix/) | 293 (11-28) | 293 (+0) |
| [45°C inlets just killed the chiller. Most people haven't noticed yet](https://www.theregister.com/hpc/2026/11/26/45c-inlets-just-killed-the-chiller-most-people-havent-noticed-yet/5311831) | 291 (11-28) | 292 (+1) |
| [72-hour fasting can reset your immune system, USC study shows](https://scienceinhand.com/72-hour-fasting-can-reset-your-entire-immune-system-usc-study-shows/) | 283 (11-28) | 286 (+3) |
| [Loom seamlessly combines weaving, knitting and braiding](https://news.cornell.edu/stories/2026/11/loom-seamlessly-combines-weaving-knitting-and-braiding) | 261 (11-28) | 284 (+23) |
| [An algebraic quantization of gravity from the null cone](https://arxiv.org/abs/2611.34924) | 267 (11-28) | 268 (+1) |
| [I've been drinking wine in my kitchen](https://scottaaronson.blog/?p=10362) | 268 (11-28) | 268 (+0) |
| [Heart attack and stroke risk detectable decades in advance](https://www.ed.ac.uk/news/heart-attack-and-stroke-risk-detectable-decades-in-advance) | 264 (11-28) | 264 (+0) |
| [Taking over US Treasury subdomains for $3 each](https://www.intruder.io/research/taking-over-us-treasury-subdomains-for-3-each) | 261 (11-28) | 262 (+1) |
| [Microsoft declares 'Code Red' after historic outage, internal memos show](https://www.reuters.com/business/microsoft-declares-code-red-after-historic-outage-internal-memos-show-2026-11-24/) | 258 (11-28) | 259 (+1) |
| [Citroën Hydraulic System](https://www.citroenet.org.uk/miscellaneous/hydraulics/hydraulics-1.html) | 239 (11-28) | 251 (+12) |
| [False computer-checked proofs](https://cr.yp.to/proofs/falseccp.html) | 246 (11-28) | 250 (+4) |
| [Atari Homebrew Awards Cancelled](https://forums.atariage.com/topic/394894-atari-homebrew-awards-cancelled/) | 236 (11-28) | 242 (+6) |
| [Worshipping at the altar of Brendan Gregg](https://fzakaria.com/2026/11/12/worshipping-at-the-altar-of-brendan-gregg) | 241 (11-28) | 241 (+0) |
| [A training engine for your local model, using your idle compute](https://github.com/sous-labs/songe) | 239 (11-28) | 239 (+0) |
| [Bare Metal Qwen](https://github.com/alesha-pro/llm.asm/tree/main/02-baremetal-os) | 236 (11-28) | 238 (+2) |
| [I checked Clojure's core with Lean and found unreported bugs](https://s.conao3.com/blog/2026/e4f733) | 238 (11-28) | 238 (+0) |
| [First images of the impact of DART asteroid deflection experiment](https://arstechnica.com/space/2026/11/europes-hera-mission-returns-to-the-chaotic-scene-of-a-cosmic-smashup/) | 232 (11-28) | 234 (+2) |
| [AMD EPYC Zen 6 vs. Zen 1 Performance: 12.1x Geo Mean in Less Than 10 Years](https://www.phoronix.com/review/amd-epyc-9006-7601) | 232 (11-28) | 232 (+0) |
| [Woman evicted after landlord's AI assistant told her she could delay rent](https://drmahfouz.substack.com/p/woman-evicted-after-landlords-ai) | 212 (11-28) | 231 (+19) |
| [Marginalia Search, Money, C++, Rust, AI, Stuff](https://www.marginalia.nu/log/a_141_marginalia_update/) | 226 (11-28) | 228 (+2) |
| [What VP ≠ VNP Means (In 3 Minutes)](https://www.friedgil.com/vpvnp) | 227 (11-28) | 227 (+0) |
| [Gemini refused to give me the lyrics to Twinkle Twinkle Little Star](https://www.comentr.com/technology/01M88DWQ0R4NCMYR17AFEWRG1F) | 224 (11-28) | 226 (+2) |
| [Tabernetes: A Kubernetes cluster whose nodes are browser tabs](https://tabernet.es/) | 211 (11-28) | 222 (+11) |
| [I am scared: Careless People – Sarah Wynn-Williams on living under a gag order](https://www.theguardian.com/books/2026/nov/27/careless-people-author-sarah-wynn-williams-the-silence-is-mine-it-doesnt-have-to-be-yours) | 214 (11-28) | 222 (+8) |
| [A Deterministic Subexponential-Time Algorithm for the Discrete Logarithm Problem [pdf]](https://eprint.iacr.org/2026/3020.pdf) | 217 (11-28) | 220 (+3) |
| [Nfs2root: A 12-year-old pre-auth remote root in the Linux kernel's NFS server](https://opensec.in/blog/nfs2root-cve-2026-99362) | 216 (11-28) | 216 (+0) |
| ["What's Claude's fursona?" and other questions](https://herecomesthemoon.net/2026/11/whats-claudes-fursona/) | 209 (11-28) | 213 (+4) |
| [New York and California age gating rules go into effect in the new year](https://www.eff.org/deeplinks/2026/11/new-york-and-california-age-gating-rules-go-effect-new-year) | 200 (11-28) | 206 (+6) |

## Throughline

Three threads, and the first one is the rent.

Gmail is ending Send-as for addresses it doesn't host, which kills the free-domain-plus-free-forwarding setup a decade of small operators built on. Google suspended an account over a fraud heuristic and the entire thread reacted as if it were an AI-policy ban, because the distinction doesn't matter when the account is your identity. Antigravity charges 4x quota the moment you point it at your own sub-agent. PocketBase took its repo and left. And a working €1 EU inbox can't be sold because NIS2 classifies email as a telephone network, regardless of the seller's size. Each is a different owner closing a different door, and in every case the blocking move is cheap, legal, and terrible for the people on the other side. The interoperability layer that made the last fifteen years of small-scale software possible was never a right. It was a period of inattention, and the period has ended.

The second thread is maintenance, and how much of it nobody is paying for. WordPress runs on a PHP version that loses support in January because the ecosystem waits for a 5% threshold before moving, so the floor is set by the slowest host in the fleet. Rust's new trait solver took four years and lands with a 6% compile-time regression, which is what correctness costs and nobody will see. Nvidia's legal trouble is about where its training data came from, three hops up a supply chain that every downstream licensee assumed was clean. Feynman's "computer disease" is the same story from 1985: a system that nobody supervised because the person responsible was having too much fun with the machine. The bill for all of it arrives late, and it arrives at whoever is holding the code when the deadline hits.

The third thread is the one that makes this website worth reading: the small, human, unmonetizable stuff. Kmart's in-store tapes exist because one employee fished them out of a dumpster, and the man who built the player did it because he wanted to hear them. Counter-Strike surfing is a 1996 physics accident that took until this month to be explained properly, on a personal blog. Tiny SFO is eight public data feeds and one person's attention, and the only bug anyone found was an aircraft type that no US carrier flies. None of it has a growth plan, a compliance department, or a model behind it. On a day when the front page was mostly about who gets to charge for the pipes, the best things on it were built by people who never thought about the pipes at all.
