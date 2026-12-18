---
title: "Hacker News Front Page Roundup — December 18, 2026"
pubDate: 2026-12-18
description: "Anna's Archive's defenders organise, a 90% rebuild of Epstein's shredded files, a free post-quantum CA lands in Europe, Germany mandates three months of IP logs, and Anthropic publishes a verified language it won't maintain."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

116 of the 500 ranked ids cleared 200 points at 13:00 PST, down from 162 yesterday — the ranked list is capped at 500 ids and a day of new submissions pushes the tail out, so that is the window shrinking, not scores falling. 33 stories are new to the archive; the other 83 are carryovers, and 21 of those moved by 20 points or more. The day's centre of gravity is the Anna's Archive aftermath: a takedown nobody claimed responsibility for turned into an argument about who gets to copy books, and who pays for it.

## Long Live Anna's Archive — 1,032 points

**1,032 points** · 279 comments · [murugappan.com](https://murugappan.com/long-live-annas-archive/) · [HN discussion](https://news.ycombinator.com/item?id=50951237)

The response post to yesterday's takedown, and it is not a technical argument — it's a writer saying he is fuming and why the framing of the shutdown is the part that should bother you. The comparison that does the work: Anna's Archive lost its servers for an anti-piracy case with nobody claiming responsibility, while Anthropic's Project Panama bought millions of rare books, scanned them, and left the spines sliced so the physical copies can't go back into an archive — which the author ties to what he calls Anthropic's two-trillion-dollar IPO. The author's claim is unverifiable in the strict sense but it is the argument the thread kept returning to: the people who care about you reading their novel for free are not the people who scraped it for training data.

The practical half of the thread is more useful. WeLib is up and a commenter says it carries the whole collection; the Shadow Library Uptime Monitor ([open-slum.org](https://open-slum.org/)) tracks what is still alive; and the torrent swarm triage page ([544 points](https://project-elyx.github.io/ATor/), below) is the actual recovery mechanism. A commenter pointed out the obvious gap — the torrents exist, but knowing which torrent contains which book is currently hard, which is what the triage page was built to fix — and the labelling is worse than useless: "dead" means no seeders, and a 99%-complete torrent is listed identically to a 0% one.

There is a straight-up rebuttal posted alongside it ([The irony behind Anna's Archive shutdown](https://carette.xyz/posts/money_vs_justice/), 281 points): it isn't irony, it's hypocrisy. Aaron Swartz, indicted in 2011 for pulling 4.8 million JSTOR articles through MIT's network, facing 35 years, dead in 2013 before trial; Meta torrenting LibGen, 81TB from Anna's Archive alone, per its own engineers calling it "a pretty shady website"; Anthropic paying $1.5 billion to settle and then being valued at $1.5 trillion. The post admits the moral case against shadow libraries is debatable and then points out the case is not being applied to anyone with a balance sheet. That is not a legal argument, it is a description of enforcement, and the thread did not have a way past it.

## Unshredding the Epstein Files — 912 points

**912 points** · 349 comments · [thijs.net](https://thijs.net/posts/epstein-files-unshredded) · [HN discussion](https://news.ycombinator.com/item?id=50930817)

On August 12, 2019 the FBI found a bag of shredded paper on Little St. James. In February 2021 the lab got the NY office's request to try to piece it back together and used a program called Matchmaker on 109 pages of photographed shreds. Its report claims 2,735 fragments in 286 groups; the DOJ released the photographs, and Thijs gave GPT-6.3 Astra the PDF, asked it to isolate every shred and pair fronts with backs. Astra produced 17,637 cutouts, and the reconstruction placed 8,768 of an estimated 9,772 pieces — 89.7%, against the FBI's own estimated 22.11% Matchmaker score.

The method detail that makes this believable: the model split the work across subagents and cross-checked its matches against the released FBI reconstruction. On one staff list, two strips both read "Carpenter" and were placed 22 rows apart; the back sides showed the lines didn't line up, and after swapping them the front and back matched to within about 3 pixels, down from 436. That is the kind of error-check a human does not scale to and a single pass of an LLM does not notice on its own — multi-agent cross-checking against a known partial answer, not blind inference.

The site is [in JMail](https://jmail.world/jshred). Most shreds were left uncensored by the DOJ; they followed the FBI's censoring protocol for victim confidentiality and stripped emails and phone numbers. The thread's own best line of skepticism is not about the method but about the future of redaction: one commenter points out that blurring text was always a bad redaction and is now trivially reversible, so use opaque boxes. A few commenters flag that at least one panel caption reads as negligent about what is in the image; the project itself says the lower placement of the "Carpenter" strips is still tentative. Read it as a research artifact, not a finding.

## The Hacker News community in your city — 792 points

**792 points** · 264 comments · [meet.hn](https://meet.hn) · [HN discussion](https://news.ycombinator.com/item?id=50947153)

A map of HN users who opted in, verified by pasting a token into your HN profile's "about" field. It was a Show HN in September 2024 (372 comments) and resurfaced today while the creator was mid-rewrite — his top comment apologises for the bugs and asks for reports. The mechanism is the honest part: no accounts, no scraping, a profile-mediated proof that you own an HN handle, then you show up on a map with your stated interests.

The threads split on the same line every "meet internet strangers" thing splits on. One commenter found several lost high school and college connections within an hour of him; another says one-off drinks with people weakly connected by HN has no second act — the site needs regular meetings and something to do, such as arguing about the top posts since last time. That is a real critique: a directory is not a group. Someone put up an NYC page unprompted; the creator's own second submission ([Ask HN: Should HN have its own /meet page?](https://news.ycombinator.com/item?id=50950472), 277 points) asks whether this belongs on HN itself, and got dang's answer in the thread: he has wanted to do it for years, "ask again when the new API is out". So the official version is blocked on an API rewrite, not on interest.

The privacy objection is the good one: this is the site where your comment history is your identity, and a city label plus that history is a de-anonymisation kit. The thread's proposed fix — local forums visible only to opted-in locals — does not solve it, but at least names the tradeoff.

## Everything Is Shit Now — 784 points

**784 points** · 457 comments · [enshittification.peng.ly](https://enshittification.peng.ly/) · [HN discussion](https://news.ycombinator.com/item?id=50950460)

A wall-of-shame tracker indexing 479 enshittifications across 158 services since 2005, with counters: 14 days since the last price rise, 51 since the last new ad, 78 since a feature was taken away, and a 32-day longest streak in five years "until WhatsApp ruined it". Categories are removed features, paywalls, price rises and AI pushed into things that did not ask for it; entries link out to the primary documentation. The current leaders are Goodreads killing its RSS feeds, Reddit killing RSS and dating the public API's closure, and Sony pulling bought films out of PlayStation libraries.

The comments argue about accounting. One says inflation-level price increases shouldn't count — YouTube TV going from $82.99 to $89.99 is a normal adjustment, not a withdrawal. Another notes the same $89.99 entry will appear in the "which companies do I stop buying from" list, and that for some services (school-age children, a work requirement) you have no option to stop. A third makes the only general rebuttal that survives: for every feature that got taken away, something was launched that didn't exist before — true, and not a defence of any specific entry, which is what the wall is for. The severity labels — Brutal, Shitty, Annoying — are editorial, and a price rise with no price history next to it is a claim you have to check yourself.

## NoModem – LTE on a $5 ESP32-S3: no modem chip, no SIM card — 622 points

**622 points** · 164 comments · [github.com](https://github.com/jonathanmuller/NoModem) · [HN discussion](https://news.ycombinator.com/item?id=50947421)

The S3's Wi-Fi radio is used as an SDR (building on esp-sdr) to read raw I/Q samples and transmit its own; LTE signal processing and protocol stack are ported to run on the chip, using parts of srsRAN; the SIM is a SoftSIM profile file run with onomondo-uicc. Result: a normal ESP-IDF network interface, the board registers on a real network and you get UDP and TCP sockets. Working at 10 MHz bandwidth, 20 MHz experimental. A one-click browser flash for the receive-only cell scanner; 10 MHz channel sounding, 30 cells decoded in self-test.

The caveat is large and the README states it: connecting transmits on licensed frequencies, so it's lab-only. The frequency ceiling is what a commenter picks up — the S3's radio can't reach the 850/900 MHz bands, and the CPU is only just fast enough; the counterpoint is that low-end handsets have done their signal processing in firmware for years, so the surprise is how well the trick ports to a $5 part. Comments also raise the more interesting use: a receive-only scanner makes a cheap passive cell-tower mapper, and a commenter wants to pair it with a GPS module and a Wi-Fi/Bluetooth survey for a rough location database.

The security frame in the comments is the part worth stealing: if a $5 board and a $30 SoftSIM can quietly associate with a tower, then "air-gapped" means nothing without a faraday bag. The legal frame is the opposite — the FCC would not be amused, a commenter says, and a real 4G test lab starts around $2,000 for one RU. Both are true: this is a research tool that makes an attack surface cheap to build, and no production network should see it.

## 1Password autofill leaked name, email and partial card numbers — 564 points

**564 points** · 275 comments · [terra.security](https://www.terra.security/blog/1leak-1password-autofill-leak) · [HN discussion](https://news.ycombinator.com/item?id=50939439)

The extension draws its autofill dropdown in a closed shadow root, so the page can't read it — and the page can still measure how tall it is. Terra's page guesses a character, types it into its own hidden field, and checks if the menu is still there: still there means something in the vault starts with that guess, so add another character and repeat. One frame per guess. On Terra's vault, 15 seconds got the first and last four digits of three saved cards, under 30 seconds got a full email address; names came the same way. The hiding technique is borrowed from Marek Tóth's DOM-based extension clickjacking research (DEF CON 33).

Fixed in 8.12.48.25 for card digits and 8.12.50.20 for names; email addresses still leak on default settings, so the fix on your end is to turn off "Show emails and usernames in autofill suggestions". 1Password's advisory says no page can access your data without interacting with the autofill element — Terra's page did it with no interaction at all, which is a fairly crisp example of a vendor testing the threat model it assumed rather than the one that exists.

The thread's reaction is mostly "this is why I use KeePassXC" and "this is why I don't use browser extensions", and the first is a rational if incomplete read. One commenter who has worked on autofill calls it a browser security model failure, not a 1Password bug: an extension's UI lives inside the page's rendering, and height is a side channel the platform hands over. The demo only runs in Chromium — the writeup doesn't establish Firefox behaviour, and the comments notice.

## Google Search now forcing login after 30 results — 554 points

**554 points** · 311 comments · [seroundtable.com](https://www.seroundtable.com/google-search-login-30-results-42783.html) · [HN discussion](https://news.ycombinator.com/item?id=50928360)

Since December 16, signed-out Google Search shows pages one to three and then a "Sign in to verify you're a human and see more results" wall at page four — 30 results, then nothing. SEO tools are the ones publishing this, because it breaks them: Accuranker says its signed-out fetch sees the top 30 and nothing past them, so ranks 31–100 are being copied from the last full crawl and get older every day; DataforSEO advises customers whose integrations rely on beyond page three to review their processing.

For a person this is nearly a non-event — a commenter says he has gone past page two a handful of times in his life. The people who care are the rank trackers and, more interestingly, anyone building an agent that goes looking for the web. Sign-in should not be the only way to read the ninth page of a search result, and it is not defensible as a "human verification" measure; it's a data-acquisition wall with a friendly label. The thread's secondary complaint is that Google Search is visibly degrading anyway: page URLs replaced by redirect links, generic Facebook results above the obvious Wikipedia page, and query operators that stopped working.

## Magnolia, a free post-quantum CA operated in Europe — 518 points

**518 points** · 75 comments · [blog.magnolia-ca.eu](https://blog.magnolia-ca.eu/hello/) · [HN discussion](https://news.ycombinator.com/item?id=50942178)

Geomys — Filippo Valsorda's open-source maintainer org, which runs the Go crypto packages, age, mkcert and x/crypto/ssh — is building a public post-quantum certificate authority, operated from Europe, issuing free-forever Merkle Tree Certificates over ACME with no separate sign-up. Why MTCs: an ML-DSA-44 chain with CT is about 13.3kB, and a comparable MTC is as small as 2,300 bytes. All the major browsers have signalled MTCs are the migration path for the Web PKI, and a browser vote without a CA is a plan without a plane, so they are being the CA.

The honest bit is the refusal to commit to dates: "we won't commit to any specific dates for general availability because no one would believe them". They have experimental services for ACME and TLS implementers, and the certs can already be tried with Chrome Canary's root-store testing. Certificates are free forever; the funding question is not addressed in the post and a commenter asks it directly — does this cannibalise Let's Encrypt's resources, and does it split the ecosystem's focus at exactly the wrong moment? The other unstated dependency: MTCs need client, server, CA and root-store support, and no existing CA adoption has been as fast as the model needs.

The comments are usefully technical: one asks whether ACME issuance means polling until the next tree head is published, which is exactly the operational shape of a batched log; another asks whether they'll ever do S/MIME, since free ACME-issued S/MIME certs are close to nonexistent. The post is TLS only and the question went unanswered.

## Gmail "Send as" for third-party accounts is staying — 484 points

**484 points** · 190 comments · [support.google.com](https://support.google.com/mail/answer/17101213?hl=en) · [HN discussion](https://news.ycombinator.com/item?id=50931799)

Google walked the feature back after customer feedback: "Send as" for non-Gmail addresses stays, for personal and Workspace accounts, no action needed on existing setups. What is still going: Gmailify and fetching mail from third-party accounts over POP on the web, both ending January 2027. Mobile clients keep IMAP/POP account support (without Gmailify's spam filtering and inbox organising), and syncing Gmail into other mail apps is unchanged.

The thread reads as damage already done: several people had already migrated (iCloud, Stalwart, smtp2go) and said so with no bitterness — the feature was the reason some of them had a Gmail account at all. The technical note worth knowing is that Send-as and SPF/DKIM are two different problems: if you send from your own domain through Gmail and your DNS isn't aligned, the feature works and the mail still looks like a spoof, which is how this whole mess started.

## Keycloak authentication bypass / account takeover — 461 points

**461 points** · 145 comments · [nvd.nist.gov](https://nvd.nist.gov/vuln/detail/cve-2026-127227) · [HN discussion](https://news.ycombinator.com/item?id=50942394)

CVE-2026-127227, Red Hat's CNA, CVSS 9.6: when an identity-brokering login finishes, Keycloak records that the flow completed in the authentication session without recording which user completed it. An attacker with any valid brokered account can change the session's active user to any local account — including realm administrators — and log in with no password and no MFA. Fixed in 26.4.19 and 26.6.10 (Red Hat builds; RHSA-2026:115616 and friends for the affected streams). Red Hat's workaround field says explicitly that no mitigation meets their criteria, so the answer is upgrade.

The preconditions matter for triage: you need the identity brokering feature and one account that can log in through it — an outside attacker with a self-service signup path to a brokered provider is a much worse situation than one with none. Given how many self-hosted deployments expose Keycloak to a brokered IdP, that is a lot of fleets that need a weekend patch, and the score is not a miscalculation.

## Gemini Helium — 453 points

**453 points** · 391 comments · [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) · [HN discussion](https://news.ycombinator.com/item?id=50953587)

The new mid-tier Gemini: matches Hydrogen's top intelligence at default thinking with over 40% fewer output tokens, claims 20–30% lower estimated cost at medium thinking and up to 2x faster coding turns at xhigh. $1.50 per million input and $7.50 output, 1M context window, live today in the API, AI Studio, Antigravity, the Gemini app and Google AI Pro/Ultra in AI Mode. Vendor numbers: 52.0% on Zapier's refreshed AutomationBench, 55 on Artificial Analysis' v5.1 index at xhigh (behind only larger frontier models), 40% fewer developer cancellations or reverts in internal live coding tests.

The subtext is the same as every Google launch this quarter: cheap, fast, "good enough" models are the product, and the leaderboard crown is worth less than the token price. The thread's real contribution is a naming complaint that has become substantive — six Gemini launch stories in the last three roundups (Titanium, Agent, Decision 2, Live 1, Duplex 1, Transcribe 1), none of which a buyer can rank from the name, and comments comparing the release cadence to mid-2010s JavaScript framework churn. Two counterpoints: a benchmark operator says Helium was the best-performing Google model on its Minecraft-based long-horizon agent test, and one commenter on DeepSeek Flash 4.1 at a tenth the price says the niche for a mid-tier model may not exist.

## UK House of Lords to be scrapped in Burnham's 10-year plan — 448 points

**448 points** · 522 comments · [bbc.co.uk](https://www.bbc.co.uk/news/live/c6n4e8gd77yrt) · [HN discussion](https://news.ycombinator.com/item?id=50934614)

The Prime Minister's 10-year plan includes replacing the House of Lords with an "indirectly elected senate of nations and regions". Burnham told the BBC he wants it more "representative"; the palace had publicly sought assurances about how the Lords' "existing strengths" would be "safeguarded", which is unusual enough that the BBC's royal correspondent wrote it up. Opposition responses: the Tory deputy leader calls it a dangerous distraction, the Lib Dems half-baked, Lord Bird of Big Issue calls the current Lords corrupt, Baroness Grey-Thompson defends it as a check on the government.

The interesting thing is the timing. A hereditary-and-appointed chamber has been an embarrassment for a century, and the plan launches a constitutional fight alongside "the biggest rebalancing of power this country has ever seen" — the sort of thing that consumes a term. The HN thread barely touched the substance; 522 comments of "just abolish it" and "it will never happen", which is a fair read of the odds in the House of Lords as a programme of legislative change, since the Lords delays rather than blocks and the Parliament Acts apply after two sessions.

## IP address retention by ISPs approved in Germany — 426 points

**426 points** · 337 comments · [bundestag.de](https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328) · [HN discussion](https://news.ycombinator.com/item?id=50950000)

The Bundestag passed it today, December 18, with CDU/CSU and SPD votes against AfD, the Greens and the Left: ISPs must store the IP addresses assigned to customers — and therefore the name of the subscriber — for three months, for police and prosecutors. The draft (21/6581) has been through first reading in June, committee and hearing, then final reading. The page is a German parliamentary record; the summary is calm and the debate is not: this is the same instrument twice struck down at EU level after the 2014 annulment of the Data Retention Directive.

The thread is the useful part, because it reads the law against the case law: a commenter cites the CJEU's line that untargeted mass retention is not justified for serious crime, and calls this a candidate for annulment; another points out the same package extends traffic-data securing orders to the federal police for cases where the legal preconditions for collection aren't yet met. That's the "general suspicion retained for three months" model, and the reason it keeps losing in court is that no one can show it's necessary. The thread's fatalism is also evidence: 2009 saw mass protests over the same proposal, 2026 saw almost no coverage, which is what a commenter notes with some bitterness.

## Anthropic's Rattle Language — 422 points

**422 points** · 304 comments · [github.com](https://github.com/anthropics/rattle) · [HN discussion](https://news.ycombinator.com/item?id=50953345)

A Rust-like dependently typed language from Anthropic, with the goal stated in the README: end-to-end verification from a function's contract down to the bytes of its x86 executable, fast compilation (a target of 10x faster debug builds than Rust), and fast binaries through a verified self-hosted O3 backend claimed to be competitive with LLVM O3. It includes AnTT, a dependent type theory and proof assistant for the contracts, and a formal x86/Linux process model in Lean and AnTT. The compiler is bootstrapped from AnTT; the frontend's compilation to MIR is trusted. Also stated: research preview, not maintained, not accepting contributions, not security audited, not for deployment or untrusted code.

The thread's technical objections are specific enough to keep: what assumptions does the refinement theorem make about fairness, and the repo's "not supported" list is a pile of one-off examples rather than a premise list, so the applicability is hard to evaluate; does the 10x build target survive proof checking on real programs? One of the authors, Ben Driscoll, says they're sharing early to share ideas and hire. A commenter makes the obvious case for why it matters anyway: if agents write the proofs, formal verification goes from the least-finished part of the pipeline to the only part that could be machine-generated at scale, and the shape of the final program matters much less than its theorem.

## Lies, Damned Lies, and AI Benchmarks — 415 points

**415 points** · 162 comments · [hamel.dev](https://hamel.dev/blog/posts/benchmarks/) · [HN discussion](https://news.ycombinator.com/item?id=50948647)

Hamel Husain walks through specific, reproducible defects in the benchmarks that drive model choice. Epoch AI's audit page rates 12 of 19 reviewed public benchmarks flawed. Eugene Yan's systematic study of ~20 evals found impossible tasks, grader errors and penalties for verification work; supplying unstated requirements on Terminal-Bench 4 moved the same model from 63% to 89%; running LiveMCPBench 23 times with the same agent and judge swung scores from 58% to 77%. DeepSWE's overview says its prompts are "short, and free of large interface-definition blocks" — the first trace on the site is a 4,561-character prompt with 122 code specifications. RTEB ranks 299 configurations with Borda counting; removing one task that only 32 models ran drops Qwen3-Embedding-8B from first to 15th.

None of this is new, which is the depressing part. Grader bugs, answer-key errors and code tasks that measure prompt-reading rather than software engineering have been documented for years, and the leaderboard screenshots keep getting used in funding decks because the number is on a chart. The post's practical advice — build your own eval from your own failures, and treat public benchmarks as evidence of a capability rather than a ranking — is the right takeaway. A commenter adds the formal version: if the leaderboard publishes individual run data, you can compute signal-to-noise directly, and the SNR gap between benchmarks is the cheapest quality signal available.

## GPT‑Live‑1.2 with full-duplex video — 324 points

**324 points** · 148 comments · [openai.com](https://openai.com/index/introducing-gpt-live-1-2/) · [HN discussion](https://news.ycombinator.com/item?id=50953208)

The successor to GPT-Live-1's full-duplex audio now sees while it talks: during a voice conversation ChatGPT continuously processes speech and video frames from the camera or a shared phone screen, decides when to speak, and hands off reasoning to its frontier models. The release adds six API voices (Turkish, Mandarin, Spanish, Korean, Egyptian Arabic, Indian English) for 40 total, and claims better speaker separation in noisy rooms and more consistent accents. Evaluations: higher than or tied on 4 of 5 video benchmarks and higher on 4 of 5 voice benchmarks — all self-reported, with a dash for anything they didn't publish.

The thing to watch is not the benchmark table; it's the latency budget. Full duplex means the model is always listening, deciding and occasionally delegating, and the delegation path is the only place where an "always-on" assistant gets cheap. If the live model handles interruption and the frontier model handles thinking, the product is a triage layer, and the interesting question is what it silently drops before handing anything over. The thread's tone is a shrug plus one good question: how much of the video stream is retained, and for how long — the page doesn't say.

## Pangram Bounty Claimed — 309 points

**309 points** · 244 comments · [pangram.com](https://www.pangram.com/blog/false-positive-bounty-update-2026) · [HN discussion](https://news.ycombinator.com/item?id=50944080)

Pangram offered $2,500 for the first human-written text of 750+ words, published before 2021, that its AI detector scored 75% or higher as AI. It was claimed. The winner's first approach was a genuinely large sweep: three small classifiers including a ModernBERT model, 43 subagents, 214 million words of online fiction and 34.6 million Common Crawl pages filtered down to 9,793 texts, 4.5 million words scored locally — and zero passing false positives; the closest was 52%. The winning text came from an entirely different intuition: an AI transcription of early-2000s erotic hypnosis audio scored as AI, which led to a 2020 Google Drive folder of 1,000+ scripts, three candidates, and one hit.

The finding is really about genre, not about detectors: sparse, repetitive, second-person instructional prose from one subculture — the kind of text an LLM is trained on and also the kind it writes most easily — is where human and machine distribution overlap. The thread's sharpest objections are that the test presupposes human writing is a fixed target, when writers are now steeped in Claude output and drifting toward it; and that Pangram got more out of the exercise as marketing — a public, verifiable, hard-to-game challenge — than its own detector did. Both can be true. The one thing the post concedes is that the sweep found nothing, which is the strongest evidence the detector's false-positive rate on pre-2021 prose is low.

## My first hardware project in Shenzhen — 301 points

**301 points** · 123 comments · [livingmechanisms.com](https://livingmechanisms.com/blog/piaf-in-shenzhen/) · [HN discussion](https://news.ycombinator.com/item?id=50946561)

A developer with no CAD or PCB experience gives himself 15 days in Shenzhen to build a finished consumer product: an e-ink air quality monitor, own PCB, CNC'd aluminum case. He "vibe codes" the design with Gemini 4 Neon and Antigravity — deliberately not Claude, because he didn't want to risk his account in China — starting from Nano Banana concept images, and finishes a working prototype, including a dinner with a supplier who spoke no English.

The comments add the useful economics: JLCPCB plus LCSC for assembly and JLC3DP for printing mean you can do the same thing from a desk almost anywhere; a commenter who machines parts for a living says the one-off unit cost is high and you could have that prototype made in the US for about the same money, which is the right frame — the win is the two-week cycle, not the price. Another says this class of project — dev boards, a small concrete product, a short iteration loop — is the sweet spot for AI right now, with the caveat that FCC compliance and the boring certifications still need a person. The detail nobody disputed: an engineered aluminium enclosure with a custom PCB in fifteen days is a story about knowing when to stop the model, not about the model.

## Contabo got pwned. How bad is it? They'd like to know too — 292 points

**292 points** · 72 comments · [chalmovsky.com](https://chalmovsky.com/posts/contabo) · [HN discussion](https://news.ycombinator.com/item?id=50951711)

A customer writes up the breach notification: an unauthorized access detected on 14 November, an email on 17 November calling it a "potential security incident" and then in the next sentence saying unauthorized access was detected, and another email on 17 December telling him two of his servers "belong to a group with an elevated risk profile" and that they "cannot rule out" access to them. The writer's translation of "no evidence data was altered, copied or deleted" — we have no idea — and his arithmetic on the six-week gap, are the point of the post.

The thread corrects him on one thing: a commenter quotes the 17 November email with a timestamp, so the claim that nobody was told for 33 days is false; the notification went out on day three. What remains is the part nobody disputes: the December email says the risk is still elevated and the investigation is incomplete, and the company's own timeline asks customers to rotate credentials six weeks later. Several commenters add their own experience with Contabo's KYC — asking for ID by email, one saying the attachments were unencrypted — and another customer says he read the notice, judged it to affect only the web UI and VNC temp passwords, and ignored it. This is the ordinary shape of hosting breaches now: incident response is a sequence of emails that tell you to change your passwords and don't tell you whether it matters.

## Also new, below the sections

- **[Show HN: I'm 80 and built a wisdom playground with AI](https://wisdomtable.ai/)** · 501 points · 151 comments · [wisdomtable.ai](https://wisdomtable.ai/) — a former tailor who co-founded The Farm and the Book Publishing Company, sixty years in Suzuki Roshi's Zen lineage, built a site over a few months on an iPad by talking it through with Claude: pick up to 10 voices from 79 sages and they answer your question together, disagreeing politely. One HTML page on GitHub Pages plus a Cloudflare Worker. Comments split between "this is LLM psychosis with a nice UI" and "I asked something and it moved me"; the thread's best question is whether the site can be run locally, since he's paying for the inference himself.
- **[Evolving a Coding Font for Astigmatism](https://healeycodes.com/evolving-a-coding-font-for-astigmatism)** · 281 points · 76 comments · [healeycodes.com](https://healeycodes.com/evolving-a-coding-font-for-astigmatism) — Astigmo, 538 glyphs, bold and italic, built by modelling the author's own vertical astigmatism as a directional blur streak and evolving glyphs that survive it; emphasis on illegible pairs like `il1I` and `0Oo`. Personal font, but the method is the interesting part: a per-user distortion model rather than a generic "readability" criterion.
- **[Pixel art for an incompetent artist](https://www.jonashietala.se/blog/2026/12/14/pixel_art_for_an_incompetent_artist/)** · 271 points · 136 comments · [jonashietala.se](https://www.jonashietala.se/blog/2026/12/14/pixel_art_for_an_incompetent_artist/) — a developer who gave up on art years ago turns a Martian tycoon prototype into pixel art anyway: buildings are generated as voxel geometry and then processed — shadows, edges, colours rounded to six steps — into sprites that read as 16-bit, with procedural smoke, drone spotlights and dust storms on top. The pipeline is Claude Opus 5.5's, per the author, who says he'd never have come up with it himself; the results are patchy up close and fine at the zoom level the game runs at.
- **[Open-source ~30 MB Go alternative to OpenAI Skydive](https://github.com/web-casa/divemakeup)** · 262 points · 115 comments · [github.com](https://github.com/web-casa/divemakeup) — Dive Makeup, a visual desktop tutor/computer-use companion written in Go 1.27.5 with `CGO=0`, Apache-2.0, macOS 14+/Windows 10+/Linux Wayland and X11, default mode read-only.
- **[USB Lidar](https://github.com/RemiFM/USB-LiDAR-VL53L9)** · 233 points · 54 comments · [github.com](https://github.com/RemiFM/USB-LiDAR-VL53L9) — ST's VL53L9 direct-ToF matrix LiDAR plus a 6-axis IMU on an STM32C55xx, USB-C, KiCad 10, with a browser app showing the point cloud and depth map; aimed at micro-UAVs and SLAM work.
- **[BX3D Engine for NES](https://www.bxfoundry.com/bx3d/)** · 221 points · 41 comments · [bxfoundry.com](https://www.bxfoundry.com/bx3d/) — Benj Edwards' experimental 3D scene codec for the 8-bit NES on original hardware with no 3D acceleration; demo videos only, ROMs promised after more work.
- **[Go 1.28 Release Candidate is released](https://go.dev/doc/go1.28)** · 218 points · 93 comments · [go.dev](https://go.dev/doc/go1.28) — release notes for the RC.
- **[TikTok Fined a Record $2B in Europe over 'Addictive Design'](https://www.nytimes.com/2026/12/17/business/tiktok-europe-fine-addictive-design.html)** · 215 points · 193 comments · [nytimes.com](https://www.nytimes.com/2026/12/17/business/tiktok-europe-fine-addictive-design.html) — the Commission fined TikTok €1.91 billion ($2.04B) under the DSA on Thursday, ordered it to disable infinite scroll and default autoplay, and said 15% of minors spend four or more hours a day on the platform; TikTok "strongly disagrees" and will appeal. The primary is paywalled; the numbers are from the Commission's press release and the wires. (The NYT page would not load.)
- **[Ask HN: Anyone nervous we'll see an explosion in cyber attacks over Christmas?](https://news.ycombinator.com/item?id=50933620)** · 215 points · 269 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50933620) — the prompt is about skeleton crews and AI-scaled attacks; the answers are where the data is: agent-driven attacks with IP pools across Azure, Alibaba, Oracle, GCP and Hetzner, fail2ban still catching the pathologically probing agents; Norway's DPA going from ~70 reports a month to 700 in November (~500 of them cyber attacks); Sweden at 16 reported intrusions a day this month.
- **[Way faster lossless compression with LLMs](https://blog.voyageai.com/2026/12/15/way-faster-lossless-compression-with-llms/)** · 203 points · 105 comments · [blog.voyageai.com](https://blog.voyageai.com/2026/12/15/way-faster-lossless-compression-with-llms/) — Voyage AI's `ilogs`: Qwen3-0.6B-Base pruned from 28 to 13 layers, fine-tuned on agent logs, paired with an arithmetic coder and speculative unzipping, claiming 26x the speed of the best baseline and 1.4x better compression than paq8px -8, with integer arithmetic so archives are identical across platforms. The number excludes the 400MB model, uses a Wikipedia-heavy eval set that was probably in pretraining, and needs an H100; the commenters caught all three.
- **[Bill C-22 creates the data target Ottawa's own threat assessment warns about](https://www.michaelgeist.ca/2026/12/lawful-access-vs-cyber-security-how-bill-c-22-creates-the-data-target-the-governments-own-threat-assessment-warns-about/)** · 200 points · 1 comment · [michaelgeist.ca](https://www.michaelgeist.ca/2026/12/lawful-access-vs-cyber-security-how-bill-c-22-creates-the-data-target-the-governments-own-threat-assessment-warns-about/) — Michael Geist on the security argument against C-22: mandated retention and access creates the data aggregate that Ottawa's own threat assessment identifies as a target. Its thread was merged into the earlier C-22 discussion by the mods.

## Still on the page

83 of the 200+ stories were already in the archive. 21 moved by 20 points or more and none lost points. Every repeat is below, sorted by movement:

| Story | Last | Dec 18 |
| --- | --- | --- |
| [Internet Friends](https://xkcd.com/3338/) | 1,067 (12-17) | 3,212 (+2,145) |
| [Mistral 5 Nano and Flash](https://mistral.ai/news/mistral-5/) | 457 (12-17) | 1,634 (+1,177) |
| [Bill C-22's passage is a generational mistake](https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake) | 1,014 (12-17) | 1,614 (+600) |
| [Goodbye Electron: Native desktop and web on Rune](https://opencode.ai/changelog/v2.6.0) | 676 (12-17) | 1,010 (+334) |
| [Claude Conjectures](https://www.anthropic.com/conjectures) | 335 (12-17) | 662 (+327) |
| [Reflections on xkcd's “Internet Friends”](https://www.standingpad.org/posts/2026/12/reflections-on-xkcd-s-internet-friends/) | 297 (12-17) | 562 (+265) |
| [Own Your Phone](https://www.ownyourphone.org/) | 1,690 (12-17) | 1,941 (+251) |
| [Ask HN: Google disabled my company's billing mail out of the blue](https://news.ycombinator.com/item?id=50936177) | 528 (12-17) | 755 (+227) |
| [The end of Anna's Archive](https://annas-archive.gl/) | 3,827 (12-16) | 3,967 (+140) |
| [I don't want your Claude output](https://news.ycombinator.com/item?id=50927814) | 1,776 (12-17) | 1,882 (+106) |
| [Tell HN: Opus5.5 safeguards trigger when asking about Huawei GPU, local models](https://news.ycombinator.com/item?id=50933107) | 642 (12-17) | 746 (+104) |
| [Google suspended our whole GCP project on a suspected Gemini terms violation](https://canarics.com/blog/google-suspended-our-gcp-project) | 354 (12-17) | 451 (+97) |
| [Tell HN: Canada just passed privacy-destroying Bill C-22, companies are leaving](https://news.ycombinator.com/item?id=50927980) | 2,407 (12-17) | 2,484 (+77) |
| [Windscribe Is Leaving Canada](https://windscribe.com/blog/windscribe-is-leaving-canada/) | 836 (12-17) | 888 (+52) |
| [CVE-2026-128988: PHP shell escaping bypass legacy charsets – command injection](https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp) | 200 (12-17) | 252 (+52) |
| [Linux privilege escalation on every kernel from v4.20](https://seclists.org/oss-sec/2026/q4/1214) | 625 (12-17) | 665 (+40) |
| [Hebrew Wikipedia's Erasure of Palestinians](https://www.tandfonline.com/doi/full/10.1080/14623528.2026.2774869) | 408 (12-17) | 448 (+40) |
| [Spotify Shocked to Learn Someone Else Distributing Music Without Paying Artists](https://bloatberg.com/2026/12/17/spotify-shocked-to-learn-someone-else-distributing-music-without-paying-artists) | 241 (12-17) | 277 (+36) |
| [Condemn Alpöge and Anthropic's anti-scientific behavior](https://proofsandprompts.com/2026/12/16/condemn-alpoge-and-anthropics-anti-scientific-behavior/) | 296 (12-17) | 327 (+31) |
| [FreeBSD 15.2](https://www.freebsd.org/releases/15.2R/relnotes/) | 246 (12-17) | 273 (+27) |
| [AI undermines decades of research on effective problem solving](https://www.fast.ai/posts/2026-12-09-problem-finding/) | 605 (12-16) | 627 (+22) |
| [We call upon Congress to protect open source and open-weight A.I.](https://openintelligence.foundation/protect-open-models/) | 1,217 (12-16) | 1,236 (+19) |
| [What's using all my System Data on iOS?](https://sebastian.io/blog/tracking-ios-storage-system-data) | 292 (12-17) | 308 (+16) |
| [Opensky – Open-source alternative to OpenAI Skydive](https://github.com/saadkamal/opensky) | 588 (12-16) | 602 (+14) |
| [I figured out how to handle cell phones in my classroom](https://jaywamsted.substack.com/p/i-dont-want-to-brag-but-i-solved) | 661 (12-16) | 674 (+13) |
| [Researcher releases iOS zero-day after no response from Apple](https://github.com/lostfnm/hotd0g) | 2,506 (12-16) | 2,518 (+12) |
| [Elliptic Curve Discrete Logarithms in L[1/2] Time](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) | 290 (12-16) | 302 (+12) |
| [Ask HN: How do I stop getting dumber](https://news.ycombinator.com/item?id=50906074) | 668 (12-16) | 678 (+10) |
| [Tapping Don't Allow did not stop an app from accessing camera in iOS](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) | 565 (12-17) | 573 (+8) |
| [PgBouncer 1.26.2 fixes 10 CVEs, including login with the password 'MD5'](https://www.pgbouncer.org/changelog.html#pgbouncer-126x) | 286 (12-17) | 294 (+8) |
| [openpilot 1.0](https://blog.comma.ai/openpilot1.0/) | 1,121 (12-16) | 1,128 (+7) |
| [Google to pay $1B, let schools opt out of AI mode in FTC settlement](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/) | 617 (12-16) | 624 (+7) |
| [Go Contributions in the LLM Era](https://go.dev/blog/llm-era) | 526 (12-16) | 533 (+7) |
| [Redis confirms breach: 8.4 MB of backups from 26 customer databases taken](https://redis.io/blog/security-incident-redis-development-systems-122026/) | 419 (12-17) | 426 (+7) |
| [AI was cheap until we couldn't work without it](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/) | 402 (12-16) | 409 (+7) |
| [Rtings discovers TV firmware mentioning their name, used to cheat during testing [video]](https://www.youtube.com/watch?v=1Lka-hNXP74) | 1,021 (12-16) | 1,027 (+6) |
| [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) | 735 (12-16) | 741 (+6) |
| [Allstate has been attacked almost continuously by AI tools](https://www.allstate.com/serviceupdate) | 548 (12-16) | 554 (+6) |
| [AI attack tools are making margin calls on tech debt](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/) | 516 (12-16) | 522 (+6) |
| [Lutnick Demanded a 15% Stake in Samsung Before Last Year's U.S.-S.Korea Summit](https://www.ft.com/content/7113f4f7-7e41-493f-be6a-20a53878bc6b) | 424 (12-16) | 430 (+6) |
| [Gemini Live 1 and Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) | 356 (12-17) | 362 (+6) |
| [Ask HN: How do you deal with AI anxiety?](https://news.ycombinator.com/item?id=50890747) | 682 (12-16) | 687 (+5) |
| [Micron and Apple expand partnership with American-made memory](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) | 516 (12-16) | 521 (+5) |
| [Upcoming Critical PHP Security Release](https://www.php.net/archive/2026.php) | 369 (12-17) | 374 (+5) |
| [North Korea behind 83% of global crypto theft in 2026, report says](https://www.upi.com/Top_News/World-News/2026/12/16/North-Korea-crypto-theft-2026-83-percent-hacking-Binance/8841797409775/) | 336 (12-16) | 341 (+5) |
| [Decoupling the Unix Dynamic Linker from the C Library](https://arxiv.org/abs/2612.23815) | 240 (12-17) | 245 (+5) |
| [New DeepSeek Flash beats Sonnet 5.5 and GPT-6 Astra on our coding benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark) | 233 (12-17) | 238 (+5) |
| [Volumetric clouds in WebGL 2, rendered in real time in the browser](https://cloud-lab-lovis.vercel.app) | 484 (12-16) | 488 (+4) |
| [Ask HN: Are you using your co-workers vibecoded tools?](https://news.ycombinator.com/item?id=50908326) | 424 (12-16) | 428 (+4) |
| [Ubiquiti Introduces UniFi Remote and Hardware KVM](https://blog.ui.com/article/introducing-unifi-remote) | 302 (12-16) | 306 (+4) |
| [Xorg-Server 26.1.0](https://lists.x.org/archives/xorg-announce/2026-December/003775.html) | 202 (12-17) | 206 (+4) |
| [Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) | 613 (12-16) | 616 (+3) |
| [Principles of Loop Engineering](https://jonathannen.com/principles-of-loop-engineering/) | 585 (12-16) | 588 (+3) |
| [Algorithmic wage experiments destabilize nursing](https://ainowinstitute.org/publications/research/same-gig-different-pay) | 230 (12-16) | 233 (+3) |
| [$799-a-month water heater uses two RTX 4090s to heat your shower and run AI](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html) | 218 (12-17) | 221 (+3) |
| [Skydive](https://openai.com/index/meet-skydive/) | 1,697 (12-16) | 1,699 (+2) |
| [GPT-6.3 Astra is a beast at video creation and 3D modeling](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) | 948 (12-16) | 950 (+2) |
| [Technical Review at Oxide](https://rfd.shared.oxide.computer/rfd/0801) | 513 (12-16) | 515 (+2) |
| [MacBooks can feel what you type: read keystrokes from the built-in motion sensor](https://github.com/ds-kimi/keytremor) | 471 (12-16) | 473 (+2) |
| [ZRuby: A Ruby Implementation in Zig](https://github.com/tenderlove/zruby) | 300 (12-16) | 302 (+2) |
| [The Anthropic and OpenAI SDKs blew up my Go binary size by 75 MB](https://jo3-l.dev/posts/chonky-sdk/) | 249 (12-16) | 251 (+2) |
| [Muse Ember 1.1](https://dev.meta.ai/models/muse-ember) | 224 (12-17) | 226 (+2) |
| [Show HN: AMDA – Run CUDA Binaries on AMD GPUs Without ROCm (10 MB, Pure Rust)](https://github.com/cleett/amda) | 200 (12-17) | 202 (+2) |
| [Permission received from Arm to keep running this site](https://arm.jonpalmisc.com/?date=20261214) | 952 (12-16) | 953 (+1) |
| [Gemini Agent](https://gemini.google/overview/agent/) | 634 (12-16) | 635 (+1) |
| [Tell Congress: No ID Checks for Open Models](https://osaidefense.org/campaigns/stop-the-trace-act/) | 563 (12-16) | 564 (+1) |
| [Wait till AI turns its attention to papers in the humanities and social sciences](https://twitter.com/paulg/status/2132515722815316160) | 337 (12-16) | 338 (+1) |
| [US cybersecurity firm Kryptos Logic provided code which powered Predator spyware](https://www.lighthousereports.com/investigation/hidden-exploits/) | 301 (12-16) | 302 (+1) |
| [Ask HN: Is Hacker News getting slower?](https://news.ycombinator.com/item?id=50910683) | 286 (12-16) | 287 (+1) |
| [NIH director says "Havana syndrome" research was manipulated, unethical](https://arstechnica.com/health/2026/12/nih-director-says-havana-syndrome-research-was-manipulated-unethical/) | 267 (12-16) | 268 (+1) |
| [Spanish court has ordered Proton to comply with LaLiga's request and block sites](https://twitter.com/ProtonVPN/status/2132843995231666445) | 222 (12-16) | 223 (+1) |
| [Hospital closures cut patient mortality by shifting patients to better hospitals](https://www.aeaweb.org/articles?id=10.1257/aer.20231366) | 220 (12-16) | 221 (+1) |
| [The tech industry is discarding fifty years of software engineering wisdom](https://slissner.com/posts/has-the-tech-industry-just-gone-mad/) | 212 (12-16) | 213 (+1) |
| [No home](https://ethanmarcotte.com/wrote/no-home/) | 553 (12-16) | 553 (+0) |
| [I got hacked and now treat local security with more care](https://mrlokans.work/posts/towards-a-more-secure-local-environment/) | 433 (12-16) | 433 (+0) |
| [I cut GTA Online loading times by 70% (2021)](https://nee.lv/2021/02/28/How-I-cut-GTA-Online-loading-times-by-70/) | 417 (12-16) | 417 (+0) |
| [Privacy and Security Notice: Health100 Personal Health Records Privacy Policy](https://www.health100.com/phr_privacy_policy) | 410 (12-16) | 410 (+0) |
| [Service Degradation on Microsoft 365](https://status.cloud.microsoft/#2026-12-14) | 322 (12-16) | 322 (+0) |
| [Unauthorized access to the information system of France's Ministry of Finance](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/) | 311 (12-16) | 311 (+0) |
| [Simulating iOS and Android](https://peachsim.com/why) | 260 (12-16) | 260 (+0) |
| [GPUI Kit 1.0](https://github.com/longbridge/gpui-kit/releases/tag/v1.0.0) | 254 (12-16) | 254 (+0) |
| [Show HN: Grad – open-source post-training stack for developers](https://github.com/gradiated/grad) | 231 (12-16) | 231 (+0) |
| [Kill Your Darlings: Your Network Edge Needs to Go](https://taggart-tech.com/edge/) | 218 (12-16) | 218 (+0) |

## Throughline

Three stories are the same story. Anna's Archive went down and the response is turning into an argument about who gets to copy books and who pays for it — Swartz in 2011, Meta's 81TB torrent, Anthropic's $1.5B settlement and $1.5T valuation, the 89.7% reconstruction of the FBI's shreds, a judge's earlier fair-use finding on the same books. The enforcement is applied to the people without balance sheets, and today's front page was less interested in whether the site should have been taken down than in the fact that the answer to "who abuses copyrighted text at scale" depends entirely on the defendant's market cap.

The second cluster is the slow-motion erosion of the assumption that a public web exists. Google puts a sign-in wall on page four of the results and frames it as human verification; Gmail walks back one of two features after customers migrate, and keeps the other cut coming in January; Keycloak's 9.6 says one brokered login is a path to realm admin; Contabo lets you know six weeks after the intrusion that it still cannot rule anything out; the "Everything Is Shit Now" wall is now 479 entries deep with a counter for days since the last price rise. Each individual item is defensible. The aggregate is a web that asks who you are before it will answer, and charges more for it each year. The counterweight in the same feed is Magnolia: free, post-quantum, ACME, from a maintainer collective with no pricing page — the open infrastructure is still being given away, it just isn't where the money is.

And the third is the one that makes the other two uncomfortable: the tools are getting good enough to rebuild what institutions failed to protect — 17,637 shreds reassembled to 89.7% against the FBI's 22% — while the language for talking about that work comes with a 400MB model you don't count, a 13kB post-quantum certificate, or a verified compiler Anthropic will not maintain. The capability is real; the accounting is not. That is the shape of 2026's front page: what used to be a standards argument is now an evidence problem, and the front page has more evidence than it has institutions willing to use it.
