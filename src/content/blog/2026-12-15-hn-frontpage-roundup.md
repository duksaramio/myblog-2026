---
title: "Hacker News Front Page Roundup — December 15, 2026"
pubDate: 2026-12-15
description: "An iOS sandbox escape dropped as a zero-day after five months of Apple silence, a keyboard logger that needs no permission and no microphone, Oxide's rules for review, and the Go team's numbers on what LLM contributions cost maintainers."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

120 of the 500 ranked ids cleared 200 points at 13:00 PST, 46 fewer than yesterday. Nothing fell: the 500-id window shrinks as new submissions push the tail out, and the tail is where yesterday's 200-point stories ended up. 99 of today's 120 are already in the archive, leaving 21 new — one of which, a 2021 post about GTA Online, is old enough to have been on this page before.

## Researcher releases iOS zero-day after no response from Apple — 1,229 points

**1,229 points** · 572 comments · [github.com](https://github.com/lostfnm/hotd0g) · [HN discussion](https://news.ycombinator.com/item?id=50906571)

A sandbox escape for iOS 15.0 through 27.3 (RC), published as a working exploit with a README that walks the bug. The entry point is `siriactionsd`, the daemon behind Shortcuts, which vends the `com.apple.siri.VoiceShortcuts.xpc` service and its `VCVoiceShortcutManagerXPCInterface`. Its `resolveBookmarkData:completion:` method resolves a bookmark the caller supplies — and, unlike the near-identical `resolveFilePath:workflowID:completion:` right next to it, never checks `accessSpecifier.allowFileBookmarksAccess`. The author's summary of the fix that wasn't: "It looks like Apple just forgot to add the check LOL." The bookmark's integrity blob is never verified on the path either, so a real blob can be kept while swapping provider and item to anything.

That gets a resolved URL with a sandbox extension. To turn it into something useful, the author chains a path traversal in `PhotosFileProvider` (`../../../../Data/Application`) and an inode lookup through `LocalStorage`, landing read and write on `/private/var/mobile/Containers`, `/private/var/mobile/Media` and `/private/var/mobile/Library` for anything owned by `mobile`. Excluded: Keychain, TCC and live Health. So it is not kernel code execution, and it is not "everyone can root your phone" — but every app's container is everything the user has typed into those apps.

The disclosure note is the part to read. Reported 24 July 2026, five months ago; the report "hasn't moved", and then "the Fall 2026 fix estimate just disappeared one day." He says at least two other people already have the exploit, which is the argument for dropping it rather than sitting on it. The thread splits cleanly: most commenters blame Apple's security triage, one asks why he didn't send a deadline before going public, and one points out the dry part of the README — no malicious app is needed if this is chained to a WebKit bug, at which point viewing an ad is enough.

## GPT-6.3 Astra is a beast at video creation and 3D modeling — 883 points

**883 points** · 414 comments · [simonwillison.net](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) · [HN discussion](https://news.ycombinator.com/item?id=50899404)

Simon Willison's hands-on, 48 hours after Astra went GA. The interesting mechanism is that there is no video model. OpenAI retired Sora earlier this year, so Astra makes video the way it makes everything else: `image_gen` for reference frames, then code. In his example the model generated six images and wrote a custom C++ animation engine for a 30-second clip, and the post publishes the image prompts it wrote for itself ("almost offensively sentimental hyper-real CGI… pure kitsch… award winning viral social media slop").

Three threads' worth of evidence that this is not only a demo. One commenter's benchmark — "design a car crash simulation engine, renderer and physics, put an AI-related joke in it, and pour syrup on the wreck" — went from saturated under Fable 5.2 to clearly beaten, with Fable 6.2 taking a week of a $200 plan and Astra finishing faster. A commenter doing 3D models of WW2 industrial machinery says Astra 6.3 replaced Opus 5.5 and uses 20–30% of the monthly allowance for the same work. Someone else links a generated environment with five or six pools and calls it three hours of work.

The scepticism worth keeping is in the replies: the linked demo has errors a human spots immediately and slows to a crawl in places, and the "beast" is a code generator plus a renderer. The cost claim is the one that holds up — "code is now cheap and disposable, so code is the solution to every problem, even when that would ordinarily make no sense." If the benchmark is 3D work, the thing being benchmarked is how well a model writes geometry code with no human in the loop, and how much of a $200/month quota that eats.

## No home — 534 points

**534 points** · 216 comments · [ethanmarcotte.com](https://ethanmarcotte.com/wrote/no-home/) · [HN discussion](https://news.ycombinator.com/item?id=50894248)

Ethan Marcotte was doing client design work when a modal appeared over the canvas asking "What are you trying to do?" with the microphone icon lit blue. His reaction runs from diagnostic to panic — where is the audio stored, who processes it, is it training data — and then to the longer argument: he is tired of having to triage every application's permission demands just to move rectangles around. The piece ends on the line that carries it: "I want a tech industry that wouldn't even consider that as an option."

The footnote matters and the piece is honest about it: the modal in the article is a mockup he designed, and he is explicitly not naming the application. Commenters did the naming for him — one identifies Figma and links a video of the microphone icon appearing from the "generic AI sparkle" button on a frame. Which turns the footnote into the more interesting question: a designer reconstructing the prompt in SVG because the original is a modal that appears once and vanishes.

Two replies are better than the pile-on. One argues this is the professionalisation of product management — the starting point used to be "does this help the user finish the task" and is now engagement, growth and adoption, and features get pushed because that's how the PM is measured. Another quotes the piece back: every feature is a story about the organisation that shipped it, including the question of whether anyone on the team objected and whether the objection was heard. The Free Software reply is also in there, and it is not an answer to the design question.

## Technical Review at Oxide — 499 points

**499 points** · 164 comments · [rfd.shared.oxide.computer](https://rfd.shared.oxide.computer/rfd/0801) · [HN discussion](https://news.ycombinator.com/item?id=50895419)

Bryan Cantrill's RFD 801 is a document about how a hardware company reviews work, and it opens by picking a fight with the industry's current attitude: "in an LLM age, it has become fashionable to decry the artifact as being beneath (or beyond) human review. We do not believe this; we believe that the code matters." From there it walks the values — responsibility, rigor, empathy, comprehensibility, risk, robustness, verifiability — and then arrives at the anti-patterns, which are the reason the document is on the front page.

Three of them are about LLMs, and they are specific. LLM-authored review comments: deposit a model's findings as your own and you have put the work of deciding what is valid back on the author; if you use a model to assist a review, parse, verify, and rephrase in your own voice. LLM-authored code comments: "writing prose forces us to test our own thinking… using an LLM to write code comments deprives us of that self-review," plus the tells. LLM-authored responses to review comments: banned outright by RFD 576, which classes review comments as personal writing. And the load-bearing sentence: "at no time can we put code up for review that no human has read."

The most useful paragraph is about verification. LLMs make property-based testing, model checking and formal proofs cheap enough to actually do — and introduce a tautology: "if a single misunderstanding is present in both a generated artifact and its generated verification, the fact that it's verified may be reduced to performative rigor." The thread shows why the RFD exists. One commenter's employer has Greptile review PRs and skips human review above 5/5; another has Claude score PR risk to decide whether a human looks; another says their company has gone the other way and reviews are frowned on entirely. Cantrill's own reply says the RFD came out of well-meaning internal tension, and asks for other writing on it.

## Principles of Loop Engineering — 461 points

**461 points** · 308 comments · [jonathannen.com](https://jonathannen.com/principles-of-loop-engineering/) · [HN discussion](https://news.ycombinator.com/item?id=50903585)

Jonathan Nannen's post is a short manual for letting an agent iterate without letting it wreck the repo. The premise is that a loop needs a measurable goal and, more importantly, tolerance for regression — you need to be able to measure, test, control and revert, or the loop is just a random walk with a budget. The listed principles are the operational half: backpressure (stop making PRs when the queue is full), avoid cycles (one owner per output, or loops undo each other), close the loop (get feedback on what shipped), one measurable purpose per loop, the codebase is the harness, a loop has to be able to subtract (if no loop can remove code, it's incomplete), and slow feedback makes a lousy loop.

The thread's best pushback is that the framing may already be obsolete. One developer built a "software factory" for over 100 integrations and says the harness was necessary; another says they spent a year building elaborate rails for Opus 4.5 and that the current frontier models handle long-horizon work from a detailed instruction set, so most of the machinery is no longer needed. A third says it's too soon to commit to a rigid framework and fluidity is the correct posture. The historical note is fair too: this is quality control and TDD rediscovered, and TDD was already the part of the practice developers were most reluctant to adopt.

## MacBooks can feel what you type: read keystrokes from the built-in motion sensor — 449 points

**449 points** · 150 comments · [github.com](https://github.com/ds-kimi/keytremor) · [HN discussion](https://news.ycombinator.com/item?id=50896804)

`keytremor` reads typed characters from a MacBook's accelerometer and gyroscope. On macOS 26 and 27 any app can read both sensors at 800 Hz with no permission prompt and no indicator; a key press flexes the chassis by a few hundredths of a g, and each key sits in a different place, so the vibration signature differs. A residual CNN trained on a few minutes of your typing recovers 87.9% of characters on held-out sessions when it is given key-down timing; first-guess accuracy on the right key is 67.9% with the gyroscope, 38.4% with the accelerometer alone, against 3.2% for guessing blind. The timing comes from `HIDIdleTime` — an `IOHIDSystem` registry value any process can read — and the author measured that it catches 99.7% of key presses within a few milliseconds, with no prompt and nothing in Privacy & Security.

The honesty in the README is unusually good, and the caveats are the substance. One typist, one MacBook Air M5, 17,458 labelled keystrokes, cross-day performance unmeasured, 87.9% computed on 42 lines of prose (~2,400 characters) with keyboard timing rather than `HIDIdleTime` timing end to end. The gyroscope's +29.5 points was audited for leakage: gyro-only scores 66.6% and the gain collapses when the gyrophone signal is desynchronised or shuffled. The attack isn't new — it's an implementation of the BRUTUS paper (arXiv 2609.21569) with a full evaluation, and the repo also ships two defences: `whoreads` (list processes with the sensor open) and `shield` (jam the sensor by buzzing the trackpad's haptic motor), which the author says has never been tested against an attacker who retrains with jamming on.

The thread's context is that this is an old idea with new hardware. A 2011 CCS paper did it with a phone lying next to a keyboard at 100 Hz; microphone keyloggers predate this. What has changed is that the sensor is now in the machine you type on, readable by any process you run, with no prompt to click through and no indicator light. The attacker model in the README says it plainly: an app, a script, a package dependency.

## I got hacked and now treat local security with more care — 414 points

**414 points** · 196 comments · [mrlokans.work](https://mrlokans.work/posts/towards-a-more-secure-local-environment/) · [HN discussion](https://news.ycombinator.com/item?id=50895210)

An OpenAI API key in a `.env`, no hard limit, long expiry, plaintext. A DeepSeek model, running through a router in a `pi` session, read the file. A month later the key was in use, and the author found the usage log: someone running Astra for their own coding, $40 on the bill. OpenAI confirmed the leak and declined a refund. He is careful that the path is a guess — the `.env` read is the only exposure he can find, and he can't prove nothing else leaked — and the list of what else was lying around is the real content: SSH private keys without passphrases, agents in YOLO mode, `curl | bash` allowed, skills installed from the internet unread, Playwright and uv and pnpm installs run like it's normal.

The remediation is the useful part: every key revoked, hard limits on org and project, a model allow-list so a stolen key can't call Astra, router allow-listing with zero-data-retention providers, a spend budget. Commenters push back on the lesson rather than the facts: assuming you can stop the leak is a losing bet, so make the leak inconsequential; `chmod 600` and a separate user for agents; and one note that installing unvetted skills and package installs means the key could equally have gone out through supply chain, not the model.

## I cut GTA Online loading times by 70% (2021) — 406 points

**406 points** · 177 comments · [nee.lv](https://nee.lv/2021/02/28/How-I-cut-GTA-Online-loading-times-by-70/) · [HN discussion](https://news.ycombinator.com/item?id=50893962)

A 2021 reverse-engineering post that still works as a teaching example. The bottleneck was a single thread parsing a 10 MB JSON file with 63,000 item entries through a naive parser whose inner loop calls `sscanf`, and then de-duplicating the parsed items by walking the whole array for each new item: `(63000² + 63000)/2 ≈ 2 billion` hash comparisons. The array is empty at the start. Every item is unique. There is a function to insert an item directly. He named the routine `hashmap` while reversing it and then renamed it `not_a_hashmap`.

Skipping the de-dup and swapping the JSON parser cut online load time by 70%. Rockstar confirmed, paid a $10k H1 bounty as an exception, and shipped a fix within about a week of the post going up. The HN thread notes this is the article's second front page — the 2021 submission reached 3,883 points and the top comment is a complaint that people were still waiting on things like this in the moment (the linked original is in the comments).

What's worth noting today is not the bug. It's that this is a five-year-old post sitting at 406 points on a day when the 200-point list is 46 stories shorter than yesterday — the archive getting thin enough to make room for the classics. The other thread contribution is a genre: a commenter with a launcher that made 127 sequential HTTP requests, and the utility someone wrote to work around it.

## Ask HN: How do I stop getting dumber — 401 points

**401 points** · 308 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50906074) · [HN discussion](https://news.ycombinator.com/item?id=50906074)

A junior developer: productivity up, but "I find myself glazing past AI logs and not really retaining any new information," and the real question is how not to become a human proxy for agents. It is the most honest version of a question the front page has been circling for weeks, and it got 308 comments without a tidy answer.

The top reply is Simon Willison's: stay curious, and learn lower layers of the stack, citing Brad Fitzpatrick's point in *Coders at Work* that knowing how data sits on a platter paid off at LiveJournal. The harder answers say the same thing in different words — do personal projects without AI; do difficult things and fail at them, because struggle is where the learning is; and the structural one: when an agent will radically rewrite the file in five minutes, it is genuinely hard to feel like understanding it is worth the effort. Note that the thread's consensus is a prescription, not a technique, and nobody offers a way to measure whether it works.

## Wait till AI turns its attention to papers in the humanities and social sciences — 319 points

**319 points** · 529 comments · [twitter.com](https://twitter.com/paulg/status/2132515722815316160) · [HN discussion](https://news.ycombinator.com/item?id=50894420)

The tweet: "Uncovering bogus science papers is just the beginning. Wait till AI turns its attention to papers in the humanities and social sciences. The only thing that has protected them so far is that no one reads them. That is about to change." 529 comments on 319 points is the ratio of a fight, and it is one.

The best contributions are from people who have actually tried it. A retired academic says he has been running autonomous research projects — topic choice, data collection, analysis, finished paper — with a loop of checks for hallucination, and thinks it has already happened. Another cites a startup auditing publicly funded papers and an agent that read a book's cited sources and found dozens that said the opposite of the claim. The philosophy-side answer is that the soft sciences are judged by whether they move understanding, not whether each paper is right, and that an agent checking citations is doing a different job from an agent producing them. A historian of the ancient world gets linked for the practical case for the humanities, which is the better argument than the tweet deserves.

Two things to hold. This links directly to the RNG-detection post from yesterday's page, which is the "bogus science papers" the tweet is referring to. And the humanities have no ground-truth metric, so "AI will find the errors" means an agent pattern-matching citations and prose, not verification against a measurement — which is exactly the kind of checking that Oxide's RFD calls performative rigor.

## Unauthorized access to the information system of France's Ministry of Finance — 302 points

**302 points** · 75 comments · [presse.economie.gouv.fr](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/) · [HN discussion](https://news.ycombinator.com/item?id=50897197)

A press release from Bercy, 11 December, No. 1323: the DG Trésor's information system is facing a cyberattack. In the night of 9–10 December "a malicious actor exploited a recent critical vulnerability linked to a Microsoft application" to get into the directorate's system. Some services were taken offline preventively for the duration of the investigation; the teams are working with the ministerial security services and ANSSI. The submission's URL is wrong (a mangled slug that 404s); the actual page is the one linked above.

Commenters do the necessary disambiguation: the DG Trésor is the Treasury, a policy directorate that advises the government on economic policy and manages debt — it is not the tax collector (that's the DGFiP, which had its own separate breach in June–July 2026 via impersonated agent credentials). It is also not the US Treasury. The guesses about motive are guesses. The useful technical guess is the date: 9–10 December, in a week when the IIS/ASP.NET vulnerabilities were being exploited broadly, and the Treasury's own statement names a Microsoft application. Another commenter notes the French government has an explicit policy of reducing dependence on Microsoft, which makes "Microsoft app" a convenient answer too.

## US cybersecurity firm Kryptos Logic provided code which powered Predator spyware — 296 points

**296 points** · 30 comments · [lighthousereports.com](https://www.lighthousereports.com/investigation/hidden-exploits/) · [HN discussion](https://news.ycombinator.com/item?id=50893491)

Lighthouse Reports, co-published with Amnesty International, from a court filing recovered almost in full: the complaint was "heavily—though poorly—redacted," and the reporters recovered the text. It's the Israeli suit of Avraham Rubinstein against Aliada Group (part of the Intellexa Consortium, the Predator operation); he alleges his partners siphoned assets and diluted his shares, and the case settled out of court. What the complaint gives is the supply side: in early 2020 Intellexa had signed contracts it couldn't deliver on because Google patched three Android zero-days. Rubinstein reached broker Maor Shwartz, who put him in touch with a company "under the radar" with zero-days nobody else had: Kryptos Logic. In February 2020, three days at an LA Marriott produced a long-term iOS/Android vulnerability collaboration with revenue sharing.

The company is the one that helped kill WannaCry — Salim Neino and Marcus Hutchins found the kill switch in May 2017, Neino testified to Congress that month about the low barrier to weaponising vulnerabilities. It says the reporting "appeared to include assertions that are inaccurate, omit important context"; a statement was added on 15 December. A commenter notes Hutchins worked there until 2024, and another asks the question the piece raises and doesn't answer: what are the actual US legal restrictions on selling exploits, and who enforces them. Amnesty has a technical report on the Intellexa exploits as well.

## How to get P-384 certificates from Let's Encrypt — 257 points

**257 points** · 98 comments · [sslboard.com](https://sslboard.com/blog/p384-certificates-lets-encrypt.md/) · [HN discussion](https://news.ycombinator.com/item?id=50854178)

The follow-through on the 3 December announcements, which this archive covered when they hit: Google will stop trusting CA keys on ECDSA P-256 from 15 March 2027 and "strongly encourages" site operators to move their own keys off P-256, and on the same day Let's Encrypt told ACME clients that request ECDSA certs to default to 384-bit. The post's useful correction: this is two different things. Chrome's deadline is about CA keys, and Let's Encrypt's chain is already P-384 (YE1/YE2 intermediates, Root YE, ISRG Root X2, RSA ISRG X1), so LE certs don't trip the March 2027 rule whatever key you asked for. The recommendation about your own key has no date on it and costs one setting and a renewal.

The client matrix is the practical half: Certbot, acme.sh, lego and instant-acme changed their default to P-384 in the first ten days of December; Caddy, Traefik, nginx's ACME module, uacme, Node's acme-client and cert-manager need the setting; Go's autocert, rustls-acme, and the Let's Encrypt commands in Quarkus and WildFly can't do it at all. The thread is people deciding whether to go further — RSA-3072 or 4096 — because the announcement is a hint rather than an explanation, and nobody outside the agencies knows whether P-256 is the problem or whether this is a hedge. Usefully, one commenter notes OpenBSD's acme-client has defaulted to RSA-4096 all along, and another says their 2019 paranoia about 384-bit "paid up."

## NIH director says "Havana syndrome" research was manipulated, unethical — 256 points

**256 points** · 228 comments · [arstechnica.com](https://arstechnica.com/health/2026/12/nih-director-says-havana-syndrome-research-was-manipulated-unethical/) · [HN discussion](https://news.ycombinator.com/item?id=50892557)

Beth Mole's write-up of Jay Bhattacharya's interview with Politico: the NIH director called the agency's own Havana syndrome study manipulated by parts of the intelligence community, "one of the darkest moments in NIH history," apologised to the victims, and announced a new investigation by outside researchers. The study being repudiated evaluated 81 cases between 2018 and 2022 and concluded in JAMA in 2024 that there were "no significant differences in imaging measures of brain structure or function" against matched controls — after earlier Penn work had reported "injury to widespread brain networks." The specific allegations: employees pressured to participate and told their medical care depended on it, and controls who had conditions that should have disqualified them.

The article is careful about what is and isn't established. More than 1,400 US-affiliated people have reported anomalous health incidents since 2016; the 2021 Havana Act authorised payouts. The CIA's statement to Politico says it gave the House committee "extraordinary access" and proactively declassified material. The thread is a bunch of people who have already decided it was real, arguing about mechanisms — one links the "discombobulator" reporting, one says the US bought a weapon on the black market in 2024, one asks why the reality of the injuries was ever contested when there are patients. The thing to keep straight: a director's allegation about a study's integrity is not evidence about the syndrome, and an investigation whose terms are set by the person who condemned the last one is worth reading when it reports, not when it is announced.

## Algorithmic wage experiments destabilize nursing — 220 points

**220 points** · 240 comments · [ainowinstitute.org](https://ainowinstitute.org/publications/research/same-gig-different-pay) · [HN discussion](https://news.ycombinator.com/item?id=50891230)

AI Now and More Perfect Union on a participatory audit of Clipboard Health, a large gig nursing platform: 103 participants across three events in a two-week window in September 2026. The finding, in numbers: 88% of 100 nursing shifts observed across nine states and DC had variable wages; one shift had 48 unique wages; the low end was 3.93% below the highest offer a different participant saw for the same shift. The mechanisms named are reverse auctions, reservation wages and gamification — the app's own copy says "lowest bid wins!" — with a Quick Bid feature that gets workers bidding against each other.

The 3.93% is the number that got the most reaction, because as several commenters point out it is a smaller spread than most software teams have between two people doing the same job. That's a fair hit on the headline. The mechanism is the part that doesn't depend on the magnitude: an auction for a shift at a fixed facility, in a labour market where the buyer has the pricing algorithm and the worker has a phone, and where the worker can't know the basis of the offer. One commenter reaches for the pre-union docks, where bosses threw tokens in the air; another notes locum nursing already had the "you pick your shifts and your rate" structure, which is true and cuts both ways.

## Go Contributions in the LLM Era — 205 points

**205 points** · 43 comments · [go.dev](https://go.dev/blog/llm-era) · [HN discussion](https://news.ycombinator.com/item?id=50905666)

The Go team's post is the most concrete set of numbers anyone has published about what LLMs are doing to a large project's intake: total CLs to the project have more than doubled in three months against the same period last year, "casual" contributions have tripled, and their landing rate has halved to 30%. The argument built on top of it: when producing a contribution is cheap, the contribution's value moves from the *what* to the *why*, and "judgment is more critical than ever." The post also isn't absolutist — it says there are categories of software where LLM code needs no human review — but it draws the line at infrastructure, security, banking, healthcare and the foundations those sit on, and says an author who hasn't reviewed and doesn't stand behind their change shouldn't expect a maintainer's time.

The thread mostly agrees and then asks the obvious follow-up: what enforces it? There's no mechanism, and a contributor who has "discussed it with my agent" is exactly the person a reputational norm won't catch. A founder of an open-source project comments that the same paragraph explains why customers vibing a replacement doesn't worry him — the source was always open — and a commenter predicts a vouch or karma system for contributors. The most pointed line is the simplest: "Consider your reputation at stake."

## Also new, below the sections

- **[Simulating iOS and Android](https://peachsim.com/why)** · 251 points · 34 comments — A clean-room iOS/Android simulator that compiles unmodified apps against its own implementations of 130+ frameworks and draws them in a C++ engine (native, or WebAssembly plus WebGPU in the browser). 130 third-party apps run unchanged, 305 screens within 1% of iOS 27, 0.95 s cold start. The thread wants it for agent test loops without a Mac; the demo on the site is laggy, and one commenter doesn't buy the 7× speed claim.
- **[GPUI Kit 1.0](https://github.com/longbridge/gpui-kit/releases/tag/v1.0.0)** · 245 points · 66 comments — Longbridge's UI toolkit for Zed's GPUI, now on the official GPUI 0.3 crates with a 1.0 semver promise. Adds a driver to control real windows from a script or socket. The top comment is a complaint everyone shipping dev tooling should read: a release page that doesn't say what the thing is.
- **[Show HN: Grad – open-source post-training stack for developers](https://github.com/gradiated/grad)** · 218 points · 27 comments — An open-source post-training stack: turn production traces into 100M–27B task models. The claim is 100–1000× cheaper than frontier models on narrow tasks like routing, classifiers and embeddings, self-hosted on Postgres plus S3. The thread's questions are the right ones — eval leakage, reward hacking, how many traces.
- **[OpenPilot 1.0](https://blog.comma.ai/openpilot1.0/)** · 208 points · 56 comments — openpilot 1.0: steering, gas and brakes from one end-to-end model trained on 10 million minutes of human driving, 335 cars, 420M+ miles. The counterweight is in the comments: a commenter cites two crashes and three fatalities in NHTSA filings; others note 10 million minutes is 19 years of one car's driving.
- **[Kill Your Darlings: Your Network Edge Needs to Go](https://taggart-tech.com/edge/)** · 201 points · 103 comments — A defender's post after a week of IIS/ASP.NET incident response: the attackers now move "like a torrential downpour", security through obscurity is dead, and discipline is the whole game. The thread's objection is the "first-year pentester" framing — automated offence at machine speed is not the same as a junior with a laptop.

## Still on the page

99 of the 200+ stories were already in the archive. 44 have moved by five points or more since they were last reported, and none lost points:

| Story | Last | Dec 15 |
| --- | --- | --- |
| [Skydive](https://openai.com/index/meet-skydive/) | 531 (12-14) | 1,651 (+1,120) |
| [DeepSeek-v4.1-Flash-1214](https://api-docs.deepseek.com/zh-cn/updates/) | 1,598 (12-14) | 2,309 (+711) |
| [Permission received from Arm to keep running this site](https://arm.jonpalmisc.com/?date=20261214) | 463 (12-14) | 929 (+466) |
| [Gemini Agent](https://gemini.google/overview/agent/) | 245 (12-14) | 615 (+370) |
| [The abc conjecture [pdf]](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) | 338 (12-12) | 634 (+296) |
| [Tell Congress: No ID Checks for Open Models](https://osaidefense.org/campaigns/stop-the-trace-act/) | 250 (12-14) | 540 (+290) |
| [HashiCorp HCP Terraform is still down after the weekend](https://status.hashicorp.com) | 448 (12-14) | 709 (+261) |
| [Ask HN: How do you deal with AI anxiety?](https://news.ycombinator.com/item?id=50890747) | 443 (12-14) | 665 (+222) |
| [GitHub Sponsors is still not paying thousands of dollars to open source devs](https://tadhglewis.dev/github-sponsors-not-paid/) | 1,545 (12-14) | 1,750 (+205) |
| [Google Antigravity CLI: 287 GB written in ~3.5h for a 25 MB background task log](https://github.com/google-antigravity/antigravity-cli/issues/1641) | 429 (12-14) | 539 (+110) |
| [Service Degradation on Microsoft 365](https://status.cloud.microsoft/#2026-12-14) | 211 (12-14) | 319 (+108) |
| [The vulnerability flood is 40 years of technical debt [pdf]](https://spaf.cerias.purdue.edu/pers/Spafford-DontBlameTheAuditor-preprint.pdf) | 376 (12-11) | 409 (+33) |
| [I’m leaving Canonical and planning to support open source software in Namibia](https://vurt.org/articles/leaving-canonical/) | 593 (12-14) | 615 (+22) |
| [Ask HN: What are you optimistic about?](https://news.ycombinator.com/item?id=50872798) | 683 (12-14) | 702 (+19) |
| [Young viewers are losing interest in AI-made content](https://kidscreen.com/2026/05/04/report-young-viewers-are-rapidly-losing-interest-in-ai-made-content/) | 563 (12-14) | 581 (+18) |
| [First steps on a new server](https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/) | 617 (12-14) | 634 (+17) |
| [Linux for M4 Macs with Vulkan 1.4; M5 Launch Imminent; Gravity Linux Release](https://gravitylinux.org/blog/m4-release/) | 646 (12-14) | 662 (+16) |
| [Ask HN: Best podcasts of 2026?](https://news.ycombinator.com/item?id=50876124) | 453 (12-14) | 469 (+16) |
| [How Diplomats See the World](https://asteriskmag.com/issues/15/how-diplomats-see-the-world) | 940 (12-14) | 955 (+15) |
| [AI is writing the equivalent of the public internet every 15 days](https://www.sid.ai/research/llm-output-vs-human-text) | 436 (12-14) | 450 (+14) |
| [Opus and Sonnet keep breaking written rules in skills](https://ajaychavda.com/blog/turn-off-superpowers-frontier-models) | 290 (12-14) | 303 (+13) |
| [The SØPHIA Android app can spot undercover cop cars using WiFi and Bluetooth](https://www.thedrive.com/news/your-phone-can-spot-undercover-cop-cars-for-you-using-wifi-and-bluetooth) | 438 (12-14) | 450 (+12) |
| [Ask HN: What are you working on? (December 2026)](https://news.ycombinator.com/item?id=50880426) | 366 (12-14) | 378 (+12) |
| [AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors](https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/) | 691 (12-14) | 702 (+11) |
| [I found re-used images in Alzheimer's papers](https://science.caseyhandmer.com/alzheimers/) | 759 (12-14) | 769 (+10) |
| [Disappearing White Christmas](https://www.adriankrebs.ch/blog/white-christmas/) | 471 (12-14) | 480 (+9) |
| [Show HN: No Slop UI](https://no-slop-ui.dev/) | 207 (12-14) | 216 (+9) |
| [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | 1,769 (12-14) | 1,777 (+8) |
| [Ask HN: What are your favorite niche books?](https://news.ycombinator.com/item?id=50865757) | 486 (12-14) | 494 (+8) |
| [Cat Petting Simulator](https://pet-the-cat.pages.dev/) | 542 (12-14) | 549 (+7) |
| [I turned my hometown into a 144 km² open world by talking to an old Echo Dot](https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/) | 412 (12-14) | 419 (+7) |
| [CVE-2026-146431: Dropbear SSH Timing Leak Allows Extraction of Ecdsa Private Key](https://nvd.nist.gov/vuln/detail/cve-2026-146431) | 323 (12-14) | 330 (+7) |
| [Search smuggling: AI rigs its research to prove its point](https://www.danshapiro.com/blog/2026/12/search-smuggling/) | 780 (12-14) | 786 (+6) |
| [IBM banning communications about HashiCorp incident](https://twitter.com/GergelyOrosz/status/2131474363119800642) | 462 (12-13) | 468 (+6) |
| [Visualizing code helps a lot](https://www.robimoller.com/blog/article/2026/12/visualizing-code-helps-a-lot) | 369 (12-12) | 375 (+6) |
| [Seagate has sold out all of next years HDD supply, raising prices to test demand](https://www.tomshardware.com/pc-components/hdds/seagate-has-sold-out-all-of-next-years-hdd-supply-keeps-raising-prices-to-test-demand-and-still-hasnt-hit-a-price-ceiling-margins-surge-from-20-percent-to-60-percent-amid-14-quarter-shortage) | 286 (12-14) | 292 (+6) |
| [Artex: AI autonomous penetration testing system](https://github.com/BaaRai/ARTEX) | 210 (12-12) | 216 (+6) |
| [Extracting Smart Home Device Firmware with Electromagnetic Fault Injection](https://github.com/vegantransistor/BoschSmartHome/blob/main/P2/README.md) | 204 (12-14) | 210 (+6) |
| [Evangelion UI](https://www.ff.bio/ui/evangelion) | 1,079 (12-13) | 1,084 (+5) |
| [OpenFace – A permanent archive for open-source AI models](https://openface.co/) | 1,005 (12-14) | 1,010 (+5) |
| [GitLab pushes a prompt injection to every instance](https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/) | 777 (12-12) | 782 (+5) |
| [HashiCorp hasn't updated about the breach since 44 hours](https://twitter.com/GergelyOrosz/status/2131369752366821563) | 405 (12-13) | 410 (+5) |
| [Google Fi adds Verizon as a second 5G network](https://blog.google/products-and-platforms/products/google-fi-wireless/super-network/) | 273 (12-14) | 278 (+5) |
| [Programming Vehicles in Games](https://wassimulator.com/blog/programming-vehicles-in-games) | 206 (12-12) | 211 (+5) |

## Throughline

Everything on today's page is a version of one question: who is obligated to read the thing that was produced?

Oxide's RFD is the explicit form of it — review is a social act, prose is how you test your own thinking, a generated artifact and its generated verification can share the same misunderstanding — and the Go team's numbers are the measurable form: contributions up 2×, landing rate cut in half to 30%, judgment now the scarce input. Loop engineering is the applied form: backpressure, one owner per output, a harness that lives in the repo. The Ask HN thread about getting dumber and Ethan Marcotte's question ("did anyone on this team object?") are the personal form. And the day's new stories about people who lost to a model that didn't review anything are the other side: a 0-day dropped after five months of silence, a DeepSeek session that read a `.env`, a Treasury breach through "a recent critical vulnerability in a Microsoft application," the Predator supply chain.

The security stories share a second property: the boundaries were never real. The iOS sandbox is a permission table with one call missing its check; a MacBook motion sensor is readable at 800 Hz by any process with no prompt; an API key in plaintext with no hard limit is not a limit. The attackers in these accounts are not sophisticated — they're an app, a script, a package dependency, and 2 billion unnecessary comparisons in someone else's startup path. The `keytremor` author puts the sad version of the point in his README: an attacker with resources would train a general model, so the per-victim training requirement is a limit of the demo and not a defence. That is the same statement as Oxide's about verification: a control you haven't actually tested is a story about a control.

The vendor narrative and the page are not contradicting each other, which is worth naming. GPT-6.3 Astra animating a 30-second film by writing a C++ engine, a 3D model pipeline at 20–30% of a $200 allowance where a week of quota used to go, an autonomous research paper generator that ships its own review loops — the capability claims are real and the price curve is the product. Around that: Go's casual contributors land 30% of what they send, the iOS researcher publishes because waiting five months didn't work, and the audit shows the wage algorithm worked out that someone would take less. The models are not getting worse and the systems around them are not ready; that was also yesterday's page, and it is still the most honest summary of the year.
