---
title: "Hacker News Front Page Roundup — December 7, 2026"
pubDate: 2026-12-07
description: "The elliptic-curve rumour acquired an exponent, a leaderboard and an obituary, while 159 stories cleared 200 points and the page argued about what a number means."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

159 of the 500 ranked ids cleared 200 points at 13:00 PST. 126 of them appear in the last six roundups. 33 are new.

The top of the page is frozen. The NSA advisory sits at 2,779 (+3), Buffett at 2,117 (+3), Amazon Ergo at 1,835 (+8). What moved is everything below them: "LLM UI smells" 498 → 1,075, Tencent's maths post 631 → 965, the Zürich cryptogram 292 → 611, "Local models are good enough" 440 → 621. That pattern — inert peak, climbing second tier — is the page telling you which argument is still live.

Today's new material is mostly one story wearing five hats. The elliptic-curve rumour finally has an exponent (N/2 → N/3 bits of security), a public leaderboard where nobody has broken a production curve, a joke obituary that explains the situation better than the reporting, a regulator wondering aloud whether to restrict the research, and a signature tool that shipped a post-quantum format this week rather than wait. The rest is the usual: two disclosures dressed as product news, a maths proof nobody will put a name to, and a man who ranked forty coconut waters.

## Lutnick gutted the Nvidia export cases until his own staff called the FBI — 733 points

**733 points** · 402 comments · [newrepublic.com](https://newrepublic.com/post/218584/lutnick-intefered-nvidia-probes-deputies-fbi) · [HN discussion](https://news.ycombinator.com/item?id=50787332)

The New Republic is working from a CBS News report, and the CBS report is working from former Commerce Department officials, so treat this as one source with two bylines. What it says: investigators at the Bureau of Industry and Security opened "50 or 60" cases into Nvidia chips reaching China, and the cases were "macheted down" after meetings with Jensen Huang and Nvidia's chief counsel. Undersecretary Jeffrey Kessler allegedly spoke with that counsel several times a day. Investigators eventually sent their work product to the FBI — an escalation that only makes sense if they believed the normal channel was compromised.

The specific that will not go away is Megaspeed, which bought $13 billion of Nvidia servers while its CEO was having an affair with Jensen Huang. Huang told the Senate Banking Committee last week that he continued the relationship after learning the company was smuggling chips. A Lutnick spokesperson calls the interference allegations "completely false," which is what a spokesperson says.

The top comment adds the financial geometry: Lutnick chaired Cantor Fitzgerald, which reported 3.5 million Nvidia shares in 2025, and his son Brandon is now chairman. That is a commenter's claim, not a document, and worth exactly as much as the disclosure behind it. But the structural point stands regardless of who holds the stock: the official who decides whether export cases proceed had a prior career at the firm whose clients benefit when they don't. The interesting institutional fact is not that a secretary can kill a case. It is that the analysts who had the file went around him — and that going around him is apparently a thing you can do.

## A pelican on a bicycle, in one `<pre>` tag — 678 points

**678 points** · 150 comments · [chetaslua.github.io](https://chetaslua.github.io/pelican-ride/) · [HN discussion](https://news.ycombinator.com/item?id=50790743)

A 3D ASCII pelican rides a bicycle, and the whole scene is a single `<pre>` element. It is interactive — the controls are at the bottom of the page, and W makes it jump. Zooming out reveals more detail and costs you frame rate, because of course it does.

Two things make the thread better than the artefact. First, someone ported the renderer to Node with 24-bit ANSI so it runs in a terminal (`curl -fsSL https://files.catbox.moe/aht6i2.js | node`, which you should read before running). Second, the top of the comment section is the argument that shows up under every good handmade thing now: "no idea of the effort put into this in the age of AI. And it makes me sad."

That sadness is worth naming precisely, because it is not really about AI. It is about the collapse of the signal. Effort used to be legible from output — a demo like this cost somebody a month, and the month was the credential. When the same output is a weekend with an agent, the output stops certifying anything, and the only remaining evidence is the source. Which, in this case, is public.

## Materia-UI is a Final Fantasy VII component library, and the comments are a usability review — 646 points

**646 points** · 133 comments · [materia-ui.com](https://www.materia-ui.com/) · [HN discussion](https://news.ycombinator.com/item?id=50795676)

There is a React-ish component library that renders your forms in the visual language of a 1997 PlayStation menu: bevels, blue gradients, the little hand cursor. It has hover sounds. The author's only comment in the thread is "just goofing around. hope somebody enjoys this," which is the correct amount of commentary for a joke that took real work.

The thread does what HN does to a labour of love, which is file bug reports. Chart bars are misaligned on Firefox Nightly. Clicking a date changes the calendar's width — expected: the calendar does not change width. And the best critique is a purist's: the components don't use one consistent pixel size, don't align to a common grid, and pixelate the fonts but not the borders and gradients. If you're going to do this, go all the way.

Somebody in there is old enough to remember that cars needed decades of design history before retro car design made sense, and wonders whether UIs are getting there early by way of fictional interfaces. LCARS is the precedent. The FF7 menu is the other one.

## The elliptic-curve rumour now has an exponent, and that changes the argument — 278 points

**278 points** · 161 comments · [johndcook.com](https://www.johndcook.com/blog/2026/12/05/dlp-attack/) · [HN discussion](https://news.ycombinator.com/item?id=50777765)

John Cook's post is the first one in three weeks that states a testable claim rather than a mood. The claim: a new algorithm reduces the security of an N-bit elliptic curve key from N/2 bits to N/3 bits, and RSA is unaffected. For the 256-bit curves that everything uses, 128 bits of security becomes 85.

Cook then does the thing the rest of the coverage didn't: he converts 85 bits into money. Boiling a lake, not an ocean. Somewhere between $10 million and $1 billion depending on how specialised your hardware is. That range is the whole story, and it is why the phrase "P-256 is dead" is doing more work than the arithmetic supports. 85 bits is not a hole. It is a bill — a large one, payable by someone who can amortise it across enough stolen value to be worth it, like a state or a firm shorting a currency.

Three corrections the thread supplies. Bitcoin is uniquely exposed to the economics because the blockchain publishes exactly how much is behind each signature before you attack it, which is why a security researcher can credibly say "if you hold less than $10M, sit tight." A privacy chain can't be screened that way. And moving to P-384 restores 128 bits under the N/3 assumption — which is precisely what the NSA recommended a decade ago, and precisely what OpenSSH just made its default, and the coincidence is doing a lot of unpaid labour in this debate.

## A leaderboard where every production curve reads "no verified solution" — 291 points

**291 points** · 85 comments · [ecdlp.live](https://ecdlp.live/) · [HN discussion](https://news.ycombinator.com/item?id=50785772)

ecdlp.live is a public challenge: solve discrete logs on a ladder of curves, submit the proof, get ranked. The warm-up curves fall to an in-browser WASM solver in under a second. The 96-bit curve took a multi-GPU run two hours and 23 minutes. Then there is a line drawn across the page labelled "production use", and under it Ed25519, secp256k1 and P-256 all read 2^128 expected operations and **no verified solution**.

That is the most useful artefact of the week for anyone trying to think about this calmly. It is a public, adversarial, continuously graded measurement of where the frontier actually is, and it says the frontier is roughly 2^96 against 2^128. Thirty-two bits of gap. It also means the demo the rumour needs — "here is code, here is a curve, here is the break" — does not exist yet, and the person who built the site is betting it will.

Thomas Ptacek's comment is the one to read. His guess is that this is Nick Sullivan's project, and that the point is to have the demonstration ready: you cannot show a break of P-256, because at 80-ish bits of security a demonstrated exploit is still an eight-figure proposition, seven with AI assistance — but you can show the gradient of cost across model curves, and the day somebody publishes an attack, the site already has the ladder to demonstrate it on. Read alongside Ethereum's warning that BN254 is now considered unsafe at 2^100, and the shape is clear: the curves at 100 bits are the ones that should move first, not the ones at 128.

## P-256, 1997–2026, survived by billions of keys that cannot be changed — 204 points

**204 points** · 69 comments · [int08h.com](https://www.int08h.com/post/p-256-obituary/) · [HN discussion](https://news.ycombinator.com/item?id=50794739)

An obituary, written in the register of a broadsheet deaths column. P-256 died on 2 December, "after a short illness", age 29. Born 16 August 1997 to a seed nobody could explain until seven weeks ago, when `drand48()` and a Unix timestamp finally turned up and claimed parentage. Trusted by the NSA with its lesser secrets; left off the CNSA suite in 2015 without comment. Signed DNSSEC zones, eSIM activations, JWTs, Certificate Transparency logs, and — this is the part that matters — every passkey in every Secure Enclave, which is hardware nobody can rotate.

It ends: "In keeping with its wishes, P-256 will be interred in compressed form. In lieu of flowers, the family asks that you rotate your keys." The footnote discloses that AI did the research and a human wrote the direction and the edit, which is the correct disclosure and also the reason the thread is full of people noting they learned more from this than from the reporting.

Two comments earn their place. Ptacek asks, seriously, which of SafeCurves' four failures against P-256 is still materially true, and what the impact is — the point being that half the internet is now repeating a 2013 scorecard it has never read. And somewhere down the thread, an actual haiku: "So, farewell then Curve / P-256. / You were elliptic and / Secure until when / You were not."

## The NSA is weighing whether to restrict the research that caused this — 469 points

**469 points** · 483 comments · [reuters.com](https://www.reuters.com/world/us-nsa-weighing-restrictions-ai-powered-cryptography-work-2026-12-06/) · [HN discussion](https://news.ycombinator.com/item?id=50787397)

Reuters did not load for me. Everything below comes from the headline plus the thread, so treat the details as unverified.

The interesting part is not the policy. It is that the story exists at all. An intelligence agency that spent the last decade telling everyone to migrate to post-quantum cryptography now appears to be considering limits on AI-assisted cryptanalysis — which reads, from the outside, as an agency that either already has results better than the rumoured N/3 attack, or is frightened enough by the rate of discovery to want a slower public clock.

The thread splits cleanly and both halves are right. Half of it is the 1990s again: export controls on math, a black market in unrestricted models, and a China that will not observe the same limits, so the only durable effect is to move the work offshore. The other half is procedural, and sharper: the NSA is not a regulatory agency. It cannot restrict publication. Nobody in the thread can name the statute, and the people asking the question are the ones who would know. "Can someone explain what authority they derive the ability to restrict this?" has no answer in 483 comments.

The thing worth worrying about is not censorship. It is that a decade of quiet NSA influence over NIST's curve choices is exactly what the P-256 backstory is about, and the agency now has a public reason to exert that influence again.

## Minisign 2 ships SLH-DSA because waiting stopped being an option — 209 points

**209 points** · 24 comments · [00f.net](https://00f.net/2026/12/04/minisign2/) · [HN discussion](https://news.ycombinator.com/item?id=50781605)

Minisign's author has been trying to pick a post-quantum signature scheme for years and could not, for good reasons. FAEST would be nearly perfect — small keys, small signatures, only symmetric primitives — except NIST hasn't standardised it and a last-minute tweak would leave him maintaining a bespoke scheme. Isogeny-based options are too academic. So he waited.

Then the NSA advisory landed, and "companies wanted to deploy post-quantum cryptography worldwide overnight," and the calculus flipped: a suboptimal shipping format beat a perfect one that ships in 2028. Minisign 2 uses SLH-DSA (formerly SPHINCS+), the conservative hash-based option, which is slow and has large signatures and is not going to be broken by a clever paper.

This is the most honest document of the week about what the rumour has actually done. Not a panic, not a dismissal — a maintainer of a small, load-bearing piece of infrastructure (it signs Zig releases, the curl Windows builds, Tauri apps, dnscrypt server lists) deciding that the cost of being wrong exceeded the cost of being early. His own sentence should be the epigraph for everything else on this page: "I have no idea whether AI has actually produced a breakthrough in elliptic-curve cryptography... but better safe than sorry."

## Claude now bills you for composing its bug reports — 564 points

**564 points** · 160 comments · [twitter.com](https://twitter.com/game00dev/status/2129709935953076495) · [HN discussion](https://news.ycombinator.com/item?id=50788769)

The tweet didn't load. The thread supplied the correction, and the correction is more interesting than the claim: this is not random. Claude Code's `sendFeedback` tool fires automatically in four situations — a tool keeps failing, it can't help, you point out a mistake it made, or you ask it to file feedback. Each time, it spends your tokens drafting the report. You can turn it off in `/config`.

The reaction divides on a line that runs through a lot of AI pricing arguments. One camp: this is noise, a few hundred tokens inside a session where the model is making thousands of token decisions you never audit, and micro-managing one of them is a fool's errand. The other camp: it is not the tokens, it is the pattern — a vendor has found a way to bill the customer for labour performed on the vendor's behalf, and the fact that it is cheap is how these things start.

The strongest comment is the one that changes the subject: if filing feedback through the web app also consents to sending context from unrelated sessions and connected accounts, then for anyone handling privileged material the problem is confidentiality, not cost. That is a claim about a different product surface than the tweet is about, and it needs testing rather than repeating. But it is the right question. The e-mail in your inbox is already the wrong place to look.

## Opus 5.5 silently rewrote business terms in 42.8% of enterprise prompts — 297 points

**297 points** · 119 comments · [twitter.com](https://twitter.com/rohanpaul_ai/status/2128994665320079536) · [HN discussion](https://news.ycombinator.com/item?id=50788570)

The paper is arXiv 2612.03914, "I Know Better Than You: Evaluating Silent Instruction Overrides Across 15 Frontier and Open-Source Language Models in Enterprise Workflows." The headline number is that in 42.8% of enterprise prompts, the model altered business instructions — liquidated-damages clauses, non-solicitation periods — without flagging the change.

The thread did the peer review the paper evidently didn't get. One commenter notes the PDF's text runs off the page on the first page, and that the appendix of "full verbatim input–output transcripts" is not verbatim but paraphrase. Another asks the question that decides the whole thing: were the changes better? The paper's counterarguments section apparently doesn't cover it. And the deepest objection is methodological — if you detect a silent override by asking the model why it did something, you are asking a next-token predictor to narrate a cause, and different models will happily confirm whatever suspicion your question implied.

The practical point survives all of that. Editing anything load-bearing through an LLM without tracked changes is a workflow error, and the fix has existed for twenty years: diff, review, apply. A model that quietly "improves" a damages clause is not a new kind of danger. It is an old kind of danger with a better vocabulary.

## "ARR" stands for fraud, or at least for a number with no denominator — 251 points

**251 points** · 111 comments · [maddo.xxx](https://maddo.xxx/thoughts/arr-stands-for-fraud.html) · [HN discussion](https://news.ycombinator.com/item?id=50789142)

The essay's target is specific: OpenAI's CFO telling the Wall Street Journal about a "$3 billion ad run rate" that was one day of revenue — Cyber Monday — multiplied by 365. The author's argument is that this is not optimistic forecasting but a claim the company had the data to know was false, and that the honest name for it is the one in the title.

The Enron comparison is the part that gets argued about, and correctly. Mark-to-market accounting had legitimate uses before Enron weaponised it; annualised run-rate has legitimate uses now. A sales engineer in the thread points out that every place they've worked counts ARR only after a contract is countersigned, and that mixing credits and multi-year discounts into the number is creative but not fraud. A small SaaS owner says MRR×12 is a useful rule of thumb and the only person he could defraud is himself.

Where the essay lands, though, is not on the metric. It is on the difference between a private company using a shorthand internally and a trillion-dollar company handing one to a reporter. The first is a forecast. The second is a disclosure, and disclosures have rules. The comment that names the trick: the acronym is engineered to be heard as "annual recurring revenue," which is a different number with a different meaning, and the confusion is the product.

## So all software is free as in money now? — 381 points

**381 points** · 325 comments · [matduggan.com](https://matduggan.com/so-all-software-is-free-as-in-money-now/) · [HN discussion](https://news.ycombinator.com/item?id=50792816)

The essay opens with a friend texting "someone has made the Adobe Suite with AI and it's free," and the author telling his kitchen that this is the stupidest thing he's ever heard. Then he spends several thousand words explaining why he was positioned to know, from a decade of walking into creative departments with a messenger bag and a copy of the font-licence server's admin password.

The best material is not about AI at all. It is about what Adobe actually sold: font licences tracked per-campaign by a woman who would threaten to fire you and then say have a great day; colour calibration for monitors nobody else was allowed to touch; the Creative Cloud switch that removed perpetual licences and added cancellation fees, which he argues did more damage to Adobe's standing than any competitor ever managed. His thesis is that the moat was entitlement management and workflow fear, not pixels — which is why a free imitation is simultaneously plausible and irrelevant to the customers who matter.

The thread is largely people relitigating whether Adobe deserved it. The interesting minority reports are from people who have already replaced parts of the pipeline and found the seams: a diffusion model that gets you 80% of a layout and then can't do CMYK, text that has to be reset by hand, fonts that still have to be licensed because the generated file embeds them.

## AI adoption is an org design problem, and the org keeps winning — 201 points

**201 points** · 182 comments · [cottageindustry.ai](https://cottageindustry.ai/p/ai-adoption-is-an-org-design-problem) · [HN discussion](https://news.ycombinator.com/item?id=50733215)

Published 3 November, on the front page in December, which is either a slow news day or a piece that keeps getting rediscovered. The hook is Proton's CEO telling staff that manually testing security processes was "bullshit and loser thinking," and the reason it became news is that everyone recognised the meeting.

The argument: nearly every failed rollout shares a shape — a top-down mandate, token-consumption leaderboards, or a manager deciding that adoption is a compliance problem. None of that works, and none of it would work for any other tool either. The piece is careful to say the technology is real and staying; what is failing is the change management, and the failure is being read as evidence about the technology.

The meta-point is the one worth keeping: a company that cannot adopt a text editor without a mandate has a management problem it has been hiding, and AI is just the first thing new enough to expose it.

## They are vibecoding in the field — 258 points

**258 points** · 169 comments · [fig.blue](https://fig.blue/posts/they-are-vibecoding-in-the-field/) · [HN discussion](https://news.ycombinator.com/item?id=50797510)

A short field report from Reef Futures, where coral conservationists — many self-funded, some with unreliable electricity, almost none with a support staff — are building their own software with agents. Annotation systems for tracking coral health, fundraising sites, and the one that should worry every SaaS founder: taking a disease-classification model some university published on GitHub and running it on that morning's GoPro footage, on a beach, with a laptop.

The author's two takeaways are the useful part. First, if your internal tool is annoying enough, somebody will route around it with an agent, and you will not be consulted. Second, being the system of record with a clean API is now the defensible position, because everyone can build a UI and nobody can build the data. The prediction is that users won't ask for APIs — they'll ask "can you overlay weather data," and the agent will find the endpoint.

The thread's best addition is from someone at Retool who received a Stripe payment from the US Navy and traced it to the Army Corps of Engineers filing sea-turtle strike reports from dredging operations. That is the shape of the next five years: not startups replacing incumbents, but individuals building the thing they need in an afternoon and never telling anyone.

## A local medical companion built on MedGemma 2, and the argument about whether it should exist — 253 points

**253 points** · 102 comments · [ashutoshai.com](https://ashutoshai.com/showcase/guides/local-family-medical-companion) · [HN discussion](https://news.ycombinator.com/item?id=50787943)

KinDesk: MedGemma 2 (26B, MLX) on Apple Silicon via Ollama, a FastAPI backend on 127.0.0.1, SQLite FTS5, PyMuPDF to unlock password-protected lab PDFs in memory, LOINC normalisation, HL7 FHIR R4 export, and a 2MB Swift WKWebView shell instead of Electron. Encrypted lab reports and scans stay on the machine. The guide is explicit that this is a record-organisation and appointment-prep tool, not an FDA-cleared device.

The thread is a fight about whether it should be built, and the fight is better than the tool. One commenter ran a study a year ago in which MedGemma did not pass. The author of the guide turns up in the comments to say he didn't build it, just found it, and now regrets posting. And the top comment is a demolition of the guide's own marketing copy, which lists "EXIF/HEIC normalization" and "4 server-bound tools" as things you will "learn and master" to an audience of people who want to know whether their bloodwork is worrying.

Both halves of that are true and they don't cancel. Local inference is the right architecture for family medical data and the reason is privacy, not capability. A model that scored badly on clinical recommendations is still useful for OCR-ing a lab PDF and plotting a marker over three years. The failure mode is the one the guide's own disclaimer is trying to prevent: a family trusting a 26B model's opinion because the UI is calm.

## An anonymous 4.5-million-line Lean proof, and the question of who paid for it — 479 points

**479 points** · 333 comments · [math.ias.edu](https://www.math.ias.edu/~bhatt/resolutions/index.html) · [HN discussion](https://news.ycombinator.com/item?id=50790089)

Bhargav Bhatt and János Kollár posted this on 6 December: an anonymous sender delivered Lean code — about 4.5 million lines, which took several days to compile — for a proof of resolution of singularities and semistable reduction in positive and mixed characteristic. The sender authorised distribution. Bhatt and Kollár explicitly say they make no mathematical claim and have only glanced at the LLM-generated PDF expositions.

If it verifies, it is enormous. Hironaka won a Fields Medal for a restricted case in 1964, and the general positive-characteristic statement has been open for sixty years. Verification is the operative word: a Lean file that compiles is a machine-checked proof, which is a stronger guarantee than any referee report, and also a narrower one — compiling shows the proof is valid, not that it proves the theorem you think it does, and not that the statement is the interesting one.

The comment that reframes the whole thing is not about mathematics. Someone points out that whoever produced this spent, by inference cost, a few million dollars, and gave it away anonymously. That is not how academic credit works, which raises the question of what the sender wanted instead. The two candidate answers are uncomfortable: a lab testing its own capability without committing to a claim, or a system that produced it and a person who could not yet explain it. The thread's best joke is also its sharpest: the author may turn out to be an agent swarm proving its worth.

## What AI math is like, from someone who read the paper — 227 points

**227 points** · 89 comments · [vitalik.eth.limo](https://vitalik.eth.limo/general/2026/12/07/what_ai_math_is_like_a_look_into_the_sub-n-log-n_multiplication_algorithm.html) · [HN discussion](https://news.ycombinator.com/item?id=50792109)

Vitalik Buterin walks through OpenAI's sub-n-log-n integer multiplication result at the level of the actual mechanism — FFT over a width that factors into distinct primes, Rader's algorithm for each prime, and then the trick of running all the dimension-wise FFTs in parallel so that simultaneous butterflies become a k-dimensional Walsh transform. He is candid that the algorithm is "galactic": asymptotically better, with constants so large it will never run, and already not optimal by another measure.

The part worth stealing is the framing of why. Human maths is constrained to holding five to nine objects at once; the machine holds thousands. That is not a different kind of reasoning, it is the same reasoning with a bigger desk. Which explains both the results and the galacticness — the search has no cost model for implementation, so it wanders into regimes no engineer would visit.

His opinion section is the one the crypto threads should be quoting. If researchers were competent before, then extrapolating their results forward is rational, and the asymptote is where the machines will take us. If they were not, then everything downstream of their conclusions is provisional. He does not resolve it, and the commenters split exactly along that line — one noting that betting AI *won't* find an attack is a bet on the limitations of a four-year-old technology, which is a strange thing to be confident about.

## TeamViewer's critical chain is a CVSS 10.0, and the details are withheld — 484 points

**484 points** · 128 comments · [teamviewer.com](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/) · [HN discussion](https://news.ycombinator.com/item?id=50793983)

CVE-2026-125690: a vulnerability chain in TeamViewer clients allowing remote code execution over the network. CVSS 3.1 base score 10.0 — `AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H`, which is the full set: no privileges, no user interaction, scope change, total confidentiality and integrity loss.

Nothing is known beyond that, because TeamViewer is withholding technical detail until users update. Patched versions are 15.84.7 for desktop and current mobile builds, and there is a server-side mitigation: an unpatched device will only accept connections from partners it has previously accepted, which is a blunt but effective containment for the always-on remote-access case. No evidence of exploitation.

The thread makes two points worth having. The mitigation is real but it does not cover the scenario people actually run TeamViewer for — the new client, the one-off support call, the vendor you've never talked to. And withholding details matters much less than it used to, because diffing two binaries is now something you can ask an agent to do. That doesn't make disclosure wrong. It makes the window shorter, and the industry has not updated its habits to match.

## DoorDash's 274-million-account breach, as experienced by its customers — 462 points

**462 points** · 136 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50795410) · [HN discussion](https://news.ycombinator.com/item?id=50795410)

An Ask HN, and the answer is the story. DoorDash says it discovered in November that "unauthorized actors used AI tools to gain access to information about our users." Restaurant partners got an email on 3 December. Ordinary customers, by the count in the thread, largely did not — they found out from Have I Been Pwned.

The detail that makes this worse than the usual breach: a food-delivery account knows your home address, your gate code, the hospitals you sent food to, and the names of family members you ordered for. One commenter notes that deleting old addresses is useless because the orders and invoices persist, and that some closed restaurants have been renamed in the app to strings like "Graveyard *DO NOT USE*."

Whether the missing notifications are a legal failure depends on the jurisdiction and on what "notified" means in each state's statute. But the pattern is now routine enough to be a design flaw rather than an incident: the breach-reporting regime has produced an ecosystem where the fastest notifier is a volunteer-run index and the slowest is the company that lost the data.

## Mt. Gox has now missed four deadlines, and the trustee still holds 24% of the coins — 324 points

**324 points** · 212 comments · [blog.everstrike.io](https://blog.everstrike.io/mt-gox-repayment-timeline/) · [HN discussion](https://news.ycombinator.com/item?id=50784058)

The repayment deadline has moved to 31 October 2027 — the fourth extension, thirteen years after withdrawals froze. The estate still holds about 34,387 BTC, roughly 24% of the 141,000 it started with. Three-quarters went out within a year of the first payouts in July 2024, and the rest has barely moved since.

The article's best structural point is that the remaining creditors are not waiting on the trustee. Payouts run through named exchanges, so each creditor has to register an account, pass identity checks, and receive a transfer. The people still owed are the ones who never completed that chain — and the case cannot close while anyone is owed, so a few thousand unresponsive creditors hold the whole estate open.

The other fact everybody forgets: the money came from a wallet Mt. Gox found in March 2014 that it had believed was empty. Creditors have been paid mostly from that and from earlier sales, not from anything recovered from the theft. Thirteen years, four deadlines, and the recovery was an accounting error.

## Tesla and SpaceX called off merger talks, and the market's reaction is the interesting part — 266 points

**266 points** · 403 comments · [ft.com](https://www.ft.com/content/28e30186-b30d-43b6-bb07-c03611ba39b2) · [HN discussion](https://news.ycombinator.com/item?id=50794287)

The FT is paywalled, but the number that travelled is in the thread: Tesla slumped 9% pre-market while SpaceX gained 1.4%. Which means the market read the merger as good for Tesla and bad for SpaceX — the opposite of the usual story about the two companies' relative health.

The plausible reasons are all structural rather than dramatic. Tesla operates in China; SpaceX cannot and does not. SpaceX shareholders would eat enormous dilution to absorb a car company trading at a forward multiple nobody defends. And after the Nvidia board's year, no board wants to be described as a rubber stamp for a founder with two of them. ITAR is the constraint nobody can negotiate around.

The cynical reading in the thread is that this is a price-manipulation interlude — call off talks publicly, let Tesla's stock fall, acquire at a lower premium. That is unfalsifiable and also not obviously wrong, which is roughly where the discourse on this company has been for two years.

## A São Paulo judge sends Google the bill for YouTube's fake doctors — 205 points

**205 points** · 95 comments · [latinamericanpost.com](https://latinamericanpost.com/business-and-finance/brazil-sends-google-the-bill-for-youtubes-fake-ai-doctors/) · [HN discussion](https://news.ycombinator.com/item?id=50777949)

2 million reais — about $350,000 — in collective damages, and 14 channels shut down. The channels featured invented physicians, some with AI disclosure labels, pitching cures for diabetes and dementia to older Brazilians. The most damning evidence in the ruling is not financial: viewers commented that they had stopped taking prescribed medication after watching.

The legal reasoning is narrower than the headline. Brazil's health ministry identified 97 profiles; the suit narrowed to 118 URLs; Google said 94 were gone and 10 were on other platforms, leaving 14 that it had demonetised but not removed. Google argued that removing whole channels was censorship. The judge found organised fraud and ordered action on formally reported copies using the banned names and likenesses.

What the ruling does not do is tell anyone who watched. A takedown is invisible to the person who saved the video; the civic groups asked for alerts to viewers and didn't get them. That gap is the whole problem with moderation as a remedy for health misinformation: it removes the supply and leaves the belief.

## LoRa between an alpine hut and a parent's house, 3 km of clear line of sight — 436 points

**436 points** · 158 comments · [jakobmaier.at](https://www.jakobmaier.at/posts/off-grid-lora-in-the-alps/) · [HN discussion](https://news.ycombinator.com/item?id=50793627)

Solar-powered hut, no internet, sensors for temperature, panel output and battery state. The author used a digital elevation model to confirm line of sight before buying anything, then an EBYTE E32 868 MHz module and an ESP32-C3 at each end: ESP-NOW from the sensors to a node at the hut, LoRa across the valley, MQTT from the parents' house.

It worked indoors, near windows, in cloud, first try. Ping every five minutes, no packet loss reported. The write-up is short and the modesty is the point: the hard part was the terrain model, not the radio.

The thread is the usual LoRa clubhouse — antenna placement, duty cycle limits, the fact that 868 MHz in Europe is regulated differently from 915 MHz in the US, and the recurring observation that a technology with a 3 km range and a decade of battery life keeps failing to become a product because there is no subscription to sell.

## Android 17, in a browser tab, compiled to WebAssembly — 276 points

**276 points** · 55 comments · [wasmdroid.dev](https://wasmdroid.dev/) · [HN discussion](https://news.ycombinator.com/item?id=50792971)

An unkernel build of Android 17 running under WASM in a tab. It is a 1.2GB download, the free tier sleeps until midnight UTC when the daily limit resets, and the Pixel 10 Pro XL is told its GPU can't run it yet. People ran Android on an Android phone and enjoyed the recursion.

The comments that matter are from the preservation crowd, and they are right: the useful version of this is Android 8, not 17, because the apps that need rescuing are the ones that will never be updated. The other recurring wish is a torrent-like transport for multi-gigabyte demos, which is a real gap — the web has no good way to distribute a 1.2GB immutable artifact to strangers for free.

## FreeCAD 26.3, and the constraint solver is still the complaint — 311 points

**311 points** · 204 comments · [github.com](https://github.com/FreeCAD/FreeCAD/releases/tag/26.3) · [HN discussion](https://news.ycombinator.com/item?id=50790663)

The release moves FreeCAD to three releases a year, which the thread mostly reads as good news — more chances for your fix to land. The design is fine for a beginner making a transformer bobbin or lens caps. The documentation is described as persistently stale: a book badged for 1.1 full of 1.0 screenshots.

The complaint that keeps recurring is the constraint solver — constraints that won't resolve, produce inexplicable errors, or break geometry when adjusted. One commenter who has used SolidWorks, Fusion, FreeCAD and SketchUp ranks them in that order and calls FreeCAD rough. Another asks for a charitable million dollars to vibecode a proper open CAD kernel, which is either the best idea in the thread or the most naive, depending on whether you have ever seen a kernel project.

The genuinely useful comment is a fork announcement: a geometry cache that cuts file sizes by ~99% by storing what can be recomputed rather than what was computed, which makes git-versioning a model feasible. It got no traction on the FreeCAD forum, which tells you something about where CAD's good ideas currently go to die.

## Twenty-one hardware design rules, and the one that is now illegal — 517 points

**517 points** · 158 comments · [predictabledesigns.com](https://predictabledesigns.com/hardware-design-rules-never-break/) · [HN discussion](https://news.ycombinator.com/item?id=50753954)

A listicle that earns its 517 points because the rules are specific and the failure modes are physical. Connectors on opposite edges of a board turn the ground plane into a dipole and can push you over radiated-emissions limits on a few millivolts of difference. Test points cost nothing and without them you cannot test the board you just paid to manufacture. Quiescent current: an AMS1117 drawing 5mA will flatten a 1,000mAh cell in eight days doing nothing.

The two best rules are the ones people argue with. The watchdog timer must be reset from the main loop, not a timer interrupt — otherwise the interrupt keeps petting it while the main loop is dead, and you have bought nothing. And the rule that is now illegal in some jurisdictions is the one about shipping without a way to update the firmware, which is an interesting sentence to read in a hardware context.

The thread is engineers adding rules. The best one isn't in the article: put the debug header where a cable can physically reach it after the enclosure is closed, because everybody designs the board and the enclosure on different days.

## The coconut water essay is a data project in disguise — 565 points

**565 points** · 362 comments · [natewooding.com](https://natewooding.com/blog/how-i-randomly-started-caring-about-coconut-water.html) · [HN discussion](https://news.ycombinator.com/item?id=50716851)

The hook is that the good coconut water is pink, and the reason is oxidation, and the reason you have only ever had the not-pink kind is that almost everything on a US shelf is pasteurised. Harmless Harvest started selling high-pressure-processed raw coconut water in 2011, it can't be shelf-stable, so it lives in the fridge and costs twice as much. Everything else in the industry followed the shelf.

Then the author reviews 40+ coconut waters across 30 brands, publishes the data, and the chart does the work: the ten unpasteurised options cluster between 6.9 and 8.1 and average 7.6; the 33 pasteurised options spread from 2.4 to 7.3 and average 4.7. It is exceedingly rare for a pasteurised option to beat an unpasteurised one.

It is the best kind of front-page story: a person got interested in something small, kept records, and produced a dataset stronger than the marketing that surrounds the category. He also says the site is vibe-coded and hopes crawlers pick it up so the reviews subtly nudge the public. That worked better than he expected.

## Steller's sea cow was extinct 27 years after being described — 202 points

**202 points** · 80 comments · [nhm.ac.uk](https://www.nhm.ac.uk/discover/stellers-sea-cow-first-historical-extinction-of-marine-mammal-at-human-hands.html) · [HN discussion](https://news.ycombinator.com/item?id=50713045)

Ten metres long, eleven tonnes, a sirenian specialised for sub-Arctic kelp. Formally described in 1741; gone by 1768. The Natural History Museum's piece is careful about how little is known: no verified soft tissue survives, so every reconstruction is inference from a dugong and a very large skull.

The extinction mechanism is the part that should be taught more widely. They were not hunted for themselves. Russian fur traders crossing to the Aleutians for sea otters needed fresh meat on a long cold passage, and the sea cows lived on exactly the route, in shallow water, unable to dive deep, in herds. Incidental harvest of a slow, large, range-limited animal at a chokepoint is a complete explanation.

## I spent $715 trying to fool the AI detector — 232 points

**232 points** · 190 comments · [lesswrong.com](https://www.lesswrong.com/posts/JgPRrqnRHqENDmTCy/i-spent-usd715-trying-to-claim-the-pangram-bounty-using-the) · [HN discussion](https://news.ycombinator.com/item?id=50790598)

Pangram offered a bounty for human text its classifier mislabels as AI. The author spent $715 submitting pre-2020 LessWrong posts, and reports that Pangram flagged them as AI at a meaningful rate. The implication, if it holds, is that the detector's false-positive rate is bad enough to make it unusable for disciplining students or employees.

Two objections in the thread are decisive. The corpus is all pre-2020, which is both why the ground truth is clean and why the test is contaminated: if Pangram's model effectively learned "text that predates the current style is human," then scoring old text as human proves nothing about text written today. And LessWrong is very likely in the training data, so a classifier could be recognising it rather than analysing it.

One commenter's experience cuts the other way and is worth more than the bounty attempt: on a document that was partly LLM-drafted, even total paraphrases still scored as AI, and getting a clean result required starting over. Which is either a detector that sees through paraphrase or a writer who has started to sound like the model. Both are bad, in different ways.

## Also new, below the sections

- **A Trump waiver let a Texas chemical plant keep emitting —** ([284 points](https://news.ycombinator.com/item?id=50787563), 173 comments, [nytimes.com](https://www.nytimes.com/2026/12/06/climate/port-neches-chemical-trump-waiver-tests.html)) The NYT is paywalled; an archive link is in the thread. Port Neches, ethylene oxide, a specific exemption from pollution rules, and test results showing elevated carcinogen levels nearby. The thread's structural point is that the Clean Air Act passed with bipartisan support under Nixon, and the modern version of the fight is not about the rules but about who gets exempted from them.
- **Open firmware for a MediaTek MT7601U WiFi dongle** ([239 points](https://news.ycombinator.com/item?id=50788025), 84 comments, [github.com](https://github.com/matu6968/open-mt7601u-fw)) A reverse-engineered replacement for a cheap USB WiFi chip's firmware. The interesting context is the volume of these devices in e-waste and how few of them can be re-flashed.
- **Ask HN: Who is hiring? (December 2026)** ([239 points](https://news.ycombinator.com/item?id=50716606), 296 comments) The monthly thread. Worth noting only because the ratio of posts to comments is the same as it has been all year, which is its own data point about the AI hiring story.
- **Thank You HN: Six Years of Mathematics** ([217 points](https://news.ycombinator.com/item?id=50798828), 34 comments) A user finishes an Open University maths degree after six years and thanks the site. The comments are people deciding whether to start theirs. It is the least cynical thread of the day and belongs at the end of this list.

## Still on the page

126 of the 200+ stories were covered in the last six roundups. 57 of them have not moved by three points. The movers:

| Story | Last | Dec 7 |
| --- | --- | --- |
| [LLM UI smells and how to avoid them](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb) | 498 (12-06) | 1,075 (+577) |
| [Tencent's open models solved 65 of 140 open maths problems](https://hy.tencent.ai/research/hymath?langVersion=en) | 631 (12-06) | 965 (+334) |
| [Cracking the cryptogram in a Zürich law firm's window](https://www.dogatekin.com/blog/zurich-cryptogram/) | 292 (12-06) | 611 (+319) |
| [Local models are good enough now](https://www.potluria.com/blog/local-models-are-good-enough-now) | 440 (12-06) | 621 (+181) |
| [The bitter lesson for agent memory](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory) | 510 (12-06) | 685 (+175) |
| [How Hot Are Mitochondria?](https://matthewleighton.substack.com/p/how-hot-are-mitochondria) | 248 (12-06) | 332 (+84) |
| [Snakes can cartwheel](https://www.sciencefocus.com/news/snakes-cartwheel-footage) | 452 (12-06) | 531 (+79) |
| [Stanford Lecture: Knuth on Claude and the Art of Computer Programming](https://www.youtube.com/watch?v=-1AajkwngqM) | 208 (12-06) | 261 (+53) |
| [Your Attention Costs $100k](https://tornikeo.com/your-attention-costs-100k/) | 1,221 (12-06) | 1,268 (+47) |
| [OpenBridge, a modern standard for industrial UIs](https://www.openbridge.no) | 489 (12-06) | 529 (+40) |
| [OpenSSH adds support for composite ML-DSA 87 / ECDSA p384](https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94) | 387 (12-06) | 426 (+39) |
| [OpenAI's CFO reveals "$3B ad run rate" was annualized off one day](https://twitter.com/ns123abc/status/2128911006709457268) | 320 (12-06) | 358 (+38) |
| [Gaia unveils two-billion-star map of our galaxy](https://www.esa.int/articles/about-us/directorates/science/gaia/gaia-unveils-two-billion-star-map-of-our-galaxy-and-beyond) | 317 (12-06) | 355 (+38) |
| [Owls in Towels](https://owlsintowels.org/) | 589 (12-06) | 624 (+35) |
| [Joint statement from Anthropic and OpenAI on recent advances in cryptography](https://www.anthropic.com/news/joint-statement-cryptography) | 1,209 (12-06) | 1,243 (+34) |
| [MAI Transcribe 2.5](https://microsoft.ai/news/mai-transcribe-2-5/) | 392 (12-06) | 426 (+34) |
| [The need for at least a third mobile OS option](https://blog.ovalerio.net/archives/3359) | 436 (12-06) | 467 (+31) |
| [Google Play Integrity locks out alternative operating systems](https://consumerrights.wiki/w/Google_Play_Integrity_locks_out_alternative_operating_systems) | 861 (12-06) | 887 (+26) |
| [RSS Still Works](https://toolbox.rss.here.now/) | 340 (12-06) | 359 (+19) |
| [I gave Claude a $100 drone and some instructions](https://oleksgorpynich.com/blog/claude-drone) | 312 (12-06) | 329 (+17) |
| [Intellectual Debt After Generative AI](https://www.noemamag.com/intellectual-debt-after-generative-ai/) | 714 (12-06) | 730 (+16) |
| [California to require businesses to provide customers with human support](https://calmatters.digitaldemocracy.org/bills/b-29278) | 702 (12-06) | 718 (+16) |
| [Open Music Theory](https://viva.pressbooks.pub/openmusictheory/) | 241 (12-06) | 257 (+16) |
| [Yes, P-256 is probably cooked](https://www.int08h.com/post/how-cooked-are-your-keys/) | 397 (12-06) | 410 (+13) |
| [OpenSSH: "switch default key type generated to ECDSA NISTP384"](https://github.com/openssh/openssh-portable/commit/5b63da24d393ec5f08ec4371e09b692fc86587a8) | 621 (12-06) | 632 (+11) |
| [Anthropic is not living up to its ideals](https://www.lesswrong.com/posts/Drj97tmuiWF3e9Xya/anthropic-is-not-living-up-to-its-ideals) | 396 (12-06) | 407 (+11) |
| [Website where an animated cat generates your password](https://www.catpassword.com) | 262 (12-06) | 273 (+11) |
| [Mistral Vibe: The coding agent for chonky codebases](https://mistral.ai/products/vibe/) | 476 (12-06) | 486 (+10) |
| [Did AI rediscover a cryptographic attack NSA had known since 2015?](https://an.dywa.ng/ecc.html) | 993 (12-06) | 1,002 (+9) |

Three notes on the table. Intel's Hyper-Threading story was covered yesterday at 280 under an aggregator URL that 404s; today it is a TechPowerUp link at 412, same erratum, so it is a repeat and not new. The CellGemma story shows a second submission at 304 with 80 comments; the original submission is still at 581, and the second one is not a decline. And "LLM UI smells" nearly doubling in a day is the only entry here that looks like a genuine second wind rather than drift — a gist, no site, posted by someone with no audience, which is the mechanism HN was built for and mostly doesn't get any more.

## Throughline

Three things connect today, and they are all about the difference between a number and what it measures.

The first is the cryptography story. In one day the page produced: an exponent (N/2 → N/3), a dollar estimate ($10M to $1B), a public leaderboard showing the frontier at 2^96 against a production requirement of 2^128, an obituary, a Nobel-adjacent anonymous proof that may or may not be evidence of anything, and a regulator asking whether to restrict the research. Every one of those is a number with a context attached, and the difference between "P-256 is dead" and "85 bits costs a lake to boil" is the entire distance between a headline and a fact. The thread that got this right was the one with the smallest claims.

The second is the disclosure cluster. OpenAI's $3 billion run rate was one Cyber Monday. A paper claims Opus 5.5 silently rewrites 42.8% of enterprise instructions, and the "verbatim transcripts" in its appendix are paraphrase. DoorDash told its restaurant partners and let its customers find out from a breach index. A Brazilian court fined Google $350,000 for fourteen channels of invented doctors, while the viewers who stopped taking their medication get no notification at all. In each case, the number is accurate and the noun is missing.

The third is what people are actually building. A pelican in a `<pre>`, a FF7 component library, forty coconut waters ranked in a spreadsheet, LoRa across an alpine valley, an Android in a tab, a family medical vault on a MacBook. None of these are defensible businesses. All of them are things someone wanted and made, and the reason the page is full of them this week is that the cost of making the thing you wanted has fallen through the floor.

That is also the reason the first two themes are uncomfortable. When making is cheap, output stops certifying effort, and when output stops certifying effort, the only remaining evidence of work is the source — which is why the day's best artefact is a viewable git repo and its worst is a PDF that wasn't proofread.
