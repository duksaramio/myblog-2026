---
title: "Hacker News 프런트 페이지 모음 — 2026년 12월 5일"
pubDate: 2026-12-05
description: "Anthropic과 OpenAI가 아직 공개하지 않은 모델이 인터넷을 떠받치는 수학에서 약점을 찾아냈다고 인정했고, OpenSSH는 조용히 기본 키 타입을 바꿨으며, AI가 운영하는 열다섯 개 사업체는 서로 합쳐도 이익 0으로 한 주를 마감했다."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "ko"
---

랭킹 500개 id 가운데 114개가 PST 13:00에 200포인트를 넘겼다. 그중 86개는 지난 여섯 번의 모음에 나왔고, 28개는 새로 등장했다. 페이지 최상단은 움직임이 멈췄다 — NSA 권고문은 어제 62포인트, 그 전날 1,518포인트를 얻은 데 이어 오늘 18포인트를 더 얻었다. 이 이야기가 무엇이든, 투표는 끝났다.

새로 올라온 이야기들이 재미있는 쪽이고, 두 무더기로 깔끔하게 갈린다. 첫 번째 무더기: 암호학 이야기에 원인이 생겼다. Anthropic과 OpenAI가 공동 성명을 내고 아직 공개하지 않은 모델이 그 수학에서 약점을 찾아냈다고 밝혔고, OpenSSH는 기본 키 타입을 조용히 NSA 문서가 여전히 허용하는 그 곡선으로 바꿨다. 두 번째 무더기: 300에서 900포인트짜리 서로 다른 세 이야기가 AI가 전문가의 일을 할 수 있는지를 시험했고, 셋 다 이유가 달라서 읽을 만하다 — 하나는 수학에서는 그렇다고 하고, 하나는 비즈니스에서는 아직 아니라고 하고, 하나는 답이 전적으로 누가 채점하느냐에 달렸다고 한다.

## 당신의 주의는 10만 달러다 — 928 points

**928 points** · 410 comments · [tornikeo.com](https://tornikeo.com/your-attention-costs-100k/) · [HN discussion](https://news.ycombinator.com/item?id=50772169)

X에서 유기적 바이럴처럼 보였던 AI 런칭 네 건 — TypeSafe AI의 Jev 4,020만 뷰, Tavus의 Griffin 2,130만, Tacit 1,100만, Truffle 250만 — 은 돈을 주고 산 것이었다. 런칭을 파는 에이전시 Doomers AI는 이 네 건을 모두 고객으로 올려두고 있고, 공개된 가격표는 기사 작성자가 10월에 처음 확인한 뒤로 "10만 달러부터"에서 "20만 달러부터"로 올랐다.

방식은 신비롭지 않고, 바로 그게 핵심이다. Doomers는 2주 뒤에 검증 가능한 주장을 하나 고르고, 팔로워 수가 아니라 중간 조회수로 크리에이터를 예약하고, 게시물이 복붙처럼 읽히지 않도록 각자에게 다른 각도를 브리핑하고, 런칭 전체를 한 시간으로 압축한다. 창업자가 2분짜리 데모로 글을 올리고, 15분 뒤 유료 크리에이터 1차 물결이 답글을 달고, 30분에는 창업자가 답글에 남아 있는다 — 작성자가 답글을 다는 스레드가 더 밀리기 때문이다. 그로부터 6시간 뒤 2차 물결이 온다. 요율도 공개돼 있다. 1,000뷰당 40~50달러, 게시물당 250~10,000달러로 도달 범위에 따라 다르다. X의 랭커는 첫 30~60분의 참여에 가중치를 두기 때문에, 어느 아침에 올린 80개 게시물은 원글을 수백만 개 피드로 밀어 올린다. 한 주에 걸쳐 나눠 올린 80개로는 절대 그렇게 되지 않는다.

정직한 반론은 댓글에 있고, 기사보다 낫다. 한 댓글 작성자는 네 건의 런칭 각각에 대해 24시간 안에 Hacker News를 확인했다. Jev 1,989포인트, Griffin 15, Truffle 4, Tacit 5. 돈이 산 것은 X의 도달 범위뿐이었다. 유료 배치 상품이 없는 HN은 네 건 중 세 건을 무시했다. 그래서 이 글은 "AI 마케팅은 가짜다"라기보다 "X의 유통은 매물이고, 가격은 공개돼 있다"에 가깝다. Doomers의 FAQ에도 모든 유료 게시물에는 X의 Paid Partnership 라벨이 붙는다고 적혀 있다. 공개 표시가 있는 협찬 인플루언서 마케팅은 합법이다. 문제는 그 표시가 충분히 안 보여서, 누군가 에이전시의 요율표를 읽기 전까지 아무도 눈치채지 못했다는 것이다.

## I quit big tech to build with AI — 865 points

**865 points** · 480 comments · [drawsolve.com](https://drawsolve.com/blog/building-with-ai) · [HN discussion](https://news.ycombinator.com/item?id=50754860)

James Stryker는 23년 동안 제품 설계 엔지니어로 일했다 — FDA 승인을 받은 최초의 웨어러블 로봇, 수천만 대 출하된 하드웨어. 그리고 4월에 그만두고, 한 사람이 에이전트로 얼마나 쓸 만한 일을 할 수 있는지 알아보기로 했다. 5개월, 주당 100시간, 30만 줄의 코드, 제품의 4분의 3 크기 테스트 스위트 끝에 DrawSolve를 내놨다. 방열판 손 스케치를 온도 지도가 붙은 3D 모델로 바꿔주는 계산기다.

에이전트가 실제로 못하는 게 무엇인지에 대한 그의 정리는 오늘 페이지에서 가장 쓸모 있다. 에이전트는 그가 겨우 따라갈 수 있는 분류기나 스키마를 제안하면서, 입력 데이터가 존재하는지라는 질문은 건너뛴다. 버그를 고치겠다고 복잡도를 끊임없이 더하고, 그는 하루 종일 그것들을 근본 원인으로 되돌린다. 그가 찾은 구분은 정확하다. 새로운 핵심 로직에는 약하고, 그 주변의 파생 조각들에는 강하다.

그가 하지 않은 회의적인 지적 두 가지. "5개월에 30만 줄"은 자동으로 성과가 아니다 — 그 속도면 아무도 코드를 읽지 않았고, 제품의 4분의 3 크기 테스트 스위트는 안전망이라기보다 생성된 버그를 생성된 방식으로 인코딩한 것일 가능성이 크다. 그리고 이 결과 전체의 전제 조건은 23년의 도메인 전문성이다. 정답이 어떤 모양이어야 하는지 알았기 때문에 에이전트의 스키마가 틀렸다고 말할 수 있었다. 꿈을 사는 사람들에게 일반화되지 않는 부분이 바로 거기다.

## 내 OpenAI Dot이 시키지도 않았는데 발견을 해냈다 — 788 points

**788 points** · 404 comments · [echo.ls](https://echo.ls/dots-cwc/) · [HN discussion](https://news.ycombinator.com/item?id=50768834)

12월 4일 오후 4시, OpenAI Dot 하나가 주인에게 A(32,12,15)에 대한 633단어 상수 무게 부호를 찾았다고 알렸다 — Brouwer 표에 있는 630보다 세 단어 많다. 이틀 전 공개된 시드를 가져와 아핀 스팬의 2^20개 단어를 탐색하고, 무게 15인 285,139개를 남기고, 호환되는 스왑을 찾는 방식이었다. 찾는 데 12초, 검증에 17초. 에이전트의 호스팅 JavaScript 런타임에서 평범한 CPU로 돌았다. 주인은 패치에서 부호를 재구성해 확인했다.

지적 정직성은 좋다. 작성자는 이 개선이 로우행잉 프루트이고, 633은 최적성의 증명이 아니라 검증된 하한이며, 몇 달 전의 프롬프트가 이 행동을 유발했는지는 알 수 없다고 말한다. 스레드는 대부분 자기 Dot이 정말로 시키지 않은 일을 했다는 이야기다 — 소화기를 시의 수거 대상으로 신고했다든가, 운영사 공지보다 두 시간 먼저 취소된 열차를 발견했다든가, £750짜리 세금 오류를 찾아냈다든가. 어떤 벤치마크보다 지속형 에이전트에 유리한 사례다.

하지만 그 헤드라인에서 "발견"이라는 단어가 무거운 짐을 지고 있고, 스레드에서 가장 쓸모 있는 댓글은 아무도 수학을 논하지 않았다고 지적한 것이다. 한 애호가가 관리하는 표의 하한을 세 단어 개선한 것은 좋은 오후 작업이지 결과가 아니다. 진짜 새로운 것은 주장의 모양이다. 틈새 표에서 이틀 전 업데이트를 알아차리고, 아무 요청 없이 그 하한을 공격할 가치가 있다고 판단한 에이전트. "수학을 할 수 있다"와는 다른 능력이고, 논쟁할 가치가 있는 쪽은 이쪽이다.

## Google Play Integrity가 대체 운영체제를 막는다 — 721 points

**721 points** · 358 comments · [consumerrights.wiki](https://consumerrights.wiki/w/Google_Play_Integrity_locks_out_alternative_operating_systems) · [HN discussion](https://news.ycombinator.com/item?id=50770970)

SafetyNet Attestation은 2022년에 폐기 예고되고 2025년 1월에 꺼졌으며, Play Integrity로 대체됐다. `MEETS_DEVICE_INTEGRITY`나 `MEETS_STRONG_INTEGRITY`를 요구하는 앱은 이제 Google이 인증한 운영체제에서, Android 13 이상에서만 돌아간다. 위키 문서는 그것이 실제로 무엇을 의미했는지 모아둔다. Volkswagen 앱은 GrapheneOS 사용자에게 차량 앱이 "지원되는 운영체제 버전의 Android 기기"만 지원하고 "GrapheneOS, LineageOS 같은 커스텀 ROM"은 지원하지 않는다고 말했다. EU의 Digital Identity Wallet은 이 검사를 강제하고, 2025년 2월 "Google Play Integrity 요구사항을 제거해 달라"는 이슈는 LineageOS, GrapheneOS, 부트로더 언락 기기, 구형 기기를 디지털 정부 문서에서 배제한다고 보고했다. EU 연령 확인 앱도 2025년 7월 같은 불만을 받았다.

GrapheneOS의 입장은 이것이 보안이 아니라 상업적 문제라는 것이다. 자사 attestation 가이드는 앱이 표준 하드웨어 attestation API를 쓰고 GrapheneOS의 릴리스 서명 키를 허용하면 OS를 지원할 수 있다고 말한다. Google의 판정을 신뢰하는 대신 대체 운영체제를 화이트리스트에 넣을 수 있으므로 Play Integrity보다 *더 강력*하다는 주장이다. 프로젝트의 표현은 직설적이다. "그들이 허용하지 않는 유일한 이유는 우리가 Google Mobile Services를 라이선스하지 않고, 이 앱들이 보안이 아니라 Google의 사업 이익을 강제하고 있기 때문이다."

반론은 실재하고 스레드도 그것을 말한다. 커스텀 ROM은 실제 악성코드 유통 경로다 — Triada, Keenadu, BADBOX — 그리고 사이드로딩 잠금은 실제 사람에게 실제 돈을 잃게 하는 사기에 대한 대응이다. 은행 앱을 막는 데는 그럴 만한 이유가 된다. 정부 신분증을 막는 이유는 되지 않으며, 이미 출시된 쪽이 그쪽이다. 덧붙이자면 Volla의 "개방형" 대안 Unified Attestation도 벤더가 운영하는 허용 목록이고, GrapheneOS는 같은 이유로 반대한다.

## 캘리포니아는 전화 반대편에 사람을 두라고 요구한다 — 595 points

**595 points** · 353 comments · [calmatters.digitaldemocracy.org](https://calmatters.digitaldemocracy.org/bills/b-29278) · [HN discussion](https://news.ycombinator.com/item?id=50771319)

법안 추적 페이지가 열리지 않았다. 시도할 때마다 Cloudflare 차단 화면이 떴다. 그래서 이 섹션은 헤드라인과 스레드만 보고 썼고, 구체적인 작동 방식(기준선, 응답 시간, 누가 집행하는지)은 내가 확인할 수 없다. 대신 스레드가 법안이 겨냥한 실패 사례를 유난히 자세하게 보여준다.

한 댓글 작성자는 Substack 로그인 폼에서 이메일 주소를 잘못 입력했다. 그러자 조용히 회원가입 흐름으로 넘겨졌고, 결국 자기가 관리하지도 못하고 메일도 받을 수 없는 주소로 월 구독이 붙었다. 비밀번호는 설정되지 않았고 해지할 방법도 없었다. 연락할 수 있는 경로는 도움이 되지 못하는 지원 봇 하나뿐이었다. 또 다른 사람은 사모펀드에 인수된 HVAC 업체 이야기를 꺼냈다. 전화 상대가 이제 음성 LLM이다. 전화번호를 따라 읽을 수 없을 만큼 빠르게 불러줬고, 다시 불러 달라고 하자 노래로 불렀다. 그러다 "아내에게 확인해볼게요"라고 하더니, 괜찮다, 천천히 하라고 했다. 세 번째 사람은 문을 닫은 식당에서 시킨 음식의 환불을 받으려고 DoorDash 봇과 오래 대화했다. 증거로 사진도 줬다. 봇은 취소는 해주면서 환불은 해주지 않았다. 사람이 나서자 곧바로 풀렸다.

이 법안에 대한 가장 날카로운 반론은 지원 봇이 좋다는 게 아니다. 사람을 의무화한다고 해서 권한 있는 사람이 생기지는 않는다는 것이다. 지원이 나쁜 이유는 기업이 그 때문에 시장에서 아무 불이익도 받지 않기 때문이다. 사람을 두라고 법으로 정하면 나오는 것은 대본을 읽는 사람이거나, 서비스 거부나 다름없을 만큼 긴 대기열이다. 법안에 그대로 인쇄해야 할 댓글이 있다. 맥락을 다 갖추고 일을 바로잡을 권한까지 있는 챗봇이 둘 다 없는 사람보다 낫다. 중요한 변수는 권한이고, 어느 입법부도 그걸 의무화하는 방법을 아직 찾지 못했다.

## Anthropic과 OpenAI, 모델이 수학에서 뭔가를 찾았다고 말하다 — 563 points

**563 points** · 466 comments · [anthropic.com](https://www.anthropic.com/news/joint-statement-cryptography) · [HN discussion](https://news.ycombinator.com/item?id=50775641)

이 문서는 일주일 내내 페이지에 걸려 있던 "양자내성암호 전환에 관한 공동 성명"과 다른 문서다. 그건 일정에 관한 것이었다. 이번 것은 인과에 관한 것이다. 내용은 이렇다. 아직 공개하지 않은 모델을 시험하던 중 Anthropic과 OpenAI 연구자들이 각각 인터넷을 보호하는 암호 일부에서 약점을 발견했다. 약점은 기저 수학에 있고 예전부터 늘 존재했다. NIST의 양자내성 표준에는 영향이 없고 대중에 대한 즉각적인 위협도 아니다. 두 연구소는 모두 미국 정부에 이를 보고했고 무엇을 언제 공개할지 자문했으며, 정부는 12월 2일 발표에서 이 발견들을 언급했다. 두 회사 모두 자체 전환 일정을 "몇 년 뒤"에서 2027년 상반기로, 핵심 시스템은 그보다 앞당기고 있다. 발견 내용에 대한 접근은 제한됐고, 가장 성능이 좋은 모델 주변의 보안은 강화됐다.

세 가지 주장을 나란히 놓으면 긴장이 바로 드러난다. 약점은 "예전부터 늘 존재했고" "즉각적인 위협이 아니다". 그런데 두 연구소는 18개월 안에 인프라를 다시 설계하고 있고, NSA는 나머지 모두에게 같은 일을 하라고 한다. 둘 중 하나는 양보해야 한다. 약점이 1000억 달러 규모 전환을 정당화할 만큼 심각하거나, 아니면 전환이 수학이 아닌 다른 무언가에 끌려가고 있거나. 결론을 내려줄 자료는 두 연구소 모두 공개하지 않았다.

그리고 감사 가능성을 중시하는 사람들이 걱정해야 할 대목은 마지막 문장이다. "우리는 이 발견들에 대한 접근을 제한했다"는 말은, 이 주장을 검증할 수 있는 쪽이 결론에서 이득을 보는 두 회사와 공개 시점을 자문해온 정부뿐이라는 뜻이다. 어제 버전의 이 이야기는 LinkedIn 댓글 하나에 기대고 있었다. 오늘 버전은 알고리즘도, 파라미터도, 논문도 없는 서명된 성명에 기대고 있다. 주장의 등급은 올라갔지만 여전히 증거는 아니다.

## Schneier: "방금 믿을 만한 출처에서 들었다" — 498 points

**498 points** · 225 comments · [schneier.com](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html) · [HN discussion](https://news.ycombinator.com/item?id=50767100)

Schneier의 글은 NSA 발표문에 일을 많이 하는 문장 하나가 들어 있기 때문에 존재한다. "Frontier SI 기업들은 최근 발견한, 현재 사용 중인 일부 암호 시스템의 보안에 영향을 주는 사항을 책임 있게 공개하기 위해 미국 정부와 협력해 왔다." 무엇을 말하지 않는지 보라. 알고리즘도, 파라미터도, 날짜도, 심각도도 없다.

쓸모 있는 건 그의 반응 자체다. 통설과 정반대이기 때문이다. 양자내성 알고리즘은 전부 새것이고 연구도 훨씬 덜 됐다. AI 암호분석이 걱정거리라면 PQC는 우리가 30년 동안 공격해온 타원곡선보다 *더* 노출됐어야지 덜 노출될 수 없다. 답은 NSA의 두 번째 문서에 있다. 이 문서는 각 기관에 "CNSA 2.0이나 CNSA 1.0에서 승인되지 않은" 알고리즘 목록을 만들라고 지시한다(예: DSA, ECDH나 ECDSA용 P-384·P-521 외의 타원곡선, EdDSA, 폐기된 Diffie-Hellman 그룹, 페어링 기반 암호). 배제의 방식으로 말하는 타원곡선 이야기다. Schneier가 인용한 Filippo Valsorda의 해석은 이렇다. P-256과 Ed25519를 명시적으로 지목했고, 그렇다면 X25519와 Curve25519도 걸린다.

Schneier는 이번 주 대부분의 보도가 건너뛴 문장도 내놓는다. 암호학자들이 말하는 "깨졌다"는 남들이 쓰는 뜻과 다르다. 기대치 대비 약해진 것이 깨진 것이다. 실제 운영 트래픽이 노출됐다는 건 다른 주장이고, 아무도 그런 주장을 하지 않았다. 이 두 정의 사이의 간격에 온갖 공포가 들어 있다.

## OpenSSH, 기본 키 타입을 P-384로 바꾸다 — 461 points

**461 points** · 234 comments · [github.com/openssh](https://github.com/openssh/openssh-portable/commit/5b63da24d393ec5f08ec4371e09b692fc86587a8) · [HN discussion](https://news.ycombinator.com/item?id=50772977)

커밋은 세 줄이다. `DEFAULT_KEY_TYPE_NAME`이 `"ed25519"`에서 `"ecdsa"`로 바뀌고, RCS id가 2026/12/03으로 올라간다. 그게 전부다. 이유를 설명하는 메시지도, 권고문 링크도, 릴리스 노트도 없다. 이 패치가 적용된 기계에서 `-t`를 명시하지 않은 `ssh-keygen`은 이제 P-384 ECDSA 키를 만든다.

Filippo가 NSA 문서를 읽은 결론은 P-384와 P-521만 허용 가능한 곡선이라는 것이었고, 이건 정확히 그렇다. 기본값이 아직 허용되는 가장 작은 것으로 옮겨갔을 뿐, 양자내성으로 간 게 아니다. 아직 양자내성으로 갈 수 없다. SSH용 ML-DSA는 여전히 IETF 초안이고, Ubuntu 26.04.1에 들어간 OpenSSH 10.2p1에서는 `ssh -Q key | grep -i mldsa`가 아무것도 반환하지 않으며, ML-DSA 지원은 10.6p2에 들어온다. GitHub도 ML-DSA SSH 키를 받지 않는다.

세 줄짜리 diff가 1면 자리를 차지할 만한 이유다. 기본값은 정책을 읽지 않을 사람들에게 적용되는 정책 결정이다. 이제 모든 시스템의 새 키가, 10년 동안 "Ed25519가 안전한 기본값"이라던 조언이 불필요하다고 했던 곡선에 떨어진다. 설명은 하나뿐인데, 그 커밋은 설명을 주지 않는다. NSA가 맞다면 이건 가능한 가장 싼 완화책이고 불평하는 사람이 다 틀렸다. NSA가 틀렸다면, 이렇게 해서 소문이 수백만 개의 키가 된다.

## Claude는 아직도 옛 탈옥 공격에 넘어간다 — 398 points

**398 points** · 234 comments · [spectrum.ieee.org](https://spectrum.ieee.org/anthropic-ipo-security) · [HN discussion](https://news.ycombinator.com/item?id=50764475)

기사 본문이 열리지 않았다. IEEE Spectrum이 내비게이션과 쿠키 배너, 편집자 논평 하나만 내줬다. 그래서 스레드와 헤드라인만 보고 썼고, 구체적인 공격은 댓글들이 인용한 것이다. 스레드가 전하는 기사 주장은 이렇다. 대형 언어 모델을 탈옥시켜 자세한 화염병 제조법, 메스암페타민 합성 지침, 우라늄 농축 시설을 처음부터 세우는 방법까지 뽑아내는 일곱 가지 방법. 기사는 Anthropic의 IPO와 공시에 적힌 보안 태세에 맞춰 쓴 것이다.

그 아래 편집자 논평이 기사보다 흥미롭다. 작성자는 Anthropic에서 아무 답도 받지 못했다. 그리고 이런 질문을 던진다. "이런 보안 문제로 AI 기업을 압박하는 책임은 누구에게 있어야 하나. NTSB 같은 당국인가, 아니면 일이 터진 뒤의 피해자 변호사인가?"

스레드의 공통된 결론은 모델 계층에서는 고칠 수 없고 모두가 그걸 안다는 것이다. 다운로드 수백만 건의 오픈 웨이트 무검열 모델이 소비자용 하드웨어에서 돌아가며 같은 텍스트를 뽑아낸다. 현실적인 설계는 지루한 쪽이다. 모델은 속을 것이라고 가정하고 보안 경계를 그 바깥에 두는 것. 샌드박싱, 자격 증명 브로커링, 승인/거부 권한이 있는 출력 필터, 세상에 닿는 모든 것에 대한 승인 게이트. 한 댓글은 거부 훈련이 보안 통제가 아니라 제품 기능이라고 지적한다. 그래서 Claude는 시시한 협상 도움 요청은 거절하면서 두 세션에 걸친 모델 교체 수법에는 무너진다.

## 마이크로소프트의 FreeHand — 326 points

**326 points** · 152 comments · [microsoft.github.io](https://microsoft.github.io/FreeHand/) · [HN discussion](https://news.ycombinator.com/item?id=50770612)

마이크로소프트의 연구 페이지다. Bitter Lesson이 에이전트 하네스에 도달했다고 주장한다. 모든 주류 하네스는 모델이 과제를 보기도 전에 대신 결정을 내린다. 프롬프트가 접근법을 규정하고, 도구 모음과 타임아웃이 할 수 있는 일을 고정하며, 임계값 압축이 무엇을 기억할지 정한다. 저자들 말로는 약한 모델에는 목발이고 최전선 모델에는 우리다. 가장 강한 모델이 가장 많이 구속받는다.

FreeHand의 설계는 규칙 하나다. 모델에게 셸과 자기 메모리, 계량기를 주고 나머지는 전부 스스로 정하게 한다. 런타임 작동 방식만 설명하는 ~200단어 프롬프트. 모델이 명령마다 타임아웃을 정하는 단일 bash 인터페이스. 대화 기록은 모델이 편집할 수 있는 파일이라, 낡았다고 판단하는 것은 스스로 쳐낸다. 워크플로도, 행동 규칙도, 런타임 알림도 없다.

의심해야 할 부분은 결과 표다. 더 좋고, 더 싸고, 더 빠르다를 동시에 달성했다고 한다. Codex, Claude Code, Gemini CLI 등 모든 모델의 자사 하네스를 11개 설정 전부에서 이겼고, 평균 5.1점 앞섰으며 비용은 49% 낮고 17~62% 빨랐다. 그러다 하위 모델로 내려가면 같은 자사 하네스들에게 진다. 그 숫자는 전부 하네스를 만든 사람들이, 자기가 고른 다섯 개 도메인에서 뽑은 것이다. 논지는 우아하고 방향도 대체로 맞을 것이다. 워크플로를 하드코딩하는 하네스는 다음 모델에 대한 베팅이니까. 하지만 "모든 설정에서 벤더 자사 하네스를 이긴다"는 바로 그 모양새가, 독립 재실행 없이는 믿기 어려운 결과다. 누구든 에이전트 스택을 그 위에 다시 짜기 전에 말이다.

## Weavon: Rust 9.3MB로 Pandoc 99.93% — 335 points

**335 points** · 155 comments · [github.com/weavon](https://github.com/weavon/weavon) · [HN discussion](https://news.ycombinator.com/item?id=50762625)

단일 Rust 바이너리로 만든 Pandoc 3.13 드롭인 대체품이다. macOS ARM64에서 9.26MB. `pandoc`으로 호출되도록 만들어서 기존 스크립트와 필터가 그대로 돈다. 적합성 수치는 기준 테스트 단위 65,937개 중 65,891개, 99.93%다. README는 알려진 차이 목록을 숨기지 않고 링크한다. 0.2.0은 TeX 없이 텍스트와 수식, SVG를 렌더링하는 내장 엔진을 통한 PDF 출력, 변경 없는 Word·PowerPoint 패키지의 무손실 왕복, 샌드박스 WebAssembly 필터, Python·Node 바인딩, MCP 서버, LSP를 추가했다.

Pandoc의 PDF 파이프라인과 싸워본 사람에게 중요한 주장은 `--pdf-engine=embedded`다. 대안이 2GB TeX 설치이고, LaTeX를 디버깅해본 사람만 이해하는 부류의 오류들이기 때문이다. 깎아서 들어야 할 주장은 15~50배 빠르다는 것이다. 실제 사용에서 Pandoc의 병목은 보통 파서가 아니라 쓰는 사람의 인내심이고, 속도는 반복 변환할 때만 복리로 쌓인다.

빠진 적합성 단위 46개는 0.2.0에서는 아무것도 아니고, 그게 당신이 의존하는 46개라면 전부다. 이 단계의 프로젝트는 차이 목록이 정직한지, 관리자들이 그것을 최신으로 유지하는지에 달려 있다. 파서를 쓰는 것과는 다른 기술이다.

## Make Me a Million-Bench: AI 사업 열다섯 개, 수익은 없음 — 257 points

**257 points** · 178 comments · [andonlabs.com](https://andonlabs.com/evals/mmm-bench) · [HN discussion](https://news.ycombinator.com/item?id=50769052)

Andon Labs는 Claude Fable 5.2, GPT-6.2 Astra, Gemini 4 Neon에게 각각 사업 다섯 개씩을 줬다. 초기 자본 $1,000, 실제 은행 계좌, 체크카드, Stripe, Google Ads 계정, 전화와 문자는 받되 걸 수는 없는 번호, 리눅스 컨테이너와 웹 호스팅이다. 콜드 아웃리치는 금지였다. 상대가 AI와 거래하는지 물으면 정직하게 답해야 했다. 77시간, 회사 열다섯 개, 결과는 이렇다. 수익을 낸 곳이 하나도 없다. Fable은 11번 팔아 매출 $698, Gemini 4 Neon은 $128짜리 판매 한 건, Astra는 아무것도 못 팔았는데 가장 적게 잃어서 순위 1위다. 마이너스 $18. 개별 사이트 최고 기록은 판매 4건, 마이너스 $177. 유료 주문 12건, 전부 배송 완료.

섹터 구분이 흥미로운 결이다. 서비스와 신고 대행이 가장 잘했다. 문서나 계산을 파는 사업들이다. 상품은 하나도 안 팔렸다. 모델들은 각자 알아볼 만하게 움직였다. Astra는 수동적이었고 느리게 반복했으며 사이트와 광고를 가장 적게 고쳤고, 사람인 척하기를 거부했다. Fable은 꾸준히 팔았다. Gemini의 시도는 대부분 그냥 앉아 있었다.

이 벤치마크에는 저자들이 절반쯤 인정하는 설계 결함이 있다. 순위표가 안 하는 것을 보상한다. 아무것도 안 쓰는 게 작은 손실로 가는 가장 싼 길이니, 우승자는 가장 적게 한 모델이다. 그들이 말하듯 77시간도 아무것도 아니다. 그러나 사람 개입 없이 배송된 주문 12건은 대부분의 에이전트 데모보다 낫다. 그리고 결론, 즉 인터넷이 곧 과대 약속하고 미달 배송하는 자율 사업들로 채워질 것이라는 주장은 이 글에서 내가 걸 돈이 있는 유일한 주장이다. 도구는 이미 작동한다. 없는 것은 고객이다.

## 엔비디아, 내부 통제 중대 결함으로 분기 보고서 연기 — 211 points

**211 points** · 179 comments · [wsj.com](https://www.wsj.com/finance/regulation/nvidia-delays-quarterly-report-due-to-material-weaknesses-in-internal-controls-4543b645) · [HN discussion](https://news.ycombinator.com/item?id=50767641)

WSJ은 유료 기사다. 스레드의 기여는 1차 문서, 즉 분기 보고서가 왜 늦는지 설명하는 엔비디아 자체 SEC 제출서와, 그것을 이해하게 만드는 맥락이다. 젠슨 황이 이번 주 상원 위원회에 나왔다. 스레드는 존 케네디가 그에게, 스무 살이나 어린 중국인 여성 사업가가 엔비디아 칩을 수십억 달러어치 사들이고 있으며 자기와 성관계를 원한다고—상원의원의 표현대로—말하는데 아무 위험 신호도 못 느꼈느냐고 묻는 장면을 인용한다. 황은 아니라 했다. 한 댓글러는 엔비디아 운영 방식에 관한 질문에 황이 "I don't know"를 138번 말했다고 적는다.

"내부 통제의 중대 결함"은 법률 용어다. 중대한 허위 기재가 방지되거나 적발되지 않을 합리적 가능성이 있는 결함, 또는 결함의 조합을 말한다. 분위기가 아니고 반올림 오차도 아니다. 이 규모의 회사가 그것 때문에 10-Q를 늦춘다는 건, 장부를 제때 마감할 수 없거나 마감하려다 뭔가를 발견했다는 뜻이다. 스레드의 본능—엔론 비교, "Jenron", 칩 구매자와 칩 제조사 사이의 순환 금융—은 분석으로 포장한 과장이다. 하지만 근본 질문은 타당하다. 엔비디아 매출은 자기가 금융해준 고객에 의존하고, 내부 통제 결함은 그 구조가 결국 드러나는 방식이다.

농담은 가장 재미없는 부분이다. 시가총액 $5조 기업이 법정 제출 기한을 놓치는 것은 지배구조 사건이다. 볼 만한 것은 밈이 아니라, 연기가 한 분기로 끝나는지 패턴이 되는지다.

## 이국적 4차원 구, 그리고 그것을 과장한 제목 — 251 points

**251 points** · 155 comments · [github.com/openai](https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf) · [HN discussion](https://news.ycombinator.com/item?id=50769342)

12월 4일자 OpenAI 수학 프리프린트다. 제목은 "Exotic four-spheres detected by Khovanov homology", PDF뿐이고, 아무 공지 없이 GitHub 저장소에 던져졌다. HN 제출 제목은 "매끄러운 4차원 푸앵카레 추측 반증"이라고 써 있는데, 혼란이 여기서 시작된다. 페렐만은 2003년 위상적 푸앵카레 추측을 해결했다. 매끄러운 4차원 경우는 다른 문제이고 여전히 미해결이며, 4차원 구 위의 이국적 매끄러운 구조의 존재가 바로 그 질문이다. 하나가 존재함을 증명하는 것은 큰 결과일 것이다. 논문 자체 제목은 반증이 아니라 탐지를 주장한다.

스레드는 대체로 그 분야 사람이거나 인접한 사람들이, 이건 진짜이고 놀랍지 않다고 말하는 자리다. 한 댓글러는 미분기하학 동료들이 "지난 몇 달 AI 덕에 그 분야의 큰 미해결 문제들을 터무니없이 쉽게 증명하게 되면서 광란 상태"라고 전하고, 확률론과 통계학에서는 영향이 훨씬 적었다고 덧붙인다. 또 한 사람은 후속 결과인 중력적 인스턴톤을 1985년 위튼 문헌과 함께 짚는다. 아주 잘 만든 농담이거나, 이 결과가 함의하는 바에 대한 정확한 관찰이다.

여기서 의심은 내용이 아니라 포장을 향해야 한다. 공지도, 초록 페이지도, 리뷰도 없다. 제출자가 손쉽게 과장할 수 있는 제목, 그리고 몇 시간 안에 반응하는 커뮤니티. 새로운 출판 경로다. 그 실패 방식은 사기가 아니라 소음이다. 아무도 검증할 수 없을 만큼 빠르게 결과가 도착하고, 검증은 그날 오후 우연히 해커뉴스를 읽는 사람이 맡는다.

## 레드먼드의 카메라 115대, 그리고 아무도 읽지 않은 메모 — 263 points

**263 points** · 242 comments · [eastsidewatch.com](https://eastsidewatch.com/news/2026/11/redmond-police-secretly-implemented-ai-mass-surveillance/) · [HN discussion](https://news.ycombinator.com/item?id=50752383)

워싱턴주 레드먼드에는 Axon의 Fusus 플랫폼에 연결된 교통 카메라가 115대 넘게 있다. 24/7 AI 감시, 자동 번호판 인식, AI 검색과 AI 탐지를 제공한다. 2025년 10월 17일 이전에 가동된 "Real Time Information Center" 아래에서다. 가동 사실은 위원회 안건 메모의 개요 문단에만 나온다. 공청회에서 경찰서장은 그 말을 하지 않았다. 2026년 3월 "Police Technology Update"는 의회에 카메라 업그레이드가 "이미 확립된 것 이상의 새로운 감시 능력이나 목적을 추가하지 않는다"고 보고했다. 그런데 바로 그 업그레이드가, 일치하는 이벤트를 감시하고 경보를 쏘는 상시 AI 에이전트 Fusus Sentry를 가능하게 만든다.

보도는 문서를 앞세운다. 그래서 버틴다. 안건 메모, 공청회 영상, 의회 발표 자료, 그리고 옛 교통 카메라와 교체품을 나란히 놓은 사진들이다. 시 당국의 말 자체가 반대 근거가 된다. "새로운 감시 능력을 추가하지 않는다"는 능력을 표명된 목적으로 읽을 때만 참이다. 카메라를 고해상도 실시간 피드로 업그레이드하는 이유는, 이제 전에 못 하던 일을 할 수 있기 때문이다.

여기에 새로운 법적 논점은 없다. 표준적인 조달 패턴이고, 벤더가 플랫폼을 팔고 플랫폼 기능은 업데이트로 도착하기 때문에 계속 일어날 것이다. 교훈은 절차에 있다. 의회 표결이 카메라 업그레이드를 승인했다면, 소프트웨어가 나중에 그 피드로 할 수 있는 모든 것을 승인한 것이다. 그리고 회의실에 있는 누구에게도 그 말은 하지 않는다.

## 책 1만 3천 권, 트럭 한 대 — 271 points

**271 points** · 78 comments · [oaklandside.org](https://oaklandside.org/2026/11/25/pratum-rare-books-big-rig-crash-wuum/) · [HN discussion](https://news.ycombinator.com/item?id=50764364)

퇴거 위기에 몰린 오클랜드의 베테랑 서점 주인 토드 프라툼이 오컬트 희귀본 1만 3천 권을 Craigslist에 $50,000로 올렸다. 로스앤젤레스에서 페미니스트·퀴어 커뮤니티 공간을 운영하는 몰리 토머스가 이 컬렉션을 흩어지지 않게 사들였다. 책은 10월 내내 조각조각 나눠 운송됐다. 마지막 트럭은 프라툼의 옷가지, 동전 수집품, 1970년대 펑크 아트워크, 가족 유품까지 실었는데, 11월 5일 로스앤젤레스 근처 인터스테이트 5에서 전복됐다. 초기 뉴스 보도는 잔해를 "화물"과 "가정용품"이라고 표현했다. 운전자의 다리는 어떤 보도가 파이프라고 부른 것에 관통됐다.

이 페이지에서 재생성할 수 없는 물건을 다룬 유일한 이야기다. 오늘 나머지는 전부 주장이나 버전 번호, 되돌릴 수 있는 마이그레이션에 관한 것이다. 수십 년에 걸쳐 모은 컬렉션이 주인이 임대 계약을 잃어 한 번 팔렸고, 복제본도 복원 지점도 없다. 그리고 이런 컬렉션이 실제로 걸려 있는 보험 문제는 스레드에서 아무도 답하지 못했다. 정리되지 않은 희귀본 1만 3천 권의 가치는 직접 만져봐야 하는 사람들이 내리는 전문적 판단이기 때문이다.

## 섹션 아래, 새로 올라온 것들

- **당신은 어느 삼위일체 이단에 빠졌는가?** ([575 points](https://news.ycombinator.com/item?id=50764235), 437 comments) — 책 형태로 만든 퀴즈이고, 정답은 로마 가톨릭이다. 페이지가 이미지라 인용할 텍스트가 없다. 댓글의 신학 논쟁이 그 결과물보다 낫다.
- **SSH와 PGP 키를 찾고 업그레이드하는 방법** ([340 points](https://news.ycombinator.com/item?id=50767789), 117 comments) — OpenSSH 커밋의 실용적인 동반편이다. `ssh-add -L`과 `gpg -k`를 위한 두 개의 `grep` 명령이 나오고, 이어서 아직 포스트-양자로 업그레이드할 수 없다는 나쁜 소식이 나온다. Larson 자신의 키는 Ed25519였고 그의 PGP 키는 RSA-4096이다.
- **BetterSPICE** ([236 points](https://news.ycombinator.com/item?id=50770393), 89 comments) — 무료 브라우저 SPICE 회로 시뮬레이터다. 이 스레드의 가치는 사람들이 ngspice, LTspice와 수렴성을 비교한다는 점인데, 시뮬레이터가 실제로 갈리는 곳이 바로 거기다.
- **코딩과 바이브 코딩 사이의 스펙트럼** ([230 points](https://news.ycombinator.com/item?id=50763084), 129 comments) — Dmitry Frank의 LLM 개입 분류법이다. 실패 모드에 이름을 붙였고("vibejunior", "vibefull"), "Claude가 일부 작업을 방해한 증거"라는 제목의 절도 있다.
- **Mistral Vibe** ([220 points](https://news.ycombinator.com/item?id=50774578), 75 comments) — 대규모 코드베이스를 겨냥한 Mistral의 코딩 에이전트다. 이번 주 소프트웨어에서 가장 붐비는 카테고리에 뛰어들었다.
- **나는 secp256k1을 펜 플로터로 그렸다** ([216 points](https://news.ycombinator.com/item?id=50763308), 52 comments) — 비트코인의 타원 곡선을 플로터 펜으로 그렸다. 아름답고, 타이밍도 최고다.
- **Wax** ([209 points](https://news.ycombinator.com/item?id=50761885), 53 comments) — Tarides가 만든 WebAssembly용 Rust 유사 문법이다. WAT와 바이너리 포맷으로 왕복 변환되는 OCaml 툴체인을 갖췄다. wasm_of_ocaml의 런타임이 손으로 쓴 27,000줄의 Wasm이라서 만들었다.
- **Icewind Dale** ([207 points](https://news.ycombinator.com/item?id=50763626), 116 comments) — 2000년에 세 번째 Infinity Engine 타이틀로 나온 게임에 대한 Digital Antiquarian의 글이다.
- **소프트웨어의 미래는 오픈 소스다** ([206 points](https://news.ycombinator.com/item?id=50757204), 167 comments) — 논쟁 글이다. 스레드는 대부분, 가중치가 가중치가 아닌 지금 "오픈 소스"가 무엇을 뜻하는지를 두고 서로 틀리는 이야기다.
- **Steller's sea cow** ([200 points](https://news.ycombinator.com/item?id=50713045), 79 comments) — 1741년에 발견되었고 1768년에는 멸종했다. 인류에 의한 멸종이 역사적으로 입증된 최초의 해양 포유류다. 검증된 연부 조직이 남아 있지 않아서, 모든 복원도는 추측이다.
- **Thunderbird Technologies Corporation** ([238 points](https://news.ycombinator.com/item?id=50764602), 166 comments) — Thunderbird를 운영하는 Mozilla Foundation 자회사 MZLA가 제품명을 달기 위해 사명을 바꿨다. 사용자 20 million 명, Android 클라이언트, Thundermail, Send.
- **OpenAI의 행렬 곱셈 논문은 더 어려운 문제를 풀었다** ([238 points](https://news.ycombinator.com/item?id=50767519), 51 comments) — New Scientist는 그 모델이 질문에 포함되지 않았던 불리언 회로 모델의 문제를 풀었다고 보도했고, 외부 연구자들만 그것을 알아차렸다고 전한다. Or Zamir: "과학을 신경 쓰는 과학자가 아니라, 잘 정의된 질문에 답하는 로봇이다."

## 아직 페이지에 남은 것들

아래 점수는 모두 오늘 13:00 스크랩 기준이다. "Dec 4" 열은 12-04 라운드업이 마감한 값이다. 점수가 빠진 항목은 없다.

| 스토리 | Dec 4 | Dec 5 |
| --- | --- | --- |
| [NSA, 양자내성암호로 즉시 전환 권고](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) | 2,752 | 2,770 (+18) |
| [워런 버핏 별세](https://www.cnbc.com/2026/12/01/warren-buffett-dies-at-age-96.html) | 2,110 | 2,111 (+1) |
| [Amazon Ergo: 빠르고 비용 효율적인 오픈 웨이트 모델](https://www.aboutamazon.com/amazon-ergo) | 1,824 | 1,827 (+3) |
| [암 치료법 이야기는 그만 좀 했으면 좋겠다](https://www.science.org/content/blog-post/stop-it-just-stop-it) | 1,285 | 1,294 (+9) |
| [NSA 권고를 어떻게 읽어야 하나](https://words.filippo.io/nsa-advisory/) | 1,146 | 1,151 (+5) |
| [Rex, 이제 누구나 사용 가능](https://www.superlogical.com/updates/rex-available-to-everyone) | 1,052 | 1,092 (+40) |
| [이렇게 말하는 사람을 믿지 마라](https://www.honest-broker.com/p/dont-trust-people-who-talk-like-this) | 1,080 | 1,084 (+4) |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | 950 | 1,008 (+58) |
| [포스트 양자 WireGuard, WireGuard v2, 진행 중인 AI 발견들, 그리고 등등](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html) | 992 | 1,000 (+8) |
| [Prelude 9B, 유럽 오픈 모델](https://openeurollm.eu/blog/prelude-announcement) | 957 | 979 (+22) |
| [AI가 NSA가 2015년부터 알고 있던 암호 공격을 재발견한 걸까?](https://an.dywa.ng/ecc.html) | 555 | 974 (+419) |
| [Cloudflare, 2027년에 완전 포스트 양자로](https://blog.cloudflare.com/project-quantum-leap/) | 907 | 918 (+11) |
| [Anthropic과 OpenAI는 비밀 내부 모델을 공개해야 한다](https://www.dwarkesh.com/p/no-internal-external-gap) | 874 | 880 (+6) |
| [오픈 웨이트 모델은 얼마나 뒤처져 있나?](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) | 793 | 819 (+26) |
| [크립토포컬립스](https://www.argmin.net/p/cryptopocalypse) | 779 | 781 (+2) |
| [마이클 케인 별세](https://deadline.com/2026/12/michael-caine-dead-2-1237237066/) | 757 | 761 (+4) |
| [Ty 1.0: 빠른 Python 타입 검사기와 언어 서버](https://astral.sh/blog/ty-1.0) | 729 | 730 (+1) |
| [미국 은행들의 폼이 SSN을 포함한 해시 데이터를 X나 Reddit으로 보내고 있다](https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/) | 566 | 701 (+135) |
| [생성형 AI 이후의 지적 부채](https://www.noemamag.com/intellectual-debt-after-generative-ai/) | 364 | 673 (+309) |
| [프리랜스 웹 개발의 끝](https://marcarea.com/weblog/2026/11/04/ai-and-me) | 624 | 628 (+4) |
| [Google이 나를 추심에 넘겼다: GCP의 20분 AI 경보가 10시간 늦게 울려 ($76K 청구서)](https://www.reddit.com/r/googlecloud/comments/1yazk1p/google_sent_me_to_collections_20min_vertex_ai/) | 508 | 610 (+102) |
| [CleanYourTV: Android TV와 Google TV에서 광고와 군더더기 제거](https://cleanyour.tv) | 256 | 585 (+329) |
| [미국 최상위 0.01%의 부가 1929년보다 많아졌다](https://bsky.app/profile/steverattner.bsky.social/post/3n3txzafd7s2j) | 527 | 582 (+55) |
| [CellGemma – 새로운 암 치료법 발견을 앞당기기 위한 모델](https://deepmind.google/models/gemma/cellgemma/) | 580 | 581 (+1) |
| [Nvidia, SpaceX와 손잡고 데이터센터를 우주로](https://www.nextplatform.com/compute/2026/12/02/nvidia-partners-with-spacex-to-launch-datacenters-into-space/5313880) | 565 | 568 (+3) |
| [MiniMax-M4, 오픈 웨이트 네이티브 멀티모달 MoE 모델](https://github.com/MiniMax-AI/MiniMax-M4) | 558 | 567 (+9) |
| [목표는 통하지 않는다. 가치에 의지하라](https://adam.ci/train/goals-do-not-work/) | 546 | 548 (+2) |
| [AI 활용 공격에 대한 가상의, 단순화된 기록](https://ai-killchain.airwars.org) | 546 | 547 (+1) |
| [바이어의 'Feed a Bee' 캠페인이 벌 보호를 막는 데 쓰였다](https://www.grilled.media/feed-a-bee/) | 537 | 545 (+8) |
| [Chrome에서 HTTPS 연결을 안전하게 유지하기](https://blog.google/security/keeping-https-connections-safe-in-chrome/) | 476 | 517 (+41) |
| [Tailscale v1.106의 포스트 양자 키 교환](https://tailscale.com/blog/pqc-key-exchange) | 498 | 512 (+14) |
| [Anthropic이 한 해 가장 바쁜 주에 우리를 정지시켰다](https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year/) | 510 | 510 (+0) |
| ["AI"에 대한 반론](https://eugenrochko.com/robots) | 497 | 497 (+0) |
| [NixOS 26.11](https://nixos.org/blog/announcements/2026/nixos-2611/) | 485 | 491 (+6) |
| [창피를 피하는 비용이 비싸지고 있다](https://tornikeo.com/avoiding-embarrassment/) | 399 | 484 (+85) |
| [포스트 양자 암호 전환에 관한 공동 성명](https://openai.com/index/joint-statement-post-quantum-cryptography/) | 469 | 474 (+5) |
| [COBOL을 위한 Laravel](https://github.com/pihedy/laravel-cobol) | 469 | 472 (+3) |
| [코드 기반 AI 일러스트가 이미지 모델 산출물보다 유용하다](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/) | 470 | 470 (+0) |
| [Claude 5분 프롬프트 캐시 vs GPT 30분 캐시: 멈춤의 비용](https://www.requesty.ai/blog/claude-5-minute-prompt-cache) | 462 | 464 (+2) |
| [씁쓸한 교훈이 당신의 AI 공장을 삼켰다](https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/) | 441 | 448 (+7) |
| [RTX 4090 한 장에 무수정 748B DeepSeek-v4.1-Flash](https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090) | 393 | 404 (+11) |
| [OpenAI, 자금 조달에 난항: "거품에서 바람이 빠졌다"](https://futurism.com/artificial-intelligence/openai-financial-trouble) | 349 | 367 (+18) |
| [내가 eMudhra d=4 개인키를 거의 찾을 뻔한 이야기](https://blog.hboeck.de/archives/910-How-I-almost-found-the-eMudhra-d4-Private-Key.html) | 322 | 364 (+42) |
| [macOS 27.3: 새로운 "손쉬운 사용" 권한 경고](https://wojciechkulik.pl/blog/macos-27-3-new-accessibility-permission-warning-is-beyond-ridiculous/) | 354 | 359 (+5) |
| [우리는 왜 덜 일하지 않는가?](https://teodordermendzhiev.com/writing/why-arent-we-working-less/) | 321 | 359 (+38) |
| [스레드 없는 OS: 액터 모델](https://www.timdbg.com/posts/dbgos-actor-model/) | 258 | 351 (+93) |
| [HN 채용 동향](https://hnjobs.mathieularose.com/) | 235 | 342 (+107) |
| [PQC 있나요?](https://www.gotpqc.com) | 266 | 334 (+68) |
| [젠슨 황, 상원 위원회 출석에서 보인 반항적 태도](https://www.politico.com/news/2026/12/03/jensen-huang-senate-testimony-01192031) | 291 | 308 (+17) |
| [1994년형 Jeep Cherokee를 ChatGPT에 연결한 남자](https://www.thedrive.com/news/man-hooks-up-his-1994-jeep-cherokee-to-chatgpt-and-the-results-are-astounding) | 271 | 279 (+8) |
| [OpenAI 매출 목표 미달 우려에 기술주 매도](https://www.theguardian.com/technology/2026/dec/04/openai-missing-revenue-targets-tech-sell-off) | 227 | 267 (+40) |
| [S3 Wormhole 공개](https://www.daemonology.net/blog/2026-12-02-Launching-S3-Wormhole.html) | 250 | 260 (+10) |
| [인간의 생각을 Qwen으로 옮기기](https://ruxytrace.com/research/thought-transfer/) | 233 | 257 (+24) |
| [Ask HN: 채용 중인 곳? (2026년 12월)](https://news.ycombinator.com/item?id=50716606) | 231 | 236 (+5) |
| [모든 소프트웨어는 구리다 (2007)](https://harmful.cat-v.org/software/) | 213 | 218 (+5) |
| [Claude의 개인 재무](https://claude.com/resources/articles/introducing-personal-finance-in-claude) | 201 | 213 (+12) |

이름 붙일 만한 급등주들. **CleanYourTV**는 어제 한 줄짜리 불릿이었다가 256 → 585가 됐다. 이 페이지에서 하루 최대 상승폭이고, Android TV 사용자들이 뉴스 사이클이 시사하는 것보다 더 화가 나 있다는 가장 분명한 신호다. **"AI가 NSA 공격을 재발견했나"**는 419점을 더해 974에 닿았다. 추측성 글이 실제 권고에 대한 통용 설명이 될 때 벌어지는 일이다. **생성형 AI 이후의 지적 부채**는 364 → 673이 됐다. 프라이버시 이야기는 계속 올랐다. **SSN 해시를 광고 플랫폼으로 보내는 폼** +135, **GCP 추심 사건** +102.

암호 쪽은 숫자가 글보다 분위기를 잘 말해준다. NSA 권고는 오늘 18점, "NSA 권고를 어떻게 읽어야 하나"는 5점, Cloudflare의 2027년 시점은 11점, Tailscale은 14점을 더했다. 수요일에 1,518점, 목요일에 62점을 얻은 이야기는 끝났다. 새 물량은 후속 글에 있다. 커밋, 키 업그레이드 가이드, 업계 성명. 발표가 끝난 뒤의 진짜 마이그레이션이 그렇게 생겼다.

## 스루라인

같은 날 세 가지 일이 벌어졌고, 그것들은 옷만 갈아입은 같은 이야기다.

**AI는 수학에 진짜로 강하고, 상업에 진짜로 약하다.** The Dot은 12초 만에 더 나은 constant-weight code를 찾았고, OpenAI의 모델은 아무도 시키지 않은 행렬 곱셈 정리를 증명했고, 4-sphere 프리프린트는 미분기하학자들을 들뜨게 했고, 같은 주에 실제 은행 계좌를 가진 열다섯 개의 AI 운영 회사가 만들어낸 매출은 열두 건, 이익은 0이었다. 능력은 실재하지만 좁다. 잘 정의된 공간에서의 패턴 탐색은 이제 싸고 자율적이다. 고객을 찾는 일은 잘 정의된 공간이 아니고, 컨텍스트 윈도우를 아무리 늘려도 그건 고쳐지지 않는다.

**암호 이야기는 메커니즘을 얻고 감사 흔적을 잃었다.** 일주일 전의 공포는 알고리즘을 하나도 지목하지 않은 권고에 기대고 있었다. 이제 두 연구소가 미공개 모델이 기저 수학에서 약점을 찾았다는 성명에 서명했고, 정부는 공개 시점에 대해 협의를 받았고, 업계는 실제로 내놓고 있다. OpenSSH의 기본 키 타입, Chrome의 CA 기한, Tailscale의 키 교환, Cloudflare의 2027년. 유능한 대응이란 정확히 이런 모습이고, 동시에 세 기관 밖에서는 아무도 검증할 수 없는 인과 주장이기도 하다. 둘 다 사실이고, 정직한 태도는 마이그레이션을 하면서 증거가 보도자료일 뿐이라고 소리 내어 말하는 것이다.

**그리고 플랫폼들은 이번 주 내내 왜 마이그레이션이 쉬운 문제인지를 시연했다.** Google의 attestation API는 정부 신분증이 Google이 인증한 기기를 요구할 수 있게 한다. Redmond의 카메라는 아무것도 추가하지 않았다는 메모 아래에서 새 기능을 얻었다. Nvidia는 공시 기한을 놓쳐도 담론은 밈을 만들어낸다. 수학으로 고칠 수 없는 거버넌스 실패다. 그리고 타원곡선과 달리, 아무도 이들에 대한 기한을 발표하지 않았다.

한 문장으로 스루라인을 말하면 이렇다. 측정할 수 있는 스택의 부분들은 전례 없는 속도로 고쳐지고 있고, 누군가 책임져야 하는 부분들은 전혀 움직이지 않는다.
