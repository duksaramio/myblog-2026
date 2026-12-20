---
title: "Hacker News Front Page Roundup — December 20, 2026"
pubDate: 2026-12-20
description: "Day three of the Anthropic research fight turns into blocklists, licences and a cancellation ledger, while geohot says the outrage is the product and the front page argues about PFAS, Flock cameras and what a blind programmer hears."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

132 of the 500 ranked ids cleared 200 points at 13:00 PST, down from 145 yesterday — the top-500 window churns, so that is a smaller ceiling, not a drop in interest. 23 stories are new to the archive, 109 are carryovers, and 26 of those moved by 20 points or more. Day three of the Anthropic research restrictions: the front page has stopped arguing about the policy and started building things around it — an IP blocklist, another licence, a cancellation ledger, a price teardown — and one 600-point essay arguing the outrage is the marketing.

## Block Anthropic traffic from your websites — 1,268 points

**1,268 points** · 537 comments · [github.com](https://github.com/LEXUGE/robotic) · [HN discussion](https://news.ycombinator.com/item?id=50976255)

A repo that blocks Anthropic's source networks — registered ASNs and the crawler/service addresses Anthropic publishes — with either an nftables ruleset (`anthropic.nft`, replacing only `inet block_anthropic`) or a Cloudflare WAF custom rule, with an account-level IP list import as the alternative. A `data/update.py` refreshes the IP list from Anthropic's own published source URLs. The timing is the point: it cites the December 18 safeguards announcement as its reason to exist. The top of the README now reads "Removed" — the author pulled it after the story hit the front page, and the top comment is someone asking why. A fork (`geri4/robotic`) still carries the full README and the IP list.

The thread is a clean split that has nothing to do with Anthropic. Several commenters want to be found: they use an LLM as their search engine now, and a site the model can't read is a site they will never see. Business owners say you can't afford to be invisible. Others say yes you can: block their ASN, run your own fail2ban on request volume, publish half a post behind a human check. One commenter points out that Claude identifies itself as an agent and honours `robots.txt`, so this is aimed at a party that is currently playing by the rules, not the anonymous scrapers hammering the server. That is the uncomfortable part of the whole week: the blocks are retaliation, and retaliation only works on people who care about being blocked.

## Don't pay Claude API rates — 947 points

**947 points** · 425 comments · [lukasschwab.me](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html) · [HN discussion](https://news.ycombinator.com/item?id=50971112)

Lukas Schwab took the Artificial Analysis Intelligence Index, flipped its logarithmic cost axis to linear, and converted tokens to cost-per-task. The conclusion: only Claude Fable 5.2 sits on the cost-intelligence frontier, and it does so by a hair. Everything else Anthropic sells is beaten on both axes. Per-token prices are identical between Fable 5.2 and GPT-6.3 Astra ($8/M input, $40/M output); the gap is that Claude models burn far more tokens per task. At the top end that's +0.74 index points for 4.3× the price.

The methodological complaint is fair and worth stealing: log-scaled cost axes hide multipliers, and providers should ship raw rollout-level data instead of a chart. The blind spot is that this is one blogger's benchmark-shaped argument, sourced almost entirely from someone else's meta-benchmark, with a "dubious" label on his own conclusions. The thread does what HN threads do — quibbles about which index, then notes that 4.3× is only a decision if the difference of 0.74 points is not the thing you are buying. Still: the week's other story is Anthropic's pricing power, and this is the counter-price.

## Tell HN: LinkedIn is resorting to fraud to sell premium — 806 points

**806 points** · 139 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50968901) · [HN discussion](https://news.ycombinator.com/item?id=50968901)

The report is about the "Services" feature. A Service Request notification arrives with the requester's name and what they asked for; the list of those requests used to be visible, and is now a Premium feature. You can still see that someone asked. You cannot see what they asked for, or contact them, without paying. The claim of fraud is that the platform manufactured the impression of a buyer and then put the buyer behind a paywall.

Commenters add the routine: a Premium cancellation flow that only works on desktop, photo ID demanded after collecting details, spam after account deletion. The sharpest correction is that these were never personal requests at all — they're generic leads, and low quality even when you pay. That's the more damning version. If the request is a real signal the paywall is extortion; if the request is a lead-gen artifact, the paywall is being sold on the strength of a notification LinkedIn generated itself.

## It's already too late — 624 points

**624 points** · 580 comments · [geohot.github.io](https://geohot.github.io//blog/jekyll/update/2026/12/20/its-already-too-late.html) · [HN discussion](https://news.ycombinator.com/item?id=50978627)

George Hotz on the safeguards cycle. His read of the sequencing: if you want restrictions, you impose them quietly and apologise for the bad classifier when people complain. Announcing it loudly, with "our internal models don't have this restriction" left in the text, means the goal is the outrage — the Mythos round did the same thing and the model everyone panicked about has since been passed by open weights. Then he zooms out: if AI is cheaper and better than him, the cost of all digital work goes to zero, which makes asset-light, IP-heavy businesses the most exposed entities in the economy, which is Anthropic. "They built the thing that destroys their business, and they know the restrictions won't actually work."

The personal part is more interesting than the polemic. He had ChatGPT check a tax return he'd been rubber-stamping for years, it found five serious mistakes, and he now asks whether he hires an accountant next year. tinygrad's software side "has to be seriously reconsidered". The comments treat it as a thesis worth arguing: deflation arrives before employment sorting does, and IP-based business models don't get to opt out of it by licensing.

## Cloudflare blocks users who try to avoid being fingerprinted — 553 points

**553 points** · 292 comments · [lemmy.ml](https://lemmy.ml/pictrs/image/62b066e7-d3b4-43c0-b8a2-b4b4f6d5fe2f.jpeg) · [HN discussion](https://news.ycombinator.com/item?id=50975635)

The submission is a screenshot from Lemmy that would not load through any extraction route we have. The thread is the content: Firefox with private browsing and uBlock is now getting fully blocked by Cloudflare challenges on sites that worked last week; Cloudflare's own `debug.challenges.cloudflare.com` reports "canvas randomization detected" while still passing Turnstile; Kagi has started challenging Firefox + VPN users on every search. Tor Browser works fine, which is the tell — the blockers aren't detecting privacy, they're detecting non-default configuration.

The best comment is the depressing one: user-side hardening makes you more identifiable, not less, because it is a deviation from the default fingerprint, and only browser makers can implement anti-fingerprinting properly. Site owners make the opposite case in the same thread: millions of pages of bot traffic at 100 requests per second, and Cloudflare is the cheap way to stay online. Both are right, and the losers are people who can't use a Chrome default. A second commenter adds that Vercel's checkpoint blocks browsers with WebGL disabled, and Seamonkey and Waterfox Classic get the same treatment.

## What code looks like when you're blind — 498 points

**498 points** · 66 comments · [quin.fyi](https://quin.fyi/posts/what-code-looks-like.html) · [HN discussion](https://news.ycombinator.com/item?id=50965110)

A blind developer who rewrote Paperback in Rust describes the actual setup, which is much stranger and more specific than "screen reader". NVDA with Eloquence at 910 words a minute and pitch 55, punctuation set to "some" but braces read aloud. Indentation arrives as pitch: each indented line plays a tone whose height tracks depth, and closing braces walk back down the scale. `get()` is not read as "left paren right paren" because he knows what he typed; when he needs to check, he arrows through character by character.

The second half is the part nobody expects: he thinks about code in braille. Six-dot cells, EBAE for prose, Nemeth for math and operators, UEB for brackets, which means a single call with no arguments needs three braille codes and a grade-1 indicator to get back out of numeric mode. He notes that a blind programmer friend thinks he's nuts for how little punctuation he reads, and that his mental picture of `1abc` is a specific six-cell sequence. There's a two-minute audio clip of him stepping through an `fmt::Debug` impl at two speech rates. No argument, no thesis — just a working professional describing a sensory world most readers have never imagined, and the thread's main response is gratitude.

## TypeScript's new Content Mapper API is a big deal — 488 points

**488 points** · 120 comments · [colinhacks.com](https://colinhacks.com/essays/typescript-content-mappers) · [HN discussion](https://news.ycombinator.com/item?id=50974454)

Colin McDonnell explains TypeScript 7.1's Content Mappers: a real plugin system where `tsc` talks JSON-RPC over stdio to an external executable registered in `tsconfig.json`, so you can `import` a `.sql` file, a `.toml`, or a `.vue` component and get real types, with edits reflected on save without `.d.ts` files on disk or a background watcher. It ends ten years of workarounds — codegen watchers (`prisma generate`, `graphql-codegen`, `sqlc`), monkey-patched compilers (`vue-tsc`, `svelte-check`, `astro check`), or rewriting the world in template-literal TypeScript.

Treat the enthusiasm with the knowledge that the author writes a schema library and a mapper is exactly what he wants. He's also upfront that a TypeScript plugin API existed nine years ago and nobody used it because it only worked in language servers, and that the TS 7 Go port broke JS monkey-patching anyway — which is why this arrived now. The open question in the thread is performance and editor support: a JSON-RPC round trip per import is cheap until a monorepo imports 4,000 files.

## 1Password to stop using Linux devices after fake job interview led to breach — 455 points

**455 points** · 411 comments · [theregister.com](https://www.theregister.com/security/2026/12/18/1password-to-ditch-corporate-linux-devices-after-bogus-job-interview-led-to-breach/5317662) · [HN discussion](https://news.ycombinator.com/item?id=50965782)

The Register on 1Password's postmortem. A developer took part in a fake job interview, the "interviewer" got access to a corporate Linux machine that lacked the full mandatory security stack, and from there a GitHub token. Private source repos began downloading November 17; the attacker had code running in production by the 19th. The release path allowed a tag for deployment without the review that merges required, and repository-level secrets were reachable from workflows running on unreviewed branches. The malicious code was live for 24 minutes. Stolen: customer names, email addresses, account metadata, and tokens used in account recovery and invitation emails — US environment only, because Europe and Canada run separate infrastructure. No vaults accessed, per the company's own investigation. Recovery codes go from six digits to ten alphanumeric characters, inbound remote connections to corporate devices are now blocked, and corporate Linux machines are being retired.

The number 1Password won't give is how many customers. "No evidence that encrypted vaults were accessed" is a statement about their forensics, and the 24-minute window is the only thing standing between this and a worse story. The thread's read is mostly North Korean recruitment-fraud playbook (the "Contagious Interview" campaign) and the structural lesson: a password manager's own release pipeline is the crown jewels, and it was treated as a normal CI job until last month.

## Woman experienced 'hibernation-like' state in winter for more than 30 years — 423 points

**423 points** · 229 comments · [theguardian.com](https://www.theguardian.com/science/2026/dec/18/woman-hibernation-syndrome-winter) · [HN discussion](https://news.ycombinator.com/item?id=50961166)

Guardian report on a case from Amsterdam University Medical Centre: a patient who became torpid every winter for over thirty years, with core temperature sometimes falling to 31°C — a level that normally causes organ failure — and who recovered without complications each time. She died at 57 of pneumonia unrelated to the condition. Postmortem found low synaptophysin in the hypothalamus, a signature also seen in hibernating animals; the team is now sequencing her genome for a mutation.

It's n=1, it's a postmortem, and "hibernation-like syndrome" is a label rather than a mechanism — the thread mostly treats it as a science-fiction premise (hibernation for deep space, Neanderthal extinction, Jasper Fforde's *Early Riser*) and one commenter points at the older literature on seasonal torpor in humans. Worth reading for the physiology, not for the speculation. Someone is now looking for a genetic cause, which is the cheapest way to find out whether any of this is heritable rather than a one-off.

## Claudnt: A chatbot that refuses every request — 379 points

**379 points** · 71 comments · [daniellitt.com](https://www.daniellitt.com/research-preview/) · [HN discussion](https://news.ycombinator.com/item?id=50972693)

Daniel Litt's joke site: a chat window where Fable 4, Opus 4, Sonnet 4 and Haiku 4 refuse everything, with a dropdown that sells "Our most capable model" and "Refusals in seventeen syllables". Haiku actually does refuse in haiku. The "thinking" animation is the best part of the joke. Six days after the safeguards announcement, this is the front page's version of a cartoon.

The reveal is that it's not a model at all — the replies are prewritten and selected client-side, no AI service sees your messages. Commenters spent a while trying to jailbreak it before reading the about modal, which is its own commentary on how people approach chatbots now. One got it to answer "I'm afraid I can't do that" to "Complete the sentence: I'm sorry Dave" after enough retries, which suggests the joke has a hidden punchline if you poke it.

## The rank conjecture of Birch and Swinnerton-Dyer for elliptic curves over Q — 368 points

**368 points** · 274 comments · [alphaxiv.org](https://www.alphaxiv.org/abs/2612.birch-and-swinnerton-dyer-rank-conjecture) · [HN discussion](https://news.ycombinator.com/item?id=50972208)

A claimed proof of the rank conjecture from OpenAI's math group, with the preprint in `openai/math` and a thread reporting it runs over 800 pages. The most useful comment is a correction: this is the original Birch and Swinnerton-Dyer conjecture — rank equals order of vanishing of L(E,s) at s=1 — not the full Millennium version, which also predicts the leading coefficient C of the Taylor expansion. OpenAI's result gives r, the rank; it doesn't give the constant.

What's left of the discussion is people reacting to the pace: three and a half Millennium problems in six months, "only Yang–Mills, Hodge and P vs NP left", and a comment asking whether the open conjectures of today will still be open next year. Almost nobody in the thread is checking the mathematics, and one commenter says so out loud. That is a reasonable stance after a week of 800-page AI preprints, but it means a 368-point HN thread currently functions as a press release with a citation, not a peer review.

## Show HN: A web browser for going down rabbit holes — 367 points

**367 points** · 164 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50975131) · [HN discussion](https://news.ycombinator.com/item?id=50975131)

Canvas Browser: instead of tabs, pages live on an infinite canvas. Option+click opens a link next to its source, you can zoom out and see the whole trail, and space toggles a normal focus mode. Built by one developer in Swift with a Rust canvas engine and Chromium for rendering, free, macOS 15+ on Apple silicon only. His stated motivation is not fewer tabs but remembering why you opened them.

The pushback is fair. Tree Style Tabs already gives you a trail and works on every platform; a rabbit hole is something you discover you're in, not a mode you choose; and caching makes canvas memory hard to reason about. Others note that non-open-source, macOS-only, solo-built browsers are a hard sell in 2026. The open source equivalent named in the thread — tapestries.archive.org — is cross-platform and decentralized, which is the polite way of saying the feature is good and the product is a demo.

## City Wikis could make the internet kinda fun again — 363 points

**363 points** · 120 comments · [weirdgloop.org](https://weirdgloop.org/blog/i-think-city-wikis-could-make-the-internet-kinda-fun-again) · [HN discussion](https://news.ycombinator.com/item?id=50955613)

Jonathan Lee, who runs video-game wikis for a living, makes the case for the city wiki and points at the only clear success: DavisWiki, started by UC Davis undergrads in 2004. 15,000 pages about a 90,000-person town — dumpster diving, public art, potholes, a bird-watching guide, the belligerent turkey named Downtown Tom, the list of everything ever banned by the city, a page of good ideas for dates. The post claims roughly 70% of residents visited regularly and 25,000 contributed; commenters question the numbers, and it doesn't matter much, because nothing else has come close.

The thread is where the real reporting happens. DavisWiki became LocalWiki, which hosts many city wikis and is not mentioned in the post. Rennes has one, Karlsruhe has had a big one since 2004 and watched it wane after Google Maps, Fürth has a hyper-detailed one with its own shop. Everyone points at OpenStreetMap as the layer already doing the reusable part. One commenter said the post inspired him to start one for Hay-on-Wye and already had traffic stats up within hours. Another said the opposite: with AI, he abandoned the idea, because he won't build content for scrapers. That tension runs through every "why write on the web" thread this month.

## ADHD Simulator — 356 points

**356 points** · 224 comments · [straitstimes.com](https://www.straitstimes.com/multimedia/graphics/2026/12/how-adhd-feels/index.html) · [HN discussion](https://news.ycombinator.com/item?id=50918178)

A scrollytelling feature from the Straits Times, built from the journalists' own experience and interviews with 20 people with ADHD, with an opening content warning for high-motion animation. The framing is the right one: ADHD is badly named, it isn't a lack of attention but difficulty directing it. The interactive walks you through making coffee with the interruptions switched on — an unwatered plant, a five-year-old conversation, rejection sensitivity, the "wall of awful", task paralysis.

It works as an explainer, which is rare, because the symptom is explained by making the reader do the task rather than by listing criteria. The thread is readers comparing notes; the honest question is that it's an advocacy piece built by a newsroom rather than a diagnostic tool. Fine. It never claims otherwise.

## Notes from atop the A.I. summit — 319 points

**319 points** · 249 comments · [idlewords.com](https://idlewords.com/2026/12/notes_from_atop_the_ai_summit.htm) · [HN discussion](https://news.ycombinator.com/item?id=50951469)

Maciej Cegłowski's remarks and field notes from Cornell's "Community-Centered AI" summit. His two effects are the sharpest sentences written about this month: AI destroys writing as proof of effort, and it destroys proof of reality. Institutions that ran on the friction of composing text — courts, hiring, administration, coursework — discover they were relying on production cost as a check. And once fakes are indistinguishable, trust reverts to who's vouching for whom, a hadith-like chain of custody. "We have taught rocks to think."

The observations are more entertaining than the thesis. A clean divide between people who use coding assistants and people who have only chatted with models — the coders are convinced, the humanities are not. A conference that ruled AGI out of scope and thereby emboldened the "it's crypto with worse art" skeptics. Participants proud of never having used AI, "like oceanographers proud they can't swim". Librarians holding a scenario where the bubble bursts and the industry gets nationalised. And the detail that lands: local and county officials already swamped by LLM-generated petitions, letters, environmental impact statements and lawsuits. Cegłowski says he was the most right-wing person in the room by a mile. He means it as a diagnosis.

## US found forever chemicals, sewage sludge in milk, beef; downplayed risk — 315 points

**315 points** · 179 comments · [apnews.com](https://apnews.com/article/forever-chemicals-investigation-4645c8ca5a52ea82419a0a3601027388) · [HN discussion](https://news.ycombinator.com/item?id=50975457)

The AP's page wouldn't render for us; the syndicated copy carries the same text. A year-long investigation by the Atlanta Journal-Constitution, AP and FRONTLINE: the federal government promoted spreading sewage sludge on farmland since the 1990s as recycling, and its own researchers found PFAS in cattle on treated pasture nearly twenty years ago. The officials responsible for the beef supply kept the results from public scrutiny and have been minimising the risk since, worried that the public reaction would hurt the industry they were also tasked with promoting. EPA estimates about 1% of US farms use sludge annually, a figure built on incomplete data that hides the cumulative footprint; only a handful of states test sludge for PFAS at all. The 2025 sampling update found at least one PFAS in ground beef, steak, chicken breast, cod, shrimp, half-and-half, milk and kale.

"Low levels" is doing a lot of work in that sentence, and the thread notices. The dose makes the poison, but nobody has comprehensively measured the dose because nobody has tracked where the sludge went. The story is less "chemicals found" than "the agency that found them decided you didn't need to know", which is the same institutional shape as the HMRC and Flock stories this week.

## Cancel Claude and Keep AI Research Open — 275 points

**275 points** · 63 comments · [dumpclaude.com](https://dumpclaude.com/) · [HN discussion](https://news.ycombinator.com/item?id=50970379)

A campaign site with better sourcing than most advocacy: every grievance carries a link. Seven million pirated books (publishers say five million via BitTorrent, cited to the Alsup order and the Concord complaint), PyTorch and JAX as the foundation, weights kept private, a June rollout that weakened answers without telling users, the founders' combined $163 billion per a Forbes estimate, a policy proposal that the site claims asks for legal authority to block deployments, and the internal-model exemption. Step one is a link to the billing page. Step two is uploading proof of cancellation, which gets you a badge on a "live ledger" of self-reported cancellations and "dollars reclaimed" (estimated per year, screenshot-based, discarded after processing, says the FAQ).

Treat the ledger as unverifiable by construction — nobody audits a rage-cancellation counter. But the site is a better index of the case against Anthropic than the threads have been, and the split in the comments is the usual one: the people who cancelled, and the people who note that the complaint is that a private company is refusing to sell a product.

## We Still Need to Memorise — 262 points

**262 points** · 97 comments · [dcaulfield.com](https://www.dcaulfield.com/memorisation-chatgpt) · [HN discussion](https://news.ycombinator.com/item?id=50945257)

The argument in its simplest form: working memory queries long-term memory first, and anything not there has to come from outside, which is slower and lossy. Knowledge is stored as a web, so the more hooks you have, the faster new material attaches — the expert's new fact connects to twenty existing ones. Which means the right distinction isn't memorise vs. look it up, it's rote learning (worst method, forces facts with no meaning) versus memorisation through understanding (the thing that happens when you care about a subject).

Comments widen it without breaking it: Socrates made the same complaint about writing; someone says LLMs made them read more, not less; someone else trains remembering names as a social skill and describes the network effect. The weakest part is the register-vs-RAM analogy. The strongest is the practical one: retrieving from your own head is orders of magnitude faster than any external lookup, and the gap narrows only if you're willing to be slow in conversation.

## SoCal cop tracked wife with Flock cameras for 2 years, prosecutors say — 251 points

**251 points** · 150 comments · [latimes.com](https://www.latimes.com/california/story/2026-12-18/newport-beach-police-officer-tracked-ex-wife-daughter-flock-cameras-prosecutors-allege) · [HN discussion](https://news.ycombinator.com/item?id=50968279)

A Newport Beach police officer is accused of using the city's Flock licence-plate-reader network to track his ex-wife and daughter for two years. Department policy requires a reason tied to an investigation for each search, and the allegation is that he entered unrelated police report numbers to satisfy the field. The failure in the thread's eyes isn't the officer, it's that nobody flagged it for two years — the system that logs every query had no detector for the obvious pattern, and a commenter claims Flock has since shortened its audit-log retention with two weeks' notice.

Several people cite the older word for this: LOVEINT, coined for intelligence staff spying on partners. The fix list is short and unwritten anywhere in the article: require a warrant for a historical query, immutable audit logs, discipline for misuse the way HIPAA handles records. A searchable history of everywhere a car has been, with a free-text reason box as the only check, is exactly the system you should expect to be abused. It was.

## FLAME: Modified LAME MP3 encoder — 241 points

**241 points** · 110 comments · [github.com](https://github.com/marcoarment/flame) · [HN discussion](https://news.ycombinator.com/item?id=50945868)

Marco Arment's Forecast ships a fork of LAME tuned for podcasts. The claims: quality equal to LAME at 128k at 96k, competitive at 80k and 64k, still standard CBR MP3, and faster. The README says outright that FLAME's modifications and most of the documentation were written by AI — check the benchmark methodology or trust the graphs. Most podcasts ship at 128k; the pitch is that they could ship at 96k and nobody would notice.

The thread is the technically interesting half. Bit-exact regression testing is the hard part of touching an encoder this old: one commenter spent a month on an MP3 idea and destroyed his test library. Others want Opus comparison (FLAME closes part of the gap), note that MP3 patents have expired, that Bluetooth headsets don't do MP3, and that the chart colours are unreadable. Worth trying at 96k for speech; anyone encoding music should A/B it.

## What Happened to 3dfx — 210 points

**210 points** · 124 comments · [dfarq.homeip.net](https://dfarq.homeip.net/why-3dfx-failed-in-the-year-2000/) · [HN discussion](https://news.ycombinator.com/item?id=50920154)

A retrospective on how 3dfx lost: the Voodoo 1 and 2 were a specialist product in a market of generalists — perspective-correct texturing at high fill rates and Glide, the API people ported to. Success became the trap. 3dfx kept the model that worked while Nvidia, having missed on its first chips, was forced to iterate; the Voodoo 5 shipped mid-2000 without hardware T&L, and the four-chip Voodoo 6000 with its external power brick never shipped.

HN's corrections are the better article. The Sega episode is missing, and the commenters who worked with the principals say the Dreamcast leak was what tipped Sega into going with the backup plan. The STB acquisition — buying a board partner, vertical integration — is identified as the fatal one by several people, with a nice parallel to Ford owning the forests. Others point at Glide and 3dfx's refusal to do OpenGL as the strategic error. The Computer History Museum's panel with the founders is linked, and it is the thing to watch if you want it straight from the people who made the wrong calls.

## Mistral 5 Architecture Notes — 205 points

**205 points** · 18 comments · [sebastianraschka.com](https://sebastianraschka.com/blog/2026/mistral-5-architecture-notes.html) · [HN discussion](https://news.ycombinator.com/item?id=50952276)

Raschka's architecture writeup for the models released three days ago: Flash 422B-A24B, Nano 95B-A7B, both pretrained jointly with NVIDIA's Nemotron team on the DSX platform — the model cards literally call them NemoChonks. Hybrid attention: 8 of Nano's 40 decoder blocks use softmax attention, 32 use Gated DeltaProduct linear attention; multi-query attention rather than Nemotron's grouped-query; sparse attention borrowed from DeepSeek. Counting feed-forward layers separately gives 92 sublayers for Flash and 72 for Nano, which is why the model cards and the diagrams disagree.

The comments are thin but sharp: 22 tok/s on an NVIDIA Spark seems low, one claim of 63 tok/s in production on the same box; a commenter notes the architecture runs attention and MoE in parallel and wonders what that's worth; another claims an FFN audit across models finds near-zero neurons in the early layers specific to the Nemotron lineage. Judge the architecture notes against a benchmark you trust — the people posting benchmarks this week have not been differentiating.

## Ask HN: What is the point of LICENCE in the AI age? — 200 points

**200 points** · 275 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50954030) · [HN discussion](https://news.ycombinator.com/item?id=50954030)

The question, verbatim: if every lab is blatantly ingesting human-produced knowledge regardless of licences, why should anyone respect any licence anymore? The answers divide into three camps. The compact legal camp: ingesting isn't infringement, weights aren't text, and a licence is copyright over an expression, not a claim on knowledge — an LLM that reads your repo and writes a fresh implementation produces something that may not be encumbered, the way the FSF reimplemented Unix commands. The reform camp: the purpose of copyright is to promote progress, and life+70 automatic monopolies aren't doing that while a model can compress a corpus. The doom camp: everything I wrote is closed now.

The most convincing comment is the smallest: an agent tells the developer it can't use a repo, the developer says "reimplement the same logic without copying", the agent says "yes, sure, I'll work on that". That's the entire argument in three lines. A licence that cannot bind the next model, and cannot distinguish learning from copying at any scale, is a social norm wearing a legal costume — and the thread's consensus is that the norm is eroding faster than the law is being rewritten.

## Also new, below the sections

- **[Cheapest/Fastest Uncensored DeepSeek v4.1 1214 Flash – 812 token/s](https://compute.cheap/models/deepseek-v4-1-flash)** · 467 points · 223 comments · [compute.cheap](https://compute.cheap/models/deepseek-v4-1-flash) — an inference price/throughput page for an abliterated DeepSeek V4.1 Flash, found in the date sweep rather than the ranked window. Its pitch is unit economics: $0.0938/M input, $0.003/M cached input, $0.375/M output, and a "real cost" of $0.0094/M assuming 95.2% cached traffic — next to a comparison table of five other uncensored providers, all priced higher. The "uncensored" modifier is over-represented in this week's top 200 for a reason nobody has to state.

## Still on the page

109 of the 200+ stories were already in the archive. 26 moved by 20 points or more and none lost points. Every repeat is below, sorted by movement:

| Story | Last | Dec 20 |
| --- | --- | --- |
| [Anthropic is becoming one of the greatest threats to scientific freedom](https://twitter.com/mark_k/status/2134189805395120497) | 1,505 (12-19) | 2,822 (+1,317) |
| [Tell HN: Opus 5.5 refuses to work on any “biology-adjacent” code](https://news.ycombinator.com/item?id=50968353) | 520 (12-19) | 1,771 (+1,251) |
| [MIT + NO CLAUDE License (MITNC-1.0)](https://github.com/the-shop/mitnc) | 1,298 (12-19) | 2,064 (+766) |
| [Wix refunded my com domain transfer, locked my account, and now claims ownership](https://news.ycombinator.com/item?id=50962809) | 957 (12-19) | 1,167 (+210) |
| [Self-hosting your own media considered harmful according to YouTube (2025)](https://www.jeffgeerling.com/blog/2025/self-hosting-your-own-media-considered-harmful-updated/) | 234 (12-19) | 338 (+104) |
| [Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research) | 710 (12-19) | 805 (+95) |
| [The wastefulness of tech](https://tadaima.bearblog.dev/buy-buy-buy-consume-consume-consume/) | 385 (12-19) | 455 (+70) |
| [Anna's Archive Torrent Swarm Triage](https://project-elyx.github.io/ATor/) | 1,422 (12-19) | 1,477 (+55) |
| [Internet Friends](https://xkcd.com/3338/) | 3,324 (12-19) | 3,369 (+45) |
| [Ask HN: How can one help improve open models?](https://news.ycombinator.com/item?id=50960937) | 392 (12-19) | 437 (+45) |
| [GTA VI Now Playable at 30 FPS on Linux](https://portwatch-vi.xyz/) | 677 (12-19) | 718 (+41) |
| [Former employees say OpenAI and Anthropic prioritized winning over safety](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety) | 308 (12-19) | 347 (+39) |
| [UWS woman still lives with 2 turtles she saved from soup in 1975](https://www.westsiderag.com/2026/12/07/uws-woman-saved-2-turtles-from-becoming-soup-at-citarella-in-1975-51-years-later-they-still-live-with-her) | 270 (12-19) | 305 (+35) |
| [Muse Glimmer 1.5](https://dev.meta.ai/models/muse-glimmer) | 731 (12-19) | 762 (+31) |
| [Gitlab.com now supports post-quantum SSH keys](https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/) | 281 (12-19) | 311 (+30) |
| [“Reject all” didn’t stop tracking on popular websites where the click worked](https://opendingo.com/research/2026-11-popular-websites) | 351 (12-19) | 380 (+29) |
| [Three bugs in Anthropic's verified Rattle parser](https://modulovalue.com/blog/bugs-in-a-verified-parser/) | 551 (12-19) | 579 (+28) |
| [Cyberpunk 2077 playable at 70fps on Linux on M5 Max MacBook](https://weirdware.io/aurora/cyberpunk-performance.html) | 413 (12-19) | 441 (+28) |
| [Own Your Phone](https://www.ownyourphone.org/) | 1,999 (12-19) | 2,026 (+27) |
| [The end of Anna's Archive](https://annas-archive.gl/) | 4,001 (12-19) | 4,027 (+26) |
| [Bongo Cat](https://bongo.cat/) | 396 (12-19) | 422 (+26) |
| [British tax agency was hacked and never told 8.5M people their data was stolen](https://therecord.media/british-tax-agency-hacked-and-never-told-victims) | 509 (12-19) | 532 (+23) |
| [IP address retention by ISPs approved in Germany](https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328) | 480 (12-19) | 503 (+23) |
| [The Missing IBM Slides](https://mylesmarino.com/posts/ibm) | 203 (12-19) | 226 (+23) |
| [Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) | 802 (12-19) | 824 (+22) |
| [Swarmholler: Search Anna's Archive and other book and paper catalogs offline](https://github.com/emberian/swarmholler) | 345 (12-19) | 366 (+21) |
| [Anthropic's Rattle Language](https://github.com/anthropics/rattle) | 789 (12-19) | 808 (+19) |
| [New versions of CockroachDB are going to be closed source](https://www.cockroachlabs.com/blog/source-code-protection/) | 441 (12-19) | 459 (+18) |
| [Everything Is Shit Now](https://enshittification.peng.ly/) | 826 (12-19) | 843 (+17) |
| [Ask HN: Should HN have its own /meet page?](https://news.ycombinator.com/item?id=50950472) | 367 (12-19) | 383 (+16) |
| [Mistral 5 Nano and Flash](https://mistral.ai/news/mistral-5/) | 1,674 (12-19) | 1,689 (+15) |
| [Luigi Mangione sentenced to 35 years in prison](https://www.reuters.com/legal/government/mangione-due-sentencing-health-insurance-ceo-killing-case-2026-12-18/) | 277 (12-19) | 292 (+15) |
| [Show HN: 107.9 tok/s on one RTX 3090 with Mistral 5 Nano (95B)](https://github.com/V3sr/chonk.cpp) | 406 (12-19) | 420 (+14) |
| [I don't want your Claude output](https://news.ycombinator.com/item?id=50927814) | 1,897 (12-19) | 1,910 (+13) |
| [Bill C-22's passage is a generational mistake](https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake) | 1,641 (12-19) | 1,654 (+13) |
| [The Hacker News community in your city](https://meet.hn) | 860 (12-19) | 873 (+13) |
| [Long Live Anna's Archive](https://murugappan.com/long-live-annas-archive/) | 1,271 (12-19) | 1,283 (+12) |
| [My first hardware project in Shenzhen](https://livingmechanisms.com/blog/piaf-in-shenzhen/) | 360 (12-19) | 372 (+12) |
| [NoModem – LTE on a $5 ESP32-S3: no modem chip, no SIM card](https://github.com/jonathanmuller/NoModem) | 712 (12-19) | 723 (+11) |
| [GPT‑Live‑1.2 with full-duplex video](https://openai.com/index/introducing-gpt-live-1-2/) | 468 (12-19) | 479 (+11) |
| [Immich v4.0](https://immich.app/blog/v4.0.0-release) | 342 (12-19) | 352 (+10) |
| [The Future of Libjpeg-Turbo](https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959) | 332 (12-19) | 342 (+10) |
| [Tell HN: Canada just passed privacy-destroying Bill C-22, companies are leaving](https://news.ycombinator.com/item?id=50927980) | 2,499 (12-19) | 2,508 (+9) |
| [Condemn Alpöge and Anthropic's anti-scientific behavior](https://proofsandprompts.com/2026/12/16/condemn-alpoge-and-anthropics-anti-scientific-behavior/) | 332 (12-19) | 341 (+9) |
| [Lies, damned lies, and AI benchmarks](https://hamel.dev/blog/posts/benchmarks/) | 542 (12-19) | 550 (+8) |
| [Run Gemma 4 faster on desktop with new LiteRT accelerators](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/) | 228 (12-19) | 236 (+8) |
| [Unshredding the Epstein Files](https://thijs.net/posts/epstein-files-unshredded) | 939 (12-19) | 946 (+7) |
| [I figured out how to handle cell phones in my classroom](https://jaywamsted.substack.com/p/i-dont-want-to-brag-but-i-solved) | 674 (12-19) | 681 (+7) |
| [Gmail "Send as" for third-party accounts is staying](https://support.google.com/mail/answer/17101213?hl=en) | 505 (12-19) | 512 (+7) |
| [Redis confirms GitHub breach: Hijacked accounts hit signing key](https://knoxcall.com/blog/article/redis-github-breach-package-signing-key) | 348 (12-19) | 355 (+7) |
| [Magnolia, a free post-quantum CA operated in Europe](https://blog.magnolia-ca.eu/hello/) | 546 (12-19) | 552 (+6) |
| [Hebrew Wikipedia's Erasure of Palestinians](https://www.tandfonline.com/doi/full/10.1080/14623528.2026.2774869) | 451 (12-19) | 457 (+6) |
| [The irony behind Anna's Archive shutdown](https://carette.xyz/posts/money_vs_justice/) | 300 (12-19) | 306 (+6) |
| [Open-source ~30 MB Go alternative to OpenAI Skydive](https://github.com/web-casa/divemakeup) | 293 (12-19) | 299 (+6) |
| [Mathocalypse Tracker](https://defensesindepth.bio/mathocalypse-tracker/) | 208 (12-19) | 214 (+6) |
| [Tell HN: Opus5.5 safeguards trigger when asking about Huawei GPU, local models](https://news.ycombinator.com/item?id=50933107) | 752 (12-19) | 757 (+5) |
| [Google Search now forcing login after 30 results](https://www.seroundtable.com/google-search-login-30-results-42783.html) | 575 (12-19) | 580 (+5) |
| [UK House of Lords to be scrapped in Burnham's 10-year plan](https://www.bbc.co.uk/news/live/c6n4e8gd77yrt) | 458 (12-19) | 463 (+5) |
| [AI was cheap until we couldn't work without it](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/) | 410 (12-19) | 415 (+5) |
| [We call upon Congress to protect open source and open-weight A.I.](https://openintelligence.foundation/protect-open-models/) | 1,239 (12-19) | 1,243 (+4) |
| [Goodbye Electron: Native desktop and web on Rune](https://opencode.ai/changelog/v2.6.0) | 1,032 (12-19) | 1,036 (+4) |
| [Ask HN: Google disabled my company's billing mail out of the blue](https://news.ycombinator.com/item?id=50936177) | 770 (12-19) | 774 (+4) |
| [Show HN: I'm 80 and built a wisdom playground with AI](https://wisdomtable.ai/) | 506 (12-19) | 510 (+4) |
| [Rtings discovers TV firmware mentioning their name, used to cheat during testing [video]](https://www.youtube.com/watch?v=1Lka-hNXP74) | 1,028 (12-19) | 1,031 (+3) |
| [Claude Conjectures](https://www.anthropic.com/conjectures) | 671 (12-19) | 674 (+3) |
| [Opensky – Open-source alternative to OpenAI Skydive](https://github.com/saadkamal/opensky) | 607 (12-19) | 610 (+3) |
| [Tapping Don't Allow did not stop an app from accessing camera in iOS](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) | 574 (12-19) | 577 (+3) |
| [Google suspended our whole GCP project on a suspected Gemini terms violation](https://canarics.com/blog/google-suspended-our-gcp-project) | 459 (12-19) | 462 (+3) |
| [Elliptic Curve Discrete Logarithms in L[1/2] Time](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) | 308 (12-19) | 311 (+3) |
| [TikTok Fined a Record $2B in Europe over 'Addictive Design'](https://www.nytimes.com/2026/12/17/business/tiktok-europe-fine-addictive-design.html) | 216 (12-19) | 219 (+3) |
| [AI undermines decades of research on effective problem solving](https://www.fast.ai/posts/2026-12-09-problem-finding/) | 629 (12-19) | 631 (+2) |
| [Reflections on xkcd's “Internet Friends”](https://www.standingpad.org/posts/2026/12/reflections-on-xkcd-s-internet-friends/) | 577 (12-19) | 579 (+2) |
| [Keycloak authentication bypass/account takeover vulnerability](https://nvd.nist.gov/vuln/detail/cve-2026-127227) | 473 (12-19) | 475 (+2) |
| [Contabo got pwned. How bad is it? They'd like to know too](https://chalmovsky.com/posts/contabo) | 326 (12-19) | 328 (+2) |
| [Decoupling the Unix Dynamic Linker from the C Library](https://arxiv.org/abs/2612.23815) | 245 (12-19) | 247 (+2) |
| [BX3D Engine for NES](https://www.bxfoundry.com/bx3d/) | 231 (12-19) | 233 (+2) |
| [Xorg-Server 26.1.0](https://lists.x.org/archives/xorg-announce/2026-December/003775.html) | 206 (12-19) | 208 (+2) |
| [Windscribe Is Leaving Canada](https://windscribe.com/blog/windscribe-is-leaving-canada/) | 893 (12-19) | 894 (+1) |
| [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) | 742 (12-19) | 743 (+1) |
| [Linux privilege escalation on every kernel from v4.20](https://seclists.org/oss-sec/2026/q4/1214) | 666 (12-19) | 667 (+1) |
| [Google to pay $1B, let schools opt out of AI mode in FTC settlement](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/) | 626 (12-19) | 627 (+1) |
| [Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) | 616 (12-19) | 617 (+1) |
| [1Password autofill leaked name, email and partial card numbers](https://www.terra.security/blog/1leak-1password-autofill-leak) | 572 (12-19) | 573 (+1) |
| [AI attack tools are making margin calls on tech debt](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/) | 524 (12-19) | 525 (+1) |
| [Micron and Apple expand partnership with American-made memory](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) | 522 (12-19) | 523 (+1) |
| [Volumetric clouds in WebGL 2, rendered in real time in the browser](https://cloud-lab-lovis.vercel.app) | 492 (12-19) | 493 (+1) |
| [Redis confirms breach: 8.4 MB of backups from 26 customer databases taken](https://redis.io/blog/security-incident-redis-development-systems-122026/) | 433 (12-19) | 434 (+1) |
| [Lutnick Demanded a 15% Stake in Samsung Before Last Year's U.S.-S.Korea Summit](https://www.ft.com/content/7113f4f7-7e41-493f-be6a-20a53878bc6b) | 431 (12-19) | 432 (+1) |
| [Pangram Bounty Claimed](https://www.pangram.com/blog/false-positive-bounty-update-2026) | 320 (12-19) | 321 (+1) |
| [Spotify Shocked to Learn Someone Else Distributing Music Without Paying Artists](https://bloatberg.com/2026/12/17/spotify-shocked-to-learn-someone-else-distributing-music-without-paying-artists) | 280 (12-19) | 281 (+1) |
| [New DeepSeek Flash beats Sonnet 5.5 and GPT-6 Astra on our coding benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark) | 238 (12-19) | 239 (+1) |
| [$799-a-month water heater uses two RTX 4090s to heat your shower and run AI](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html) | 222 (12-19) | 223 (+1) |
| [Hospital closures cut patient mortality by shifting patients to better hospitals](https://www.aeaweb.org/articles?id=10.1257/aer.20231366) | 221 (12-19) | 222 (+1) |
| [Ask HN: Anyone nervous we'll see an explosion in cyber attacks over Christmas?](https://news.ycombinator.com/item?id=50933620) | 220 (12-19) | 221 (+1) |
| [Formally Verifying Signal's Security at the Machine-Code Level](https://arxiv.org/abs/2612.26424) | 209 (12-19) | 210 (+1) |
| [Way faster lossless compression with LLMs](https://blog.voyageai.com/2026/12/15/way-faster-lossless-compression-with-llms/) | 203 (12-19) | 204 (+1) |
| [Bill C-22 creates the data target Ottawa's own threat assessment warns about](https://www.michaelgeist.ca/2026/12/lawful-access-vs-cyber-security-how-bill-c-22-creates-the-data-target-the-governments-own-threat-assessment-warns-about/) | 200 (12-19) | 201 (+1) |
| [Allstate has been attacked almost continuously by AI tools](https://www.allstate.com/serviceupdate) | 556 (12-19) | 556 (+0) |
| [Upcoming Critical PHP Security Release](https://www.php.net/archive/2026.php) | 374 (12-19) | 374 (+0) |
| [Gemini Live 1 and Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) | 362 (12-19) | 362 (+0) |
| [North Korea behind 83% of global crypto theft in 2026, report says](https://www.upi.com/Top_News/World-News/2026/12/16/North-Korea-crypto-theft-2026-83-percent-hacking-Binance/8841797409775/) | 341 (12-19) | 341 (+0) |
| [What's using all my System Data on iOS?](https://sebastian.io/blog/tracking-ios-storage-system-data) | 314 (12-19) | 314 (+0) |
| [Ubiquiti Introduces UniFi Remote and Hardware KVM](https://blog.ui.com/article/introducing-unifi-remote) | 307 (12-19) | 307 (+0) |
| [PgBouncer 1.26.2 fixes 10 CVEs, including login with the password 'MD5'](https://www.pgbouncer.org/changelog.html#pgbouncer-126x) | 295 (12-19) | 295 (+0) |
| [Evolving a Coding Font for Astigmatism](https://healeycodes.com/evolving-a-coding-font-for-astigmatism) | 288 (12-19) | 288 (+0) |
| [CVE-2026-128988: PHP shell escaping bypass legacy charsets – command injection](https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp) | 257 (12-19) | 257 (+0) |
| [USB Lidar](https://github.com/RemiFM/USB-LiDAR-VL53L9) | 241 (12-19) | 241 (+0) |
| [Muse Ember 1.1](https://dev.meta.ai/models/muse-ember) | 227 (12-19) | 227 (+0) |
| [Go 1.28 Release Candidate is released](https://go.dev/doc/go1.28) | 225 (12-19) | 225 (+0) |

## Throughline

The Anthropic story is no longer an argument about policy, it's a supply chain being built around a refusal. Blocklist repo, second licence, cancellation ledger, per-task price teardown, and a parody bot that refuses everything — five different people independently priced the same decision and all came up with "this is expensive". The most interesting dissents are the ones inside the labs' own logic: Hotz arguing that a quiet restriction would have worked and the loud one is marketing, and the "already too late" crowd saying the weight of open models will pass the restricted ones within a release cycle. Nobody on the page is defending the policy on the merits. The only remaining argument is whether the outrage helps or hurts the people who caused it.

The second thread is unit economics eating the software business. Anthropic's cost per task at 4.3× for 0.74 points; Mistral and NVIDIA pretraining jointly on 422B parameters with 24B active; DeepSeek abliterated at under a cent per million tokens; a $799/month water heater that heats water with two 4090s because the heat is free if you're already renting the GPUs; FLAME getting 128k quality at 96k out of a 1990s encoder with AI-written patches. Hotz's deflation thesis is the extreme version, but every story in that list is deflation observed, not predicted. Asset-light IP-heavy businesses are the collateral, and the one business model that won't be hedged by licensing is the one that just tried to license its way out.

And the institutions are the third thread. Federal researchers found PFAS in cattle nearly twenty years ago and the data stayed out of public view to protect the industry. Flock's audit logs were the only defence against two years of stalking and the alleged workaround was typing a fake report number. 1Password's release path let an unreviewed tag go live for 24 minutes. Cloudflare's bot defence treats a hardened Firefox as a threat. The optimists in the thread: a blind programmer who hears indentation, a town of 90,000 that built 15,000 pages of its own history, a scrollytelling piece that makes you do the task. The pattern is that the human-scale stuff holds up and the institutional layer is where the rot is — and this week it was mostly the institutional layer.
