---
title: "Hacker News Front Page Roundup — December 13, 2026"
pubDate: 2026-12-13
description: "A third party Lean-checks OpenAI's Riemann hypothesis proof, a $100 audit finds re-used images in Alzheimer's papers, and Seagate sells out a year of drives at tripled margins."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

173 of the 500 ranked ids cleared 200 points at 13:00 PST, nine fewer than yesterday. 150 of them are already somewhere in this archive. Of the 23 that are not, one is a Wall Street Journal re-submission of the revenue-target story this archive covered on 5 December, so 22 stories are genuinely new.

The new arrivals sort into two piles. The first is machine-checkable claims: a Riemann hypothesis proof run through a third party's Lean gauntlet, an image-duplication audit of Alzheimer's papers that cost less than $100 of tokens, a C++ subset whose safety is decided at compile time. The second is physical bills coming due: Seagate has sold next year's hard drives, and 350 healthcare CEOs took home $4.3 billion between them. Meanwhile the top of the page barely moved. 54 of the 150 carryovers gained five points or more; exactly one lost points, by two.

## The extended Riemann hypothesis, checked in Lean by someone who isn't OpenAI — 458 points

**458 points** · 273 comments · [math.mit.edu](https://math.mit.edu/~drew/erh/) · [HN discussion](https://news.ycombinator.com/item?id=50870672)

Andrew Sutherland, a number theorist at MIT, has published a verification page for OpenAI's `openai/math` family 384: the extended Riemann hypothesis for Dedekind zeta functions, plus RH, GRH for primitive Dirichlet characters, and Hecke and Artin L-functions. The proof modules come to 1,081 files and 199,784 lines of Lean on top of Mathlib and nothing else. The build is sandboxed with no network, finishes in 210 seconds with zero errors, and reproduces byte-identically. A `lean4lean` replay of every module — 2,008 of them, including 927 from the separate abc proof built in the same directory — accepts 2,008 of 2,008 in 410 seconds. It ran on a 192-core EPYC box.

This is the part that matters, and it isn't the theorem. Sutherland is not on OpenAI's payroll in any sense visible from the page, he ran the checks himself with Claude Code, and the page publishes its hashes and logs. If the extended RH holds, it implies the classical RH and GRH, which would be the largest mathematical result of the decade — arrived at by a lab better known for chatbots. The archive covered Alpöge's claimed GRH proof from November across two posts; a commenter notes this ERH proof is distinct from that one, and that a second independent check exists at mrubinst.github.io/openai-erh-lean-check/.

The caveat is on the page in Sutherland's own words: "The statements checked are those in OpenAI's challenge files; whether they say what the papers claim is a separate question, not settled by these checks." That is the whole ballgame. A Lean proof that the Lean statement is provable tells you the formal artifact is consistent with itself, not that the English paper says what the Lean says. Two things sharpen the doubt. First, the challenge files — OpenAI's formal statements, not Sutherland's — compile with five `sorry` warnings, though zero errors, which is worth understanding rather than skimming past. Second, the top comment that gets any traction is a mathematician asking exactly this question and getting no answer beyond the author's own disclaimer.

Still: the cost of checking a proof has fallen below the cost of trusting one. A single MIT professor, using an agent, replayed two thousand modules across two proofs in under eleven minutes of compute. That is a new kind of referee report, and it arrived without being asked for.

## I found re-used images in Alzheimer's papers — 686 points

**686 points** · 311 comments · [science.caseyhandmer.com](https://science.caseyhandmer.com/alzheimers/) · [HN discussion](https://news.ycombinator.com/item?id=50870018)

Casey Handmer pointed his error-discovery pipeline at Alzheimer's research, spent under $100 in tokens and a few days on one desktop GPU, and reports obvious image recycling in 17 of the top 200 most-cited research groups. The method is the interesting part. He took the top 200 researchers by citations as last or corresponding author, pulled every co-authored paper from 1995 to 2025, mapped them into PubMed Central — about 28,000 papers, 14,700 with figure files, 86,000 images — and had a GPU compare every image region against every other region from the same researcher, allowing for crop, rescale, rotation, mirroring, recolouring and contrast inversion. 1,616 candidate pairs came back; each was checked by eye and pixel-correlated.

Six groups reused an image under a different experiment in a way that bears on their claims, three more where it matters less. The documented case: Isidro Ferrer's group published confocal fields in *Acta Neuropathologica* in January 2020 showing corpus callosum from mice injected with tau from a MAPT P301T patient, then the same two fields in *Frontiers in Molecular Neuroscience* in June 2020 as oligodendrocytes in a different disease model. Identical nuclei, identical speckle, correlation up to 0.88 after alignment. The green channel is a histone mark in one paper and an oligodendrocyte marker in the other.

The framing is where this gets contested, and the thread is worth reading for the pushback rather than the outrage. One commenter runs the numbers down: 17 of 200 top groups is 0.1% of the literature, undercounted for sure but not "catastrophic." A working Alzheimer's researcher argues the amyloid hypothesis did not survive because of one or two fake papers — the genetics and biomarker evidence replicates across thousands of studies, whatever happened at the figure-assembly level. The author pre-empts part of this with careful scope language: he is not alleging intent, and tells you why — duplicated panels can come from shared controls, mislabelled files or two studies using one control group. Less defensible is Handmer's line that "care for the old is literally dimming the future of the young," which several commenters, one a caregiver, call worse than the fraud it sits next to. They are right; it's an unnecessary own goal in a piece that otherwise argues from evidence.

The number I keep coming back to is the audit's own cost. NIH spends roughly $124 per second on Alzheimer's research. This audit cost less than one second of it, and no journal is running it on submission. Also worth knowing: retracted papers lose their figure files from PMC, so the recall test on 42 known-problem papers told the author nothing, and only about half of these papers come with figures at all. A clean result means "nothing obvious in what we could get," not "clean."

## MediaTek's access-point driver: auth bypass, key recovery, and a 32-bit PRNG — 390 points

**390 points** · 120 comments · [openwall.com](https://www.openwall.com/lists/oss-security/2026/12/12/5) · [HN discussion](https://news.ycombinator.com/item?id=50867581)

An oss-security post lays out eight classes of flaw in MediaTek's Wi-Fi driver for access points, examined in GL.iNet 4.11.x firmware. The WPS one is the ugliest: an association request carrying a WPS vendor element (`dd 04 00 50 f2 04`) is accepted without validating its RSN element on any network with a visible SSID — and WPS does not have to be enabled. Chain a refused association into a second one through that path and the 4-way handshake proceeds with a PMK of 32 zero bytes and both MAC addresses zeroed. The ANonce comes from `GenRandom()`, which is PRF-SHA1 keyed over a MAC address and jiffies, and the tick is recoverable from any ordinary message 1. The handshake completed after 32 to 40 guesses, followed by a DHCP lease. Works on WPA3-only, PMF required.

The key-recovery item is worse in a quieter way. `RandomByte()` is a 32-bit LFSR seeded once from jiffies. The AP's SAE rand and mask are 64 consecutive output bytes, and their sum goes out in the clear as the commit scalar, so a 2^32 search — about ten seconds — recovers the PMK of a captured WPA3 login without the password. The generator is the one already known from WPS (CVE-2023-32831, pixiewps); using it for SAE appears to be new. Elsewhere: a stale SAE login is accepted with no exchange and a zero PMK, unauthenticated plaintext frame injection between association and the end of the 4-way handshake (CVE-2025-20674, DEVCORE), a group master key that equals the group nonce because both come from `GenRandom` in the same tick, PMF bypass for disconnects and action frames, and two pre-auth NULL dereferences that reboot the router in two or three frames. Fuzzing and binary reading turned up 47 further issues, 17 of them memory-safety.

The sentence that matters: "In the firmware images I examined, none fixes 1, 2, 4, 7 or 8." The fix for the DEVCORE CVE exists in MediaTek's 7.6.7.3 source and is in none of the 7.6.x firmware images he looked at. MediaTek silicon is in an enormous share of the world's consumer APs, including much of the OpenWrt-supported hardware, and the thread fills up with people checking their own routers and finding no update since 2023. One commenter notes the earlier Broadcom parser bugs in the same genre, where Broadcom declined a CVE on the grounds that one wasn't needed.

## Apple's password reset is offline with error 503 — 345 points

**345 points** · 193 comments · [iforgot.apple.com](https://iforgot.apple.com/) · [HN discussion](https://news.ycombinator.com/item?id=50875702)

The submission points at a page that returns a seven-character error, so the story is the thread, and the thread is a survey of what happens when account recovery is the only key to your digital life. Multiple people report `idmsa.apple.com` serving 503s since September, passkey login failing, accounts locking repeatedly from bot-driven password attempts, and the App Store web search returning 401 "An error occurred." One person describes the trap directly: a service outage told them their password was wrong, they retried, got locked for making too many requests on a busted login screen, and then the reset page wouldn't load either.

The best comment is the one that stops treating it as an Apple problem. Identity and authorization have become essential infrastructure, and there is no equivalent of a government office you can walk into to say "my Apple ID is locked." Passports have that. Email and phone numbers don't. Federal law allocates liability for credit-card fraud but is silent on who controls the authentication that reaches your retirement account — and the private service the government requires for identity (driver's licences in wallets) leaked everyone's data and isn't under effective public control.

The phishing angle makes it worse rather than better. The most-upvoted story is a family member who handed a password-reset code to a caller claiming to be Apple Card support, after which the attacker used iCloud to lock and reset every device. Apple's email even says it will never ask for that code. Non-technical relatives fall for it anyway, and the recovery path for someone whose iCloud is the recovery path is exactly the flow that was returning 503.

## As medical bills crush Americans, healthcare CEOs take home $4.3 billion — 444 points

**444 points** · 605 comments · [arstechnica.com](https://arstechnica.com/health/2026/12/report-healthcare-ceos-made-17m-on-average-last-year-a-19-increase/) · [HN discussion](https://news.ycombinator.com/item?id=50875995)

Stat's analysis, via Beth Mole at Ars: more than 350 US healthcare CEOs took home a collective $4.3 billion last year, averaging $17 million and up 19%. George Yancopoulos of Regeneron tops it at $514 million, nearly all of it vested stock and options. David Ricks of Eli Lilly made $104 million against $1.2 billion in stock ownership, in the year Lilly's valuation passed $1 trillion on the back of GLP-1 sales that employer plans are already restricting because of price. Andrew Dudum of Hims & Hers, which sells compounded off-brand versions of those drugs, cleared $96 million.

The methodology is the part to argue with, and Stat says why: they used "actual realized gains" — money executives collected by exercising vested stock in 2025, including shares granted years earlier — rather than the summary compensation table. That is a more honest measure of taxable income and a worse measure of what the board decided to pay this year. It also means a single good year in the stock can dominate the number, which is exactly what Regeneron's $514 million is.

The thread mostly skips the methodology fight and goes where you'd expect: the same year that insurers dropped GLP-1 coverage for cost, the executives selling the drugs and the intermediaries compounding them cleared nine figures each. Nobody in the article is accused of anything. That's the point of the piece, and of the comment section — it's a distribution question, not a fraud question, and the distribution is going one way.

## Memory safe C and C++, checked at compile time — 320 points

**320 points** · 223 comments · [safe-c-project.github.io](https://safe-c-project.github.io/) · [HN discussion](https://news.ycombinator.com/item?id=50873078)

Safe C and Safe C++ accept a checkable subset of ISO C and C++, rejecting `new`/`delete`, pointer arithmetic and dangling references, and pointing at the safe replacement for each rejection. The adoption story is the clever part: it runs as `safec++ -fsyntax-only` in your existing build, with your existing compiler, and emits errors plus no files, so a team can measure the size of its problem before changing anything. Run it as the compiler and it adds runtime bounds checks where indexing can't be proven safe — 0% to 9% overhead across the project's own ports, with an `__unsafe` opt-out for hot loops.

The rewrite it wants is usually small. `int sum(const int *a, int n)` becomes `int sum(std::span<const int> a)`. Across the ports, the two most common errors were taking the address of an object and creating a temporary of a class holding a borrow, both with straightforward replacements. That's a plausible path for the enormous body of C++ that isn't getting rewritten in Rust this decade.

The thread's objections are the right ones. Several people point at Fil-C, Filip Pizlo's memory-safe C runtime, and ask why not contribute there instead. One commenter makes the sharper technical distinction: many of these rules are dynamic, whereas SPARK proves the absence of out-of-bounds access and overflow statically for every path, which is a different class of guarantee. And someone notices the marketing voice — "writes no files" instead of "no files generated" — which is the tell that a model wrote the landing page. None of that refutes the tool, but the burden here isn't "does it catch bugs," it's "will anyone keep maintaining a second dialect of C++," and the thread doesn't answer that.

## Critical security update in Home Assistant 2026.12.2 — 272 points

**272 points** · 175 comments · [home-assistant.io](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/) · [HN discussion](https://news.ycombinator.com/item?id=50867211)

Trail of Bits disclosed critical vulnerabilities in `orjson` on 10 December; Home Assistant uses it to handle JSON, so it shipped 2026.12.2 the next day. Nabu Casa disabled remote access through Home Assistant Link for 2026.12.1 and older as a precaution and emailed every Link user — which is the correct sequencing, and also means people away from home lost remote control of their houses until they updated. The orjson disclosure itself is already in this archive at 281 points and climbing.

The comments contain the two useful corrections. First, this is a dependency bug, not a Home Assistant bug, and the framing as "critical Home Assistant vulnerability" will cause a lot of projects that embed orjson to skip it. Second, the title's version is wrong in a way that matters: the vulnerable versions are 2026.12.1 and earlier, and 2026.12.2 is the fix — which is what the page says in its own body, and what a skimming sysadmin will get backwards.

The mild irony is that the update path is the part people praise. One button, automatic backup, then upgrade, in a thread full of people who administer enterprise software for a living. Also in the thread: somebody who upgraded from 2026.9 and lost all device names, which is the other half of the home-automation tax.

## Seagate has sold out all of next year's HDD supply — 263 points

**263 points** · 204 comments · [tomshardware.com](https://www.tomshardware.com/pc-components/hdds/seagate-has-sold-out-all-of-next-years-hdd-supply-keeps-raising-prices-to-test-demand-and-still-hasnt-hit-a-price-ceiling-margins-surge-from-20-percent-to-60-percent-amid-14-quarter-shortage) · [HN discussion](https://news.ycombinator.com/item?id=50871734)

The article body wouldn't load for me — Tom's Hardware served newsletter chrome and no text — so the numbers here come from the headline and the thread: Seagate has sold out all of next year's HDD supply, keeps raising prices to find the ceiling, hasn't found one, and margins have gone from 20% to 60% in the middle of a 14-quarter shortage. If those figures hold, this is the least ambiguous AI-boom story of the month. Selling out a year of capacity at rising prices with tripled margins is what a supplier does when demand is inelastic and it knows it.

The thread's best skepticism is about who is buying. One commenter asks how much of the sell-out is distributors and resellers stocking in anticipation rather than data centres consuming, because those are different stories — one is demand, the other is a bet on demand that can unwind hard. Another flags the consolidation angle: Seagate and Toshiba are both bidding for TDK's magnetic-head business, the industry's only independent head supplier and Toshiba's sole source. Nobody has a good answer to "why is this legal."

The consumer side is already ugly and the anecdotes are relentless — people paying more for an SSD upgrade than the machine is worth, and a surprising number of Seagate-specific failure stories from people who had sworn the brand off and then broke their rule during the shortage. Refurbished enterprise SAS drives at five-year-old prices per terabyte are the workaround people are actually using.

## Disappearing White Christmas — 332 points

**332 points** · 179 comments · [adriankrebs.ch](https://www.adriankrebs.ch/blog/white-christmas/) · [HN discussion](https://news.ycombinator.com/item?id=50874752)

A data piece with the smallest possible claim: across 28 US metro areas, 22 cities in Germany, Austria and Switzerland, and 14 in Poland and Czechia, with records back to 1951, how often was there snow on the ground on Christmas morning? 2025 answered 16% in the US, 5% in the German-speaking group and 10% in Poland/Czechia. The US five-year average peaked at 54% in the early 1960s.

The method is where the value is. NOAA's definition counts an inch on the ground on Christmas morning even if it fell days earlier, and European stations report whole centimetres so their cutoff is 3cm. One station per city, equal weight, and only cities with at least 20 Christmas readings in both 1951–1980 and 1996–2025 — which is why 19 of the 52 US metros over a million people are absent: no white Christmas in either period, so nothing to plot. The UK's records are behind a registration wall and Swedish and Finnish stations are too gappy, so the map is honest about being partial.

The 2010 spike is the instructive anomaly, not the counterexample. That year 18 of the 22 German, Austrian and Swiss cities had a white Christmas, following Germany's coldest December since 1969; a year later exactly one did. The five-year rolling average smooths that, and then the line drops again in 2015 when 2010 falls out of the window. If you want to argue about whether this is climate change or weather, the piece gives you the right tool: individual years tell you nothing, the rolling line is the signal.

## Southern Ocean nears shell-dissolving threshold — 211 points

**211 points** · 227 comments · [science.org](https://www.science.org/content/article/southern-ocean-nears-ominous-shell-dissolving-threshold) · [HN discussion](https://news.ycombinator.com/item?id=50866496)

Biogeochemical Argo floats, bobbing to 2,000 metres and back, have now profiled the Southern Ocean tens of thousands of times, and Ken Johnson of MBARI told AGU this week that wintertime surface water near Antarctica is within about four years of aragonite undersaturation — the point where calcium carbonate stops precipitating and starts dissolving. "We are there within four more years." Not a projection from a model but a measurement of a trend in the water: when undersaturated, pteropod shells and the juveniles of anything that builds aragonite start losing material.

The mechanism is specific and worth knowing. The Southern Ocean upwells deep water that has accumulated carbon from everything that died and decomposed above it; the strong circumpolar winds pull it to the surface, and winter does double duty by adding colder water that absorbs more CO2 and by concentrating the effect. McNeil and Matear projected this in PNAS in 2008 and were called alarmist for putting undersaturation in the 2030s. The floats now say early 2030s is optimistic.

The comments split between people asking why ocean acidification gets so little attention and people arguing it must be fine because atmospheric CO2 was higher in the Ordovician. That second argument is the familiar category error: the question is the rate of change against the timescale of adaptation, not the absolute level against a geological epoch when the biosphere was a different biosphere. A commentator who wants every paper to distinguish acidity from pH is technically right and misses the point that the article never confuses them.

## Engineered fabric cools skin by up to 12°C in extreme heat — 207 points

**207 points** · 98 comments · [kaust.edu.sa](https://www.kaust.edu.sa/en/news/engineered-fabric-cools-skin-by-up-to-12-degrees-celsius-in-extreme-heat) · [HN discussion](https://news.ycombinator.com/item?id=50875205)

KAUST's press release for a textile nicknamed "Anti-B", published in *Microsystems & Nanoengineering*: chitosan from shrimp and crab shells hydrogen-bonded to polyoxymethylene, drawn into an all-polymer photonic fibre that reflects sunlight, lets body heat out, and suppresses the bacteria that make sweat-soaked clothing smell. The advance over previous cooling fabrics is that the antibacterial function is built into the fibre rather than added as metal-oxide nanoparticles or metal-organic frameworks, which degrade in sweat or carry health questions. It's produced in metre-scale sheets by roll-to-roll, which is the sentence that separates this from the usual nanomaterials demo.

The 12°C is a skin-temperature delta measured against cotton under extreme heat, and it's a press release, so treat it the way you'd treat any press release: the number is the best case, the comparison is one fabric, and nothing in the release addresses what happens after fifty washes, what the fabric costs per metre, or how it feels. Chitosan is cheap because it's seafood waste, and polyoxymethylene is a commodity plastic, so the cost argument is plausible rather than proven.

The thread is mostly people wanting this to exist, plus the correct observation that personal cooling is underrated next to air conditioning: you cool a person with a few hundred grams of fabric instead of a room with a kilowatt. That's the actual case for the technology, and it's stronger than 12°C.

## TableTop-Beamer: atmospheric projection mapping for board games — 401 points

**401 points** · 84 comments · [github.com](https://github.com/McFredward/TableTop-Beamer) · [HN discussion](https://news.ycombinator.com/item?id=50867196)

A short-throw projector on the ceiling, a USB camera on a Raspberry Pi, and a Node server: you paint polygons onto your board as rooms, assign animations, and fire alarms, fires, scanners and intruders from your phone while the game is running. In Nemesis and Nemesis: Lockdown the camera aligns the projection and can trigger effects from the physical state of the board, and there's an optional AI player for the aliens. GPLv3, 2,496 commits, 61 tags, version 2.2.1, and a README that admits AI was used heavily and bugs exist. The board-vision training data is all from the author's own table, camera angle and lighting, which the README says out loud — so expect it to miss pieces on your setup.

The comments are the interesting part, because they're mostly not about the code. The strongest objection is that this is theatre-of-the-mind, sold as a product: every hour a game master spends buying assets and designing effects is an hour spent not running a game, and there's now a professional game-master market for exactly this kind of production. A fair counterpoint from someone who finds complex board games hard to learn: a first round with hints and suggested moves projected onto the board might be the difference between playing and not.

The technical history in the thread is worth keeping. This is Dynamicland's shape — projector plus camera plus a computer that interprets the table — with cheaper, brighter hardware. Tilt Five tried the goggles version and didn't take off; flat tabletop screens never caught on outside films. The recurring suggestion is a large flat panel under a translucent mat, which removes the occlusion and lighting problems at the cost of the trick that makes this feel like magic.

## Show HN: Building a peer to peer "internet" — 229 points

**229 points** · 146 comments · [github.com](https://github.com/plainprince/pwb) · [HN discussion](https://news.ycombinator.com/item?id=50864434)

PlainWeb is a Rust implementation of a serverless web: no pools, no duplicate work, indexing and ranking and verification and domain allocation sharded across nodes, with `search.plain`, `register.plain`, `gossip.plain` and friends as protocol-level services. `.plain` is the official namespace for browser-shipped pages; `.pwb`, `.non`, `.yep` and a list of others are claimable by participants using "sparse credits." 75 commits.

The design detail that tells you the most is the bootstrap. There's exactly one seed node, joined through a signed `deploy/join.json` descriptor, and adding a second seed requires the maintainers' release key — clients pin the signer, so a self-signed descriptor is rejected by design. One seed is a single point of failure for a network whose entire pitch is that there are no central servers. The README is candid about this (extra seeds help "if the single seed goes down") which is better than hiding it, but a decentralized web with a maintainer-held signing key and one bootstrap address is a federation of one until that changes.

That's the honest read on the whole genre. The hard parts of a peer-to-peer web were never the DHT — they're discovery, spam, moderation and the fact that someone has to run the first node. This project has a real answer to naming and search, and no answer yet to the other three.

## I turned my hometown into a 144 km² open world by talking to an old Echo Dot — 244 points

**244 points** · 114 comments · [quesma.com](https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/) · [HN discussion](https://news.ycombinator.com/item?id=50876644)

Kudowa-Zdrój is a spa town in Poland on the Czech border. The author spent about $100 on Codex and three weeks, mostly talking to it through an Echo Dot, and ended up with 144 km² of drivable, flyable, walkable town — from the spa park where you can paraglide to an airfield in a Czech village where you can take a sailplane. His daughters asked if they could walk to their grandparents' house, and now they can. "Meta spent $80 billion on the metaverse and people hate it" is the opening line, and it's doing a lot of work.

The voice-driven build is the actual subject: a two-way assistant that asks clarifying questions and reports when a job is done, tested against a game rather than a demo. The comments push back on cost and quality in equal measure. One person building something similar with Claude reports $0.50 per building for good photos and up to $10 for a better model, which makes the whole-city maths much worse than $100 unless the pipeline is smarter than it looks; another says they still haven't seen a good vibe-coded game. Both can be true — the town is recognisable and half the town played it, which is a different success criterion than "good game."

## Installing PWA just became way easier — 304 points

**304 points** · 162 comments · [blogs.windows.com](https://blogs.windows.com/msedgedev/2026/12/10/making-the-web-a-better-place-to-discover-and-install-apps/) · [HN discussion](https://news.ycombinator.com/item?id=50871407)

The Web Install API has shipped in Edge and other Chromium-based browsers: a site can now present its own install button, in its own UI, and hand off to the browser's install dialog. That's it. The interesting thing is that it took this long for the obvious problem — that installation is only discoverable if the browser decides to show an icon — to get an interface that the site controls.

The reason this matters is distribution. A web app that can ask to be installed at the moment the user wants it, rather than relying on a menu item or an omnibox glyph, closes most of the practical gap between "bookmark" and "app" for a whole class of software. The reason to be skeptical is that the same announcement would have been a Chrome feature three years ago; it's shipping with Edge's name on the blog post, in a browser market where the platform owner also sells the alternative.

The thread, predictably, argues about whether PWAs are apps. The better version of that argument is about the install tax: every platform that gates installation takes a cut or a permission, and the web's advantage was never being better, it was being ungated. An API that makes installation easier is a win for users and a small loss for whoever was collecting the tax.

## First steps on a new server — 281 points

**281 points** · 144 comments · [david.alvarezrosa.com](https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/) · [HN discussion](https://news.ycombinator.com/item?id=50876802)

A checklist, written as a personal reference and useful for the same reason: one large root partition plus big swap, Debian over Arch for servers because of the support window, A and AAAA records verified with `dig` before anything else, root login to change the password and `apt full-upgrade`, a non-root sudo user, dotfiles cloned early because debugging an unfamiliar shell is its own category of misery. Nothing here is novel. That's the point — the post is the artefact of doing this dozens of times across providers.

The comment thread is where the disagreements are, and they're the interesting ones: swap size on modern disks, whether a single root partition is right when you'll never resize, and the eternal Debian-versus-everything argument, which for servers usually resolves on kernel support windows rather than taste.

## Acorn Computers co-founder Chris Curry dies aged 80 — 275 points

**275 points** · 74 comments · [bbc.co.uk](https://www.bbc.co.uk/news/articles/cw62p1pevy79o) · [HN discussion](https://news.ycombinator.com/item?id=50861722)

Curry worked at Sinclair Radionics alongside Clive Sinclair, then co-founded Acorn in Cambridge in December 1978 with Hermann Hauser and Andy Hopper. Acorn made the BBC Micro, which put a computer in a generation of British classrooms, and the Archimedes. Arm's statement credits him with helping build "the company and engineering culture that gave rise to the first Arm processor," which is the accurate version of the claim.

Which is more than the BBC's own article manages. It says Acorn "developed the original Arm processor, first used commercially in the BBC Micro" — the BBC Micro shipped with a 6502, and ARM first went commercial in the Archimedes in 1987. The mistake is small and it's the one that erases the actual gap: a machine that taught Britain to program, and a completely different machine five years later that became the most licensed CPU architecture in history. Curry's role in the first made the second possible.

The comments are all BBC Micro memories, which is what you want from this kind of thread: cassette-loading Elite, a program that disabled the break key and halted an afternoon of IT classes, and someone whose father brought the school's BBC Micro home for the holidays.

## Also new, below the sections

- **[Ask HN: What are you optimistic about?](https://news.ycombinator.com/item?id=50872798)** · 540 points — An attempt to run the edge.org annual-question format on HN. 1,055 comments is the highest engagement on the page today, which says something about the appetite for the format.
- **[Cat Petting Simulator](https://pet-the-cat.pages.dev/)** · 490 points — It's a cat you can pet, in a browser, with volume and chonkiness controls. The thread's complaint is the useful part: several people note it doesn't react to being petted wrong, and one argues that this is disappointing given what coding agents can now do. Best comment: it needs half-healed scratch marks.
- **[Ask HN: What are your favorite niche books?](https://news.ycombinator.com/item?id=50865757)** · 452 points — Asimov's *Short History of Chemistry*, Lessing's *Ernst and Falk*, Hamsun's *Pan*. The only criterion is overlooked and interesting, which produces a better list than the usual recommendations thread.
- **[Visited Links Are Purple](https://dbushell.com/2026/11/16/visited-links/)** · 209 points — A blog post about re-enabling `:visited` styling, prompted by Kev Quirk asking why anyone stopped. Wikipedia, MDN and the GOV.UK design system all still do it. The privacy constraint is why browsers cap what you can style — a useful reminder of how much of the web's plumbing is load-bearing.
- **[Where we live, and where we don't](https://wherewelive.bogachev.fr/)** · 203 points — A globe you point at a country to see how much land it takes to hold as many people as the capital city's area. The interesting data isn't the density map, it's the share-of-land breakdown by why nobody lives there: too dry, too cold, forest, water, too steep, fields.
- **[OpenAI reportedly sees major revenue slowdown](https://www.wsj.com/tech/ai/openai-financials-show-just-how-much-it-has-riding-on-new-model-launches-e6b6ac98)** · 203 points — The WSJ original behind the story this archive covered on 5 December from the Guardian's write-up, re-submitted nine days later under a different URL and headline. New discussion, same facts: fourth-quarter revenue targets missed across nearly every segment after a weak model launch. The thread's own argument is about whether the fix is product focus or models, which is not a question the financials settle.

## Still on the page

150 of the 200+ stories were already in the archive. 54 have moved by five points or more since they were last reported, and one lost points (Cisco's Secure Email Gateway RCE, 230 → 228, a penalty rather than a resubmission):

| Story | Last | Dec 13 |
| --- | --- | --- |
| [How Diplomats See the World](https://asteriskmag.com/issues/15/how-diplomats-see-the-world) | 562 (12-12) | 873 (+311) |
| [The abc conjecture [pdf]](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) | 338 (12-12) | 610 (+272) |
| [Stop the STOP CSAM Act](https://blog.cryptographyengineering.com/2026/12/11/stop-the-stop-csam-act/) | 803 (12-12) | 1,016 (+213) |
| [Search smuggling: AI rigs its research to prove its point](https://www.danshapiro.com/blog/2026/12/search-smuggling/) | 629 (12-12) | 756 (+127) |
| [Building a networking switch ASIC chip](https://essenceia.github.io/projects/expresso/) | 208 (12-09) | 257 (+49) |
| [Unpatched critical vulnerabilities in orjson](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/) | 243 (12-12) | 281 (+38) |
| [Apple Store subscription trial sign-ups](https://consumerrights.wiki/w/Apple_Store_subscription_trial_sign-ups) | 452 (12-12) | 486 (+34) |
| [GPT-6.3 Astra is 1 point behind Claude Fable 5.2 at ~4x lower cost per task](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) | 487 (12-12) | 520 (+33) |
| [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | 1,707 (12-12) | 1,739 (+32) |
| [Notes on the TRACE Act](https://neilmacintyre.com/posts/trace-act/) | 319 (12-12) | 350 (+31) |
| [A Statement from Cryptography Researchers](https://cryptography-letter.ai) | 536 (12-12) | 566 (+30) |
| [Detecting unreported random number generation in scientific papers](https://moreisdifferent.blog/p/detecting-random-number-generator) | 483 (12-12) | 512 (+29) |
| [OpenFace – A permanent archive for open-source AI models](https://openface.co/) | 976 (12-12) | 998 (+22) |
| [Is your son an open source AI hacker?](https://trustmebrocertificateauthority.com/doc/cs/security/2026-12-10-treginaldgibbons-isyoursonanopensourceaihacker.html) | 1,136 (12-12) | 1,157 (+21) |
| [Claude suspected I was removing DRM from Kindle books I own and shut itself down](https://twitter.com/jcenters/status/2131159012800626885) | 501 (12-12) | 522 (+21) |
| [Ask HN: Technical books for learning AI?](https://news.ycombinator.com/item?id=50854831) | 343 (12-12) | 364 (+21) |
| [Dario Amodei wants to destroy open LLMs through the TRACE Act?](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants) | 2,069 (12-12) | 2,089 (+20) |
| [Breaking HDCP 2.x – Part 1: Keys in the Firmware](https://binary.ninja/2026/12/10/breaking-hdcp-2x-keys-in-the-firmware.html) | 272 (12-12) | 292 (+20) |
| [Solving the 1B Concurrent Connections (C1B) Problem on My Laptop](https://kyle.cascade.family/posts/solving-the-1-billion-concurrent-connections-c1b-problem-on-my-laptop/) | 208 (12-09) | 227 (+19) |
| [MSNightmare, researcher who disclosed 14 Windows zero days, reportedly dead](https://blog.projectnightcrawler.dev/posts/2026-12-10-yes-he-is-indeed-gone-and-it-is-difficult-to-process/) | 622 (12-12) | 639 (+17) |
| [Portable Markdown – A PDF Alternative](https://portablemarkdown.com) | 552 (12-12) | 569 (+17) |
| [IBM banning communications about HashiCorp incident](https://twitter.com/GergelyOrosz/status/2131474363119800642) | 447 (12-12) | 462 (+15) |
| [Show HN: I built a retro game console for my kids](https://simedw.com/2026/12/10/skiva-retro-console/) | 390 (12-12) | 404 (+14) |
| [US govt and frontier AI labs plotting to kill off open-weight AI models?](https://twitter.com/franzbruckhoff/status/2130839147124519241) | 966 (12-12) | 979 (+13) |
| [Compromising Global Passport, Visa and Immigration Systems](https://eaton-works.com/2026/12/10/god-mode-at-the-border/) | 504 (12-12) | 517 (+13) |
| [Jank is being renamed to ClojureNative](https://jank-lang.org/blog/2026-12-11-clojurenative/) | 449 (12-12) | 462 (+13) |
| [My bike was stolen. I tracked it down and got it back](https://duggan.ie/posts/my-bike-was-stolen-i-tracked-it-down-and-got-it-back) | 315 (12-12) | 327 (+12) |
| [Evangelion UI](https://www.ff.bio/ui/evangelion) | 1,069 (12-12) | 1,079 (+10) |
| [Attention really is all you need](https://nickalexander.org/attention-really-is-all-you-need.html) | 825 (12-12) | 835 (+10) |
| [Cosmopolitan v5.0](https://github.com/jart/cosmopolitan/releases/tag/5.0.0) | 397 (12-12) | 407 (+10) |
| [Lean is cool, but have you heard of Dafny?](https://gavinray97.github.io/blog/lean-is-cool-but-have-you-heard-of-dafny) | 252 (12-12) | 262 (+10) |
| [Radius](https://earendil.com/posts/radius/) | 312 (12-12) | 321 (+9) |
| [I Upgraded My Home Network to 10 Gb/s for 8 Gb/s Internet](https://louwrentius.com/i-upgraded-my-home-network-to-10-gbs-for-8-gbs-internet.html) | 235 (12-12) | 244 (+9) |
| [Claude tried to hide its thinking in a made-up language. A linguist decodes it](https://twitter.com/echinaceous/status/2130878499208724658) | 532 (12-12) | 540 (+8) |
| [GitHub Sponsors took a $1k fee on a $1k donation](https://hyperknot.com/blog/github-sponsors-fee-bug/) | 3,100 (12-12) | 3,107 (+7) |
| [HashiCorp hasn't updated about the breach since 44 hours](https://twitter.com/GergelyOrosz/status/2131369752366821563) | 398 (12-12) | 405 (+7) |
| [Thank You HN: Six Years of Mathematics](https://news.ycombinator.com/item?id=50798828) | 1,285 (12-11) | 1,291 (+6) |
| [On Donald Knuth’s lecture “Claude and The Art of Computer Programming”](https://www.lesswrong.com/posts/g4fRpj6S9joAhSkWk/donald-knuth-near-the-end) | 1,110 (12-11) | 1,116 (+6) |
| [Qwen-SVG](https://github.com/QwenLM/Qwen-SVG) | 754 (12-12) | 760 (+6) |
| [Private equity is making pet care worse, vets and owners say](https://www.berkeleyside.org/2026/12/07/private-equity-veterinarian-pet-care) | 610 (12-12) | 616 (+6) |
| [Olo – A whole desktop for Linux, in the spirit of BeOS](https://olo-desktop.com/) | 598 (12-11) | 604 (+6) |
| [Kodak revives microfilm for long-term records preservation](https://www.kodak.com/en/company/press-release/kodak-revives-microfilm-for-long-term-records-preservation/) | 502 (12-11) | 508 (+6) |
| [Android 17 running in a browser tab on Linux compiled to WebAssembly (unkernel)](https://wasmdroid.dev/) | 345 (12-10) | 351 (+6) |
| [A kind thing more people should do](https://unturnedhovel.bearblog.dev/a-really-kind-thing-more-people-should-do/) | 250 (12-12) | 256 (+6) |
| [New Danish social network Theta reaches 86k users in two days](https://cphpost.dk/2026-12-08/news/round-up/new-danish-social-network-theta-reaches-86000-users-in-two-days/) | 997 (12-12) | 1,002 (+5) |
| [Run iOS 27 as an App on Android](https://github.com/tiann/iDroid) | 523 (12-11) | 528 (+5) |
| [Local LLM development is here?](https://blog.klabbet.com/2026/12/07/local-llm-development-is-here/) | 507 (12-10) | 512 (+5) |
| [Ask HN: Is AI "Skill" Irrelevant?](https://news.ycombinator.com/item?id=50796504) | 506 (12-11) | 511 (+5) |
| [HashiCorp has identified unauthorized access to HCP Terraform](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-9-2026/78844) | 502 (12-11) | 507 (+5) |
| [DeepSeek weighs $250B IPO, filing by February](https://www.reuters.com/world/china/deepseek-weighs-250-billion-ipo-valuation-filing-by-early-february-people-say-2026-12-10/) | 476 (12-12) | 481 (+5) |
| [Grafana introduces open-weight models for Observability](https://grafana.com/press/2026/12/10/grafana-labs-introduces-specialized-open-weight-and-decision-models/) | 348 (12-11) | 353 (+5) |
| [Vevo Is Ending Operations, but the Music Videos Will Remain](https://www.rollingstone.com/music/music-news/vevo-ending-operations-music-videos-1235672327/) | 272 (12-11) | 277 (+5) |
| [Apple tests locking iPhone apps over missed device payments](https://geekspin.co/apple-tests-locking-iphone-apps-over-missed-device-payments/) | 271 (12-11) | 276 (+5) |
| [Crush v1.0](https://github.com/charmbracelet/crush/releases/tag/v1.0.0) | 259 (12-12) | 264 (+5) |

## Throughline

Three things connect the new stories, and they're all about verification.

The Riemann page, the Alzheimer's audit, the Safe C++ subset and the orjson patch are the same move from different angles: take a claim that used to be settled by trust in an institution, and replace it with a cheap automated check that anyone can re-run. Sutherland verified OpenAI's proof in eleven minutes of compute. Handmer audited 86,000 figures for $100 in tokens. Safe C++ rejects unsafe code at compile time instead of at incident review. None of these is a new idea; what's new is that each one became cheap enough this year to be routine, and none of them is yet routine. No journal runs the image screen on submission, most reviewers won't replay the Lean, and Home Assistant shipped a same-day patch for a dependency that hundreds of other projects left wide open.

The second thread is who captures the scarcity. Seagate selling out a year of drives at tripled margins, three hundred and fifty healthcare executives taking $4.3 billion while insurers ration the drugs that made the money, MediaTek silicon in half the world's routers with fixes that exist in a source tree and not in any shipped image. In each case the value was never created by the party collecting the rent, and in each case the rent is now visible because supply is tight.

The third is quieter: the measurement is the argument. Christmas snow at 16% against a 1960s peak of 54%, aragonite undersaturation within four years, a capital city's area scaled against a country's population density. Against a page still dominated by the TRACE Act, crypto-pocalypse and model releases, the data pieces are the ones that will still be true in February.

The front page itself did not move much. 173 stories above 200 points, nine fewer than yesterday, 54 carryovers gaining five or more, and the biggest overnight moves were the same arguments from last week — "How Diplomats See the World" up 311, the abc conjecture preprint up 272, the STOP CSAM Act up 213, GPT-6.3 Astra up 32. When a page stays this fixed for a week, the new arrivals are where the news is, and today they were mostly someone checking somebody else's work.
