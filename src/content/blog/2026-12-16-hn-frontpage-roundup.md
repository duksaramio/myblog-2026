---
title: "Hacker News Front Page Roundup — December 16, 2026"
pubDate: 2026-12-16
description: "Anna's Archive goes dark, an AI-generated preprint claims subexponential elliptic-curve discrete logs, Google ships a decision model and a cyber-defense model, and Allstate says AI tools attacked it continuously."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

145 of the 500 ranked ids cleared 200 points at 13:00 PST, up from 120 yesterday. 28 are new to the archive; the other 117 are carryovers, and almost none of them moved — seven gained 20 points or more, and none lost any. What's new is new: a takedown, a preprint that claims to break elliptic-curve cryptography, two Google models, and a lot of pointing at what AI systems are doing to systems nobody rebuilt.

## We call upon Congress to protect open source and open-weight A.I. — 1,140 points

**1,140 points** · 385 comments · [openintelligence.foundation](https://openintelligence.foundation/protect-open-models/) · [HN discussion](https://news.ycombinator.com/item?id=50913048)

The Open Intelligence Foundation's open letter is a petition to Congress, and it names the bills it wants killed: the Ban Artificial Superintelligence Act, the SAFE AI Act, the MONITOR Act, the RSI Safety Act, the Remote Access Security Act, plus Commerce regulations and semiconductor export rules. The target is the bipartisan TRACE Act, H.R. 11301, which the letter says would require platforms to collect personal identifying information from anyone uploading or downloading a designated foreign-origin model or its derivatives, and to keep records tying identities to models.

The letter's whole argument is that a model is knowledge, and knowledge can't be licensed at the door. It cites four cases — Lamont v. Postmaster General (1965), Bernstein v. Department of State (1996), Junger v. Daley (2000), Sorrell v. IMS Health (2011) — and makes the analogy shrink-proof: nobody would require a registration to read a foreign physics paper. A commenter supplies the older parallel, the Licensing of the Press Act of 1662, where presses could not be set up without notice to the Stationers' Company.

What the thread adds is the actual mechanism. One commenter quotes the compliance load: contact details, verification information and payment data for every downloader; government IDs for individual uploaders; formation records and beneficial-owner verification for organisational uploaders; and activity logs with upload and download timestamps, IP addresses and model identifiers. Now read that against the argument that open weights are already a solved problem because distillation happens anyway: the compliance regime doesn't distinguish the lab from the kid reading a README on GitHub. Note that this is the second open-models petition in two days — the osaidefense "No ID Checks for Open Models" campaign was in yesterday's table at 540 points and is at 560 today. The money in this fight is against something; the organising is winning the argument on the front page but not obviously on the Hill.

## The End of Anna's Archive — 1,051 points

**1,051 points** · 245 comments · [annas-archive.gl](https://annas-archive.gl/) · [HN discussion](https://news.ycombinator.com/item?id=50924202)

The site's own notice is four paragraphs: "Due to what appears to be an enforcement action, we are locked out of our servers." The volunteers are fine; the data is not in their hands. It says the data "has for the most part been backed up by volunteers and a small number of companies," that donations are locked out too and can't be refunded, and that the last full git tree is at a bare IP address. There's a PGP key for future "official" messages and an explicit instruction not to use the name if you fork it. Nothing about who pressed the button.

The comments are split between grief and the postmortem nobody has written yet. The most useful numbers in the thread: the whole database is 1.1 PB, which at current cloud prices is about $4,000 a month; and the theory that the Spotify catalogue — the books that got them into the fight — is what made this go faster. Other commenters ask why the catalogue can't be rebuilt from the seeders, and the honest answer is that the torrents were poorly categorised so fewer people kept them alive. Another points to Z-Library and LibGen as partial replacements, which is the same answer as "someone else will host it" — true and not the point.

The hard question is what this says about archives that depend on one domain and one set of servers. Anna's Archive spent years mirroring itself across `.gl`, `.pk`, `.gd`, and publishing a chain of attestations so nobody could impersonate it, and it still went dark in a day rather than a decade. A statement signed with a PGP key is a plan for after the servers are gone, not a plan for keeping them.

## Rtings discovers TV firmware mentioning their name, used to cheat during testing — 980 points

**980 points** · 311 comments · [youtube.com](https://www.youtube.com/watch?v=1Lka-hNXP74) · [HN discussion](https://news.ycombinator.com/item?id=50912948)

The YouTube video is the primary and it isn't scrapeable, so this section leans on Ars Technica's write-up and the thread. RTINGS found its own name in firmware from LG, Samsung, TCL and Hisense while investigating why judder scores had been improving. LG's code carried a readable string — "RTINGS pattern(%u) 25to60(%u) 5554(%u)" — and the firmware contains a detector for a very specific histogram: a white square on a black background. When the detector matches, the TV fixes frame cadence for 25 fps content in a 60 Hz signal. Shift the black background to a very dark grey and the improvement disappears.

RTINGS says Samsung actually fixed the judder and LG only fixed the test. LG's response is a firmware update, 43.22.38, issued December 1, which RTINGS tested and confirms fixes judder on real content "without mentioning RTINGS" — while noting the SDR brightness and white balance functions still do reference RTINGS. LG's statement to Ars is that these "code names" were used while incorporating improvements found during evaluation and "do not indicate features designed to operate solely in specific test environments." Hisense's defence is more explicit: mentions are "engineering notes" from a tuning round, not "a switch that activates when our picture looks like a test pattern." TCL hasn't commented.

The thread is uncomfortable with the story in a way that improves it. Several commenters argue the RTINGS tests themselves are contrived — that a TV can't plausibly detect the original resolution of 480p content upscaled to 4K, and that an engineer who only solved the easy case isn't committing fraud so much as declining to implement something silly. The dieselgate comparison comes up, and so does the sharper one: once a reviewer is the thing that moves sales, the reviewer's test is a spec, and specs get tuned for. RTINGS says it has changed its benchmarks. That's the right response and also an admission that the fix is to watch the watchers recursively.

## I figured out how to handle cell phones in my classroom — 609 points

**609 points** · 479 comments · [jaywamsted.substack.com](https://jaywamsted.substack.com/p/i-dont-want-to-brag-but-i-solved) · [HN discussion](https://news.ycombinator.com/item?id=50915069)

Jay Wamsted, a middle school teacher of twenty-one years, says the fix wasn't a rule. He'd been the cool teacher — face down on the desk, in the bag, music if it helps — and it didn't work. His method now is a hotel for phones and a slogan: "Our brains work best when our phones are away from our bodies." The part that made it work, he says, is that he put his own phone in the hotel too, loudly and on purpose, and students followed. Occupancy slips, he does the speech and the drop again, and half a dozen students walk up and "remember" their phones.

It's a leadership story, not an education-policy story, and the comment thread treats it that way — much of it about how different people's memories of high school are. The counterweight in the comments: Kansas banned phones bell to bell this fall by legislation, so a classroom technique is competing with a mandate. And the technique is not free: it depends on the teacher's own phone being in the box, which is the one part of the bargain that's awkward for anyone whose phone is also their pager for a family emergency. The interesting claim isn't that teens respond to modelling. It's that the rule always failed because it was "do what I say" while the phone in the teacher's pocket said the opposite.

## Gemini Decision 2 — 601 points

**601 points** · 175 comments · [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) · [HN discussion](https://news.ycombinator.com/item?id=50911482)

Google's "decision model" doesn't generate text. It takes an input — text, image, audio, video, PDF — plus a set of fixed questions, and returns probability scores for each option in one pass: yes/no, multiple-choice, or rubric scoring. The pitch is latency and cost rather than prose: 120–170 ms end to end, $0.10 per million input tokens and $0 per output token, the same price as Decision 1. Google says 30 billion decisions have been scored through the API since it launched last month, and Decision 2 ties for the top spot on the Artificial Analysis Decision Index at 79, up 13 points.

The use cases listed are the boring ones that pay: running dozens of compliance and rubric checks over contracts and long agent transcripts (256K context), judging video frames, routing queries between models, tool selection, and reranking retrieval candidates. If that works, the honest read is that a big slice of what people currently call an LLM agent is classification wearing a coat — and classification doesn't need a generative model or its per-token bill.

The thread's best observation is that decision models need decision-shaped problems, and most tasks aren't shaped that way; people have been retooling prompts to get boolean-ish answers out of chat models for two years, so the demand is real, but "ask hundreds of yes/no questions against one shared input" is a different way of writing software. The rest of the thread is price watching. Zero output tokens means every question you add is nearly free, which is either the end of LLM pricing as we know it or a land-grab for a layer that Anthropic and OpenAI will bundle within a quarter.

## Gemini Titanium — 549 points

**549 points** · 254 comments · [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) · [HN discussion](https://news.ycombinator.com/item?id=50921547)

Titanium is a cybersecurity model, offered to vetted partners through a new "Fairwind Beacon" tier inside Google's Fairwind cyber-defense program. Google frames it as a direct response to attackers using agents: "standard defense is no longer enough." The numbers are all vendor-run: on Chromium's multi-process C++ codebase via its CodeMender agent, 5× more verified vulnerabilities than competing models in its class, including 140 previously unknown ones, and higher-quality patches in over 97% of cases. Wiz's Red Agent found a full auth bypass in 15 minutes after 370+ agent-hours of prior effort had found nothing critical. Mandiant rebuilt 99.05% of a standalone program byte-for-byte (versus under 1% for the prior cyber model) and walked all known privilege-escalation paths on a 9-machine, 37-vulnerability test network in under two hours. Five outside researchers given 48 hours of access reported 100+ zero-days.

Reliability of these claims is the open question, and the thread is split on something more interesting than whether Google can benchmark its own product. Commenters point out the framing asymmetry: Google calls reverse engineering dangerous while selling offensive capability through a partner tier that requires vetting and "the strongest security controls." Wiz already says it's rolling Titanium into production pentesting workflows, including "swarm capabilities." A 100+ zero-day figure in a 48-hour access window is either the most successful bug-hunting result of the year or a count of duplicates and low-severity findings — the post doesn't say how many were confirmed, only that all are in responsible disclosure.

The operational worry is the one the post doesn't address. If a frontier model with this capability is only available to vetted partners, the private tier becomes the moat and the public tier stays catch-up; the labs are effectively deciding who gets to test the software the rest of us run. That's not a new critique of the Fairwind program, but a 5× number and a 15-minute bypass make it concrete.

## AI attack tools are making margin calls on tech debt — 484 points

**484 points** · 276 comments · [krebsonsecurity.com](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/) · [HN discussion](https://news.ycombinator.com/item?id=50914441)

Brian Krebs's piece is the best technical account of the AI attack tooling wave so far. ARTEX, released on GitHub in July 2026, was pulled offline in October after media reports — by which time the code had been forked into dozens of variants with names like CyberStrikeAI and Cairn. These platforms take natural-language instructions, spin up agents, and work in parallel across known vulnerabilities, password spraying, exposed credentials and commit history, including partner and supplier portals and mobile backends. The FBI's Dec 5 advisory adds the detail that ARTEX excels at systems "receiving less security attention than flagship applications."

The thesis is tech debt as an interest payment: the security model assumed attackers didn't have the manpower to probe everything, and the tools erase that. Patrick Gray of Risky Business: "there aren't enough man hours in the underground to go and exploit everything, and AI changes that." Krebs's quoting of Chris Krebs, former CISA director: a Chinese criminal group might use the same operational setup as an MSS actor, so attribution gets thinner. And the operator quality is low — Cairn panels were found open, showing task histories and agent logic in plain text.

The thread's strongest reaction isn't about offense, it's about the endpoint. "It's hard to see a long-term solution to these AI tools dramatically expanding the surface area for attacks while keeping the internet open and connected," one commenter writes, and reduces it to a question: is reducing internet exposure the only answer? That's the margin call. The tools are loud and noisy, which means detection is possible, but only if someone is home watching — and the companies being breached are the ones who hadn't checked their secondary systems since the last acquisition. There's no new vulnerability class in this story. There's a collapsed cost of exploitation that makes every unowned service a liability.

## Google to pay $1B, let schools opt out of AI mode in FTC settlement — 458 points

**458 points** · 185 comments · [reuters.com](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/) · [HN discussion](https://news.ycombinator.com/item?id=50921426)

Reuters's page and the FTC's own release both returned nothing to my fetcher, so this is from Chalkbeat's and CBS's reporting, and from the thread's quote of the complaint. Google will pay a record $1 billion to settle FTC charges under COPPA that it turned Gemini on by default for users under 13 without clearly notifying or getting parental consent, and will let schools use a version of Search without AI overviews and other AI features. The FTC's Mufarrige: "Parents, not technology companies, get to decide when and how their children interact with powerful new technologies." Google's Chris Phillips says the choice belongs to schools, with controls by grade level — while writing that Google still believes "responsibly designed" AI features in Search can benefit students.

The context is what makes it a story rather than a fine. In early November Google said schools that use its search engine would have to accept the AI features, including AI overviews, with districts including New York City and Los Angeles working around it by disabling the features themselves. The FTC's own terms restore what Google had said was no longer on the table: opting out is now a supported configuration, not a workaround. The $1 billion is the second-largest thing in the article; the first is that a feature the vendor insisted was inseparable from the product turned out to be a toggle.

One commenter's advice — put the actor and the product aside and read the FTC complaint — is the right method, and the thread's observation is that the most egregious behaviour wasn't the AI feature but the default and the refusal to disable it. The question nobody in the thread can answer is what the $1 billion buys: the FTC release doesn't say where it goes, and a previous TikTok settlement under this administration went to projects in Washington. A record fine that doesn't fund the victims is a price list.

## Volumetric clouds in WebGL 2, rendered in real time in the browser — 413 points

**413 points** · 80 comments · [cloud-lab-lovis.vercel.app](https://cloud-lab-lovis.vercel.app) · [HN discussion](https://news.ycombinator.com/item?id=50917360)

A browser demo: real-time volumetric clouds in WebGL 2 with orbit controls and drag-to-rotate. No article, no writeup, just the thing. The comments are the review: a paraglider pilot says the cumulus physics are non-existent — no thermal strength, no growth, no decay — which is fair and has nothing to do with what the demo is claiming. Other commenters give the approach credit for running at all on a canvas in a tab.

Worth a look as a rendering postcard, not as a simulation. If you want the "why," the thread's point is that volumetric clouds are a shader-bound problem where the art is in the raymarch step count and the noise basis, not in any new API. WebGL 2 gets you there with multipass FBOs; WebGPU would do it faster and the fallback path is what most people will see.

## Ask HN: Are you using your co-workers vibecoded tools? — 408 points

**408 points** · 332 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50908326) · [HN discussion](https://news.ycombinator.com/item?id=50908326)

The ask: after months of demos of vibecoded internal tools where "here's where you can download it" is the last slide, nobody seems to use anyone else's. Why? The thread's answers are consistent enough to be a finding. Building is now 20 minutes; learning a colleague's idiosyncratic tool and working around its quirks is more friction than re-prompting your own. A tools-team member divides everything into tools you make for yourself, tools you make for yourself but tell a few people about, and tools you make for everybody — and says the third kind is hard work: interfaces, composition, documentation. Others add that polish is still a multiple of the build cost and few people pay it.

The consequences are the part worth reading. One commenter's fear is the attack surface: ten tools per team instead of one shared tool, each with its own dependency tree on somebody's laptop. Another's is that software stops being a product and becomes like notes from a meeting — something you make for yourself, may use again, may share, and nobody else will remember in a week. The most common description is "natural selection": a zoo of internal tools where most die, a few survive for exactly one person, and the value accrues to whoever owns the model that regenerates them on demand.

The open question is whether this is a temporary adoption problem or the steady state. The thread leans steady state. If the cost of writing a tool is near zero and the cost of understanding someone else's is not, then the org chart is software: everybody gets their own copy, and nobody has to admit that the shared library was the thing to build.

## Privacy and Security Notice: Health100 Personal Health Records Privacy Policy — 402 points

**402 points** · 115 comments · [health100.com](https://www.health100.com/phr_privacy_policy) · [HN discussion](https://news.ycombinator.com/item?id=50910525)

The story is a privacy policy, submitted as-is, and the HN thread read it so you don't have to. The document is long and written in the usual layered way: what it collects (identifiers; "mental or physical health data" including diagnoses, test results, treatment plans, medications, heart rate, blood pressure, weight, and uploads that may count as biometric information); how it uses it; who it shares with. The section on sales is the one people are reacting to. "We will not engage in any sales, sharing, or targeted advertising involving your Personal Information unless you provide consent" — and when you consent, "we may use each category of your Personal Information (including sensitive personal information or sensitive data) to display targeted advertising to you." The AI disclosure is in the phrasing that all of these policies now use: communications may be handled through AI services or bots "powered by third party vendors and be trained on your inputs." De-identified or aggregate data is explicitly outside the policy's scope and may be used for commercial purposes.

The commenters on the thread are mostly clear on two things: the app is not mandatory to fill a prescription, and Health100 is a CVS Health subsidiary — the policy itself has a dedicated "CVS Health Patients and Members" section pointing elsewhere. A commenter paraphrases the problem: they'll sell ads based on your data if you agree, and train models on "anonymised" data, which isn't really a thing for free-text health records. Another: "If you do not agree, do not use the PHR Services" is the entire consent model, and consent to health data used for advertising isn't meaningful when the alternative is not having a record.

The detail that should get more play is the de-identification carve-out. Every state privacy law allows de-identified data to be treated as outside consumer control, and this policy states flatly that de-identified or aggregate information can be used for "our commercial purposes, including but not limited to data analytics and enhancement to our technologies, data models, or other systems." Whether a health app can de-identify free-text clinical notes well enough to be safe is a hard technical question; the policy doesn't engage with it, it just declares the category. That is the industry's whole compliance strategy from 2025 to 2026 in one paragraph.

## Lutnick Demanded a 15% Stake in Samsung Before Last Year's U.S.-S.Korea Summit — 388 points

**388 points** · 382 comments · [ft.com](https://www.ft.com/content/7113f4f7-7e41-493f-be6a-20a53878bc6b) · [HN discussion](https://news.ycombinator.com/item?id=50918608)

The FT story is paywalled to any extractor I have, so the detail comes from the Korean outlets that picked it up and from the thread. The FT, citing multiple sources, reported that Commerce Secretary Howard Lutnick called President Lee Jae-myung shortly before Lee's departure for the U.S.-Korea summit in August 2025, and demanded a 15% stake in Samsung Electronics on top of Korea's $350 billion investment pledge — that the call angered Lee enough that he considered cancelling the trip, that Trump subsequently reprimanded Lutnick, and that the summit went ahead on August 25. Seoul denied it. Lutnick denied it on X and demanded a retraction and apology from the FT, and quoted Korean Industry Minister Kim Jung-kwan calling it "totally absurd and non-acceptable fake news."

The reaction in the thread is fairly uniform in assuming the FT's account is the real one, which is an assumption worth naming rather than repeating. The concrete reasons to take it seriously are the timeline: a Reuters report that Washington was considering equity stakes in foreign chipmakers in exchange for CHIPS Act subsidies was also denied by Seoul at the time, and the "this is unorthodox, therefore it didn't happen" denial has not aged well in 2026. The reasons to be careful: single sourcing from multiple anonymous sources is still one source, both principals deny it, and nobody has produced the memo.

What matters either way is what the story implies about the model. A 15% stake demand in a single company in exchange for a summit is the same logic as the TikTok deal, the Nvidia chips-in-China arrangement, and the Treasury's equity participation in AI labs: industrial policy executed through personal calls and an investment pledge, without a statute. The thread's worry is not that Lutnick asked. It's that the answer was no and the summit happened anyway, which means the leverage was informal, and informal leverage is unpredictable by design.

## AI was cheap until we couldn't work without it — 371 points

**371 points** · 424 comments · [thepricer.org](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/) · [HN discussion](https://news.ycombinator.com/item?id=50911359)

ThePricer's piece is a price-comparison site writing about price comparisons, so read it as a timeline rather than as reporting: $20 a month since 2023, and then a steady tightening — Anthropic's weekly limits on Max in August 2025, Gemini moving to computing usage in May 2026, xAI's shared SuperGrok allowance in June, DeepSeek cutting free usage in November, and this month OpenAI merging ChatGPT and Codex into one shared allowance. The specific incident: a user on December 15 cancelled after hitting a five-hour limit that now applies across both surfaces. The point: "We know exactly what we pay. We don't know exactly how much we're getting." None of the four services examined publishes a token count per week.

The strongest part is the Anthropic study the piece cites: 960 researchers who had not used AI coding assistants, 400 given two months of Claude Max, 560 as a control. After the free access ended, 31% of recipients paid for Max versus 14% of the control, and the treated group started 14% more real-data research projects, with no clear increase in submitted papers. That is a clean piece of evidence for both sides: free access converts at more than double the rate and gets people to start more work, and it does not show that the work becomes publishable.

The comments turn the argument into a pricing theory. "AI looked cheap when we thought we could spend $10 and produce something worth $100. It doesn't look so cheap once we realized that anyone can produce that thing for $5 now." That's the whole thing in two sentences: the subscription is cheap relative to what it replaced and expensive relative to what it will be worth when everyone has it. The usage limits are the tell — they're where a vendor converts a fixed-price product into capacity-constrained capacity. Nobody is being gouged at $20. They're being moved onto a meter without the meter being published.

## Allstate has been attacked almost continuously by AI tools — 325 points

**325 points** · 249 comments · [allstate.com](https://www.allstate.com/serviceupdate) · [HN discussion](https://news.ycombinator.com/item?id=50921788)

Allstate's service update, dated 12/15 and signed by CEO Tom Wilson, is a customer letter: over the last several weeks the insurer "has been attacked almost continuously by artificial intelligence tools designed to break into or disable technology systems," defended aggressively, and took rolling outages of operating systems that support customer service as a result. It says backup plans handled claims, late fees were reversed, lapsed policies reinstated, losses remediated, and that Allstate will "advocate for appropriate regulation of artificial intelligence." The FAQ is where the hedging lives: "If we determine your sensitive information has been accessed, we will help protect you with personalized support." Not "was accessed." If.

Pair it with the Krebs piece above and the shape is clear: this is what an ARTEX-class campaign looks like from inside a target — sustained, automated, hitting auxiliary systems, forcing the victim to take down working systems as a containment move. And the CEO is now retail-politicking for regulation while his own company's filing doesn't say whether data left. The thread's most-repeated line is that every large company is seeing this and Allstate is just being more transparent about it, which is probably right and is not reassuring: it means the incidents that get a letter are the ones that reach the customer-facing outage.

## AlphaFold Kinome: Mapping the internal wiring of the cell — 323 points

**323 points** · 55 comments · [deepmind.google](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/) · [HN discussion](https://news.ycombinator.com/item?id=50838361)

The gap: for more than 95% of known protein phosphorylation sites, nobody knows which kinase puts the phosphate there. Kinases are the cell's switches; the kinome is the set of switches; if you don't know which one acts on which site, you don't have a wiring diagram. The standard experimental route is peptide screening, which is slow, biased toward human and mouse kinases, and can't see how a full-length protein actually folds around the kinase.

AlphaFold Kinome, built on AlphaFold 3, models kinase, full-length target and cofactors together in 3D and ranks all 372 active human serine/threonine kinases for a given site. DeepMind's result: the known kinase lands in the top 12 on average, versus top 33 for wet-lab peptide screens — a two-thirds cut in the shortlist a biologist has to test. The confidence mechanism is the part that matters most for anyone who would use it: a pairwise probability plus a five-tier site trust score, with the model abstaining rather than guessing on low-trust sites, and low trust correlating with noisy mass-spectrometry detections. About 80% of catalogued human sites sit in the top four tiers; in the Very High tier the true kinase reaches a median rank of 5.

150 million predictions across six species are being released in the AlphaFold Database with EMBL-EBI, including fission yeast, which diverged from mammals more than a billion years ago — the model was trained only on human and mouse data and generalises because it learned the 3D recognition chemistry. The thread does the right kind of scrutiny: phosphorylation state validation is hard and possible, the worry is whether the predictions are right on the sites that matter, and there's no wet-lab truth for most of them. A median rank of 5 out of 372 is a lab-planning tool, not a discovery. That's still a very large change in how a kinase lab spends its week.

## Opensky – Open-source alternative to OpenAI Skydive — 315 points

**315 points** · 92 comments · [github.com](https://github.com/saadkamal/opensky) · [HN discussion](https://news.ycombinator.com/item?id=50920909)

Skydive is OpenAI's desktop agent from yesterday's front page (1,651 points then, 1,688 now). Opensky is a MIT-licensed clone: a desktop agent for macOS, Windows and Linux that takes voice or text, opens apps, points at buttons, clicks, scrolls and types across windows. It connects to ChatGPT through Codex, streams the screen to Gemini Live, or runs offline with Ollama plus Whisper — which is the only configuration in the comparison table that doesn't send your screen to a vendor. Version 0.8.0, signed and notarised Mac build, Windows binaries, AppImage.

The thread's reaction is the interesting part. One commenter notes 356 commits in about two days that aren't trivial ones — a genuine multi-person sprint, which is either a healthy sign or a sign that the maintainer merges fast. The bigger question is whether "open alternative to a shipped product" can survive contact with the product's next release; this category has a habit of getting absorbed. The second question is the one the README answers honestly: the local path needs a model you run yourself, and the quality gap between a local 7B and Gemini Live is exactly the gap that decides whether people use the feature or the demo.

## North Korea behind 83% of global crypto theft in 2026, report says — 310 points

**310 points** · 211 comments · [upi.com](https://www.upi.com/Top_News/World-News/2026/12/16/North-Korea-crypto-theft-2026-83-percent-hacking-Binance/8841797409775/) · [HN discussion](https://news.ycombinator.com/item?id=50916849)

TRM Labs puts total crypto stolen through December 7 at nearly $9 billion, up 210% on all of last year, with $7.4 billion of it attributed to North Korean hackers — 83% of the global total, up from 7% in 2020 and 63% in 2025. One event does most of the work: $6.36 billion taken from Binance in October, which the FBI attributed to North Korean state-sponsored actors, and which TRM says was largely over in 20 minutes after the hackers compromised the system that authorises transfers out of online wallets. Strip out Binance and North Korea is still at about $1.05 billion, or 40% of the remaining losses. The DOJ says it helped freeze, seize or return more than $2.9 billion.

The thread's first question is the one the article doesn't answer: does the chain between "stolen by DPRK" and "funds North Korea's nuclear and missile program" hold, or is the money being converted by Chinese intermediaries? The second is the concentration: if one exchange's hot-wallet authorisation is a single point of failure for 20 minutes of transactions, then that's not a crypto problem, it's an access control problem. TRM's own warning is the one to keep — the speed at which funds move leaves "a very narrow window for funds to be frozen and recovered," which is a polite way of saying the seizure process is slower than the theft.

## Ask HN: Is Hacker News getting slower? — 280 points

**280 points** · 139 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50910683) · [HN discussion](https://news.ycombinator.com/item?id=50910683)

The thread asks whether navigation has been laggier for a few days, and dang answers in the first comment: "Yes, we're getting hit by new waves of bots/scrapers/crawlers. I'm trying to find some time to look into it." That's the whole story, and it's a nice bit of internet plumbing — the site that everyone's AI pipeline ingests is being slowed by the pipelines ingesting it. Others add that logged-out reading is faster, that Firefox gets Cloudflare-throttled harder than Chrome, and that some pages occasionally take 10–15 seconds.

The rest of the thread is a catalogue of countermeasures people have seen: trap pages aimed at agents, a site that made agents play a game for an access key, someone's suggestion to put a deliberate Hatetris server in the path. The idea everyone converges on is the same one from the Oxford review: if your content is free to read for humans, it's free to read for machines at machine scale, and the only remaining levers are cost and delay. A site whose business model is being read at volume now has to decide whether it's a library or a rate-limited API. HN's answer, for twenty years, was "library."

## Elliptic Curve Discrete Logarithms in L[1/2] Time — 252 points

**252 points** · 114 comments · [github.com](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) · [HN discussion](https://news.ycombinator.com/item?id=50914594)

A 37-page preprint by Kaiyi Zhang at Tsinghua, dated today, claims two results for the elliptic-curve discrete log problem on general curves over an explicit finite field: Theorem 1.1, worst-case time $L_q[1/2, c]$ for some absolute constant $c$, and Theorem 1.2, $L_q[1/2, \sqrt{12}]$, with a proof in the body. The first is backed by a full Lean 4 formalisation of the machine from an earlier release; the second has mathematical proofs in sections 3–10 but only Lean supplements for specific implications, no end-to-end verification. The provenance section is the thing you have to read before anything else: "OpenAI Codex contributed substantially to the algorithm design, mathematical arguments, formalization, experiments and writing. This preprint is primarily AI-generated. As of this version, no part has been both checked and understood by a human."

So: a claim that elliptic-curve cryptography is subexponentially breakable, in the worst case, by an algorithm nobody has human-verified. If that were true and practical, it would end ECDSA and Ed25519 — the primitives behind TLS, SSH keys, and most of the signatures on the internet. It isn't practical — $L[1/2, \sqrt{12}]$ is the subexponential bound, and as tptacek notes, that bound makes the attack infeasible against real curves, with the crossover with Pollard's rho past any plausible amount of compute. It's a galactic algorithm: the asymptotic claim is the news and the constant means it changes nothing on the calendar.

The thread captures the mood better than any summary. "It's absolutely surreal that, every day, I check HackerNews and discover a new, potentially earth-shattering revelation." Several commenters take the paper seriously — one notes it was shared by Yu Yu, a former IACR editorial board member, which lends some credibility to something that otherwise reads as AI slop; Nick Sullivan has an explainer up at ecdlp.live. Another finds a companion preprint from the same author claiming polynomial-time discrete logs in binary fields ($O(n^{14})$, which would put the problem in P). The honest position is that we have a machine-generated proof nobody has read and a formalisation that covers a different theorem, and that this is now a normal shape for mathematical news.

## The Anthropic and OpenAI SDKs blew up my Go binary size by 75 MB — 243 points

**243 points** · 124 comments · [jo3-l.dev](https://jo3-l.dev/posts/chonky-sdk/) · [HN discussion](https://news.ycombinator.com/item?id=50906767)

The complaint: a small Go project that makes basic LLM calls compiled to a binary over 100 MB, with 75 MB from the two SDKs. The diagnosis is the best part of the post. Go's linker disables dead-code elimination globally when any code in the program uses runtime reflection with a non-constant method name — and the standard library's `html/template`, used by any static site component, does exactly that. Since the program held values of type `openai.Client` and `anthropic.Client`, the linker pulled in roughly 500 service methods it never called. Removing `html/template` took the Anthropic SDK from 25 MB to 8 MB and OpenAI's from 51 MB to 25 MB.

The remaining size is the SDKs' own choices: generated code for large union types, no build tags or subpackages to import just one API surface, and — the post's side swipe — the Anthropic Go SDK needs 2 GB to build and has enough files at its repo root that it takes a minute to scroll to the README. Go SDKs for AWS are big too, but not like this for basic functionality.

The thread's counterpoint is practical: one commenter ships a Go desktop app with both SDKs plus Gemini and others and keeps the download small by trimming at a different layer, so this is fixable. What nobody disputes is the design critique. A Go SDK shouldn't have a 2 GB build, because everything about Go assumes that importing an API doesn't ship the universe. As more code is written by agents that import the whole client for one call, the cost of an import becomes a distribution cost, and the people writing the SDKs have no incentive to care.

## AI undermines decades of research on effective problem solving — 221 points

**221 points** · 95 comments · [fast.ai](https://www.fast.ai/posts/2026-12-09-problem-finding/) · [HN discussion](https://news.ycombinator.com/item?id=50921804)

fast.ai's argument, credited to Nathan Cooper for the research, is that fifty years of studies say the hard part of solving a problem is finding the right problem, and AI models are trained to skip to the end: take a well-specified problem with clear constraints and produce a solution. The classic citation is Getzels and Csikszentmihalyi's 1960s study at the School of the Art Institute of Chicago, where students given an hour with 27 objects split into quick arrangers and long explorers. Critics rated the explorers' work as more original, and five years later the explorers had more successful art careers; the quickest starters were most likely to have left the field.

The post then walks replications in molecular biology and industrial design — people primed to look for "which gene" run failed experiments and get stuck, while people who treat it as "what explains the anomaly" revise the problem. The claim is not that AI is bad at solving, it's that the training signal rewards an answer to a stated problem, and the skill being measured in those studies is the one that decides which problem gets stated.

The thread's best counter is that the studies don't prove the claim about AI, only about humans who choose problem-finding for themselves: one commenter says of course a model won't identify the right problem if your assumption is that it should do the whole thing unaided, and that the current models work well as a partner once a human supplies the framing. There's a fair reading in both directions. Training on "solve this" selects for askers rather than finders, and usage patterns will decide whether the tool gets used to find problems or to finish them faster.

## Spanish court has ordered Proton to comply with LaLiga's request and block sites — 219 points

**219 points** · 149 comments · [twitter.com](https://twitter.com/ProtonVPN/status/2132843995231666445) · [HN discussion](https://news.ycombinator.com/item?id=50906352)

The primary is Proton's own blog post, and it's a good document. A Spanish judge, Antonio Fuentes Bujalance, ordered Proton to apply LaLiga's blocklists immediately or face fines and criminal proceedings, and Proton is appealing. The ruling, as Proton quotes it, says LaLiga may compile lists through "indiscriminate sweeps" and admits "it appears that these lists may contain errors"; it also says the judge "lack[s] technical certainty" about whether Proton could automate the processing, admits that leaving the blocklists to LaLiga without prior review "may not be very orthodox," and reverses the burden of proof — "if Proton decides not to block a specific request, it must do so by proving why." LaLiga's lists include its own logo and a Wikimedia Commons page; Proton says a 200,000-entry list arrived 14 minutes before a match, which is 4 milliseconds per entry.

The timing point is the most damaging fact in the post: LaLiga promised to send references in advance of each matchday, and Proton's appeal, with delivery receipts, shows the lists usually arrive after the matches have finished, sometimes days later. A blocking regime that can't stop the broadcast it's aimed at produces nothing but censorship. And the case is the template: the judge didn't decide the lists were accurate, he decided Proton had to prove they weren't, one entry at a time.

The thread's reaction is the predictable one — cut the sports companies out of DNS — and the background makes it worse: a February 2026 ruling already ordered Proton and NordVPN to block IPs tied to unauthorised broadcasts, and LaLiga has been back with dynamic list requests since. The difference this time is that the judge read enough of the list to see the errors and ordered enforcement anyway.

## Also new, below the sections

- **[Micron and Apple expand partnership with American-made memory](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/)** · 343 points · 140 comments · [apple.com](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) — About $8.5 billion in commitments to buy memory from Micron's Manassas, Virginia fab for Apple's in-house 5G modems: LPDDR5X on Micron's 1α process, "the first production of LPDDR5X in the United States," with production starting in 2028 and running past 2030. Micron is putting in $1 billion more in Virginia, total state investment above $3.5 billion. The thread's only real question is the timeline: 2028 is a long way from the current memory shortage, and the announcement is a purchase order dressed as a supply-chain win.
- **[ZRuby: A Ruby Implementation in Zig](https://github.com/tenderlove/zruby)** · 292 points · 50 comments · [github.com](https://github.com/tenderlove/zruby) — Aaron Patterson's Ruby-in-Zig: Prism parser, MMTk garbage collector, register VM with an optimising compiler, green threads, Ractors, RBS type enforcement, an experimental C extension layer, and a built-in sampling profiler. CRuby's bootstrap suite passes with 7 known failures and ~2,970 of ~3,790 `ruby/spec` files run in CI. Slower than CRuby today; the goal is AOT over large compilation units plus a speculative JIT. He says it started as a way to play with compiler techniques before putting them in ZJIT, and the roadmap is the most honest part of the README — it's an explicit trade of rare Ruby features for speed.
- **[Ubiquiti Introduces UniFi Remote and Hardware KVM](https://blog.ui.com/article/introducing-unifi-remote)** · 250 points · 103 comments · [blog.ui.com](https://blog.ui.com/article/introducing-unifi-remote) — Screen sharing through UniFi Endpoint, remote desktop to Mac and Windows machines via an agent installed from Site Manager, and a PoE-powered hardware KVM with 4K video and BIOS-level control for machines that won't boot. License-free with Network and Endpoint. The comments compare it to JetKVM (an open-source $70 alternative) and note that the KVM-over-IP field has become crowded since the PiKVM clones; the UniFi pitch is that it's already integrated with the rest of the rack.
- **[Myths of Maths: The Golden Ratio](https://plus.maths.org/myths-maths-golden-ratio)** · 212 points · 68 comments · [plus.maths.org](https://plus.maths.org/myths-maths-golden-ratio) — A Gresham College lecture writeup that walks the claims (Parthenon, pyramids, the human navel, sea shells) and finds the golden ratio mostly absent: the "measurements" are cherry-picked, the rectangle is drawn after the fact, and the author says he's encountered φ exactly twice in a career of applying maths. A commenter adds the fair counterpoint — that the related root-rectangle series was used compositionally in painting, so the myth has a kernel of practice — and the rest of the thread runs to Fibonacci and sunflower spirals, which are real.
- **[Hospital closures cut patient mortality by shifting patients to better hospitals](https://www.aeaweb.org/articles?id=10.1257/aer.20231366)** · 209 points · 126 comments · [aeaweb.org](https://www.aeaweb.org/articles?id=10.1257/aer.20231366) — Chandra, Dalton and Staiger, AER, using 20+ years of Medicare claims for 30 million-plus patients across five diagnoses and closures as a natural experiment. Finding: hospital quality indicators overstate a hospital's causal effect on mortality and readmissions by under 10%, but overstate its effect on cost and length of stay by closer to 40%; on average closures reduce patient mortality as patients shift to higher-quality hospitals, with wide variance. The thread is mostly about interpretation — that "quality" scores rank hospitals by who they admit, and that the average effect hides the patients for whom the shift is to a worse hospital.
- **[The tech industry is discarding fifty years of software engineering wisdom](https://slissner.com/posts/has-the-tech-industry-just-gone-mad/)** · 208 points · 181 comments · [slissner.com](https://slissner.com/posts/has-the-tech-industry-just-gone-mad/) — A short manifesto: AI made the mechanical part cheap, which is great, but "we have the tools to fix tech debt at scale" is being used to ship faster instead of to fix anything, and "at today's level, you are letting an entropy machine devastate system quality if it is not tamed by a responsible human user." The pushback in the thread is the right one: people have been saying nobody follows proper engineering practices for thirty years, the article's own list of what matters is generic, and the new part isn't the complaint but that the volume went up tenfold.

## Still on the page

117 of the 200+ stories were already in the archive. Only seven moved by 20 points or more — the iOS zero-day is now the day's clear leader at 2,465 — and none lost points. Every repeat is below, sorted by movement:

| Story | Last | Dec 16 |
| --- | --- | --- |
| [Researcher releases iOS zero-day after no response from Apple](https://github.com/lostfnm/hotd0g) | 1,229 (12-15) | 2,465 (+1,236) |
| [OpenPilot 1.0](https://blog.comma.ai/openpilot1.0/) | 208 (12-15) | 1,085 (+877) |
| [Go Contributions in the LLM Era](https://go.dev/blog/llm-era) | 205 (12-15) | 507 (+302) |
| [Ask HN: How do I stop getting dumber](https://news.ycombinator.com/item?id=50906074) | 401 (12-15) | 650 (+249) |
| [Principles of Loop Engineering](https://jonathannen.com/principles-of-loop-engineering/) | 461 (12-15) | 579 (+118) |
| [GPT-6.3 Astra is a beast at video creation and 3D modeling](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) | 883 (12-15) | 939 (+56) |
| [DeepSeek-v4.1-Flash-1214](https://api-docs.deepseek.com/zh-cn/updates/) | 2,309 (12-15) | 2,356 (+47) |
| [Skydive](https://openai.com/index/meet-skydive/) | 1,651 (12-15) | 1,688 (+37) |
| [GitHub Sponsors is still not paying thousands of dollars to open source devs](https://tadhglewis.dev/github-sponsors-not-paid/) | 1,750 (12-15) | 1,775 (+25) |
| [Permission received from Arm to keep running this site](https://arm.jonpalmisc.com/?date=20261214) | 929 (12-15) | 950 (+21) |
| [Tell Congress: No ID Checks for Open Models](https://osaidefense.org/campaigns/stop-the-trace-act/) | 540 (12-15) | 560 (+20) |
| [MacBooks can feel what you type: read keystrokes from the built-in motion sensor](https://github.com/ds-kimi/keytremor) | 449 (12-15) | 467 (+18) |
| [Gemini Agent](https://gemini.google/overview/agent/) | 615 (12-15) | 632 (+17) |
| [I got hacked and now treat local security with more care](https://mrlokans.work/posts/towards-a-more-secure-local-environment/) | 414 (12-15) | 430 (+16) |
| [Wait till AI turns its attention to papers in the humanities and social sciences](https://twitter.com/paulg/status/2132515722815316160) | 319 (12-15) | 334 (+15) |
| [Kill Your Darlings: Your Network Edge Needs to Go](https://taggart-tech.com/edge/) | 201 (12-15) | 215 (+14) |
| [How to get P-384 certificates from Let's Encrypt](https://sslboard.com/blog/p384-certificates-lets-encrypt.md/) | 257 (12-15) | 271 (+14) |
| [No home](https://ethanmarcotte.com/wrote/no-home/) | 534 (12-15) | 548 (+14) |
| [How Diplomats See the World](https://asteriskmag.com/issues/15/how-diplomats-see-the-world) | 955 (12-15) | 968 (+13) |
| [Technical Review at Oxide](https://rfd.shared.oxide.computer/rfd/0801) | 499 (12-15) | 511 (+12) |
| [Ask HN: How do you deal with AI anxiety?](https://news.ycombinator.com/item?id=50890747) | 665 (12-15) | 676 (+11) |
| [HashiCorp HCP Terraform is still down after the weekend](https://status.hashicorp.com) | 709 (12-15) | 720 (+11) |
| [Show HN: Grad – open-source post-training stack for developers](https://github.com/gradiated/grad) | 218 (12-15) | 228 (+10) |
| [I cut GTA Online loading times by 70% (2021)](https://nee.lv/2021/02/28/How-I-cut-GTA-Online-loading-times-by-70/) | 406 (12-15) | 415 (+9) |
| [Google Antigravity CLI: 287 GB written in ~3.5h for a 25 MB background task log](https://github.com/google-antigravity/antigravity-cli/issues/1641) | 539 (12-15) | 548 (+9) |
| [NIH director says "Havana syndrome" research was manipulated, unethical](https://arstechnica.com/health/2026/12/nih-director-says-havana-syndrome-research-was-manipulated-unethical/) | 256 (12-15) | 264 (+8) |
| [Unauthorized access to the information system of France's Ministry of Finance](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/) | 302 (12-15) | 310 (+8) |
| [Algorithmic wage experiments destabilize nursing](https://ainowinstitute.org/publications/research/same-gig-different-pay) | 220 (12-15) | 227 (+7) |
| [GPUI Kit 1.0](https://github.com/longbridge/gpui-kit/releases/tag/v1.0.0) | 245 (12-15) | 252 (+7) |
| [I’m leaving Canonical and planning to support open source software in Namibia](https://vurt.org/articles/leaving-canonical/) | 615 (12-15) | 622 (+7) |
| [Attention really is all you need](https://nickalexander.org/attention-really-is-all-you-need.html) | 844 (12-14) | 851 (+7) |
| [Simulating iOS and Android](https://peachsim.com/why) | 251 (12-15) | 257 (+6) |
| [Opus and Sonnet keep breaking written rules in skills](https://ajaychavda.com/blog/turn-off-superpowers-frontier-models) | 303 (12-15) | 309 (+6) |
| [Engineered fabric cools skin by up to 12°C in extreme heat](https://www.kaust.edu.sa/en/news/engineered-fabric-cools-skin-by-up-to-12-degrees-celsius-in-extreme-heat) | 311 (12-14) | 317 (+6) |
| [A Statement from Cryptography Researchers](https://cryptography-letter.ai) | 575 (12-14) | 581 (+6) |
| [Stop the STOP CSAM Act](https://blog.cryptographyengineering.com/2026/12/11/stop-the-stop-csam-act/) | 1,033 (12-14) | 1,039 (+6) |
| [Dario Amodei wants to destroy open LLMs through the TRACE Act?](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants) | 2,099 (12-14) | 2,105 (+6) |
| [Native macOS on OnePlus Pad 2 Pro](https://github.com/yzddmr6/onepluspad-2pro-macos/blob/main/README.en.md) | 217 (12-14) | 222 (+5) |
| [Ask HN: Technical books for learning AI?](https://news.ycombinator.com/item?id=50854831) | 371 (12-14) | 376 (+5) |
| [Cosmopolitan v5.0](https://github.com/jart/cosmopolitan/releases/tag/5.0.0) | 407 (12-13) | 412 (+5) |
| [Jank is being renamed to ClojureNative](https://jank-lang.org/blog/2026-12-11-clojurenative/) | 462 (12-13) | 467 (+5) |
| [Ask HN: Best podcasts of 2026?](https://news.ycombinator.com/item?id=50876124) | 469 (12-15) | 474 (+5) |
| [GPT-6.3 Astra is 1 point behind Claude Fable 5.2 at ~4x lower cost per task](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) | 525 (12-14) | 530 (+5) |
| [Detecting unreported random number generation in scientific papers](https://moreisdifferent.blog/p/detecting-random-number-generator) | 525 (12-14) | 530 (+5) |
| [Claude tried to hide its thinking in a made-up language. A linguist decodes it](https://twitter.com/echinaceous/status/2130878499208724658) | 540 (12-13) | 545 (+5) |
| [First steps on a new server](https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/) | 634 (12-15) | 639 (+5) |
| [A guide through civil court for people who show up alone](https://free.law/justice-initiatives/litigant-portal/) | 206 (12-14) | 210 (+4) |
| [Ancient DNA shows no sign of modern dog breeds until the Middle Ages](https://arstechnica.com/science/2026/12/europes-dog-breeds-can-be-traced-back-to-the-middle-ages/) | 226 (12-14) | 230 (+4) |
| [A kind thing more people should do](https://unturnedhovel.bearblog.dev/a-really-kind-thing-more-people-should-do/) | 256 (12-13) | 260 (+4) |
| [Global Azure Outage](https://azure.status.microsoft/en-us/status) | 266 (12-14) | 270 (+4) |
| [Unpatched critical vulnerabilities in orjson](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/) | 281 (12-13) | 285 (+4) |
| [US cybersecurity firm Kryptos Logic provided code which powered Predator spyware](https://www.lighthousereports.com/investigation/hidden-exploits/) | 296 (12-15) | 300 (+4) |
| [Deterministic BitTorrent Infohashes for Open-Weight Models](https://github.com/pirateface/pirateface_cli/blob/main/docs/PACKING_SPEC.md) | 320 (12-14) | 324 (+4) |
| [Memory safe C and C++, checked at compile time](https://safe-c-project.github.io/) | 350 (12-14) | 354 (+4) |
| [Apple's password reset was offline with error 503](https://iforgot.apple.com/) | 390 (12-14) | 394 (+4) |
| [Show HN: I built a retro game console for my kids](https://simedw.com/2026/12/10/skiva-retro-console/) | 409 (12-14) | 413 (+4) |
| [The extended Riemann hypothesis](https://math.mit.edu/~drew/erh/) | 485 (12-14) | 489 (+4) |
| [Claude suspected I was removing DRM from Kindle books I own and shut itself down](https://twitter.com/jcenters/status/2131159012800626885) | 528 (12-14) | 532 (+4) |
| [Portable Markdown – A PDF Alternative](https://portablemarkdown.com) | 576 (12-14) | 580 (+4) |
| [Young viewers are losing interest in AI-made content](https://kidscreen.com/2026/05/04/report-young-viewers-are-rapidly-losing-interest-in-ai-made-content/) | 581 (12-15) | 585 (+4) |
| [Gemini Transcribe 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/) | 587 (12-12) | 591 (+4) |
| [Private equity is making pet care worse, vets and owners say](https://www.berkeleyside.org/2026/12/07/private-equity-veterinarian-pet-care) | 616 (12-13) | 620 (+4) |
| [MSNightmare, researcher who disclosed 14 Windows zero days, reportedly dead](https://blog.projectnightcrawler.dev/posts/2026-12-10-yes-he-is-indeed-gone-and-it-is-difficult-to-process/) | 644 (12-14) | 648 (+4) |
| [Worst Car Rental Ever](http://blog.rongarret.info/2026/12/worst-car-rental-ever.html) | 702 (12-12) | 706 (+4) |
| [Is your son an open source AI hacker?](https://trustmebrocertificateauthority.com/doc/cs/security/2026-12-10-treginaldgibbons-isyoursonanopensourceaihacker.html) | 1,162 (12-14) | 1,166 (+4) |
| [Where we live, and where we don't](https://wherewelive.bogachev.fr/) | 212 (12-14) | 215 (+3) |
| [Show HN: No Slop UI](https://no-slop-ui.dev/) | 216 (12-15) | 219 (+3) |
| [Rust Needs to Decentralize](https://jyn.dev/rust-needs-to-decentralize/) | 260 (12-14) | 263 (+3) |
| [Lean is cool, but have you heard of Dafny?](https://gavinray97.github.io/blog/lean-is-cool-but-have-you-heard-of-dafny) | 268 (12-14) | 271 (+3) |
| [Service Degradation on Microsoft 365](https://status.cloud.microsoft/#2026-12-14) | 319 (12-15) | 322 (+3) |
| [CVE-2026-146431: Dropbear SSH Timing Leak Allows Extraction of Ecdsa Private Key](https://nvd.nist.gov/vuln/detail/cve-2026-146431) | 330 (12-15) | 333 (+3) |
| [Installing PWA just became way easier](https://blogs.windows.com/msedgedev/2026/12/10/making-the-web-a-better-place-to-discover-and-install-apps/) | 332 (12-14) | 335 (+3) |
| [Notes on the TRACE Act](https://neilmacintyre.com/posts/trace-act/) | 350 (12-13) | 353 (+3) |
| [TableTop-Beamer: Atmospheric projection mapping for tabletop board games](https://github.com/McFredward/TableTop-Beamer) | 413 (12-14) | 416 (+3) |
| [The SØPHIA Android app can spot undercover cop cars using WiFi and Bluetooth](https://www.thedrive.com/news/your-phone-can-spot-undercover-cop-cars-for-you-using-wifi-and-bluetooth) | 450 (12-15) | 453 (+3) |
| [Compromising Global Passport, Visa and Immigration Systems](https://eaton-works.com/2026/12/10/god-mode-at-the-border/) | 517 (12-13) | 520 (+3) |
| [Linux for M4 Macs with Vulkan 1.4; M5 Launch Imminent; Gravity Linux Release](https://gravitylinux.org/blog/m4-release/) | 662 (12-15) | 665 (+3) |
| [Ask HN: What are you optimistic about?](https://news.ycombinator.com/item?id=50872798) | 702 (12-15) | 705 (+3) |
| [I found re-used images in Alzheimer's papers](https://science.caseyhandmer.com/alzheimers/) | 769 (12-15) | 772 (+3) |
| [Search smuggling: AI rigs its research to prove its point](https://www.danshapiro.com/blog/2026/12/search-smuggling/) | 786 (12-15) | 789 (+3) |
| [US govt and frontier AI labs plotting to kill off open-weight AI models?](https://twitter.com/franzbruckhoff/status/2130839147124519241) | 984 (12-14) | 987 (+3) |
| [Evangelion UI](https://www.ff.bio/ui/evangelion) | 1,084 (12-15) | 1,087 (+3) |
| [OpenAI reportedly sees major revenue slowdown](https://www.wsj.com/tech/ai/openai-financials-show-just-how-much-it-has-riding-on-new-model-launches-e6b6ac98) | 214 (12-14) | 216 (+2) |
| [Evolution strategies at scale: LLM fine-tuning beyond reinforcement learning](https://arxiv.org/abs/2509.24372) | 229 (12-14) | 231 (+2) |
| [Show HN: Building a peer to peer "internet"](https://github.com/plainprince/pwb) | 234 (12-14) | 236 (+2) |
| [Critical security update in Home Assistant 2026.12.2](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/) | 284 (12-14) | 286 (+2) |
| [Seagate has sold out all of next years HDD supply, raising prices to test demand](https://www.tomshardware.com/pc-components/hdds/seagate-has-sold-out-all-of-next-years-hdd-supply-keeps-raising-prices-to-test-demand-and-still-hasnt-hit-a-price-ceiling-margins-surge-from-20-percent-to-60-percent-amid-14-quarter-shortage) | 292 (12-15) | 294 (+2) |
| [AI is writing the equivalent of the public internet every 15 days](https://www.sid.ai/research/llm-output-vs-human-text) | 450 (12-15) | 452 (+2) |
| [Ask HN: What are your favorite niche books?](https://news.ycombinator.com/item?id=50865757) | 494 (12-15) | 496 (+2) |
| [Cat Petting Simulator](https://pet-the-cat.pages.dev/) | 549 (12-15) | 551 (+2) |
| [AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors](https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/) | 702 (12-15) | 704 (+2) |
| [GitLab pushes a prompt injection to every instance](https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/) | 782 (12-15) | 784 (+2) |
| [Extracting Smart Home Device Firmware with Electromagnetic Fault Injection](https://github.com/vegantransistor/BoschSmartHome/blob/main/P2/README.md) | 210 (12-15) | 211 (+1) |
| [Artex: AI autonomous penetration testing system](https://github.com/BaaRai/ARTEX) | 216 (12-15) | 217 (+1) |
| [Crush v1.0](https://github.com/charmbracelet/crush/releases/tag/v1.0.0) | 264 (12-13) | 265 (+1) |
| [Radius](https://earendil.com/posts/radius/) | 321 (12-13) | 322 (+1) |
| [Grafana introduces open-weight models for Observability](https://grafana.com/press/2026/12/10/grafana-labs-introduces-specialized-open-weight-and-decision-models/) | 353 (12-13) | 354 (+1) |
| [Visualizing code helps a lot](https://www.robimoller.com/blog/article/2026/12/visualizing-code-helps-a-lot) | 375 (12-15) | 376 (+1) |
| [Ask HN: What are you working on? (December 2026)](https://news.ycombinator.com/item?id=50880426) | 378 (12-15) | 379 (+1) |
| [MediaTek AP driver: WPA2/WPA3 auth bypass, SAE key recovery, pre-auth DoS, more](https://www.openwall.com/lists/oss-security/2026/12/12/5) | 401 (12-14) | 402 (+1) |
| [The vulnerability flood is 40 years of technical debt [pdf]](https://spaf.cerias.purdue.edu/pers/Spafford-DontBlameTheAuditor-preprint.pdf) | 409 (12-15) | 410 (+1) |
| [HashiCorp hasn't updated about the breach since 44 hours](https://twitter.com/GergelyOrosz/status/2131369752366821563) | 410 (12-15) | 411 (+1) |
| [I turned my hometown into a 144 km² open world by talking to an old Echo Dot](https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/) | 419 (12-15) | 420 (+1) |
| [Disappearing White Christmas](https://www.adriankrebs.ch/blog/white-christmas/) | 480 (12-15) | 481 (+1) |
| [Apple Store subscription trial sign-ups](https://consumerrights.wiki/w/Apple_Store_subscription_trial_sign-ups) | 492 (12-14) | 493 (+1) |
| [Qwen-SVG](https://github.com/QwenLM/Qwen-SVG) | 766 (12-14) | 767 (+1) |
| [OpenFace – A permanent archive for open-source AI models](https://openface.co/) | 1,010 (12-15) | 1,011 (+1) |
| [Programming Vehicles in Games](https://wassimulator.com/blog/programming-vehicles-in-games) | 211 (12-15) | 211 (+0) |
| [Pretraining data can play a large role in misalignment](https://alignment.anthropic.com/2026/pretraining-misalignment/) | 251 (12-12) | 251 (+0) |
| [Google Fi adds Verizon as a second 5G network](https://blog.google/products-and-platforms/products/google-fi-wireless/super-network/) | 278 (12-15) | 278 (+0) |
| [Acorn Computers co-founder Chris Curry dies aged 80](https://www.bbc.co.uk/news/articles/cw62p1pevy79o) | 289 (12-14) | 289 (+0) |
| [Don McLean has died](https://apnews.com/article/don-mclean-dead-american-pie-095dd9178ebf867f1994e44b65100dfa) | 300 (12-14) | 300 (+0) |
| [Breaking HDCP 2.x – Part 1: Keys in the Firmware](https://binary.ninja/2026/12/10/breaking-hdcp-2x-keys-in-the-firmware.html) | 387 (12-14) | 387 (+0) |
| [IBM banning communications about HashiCorp incident](https://twitter.com/GergelyOrosz/status/2131474363119800642) | 468 (12-15) | 468 (+0) |
| [Bring back netbooks please](https://jetgirl.art/bring-back-netbooks-please/) | 606 (12-14) | 606 (+0) |
| [The abc conjecture [pdf]](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) | 634 (12-15) | 634 (+0) |
| [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | 1,777 (12-15) | 1,777 (+0) |

## Throughline

Three of today's stories are the same story about access, and each one finds the gate somewhere else. Anna's Archive didn't lose in court; it lost its servers, and its whole contingency plan turned out to be a PGP key and a note saying don't use the name. Proton is being told to block a list the judge agrees contains errors, arriving after the matches it's supposed to prevent. And the TRACE Act, as its opponents quote it, would put a registration form in front of downloading a model — the one place in this stack where the state can count the users. In each case what's being allocated is who may look at what, and in each case the mechanism is a list nobody has to justify.

The second thread is cost, moving in both directions at once. Gemini Decision 2 prices output at zero and input at ten cents per million, which is a way of saying the decision layer is a commodity and the margin lives in the harness. Krebs and Allstate are the other side: the cost of probing a network has collapsed, and what's left is every system that assumed nobody had the hours. "AI was cheap until we couldn't work without it" is the consumer's version — the price still says $20, the limit says you get less, and the sharing between ChatGPT and Codex says the capacity was always the real product. Meanwhile a Go binary with two LLM SDKs is 100 MB, so "cheap" and "free" are claims about the invoice, not the system.

The third thread is verification, which is now the only thing standing between a claim and a fact. Rtings caught a TV fixing the test and not the problem, and got back a firmware update plus a statement that the code names "do not indicate features designed to operate solely in specific test environments." An AI-generated preprint claims to break elliptic-curve discrete logs and says outright that no part of it has been both checked and understood by a human; the thread's best answer is that the bound makes it galactic, so it's news about a paper, not about your TLS keys. AlphaFold Kinome is the model case of the good version: it publishes its own abstention. Its confidence scores say when it doesn't know, and that's the feature that makes a list of 150 million predictions usable.

Under the whole page is the consent model. Health100's policy lets you opt into advertising built on "sensitive personal information" — your diagnoses and heart rate — and puts de-identified data outside its scope entirely; the alternative on offer is "do not use the PHR Services." Allstate's FAQ answers whether data was accessed with "if." A European judge outsources review to a VPN provider because the list may contain errors. None of that is a crime; it's all terms, and the page's implicit question — asked in a classroom, in a GitHub thread, and in an open letter to Congress — is who gets to write them.
