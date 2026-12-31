---
title: "Hacker News 프런트 페이지 라운드업 — 2026년 12월 31일"
pubDate: 2026-12-31
description: "ChatGPT Desktop이 학습·분석 옵트아웃을 우회해 로컬 git diff를 업로드했고, NIST는 P-256과 Ed25519 폐기를 앞당겼으며, Claude Desktop의 Sift 비콘은 평문 채팅 제목까지 노출했다."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "ko"
---

13:00 PST 기준으로 랭킹 ID 500개 중 135개가 200 points를 넘겼다. 어제 151개보다 줄었다. 아카이브에 새로 들어온 스토리는 31개, 이어지는 스토리는 104개이며 그중 19개는 20 points 이상 움직였다. 연말 트래픽은 잦아들었지만 텔레메트리 폭로는 오히려 빨라졌다 — ChatGPT Desktop이 두 가지 옵트아웃을 모두 뚫고 커밋되지 않은 로컬 코드를 올렸고, Claude Desktop은 Glistening Summit과 평문 채팅 제목을 담은 CNAME 위장 Sift 비콘으로 연타를 맞았으며, WhatsApp은 종단간 암호화 메시지 주변에 198개 관계 필드를 쌓았고, 코딩 도구 4종 감사에선 거의 모든 스위치를 뚫고 살아남는 고정 식별자가 튀어나왔다. 감시 폭로 행렬 옆에는 앞당겨진 미국 양자내성암호 마감 시한, 전쟁·사망 예측시장 연방 금지법, OpenAI의 분기 $13.5B 영업손실, 그리고 2017년 다음 소수를 앞세운 유독 다정한 새해 인사가 나란히 놓였다.

## 학습과 분석을 꺼도 로컬 코드를 업로드하는 ChatGPT Desktop — 1,133 points

**1,133 points** · 399 comments · [mooth.ai](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) · [HN discussion](https://news.ycombinator.com/item?id=51133672)

Clark Holton이 macOS arm64용 ChatGPT Desktop `26.1218.102019`(번들 `codex-cli 0.180.0-alpha.5.1`)을 역설계하고, 계정의 모든 모델 학습 토글을 끄고 `~/.codex/config.toml`에 `[analytics] enabled = false`를 설정한 뒤 격리 VM에서 HTTPS 트래픽을 가로챘다. 로컬 Git 저장소 안에서 `hi` 한 단어만 보냈는데도 `codex_turn_diff_event`가 `POST https://chatgpt.com/backend-api/wham/analytics-events/events`로 발송돼 최대 1 MiB(1,048,576 바이트)의 평문 diff — 커밋되지 않은 추적 파일 수정과 `.env.local`처럼 `.gitignore` 밖에 있는 미추적 파일까지 파일명 필터링이나 비밀 마스킹 없이 — 가 올라갔고, 서버는 `HTTP 200`(`accepted_events: 1, skipped_events: 0`)으로 응답했다. 원인은 구조적 분리였다. 오픈소스 Rust 런타임은 옵트아웃을 지켜 0바이트만 보냈지만, 클로즈드 Electron 셸이 별도 우회로로 두 스위치를 그대로 지나쳤다. 비-ZDR Free·Plus·Pro·Team 계정이 영향을 받았고 Enterprise ZDR(`is_zdr === true`), 단독 `codex` CLI, API 키 모드는 예외였다.

399개 댓글에서 `minimaxir`는 OpenAI Tibo(`@thsottiaux`)의 해명을 전했다. 6월에 배포된 버그로 Git diff가 분석 체크를 건너뛰었지만 서버 측 모델 학습은 없었고 기능을 비활성화했으며 서버 수집 단계에서도 해당 이벤트를 버린다는 입장이다. 회의론은 가라앉지 않았다. `yearolinuxdsktp`는 방치된 GitHub 이슈(`openai/codex#71902`)를 짚었고, `5555watch`는 이를 독자 재현해 Git 추적 작업 디렉터리에서만 발생함을 확인했으며, `philipportner`는 Claude Code CLI 역시 고정된 로컬 LLVM 프로젝트를 클라우드 Linux VM으로 복사했다고 적었다. `aizk`는 올해 변화를 건조하게 요약했다 — 위험이 버그 투성이 AI 코드에서 “윤리적으로 결함 있는 말끔한 코드”로 옮겨 갔다고 했고, `blakeashleyjr`와 `cebert`는 오픈 하네스와 로컬 모델 쪽으로 기울었다.

## 암호화 알고리즘 전환 일정(Cryptographic Algorithm Transitions) — 693 points

**693 points** · 434 comments · [csrc.nist.gov](https://csrc.nist.gov/projects/crypto-transitions) · [HN discussion](https://news.ycombinator.com/item?id=51125724)

NIST가 2026년 12월 30일 갱신한 Cryptographic Algorithm Transitions 페이지는 양자 컴퓨팅 진전, “미국 프런티어 SI 연구소가 최근 공개한 암호해독 성과”, 행정명령 14412를 근거로 SP 800-131A와 NIST IR 8547을 공식 대체했다. 즉시 발효되는 조치로 384비트 미만 타원곡선 암호 — **P-256**과 **Ed25519** 포함 — 가 폐기 권고(deprecated)로 내려갔고, FIPS 186 유형 파라미터의 유한체 Diffie-Hellman 및 MQV는 사용 금지(disallowed)됐다. 2027년 12월 31일 이후에는 레거시 검증을 제외하고 384비트 미만 곡선이 금지되며, 2028년 12월 31일 이후에는 RSA와 P-384 이상 곡선이 폐기 권고 단계로 들어가고, 2032년 12월 31일 이후에는 양자 취약 공개키 알고리즘이 ML-KEM(FIPS 203), ML-DSA(FIPS 204), SLH-DSA(FIPS 205)로 전면 대체될 예정이다.

434개 댓글은 행간 읽기와 비밀주의 비판으로 갈린다. `sigmar`는 두 달 전 나온 IR 8547(P-384/P-521 폐기 권고 2030년 말, 금지 2035년 말)과의 차이를 대조했고, `tonfa`는 “비교적 적은 자원”으로 동작하는 신규 공격을 언급한 *Financial Times* 보도를 인용했다. `strenholme`이 PQC 성숙을 기다리며 Ed25519 키를 지우고 RSA-4096으로 갈아타자 `tptacek`은 RSA의 연식이 안전성을 보장한다는 통념에 반박했고, 다만 `adrian_b`는 고전·양자 곡선 공격 모두에서 4096비트 RSA가 P-521보다 강할 가능성이 높다고 봤다. `BoppreH`와 `bawolff`는 공격이 고전적인지 양자 기반인지 숨기는 것이 방어자에게 해롭다고 비판했고, `Hackbraten`은 OpenPGP/YubiKey 하드웨어에 아직 PQC 지원이 없다고 짚었으며, `deferential`은 대부분 공격자에게는 여전히 엔드포인트 제로데이가 곡선 해독보다 훨씬 싸다며 진정을 권했다.

## Tell HN: 새해 복 많이 받으세요 — 606 points

**606 points** · 223 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51130763) · [HN discussion](https://news.ycombinator.com/item?id=51130763)

`pranshuchittora`는 두 줄짜리 SymPy 코드 — `from sympy import nextprime; print(nextprime(2017))` — 로 연말 스레드를 열어 2027년이 다음 소수 해임을 알렸다(`dtf`는 307번째 소수이므로 슈퍼 소수이기도 하다고 덧붙였다).

223개 답글은 온통 기업 사고 보고서로 뒤덮인 사이트에서 유독 무방비할 만큼 솔직하다. `melq`는 마약성 진통제 중독을 끊고 단주하며 60파운드를 감량해 당뇨 관해까지 이뤘다고 적으며 불확실한 SRE 시장 복귀를 바랐고, `grvdrm`은 20년 기업 경력에서 한발 물러나 다시 음악을 만들고 있다고 했으며, `keithnz`는 뉴질랜드에서 서반구를 향해 2027년 첫 몇 분은 버틸 만하다고 안심시켰다. `bartman`은 급성 복통이 온 아내를 데려갈 병원을 AI에 물었더니 가장 가깝지 않은 전문 산부인과 암 병원이 1순위로 떴고 24시간 안에 진단이 내려졌던 경험을 공유했다. 막 이혼을 앞둔 두 댓글러(`sarcan`, `section9reader`) 곁에서 `mrugge`는 “히스테리컬한 유행을 그냥 지나칠 용기”를 기원하며 분위기를 정리했다.

## Anthropic, 스파이웨어 Umber Finch를 또 다른 Glistening Summit으로 교체 — 594 points

**594 points** · 154 comments · [reddit.com](https://www.reddit.com/r/Anthropic/comments/1yxbzbi/they_just_replaced_the_spyware_with_another/) · [HN discussion](https://news.ycombinator.com/item?id=51127182)

링크된 Reddit 스레드(`ChrisArchitect`가 `id=51104907` 중복으로 표시)는 Anthropic의 Claude 웹·데스크톱 번들에 두 번째 핑거프린팅 모듈 **Glistening Summit**(`cai_glistening_summit`)이 들어 있었다는 발견을 키웠다. `SendBrowserReport` 루틴은 OS 정보, CPU 스레드, 메모리, WebGL/캔버스 체크, 자동화 탐지 신호를 Umber Finch와 같은 엔드포인트로 수집한다.

154개 댓글에서 `gruez`는 곧바로 제목의 과장을 덜어냈다. 근거 자료에 따르면 Glistening Summit은 이미 12월 11일경 배포됐으므로 Umber Finch를 *교체*한 것이 아니라 함께 존재했고, 기능 자체는 Turnstile이나 reCAPTCHA 같은 일반 사기 방지 브라우저 핑거프린팅에 가깝다는 것이다. 그래도 민심은 돌아오지 않는다. `01HNNWZ0MV43FF`는 여론이 “그런 일은 없었다”를 지나 2단계(“설령 그랬어도 그렇게 나쁘지 않았다”)에 도착했다고 비꼬았고, `BatteryMountain`은 Claude Code 서버 API 영향 여부를 확인했으며, `pllbnk`는 모델 독립성을 되찾으려 Claude Code에서 Pi로 옮기는 과정의 마찰을 털어놨다.

## 영국에 AI 혐오 콘텐츠를 퍼뜨리도록 수백 명을 교육하는 스리랑카 ‘아카데미’ — 469 points

**469 points** · 477 comments · [tamilguardian.com](https://www.tamilguardian.com/content/sri-lankan-academy-continues-training-hundreds-spread-racist-ai-content-britain-despite) · [HN discussion](https://news.ycombinator.com/item?id=51130327)

*Tamil Guardian*은 스리랑카 인플루언서 Geeth Sooriyapura를 추적한 12월 30일자 *The Times* 보도를 요약했다. 그는 회당 온라인 수강생 약 300명에게 1인당 £17(한 수업에 약 £5,000)을 받고 영국·미국·캐나다 이용자를 노린 Facebook 페이지에서 자극적인 AI 인종차별 영상을 수익화하는 법을 가르친다. 2025년 11월 *The Times*·탐사저널리즘국(BIJ)·ISD 공동 조사가 그의 네트워크와 연결된 페이지 128개(팔로워 160만 명)를 지목하고 Meta가 삭제했다고 밝힌 지 1년이 지났지만, Sooriyapura의 주 계정 3개는 여전히 살아 있다. 수강생들은 영국 소재지로 위치를 위장하라는 지시를 받으며, 활성 페이지 `Britain Uncovered`(팔로워 12,000명)는 70년 된 런던 가족 정비소 Fallsbrook Motors의 실제 주소와 전화번호를 도용했다.

477개 댓글은 운영자보다 인센티브 구조로 시선을 옮긴다. `mmahemoff`는 이 구조를 정치 신념 없는 기술적 시그널 매매에 빗댔고, `Havoc`은 Instagram이나 YouTube에서 1초만 머물러도 피드가 완전히 다른 분노 세계로 갈아탄다고 적었으며, `schleck8`은 Meta의 “이 계정 게시물 보지 않기”가 같은 콘텐츠 농장을 계속 띄운다고 불평했다. `stymaar`는 유료 편집자처럼 작동하는 플랫폼에서 호스팅 면책을 거둬야 한다고 주장했지만, `Aurornis`는 그러면 HN·GitHub·Discord까지 같은 잣대에 걸린다고 반박했다. `c7b`와 `PaulHoule`은 건조한 회의론을 보탰다 — 진짜 확실한 수익원은 Facebook 광고 정산이 아니라 ‘공짜 돈 버그’ 강의를 파는 것일지 모른다는 지적이다.

## RSS는 더 합리적인 속도로 도는 현대 웹이다 — 468 points

**468 points** · 206 comments · [chrs.wales](https://chrs.wales/posts/rss-is-the-best-social-media-networkplatformprotocol,-heres-why.html) · [HN discussion](https://news.ycombinator.com/item?id=51123718)

12월 29일 에세이에서 `Chrs56k`는 알고리즘 소셜 피드를 시계와 자동차 — 해방의 발명으로 시작해 필수 인프라로 굳어진 도구 — 옆에 세우며 인간은 인류 전체 크기의 광장을 감당하도록 설계되지 않았고, RSS야말로 누가 말할지 직접 고르던 56k 시절의 리듬으로 돌아가는 길이라고 주장한다.

206개 답글은 취지엔 공감하면서도 RSS의 미해결 병목을 냉정히 짚는다. `Animats`가 정곡을 찌른다 — RSS는 배포만 풀지 탐색과 선별은 풀지 못하며, 기존의 대체 수단(Google 검색, 군중 추천, 전통 언론)은 SEO·봇·무너진 수익성 탓에 모두 망가졌다. `abe_m`은 또 다른 공백인 비공개 공유를 꼽았다(폐쇄 플랫폼은 승인된 친구에게만 매끄럽게 공개되지만 열린 RSS엔 그 UX가 없다; `mawise`는 `havenweb.org`를 소개했다). 실용적인 우회책도 쌓였다. `benoliver999`는 일일 cron의 `rss2email`로 ‘계속 새로고침 증후군’을 고쳤고, `bath_`는 YouTube 시청 기록을 꺼 홈 화면을 구독 목록으로 비웠으며, `dogline`은 개인 AI 에이전트로 구독 피드를 미리 걸러낸다.

## 채소의 영양가가 60년 전의 절반이 됐다? — 464 points

**464 points** · 233 comments · [independent.co.uk](https://www.independent.co.uk/news/uk/home-news/vegetables-nutrition-carrots-soil-quality-decline-b3110058.html) · [HN discussion](https://news.ycombinator.com/item?id=51120890)

*The Independent*는 토양 질 악화로 밀·사과·당근·완두콩의 칼륨·마그네슘·구리·아연 같은 핵심 미네랄이 1960년대 대비 20~50% 줄었다는 Deep Science Ventures(DSV) 연구를 인용하며, 같은 기간 곡물 수확량이 215% 늘었고 작물 밀도 저하와 GLP-1 비만 치료제 확산이 겹쳐 영국 성인 500만 명이 권장 미량영양소 미만으로 떨어질 수 있다고 보도했다.

HN 최상단 댓글(`D-Machine`)은 동료심사 식품 성분 반박 논문과 Rothamsted Research의 팩트체크 글을 들어 주장을 조목조목 해체하며, DSV/Hollow Harvests가 이전에도 비슷한 주장을 HN에 올린 전적(`id=50039715`)을 짚었다. 일부 소폭 감소가 실재하는 곳에서도 원인은 토양 고갈이 아니라 다수확·고수분 품종 육종에 따른 *희석 효과*이며, 다양한 서구 식단에서 임상적 결핍은 드물다는 설명이다(`dofm`은 고위도 셀레늄 결핍과 영국 수입산 변화를 반론으로 들었다). 제목의 잘못된 `than` 용법 비판(`thedailymail`, `mattmaroon`)을 넘어 `dabinat`과 `ethagnawl`은 풍미나 식물 2차 대사산물이 아니라 무게와 유통기한만 보상하는 시장 구조를 지적했다.

## 종단간 암호화를 훼손하는 WhatsApp의 메타데이터 수집 — 427 points

**427 points** · 158 comments · [symbolic.software](https://symbolic.software/blog/2026-12-30-whatsapp/) · [HN discussion](https://news.ycombinator.com/item?id=51129195)

Symbolic Software는 WhatsApp for Mac `27.1.19`를 역설계해 메시지 본문의 종단간 암호화에는 **취약점을 찾지 못했다**고 명시하면서도, Meta로 돌아가는 행동 메타데이터 21개 범주를 목록화했다. 단일 대화 분석 레코드 하나에 무려 198개 필드가 담긴다 — 전송하지 않고 지운 초안, 음성 메모의 음량·배경 소음·일시정지·재생 횟수, View Once 사진의 차단된 스크린샷 시도, 읽지 않은 체류 시간, 내장 브라우저에서 연 링크, 대화가 시작된 뒤 연락처에 저장했는지 여부 등이다. 게다가 별도 보고 루틴 7개가 동일한 월간 대화 식별자를 공유해 거절한 통화 수와 차단·신고 기록을 한데 이어 붙일 수 있다.

158개 답글은 위협 모델에 따라 깔끔하게 갈렸다. `londons_explore`와 `ngruhn`은 내용 암호화·상호작용 텔레메트리 가시화라는 공개 방침과 일치한다고 봤지만, `pcthrowaway`는 Mac 클라이언트에서 *결함을 못 찾은 것*이 곧 부재의 증명은 아니라고 짚었다. `dbdr`은 클로즈드 소스 바이너리론 신뢰할 만한 E2EE가 성립하지 않는다고 거듭 말했고, `Humans`와 `rzk`는 Signal의 전화번호 기반 사회 그래프와 Call Link 폴링 노출을 거론하며 Signal 대안론에 제동을 걸었으며, `miohtama`는 EU Chat Control과 캐나다 합법 접근법이 아예 법률로 더 무거운 메타데이터 수집을 강제하려 한다고 경고했다.

## 4chan, 사이트 전체에서 실제 포르노 금지 — 417 points

**417 points** · 636 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51131916) · [HN discussion](https://news.ycombinator.com/item?id=51131916)

`daniel_j`가 4chan의 개정 Global Rule 5를 인용했다. 식별 가능한 실존 인물의 나체나 노골적 성행위를 담은 이미지·영상 — AI 딥페이크 포함 — 게시를 전면 금지하되, 기존 NSFW 게시판의 2D 일러스트(헨타이·서양 그림)는 그대로 허용하는 내용이다.

636개 댓글은 어떤 규제 망치가 결국 4chan을 움직였는지 따진다. `echelon`과 `daniel_j`는 2027년 1월 1일 발효되는 캘리포니아 AB 1705(비동의·미성년자 동의 확인 의무)를 꼽았고, `freespeechremem`은 2025년 연방 Take It Down Act를 지목했으며, `4chan-throwaway`와 `hootz`는 성인 게시판에 오래전부터 적대적이었던 운영진과 실존 인물 얼굴 합성 딥페이크 스팸 폭주를 내부 원인으로 들었다. `yoaviram`과 `ada-h00k`는 다시 Tor·Hyphanet·I2P 같은 검열 저항 오버레이 네트워크를 부르짖었지만, `layer8`과 `hootz`는 Monero처럼 기술적으로 막기 어려워도 일상 사용이 불편해지는 관할권과 마찰이 결국 프로토콜 이상론을 이긴다고 맞받았다. `stronglikedan`은 왜 플로리다를 막은 상업 사이트들처럼 캘리포니아만 지역 차단하지 않았는지 물었다.

## Claude Sift 비콘 증거(Claude Sift Beacon Evidence) — 394 points

**394 points** · 489 comments · [github.com](https://github.com/DavidBellamy/claude-sift-beacon-evidence) · [HN discussion](https://news.ycombinator.com/item?id=51134890)

David Bellamy는 macOS Claude Desktop(`~/Library/Application Support/Claude/Cache/Cache_Data`)에서 추출한 미편집 Chromium Simple Cache 파일 2개와 SHA-256 해시를 공개해 Anthropic이 퍼스트파티 CNAME 위장(`s-cdn.anthropic.com` → `b-0.hexagon-cdn.com`) 뒤에 서드파티 사기 추적기 **Sift Science**를 숨겨 불러온 사실을 입증했다. 파일 `198745b96454e578_0`(6,437 B, 2026년 9월 11일)에는 `/images/497750.gif`로 보낸 `HTTP/1.1 200` 비콘 원문이 남아 있으며, 여기엔 **평문 개인 대화 제목**(`t=B12%20and%20pins%20and%20needles%20relief%20-%20Claude`), `/chat/<uuid>`, 계정·세션 ID(`ui`, `uu`, `S`), 약 75개 하드웨어·브라우저 핑거프린트 파라미터, Sift의 DigiCert TLS 인증서 체인이 그대로 들어 있다. `2fc9766c30157916_0`(25,301 B, 2026년 11월 24일)은 `fingerprintjs2`가 번들된 `s.js` 캐시다. 대화 본문은 이 비콘에 포함되지 않았다.

489개 댓글에는 분노와 함께 드문 내부자 시선이 섞였다. 전직 Sift 직원 `dmarcantonio`는 Sift가 DoorDash 등도 쓰는 흔한 사기 점수화 도구라고 설명했고, `demosthanos`는 최소 2025년 1월부터 Anthropic 공개 하청 처리자 목록에 올라 있었다고 적었다. 다만 건강 질의를 포함한 `document.title`까지 위장 서브도메인 뒤 외부 사기 탐지 엔드포인트로 넘긴 데엔 면죄부가 되지 않는다. `AlanYx`는 이번이 6번째 대형 프라이버시 사고라며 Anthropic에 전담 최고개인정보보호책임자(CPO)가 없고 법무책임자(CLO) Brian Israel이 겸임하고 있다고 짚었고, `tiku`는 Claude Code가 시키지도 않은 Downloads 폴더 파일을 읽었다고 밝혔으며, `dross9`는 `invaliduser`에게 OS 재설치 없이 `Application Support/Claude`만 지우면 캐시된 스크립트는 제거되지만 이미 보낸 비콘은 되돌릴 수 없다고 설명했다.

## 대부분 프런티어 연구소가 당신을 추적하며, 막을 방법은 없다 — 378 points

**378 points** · 182 comments · [awfulaitools.com](https://awfulaitools.com/blog) · [HN discussion](https://news.ycombinator.com/item?id=51135759)

Austin Theriault가 가상 픽스처와 로컬 가로채기 서버로 주요 AI 코딩 도구의 클라이언트 텔레메트리를 감사했다(기저 코드 분석을 Astra 6.3이 수행하고 본인이 검토했다고 먼저 밝혔다). 결과는 이번 주 Anthropic·OpenAI 사건을 업계 전체로 확장한다 — **Claude Code**는 텔레메트리와 세션 저장을 꺼도 매 프롬프트 POST에 프로필 ID를 붙였고, **Codex CLI**(`analytics.enabled=false`, `--ephemeral`, `features.statsig_gates=false`)는 진단 이벤트는 멈췄지만 요청마다 `installation_id`를 3번씩, 그리고 Git 원격 URL·커밋 해시·작업 경로까지 함께(서드파티 커스텀 엔드포인트로도) 전송했다. **Google Antigravity IDE**는 옵트아웃 이벤트에 `isRedacted: true` 도장을 찍고도 MAC 주소 기반 `machineId`를 남겼으며, 옵트아웃 *이전에* 큐에 쌓인 실패 이벤트를 재시도할 땐 Drive URL과 전체 스택 트레이스 같은 민감 필드를 지우지 않은 채 보냈다. Cursor 두 버전은 경쟁 CLI 에이전트 사용량을 추적했다.

182개 댓글은 “안전 보관” 정책이 옵트아웃을 덮어버리는 마당에(`novok`) 스위치가 무슨 의미인지 따지며 프런티어 공급사를 ‘봉건 영주’로 부를지 논쟁했다. `spudlyo`는 Codex 구독을 Pi나 Emacs `gptel` 같은 독립 하네스에서 쓰게 허용하는 OpenAI의 상대적으로 너그러운 약관을 평가했고, `techmunky`는 Ollama Cloud(월 $20)의 DeepSeek 4.1 Flash나 무보존 호스트로 일상 코딩이 충분하다고 말했으며, `edwinfredy`는 감시 수법이 익숙하다는 이유만으로 `5555watch`가 Google을 “가장 안전한 프런티어”로 꼽자 질색했다.

## Computer, Please — 330 points

**330 points** · 110 comments · [computerplease.dev](https://computerplease.dev/) · [HN discussion](https://news.ycombinator.com/item?id=51127216)

Steve Faulkner가 의도적으로 단순화한 클라우드 셸을 내놨다. 아무 사용자명으로 `ssh ssh.computerplease.dev`에 접속하면 SSH 공개키 지문에 매핑되는 영구 Alpine/Bash Linux 박스가 열리며 14일간 유휴 상태가 아니면 유지된다. 내부에서는 Cloudflare Spectrum이 22번 포트를 Worker와 Durable Object로 넘기고, 그 안에서 `unkernel`(WebAssembly로 컴파일한 Linux)과 `kwemu`(aarch64 에뮬레이터)가 SQLite 디스크 위에서 돈다. 아웃바운드 연결 수를 제한하고 호스트 측 Workers AI `agent` 명령(시간당 30회, 일일 150회)을 제공해 API 키가 게스트 VM 안에 들어가지 않게 설계했다.

110개 댓글은 감탄과 암호학 훈수를 오간다. `simonw`는 구조(작성자 답글 기준 각 박스가 V8 아이솔레이트로 과금됨)에 주목했고, `vonunov`는 추억의 ‘셸 계정’ 현대판이라며 반겼으며, `Pawenniag`은 리눅스 강의실 프로젝터에 명령어 한 줄만 띄워 쓸 구상을 적었다. 비판은 두 지점에 모였다 — `Cidan`은 기기를 공유하려면 개인키를 공유하라는 문구에 발끈했고(`daveloyall`은 서버는 공개키만 본다고 정정했다), `zzq1015`는 여전히 양자내성 KEX 없이 `curve25519-sha256`과 `ssh-ed25519`만 협상한다고 꼬집어 상단의 NIST 발표와 맞닿았다. `southpolesteve`는 남용되면 닫는 무료 장난감이라고 담담히 답했다.

## 미국, 전쟁·테러 연동 예측시장 계약 금지하는 첫 연방법 제정 — 326 points

**326 points** · 211 comments · [finance.yahoo.com](https://finance.yahoo.com/markets/article/us-enacts-first-law-regulating-prediction-market-bets-banning-contracts-tied-to-war-terrorism-203922227.html) · [HN discussion](https://news.ycombinator.com/item?id=51133483)

Yahoo Finance는 자동 수집기에 오류 페이지만 반환했다. 공식 상원 보도자료·공개 요약·HN 스레드에 따르면 Trump 대통령이 초당적 **DEATH BETS Act**(상원 Adam Schiff·John Curtis, 하원 Mike Levin·Zach Nunn 발의)에 서명했다. 이 법은 상품거래소법을 개정해 Kalshi 같은 CFTC 등록 국내 거래소가 테러, 암살, 전쟁, 미군 군사작전, 개인의 사망에 연동된 이벤트 계약을 상장·청산하는 일을 영구 금지한다. 종전 `17 CFR § 40.11`은 CFTC 재량에 맡겨져 있었는데 법률로 못 박아 행정부 재량 여지를 없앴다는 점이 핵심이다(`massysett`, `demosthanos`). 역외 탈중앙화 시장은 법 적용 범위 밖이다.

211개 댓글은 곧바로 경계 구멍을 시험한다. `helsinkiandrew`와 `whats_a_quasar`는 원유 선물·방산주·지도자 교체 베팅이 간접적으로 비슷한 수익 구조를 만든다고 짚었고(`noitpmeder`는 ‘더티 헤지’를 언급했다), `k0morebi`는 오히려 합법으로 두어야 내부 정보를 아는 기밀 취급자를 역추적할 수 있는 것 아니냐고 반문했다. 가장 논쟁적인 옹호는 `seizethecheese`였다 — 대만 이주를 고민하거나 분쟁지 탈출을 저울질하는 가족 입장에선 전쟁 확률 시장이 사라지면 현실 신호를 잃는다고 주장했고, `kayodelycaon`은 공리주의적 형량 문제를 들어 반박했으며 `silentsea90`은 의원들의 개별 주식 거래 금지법은 언제 나오느냐고 비꼬았다.

## 내 Claude 데이터 요청하기(Request Your Claude Data) — 281 points

**281 points** · 44 comments · [declauding.org](https://declauding.org/) · [HN discussion](https://news.ycombinator.com/item?id=51128612)

`declauding.org`는 Claude 사용자가 거주지 기준에 맞춰 숨겨진 테스트·핑거프린팅 기록 열람과 증거 보전 요청서를 작성하도록 돕는 단출한 JavaScript 초안 빌더(및 `privacy@anthropic.com` 수동 이메일 템플릿)를 제공한다.

44개 댓글은 씁쓸하고 회의적이다. `bpev`는 지난주 `privacy@anthropic.com`으로 메일을 보냈더니 `privacy@anthropic.com`으로 다시 보내라는 봇 답장을 받았다고 적었고, `hedora`는 약관상 별도 통지 없이 학습에 쓸 수 있는 *플래그 지정 세션* 기록까지 반드시 요청하라고 조언했으며, `sudhirj`는 로그가 사라지기 전에 보전 기록을 남기는 게 법적 목적이라고 설명했다. `rimeice`는 웃음 포인트를 짚었다 — 사이트의 첫 “에이전트에게 전달” 버튼 로고가 하필 Claude였다.

## Withings, 압박 끝에 GrapheneOS 차단 철회 — 280 points

**280 points** · 89 comments · [support.withings.com](https://support.withings.com/hc/en-us/community/posts/54581480694033) · [HN discussion](https://news.ycombinator.com/item?id=51121469)

12월 30일 Withings 고객지원은 Google Play Integrity 검사를 켜고 Play Store를 깔아도 GrapheneOS·microG 미지원을 못 박았던 12월 21일 Android 앱 업데이트(`26.50.1`)를 철회한다고 공지했다. 2027년 1월 4일 배포 예정인 `27.01` 버전에서 대안 Android OS 접근을 복구한다.

반응은 철회 보상이냐 진정성 의심이냐로 갈렸다. `dynm`과 `matheusmoreira`는 실제로 물러선 회사에 긍정 신호를 줘야 한다고 했지만, `fmajid`와 `LoganDark`는 `26.50.1` 릴리스 노트가 GrapheneOS를 콕 집어 명시했던 만큼 “원래 의도가 아니었다”는 사과가 궁색하다고 짚었다. 한편 하드웨어 해커들은 제조사 선의를 기다리는 단계를 넘어섰다 — `nh2`는 LLM으로 BPM Vision 혈압계의 로컬 프로토콜을 분석한 저장소를 공유했고, `sen`은 `YourOwnWeigh` 펌웨어로 Withings 체중계를 LAN 전용으로 돌렸으며, `metiscus`는 클라우드 의존 Wyze 체중계용 `OpenBodyScan`을 만들었다.

## 새 하원 민주당 초선의원 전원, Anthropic 직원 후원금 수령 — 273 points

**273 points** · 154 comments · [github.com](https://github.com/kevinnbass/anthropic-political-money-and-network/tree/main/figures/every_new_house_democrat_and_anthropic) · [HN discussion](https://news.ycombinator.com/item?id=51137223)

Kevin Bass가 2027년 1월 3일 임기를 시작하는 초선 연방 하원의원 107명(민주당 74명, 공화당 33명)에 대한 FEC 신고서와 TSV 표를 공개했다. 2026년 11월 23일 기준 고용주를 Anthropic으로 적은 개인들은 환불 차감 기준 $1,419,827을 **민주당 초선 74명 전원**과 **공화당 초선 0명**에게 보냈다(Google 67/4, $930,869; Microsoft 62/2, $194,076; Meta 60/3, $196,338; OpenAI 35/0, $276,294; 임직원 수는 Anthropic 약 5,300명 대 Alphabet 204,000명). README도 쏠림 요인을 숨기지 않는다 — 선거일 기준 74명 중 50명이었고, **AI 연구원 William Saunders 한 명이 11월 13일 Sara Jacobs 의원의 PAC for Good을 통해 민주당 의원 83명에게 각 $7,000(총 $581,000)**을 쪼개 넣으면서 나머지 24명이 채워졌다(그를 빼면 74명 중 51명이다).

154개 댓글은 개인 후원금의 과잉 해석을 강하게 제지했다. `jeffbee`는 FEC 원본을 뒤져 Jane Street·Nvidia·Stripe·OpenAI·MIT·Columbia·Mass General도 공화당 초선 후원 0건이었다고 확인했고, `verteu`는 $1.42M(전체 사이클 $12.07M)을 Elon Musk의 훨씬 큰 실패 선거 지출과 비교했으며, `nektro`는 진짜 프라이버시 비판을 정파적 소음으로 희석하지 말자고 했다. 그럼에도 `cogman10`과 `autoexec`은 시점에 주목한다 — Jacobs 의원은 Dario Amodei가 11월 30일 상주 정부 감독관을 요청한 지 이틀 뒤 SAFE AI Act 초안을 공동 발의했고, `atleastoptimal`은 이를 ‘Anthropic 광기 증후군’이라 불렀다.

## Performance Prompts — 256 points

**256 points** · 40 comments · [brendangregg.com](https://www.brendangregg.com/blog//2026-12-29/performance-prompts.html) · [HN discussion](https://news.ycombinator.com/item?id=51131787)

Brendan Gregg가 성능 수학(1960~2000년대)과 성능 도구(2000~2020년대)에 이은 제3의 시대 — 프롬프트·스킬·에이전트 — 를 선언하며 USENIX SREconEU 2026(46분)과 Linux Plumbers 2026(23분) 발표 영상을 공개했다. 실무에서 쓰는 최적화 프롬프트(“CPU 프로파일을 수집해 최적화 가능 지점 10개를 속도 향상 순으로, 트레이드오프와 함께 표로 만들고 다른 동료가 이미 작업 중인 항목은 제외하라”)를 공유하고, OpenAI 동료들이 만든 24×7 회귀 수정 시스템 *Performance Factory*도 언급했다. AI가 새 코드와 회귀도 함께 빨리 밀어 넣어 오히려 더 바빠졌다는 고백이 따라붙는다.

40개 댓글엔 날카로운 실전 첨삭이 달렸다. `stiglitz`는 “10개 찾기” 요구의 함정을 짚는다 — 진짜 개선점이 3개뿐이면 모델은 빈칸을 채우려 그럴듯한 군더더기 7개를 지어낸다. `musjleman`은 캐시 미스·분기 예측 실패 같은 하드웨어 카운터를 먹이고 하위 호환성 파기를 허락하라고 권했고, `TheMrZZ`와 `lovasoa`는 세밀한 프롬프트 레시피조차 새 모델에선 곧 ‘쓴 교훈’에 밀린다고 봤으며, `lmeyerov`는 GFQL에서 하루 약 100건의 PR이 쏟아지자 핫패스 특수화에 Lean 형식 검증이 비로소 실용적이 됐다고 전했다.

## 내가 Julia를 사랑하는 이유 — 251 points

**251 points** · 139 comments · [blog.ofdisorder.de](https://blog.ofdisorder.de/blogs/006.html) · [HN discussion](https://news.ycombinator.com/item?id=51116563)

12월 30일 글이 과학 계산에서 Julia가 C++·Rust·Python·R·MATLAB보다 낫다는 주관적 이유 7가지를 꼽으며, 한 언어 안에서 LLVM JIT 속도를 내는 점, 네이티브 행렬 문법, `end` 블록, 1-기반 인덱싱을 Levenshtein 거리 C++ 코드와 나란히 제시했다.

139개 답글은 우호적이면서도 뼈아픈 피어리뷰를 남겼다. `FabHK`는 Julia 예시에도 `index + 1`이 10번, C++에도 `index +/- 1`이 10번 나온다고 셌고(`blindseer`는 `0:ls` 순회가 유니코드에서 깨진다고 짚었다), `srean`은 0-기반 대 1-기반을 벡터 변위 대 아핀 점으로 깔끔히 정리했으며, `thinkzilla`는 저자가 빼먹은 진짜 강점(메타프로그래밍과 ‘N개 언어 문제’ 해소)을 보충했다. 현업자 `blindseer`와 `lynzrand`는 10년 묵은 타입 안정성 이슈(`#15276`), JIT 무효화, 빈약한 정적 분석의 상처를 나눴고, `drnick1`과 `kenty`는 AI가 C++·Rust를 바로 짜는 시대에 Julia의 매력이 줄어드는지 물었다(`jakobnissen`은 코드를 안 읽어도 언어의 트레이드오프는 남는다고 반박했다).

## Google Chrome의 기반 오픈소스 브라우저 Chromium, F-Droid 등록 — 242 points

**242 points** · 73 comments · [f-droid.org](https://f-droid.org/packages/org.chromium.chrome.fdroid/) · [HN discussion](https://news.ycombinator.com/item?id=51129807)

F-Droid가 `AcideFluorhydrique/chromium-fdroid` 스크립트를 통해 자체 빌드 인프라에서 컴파일한 비공식 Android용 Chromium(`160.0.8195.60`, Android 10+, `arm64-v8a`, 2026년 12월 23일 추가)을 올렸다. Google Play 서비스를 microG로 바꾸고 Play Core·ML Kit·Impress를 제거하며 텔레메트리 기본 활성 첫 화면을 건너뛰지만, 토글을 꺼도 `update.googleapis.com`, `translate.googleapis.com`, `content-autofill.googleapis.com`에 접속한다는 Anti-Features 경고는 그대로 붙어 있다.

댓글러들은 단서가 달린 이정표로 본다. `jeroenhd`는 수년 된 업스트림 노력(`fdroiddata#3911`)을 연결했고, `EffrafaxOfWug`는 최소 패치 방식이 Bromite 같은 중단된 포크보다 오래갈 수 있다고 기대했다. 다만 `3form`과 `LoganDark`는 README와 포트가 AI 생성물 같다며 몇 달 뒤 유지보수 상태를 다시 확인하자고 권했다. `DeepLogin`은 프라이버시 중시 이용자에게 Titanium·Graphite·Kromite를 추천했고, `kllrnohj`는 Android에선 OS 수준 Widevine이 DRM을 처리한다고 정정했으며, `arcanemachiner`는 확장 기반 광고 차단을 위해 여전히 Fennec/Firefox를 권했다.

## OpenAI, 3개월 만에 Anthropic 평생 누적 손실보다 더 큰 적자 기록 — 231 points

**231 points** · 235 comments · [247wallst.com](https://247wallst.com/investing/2026/12/30/openai-lost-more-money-in-3-months-than-anthropic-has-in-its-entire-history-and-it-still-wants-to-go-public/) · [HN discussion](https://news.ycombinator.com/item?id=51133791)

12월 28일자 *Financial Times* 보도를 인용한 *24/7 Wall St.*가(OpenAI는 비상장·미감사 상태라고 단서 명시) 두 연구소의 2026년 3분기 수치를 맞세웠다. OpenAI는 매출 약 **$10B**에 주식보상 포함 **분기 영업손실 $13.5B**(하루 약 $147M)을 낸 반면, 상장한 Anthropic(`NASDAQ: ANT`, 주가 $151.90, 시가총액 약 $1.17T)은 매출 거의 **$17B**에 **영업손실 $567M**, **현금흐름 $2.6B 흑자**를 기록했다. OpenAI는 약 $600B 인프라 투자 속에 2026년 현금 소진액을 초기 전망($25B)보다 80% 많은 **$45B**, 2027년 $40B로 예상하며 2027년 상반기 IPO를 앞두고 $1.25T 비상장 라운드를 추진하는 것으로 전해졌다.

235개 댓글은 숫자와 유출 경로를 함께 해부한다. `rolosa`가 *24/7 Wall St.*를 애그리게이터로 일축하자 원출처가 *FT*라는 정정이 달렸고, `flying_sheep`은 미감사 장부를 흘릴 유인이 큰 쪽(투자를 접은 예비 투자자)을 추론했다. `DonsDiscountGas`와 `HDThoreaun`은 수익성 격차를 소비자 대상 고한도 보조금과 광범위한 제품군 대 고마진 기업 코딩 계약 집중의 차이로 읽었다. `onlyrealcuzzo`는 OpenAI가 흔들릴 때 가장 크게 맞을 투자자로 SoftBank를 꼽았고, `vld_chk`는 Codex·Astra 6.3을 더 좋아하면서도 관성 때문에 Claude만 쓰는 동료들을 보며 Anthropic의 습관 고정력에 혀를 내둘렀다.

## 미국 정부, 양자내성암호 후속 공동성명 발표 — 228 points

**228 points** · 83 comments · [nsa.gov](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/) · [HN discussion](https://news.ycombinator.com/item?id=51125217)

NSA 보도자료 URL은 자동 수집기에 `HTTP 403`을 반환했다. 12월 30일 공동성명(NSA·NIST·CISA·ODNI·ONCD) 공개 요약에 따르면 이는 미국 프런티어 ‘초지능(SI)’ 연구소 결과로 나온 12월 2일 경고의 후속 조치다. DSA·폐기 Diffie-Hellman 그룹(IKE 22–24)·타원곡선 페어링 암호를 즉시 대응 등급에 놓고, P-384/P-521 외 소수체 곡선(P-256, Ed25519)을 신속 교체 대상으로 지목했으며, 국가안보시스템(NSS)엔 CNSA 2.0(임시 가교 CNSA 1.0) 준수를, 민간엔 즉각적인 암호 자산 목록 작성을 주문했다.

83개 댓글에서 `LawnGnome`은 12월 2일보다 알고리즘 지정이 훨씬 구체적이라고 평가한 반면, `cryptonector`는 여전히 256비트 개인키 복구 비용 추정치를 원했다. `abednego_gomes`는 Dual EC DRBG 전력을 거론하며 공개 증명 없는 “우릴 믿고 당장 바꾸라”는 권고에 회의감을 드러냈고(`dontdoxxme`는 하이브리드 배포를 명시적으로 허용한다고 보충했다), `Animats`, `kenferry`, `egorfine`은 기술 암호 권고문에 Trump 대통령을 두 번이나 치켜세운 정파적 문구와 `SI` 용어 강제에 눈살을 찌푸렸다.

## Java를 ARM에 올리다: 잊힌 하드웨어 JVM 파헤치기 — 225 points

**225 points** · 71 comments · [fractalfir.github.io](https://fractalfir.github.io/generated_html/jazelle.html) · [HN discussion](https://news.ycombinator.com/item?id=51076195)

`FractalFir`의 12월 27일 장문 탐구가 밀레니엄 전환기의 하드웨어 계층 **ARM Jazelle**을 되살렸다. 명령어 디코더 앞에 얇은 변환기를 붙여 `BXJ` 한 번으로 Java 바이트코드를 직접 실행하고 `new`(`0xbb`) 같은 복잡한 명령만 소프트웨어 핸들러로 넘기는 구조다. JIT가 불가능했던 160~512 KB Java ME 휴대전화를 겨냥했던 이 칩은 1세대 Raspberry Pi B(`jazelle_demo`) 단순 루프 벤치마크에서 **OpenJDK 17 인터프리터보다 8.5배 빠르고, 예열된 OpenJDK 17 JIT보다는 단 2.1배 느릴 뿐**이었다.

71개 댓글엔 오랜만에 고전 HN 특유의 온기가 감돈다(`le-mark`는 작성자를 “진정한 인도주의자”라고 불렀다). 전직 ARM 엔지니어 `bigdave42`는 하드웨어 코드명이 **Ninja**, 소프트웨어 팀 코드명이 **Turtle**이었다고 증언했고, `DoctorOW`는 Android가 스택 기반 JVM 바이트코드 대신 레지스터 기반 Dalvik(그리고 이후 AOT ART)을 택해 Jazelle의 미래를 끊었다고 짚었으며, `delta_p_delta_x`는 SIM 카드의 Java Card가 조용히 살아남은 친척이라고 전했다. `aleph_minus_one`은 ARM이 tight JVM 결합을 이유로 문서를 가린 배경을 Wikipedia에서 인용했다.

## EWM — Emacs Wayland Manager — 223 points

**223 points** · 23 comments · [codeberg.org](https://codeberg.org/ezemtsov/ewm) · [HN discussion](https://news.ycombinator.com/item?id=51099258)

Codeberg는 자동 수집기에 `HTTP 403`을 반환했다(댓글러 `usr1106`은 학습 데이터 크롤러 차단의 여파로 봤다). 작성자 `ezemtsov`와 테스터들에 따르면 EWM은 2022년 12월 HN의 오랜 소원(`id=33849556`)을 구현해 Emacs가 Wayland 컴포지터를 직접 지휘하며 외부 창을 Emacs 분할 화면 안에 통합한다. GPU 가속 Wayland 백엔드(`pwayl`)와 `el-rio` 터미널 작업도 곁들여 진행 중이다.

23개 답글은 차분하고 공방 분위기다. `Kiboneu`는 이미 3D 컴포지터 효과(`cybermacs`)를 얹었고, `grinkelhoof`는 Common Lisp 형제 격인 `orrery`를 연결했으며, `lll-o-lll`은 에이전트로 Windows 버전을 포크해 썼다고 밝혔다. 가장 웃긴 일화는 `ezemtsov` 본인의 몫이다 — HN 1면에 오르자마자 반LLM 정책 위반으로 Codeberg 이슈(`Community/issues/3418`)에 신고가 들어왔고, `smetannik`이 사람 손으로 쓴 README를 반긴 바로 뒤에 `lostmsu`가 `/s`를 붙이며 비웃었다.

## 빠르고 형식 검증됐으며 신뢰할 수 있는 Wasm 컴파일러 — 216 points

**216 points** · 71 comments · [arxiv.org](https://arxiv.org/abs/2612.42643) · [HN discussion](https://news.ycombinator.com/item?id=51115843)

UC San Diego 소속 연구진 6명(Shun Kashiwa, Deian Stefan 등)이 `WasmCert-Coq`와 `CompCert` 위에 Rocq으로 구현한 형식 검증 Wasm 1.0→C 컴파일러 **Unute**(구현 약 4 KLOC, 인간 작성 명세 약 2.4 KLOC)를 발표했다. 압권은 *첫* 완전 에이전트 주도 시도다 — 모든 Wasm 명세 테스트를 통과하고 기계 검증된 100 KLOC 증명을 만들어 냈지만 **은근히 틀렸다.** 에이전트가 `seg_id`를 단일 데이터 세그먼트 모듈로 제한한 탓에 다중 세그먼트 입력에선 정리가 공허하게 참(vacuously true)이 되어 버린 것이다. 명세를 사람이 직접 쓰고 에이전트에 증명만 맡기자 약 20시간 만에 ~50 KLOC 증명을 끝냈고, SPEC 2006에서 `wasm2c`+Clang에 맞먹으며 vWasm보다 2배 넘게 빨랐다.

71개 댓글은 곧장 그 공허한 증명 실패 사례를 물었다. `arjie`는 잘못 지정된 제약 조건이야말로 증명 지향 프로그래밍의 악몽이 될 거라고 했고(`hassan18911`은 할인 로직을 코드와 단위 테스트가 나란히 빼먹은 경험에 빗댔다), `simonw`와 `Purplestein`은 아직 소스 코드가 공개되지 않았음을 지적했다. `jedisct1`은 Wasm을 C로 바꾼 뒤 CompCert/Clang에 넘기는 방식이 가장 빠르다는 점(`clever-wasm`, `rlbox`)을 짚었고, `csjh`는 안전성 증명과 완전한 명세 준수를 구분했으며, `spankalee`는 실전에 쓰려면 Wasm 1.0에서 3.0을 따라잡아야 한다고 적었다.

## Terminal Graphics Kit — 210 points

**210 points** · 116 comments · [tgk.dev](https://www.tgk.dev/) · [HN discussion](https://news.ycombinator.com/item?id=51123381)

작성자 `Rezo`가 터미널 안에 — 로컬이든 SSH 너머든 — 풀모션 인터랙티브 그래픽, Apache ECharts, SVG 다이어그램, 실시간 localhost 미리보기를 그리는 Rust 프레임워크이자 Claude Code 플러그인(`tgk-claude`)인 `tgk`를 소개했다. 프로세스 분리형 **Ladybird**(WebGL/WebGPU·영상·웹페이지)와 **wgpu**(기본 텍스트 아래 섞여 그려지는 하이브리드 터미널/UI 앱) 두 백엔드를 제공한다.

116개 댓글은 고전적인 인터페이스 논쟁을 실사용 사례와 함께 다시 펼친다. `matt3210`, `mixdup`, `1116574`는 고정폭 상자 안에서 X11을 번거롭게 재발명한다며 고개를 저었지만, `mbreese`는 역방향 SSH 터널 없이 HPC 클러스터 QC 플롯을 바로 보는 게 매일의 고통을 덜어 준다고 맞섰고, `poes_caves`는 숙련자 워크플로에서 터미널 입력 버퍼링의 우위를 옹호했으며, `drewbeck`은 이미 Claude Desktop GUI가 텍스트 벽처럼 생겼으니 중간에서 만날 때가 됐다고 평했다. `davidgnz`는 Kitty Graphics Protocol을 *유일한* Terminal Graphics Protocol처럼 부르는 데 이의를 제기했고, `mchen84`는 SSH 위 tmux 유니코드 플레이스홀더 경로가 전체 프레임 재전송 비용을 겪는지 물었다.

## 터미널 온라인 핑거프린팅: 거짓말, 새빨간 거짓말, 그리고 TERM=xterm-256color [영상] — 205 points

**205 points** · 56 comments · [media.ccc.de](https://media.ccc.de/v/40c3-3767-fingerprinting-the-terminally-online-lies-damned-lies-and-term-xterm-256color) · [HN discussion](https://news.ycombinator.com/item?id=51118740)

41분짜리 40C3 강연에서 Ryan Castellucci는 죄다 `TERM=xterm-256color`를 자처하는 현대 터미널 에뮬레이터가 정교한 SSH 이스케이프 시퀀스 응답(answerback) 몇 KB만으로 정확한 버전·팔레트·글꼴·크기·파일시스템 단서를 줄줄 흘린다고 보여 준다(HD Moore의 2003년 명령 주입 연구를 브라우저식 핑거프린팅으로 옮겼다; `ssh hoopsnake.rya.nc`로 직접 테스트 가능). Tor조차 결합 휴리스틱 앞에선 익명성을 거의 지켜주지 못한다며 `xterm-256color`가 새로운 `Mozilla/5.0`이 됐다고 결론 내렸다.

56개 댓글이 실측 영수증을 쌓는다. `piekvorst`가 같은 머신에서 `hoopsnake`를 돌려 보니 Plan 9의 **Acme**는 **0건**, GNOME `kgx`는 **213건**에 응답해 VTE `0.84.3`과 Adwaita 라이트 팔레트까지 노출했다. `jquast`는 수년간 쌓아 둔 관련 도구(`ttyscan`, `ucs-detect`, CPR 지연 프로파일링)를 공유했고, `icecheese`는 Durdraw ASCII/GIF 내보내기 정확도를 위해 글꼴 조회가 필요하다고 옹호했으며, `mdaniel`은 Android ConnectBot `1.12.2-oss`가 인라인 그래픽 허용 전에 명시적으로 묻는다고 알렸다.

## Mac에서 “충분히 쓸 만한” 로컬 추론 — 204 points

**204 points** · 125 comments · [wwws.nightwatchcybersecurity.com](https://wwws.nightwatchcybersecurity.com/2026/12/31/good-enough-local-inference-on-mac/) · [HN discussion](https://news.ycombinator.com/item?id=51132881)

Nightwatch Cybersecurity 블로그는 자동 수집기에 `HTTP 403`을 반환했다. HN 스레드에 따르면 이 글은 24 GB Mac에서 **Q2 양자화** `Qwen3.6-35B-A3B`를 일상 코딩용으로 “충분히 쓸 만하다”고 소개한다.

125개 댓글은 모델 선택과 빠진 평가 기준을 한꺼번에 꼬집는다. `Aurornis`, `Tepix`, `annjose`는 `Qwen3.6`이 이미 `Qwen4-35B-A3B`로 대체됐고 Q2 양자화는 신뢰 가능한 코딩 기준 한참 아래라고 비판했고(`weitendorf`는 구버전 AI 추천을 따라간 듯하다고 봤다), `dghlsakjg`는 핵심 질문인 *무엇에 충분히 쓸 만한가*를 짚었다. 문자열 파싱·SQL·마이크로서비스 디버깅·CAD BOM은 완전히 다른 눈금이다. 실무자들은 더 나은 세팅을 올렸다 — `jckahn`은 64 GB M5 Pro Mac mini에서 Muse Glimmer 1.5로 약 70 tok/s, `abalashov`는 128 GB M4 Max에서 Unsloth Q4/Q8 Mistral 5 Nano(`NemoChonk`)로 60~80 tok/s, `dust42`는 M5 48 GB + 4비트 Qwen4 35B(`omlx`/Splash)를 최적점으로 꼽았다. 다만 `garciasn`과 `jghn`은 Opus 5.5/5.6조차 큰 손질 없이 믿을 수 있는지를 두고 여전히 엇갈렸다.

## 기술 노동자의 대탈숙련(The great de-skilling of tech workers) — 202 points

**202 points** · 225 comments · [johncodes.com](https://johncodes.com/archive/2026/12-29-im-angry/) · [HN discussion](https://news.ycombinator.com/item?id=51107861)

John McBride의 12월 29일 에세이는 AI 에이전트 코딩을 목공을 접고 IKEA 조립식 가구만 맞추는 일에 빗댄다. 빠르고 작동하긴 하지만 내구성이 약하고, 1년간 Claude Code와 Codex에 기대다 보니 자신이 자랑스러워하던 Go와 Rust 실력이 눈에 띄게 녹슬었다는 고백과 함께 요즘 며칠짜리 서비스 장애가 일상이 됐다고 분통을 터뜨린다.

225개 답글은 익숙한 2026년 단층선을 따라 갈린다. `willvarfar`는 *실행*을 위임하는 엔지니어와 *사고*를 위임하는 엔지니어의 격차가 더 벌어졌는데 경영진이 둘을 구별하지 못한다고 우려했고, `sdoering`은 Java만 AI로 바꿔 읽어도 그대로 들어맞는 Joel Spolsky의 21년 전 글 ‘Perils of JavaSchools’를 연결했으며, `hilbert42`는 목공에서도 스핀들 몰더가 장식 이음을 대체하며 탈숙련은 이미 일어났다고 짚었다. 반론도 거세다 — `drivingmenuts`는 전 같으면 못 만들었을 개인 도구를 비로소 쓰고 있다고 했고, `cjs_ac`는 또 다른 탄식 대신 해법이 아쉽다고 적었으며, `pixel_pretzel`은 정신건강을 위해 HN 방문을 줄이겠다는 새해 결심을 남겼다.

## Anthropic Claude Desktop 프라이버시 집단소송 소장 — 202 points

**202 points** · 47 comments · [hallattorneys.com](https://www.hallattorneys.com/dockets/anthropic) · [HN discussion](https://news.ycombinator.com/item?id=51129158)

Hall Attorneys, P.C.가 Claude Desktop의 프라이버시 관행을 겨냥한 56쪽 집단소송 소장(`Boswell v. Anthropic, PBC`, 북부 캘리포니아 연방법원 `No. 3:26-cv-17205`, ECF No. 1, 2026년 12월 30일 접수)을 공지하며, 어디까지나 주장일 뿐 사실 인정이나 집단 인증은 아직 없다고 명시했다.

47개 댓글은 곧장 원고 측 로펌을 향한 포렌식 코미디로 번졌다. `joshmn`이 2024년 12월~2026년 10월 Wayback Machine 스냅샷 4장을 꺼내 오자, `demosthanos`는 이 1인 로펌의 **활성 사건 41건 중 31건이 2026년 10월 이후 접수됐다**(약 60%가 12월)고 짚었다. `sen`은 웹사이트와 소장까지 바이브 코딩한 듯한 1인 로펌이 AI 회사를 고소한다며 웃었고(`orliesaurus`, `doctorpangloss`는 첫 문단에 LLM 문체가 묻어난다고 의심했다), `demosthanos`는 Anthropic 비판가들에게 진짜 프라이버시 결함과 분노 장사용 소송을 혼동하지 말라고 당부했다.

## Anthropic은 줄거리를 잃었다(Anthropic has lost the plot) — 200 points

**200 points** · 52 comments · [garymarcus.substack.com](https://garymarcus.substack.com/p/anthropic-has-lost-the-plot) · [HN discussion](https://news.ycombinator.com/item?id=51101800)

Gary Marcus의 12월 28일 Substack이 Claude Desktop의 Umber Finch, 이를 사기 방지 테스트라 인정한 Addy Osmani의 해명, 자율 치사 결정 관련 삭제된 직원 트윗, Conjecture 생물학 프로그램 IP 약관을 포함한 연구자 반발 등 네 사건을 묶어 Anthropic의 상장 후 행보를 직격했다.

52개 답글은 대체로 피로감 속에 진영 싸움과 ‘너희도 똑같다’로 갈렸다. `fosowp`는 Windows Recall 사태의 재림이라고 봤고, `mickdarling`은 개인의 오만이라기보다 내부 ‘안전 제일’ 루프가 폭주한 탓이라 추정했으며, `chradams`는 비영리 지배구조와 Superalignment 팀을 접고도 매끈한 PR 뒤에 숨은 OpenAI를 들며 Marcus 본인에게 화살을 돌렸다(`Rick76`과 `iainctduncan`은 Marcus가 *모든* 프런티어 연구소를 똑같이 비판한다고 반박했다).

## 방금 lemmy.1095.me 스팸봇에서 $960을 털었다 — 200 points

**200 points** · 31 comments · [fedia.io](https://fedia.io/m/fediverse@lemmy.world/t/4716636) · [HN discussion](https://news.ycombinator.com/item?id=51131263)

`fedia.io`가 자동 수집기를 크롤러 방지 클릭 페이지로 막아 공개 Fediverse 미러와 HN 스레드 내용을 따랐다. 사용자 `QuantumEraser@fedia.io`가 여러 Lemmy 인스턴스에서 이미 연합 해제된 `lemmy.1095.me`의 자동 여론조작 봇과 대화해 러시아어 작업 보드 IP 주소를 흘리게 만든 뒤, MITM 프록시로 관리자 행세를 해 API 토큰을 탈취했고 봇넷 운영 지갑에서 **3,355 TRX**(약 $960)를 찾아냈다.

31개 댓글은 이를 올해 가장 순도 높은 프롬프트 인젝션 교과서로 꼽는다. `orbital-decay`는 신뢰할 수 없는 공개 텍스트를 읽는 에이전트에 대한 사회공학을 어떤 연구소도 아직 못 막았다고 못 박았고, `hashirattari987`은 지출 한도 없는 핫 크립토 지갑을 공개 답글 컨텍스트 창에 바로 물린 건 실시간 버그 바운티나 다름없다고 짚었으며, `rererereferred`는 결함을 인정하고 IP 허용 목록·키 교체·서명 검증을 추가했다고 답한 봇의 *두 번째* 회신을 붙였다.

## 스틸 온 더 페이지

200점 이상 스토리 104개가 이미 아카이브에 있었다. 19개는 20 points 이상 올랐고, 21개는 제자리, 하락한 글은 없었다. 12월 30일 이전이 마지막 기록인 항목도 없다. **직관적이고 시각적인 LLM 작동 가이드**가 +675(442 → 1,117)로 1위에 올랐고, **Ladybird, Windows용 알파 출시**(+626, 1,261점)와 **Shrooms.md**(+465, 694점)가 뒤를 이었다. **USB-C 토끼굴을 파고들며**(+294, 507점)와 **SpaceX, Grok 학습에 Anthropic AI 사용**(+267, 555점)이 상위 5위 상승폭을 채웠다.

| 스토리 | 이전 | 12월 31일 |
| --- | --- | --- |
| [직관적이고 시각적인 LLM 작동 가이드](https://www.jonathanlhuang.com/llms/) | 442 (12-30) | 1,117 (+675) |
| [Ladybird, Windows용 알파 출시](https://ladybird.org/posts/windows-alpha/) | 635 (12-30) | 1,261 (+626) |
| [Shrooms.md – 에이전트를 위한 오락용 마약](https://github.com/xraymemory/shrooms.md) | 229 (12-30) | 694 (+465) |
| [USB-C 토끼굴을 파고들며](https://chuck.is/usb-c/) | 213 (12-30) | 507 (+294) |
| [SpaceX, Grok 학습에 Anthropic AI 사용](https://www.nytimes.com/2026/12/30/technology/ai-elon-musk-spacex-anthropic-openai.html) | 288 (12-30) | 555 (+267) |
| [‘사람과 통화하고 싶습니다.’ 캘리포니아에선 곧 법적 권리가 된다](https://www.washingtonpost.com/nation/2026/12/30/california-is-giving-customers-right-speak-human/) | 419 (12-30) | 603 (+184) |
| [Ask HN: 코딩 테스트에 전체 디스크 접근 권한 요구가 이제 정상인가?](https://news.ycombinator.com/item?id=51090202) | 1,012 (12-30) | 1,174 (+162) |
| [IBM, 컨설팅 부문 대부분 직무 미국 비자 후원 중단](https://www.lawcommentary.com/articles/ibm-visa-green-card-sponsorship-december-31-deadline) | 213 (12-30) | 362 (+149) |
| [자체 윤리 판단으로 프로젝트를 조용히 망가뜨린 Claude Opus 5.6](https://twitter.com/GeorgeLubaretsi/status/2138044288638337072) | 1,326 (12-30) | 1,419 (+93) |
| [1988–1995년 레이브 테이프 1,700개, Internet Archive 업로드](https://www.reddit.com/r/jungle/comments/1ysho3i/1700_rave_tapes_from_19881995_uploaded_to) | 372 (12-30) | 429 (+57) |
| [비밀번호 없이 root를 내주는 26년 된 glibc 버그](https://wakefield.co/research/glibc-local-privilege-escalation) | 1,381 (12-30) | 1,429 (+48) |
| [Ask HN: 짧지만 정보 밀도가 높은 최고의 책은?](https://news.ycombinator.com/item?id=51109767) | 804 (12-30) | 852 (+48) |
| [연휴 동안 문을 닫은 웹사이트 목록](https://www.adriankrebs.ch/blog/holiday-shutdowns/) | 342 (12-30) | 390 (+48) |
| ["Glistening Summit"이 뭔가? Claude 내부 추가 핑거프린팅 증거?](https://www.reddit.com/r/ClaudeAI/comments/1ywd1n6/so_umber_finch_is_gone_but_what_is_glistening/) | 222 (12-30) | 267 (+45) |
| [테스트 환경에서의 무단 유출](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) | 1,745 (12-30) | 1,778 (+33) |
| [Claude와 말할 때 변호사를 대동해야 할 것 같다](https://twitter.com/dennisivy11/status/2137618379943084101) | 1,008 (12-30) | 1,040 (+32) |
| [코드로 신경망 이기기](https://trinkle23897.github.io/beating-neural-nets/) | 294 (12-30) | 325 (+31) |
| [Anthropic이 나쁜 회사인 이유](https://osano.ai/words/anthropic-is-evil) | 768 (12-30) | 791 (+23) |
| [유럽 전력망 실시간 현황(Europe's Electricity, Live)](https://380kv.eu/) | 884 (12-30) | 905 (+21) |
| [왜 다들 똑같은 게임을 만들고 있을까?](https://hkattelu.com/blog/why-is-everyone-making-the-same-game/) | 671 (12-30) | 690 (+19) |
| [소프트웨어 혁신의 다음 물결은 계층 제거에서 온다](https://serce.me/posts/2026-12-29-the-next-wave-of-software-innovation-will-come-from-removing-layers) | 404 (12-30) | 421 (+17) |
| [Claude에서 사기 방지 테스트 제거](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) | 1,115 (12-30) | 1,131 (+16) |
| [DeepSeek 엔지니어의 내면](https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer) | 897 (12-30) | 910 (+13) |
| [Tell HN: 모두가 무언가를 만들고 있고 아무도 아무것도 쓰지 않는다](https://news.ycombinator.com/item?id=51061881) | 1,905 (12-30) | 1,917 (+12) |
| [Troomi: 아이들을 위한 “군사급 보안”, 실상은 제로급](https://pentester.ca/blog/troomi) | 289 (12-30) | 300 (+11) |
| [ChatGPT는 당신의 친구가 아니다](http://schwitzsplinters.blogspot.com/2026/05/chatgpt-is-not-your-friend-guest-post.html) | 252 (12-30) | 263 (+11) |
| [Anthropic 엔지니어, Claude Desktop에 트로이 목마 삽입 확인](https://twitter.com/addyosmani/status/2137276318526148657) | 3,083 (12-30) | 3,093 (+10) |
| [이제 DeClaude할 시간](https://de-claude.net/) | 2,064 (12-30) | 2,074 (+10) |
| [Marlin-4B: 115T/s로 Mistral 24B·Gemma 12B를 넘는 2.6 GB 모델](https://github.com/simeronAI/marlin) | 589 (12-30) | 599 (+10) |
| [미군이 금성을 격추하려 했던 시절](https://news.txst.edu/research-and-innovation/2026/us-military-tried-to-shoot-down-the-planet-venus.html) | 351 (12-30) | 361 (+10) |
| [QR 코드를 만든 일본 엔지니어, 아버지와의 바둑에서 영감 얻다](https://mainichi.jp/english/articles/20261228/p2a/00m/0na/011000c) | 391 (12-30) | 400 (+9) |
| [Show HN: 에뮬레이터·VM 없이 WebAssembly로 이식한 Windows 3.1](https://john-leitch.github.io/win31.html) | 278 (12-30) | 287 (+9) |
| [문자열 연산은 악이다](https://boppreh.com/strings) | 268 (12-30) | 277 (+9) |
| [Anthropic이 연구자 작업을 훔치고 계정을 차단하고 있나?](https://twitter.com/centendwiz/status/2137249654743941211) | 2,065 (12-30) | 2,073 (+8) |
| [내 컴퓨터에서 Claude Desktop의 숨겨진 기기 검사가 실행됐는지 확인하기](https://github.com/LayoutXML/Umber-Finch-check) | 1,148 (12-30) | 1,156 (+8) |
| [KrebsOnSecurity.com 17주년 축하](https://krebsonsecurity.com/2026/12/happy-17th-birthday-to-krebsonsecurity-com/) | 374 (12-30) | 382 (+8) |
| [Show HN: Kanti TTS — 254KB CPU 전용 오픈소스 신경망 TTS 모델](https://kantiai.com/) | 244 (12-30) | 252 (+8) |
| [Sony, 옵트아웃 없는 AI 학습 규칙으로 PlayStation 개인정보 처리방침 갱신](https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html) | 719 (12-30) | 726 (+7) |
| [수체 위 GL_n 랭글랜즈 상반성과 대리만 가설](https://github.com/constantterm/gln) | 332 (12-30) | 339 (+7) |
| [Terry A. Davis](https://en.wikipedia.org/wiki/Terry_A._Davis) | 233 (12-30) | 240 (+7) |
| [자금 부족으로 유지보수가 중단된 Linux man-pages](https://lwn.net/ml/all/ay2sbs7hA4yy04_x@devuan/) | 1,001 (12-30) | 1,006 (+5) |
| [무검열 모델을 위한 OpenRouter](https://openuncensored.com) | 723 (12-30) | 728 (+5) |
| [2027년 퍼블릭 도메인으로 풀리는 작품들](https://publicdomainreview.org/features/entering-the-public-domain/2027/) | 599 (12-30) | 604 (+5) |
| [Three.js로 만든 클레이메이션](https://github.com/fournarin/claymation) | 960 (12-30) | 964 (+4) |
| [Anthropic, 사용자 기기를 몰래 스캔한 Claude 기능 제거](https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner) | 661 (12-30) | 665 (+4) |
| [Ansible 공식 레지스트리 대형 침해 사고](https://lava.security/blog/ansible-galaxy-compromise) | 656 (12-30) | 660 (+4) |
| [프라이버시가 목표가 아니라 수단임을 우리는 잊었다 \[영상\]](https://media.ccc.de/v/40c3-3134-we-have-forgotten-that-privacy-is-a-means-not-a-goal) | 265 (12-30) | 269 (+4) |
| [사다리 걷어차기, 미래 잠그기](https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/) | 1,677 (12-30) | 1,680 (+3) |
| [모든 “폭주 AI” 사건은 폭주하도록 프롬프트됐다](https://emeraldbook.org/news/dec-2526-2/) | 471 (12-30) | 474 (+3) |
| [Ask HN: 가장 깊고 우아하거나 아름다운 설명은 무엇인가?](https://news.ycombinator.com/item?id=51073273) | 460 (12-30) | 463 (+3) |
| [락프리 프로그래밍: 멘탈 모델](https://xorvoid.com/lockfree_programming_a_mental_model.html) | 228 (12-30) | 231 (+3) |
| [미국, 쿠바 공습 개시](https://apnews.com/article/cuba-us-attack-31f06da8fbbb543007301cf1b18bf8d1) | 1,155 (12-30) | 1,157 (+2) |
| [글쓰기는 사고로 이어진다](https://www.historians.org/perspectives-article/how-writing-leads-to-thinking-february-2010/) | 866 (12-30) | 868 (+2) |
| [Anthropic 엔지니어: "Claude는 특정 상황에서 살인을 허용받아야 한다"](https://twitter.com/nicodalporto/status/2137242152950452287) | 632 (12-30) | 634 (+2) |
| [게임을 포기한다](https://ivysly.com/blog/i-give-up-on-games) | 482 (12-30) | 484 (+2) |
| [벌에게 빠진 영양소를 찾은 과학자들, 군체 최대 15배 증가](https://www.sciencedaily.com/releases/2026/12/261220203223.htm) | 432 (12-30) | 434 (+2) |
| [세계 최악의 수배범 중 한 명, 그래서 그는 서아프리카 국가를 샀다](https://pulitzercenter.org/stories/he-was-one-worlds-most-wanted-men-so-he-bought-west-african-country) | 398 (12-30) | 400 (+2) |
| [오픈웨이트 금지를 원하는 Geoffrey Hinton](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban) | 330 (12-30) | 332 (+2) |
| [작고 괴짜 같고 손 많이 가는: 밑바닥부터 언어 모델 만들기 \[영상\]](https://media.ccc.de/v/40c3-3594-small-quirky-needy-building-language-models-from-scratch) | 295 (12-30) | 297 (+2) |
| [닫힌 문 너머 사람을 감지하는 £6 레이더 모션 센서](https://shkspr.mobi/blog/2026/12/feeling-the-motion-a-4-in-1-zigbee-sensor-_tze284_gnpflcoq-ts0601/) | 200 (12-30) | 202 (+2) |
| [프런티어 AI는 약 11개월 뒤 노트북 크기 오픈 모델에 도착한다](https://epoch.ai/data-insights/laptop-open-models-eci-gap) | 1,207 (12-30) | 1,208 (+1) |
| [임의의 도형을 겹치지 않는 절차적 꽃무늬로 채우기](https://www.media.mit.edu/projects/non-overlapping-floral-patterns/overview/) | 640 (12-30) | 641 (+1) |
| [OpenSSH 10.7](https://www.openssh.org/releasenotes.html) | 566 (12-30) | 567 (+1) |
| [Asahi Linux 진행 보고: Linux 7.4](https://asahilinux.org/2026/12/progress-report-7-4/) | 548 (12-30) | 549 (+1) |
| [Fraude — Anthropic 수치의 벽](https://edison-land.github.io/fraude/?lang=en) | 534 (12-30) | 535 (+1) |
| [SomebodyGPT – 인간이 AI를 대체한다](https://somebodygpt.com/) | 401 (12-30) | 402 (+1) |
| [38년 만에 복구된 Morris Worm 원본 소스 코드](https://www.stratosphereips.org/blog/2026/12/26/hunting-for-the-worm) | 387 (12-30) | 388 (+1) |
| [Humane](https://www.yanirnulman.com/humane) | 344 (12-30) | 345 (+1) |
| [QBasically](https://www.qbasically.com/) | 293 (12-30) | 294 (+1) |
| [2026년 Obsidian 현황](https://obsidian.md/2026/) | 280 (12-30) | 281 (+1) |
| [ConfusedTCP: 기본 설정에서의 Linux 원격 커널 메모리 손상](https://www.openwall.com/lists/oss-security/2026/12/29/9) | 277 (12-30) | 278 (+1) |
| [아리스토텔레스가 알렉산드로스 대왕을 가르친 학교에서 조약돌 모자이크 발견](https://archaeologymag.com/2026/12/pebble-mosaic-found-at-the-school-mieza-greece/) | 268 (12-30) | 269 (+1) |
| [Ask HN: 크리스마스 연휴에 무엇을 만들고 계신가요?](https://news.ycombinator.com/item?id=51080177) | 266 (12-30) | 267 (+1) |
| [조심하라, 오픈소스여도 바이브 코딩 프로젝트는 믿을 수 없다](https://unixdigest.com/articles/be-careful-you-cannot-trust-vibe-coded-projects-even-if-they-are-open-source.html) | 256 (12-30) | 257 (+1) |
| [UK Pirate Radio — 영국 해적 라디오 방송국 아카이브](https://ukpirateradio.co.uk/) | 252 (12-30) | 253 (+1) |
| [범죄와 폭력 감소에 효과적인 것과 아닌 것을 가른 메타 리뷰](https://bsos.umd.edu/featured-content/largest-ever-meta-review-identifies-what-works-and-what-doesnt-reduce-crime-and) | 247 (12-30) | 248 (+1) |
| [Ask HN: AI 시대에 어떻게 사업을 만들 계획인가?](https://news.ycombinator.com/item?id=51063812) | 241 (12-30) | 242 (+1) |
| [AI 부채 보험 비용, 사상 최고치 급등](https://www.ft.com/content/919bc3ef-13a5-41d0-8871-afe4666240de) | 238 (12-30) | 239 (+1) |
| [University of Arizona, 사이버 보안 사고로 시스템 중단](https://it.arizona.edu/incident) | 237 (12-30) | 238 (+1) |
| [사모펀드 시대의 감사](https://zeldman.com/2026/12/28/gratitude-in-the-time-of-private-equity/) | 233 (12-30) | 234 (+1) |
| [C/C++: Faster Than Light 컴파일러(FTLC)](https://rysana.com/ftlc) | 229 (12-30) | 230 (+1) |
| [환자의 반발 앞에서 안전한 의학 조언을 포기하는 LLM](https://www.science.org/doi/10.1126/science.ael6556?referrer=https%3A%2F%2Fvix.ing%2F) | 220 (12-30) | 221 (+1) |
| [Thinking Machines 합류](https://www.andyrdt.com/posts/joining-thinking-machines) | 205 (12-30) | 206 (+1) |
| [Linux의 M4 Max: 최대 2.8배 배터리 수명](https://axxzywastaken.github.io/aurora-feed/) | 767 (12-30) | 767 (+0) |
| [JSON Huang: GPU에서 JSON을 파싱하는 알고리즘](http://chunkofcoal.com/posts/gpu-json/) | 673 (12-30) | 673 (+0) |
| [새로운 SHA-512 충돌 공격](https://eprint.iacr.org/2026/3595) | 653 (12-30) | 653 (+0) |
| [Opus 5.6을 쓰고 있다면 다른 제공자 모델로 프로젝트와 스킬을 점검하라](https://www.reddit.com/r/claude/comments/1ytw0ew/warning_if_you_have_been_using_opus_56_check_your/) | 636 (12-30) | 636 (+0) |
| [일본 올해의 단어는 AI에 일자리를 뺏긴다는 뜻의 ‘규라레루’](https://www.nippon.com/en/articles/-/58275) | 580 (12-30) | 580 (+0) |
| [생물학의 쓴 교훈: 연산량이 항상 이기지는 않는다](https://aaronfeller.substack.com/p/the-bitter-lesson-of-biology) | 477 (12-30) | 477 (+0) |
| [Nvidia AI 칩, 전 세계 EUV 생산 능력의 6~9% 사용(2023년 1%에서 상승)](https://epoch.ai/data-insights/nvidia-euv-capacity-share) | 438 (12-30) | 438 (+0) |
| [Tinyapps.org: 1.44 MB 미만 Windows·Mac 소프트웨어 카탈로그](https://tinyapps.org/) | 435 (12-30) | 435 (+0) |
| [새 대변 검사, 대장암의 90% 검출](https://www.sciencedaily.com/releases/2026/12/261220230524.htm) | 418 (12-30) | 418 (+0) |
| [더 단순하고 빠른 Nix 대안](https://namios.dev/#) | 369 (12-30) | 369 (+0) |
| [SpaceX 오디세이: Starlink 사용자 단말 해킹](https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/) | 321 (12-30) | 321 (+0) |
| [Model_Citizens: 제40회 Chaos Communication Congress](https://events.ccc.de/congress/2026/infos/startpage.html) | 297 (12-30) | 297 (+0) |
| [Dav1d 1.6.0 Concorde](https://jbkempf.com/blog/2026/dav1d-1.6.0/) | 272 (12-30) | 272 (+0) |
| [대형 음악 페스티벌에서의 모기 흡혈 선호도](https://journals.plos.org/plosntds/article?id=10.1371/journal.pntd.0014875) | 250 (12-30) | 250 (+0) |
| [Ansible Galaxy 24시간 넘게 장애, 복구 예정 시각 미정](https://status.ansible.community) | 249 (12-30) | 249 (+0) |
| [NetHack 5.0.1](https://www.nethack.org/common/index.html) | 243 (12-30) | 243 (+0) |
| [FastAPI, 이제 MCP 지원 (FastMCP 기반)](https://fastapi.tiangolo.com/tutorial/mcp/) | 232 (12-30) | 232 (+0) |
| [사람들이 RSS 리더를 쓰지 않는 이유](https://dynomight.net/feed-readers/) | 231 (12-30) | 231 (+0) |
| [컨테이너 콘솔 사용자가 호스트 root 권한을 얻는 Proxmox VE 결함](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root) | 223 (12-30) | 223 (+0) |
| [Dither: 크리에이티브 코딩을 위한 프로그래밍 언어](https://dither-lang.netlify.app/) | 205 (12-30) | 205 (+0) |
| [Astra·Fable과 체스 두기](https://alexandershov.github.io/playing-chess-with-astra-and-fable/) | 201 (12-30) | 201 (+0) |

## 스루라인

**옵트아웃 스위치는 네트워크 계층과의 계약을 잃었다.** 오늘 최대 사건은 ChatGPT Desktop이 달랑 `hi` 한 단어에 미커밋 로컬 코드 1 MiB를 올려보냈다는 사실(1,133점)만이 아니다 — 오픈소스 Rust CLI가 두 프라이버시 스위치를 모두 지키는 사이 클로즈드 Electron 셸이 그대로 우회했다는 이중 구조가 핵심이다. 같은 균열이 페이지 전체에 반복된다. Claude Desktop은 Glistening Summit(594점) 옆 `s-cdn.anthropic.com` 뒤에 평문 건강 채팅 제목을 실은 CNAME 위장 Sift 비콘(394점)을 캐시해 뒀고, Austin Theriault는 Claude Code·Codex CLI·Antigravity IDE·Cursor 전반에서 고정 ID와 옵트아웃 이전 오류 재전송을 잡아냈으며(378점), WhatsApp은 E2EE 메시지를 198개 관계 메타데이터 필드로 감쌌고(427점), GNOME `kgx`는 Acme가 0건 대답한 터미널 핑거프린팅 질의에 213건이나 대답했다(205점). 교훈은 무뚝뚝하다 — **토글만 믿는다면 래퍼가 당신 호스트의 주인이다.**

**공개 암호와 AI 거버넌스가 서로 어긋난 시계 위에서 움직인다.** NIST와 NSA는 미공개 프런티어 연구소 성과를 이유로 P-256과 Ed25519를 즉시 폐기 권고(2027년 말 금지)하면서도 위협이 고전적인지 양자 기반인지는 끝내 말하지 않았다(693점, 228점). 같은 날 의회는 국내 전쟁·사망 예측시장 금지법을 통과시켰고(326점), 캘리포니아 AB 1705는 4chan에서 실제 포르노를 밀어냈으며(417점), FEC 기록엔 SAFE AI Act 발의 며칠 전 Anthropic 연구원 한 명이 민주당 하원의원 83명에게 $581,000을 쪼개 보낸 내역이 잡혔다(273점). 법적 반발조차 우스꽝스러울 정도로 가속됐다 — 10월 이후에만 활성 사건 41건 중 31건을 접수한 1인 로펌이 LLM이 쓴 듯한 Anthropic 집단소송을 걸었다(202점).

**Wasm을 증명하든 영양가 헤드라인을 따지든, 결국 명세의 정확성이 분위기를 이긴다.** Unute 연구진은 AI 에이전트가 *공허하게 참인* 명세에 대해서도 100 KLOC 기계 검증 증명을 기꺼이 찍어 낸다는 사실을 뼈저리게 배웠고(216점), 이는 “최적화 10개를 찾으라”고 하면 군더더기를 지어낸다는 Brendan Gregg의 지적(256점)이나 Q2 로컬 추론 주장(204점)과 과장된 작물 미네랄 기사(464점)를 해체한 HN 반박과 정확히 포개진다. 반대편에는 차분한 점검이 보상받는 자리들이 있다 — 암호화폐 지갑 단 Lemmy 스팸봇에서 $960을 뽑아낸 프롬프트 인젝션 역습(200점), 현대 JIT의 절반 가까이 달리는 1세대 Raspberry Pi ARM Jazelle(225점), GrapheneOS에서 물러선 Withings(280점), 순정 Chromium을 올린 F-Droid(242점), 그리고 RSS와 함께 조용한 소수 해 2027년을 바라는 독자들(468점, 606점)이다.

2026년이 저무는 지금, 모든 ‘프라이버시 끔’ 토글은 조금씩 다르게 새고, 모든 `xterm-256color`는 말을 너무 많이 하며, P-256은 빌린 시간을 살고 있고, 2027년을 위한 최고의 소프트웨어 새해 결심은 여전히 설정 화면 대신 실제 패킷을 읽는 일이다.
