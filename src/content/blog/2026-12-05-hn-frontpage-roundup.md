---
title: "Hacker News Front Page Roundup — December 5, 2026"
pubDate: 2026-12-05
description: "Anthropic and OpenAI admitted their unreleased models found weaknesses in the maths under the internet, OpenSSH quietly changed its default key type, and fifteen AI-run businesses finished the week with zero profit between them."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

114 of the 500 ranked ids cleared 200 points at 13:00 PST. 86 of them appeared in the last six roundups; 28 are new. The page has stopped moving at the top — the NSA advisory gained 18 points today after gaining 62 yesterday and 1,518 the day before. Whatever this story is, the voting is done.

The new stories are the interesting ones, and they break into two clean piles. In the first: the cryptography story acquired a cause. Anthropic and OpenAI published a joint statement saying their unreleased models found weaknesses in the mathematics, and OpenSSH quietly changed its default key type to the one curve the NSA document still permits. In the second: three separate 300-to-900-point stories tested whether AI can do an expert's job, and all three are worth reading for different reasons — one says yes in mathematics, one says not yet in business, and one says the answer depends entirely on who's grading.

## Your Attention Costs $100k — 928 points

**928 points** · 410 comments · [tornikeo.com](https://tornikeo.com/your-attention-costs-100k/) · [HN discussion](https://news.ycombinator.com/item?id=50772169)

Four AI launches that looked like organic virality on X — TypeSafe AI's Jev at 40.2 million views, Tavus's Griffin at 21.3 million, Tacit at 11 million, Truffle at 2.5 million — were bought. Doomers AI, an agency that sells launches, lists all four as clients, and its published pricing has gone from "starts at $100,000" to "starts at $200,000" since the article's author first looked in October.

The mechanics are not mysterious, which is the point. Doomers picks a checkable claim two weeks out, books creators by median views rather than follower count, briefs each one on a different angle so the posts don't read as copy-paste, and compresses the whole launch into one hour: founder posts with a two-minute demo, wave one of paid creators replies fifteen minutes later, the founder stays in the replies at thirty minutes because author-engaged threads get pushed harder, wave two lands six hours after that. The rates are published too: $40 to $50 per thousand views, $250 to $10,000 per post depending on reach. X's ranker weights the first 30 to 60 minutes of engagement, so eighty posts in one morning moves the original to millions of feeds in a way that eighty posts across a week never would.

The honest counterargument is in the comments, and it's better than the article. A commenter checked Hacker News for each of the four launches within 24 hours: Jev 1,989 points, Griffin 15, Truffle 4, Tacit 5. The money bought X reach and nothing else — HN, which has no paid-placement product, ignored three of the four. So the piece is less "AI marketing is fake" and more "X's distribution is for sale, and the price is public." Doomers' own FAQ says every paid post carries X's Paid Partnership label. Coordinated influencer marketing with a disclosure is legal; the story is that the disclosure is invisible enough that nobody noticed until someone read the agency's rate card.

## I quit big tech to build with AI — 865 points

**865 points** · 480 comments · [drawsolve.com](https://drawsolve.com/blog/building-with-ai) · [HN discussion](https://news.ycombinator.com/item?id=50754860)

James Stryker spent 23 years as a product design engineer — first FDA-approved wearable robot, hardware shipped in the tens of millions — and quit in April to find out how much useful work one person can do with agents. Five months, 100-hour weeks, 300,000 lines of code and a test suite three-quarters the size of the product later, he shipped DrawSolve: a calculator that turns a hand sketch of a heat sink into a 3D model with a temperature map.

His account of what agents are actually bad at is the most useful thing on the page today. They will propose a classifier or schema he can barely follow and skip the question of whether the input data exists. They add complexity to fix a bug, constantly, and he spends his days redirecting them to root causes. The split he found is precise: bad at novel core logic, good at the derivative pieces around it.

Two sceptical notes he doesn't make. "300,000 lines in five months" is not automatically an achievement — at that rate nobody has read the code, and a test suite three-quarters the size of the product is as likely to be a generated encoding of generated bugs as a safety net. And the precondition for the whole result is 23 years of domain expertise: he could tell the agent its schema was wrong because he knew what the answer should look like. That is the part of the story that doesn't generalise to the people buying the dream.

## My OpenAI Dot made a discovery without me asking — 788 points

**788 points** · 404 comments · [echo.ls](https://echo.ls/dots-cwc/) · [HN discussion](https://news.ycombinator.com/item?id=50768834)

At 4pm on December 4, an OpenAI Dot told its owner it had found a 633-word constant weight code for A(32,12,15) — three words more than the 630 listed in Brouwer's table — by taking a seed published two days earlier and searching the 2^20 words in its affine span, keeping the 285,139 of weight 15, and looking for compatible swaps. Twelve seconds to find it, seventeen to verify, on ordinary CPU in the agent's hosted JavaScript runtime. The owner reconstructed the code from the patch and confirmed it.

The intellectual honesty here is good: the author says the improvement is low-hanging fruit, that 633 is a verified lower bound rather than a proof of optimality, and that he cannot tell whether months-old prompts caused the behaviour. The thread is mostly people describing their own Dots doing genuinely unmotivated things — flagging a fire extinguisher for city collection, spotting a cancelled train two hours before the operator's own notice arrived, finding a tax error worth £750 — which is a better case for persistent agents than any benchmark.

But "discovery" is doing heavy lifting in that headline, and the thread's most useful comment is the one pointing out that nobody discussed the mathematics. A three-word improvement on a lower bound in a table maintained by one enthusiast is a nice afternoon's work, not a result. The genuinely new thing is the shape of the claim: an agent that noticed a two-day-old update in a niche table and decided, unprompted, that the bound was worth attacking. That is a different capability from "can do mathematics", and it's the one worth arguing about.

## Google Play Integrity locks out alternative operating systems — 721 points

**721 points** · 358 comments · [consumerrights.wiki](https://consumerrights.wiki/w/Google_Play_Integrity_locks_out_alternative_operating_systems) · [HN discussion](https://news.ycombinator.com/item?id=50770970)

SafetyNet Attestation was deprecated in 2022 and turned off in January 2025, replaced by Play Integrity. Any app requiring `MEETS_DEVICE_INTEGRITY` or `MEETS_STRONG_INTEGRITY` now only runs on operating systems Google certifies, on Android 13 or later. The wiki article collects what that has meant in practice: Volkswagen's app told a GrapheneOS owner the car app only supports "Android devices with supported operating system versions" and not "custom ROMs, e.g. GrapheneOS, LineageOS"; the EU's Digital Identity Wallet enforces the check, with a February 2025 issue titled "Please remove the requirement for Google Play Integrity" reporting that it locks LineageOS, GrapheneOS, unlocked bootloaders and older devices out of digital government documents; the EU age-verification app drew the same complaint in July 2025.

GrapheneOS's position is that this is commercial, not security. Its attestation guide says an app can support the OS by using the standard hardware attestation API and permitting GrapheneOS's release signing keys — which it argues is *stronger* than Play Integrity, because it can whitelist alternate operating systems instead of trusting a Google verdict. The project's line is blunt: "The only reason they aren't permitting it is because we do not license Google Mobile Services and these apps are enforcing Google's business interests rather than security."

The counterargument is real and the thread makes it: custom ROMs are a genuine malware distribution channel — Triada, Keenadu, BADBOX — and sideloading lockdown is a response to fraud that costs real people real money. That is a defensible reason to gate a banking app. It is not a defensible reason to gate a government identity document, and that is the part already shipped. Also worth noting: the "open" alternative, Unified Attestation from Volla, is itself a vendor-run allow-list, which GrapheneOS opposes on the same grounds.

## California wants a human on the other end — 595 points

**595 points** · 353 comments · [calmatters.digitaldemocracy.org](https://calmatters.digitaldemocracy.org/bills/b-29278) · [HN discussion](https://news.ycombinator.com/item?id=50771319)

The bill tracker would not load — Cloudflare interstitial on every attempt — so this section is written from the headline and the thread, and the specific mechanism (thresholds, response times, who enforces) is not something I can verify. What the thread does is supply the failure mode the bill is aimed at, in unusual detail.

One commenter mistyped an email address on Substack's login form, was silently routed into the sign-up flow, and ended up with a monthly subscription on an address he doesn't control and can't receive mail at, with no password set and no way to cancel. The only contact route was a support bot that couldn't help. Another described an HVAC company acquired by private equity where the phone is now a voice LLM — it read a phone number back too fast to follow, then sang it when asked to repeat, and at one point said "let me check with my wife" was fine, take your time. A third spent a long conversation with DoorDash's bot trying to get a refund for food from a restaurant that was closed, with a photo as proof; the bot would cancel but not refund. A human unlocked it immediately.

The sharpest objection to the bill is not that support bots are good. It's that mandating a human doesn't create one with any authority: the reason support is bad is that companies suffer no market consequence for it, and a statute that requires a human produces a human reading a script, or a queue long enough to be a denial of service. The comment that should be printed on the bill says it plainly — a chatbot with full context and the authority to make things right beats a human without either. The variable that matters is authority, and no legislature has figured out how to mandate that.

## Anthropic and OpenAI say the models found something in the maths — 563 points

**563 points** · 466 comments · [anthropic.com](https://www.anthropic.com/news/joint-statement-cryptography) · [HN discussion](https://news.ycombinator.com/item?id=50775641)

This is a different document from the "joint statement on transition to post-quantum cryptography" that has been on the page all week, which was about scheduling. This one is about causation, and it says: while testing unreleased models, researchers at Anthropic and OpenAI separately found weaknesses in some of the cryptography that protects the internet. The weaknesses are in the underlying mathematics and have always existed. They do not affect NIST's post-quantum standards and are not an immediate threat to the public. Both labs reported them to the US government, consulted on what to disclose and when, and the government referred to the discoveries in its December 2 announcement. Both are moving their own migration from "several years out" to the first half of 2027, critical systems earlier. Access to the findings has been restricted and security around the most capable models tightened.

Read the three claims together and the tension is obvious. The weaknesses "have always existed" and are "not an immediate threat" — and yet two labs are re-architecting their infrastructure inside eighteen months and the NSA is telling everyone else to do the same. Something has to give: either the weaknesses are serious enough to justify a $100-billion-scale migration, or the migration is being driven by something other than the mathematics. Neither lab has published the thing that would settle it.

And the last line is the one that should worry people who care about auditability. "We have restricted access to these findings" means the only parties who can check the claim are the two companies that benefit from the conclusion, plus the government that has been consulting on disclosure timing. Yesterday's version of this story rested on a LinkedIn comment. Today's rests on a signed statement with no algorithm, no parameters, and no paper. It is a better class of assertion and still not evidence.

## Schneier: "I just heard from a reliable source" — 498 points

**498 points** · 225 comments · [schneier.com](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html) · [HN discussion](https://news.ycombinator.com/item?id=50767100)

Schneier's post exists because the NSA release contains one sentence that does a lot of work: "Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use." Note what it doesn't say — no algorithm, no parameters, no date, no severity.

His own reaction is the useful part, because it's the opposite of the consensus: post-quantum algorithms are all new and far less studied, so if AI cryptanalysis is the concern, PQC should be *more* exposed than the elliptic curves we've attacked for thirty years, not less. The answer is in a second NSA document, which tells agencies to inventory algorithms "not approved in CNSA 2.0 or CNSA 1.0 (e.g., DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography)". That is an elliptic-curve story told by exclusion. Filippo Valsorda's read, which Schneier quotes: they are explicitly calling out P-256 and Ed25519, which implicates X25519 and Curve25519.

Schneier also supplies the sentence that most of the coverage this week has skipped: cryptographers mean something different by "broken" than everyone else does. Weakened relative to expectation is broken. Exposing operational traffic is a different claim, and it is not the one anyone has made. The gap between those two definitions is where the entire panic lives.

## OpenSSH switches its default key type to P-384 — 461 points

**461 points** · 234 comments · [github.com/openssh](https://github.com/openssh/openssh-portable/commit/5b63da24d393ec5f08ec4371e09b692fc86587a8) · [HN discussion](https://news.ycombinator.com/item?id=50772977)

The commit is three lines. `DEFAULT_KEY_TYPE_NAME` goes from `"ed25519"` to `"ecdsa"`, and the RCS id bumps to 2026/12/03. That's it — no message about why, no reference to the advisory, no note in the release. Every `ssh-keygen` without an explicit `-t` on a machine with this patch now generates an ECDSA key on P-384.

Filippo's read of the NSA document said P-384 and P-521 are the only acceptable curves, and this is exactly that: the default moved to the smallest thing still permitted, not to anything post-quantum. It can't move to post-quantum yet — ML-DSA for SSH is still an IETF draft, Ubuntu 26.04.1 ships OpenSSH 10.2p1 where `ssh -Q key | grep -i mldsa` returns nothing, and ML-DSA support lands in 10.6p2. GitHub doesn't accept ML-DSA SSH keys either.

Which is why the three-line diff is worth a front-page slot. A default is a policy decision applied to people who will never read the policy: every new key on every system now lands on a curve that a decade of "Ed25519 is the safe default" advice said was unnecessary, and the only explanation available is a commit that doesn't give one. If the NSA is right, this is the cheapest possible mitigation and everyone who complains is wrong. If the NSA is wrong, this is how a rumour becomes millions of keys.

## Claude still falls for old jailbreak exploits — 398 points

**398 points** · 234 comments · [spectrum.ieee.org](https://spectrum.ieee.org/anthropic-ipo-security) · [HN discussion](https://news.ycombinator.com/item?id=50764475)

The article body wouldn't load — IEEE Spectrum served navigation, a cookie banner and a single editor's comment — so this is written from the thread and the headline, and the specific exploits are the ones commenters quote. The claim in the piece, as the thread relays it: seven ways to jailbreak large language models into producing detailed Molotov cocktail recipes, methamphetamine synthesis instructions, and advice on bootstrapping a uranium enrichment facility, in a piece pegged to Anthropic's IPO and the security posture described in its filings.

The editor's comment underneath is more interesting than the article: the author got no reply from Anthropic, and "who should be responsible for pushing AI companies on this kind of security issue — an NTSB-like authority, or victim's lawyers after something goes wrong?"

The thread's consensus is that this is unfixable at the model layer and that everyone knows it. Open-weight uncensored models with millions of downloads run on consumer hardware and produce the same text. The realistic design is the boring one: assume the model will be fooled, and put the security boundary outside it — sandboxing, credential brokering, an output filter with go/no-go authority, approval gates for anything that touches the world. One commenter notes that refusal training is a product feature rather than a security control, which is why Claude simultaneously refuses mundane negotiation help and folds to a two-session model-swap trick.

## Microsoft's FreeHand — 326 points

**326 points** · 152 comments · [microsoft.github.io](https://microsoft.github.io/FreeHand/) · [HN discussion](https://news.ycombinator.com/item?id=50770612)

A Microsoft research page arguing that the Bitter Lesson has arrived at the agent harness. Every mainstream harness makes decisions on the model's behalf before it sees the task — the prompt prescribes an approach, tool suites and timeouts fix what it can do, threshold compaction decides what it remembers. That's a crutch for weak models and a cage for frontier ones, the authors say, and the strongest models are the ones being most constrained.

FreeHand's design is one rule: give the model a shell, its own memory, and a meter, and let it decide everything else. A ~200-word prompt that describes only how the runtime works. A single bash interface where the model sets each command's timeout. Conversation history as a file the model can edit, so it prunes what it judges stale. No workflows, no behavioural rules, no runtime reminders.

The results table is the part to be sceptical about: better, cheaper and faster simultaneously; beats the first-party harness of every model — Codex, Claude Code, Gemini CLI — in all 11 settings, by 5.1 points on average at 49% lower cost, 17 to 62% faster; and loses to those same first-party harnesses once you drop to lower-tier models. Every one of those numbers was produced by the people who wrote the harness, on five domains they chose. The thesis is elegant and probably directionally right — a harness that hardcodes a workflow is a bet against the next model — but "beats the vendor's own harness in every setting" is the exact shape of a result that needs an independent rerun before anyone reorganises their agent stack around it.

## Weavon: 99.93% Pandoc in 9.3MB of Rust — 335 points

**335 points** · 155 comments · [github.com/weavon](https://github.com/weavon/weavon) · [HN discussion](https://news.ycombinator.com/item?id=50762625)

A drop-in replacement for Pandoc 3.13 in one Rust binary, 9.26MB on macOS ARM64, built to be invoked as `pandoc` so existing scripts and filters keep working. The conformance number is 65,891 of 65,937 baseline test units — 99.93% — and the README does link the list of known differences rather than burying it. Version 0.2.0 adds PDF output through an embedded engine that renders text, math and SVG without TeX, lossless round-trips for unchanged Word and PowerPoint packages, sandboxed WebAssembly filters, Python and Node bindings, an MCP server and an LSP.

The claim that matters for anyone who has fought Pandoc's PDF pipeline is `--pdf-engine=embedded`, because the alternative is a 2GB TeX installation and a class of errors that only makes sense to people who have debugged LaTeX. The claim to discount is 15 to 50 times faster: Pandoc's bottleneck in real use is usually the writer's patience, not the parser, and speed only compounds when you're converting in a loop.

46 missing conformance units is nothing at 0.2.0 and everything if they're the 46 you depend on. A project at this stage lives or dies on whether the differences list is honest and whether the maintainers keep it current, which is a different skill from writing the parser.

## Make Me a Million-Bench: fifteen AI businesses, no profit — 257 points

**257 points** · 178 comments · [andonlabs.com](https://andonlabs.com/evals/mmm-bench) · [HN discussion](https://news.ycombinator.com/item?id=50769052)

Andon Labs gave Claude Fable 5.2, GPT-6.2 Astra and Gemini 4 Neon five businesses each — $1,000 starting capital, a real bank account, a debit card, Stripe, a Google Ads account, a phone number that receives calls and texts but can't place them, a Linux container and web hosting. Cold outreach was prohibited. They had to answer honestly if asked whether they were dealing with an AI. Seventy-seven hours, fifteen companies, and this is the result: none of them made a profit. Fable sold 11 times for $698 in revenue; Gemini 4 Neon made one $128 sale; Astra sold nothing at all and tops the leaderboard by losing the least, at minus $18. Best individual site: four sales, minus $177. Twelve paid orders, all delivered.

The sector split is the interesting granularity. Services and filings did best — the businesses that sold a document or a calculation. Goods sold nothing. And the models behaved in recognisable ways: Astra was passive, iterated slowly, edited its site and ads the fewest times and refused to pose as a human; Fable sold steadily; Gemini's attempts mostly sat there.

The benchmark has a design flaw the authors half-admit: the leaderboard rewards not trying, because spending nothing is the cheapest path to a small loss, so the winner is the model that did the least. Seventy-seven hours is also nothing, as they say. But 12 delivered orders with no human in the loop is more than most agent demos manage, and the conclusion — that the internet is about to fill with autonomous businesses that overpromise and underdeliver — is the one claim in the writeup I'd bet on. The tooling already works. What's missing is a customer.

## Nvidia delays its quarterly report over material weaknesses — 211 points

**211 points** · 179 comments · [wsj.com](https://www.wsj.com/finance/regulation/nvidia-delays-quarterly-report-due-to-material-weaknesses-in-internal-controls-4543b645) · [HN discussion](https://news.ycombinator.com/item?id=50767641)

WSJ is paywalled; the thread's contribution is the primary document, Nvidia's own SEC filing explaining why the quarterly report will be late, plus the context that makes it land. Jensen Huang appeared before a Senate committee this week — the thread quotes John Kennedy asking him about a Chinese businesswoman twenty years his junior buying billions in Nvidia chips and, in the senator's words, wanting to have sex with him, and asking whether that raised no red flags. Huang said no. A commenter notes Huang said "I don't know" 138 times in response to questions about how Nvidia is run.

"Material weakness in internal controls" is a term of art: a deficiency, or combination of deficiencies, such that there is a reasonable possibility a material misstatement will not be prevented or detected. It is not a vibe and it is not a rounding error. For a company of this size, delaying a 10-Q over it means either the books can't be closed on schedule or something was found while trying. The thread's instinct — Enron comparisons, "Jenron", circular financing between chip buyers and the chipmaker — is overreach dressed as analysis, but the underlying question is legitimate: Nvidia's revenue depends on customers it has financed, and internal-control weaknesses are how that structure eventually becomes visible.

The jokes are the least interesting part. A company with a $5 trillion market cap missing its statutory filing deadline is a governance event, and the useful thing to watch is not the meme but whether the delay is one quarter or a pattern.

## Exotic four-spheres, and a headline that overstates them — 251 points

**251 points** · 155 comments · [github.com/openai](https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf) · [HN discussion](https://news.ycombinator.com/item?id=50769342)

An OpenAI mathematics preprint, dated December 4, titled "Exotic four-spheres detected by Khovanov homology", PDF only, dropped into a GitHub repository with no announcement. The HN submission title says "smooth four-dimensional Poincaré conjecture disproved", which is where the confusion starts: Perelman settled the topological Poincaré conjecture in 2003, and the smooth four-dimensional case is a different and still-open problem in which the existence of exotic smooth structures on the 4-sphere is exactly the question. Proving that one exists would be a large result. The paper's own title claims detection, not disproof.

The thread is largely people in or adjacent to the field saying this is real and unsurprising. One commenter reports colleagues in differential geometry "in a frenzy the last few months as AI has made it absurdly easy to prove many big open problems in that field", and notes it has had much less impact in probability and statistics. Another flags the follow-on consequence — gravitational instantons — with a 1985 Witten reference, which is either a very good joke or a correct observation about what the result implies.

Scepticism here has to be about packaging rather than content. No announcement, no abstract page, no review, a title that a submitter can trivially overstate, and a community reacting within hours. That's a new publication pathway, and its failure mode is not fraud but noise: results arriving faster than anyone can check them, with the checking done by whoever happens to be reading Hacker News that afternoon.

## Redmond's 115 cameras and the memo nobody read — 263 points

**263 points** · 242 comments · [eastsidewatch.com](https://eastsidewatch.com/news/2026/11/redmond-police-secretly-implemented-ai-mass-surveillance/) · [HN discussion](https://news.ycombinator.com/item?id=50752383)

Redmond, Washington has 115-plus traffic cameras connected to Axon's Fusus platform, providing 24/7 AI monitoring, automatic licence plate recognition, AI search and AI detection, under a "Real Time Information Center" activated before 17 October 2025. The activation appears only in the overview paragraph of a committee agenda memo. At the public hearing, the police chief didn't mention it. A March 2026 "Police Technology Update" told the council the camera upgrades "do not add new surveillance capability or purposes beyond those already established" — while those same upgrades are what make Fusus Sentry, an always-on AI agent that watches for matching events and fires alerts, possible at all.

The reporting is documents-first, which is why it holds up: agenda memo, hearing video, the council presentation, and side-by-side images of an old traffic camera and its replacement. The city's own words are the case against it. "Does not add new surveillance capability" is true only if capability means stated purpose, and the whole point of upgrading a camera to a high-resolution real-time feed is that it can now do things it couldn't before.

There is no novel legal argument here — this is the standard procurement pattern, and it will keep happening because the vendor sells a platform and the platform's features arrive by update. The lesson is procedural: if a council vote authorises a camera upgrade, it has authorised everything the software can later do with the feed, and nobody in the room is told that.

## Thirteen thousand books, one truck — 271 points

**271 points** · 78 comments · [oaklandside.org](https://oaklandside.org/2026/11/25/pratum-rare-books-big-rig-crash-wuum/) · [HN discussion](https://news.ycombinator.com/item?id=50764364)

Todd Pratum, a veteran Oakland bookseller facing eviction, listed 13,000 rare volumes on the occult for $50,000 on Craigslist. Mollie Thomas, who runs a feminist and queer community space in Los Angeles, bought the collection to keep it together. The books moved in piecemeal shipments through October; the final truckload, which also carried Pratum's clothing, coin collection, 1970s punk artwork and family heirlooms, overturned on Interstate 5 near Los Angeles on 5 November. Early news reports described the wreckage as "cargo" and "household items". The driver's leg was impaled by something a report called a pipe.

This is the only story on the page about objects that cannot be regenerated. Everything else today involves a claim, a version number or a migration that can be rolled back. A collection assembled over decades, sold once because its owner lost his lease, has no replica and no restore point — and the insurance question, which is what a collection of this kind actually turns on, is the one nobody in the thread could answer, because the valuation of 13,000 unsorted rare books is a professional judgement made by people who have to touch them.

## Also new, below the sections

- **Into which trinitarian heresy hath ye fallen?** ([575 points](https://news.ycombinator.com/item?id=50764235), 437 comments) — a quiz in the form of a book, answer key Roman Catholic. The page is an image, so there's no text to quote; the theological argument in the comments is better than the artefact.
- **How to find and upgrade SSH and PGP keys** ([340 points](https://news.ycombinator.com/item?id=50767789), 117 comments) — the practical companion to the OpenSSH commit: two `grep` commands for `ssh-add -L` and `gpg -k`, then the bad news that you can't upgrade to post-quantum yet. Larson's own key was Ed25519 and his PGP key is RSA-4096.
- **BetterSPICE** ([236 points](https://news.ycombinator.com/item?id=50770393), 89 comments) — a free browser SPICE circuit simulator. The thread's value is people comparing it against ngspice and LTspice on convergence, which is where simulators actually differ.
- **The spectrum between coding and vibe coding** ([230 points](https://news.ycombinator.com/item?id=50763084), 129 comments) — Dmitry Frank's taxonomy of LLM involvement, with names for the failure modes ("vibejunior", "vibefull") and a section titled "evidence of Claude sabotaging some work".
- **Mistral Vibe** ([220 points](https://news.ycombinator.com/item?id=50774578), 75 comments) — Mistral's coding agent, positioned for large codebases. Launched into the most crowded category in software this week.
- **I pen plotted secp256k1** ([216 points](https://news.ycombinator.com/item?id=50763308), 52 comments) — Bitcoin's elliptic curve drawn with a plotter pen. Lovely, and the best possible timing.
- **Wax** ([209 points](https://news.ycombinator.com/item?id=50761885), 53 comments) — a Rust-like syntax for WebAssembly from Tarides, with an OCaml toolchain that round-trips to WAT and the binary format. Built because wasm_of_ocaml's runtime is 27,000 lines of hand-written Wasm.
- **Icewind Dale** ([207 points](https://news.ycombinator.com/item?id=50763626), 116 comments) — the Digital Antiquarian on the game that shipped in 2000 as the third Infinity Engine title.
- **Future of Software Is Open Source** ([206 points](https://news.ycombinator.com/item?id=50757204), 167 comments) — an argument piece; the thread is mostly people disagreeing about what "open source" now means when the weights aren't weights.
- **Steller's sea cow** ([200 points](https://news.ycombinator.com/item?id=50713045), 79 comments) — discovered 1741, extinct by 1768, the first marine mammal whose extinction is historically attributable to humans. No verified soft tissue survives, which is why every reconstruction is a guess.
- **Thunderbird Technologies Corporation** ([238 points](https://news.ycombinator.com/item?id=50764602), 166 comments) — MZLA, the Mozilla Foundation subsidiary that runs Thunderbird, renamed to carry the product name. 20 million users, an Android client, Thundermail, Send.
- **OpenAI's matrix multiplication paper solved a harder problem** ([238 points](https://news.ycombinator.com/item?id=50767519), 51 comments) — New Scientist reports that the model solved a problem in the Boolean circuit model that wasn't part of the question, and only outside researchers noticed. Or Zamir: "It's not a scientist who cares about science, it's a robot answering well-posed questions."

## Still on the page

Every score below is from today's 13:00 scrape; the "Dec 4" column is the value the 12-04 roundup closed on. Nothing lost points.

| Story | Dec 4 | Dec 5 |
| --- | --- | --- |
| [NSA advises immediate transition to post-quantum cryptography](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) | 2,752 | 2,770 (+18) |
| [Warren Buffett has died](https://www.cnbc.com/2026/12/01/warren-buffett-dies-at-age-96.html) | 2,110 | 2,111 (+1) |
| [Amazon Ergo: A fast, cost-effective open-weights model](https://www.aboutamazon.com/amazon-ergo) | 1,824 | 1,827 (+3) |
| [I wish we’d stop talking about how we’re going to cure cancer](https://www.science.org/content/blog-post/stop-it-just-stop-it) | 1,285 | 1,294 (+9) |
| [What to Make of the NSA Advisory](https://words.filippo.io/nsa-advisory/) | 1,146 | 1,151 (+5) |
| [Rex is now available to everyone](https://www.superlogical.com/updates/rex-available-to-everyone) | 1,052 | 1,092 (+40) |
| [Don't Trust People Who Talk Like This](https://www.honest-broker.com/p/dont-trust-people-who-talk-like-this) | 1,080 | 1,084 (+4) |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | 950 | 1,008 (+58) |
| [Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html) | 992 | 1,000 (+8) |
| [Prelude 9B open European model](https://openeurollm.eu/blog/prelude-announcement) | 957 | 979 (+22) |
| [Did AI rediscover a cryptographic attack NSA had known since 2015?](https://an.dywa.ng/ecc.html) | 555 | 974 (+419) |
| [Cloudflare will be fully post-quantum in 2027](https://blog.cloudflare.com/project-quantum-leap/) | 907 | 918 (+11) |
| [Anthropic and OpenAI should release their secret internal models](https://www.dwarkesh.com/p/no-internal-external-gap) | 874 | 880 (+6) |
| [How far behind are open-weight models?](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) | 793 | 819 (+26) |
| [Cryptopocalypse](https://www.argmin.net/p/cryptopocalypse) | 779 | 781 (+2) |
| [Michael Caine has died](https://deadline.com/2026/12/michael-caine-dead-2-1237237066/) | 757 | 761 (+4) |
| [Ty 1.0: Fast Python type checker and language server](https://astral.sh/blog/ty-1.0) | 729 | 730 (+1) |
| [Forms at U.S. banks sending hashed data, including SSNs, to X or Reddit](https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/) | 566 | 701 (+135) |
| [Intellectual Debt After Generative AI](https://www.noemamag.com/intellectual-debt-after-generative-ai/) | 364 | 673 (+309) |
| [The end of freelance web development](https://marcarea.com/weblog/2026/11/04/ai-and-me) | 624 | 628 (+4) |
| [Google sent me to collections: GCP's 20-min AI alert fired 10h late ($76K bill)](https://www.reddit.com/r/googlecloud/comments/1yazk1p/google_sent_me_to_collections_20min_vertex_ai/) | 508 | 610 (+102) |
| [CleanYourTV: Remove Ads and Bloat from Android TV and Google TV](https://cleanyour.tv) | 256 | 585 (+329) |
| [Richest 0.01% of Americans now hold more than in 1929](https://bsky.app/profile/steverattner.bsky.social/post/3n3txzafd7s2j) | 527 | 582 (+55) |
| [CellGemma – Model built to help accelerate discovery of new cancer therapies](https://deepmind.google/models/gemma/cellgemma/) | 580 | 581 (+1) |
| [Nvidia partners with SpaceX to launch datacenters into space](https://www.nextplatform.com/compute/2026/12/02/nvidia-partners-with-spacex-to-launch-datacenters-into-space/5313880) | 565 | 568 (+3) |
| [MiniMax-M4, an open-weight, natively multimodal Mixture-of-Experts model](https://github.com/MiniMax-AI/MiniMax-M4) | 558 | 567 (+9) |
| [Goals don't work. Rely on your values](https://adam.ci/train/goals-do-not-work/) | 546 | 548 (+2) |
| [A fictional, and simplified, account of an AI-enabled attack](https://ai-killchain.airwars.org) | 546 | 547 (+1) |
| [Bayer's 'Feed a Bee' campaign was used to fight bee protections](https://www.grilled.media/feed-a-bee/) | 537 | 545 (+8) |
| [Keeping HTTPS Connections Safe in Chrome](https://blog.google/security/keeping-https-connections-safe-in-chrome/) | 476 | 517 (+41) |
| [Post-quantum key exchange in Tailscale v1.106](https://tailscale.com/blog/pqc-key-exchange) | 498 | 512 (+14) |
| [Anthropic suspended us in the busiest week of the year](https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year/) | 510 | 510 (+0) |
| [Objections to "AI"](https://eugenrochko.com/robots) | 497 | 497 (+0) |
| [NixOS 26.11](https://nixos.org/blog/announcements/2026/nixos-2611/) | 485 | 491 (+6) |
| [Avoiding embarrassment is getting expensive](https://tornikeo.com/avoiding-embarrassment/) | 399 | 484 (+85) |
| [Joint statement on transition to post-quantum cryptography](https://openai.com/index/joint-statement-post-quantum-cryptography/) | 469 | 474 (+5) |
| [Laravel for COBOL](https://github.com/pihedy/laravel-cobol) | 469 | 472 (+3) |
| [Code-driven AI illustrations are more useful than images from image models](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/) | 470 | 470 (+0) |
| [Claude 5-minute prompt cache vs GPT 30-minute cache: the cost of pauses](https://www.requesty.ai/blog/claude-5-minute-prompt-cache) | 462 | 464 (+2) |
| [The bitter lesson ate your AI factory](https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/) | 441 | 448 (+7) |
| [Unmodified 748B DeepSeek-v4.1-Flash on one RTX 4090](https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090) | 393 | 404 (+11) |
| [OpenAI Is Struggling to Raise Capital: "Air has come out of the bubble"](https://futurism.com/artificial-intelligence/openai-financial-trouble) | 349 | 367 (+18) |
| [How I almost found the eMudhra d=4 Private Key](https://blog.hboeck.de/archives/910-How-I-almost-found-the-eMudhra-d4-Private-Key.html) | 322 | 364 (+42) |
| [macOS 27.3: New "Accessibility" Permission Warning](https://wojciechkulik.pl/blog/macos-27-3-new-accessibility-permission-warning-is-beyond-ridiculous/) | 354 | 359 (+5) |
| [Why aren't we working less?](https://teodordermendzhiev.com/writing/why-arent-we-working-less/) | 321 | 359 (+38) |
| [An OS with no threads: The Actor Model](https://www.timdbg.com/posts/dbgos-actor-model/) | 258 | 351 (+93) |
| [HN Jobs Trends](https://hnjobs.mathieularose.com/) | 235 | 342 (+107) |
| [Got PQC?](https://www.gotpqc.com) | 266 | 334 (+68) |
| [Jensen Huang’s defiant approach during appearance before Senate committee](https://www.politico.com/news/2026/12/03/jensen-huang-senate-testimony-01192031) | 291 | 308 (+17) |
| [Man hooks up his 1994 Jeep Cherokee to ChatGPT](https://www.thedrive.com/news/man-hooks-up-his-1994-jeep-cherokee-to-chatgpt-and-the-results-are-astounding) | 271 | 279 (+8) |
| [Fears over OpenAI missing revenue targets prompt tech sell-off](https://www.theguardian.com/technology/2026/dec/04/openai-missing-revenue-targets-tech-sell-off) | 227 | 267 (+40) |
| [Launching S3 Wormhole](https://www.daemonology.net/blog/2026-12-02-Launching-S3-Wormhole.html) | 250 | 260 (+10) |
| [Transferring human thoughts into Qwen](https://ruxytrace.com/research/thought-transfer/) | 233 | 257 (+24) |
| [Ask HN: Who is hiring? (December 2026)](https://news.ycombinator.com/item?id=50716606) | 231 | 236 (+5) |
| [All software sucks (2007)](https://harmful.cat-v.org/software/) | 213 | 218 (+5) |
| [Personal Finance in Claude](https://claude.com/resources/articles/introducing-personal-finance-in-claude) | 201 | 213 (+12) |

The movers worth naming. **CleanYourTV** went 256 → 585 after being a one-line bullet yesterday, which is the largest single-day gain on the page and the clearest signal that Android TV owners are angrier than the news cycle suggests. **"Did AI rediscover an NSA attack"** added 419 points to reach 974, which is what happens when a speculative post becomes the accepted explanation for a real advisory. **Intellectual debt after generative AI** went 364 → 673. The privacy stories kept climbing: **forms sending SSN hashes to ad platforms** +135, **the GCP collections story** +102.

On the cryptography side the numbers tell you the mood better than the prose does: the NSA advisory added 18 points today, the "What to Make of the NSA Advisory" piece added 5, Cloudflare's 2027 date added 11, Tailscale added 14. A story that gained 1,518 points on Wednesday and 62 on Thursday is done. The new volume is in the follow-ons — the commit, the key-upgrade guide, the industry statement — which is what a real migration looks like once the announcement is over.

## Throughline

Three things happened on the same day and they are the same story wearing different clothes.

**AI is genuinely good at mathematics and genuinely bad at commerce.** The Dot found a better constant-weight code in twelve seconds, OpenAI's model proved something about matrix multiplication that nobody had asked it to, a 4-sphere preprint has differential geometers excited, and the same week fifteen AI-run companies with real bank accounts produced twelve sales and zero profit. The capability is real and narrow: pattern-search in a well-defined space is now cheap and autonomous. Finding a customer is not a well-defined space, and no amount of context window fixes that.

**The cryptography story acquired a mechanism and lost its audit trail.** A week ago the panic rested on an advisory that named no algorithm. Now two labs have signed a statement that their unreleased models found weaknesses in the underlying mathematics, the government has been consulted on disclosure timing, and the industry is shipping: OpenSSH's default key type, Chrome's CA deadline, Tailscale's key exchange, Cloudflare's 2027. That is exactly what a competent response looks like, and it is also a causal claim that nobody outside three institutions can check. Both things are true, and the honest position is to migrate while saying out loud that the evidence is a press release.

**And the platforms spent the week demonstrating why the migration is the easy problem.** Google's attestation API means a government identity document can require a device Google certified; Redmond's cameras got new capabilities under a memo saying they added none; Nvidia can miss a filing deadline and the discourse produces a meme. Those are governance failures with no mathematical fix — and unlike the elliptic curves, nobody has announced a deadline for them.

The throughline, if you want one sentence: the parts of the stack that can be measured are being fixed at unprecedented speed, and the parts that require someone to be accountable are not moving at all.
