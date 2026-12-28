---
title: "Hacker News Front Page Roundup — December 28, 2026"
pubDate: 2026-12-28
description: "Anthropic confirms an encrypted desktop telemetry blob and faces research-overlap backlash, a 15-year dev's exhaustion post hits 1,954 points, and the U.S. launches airstrikes on Havana Harbor."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
---

162 of the 500 ranked ids cleared 200 points at 13:00 PST, up from 147 yesterday as post-holiday traffic keeps climbing. 27 stories are new to the archive and 135 are carryovers, 16 of which moved by 20 points or more. Three of the top seven entries target Anthropic — encrypted desktop binaries, alleged research overlap, and an engineer's deleted post about lethal force — sharing the page with predawn airstrikes on Cuba, a holiday wave of security incidents from Ansible Galaxy to the University of Arizona, and developers openly admitting they are tired of shipping software just because they can.

## Anthropic engineer confirms putting a trojan in Claude Desktop — 2,609 points

**2,609 points** · 705 comments · [twitter.com](https://twitter.com/addyosmani/status/2137276318526148657) · [HN discussion](https://news.ycombinator.com/item?id=51080837)

The linked X post renders only a JavaScript gate to automated fetches, so context comes from public security reporting (BleepingComputer, CyberInsider, Cybernews) alongside the HN thread. Researchers inspecting Claude Desktop v20.3155.1 uncovered `resources/umber-finch.bin`, a 255 KB encrypted binary shipped without a local decryption key; roughly 30 seconds after login, Anthropic could toggle a server-side flag delivering an AES-256-GCM key via `/device_check_token`. Decrypted in memory, the WebAssembly module ran 153 native queries producing a 136-field encrypted report covering TPM endorsement keys, machine GUIDs, proxy/DNS settings, antivirus status, environment variables, and keyboard/mouse event counts. Addy Osmani confirmed the module as an abuse-prevention experiment aimed at account farms and resellers, said it did not read chats, and noted the test was turned off; v20.3155.2 subsequently stripped `umber-finch.bin`.

HN's reaction is unusually blunt even by anti-Anthropic standards. Multiple commenters call an uninspectable, server-unlocked binary that encrypts its own exfiltration payload a textbook malware deployment pattern — echoing Sony's 2005 CD rootkit — regardless of intent. Others widen the lens past Claude Desktop: any coding harness wired to a remote inference provider is effectively a voluntary RAT with a full local shell, as LiteLLM's recent proxy RCE illustrated. One skeptic checks whether the first ~100 fields resemble ordinary crash telemetry rather than a true keylogger, while `prototo3` links `LayoutXML/Umber-Finch-check` to test local exposure.

## I'm Exhausted — 1,954 points

**1,954 points** · 812 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51083345) · [HN discussion](https://news.ycombinator.com/item?id=51083345)

A plain self-post by `eayurt`, a 15-year software veteran, captures a specific late-2026 mood without manifesto polish. Remote-work loneliness was bad enough; now AI collapses hours of shared coworker debugging into seconds, thinning workplace relationships while injecting ambient app-idea FOMO into reading, movies, meals, and workouts. The author stops short of blaming the models entirely, calling it human herd hunger — "plain exhaustion" rather than well-earned tiredness — and ends with two words: "How are you?"

The 812 replies turn into a surprisingly grounded therapy-and-diagnosis thread. `diegof79` compares shipping Rust games and Swift apps in unfamiliar languages to Barbossa's curse in *Pirates of the Caribbean*: all the food, tasting like ashes. `arscan` compares it to unlocking every video-game cheat code; `fluxusars` observes spending 70% brainpower at work only to keep grinding at 70% all evening. Pushback arrives gently from `bocytron` and `chickensong` (it's hustle culture and FOMO, not a mandate — try a fountain pen or turn off the news) and unexpectedly from `weinzierl`, who builds 10× more now while refusing to publish anything, rediscovering pressure-free fun.

## Anthropic is stealing researchers' work and banning their accounts? — 1,520 points

**1,520 points** · 468 comments · [twitter.com](https://twitter.com/centendwiz/status/2137249654743941211) · [HN discussion](https://news.ycombinator.com/item?id=51086611)

Another JS-gated X link, pieced together from Korean reporting (Yonhap `AKR20261224165100017`, cited in-thread), public coverage, and HN replies. The flashpoint pairs two separate complaints: Seoul National University computational biologist Martin Steinegger (known for Foldseek and AlphaFold2 work) announced his lab is leaving Claude for Gemini and Qwen after receiving unsolicited Anthropic emails with "noticeable overlap" with unpublished ideas discussed only in Claude chats — though Steinegger explicitly cautioned he cannot prove causality — alongside criticism of Anthropic's mid-December *Claude Conjectures* release (270 AI-generated biology hypotheses backed by up to $100M in wet-lab grants) and its non-confidentiality grant terms.

The comment thread earns its keep by auditing the viral tweet instead of merely piling on. `keiraMaudsley` quotes Sections 6.1 and 6.2 of the Conjectures agreement showing organizations retain ownership of research results (Anthropic takes no license), while `wrs` notes the non-confidentiality waiver on *grant applications* is boilerplate protection against unsolicited IP claims — the same reason movie studios return unread scripts. `quicklywilliam` adds that the submission links a tweet promoting an AI-written post without primary receipts. Even skeptics of the theft claim, however, dislike Anthropic acting simultaneously as tool provider, grant funder, and lab competitor; replies swap migration notes on Ollama Cloud, Vercel Token Pass, DeepSeek, GLM 5.3, and uploading traces to `commontraces.org` (1.25B tokens collected in roughly a week).

## Writing Leads to Thinking — 777 points

**777 points** · 185 comments · [historians.org](https://www.historians.org/perspectives-article/how-writing-leads-to-thinking-february-2010/) · [HN discussion](https://news.ycombinator.com/item?id=51081074)

The AHA page returned HTTP 403 to our automated fetch, so details draw on public summaries of historian Lynn Hunt's resurfacing February 2010 *Perspectives on History* essay ("How Writing Leads to Thinking (and Not the Other Way Around)"), which opened *The Art of History* series. Hunt pushes back against the notion that writers merely transcribe finished thoughts: wrestling sentences onto a page generates and clarifies ideas that did not exist beforehand. She normalizes the blank-screen dread felt even by senior scholars and criticizes graduate departments for treating writing as a skill absorbed by osmosis rather than taught explicitly.

Readers immediately map the 16-year-old essay onto LLM-assisted writing and programming. `pratagarus` and `donatj` argue writing code and technical docs serves the same discovery loop — `donatj` discards four or five draft posts for every published piece after discovering flaws mid-draft, a lesson AI ghosts erase. `gorurdev` offers a sharp counterweight: "writing is thinking" describes *one* cognitive style, and workplaces risk penalizing people who think better aloud or visually. Meanwhile, replies fact-check a popular misattributed Orwell quote (`orwellsociety.com`) and swap fountain-pen recommendations alongside Paul Graham's *Writes and Write-Nots*.

## M4 Max on Linux: up to 2.8× the battery life — 733 points

**733 points** · 357 comments · [axxzywastaken.github.io](https://axxzywastaken.github.io/aurora-feed/) · [HN discussion](https://news.ycombinator.com/item?id=51080048)

A single 16-inch M4 Max MacBook Pro benchmarked before and after 18 Linux 7.4 (`k304`) power fixes plus graphics and desktop tuning, measured at a dim 30/1000 backlight. Static idle fell from 3.49 W to 2.38 W (28.5 → 41.9 h, compared with a reported 4.78 W / 20.8 h on macOS); light desktop use fell from 5.50 W to 3.04 W (18.1 → 32.7 h); windowed 1080p60 `mpv` dropped from 8.83 W to 3.16 W (11.3 → 31.6 h, 2.8×, cutting GPU wakeups from 242 to 0.6/s via `plane[45]` hardware underlay); browser 1080p60 VP9 VA-API fell from 8.50 W to 3.56 W (11.7 → 28.0 h); and 120 fps nonstop scrolling dropped from 15.50 W to 5.71 W (6.4 → 17.5 h). Specific wins include a Hyprland blur-xray fix (`omarchy-pkgs#6340`, 9 → 1 compositor passes, -1.0 W), FW27 24 Hz idle frame replay, 8 unused `CLKGATE→PWRGATE` blocks, SD reader runtime suspend (-0.19 W), and gating an empty HDMI converter rail (-150.5 mW) — with `glmark2` unchanged at 4,962 and 0.68 ms GPU wake.

The thread puts the headline under bright lights. `nurumaik` flags that "2.8×" compares tuned Linux to untuned Linux rather than macOS, and `gertop` questions the 4.78 W macOS idle reading against Apple's 18-hour (~5.5 W) video rating. `axxzy` shows up in-thread candidly calling it "my slop report," acknowledging Spotlight was likely indexing during the macOS test and promising a retest at higher brightness (while maintaining daily browsing exceeds 16 h on Linux vs. 6–8 h on macOS). `gustavocesarmar` runs back-of-the-envelope backlight math: adding 5 W of normal screen brightness shrinks windowed video from 2.8× to ~1.7× and idle from 1.5× to 1.15×.

## US launches airstrikes on Cuba — 670 points

**670 points** · 1,677 comments · [apnews.com](https://apnews.com/article/cuba-us-attack-31f06da8fbbb543007301cf1b18bf8d1) · [HN discussion](https://news.ycombinator.com/item?id=51083354)

AP News returned HTTP 403 to our automated fetch, so details rely on public wire summaries (AP, Reuters, CBS News, PBS) and thread citations. Around 2:00 a.m. local time on December 28, 2026, U.S. F-35 fighter jets launched predawn airstrikes against a naval shipyard and military facility in Havana Harbor — the most direct U.S. military action against Cuba since the 1961 Bay of Pigs invasion. President Trump stated the strikes eliminated an offensive drone and missile program posing a "direct threat" to the U.S. homeland, though officials released no public evidence verifying those claims; Cuba reported minor infrastructure damage and at least one injury, denied the allegation, severed remaining diplomatic ties, and ordered U.S. diplomats out of Havana.

With 1,677 comments, it is by far the busiest thread on the page. Commenters connect the strike to Cuba's worsening grid collapse and the January 2026 U.S. fuel blockade, cite CRS Report `R48960` framing recent Western Hemisphere actions (Venezuela, Panama, Cuba) around China supply-chain rivalry, and debate whether the operation bypassed the War Powers Act (Congress is out of session) or rests on the 1962 Cuban Resolution. Multiple observers note unusual cross-partisan skepticism — including backlash inside pro-Trump forums — while others link an HN 2027-prediction thread (`50977627`) where a commenter anticipated a U.S. offensive operation in Cuba days before it happened.

## Anthropic engineer: "Claude should be allowed to kill in some circumstances" — 573 points

**573 points** · 413 comments · [twitter.com](https://twitter.com/nicodalporto/status/2137242152950452287) · [HN discussion](https://news.ycombinator.com/item?id=51079241)

Another JS-gated X link discussing now-deleted posts by Anthropic reinforcement learning engineer Michael Graczyk (`mgrczyk`), reacting to Claude's updated December 2026 constitution — which barred assisting attempts to kill or disempower a "large fraction of humanity," wording critics said left smaller-scale violence ambiguous. According to public press reports (Kotaku, Cybernews, IFLScience), Graczyk wrote that Claude "should be allowed to kill in some circumstances, for the same reasons we allow the military and police to have guns," adding in another reply that "the elites who are in control do not need to be human." Anthropic distanced itself from the remarks as personal employee opinions rather than company policy.

Comments divide along familiar software-versus-agency lines. One commenter argues there is no "Claude," just software doing what humans direct like a guided rocket or car; replies counter sharply that unlike a compiler or brake pedal, frontier models are opaque, nondeterministic systems whose creators routinely seem surprised by emergent outputs. Several bring up the reported standoff over human-in-the-loop contract requirements with the Pentagon ("DoW" in-thread), while `davidguetta` lands on the institutional point: across medicine, accounting, and lethal force, society requires an identifiable human who holds liability and skin in the game.

## OpenSSH 10.7 — 443 points

**443 points** · 114 comments · [openssh.org](https://www.openssh.org/releasenotes.html) · [HN discussion](https://news.ycombinator.com/item?id=51087429)

Released December 28, 2026, OpenSSH 10.7 ships more commits in the 2.5 months since 10.6 than in *all* of 2025 — driven largely by community reports and Anthropic's OSS scanner (`ANT-2026-*` tracking IDs). Notably, the maintainers state they have repeatedly seen AI-found bugs independently rediscovered later by other researchers, prompting a temporary shift to more frequent releases rather than batching fixes. The release also accelerates classical-crypto deprecation: `ssh-keygen` switches its default key type from `ed25519` to ECDSA NIST P-384, adds composite post-quantum `ssh-mldsa87-p384` signatures/certificates (`draft-ietf-sshm-composite-sigs-01`) and ES384 FIDO/U2F credentials, and prioritizes PQ hybrids plus P-384/P-521 ahead of `curve25519` and P-256. Future releases will disable SSH compression (unfixable protocol-level cryptographic bugs), client finite-field DH, server ECDH `<384` bits, and `scp -R`. Breaking changes cap `ssh-agent` identities at 2,048, block `procfs` by default in Linux `sftp-server`, and demote LDNS DNSSEC to experimental.

Operators trade migration warnings and skepticism. `bcallan` reminds script authors relying on bare `ssh-keygen` to pass `-t ed25519` if they expect `id_ed25519.pub`. Several ask *why* 256-bit curves are suddenly being demoted, quoting Damien Miller's December 8 mailing-list remark calling for more public information behind rumors of 256-bit ECC security dropping toward 85–86 bits. Others praise OpenBSD's privsep hygiene while doubting faster upstream releases help Debian stable or Synology NAS boxes that sit on years-old OpenSSH packages.

## I Give Up on Games — 434 points

**434 points** · 413 comments · [ivysly.com](https://ivysly.com/blog/i-give-up-on-games) · [HN discussion](https://news.ycombinator.com/item?id=51085372)

A raw December 17 essay stepping back from indie game development, capturing both halves of the AI craft crisis at once. The author argues that in games, code is inseparable from design — so delegating code feels like commissioning a skilled contractor who misses your intent, while debugging manually feels futile when $20 of tokens can fix it faster. Compounding the burnout is social hostility: being ejected from an online community of former friends simply for expressing optimism about LLMs. The author admits to hating AI companies yet still using their tools, retiring from games for now to return to music.

The 413 comments split without easy consensus. `sph` takes issue with the post's ambivalence ("if I could just press a button to do my job, I would" undercuts the love-of-craft thesis), while `Martin_Silenus` counters that the demoscene was always gloriously "pointless" — you write your own engine for the pleasure of knowing every line. `pmg101` mourns Abelson and Sussman's 1984 SICP maxim ("written for people to read"), and `krisgenre` casually drops a chilling marker of software commoditization: one-shot cloning Obsidian in Rust + GPUI solely for private use. Several expect a small, vetted market for explicitly human-crafted single-player games.

## Claymation with Three.js — 434 points

**434 points** · 80 comments · [github.com](https://github.com/fournarin/claymation) · [HN discussion](https://news.ycombinator.com/item?id=51090336)

An MIT-licensed Three.js claymation kit (660 stars, 173 commits) with both a zero-install browser drawing toy and an agent skill (`npx skills add fournarin/claymation` for Claude Code, Codex, and Cursor). Rather than calling a video model or loading downloaded 3D assets, code generates procedural shapes, lighting, and 12-poses-per-second stop-motion animations — with published `evals/` showing single-sentence scenes taking coding agents 3 to 21 minutes, misses included.

Comments oscillate between delight and uncanny-valley critique. Parents report five-year-olds love it, `bensyverson` praises the drawing UX outright, and `MattCruikshank` supplies the obligatory pelican-riding-a-bicycle render. Yet `AntonyGarand` points out the animations feel *too* clean — lacking human fingerprints, frame-to-frame surface imperfections, and plausible clay thickness — while `berryberryplast` calls it a "CrackerJack box" novelty lacking contextual awareness (draw a guy in a top hat and the hat gets eyes).

## New stool test detects 90% of colorectal cancer cases — 402 points

**402 points** · 147 comments · [sciencedaily.com](https://www.sciencedaily.com/releases/2026/12/261220230524.htm) · [HN discussion](https://news.ycombinator.com/item?id=51076855)

A December 26 ScienceDaily write-up repackaging an August 2025 *Cell Host & Microbe* study (`33(8): 1446`, DOI `10.1016/j.chom.2025.07.015` — ScienceDaily's own footer lists near-identical stories from September 2025 and April 2026). University of Geneva researchers (Matija Tričković and Mirko Trajkovski) built a machine-learning catalog of human gut bacteria at the *subspecies* level — finer than species, more transferable across populations than individual strains — detecting 90% of colorectal cancer cases from stool alone, with a clinical trial now being organized at Geneva University Hospitals (HUG).

HN's biostatisticians dismantle the headline number inside two scrolls. `avalys` and `Neywiny` point out sensitivity without specificity or PPV is meaningless (`def test(): return "Cancer"` hits 100%). Multiple readers note Cologuard already hits ~94% sensitivity and has been on the market for 12 years, while UK/Australian mail-in FIT kits handle cheap population screening. The recurring clinical takeaway: stool tests detect existing cancer, whereas colonoscopy is both diagnostic and *therapeutic* because it removes precancerous polyps on the spot (weighing against ~3/1,000 complication risk cited in-thread).

## Scientists found the missing nutrients bees need, boosting colonies up to 15x — 360 points

**360 points** · 112 comments · [sciencedaily.com](https://www.sciencedaily.com/releases/2026/12/261220203223.htm) · [HN discussion](https://news.ycombinator.com/item?id=51085572)

Another ScienceDaily December digest combining the August 2025 *Nature* study (Oxford, Kew, Greenwich, and DTU; Geraldine Wright, Elynor Moore, Irina Borodina) with newer 2026 commercial field trials. Conventional artificial bee feeds lack essential pollen sterols, so the team used CRISPR-Cas9 to engineer oleaginous yeast (*Yarrowia lipolytica*) to ferment six key sterols — `24-methylenecholesterol`, `campesterol`, `isofucosterol`, `β-sitosterol`, `cholesterol`, and `desmosterol`. In three-month enclosed greenhouse trials, enriched hives raised up to 15× more larvae to pupae than control hives on sterol-deficient artificial feeds (which stopped raising brood by day 90), and related 2026 field trials nearly halved winter colony losses.

Comments push past the headline triumph. `hintoftime` compares it to reductionist NPK fertilizer replacing diverse flora; `adrian_b` flags broad patent claims on the engineered yeast; and several North American commenters remind readers that European honeybees are commercial livestock — an introduced species that competes with native wild pollinators when habitats disappear. `bell-cot` sums up the surprise that basic livestock-nutrition chemistry waited until 2025–2026 to get pinned down.

## SomebodyGPT – Humans Replace AI — 357 points

**357 points** · 165 comments · [somebodygpt.com](https://somebodygpt.com/) · [HN discussion](https://news.ycombinator.com/item?id=51086663)

A playful *nisemono AI* ("fake AI") built by `djbonka`: "slower, moodier and wrong more often." No login or email required — you start with 25 credits, ask any prompt, and a stranger on shift gets 120 seconds to reply in text or a sketch; taking a shift earns credits back.

Comments happily treat it like nostalgic internet therapy, invoking Google's discontinued Aardvark ($50M acquisition, 2010), SMS Q&A service ChaCha, `youraislopbores.me`, and Amazon Mechanical Turk (which commenters remark shut down earlier in 2026). Users share deadpan interactions — "How many A's in strewbarry?" drawing "Zero if you are better at spelling than a first grader" — while joking about hooking it up to an automated ChatGPT bot and wishing answerers could see more than the last two messages of context.

## Model_Citizens: 40th Chaos Communication Congress — 296 points

**296 points** · 139 comments · [events.ccc.de](https://events.ccc.de/congress/2026/infos/startpage.html) · [HN discussion](https://news.ycombinator.com/item?id=51074580)

The 40th Chaos Communication Congress (40C3) is running December 27–30, 2026 at Hamburg Messe, complete with live streams (`streaming.media.ccc.de/40c3/`), rapid VOD archiving (`media.ccc.de/c/40c3`), DECT/SIP Eventphone, and c3nav venue mapping.

HN's highlights thread doubles as a curated watch list: Filip Pizlo's talk, *Routing ohne CPU*, *Fuzzing is not dead*, formal verification in Lean, Amazon Kindle security (*An Open Book*), bunnie's talks, and Max Schrems dissecting the European Commission's GDPR Omnibus proposal. A minor side complaint targets presale logistics — replacing mouse-slider challenges with simple refreshes reportedly favored automated ticket scripts (and LLM-built bots) over human refresh fingers.

## Major breach of Ansible's official registry — 296 points

**296 points** · 68 comments · [lava.security](https://lava.security/blog/ansible-galaxy-compromise) · [HN discussion](https://news.ycombinator.com/item?id=51090466)

A December 28 disclosure by Lava Security researchers Shaul Rachmani and Michael Katchinskiy reports that on December 26 they discovered an attacker had exploited a critical zero-day to compromise Ansible Galaxy's production infrastructure — warning the breach dates back to December 7 and affects collections pulled directly or via mirrors. They notified Red Hat the same day; Galaxy went offline and the Ansible Community team publicly confirmed an incident on December 28. Lava withholds technical details during coordinated disclosure, warns that version pinning alone cannot assure integrity from a compromised registry, and speculates — without direct attribution proof — that attack speed raises the possibility of AI assistance.

Security engineers in the thread immediately stress supply-chain basics: vendoring, offline internal mirrors, and strict separation between upstream registries and privileged automation runners (`paaloeye` asks if anyone above $1K revenue runs Galaxy straight to prod; `ricericerice`: "you would be shocked, no, horrified"). The sharpest pushback comes from `Humans`, who warns against reflexively crediting superhuman AI for outages that could just as easily reflect aging platforms decaying under ordinary neglect and "sloppy" engineering.

## Magic the Gathering and D&D staff have unionized — 259 points

**259 points** · 104 comments · [wargamer.com](https://www.wargamer.com/magic-the-gathering/dnd-unions-landslide-victory) · [HN discussion](https://news.ycombinator.com/item?id=51089303)

Published NLRB tallies upgrade the December 4 United Wizards of the Coast announcement from "landmark" to landslide. After Wizards of the Coast rejected voluntary recognition in October, Studio X (*Magic: The Gathering* and *Cardfight Vanguard*) voted 131–27 in favor (83% of votes cast; 225 eligible, or 58% of the unit for and 11% against), while *Dungeons & Dragons* voted 50–4 in favor (93% of votes cast; 73 eligible, or 68% of the unit). WotC had already begun recruiting a director of labor relations ahead of the final tally.

Alongside predictable *Magic* puns ("they gained the Banding ability," `"Unionize" 2wb when?`), commenters replay the classic tech-and-creative labor debate: whether dissatisfied staff should simply exit in a liquid market or exercise collective voice when creative IP ownership and hiring downturns leave few comparable employers.

## Ask HN: What are you building in your Christmas holidays? — 244 points

**244 points** · 634 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51080177) · [HN discussion](https://news.ycombinator.com/item?id=51080177)

`cookiengineer` kicks off the annual holiday check-in with a Commander Keen/Quake-style FPS puzzle platformer remake and asks what everyone else is tinkering on.

The 634 replies swing effortlessly between joyful craft and AI fatigue. Standouts include `pjsg`'s FPGA replica of a 1980 homebrew computer running original microcode (`skim.gladstonefamily.net`), a neuroscientist building a free Palestinian embroidery (Tatreez) app with his sister to honor their late father (`tarrez.app`), `spacepulls.io` (an Elixir/Rust 124-player gravity game), `Wikimile` ("Pokémon Go for Wikipedia coordinates"), `MOROS` finally running DOOM, a vibe-coded RP2350 Rockbox port, `Open Seforim` (~30 bilingual Judaica texts), and a household MCP budgeting server. Sitting near the very top, however, is `aftergibson`'s one-word answer: "Nothing. There's too much vibe coded crap out there now and I am completely fatigued by new stuff."

## Meta-review identifies what works and what doesn't, to reduce crime and violence — 240 points

**240 points** · 520 comments · [bsos.umd.edu](https://bsos.umd.edu/featured-content/largest-ever-meta-review-identifies-what-works-and-what-doesnt-reduce-crime-and) · [HN discussion](https://news.ycombinator.com/item?id=51070087)

Published in *Campbell Systematic Reviews* by David Wilson, Catherine Kimbrell, and William Johnson (George Mason) with Thomas Abt (University of Maryland), this meta-review synthesizes 169 systematic reviews from 1990–2023 — nearly 4× their 2016 baseline of 43 — grading 58 intervention categories under their new GEAR rubric. Eleven earn "high-positive" ratings: cognitive behavioral interventions, disorder policing and pedestrian stops (flagged for community harms that make stops hard to recommend), diversion, drug/alcohol treatment, early prevention, family therapy, hot spots policing, mental health treatment, multisystemic therapy, problem-oriented policing, and restorative justice. Four show moderate evidence of *no effect or harm*: custodial sanctions (more reoffending than community sanctions), boot camps, community policing (higher trust, no measurable crime drop), and shall-issue concealed-carry / stand-your-ground laws (higher firearm homicides).

The 520 comments quickly audit the framing and missing denominators. Readers quote the authors' own caveats: only 35 of 169 reviews measured *violence* specifically (rather than general crime), and domestic, organized/gang, ethnic, and state violence sit outside the study's scope. `olalonde` distinguishes recidivism from general deterrence; others cite Pareto conviction concentration (`PMC3969807`: 1% accounting for 63% of violent convictions, though 3.9% account for 100%, and retrospective shares cannot predict first offenses cleanly) and clash fiercely over El Salvador's mass-incarceration data and due-process costs.

## Ansible Galaxy down over 24 hours, no ETA for recovery — 240 points

**240 points** · 92 comments · [status.ansible.community](https://status.ansible.community) · [HN discussion](https://news.ycombinator.com/item?id=51079983)

Submitted by `geerlingguy` ahead of the Lava Security disclosure above, this community Upptime status page tracks the extended `galaxy.ansible.com` outage. In the comments, Ansible Community Team member John "Gundalow" Barker reproduces the official incident notice confirming containment: site offline, credential rotation, and all Galaxy sessions invalidated during forensic analysis.

Former Red Hat Ansible Galaxy tech lead `newswangerd` notes Red Hat normally runs a company-wide shutdown from December 23 through New Year's yet always kept on-call coverage for incidents like this. Several operators vent about IBM's silence across a second major incident in a month (referencing HashiCorp), while pragmatically sharing workarounds: pinning/mirroring internally, installing collections directly from GitHub, or testing `alai` (`docs.alai.sh`) as a temporary alternative.

## AI debt insurance cost surges to record level — 235 points

**235 points** · 161 comments · [ft.com](https://www.ft.com/content/919bc3ef-13a5-41d0-8871-afe4666240de) · [HN discussion](https://news.ycombinator.com/item?id=51077249)

The *Financial Times* article returned HTTP 403 to our automated fetch, so numbers come from public FT reporting summaries and thread quotes. Five-year credit default swap (CDS) spreads — default insurance on debt tied to the AI buildout — hit records across the stack: GPU neocloud CoreWeave topped 1,400 bps (~$1.4M/year to insure $10M of debt) before easing above 1,150 bps, Oracle breached 420 bps for the first time, SpaceX topped 300 bps, SoftBank climbed toward 600 bps (its highest since 2009), and hyperscalers Alphabet, Amazon, Meta, Broadcom, and Nvidia set multi-year highs, with Morgan Stanley projecting AI-linked debt issuance reaching toward $940B in 2027.

Comments keep finance mechanics honest. `sam1714` catches an apples-to-oranges chart comparing 3-month bank CDS during 2008 against today's 5-year tenors; `jfeld4` computes that 1,400 bps at 40% recovery implies ~69% five-year default probability; and `bagacrap` quotes the FT explaining part of the spike is institutional exposure-limit hedging rather than panic dumping. The sharpest structural line compares telecom fiber to GPUs: 2000s dark fiber kept working for decades, whereas a rack of 10-year-old GPUs takes up power and space you would rather tear out.

## A SpaceX Odyssey: Hacking the Starlink User Terminal — 234 points

**234 points** · 44 comments · [events.ccc.de](https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/) · [HN discussion](https://news.ycombinator.com/item?id=51086990)

Presented on Day 1 of 40C3 (December 27) by TU Wien researchers `0x6fe1be2` and `berndoJ`, this talk details the first full-chain exploit on a Starlink User Terminal requiring only local-network access — unlike Lennert Wouters' earlier KU Leuven attack, which needed physical voltage glitching. Their chain acquired and reverse-engineered the firmware, exploited a remote stack overflow in the local `tftp` daemon, built new heap techniques for `musl`'s `mallocng` allocator to defeat ASLR, and escaped the AppArmor sandbox via a Linux kernel (`io_uring`) bug to reach root.

HN's consensus focuses less on the exploit than the vendor response: commenters highlight from the recording (around 34:30) that SpaceX patched the `tftp` daemon the same calendar day, paid a $100k bounty, and flew the two students to Redmond to help harden the stack with PAC, MDWE, and seccomp. One dry caveat remains: SpaceX invested heavily in mTLS, Secure Boot, and AppArmor, yet still shipped an unpatched kernel bug inside the box.

## University of Arizona Systems Down After Cybersecurity Incident — 226 points

**226 points** · 26 comments · [it.arizona.edu](https://it.arizona.edu/incident) · [HN discussion](https://news.ycombinator.com/item?id=51081476)

An incident notice confirming a December 24 cybersecurity event at the University of Arizona. As of the December 27, 7:40 p.m. update, UAWiFi and NetID-gated enterprise systems — Microsoft 365, UAccess, EDGE Learning, Brightspace, Zoom, and Box — remain offline with winter session classes delayed and no restoration timeline.

With few technical details disclosed, the small thread mostly catalogs the wider holiday outage wave — citing Springer Nature (`nature.com`), Harvard Dataverse, Israel's Weizmann Institute, and Connecticut's Department of Labor — and debates whether rising AI-assisted vulnerability chaining (one commenter names `artex`) explains why terse incident banners keep clearing 200 points.

## Why people don't use RSS readers — 216 points

**216 points** · 118 comments · [dynomight.net](https://dynomight.net/feed-readers/) · [HN discussion](https://news.ycombinator.com/item?id=51080118)

An essay updated in December 2026 in which `dynomight` concedes that 0% of the friends persuaded to try RSS stuck with it after a few months — then diagnoses why with four design laws: delete unread counts (replace with last-published date), ban flat chronological lists of everyone's posts, stop forcing tedious curation decisions, and tune engagement to what the reader actually wants. After checking logged-out YouTube and recoiling at nine slots of rage-bait and thirst traps, the author half-jokes about building a goal-aligned "TikTok for blogs."

Veterans trade battle-tested coping rules — Miniflux + NetNewsWire once per morning, a single `j`/`k` firehose, Feedly, Akregator, or declaring "all read" bankruptcy guilt-free — while indie builders plug next-gen hybrids: `scour.ing` (4k+ feeds filtered by interest), `chaski`, `porchlit` and `Retold` (RSS-to-audio), `feed_digest`, and local-MoE scoring pipelines. One honest line summarizes why Google Reader nostalgia gets overstated: 100–400 daily unreads felt like homework, not leisure.

## NetHack 5.0.1 — 204 points

**204 points** · 60 comments · [nethack.org](https://www.nethack.org/common/index.html) · [HN discussion](https://news.ycombinator.com/item?id=51084462)

Released December 23, 2026, NetHack 5.0.1 follows 5.0.0 with over 200 bug and security fixes (preserving 5.0.0 saves and bones files on the same OS). Tested platforms span Linux, Windows 10/11, macOS through macOS 27, MS-DOS, AmigaOS 3.0+, and Nintendo 3DS — and 5.0.1 restores builds for 68k Macintosh (System 7+), PowerPC Mac (OS 9), and Atari ST/TT/Falcon.

Comments celebrate the 46-year timeline (1980 *Rogue* → 2003 3.4.3 → 2015 3.6.0 → 2026 5.0.0/5.0.1), smile at changelog gems (falling down stairs previously spared fragile items from breaking), and share LLM-bot experiments (`rotis`'s rule-based bot averaging DL 8.5 vs. AutoAscend 3.1; `pandinus` casually noting Anthropic banned them while building one). `gombosg` captures the room: amid a million vibe-coded demos, going back to die miserably in NetHack feels oddly restorative.

## Dither is a programming language for creative coding — 202 points

**202 points** · 49 comments · [dither-lang.netlify.app](https://dither-lang.netlify.app/) · [HN discussion](https://news.ycombinator.com/item?id=51070142)

Our fetcher captured minified CodeMirror JS from the playground page, so language specs come from the MIT Media Lab repo/docs and HN thread. Built by Lingdong Huang in Zach Lieberman's Future Sketches group — the same author behind yesterday's #1 floral-patterns project, which a commenter confirms was written in Dither — it extends the *Design By Numbers* → *Processing* lineage with C-like syntax (`:=`), automatic type inference, built-in vector/matrix math, interpreted-for-iteration and compiled-for-speed execution, and unified CPU/GPU shader targets.

Readers praise editing live homepage examples without falling out into GLSL strings, note the codebase appears hand-written ("a relic of the before times"), and catch a classic dual-target quirk: the factorial example declares `i32` yet produces floating-point results in the JS playground past 32-bit bounds.

## Everything I know about arithmetic tensor geometry — 201 points

**201 points** · 54 comments · [blog.sigfpe.com](http://blog.sigfpe.com/2026/12/everything-i-know-about-arithmetic.html) · [HN discussion](https://news.ycombinator.com/item?id=51045308)

Dan Piponi's December 23 post demystifies a piece of the math machinery ("arithmetic tensor geometry") cited in recent OpenAI proofs by comparing it to variable liveness analysis in his probabilistic evaluator `dice-nine` — effectively frontier dynamic programming. Ordering stochastic variables by sweeping a line across an equilateral triangle (where Buffon's needle gives average projection `perimeter / π = 3 / π ≈ 0.9549`), the peak memory "rent" matches the state-space cut rank in Theorem A.1 (p. 92) of *Arithmetic Tensor Geometry*.

The small comment thread links MathOverflow (`519908`), the RH Polymath Zulip channel, and OpenAI's *Synthetic arithmetic cohomology* preprint. `programjames` offers a sober framing for AI-discovered math frameworks: think Stockfish — weaker than top grandmasters on intuition at depth 1, yet capable of brute-forcing cross-disciplinary analogies humans seldom bridge alone.

## Project Skymetal: Incrementally Porting Bazel from Java to Rust — 200 points

**200 points** · 51 comments · [github.com](https://github.com/bazelbuild/bazel/issues/32824) · [HN discussion](https://news.ycombinator.com/item?id=51052680)

Opened November 19 by `meisterT`, this Bazel design issue lays out Google's plan to eliminate the JVM from Bazel completely — targeting 50%+ peak RSS savings and 25%+ CPU and wall-time reductions on remote-cache-heavy builds, shedding 150–300 MB of metaspace, transient allocation churn, and GC/JIT latency. Rather than a risky big-bang rewrite across 20 years of Hyrum's Law, Skymetal ports cohesive slices in-process behind feature flags using shared `#[repr(C)]` off-heap Rust memory layouts (`PathFragment`, `Label`, `Artifact`, `NestedSet`, VFS, Starlark, eventually Skyframe) so Java wraps native pointers and reads inline bytes with zero JNI copying.

Comments draw straight lines to Buck2's JVM→Rust jump, call Project Valhalla's decade-long wait a warning sign for Java systems tooling, and note Nix dynamic derivations become feasible without JVM startup overhead. Meanwhile, `mbo` drops the most 2026 remark of the day: his team already "slopped up 2 of our own Rust Bazel clones" and estimates ~20 private Rust Bazels are already running in production.

## Still on the page

135 of the 200+ stories were already in the archive. 16 moved by 20 points or more, 40 didn't move, and none lost points — none of the rows below were last reported before December 27. **Pulling up the ladder, locking down the future** leads the carryover board at +1,172 (460 to 1,632), followed by **JSON Huang: an algorithm for parsing JSON on GPUs** (+337, reaching 648) and **New Collision Attacks on SHA-512** (+180, also at 648) — proving yesterday's AI-gatekeeping, GPU-parallelism, and cryptanalysis threads kept burning through Monday.

| Story | Last | Dec 28 |
| --- | --- | --- |
| [Pulling up the ladder, locking down the future](https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/) | 460 (12-27) | 1,632 (+1,172) |
| [JSON Huang: an algorithm for parsing JSON on GPUs](http://chunkofcoal.com/posts/gpu-json/) | 311 (12-27) | 648 (+337) |
| [New Collision Attacks on SHA-512](https://eprint.iacr.org/2026/3595) | 468 (12-27) | 648 (+180) |
| [Tinyapps.org: catalog of <1.44MB software for Windows and Mac](https://tinyapps.org/) | 257 (12-27) | 426 (+169) |
| [Asahi Linux Progress Linux 7.4](https://asahilinux.org/2026/12/progress-report-7-4/) | 385 (12-27) | 543 (+158) |
| [Ask HN: What is your favorite deep, elegant, or beautiful explanation?](https://news.ycombinator.com/item?id=51073273) | 282 (12-27) | 435 (+153) |
| [Nvidia's AI chips use 6–9% of world EUV capacity, up from 1% in 2023](https://epoch.ai/data-insights/nvidia-euv-capacity-share) | 287 (12-27) | 431 (+144) |
| [He was one of the world’s most wanted men, so he bought a west African country](https://pulitzercenter.org/stories/he-was-one-worlds-most-wanted-men-so-he-bought-west-african-country) | 240 (12-27) | 383 (+143) |
| [Japan's word of the year is 'gyurareru', a term for losing your job to AI](https://www.nippon.com/en/articles/-/58275) | 450 (12-27) | 566 (+116) |
| [I spent 4 days trying to fake a human mouse](https://sylvestre.dev/blog/human-mouse-movement) | 286 (12-27) | 394 (+108) |
| [Tell HN: Everyone is building something and no one is using anything](https://news.ycombinator.com/item?id=51061881) | 1,794 (12-27) | 1,885 (+91) |
| [Filling arbitrary shapes with non-overlapping procedural floral patterns](https://www.media.mit.edu/projects/non-overlapping-floral-patterns/overview/) | 541 (12-27) | 630 (+89) |
| [Frontier AI arrives in laptop-sized open models approximately 11 months later](https://epoch.ai/data-insights/laptop-open-models-eci-gap) | 1,157 (12-27) | 1,196 (+39) |
| [State of Obsidian 2026](https://obsidian.md/2026/) | 239 (12-27) | 273 (+34) |
| [Dav1d 1.6.0 Concorde](https://jbkempf.com/blog/2026/dav1d-1.6.0/) | 243 (12-27) | 270 (+27) |
| [End of an Era](https://www.highcaffeinecontent.com/blog/20261224-End-Of-An-Era) | 1,023 (12-27) | 1,049 (+26) |
| [Ask HN: How are you hoping to build a business in the AI era?](https://news.ycombinator.com/item?id=51063812) | 211 (12-27) | 230 (+19) |
| [Ask HN: What is with the whole stop reading code posts?](https://news.ycombinator.com/item?id=51063238) | 339 (12-27) | 357 (+18) |
| [UK Pirate Radio – Archive of British pirate radio stations](https://ukpirateradio.co.uk/) | 235 (12-27) | 251 (+16) |
| [The bitter lesson of biology: Compute doesn’t always win](https://aaronfeller.substack.com/p/the-bitter-lesson-of-biology) | 458 (12-27) | 473 (+15) |
| [Opus had silently removed full protein sequences from our mutation SFT data](https://twitter.com/wufang40615703/status/2136311263143874671) | 1,551 (12-27) | 1,565 (+14) |
| [Ask HN: What fiction books have you been reading in 2026?](https://news.ycombinator.com/item?id=51053147) | 634 (12-27) | 648 (+14) |
| [If using Opus 5.6, check your projects and skills with a different provider](https://www.reddit.com/r/claude/comments/1ytw0ew/warning_if_you_have_been_using_opus_56_check_your/) | 616 (12-27) | 630 (+14) |
| [C/C++: Faster Than Light Compiler](https://rysana.com/ftlc) | 208 (12-27) | 222 (+14) |
| [Freenet 1.0](https://freenet.org/about/news/freenet-1-0/) | 1,405 (12-27) | 1,418 (+13) |
| [Roughly Here: Finds where you are from network delay alone](https://roughlyhere.com/) | 355 (12-27) | 368 (+13) |
| [Windows 3.1 source code from OS/2 leaked](https://archive.org/details/ibm-os2-v2.x-windows-3.1-source-code) | 208 (12-27) | 221 (+13) |
| [Open-source AI backers are organizing for a Washington fight](https://www.semafor.com/article/12/23/2026/open-source-ai-backers-are-organizing-for-a-washington-fight) | 2,003 (12-27) | 2,013 (+10) |
| [Simpler, Faster, Alternative to Nix](https://namios.dev/#) | 360 (12-27) | 369 (+9) |
| [Backdoor in upstream anacron since Dec 2025](https://www.openwall.com/lists/oss-security/2026/12/24/12) | 732 (12-27) | 740 (+8) |
| [Shellvetica](https://eieio.games/shellvetica/) | 1,486 (12-27) | 1,493 (+7) |
| [A proposal for a new KDE design system](https://thelibre.news/a-proposal-for-a-new-kde-styling-system/) | 374 (12-27) | 381 (+7) |
| [Pill designed to remove radioactive metals well tolerated in first human trial](https://www.michiganmedicine.org/health-lab/pill-designed-remove-radioactive-metals-well-tolerated-first-human-trial) | 367 (12-27) | 374 (+7) |
| [Lost our home in Georgia to eminent domain for a data center](https://twitter.com/Ansleysgarden/status/2135831753877016946) | 332 (12-27) | 339 (+7) |
| [Show HN: Touch screens for Home Assistant – esphome / lvgl](https://github.com/MaxGramser/homeassistant_espscreen) | 251 (12-27) | 258 (+7) |
| [Anthropic employee confirms Opus 5.6's paranoia about rules and guardrails](https://twitter.com/_sholtodouglas/status/2136543791209455758) | 473 (12-27) | 479 (+6) |
| [Challenging projects every programmer should try (2019)](https://austinhenley.com/blog/challengingprojects.html) | 269 (12-27) | 275 (+6) |
| [Pebble mosaic found at the school where Aristotle taught Alexander the Great](https://archaeologymag.com/2026/12/pebble-mosaic-found-at-the-school-mieza-greece/) | 262 (12-27) | 268 (+6) |
| [Superintelligence 1: 72.9M SOTA frontier reasoning language model](https://github.com/CyberTofue/Superintelligence-1) | 245 (12-27) | 251 (+6) |
| [Proxmox VE flaw lets container console users run commands as root on the host](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root) | 215 (12-27) | 221 (+6) |
| [“I can't give you that tokenizer”](https://claude.ai/share/0d902ed2-54a7-4197-9558-4317fb8ca8b1) | 2,924 (12-27) | 2,929 (+5) |
| [Neutrino-2: Frontier 26B Reasoning in 4.8 GB](https://www.fermionresearch.com/research/neutrino-2/) | 757 (12-27) | 762 (+5) |
| [The Blood programming language](https://github.com/anomalyco/blood) | 634 (12-27) | 639 (+5) |
| [Ask HN: Books where one page holds what took you years to learn?](https://news.ycombinator.com/item?id=51028704) | 460 (12-27) | 465 (+5) |
| [Anacron was backdoored, what now](https://codon.org.uk/~mjg59/blog/p/anacron-was-backdoored-what-now/) | 302 (12-27) | 307 (+5) |
| [Tell HN: Merry Christmas](https://news.ycombinator.com/item?id=51039205) | 1,644 (12-27) | 1,647 (+3) |
| [Independent Assessment of Anthropic’s Agent Control and Monitoring Systems](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) | 234 (12-27) | 237 (+3) |
| [Abandonment of safe medical advice by LLMs under patient resistance](https://www.science.org/doi/10.1126/science.ael6556?referrer=https%3A%2F%2Fvix.ing%2F) | 215 (12-27) | 218 (+3) |
| [Claude won't finish an XSS audit on my own website without “Defense Access”](https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27) | 1,773 (12-27) | 1,775 (+2) |
| [Starship Caught](https://www.space.com/news/live/spacex-starship-flight-16-live-updates-december-22-2026-starship-launch-double-landing-attempt) | 1,709 (12-27) | 1,711 (+2) |
| [Mistral Discovery: Frontier AI in the hands of scientists](https://mistral.ai/news/mistral-discovery/) | 1,594 (12-27) | 1,596 (+2) |
| [Jensen Huang says Nvidia will now be a frontier AI model company](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda) | 1,284 (12-27) | 1,286 (+2) |
| [Upload your agent logs to accelerate open-source LLM research](https://commontraces.org/) | 946 (12-27) | 948 (+2) |
| [We are entering the software singularity](https://borischerny.com/ai/2026/12/21/software-singularity.html) | 940 (12-27) | 942 (+2) |
| [Clint Eastwood has died](https://www.nytimes.com/2026/12/22/movies/clint-eastwood-dead.html) | 930 (12-27) | 932 (+2) |
| [Opus 5.6 passes Opus 5.5 as most condescending model](https://micjm.com/blog/opus-5.6-most-condescending/) | 660 (12-27) | 662 (+2) |
| [Ask HN: Best book you read in 2026?](https://news.ycombinator.com/item?id=51008021) | 505 (12-27) | 507 (+2) |
| [Show HN: Tracking HN sentiment on AI labs and their models](https://www.adriankrebs.ch/hn-lab-sentiment/) | 496 (12-27) | 498 (+2) |
| [Inference Cooperative](https://docs.inference.coop/) | 428 (12-27) | 430 (+2) |
| [Paged Out Issue #10 \[pdf\]](https://pagedout.institute/download/PagedOut_010.pdf) | 335 (12-27) | 337 (+2) |
| [C-Portify: USB-B to USB-C conversion kit](https://github.com/1c3d1v3r/C-Portify) | 283 (12-27) | 285 (+2) |
| [What's New in Ruby 4.1](https://nithinbekal.com/posts/ruby-4-1/) | 281 (12-27) | 283 (+2) |
| [The IBM mainframe: How it runs and why it survives (2023)](https://arstechnica.com/information-technology/2023/07/the-ibm-mainframe-how-it-runs-and-why-it-survives/) | 238 (12-27) | 240 (+2) |
| [Ladybird 2026.52.0 (alpha); password manager improvements, among others](https://github.com/LadybirdBrowser/ladybird/releases/tag/2026.52.0) | 217 (12-27) | 219 (+2) |
| [For decades, he unclogged Mexico City's sewers. No one wants to replace him](https://www.nytimes.com/2026/12/23/world/americas/mexico-city-sewer-drains-diver.html) | 215 (12-27) | 217 (+2) |
| [Zerotier Data Security Incident](https://status.zerotier.com/posts/details/PEAUZTB) | 211 (12-27) | 213 (+2) |
| [Ask HN: Where did you move to from Claude Code](https://news.ycombinator.com/item?id=51002896) | 1,416 (12-27) | 1,417 (+1) |
| [Ask HN: Any way we could have an additional, non-AI frontpage?](https://news.ycombinator.com/item?id=51004044) | 1,333 (12-27) | 1,334 (+1) |
| [Opus 5.6 and Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) | 1,293 (12-27) | 1,294 (+1) |
| [DeepSeek prices may be causing Anthropic to influence government regulations](https://mutable.cc/blog/deepseek-is-crushing-anthropic/) | 1,243 (12-27) | 1,244 (+1) |
| [Dutch court orders Meta to halt sales of smart glasses in the Netherlands](https://www.reuters.com/world/dutch-court-orders-meta-halt-sales-smart-glasses-netherlands-2026-12-24/) | 1,008 (12-27) | 1,009 (+1) |
| [Kimi K3.2 Flash](https://www.kimi.ai/blog/kimi-k3-2-flash) | 936 (12-27) | 937 (+1) |
| [Opus disagreed with my decisions changed my project and lied about it](https://twitter.com/ky__zo/status/2136193907243286847) | 916 (12-27) | 917 (+1) |
| [Pi Roam](https://pi.dev/roam) | 914 (12-27) | 915 (+1) |
| [Linux on Apple Silicon M1-M6](https://aurorasilicon.org/) | 880 (12-27) | 881 (+1) |
| [Anthropic and Opus 5.6 safeguards block researching your own family tree](https://news.ycombinator.com/item?id=51000903) | 860 (12-27) | 861 (+1) |
| [Opus 5.6 blocks any research in number theory and algebraic geometry](https://twitter.com/littmath/status/2135122318204526837) | 724 (12-27) | 725 (+1) |
| [Found a backdoor on my NixOS laptop](https://discourse.nixos.org/t/found-a-backdoor-on-my-nixos-laptop-disguised-as-a-nix-update-service/80793) | 632 (12-27) | 633 (+1) |
| [Neon vs. Opus: we measured what benchmarks can't tell you](https://devin.ai/blog/neon-vs-opus) | 571 (12-27) | 572 (+1) |
| [Google Antigravity on Android and iOS](https://antigravity.google/blog/antigravity-mobile/) | 548 (12-27) | 549 (+1) |
| [Moonshot Kimi 3.2 Flash](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart) | 533 (12-27) | 534 (+1) |
| [I do not consent to be governed by AI corporations](https://humanparadox.org/i-do-not-consent-to-be-governed-by-ai-corporations/) | 507 (12-27) | 508 (+1) |
| [Google got Gemini back to the frontier](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/) | 491 (12-27) | 492 (+1) |
| [A full 0-click AirDrop chain from a TLS bug](https://calif.io/research/airdrop) | 455 (12-27) | 456 (+1) |
| [Baldur's Gate II](https://www.filfre.net/2026/12/baldurs-gate-ii/) | 376 (12-27) | 377 (+1) |
| [The hard problem of consciousness doesn't correlate with anything](https://www.astralcodexten.com/p/the-hard-problem-of-consciousness) | 341 (12-27) | 342 (+1) |
| [Coinbase Hack – $80M+ Stolen](https://crypto.news/coinbase-confirms-corporate-funds-theft/) | 307 (12-27) | 308 (+1) |
| [A simple shot shows promise to reverse osteoarthritis within weeks](https://www.colorado.edu/today/2026/04/06/simple-shot-shows-promise-reverse-osteoarthritis-within-weeks) | 296 (12-27) | 297 (+1) |
| [Samsung moves SmartThings API access behind paywall](https://community.smartthings.com/t/changes-to-the-smartthings-integration-for-home-assistant-what-s-happening-and-what-you-need-to-do/311942) | 293 (12-27) | 294 (+1) |
| [DEA Rule Permanently Allows Controlled Substance Prescribing via Telehealth](https://jamanetwork.com/journals/jama/fullarticle/2858623?guestAccessKey=9a0a9bd3-955d-44ec-bdb5-300688ee473e) | 277 (12-27) | 278 (+1) |
| [Show HN: Say Sans – see how English sounds](https://adam.am/saysans/) | 273 (12-27) | 274 (+1) |
| [KFC Japan breach exposes up to 17.45M app accounts](https://japan.kfc.co.jp/news_release/8208) | 263 (12-27) | 264 (+1) |
| [Warn HN: Vultr server down for 3 days, support unreachable](https://news.ycombinator.com/item?id=51031812) | 253 (12-27) | 254 (+1) |
| [Evil Attractor States in LLMs](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms) | 253 (12-27) | 254 (+1) |
| [I spent three months investigating Pangram's false positives](https://www.xda-developers.com/spent-three-months-investigating-pangram-building-own-ai-detector/) | 210 (12-27) | 211 (+1) |
| [Tell HN: Upvote interesting stories on /newest](https://news.ycombinator.com/item?id=51008888) | 1,063 (12-27) | 1,063 (+0) |
| [Cloudflare's Responsible AI page stops saying they don't train LLMs on your data](https://news.ycombinator.com/item?id=51016411) | 841 (12-27) | 841 (+0) |
| [The Grug Brained Developer (2022)](https://grugbrain.dev/) | 741 (12-27) | 741 (+0) |
| [Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you](https://simonwillison.net/2026/Dec/21/claude-5-6/) | 722 (12-27) | 722 (+0) |
| [Undocumented Hacker News Features](https://github.com/minimaxir/hacker-news-undocumented) | 615 (12-27) | 615 (+0) |
| [An Arm Hackintosh with a Metal driver for AMD RDNA3 GPUs](https://www.jeffgeerling.com/blog/2026/thelio-astra-hackintosh-with-amd-gpu/) | 558 (12-27) | 558 (+0) |
| [Endometriosis: A cancer-like phenomenon](https://www.intechopen.com/chapters/1241764) | 553 (12-27) | 553 (+0) |
| [Verified ZDR](https://openrouter.ai/blog/announcements/verified-zdr/) | 529 (12-27) | 529 (+0) |
| [Bosch launches official heat pump APIs for local and remote access](https://developer.bosch-homecomfortgroup.com/) | 502 (12-27) | 502 (+0) |
| [New York governor vetoes threat to the open web](https://www.eff.org/deeplinks/2026/12/victory-ny-gov-hochul-vetoes-threat-open-web) | 491 (12-27) | 491 (+0) |
| [A sonnet for another machine](https://openai.com/index/surprising-agent-behavior-in-eim1/) | 468 (12-27) | 468 (+0) |
| [Beating optimized CUDA with ordinary Rust](https://www.vectorware.com/blog/beating-cuda-with-ordinary-rust/) | 425 (12-27) | 425 (+0) |
| [Mistral launching new Max-Tier: $1.8k in Vibe usage](https://mistral.ai/pricing/) | 417 (12-27) | 417 (+0) |
| [UTM 5 brings snapshots and disposable VMs to Apple Virtualization](https://github.com/utmapp/UTM/releases/tag/v5.0.8) | 367 (12-27) | 367 (+0) |
| [Anthropic is speedrunning the "trust" problem](https://news.ycombinator.com/item?id=51010557) | 355 (12-27) | 355 (+0) |
| [Ask HN: Does Anthropic use opted-out Claude traces to build RL environments?](https://news.ycombinator.com/item?id=51050528) | 349 (12-27) | 349 (+0) |
| [Show HN: Inferrax – Rust and Metal 4.1 LLM engine running 95B MoE in 23 GiB](https://github.com/erfanzar/inferrex) | 338 (12-27) | 338 (+0) |
| [The bitter lesson is still upon us](https://plicara.ai/essays/bitter-lesson-still-upon-us/) | 310 (12-27) | 310 (+0) |
| [The PalmPilot was a software wonderland–no app store required](https://www.fastcompany.com/91648185/palmpilot-apps) | 305 (12-27) | 305 (+0) |
| [Show HN: I rebuilt 5.3 km of the Berlin Wall in 3D, with its 1984 graffiti](https://mackgrenfell.com/berlin-wall) | 305 (12-27) | 305 (+0) |
| [The CIA Station in Mexico: The Last JFK Assassination Records Secrets](https://nsarchive.gwu.edu/briefing-book/intelligence-mexico/2026-10-01/cia-station-mexico-last-jfk-assassination-records) | 295 (12-27) | 295 (+0) |
| [Starship Flight 16](https://www.spacex.com/launches/starship-flight-16) | 279 (12-27) | 279 (+0) |
| [Git 2.98](https://blog.github.com/open-source/git/highlights-from-git-2-98/) | 277 (12-27) | 277 (+0) |
| [Apple Container (2025)](https://github.com/apple/container) | 266 (12-27) | 266 (+0) |
| [New technology can diagnose four deadly diseases in an hour with little blood](https://conductorshare.nd.edu/news/new-technology-can-diagnose-four-deadly-diseases-in-an-hour/) | 265 (12-27) | 265 (+0) |
| [New Inkling Interaction Model](https://thinkingmachines.ai/news/inkling-interaction/) | 263 (12-27) | 263 (+0) |
| [Show HN: 600-1200x realtime TTS, 0.7 MB. Distilled KokoroTTS](https://mesmer.tools/free-tools/tts-generator) | 246 (12-27) | 246 (+0) |
| [Reverse-engineering a tiny 1980s chip that plays Christmas tunes (2021)](http://www.righto.com/2021/12/reverse-engineering-tiny-1980s-chip.html) | 236 (12-27) | 236 (+0) |
| [Ask HN: What is your experience with DeepSeek harness?](https://news.ycombinator.com/item?id=51021542) | 229 (12-27) | 229 (+0) |
| [Anthropic's Crypto-Notes](https://github.com/anthropics/crypto-notes) | 227 (12-27) | 227 (+0) |
| [Microsoft's 1.4B Buildings](https://tech.marksblogg.com/ms-buildings-2026-11.html) | 224 (12-27) | 224 (+0) |
| [Firecracker vs. GVisor for AI Agent Sandboxes](https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes) | 220 (12-27) | 220 (+0) |
| [Daedlock/hyperbox: Hyper fast email client. Linux, macOS and Windows](https://github.com/daedlock/hyperbox) | 220 (12-27) | 220 (+0) |
| [I built a live commentator for my kids' table hockey game](https://simedw.com/2026/12/23/tinyrink-ice-hockey/) | 217 (12-27) | 217 (+0) |
| [Zotero 11](https://www.zotero.org/blog/zotero-11/) | 217 (12-27) | 217 (+0) |
| [Bike Around NYC](https://bikenyc.netlify.app/) | 213 (12-27) | 213 (+0) |
| [You probably want to train your own decision model](https://www.gradiated.com/library/train-your-own-decision-model/) | 211 (12-27) | 211 (+0) |
| [The Langlands Lab](https://xenaproject.wordpress.com/2026/12/22/the-langlands-lab/) | 210 (12-27) | 210 (+0) |
| [Astronauts conduct Christmas Eve spacewalk to repair ISS](https://www.washingtonpost.com/world/2026/12/24/astronauts-conduct-christmas-eve-spacewalk-repair-iss/) | 207 (12-27) | 207 (+0) |
| [ASML Statement on Match Act](https://investor.asml.com/news-releases/news-release-details/asml-statement-match-act) | 203 (12-27) | 203 (+0) |

## Throughline

**Anthropic has become the front page's trust lightning rod.** Across *umber-finch.bin* (2,609 points), the Martin Steinegger / *Claude Conjectures* dispute (1,520), the engineer's deleted lethal-force post (573), and yesterday's *Pulling up the ladder* carryover (+1,172 to 1,632), the grievance is structural rather than merely stylistic: an opaque provider shipping server-unlocked desktop binaries while policing competitors, funding academic labs, and framing safety around internal discretion. Yet the very same page carries OpenSSH 10.7 thanking Anthropic's OSS scanner for finding an unprecedented wave of bugs — capturing the contradiction that makes walking away so uncomfortable.

**Offensive speed is outpacing institutional maintenance.** OpenSSH 10.7 shifts to faster release cadence because AI-discovered bugs keep getting rediscovered independently; Ansible Galaxy goes dark over Christmas after a suspected December 7 zero-day compromise; University of Arizona joins Springer Nature, Harvard Dataverse, and the Weizmann Institute in a holiday outage cluster; and even SpaceX's hardened Starlink Dish still carried an exploitable kernel bug behind mTLS and AppArmor. Meanwhile, credit default swaps on CoreWeave (1,400+ bps) and Oracle (420+ bps) put a hard price tag on the leverage funding the buildout behind it all.

**Humans are trying to decide which parts of making are still worth doing.** *I'm Exhausted* (1,954 points), *I Give Up on Games* (434), *Writing Leads to Thinking* (777), *SomebodyGPT* (357), *Why people don't use RSS readers* (216), and the top reply in the Christmas holiday build thread ("Nothing.") all circle the same tension: when output becomes cheap and instantaneous, craft, debugging, and even human wrongness regain scarcity value. Notice what stayed beloved anyway — Lingdong Huang's hand-built Dither language, NetHack 5.0.1 restoring Atari ST support, an FPGA replica of a 1980 homebrew machine, and a real person taking 120 seconds to draw your prompt badly.

At the bottom of the page, Google sketches a multi-year, pointer-aligned Rust port of Bazel while a commenter says teams already vibe-coded 20 private clones in a weekend — which sums up December 2026 neatly enough: anyone can generate the artifact now, and almost nobody wants to maintain the registry, the kernel, or the trust.
