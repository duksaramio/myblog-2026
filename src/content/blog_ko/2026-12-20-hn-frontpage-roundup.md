---
title: "해커 뉴스 프런트 페이지 라운드업 — 2026년 12월 20일"
pubDate: 2026-12-20
description: "Anthropic 연구 격전의 사흘째는 차단 목록과 라이선스, 취소 원장으로 번지고, geohot은 그 분노가 곧 상품이라고 말하며, 프런트 페이지는 PFAS와 Flock 카메라, 그리고 시각장애 프로그래머가 듣는 것에 대해 논쟁한다."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "ko"
---

PST 13:00 기준으로 랭크된 500개 ID 중 132개가 200포인트를 넘겼다. 어제는 145개였다 — 상위 500위 창은 계속 돌아가니 이건 관심이 꺾인 게 아니라 천장이 낮아진 것이다. 아카이브에 새로 들어온 스토리는 23개, 이어져 오는 스토리는 109개, 그중 26개가 20포인트 이상 움직였다. Anthropic 연구 제한 사흘째: 프런트 페이지는 이제 정책을 두고 논쟁하는 걸 멈추고 그 주변에 뭔가를 만들기 시작했다 — IP 차단 목록, 또 하나의 라이선스, 취소 원장, 가격 해부. 그리고 600포인트짜리 에세이 하나가 분노가 곧 마케팅이라고 주장한다.

## 웹사이트에서 Anthropic 트래픽 차단하기 — 1,268 points

**1,268 points** · 537 comments · [github.com](https://github.com/LEXUGE/robotic) · [HN discussion](https://news.ycombinator.com/item?id=50976255)

Anthropic의 소스 네트워크를 막는 저장소다 — 등록된 ASN과 Anthropic이 공개한 크롤러·서비스 주소를 대상으로, nftables 규칙셋(`anthropic.nft`, `inet block_anthropic`만 교체)이나 Cloudflare WAF 커스텀 규칙을 쓰고, 대안으로 계정 단위 IP 목록 import를 지원한다. `data/update.py`가 Anthropic이 직접 공개한 소스 URL에서 IP 목록을 새로 고친다. 핵심은 시점이다. 12월 18일 안전장치 발표를 존재 이유로 인용한다. README 맨 위는 이제 "Removed"다 — 스토리가 프런트 페이지에 올라간 뒤 작성자가 내렸고, 최상위 댓글은 이유를 묻는다. 포크(`geri4/robotic`)에는 전체 README와 IP 목록이 그대로 남아 있다.

스레드는 Anthropic과 아무 상관 없는 깔끔한 분열이다. 몇몇은 발견되고 싶어 한다. 요즘 LLM을 검색엔진처럼 쓰는데, 모델이 읽지 못하는 사이트는 영영 보지 못할 사이트다. 사업자들은 안 보이는 상태로는 못 버틴다고 말한다. 다른 쪽은 그럴 필요 없다고 말한다. 그들의 ASN을 막고, 요청량 기준으로 자체 fail2ban을 돌리고, 글 절반은 사람 확인 뒤에 내놓으라고. 한 댓글러는 Claude가 스스로를 에이전트라고 밝히고 `robots.txt`를 지킨다고 짚는다. 즉 이건 지금 규칙을 지키는 쪽을 겨눈 것이지, 서버를 두드리는 익명 스크레이퍼를 겨눈 게 아니다. 그게 이번 주 전체에서 불편한 지점이다. 차단은 보복이고, 보복은 차단당하는 걸 신경 쓰는 쪽에만 통한다.

## Claude API 요금 내지 마라 — 947 points

**947 points** · 425 comments · [lukasschwab.me](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html) · [HN discussion](https://news.ycombinator.com/item?id=50971112)

Lukas Schwab은 Artificial Analysis Intelligence Index를 가져다 로그 스케일 비용 축을 선형으로 뒤집고, 토큰을 태스크당 비용으로 환산했다. 결론: 비용-지능 프런티어에 올라 있는 건 Claude Fable 5.2 하나뿐이고, 그것도 간신히. Anthropic이 파는 나머지는 두 축 모두에서 밀린다. 토큰당 가격은 Fable 5.2와 GPT-6.3 Astra가 똑같다(입력 $8/M, 출력 $40/M). 차이는 Claude 모델이 태스크당 토큰을 훨씬 많이 태운다는 점이다. 최상단에서는 가격 4.3배에 인덱스 +0.74포인트다.

방법론 지적은 정당하고 훔쳐 쓸 만하다. 로그 비용 축은 배수를 숨기고, 제공사는 차트 대신 롤아웃 단위 원본 데이터를 내놔야 한다. 사각지대는 이게 블로거 한 명의 벤치마크 모양 논증이라는 것이다 — 출처는 거의 전부 남의 메타 벤치마크고, 자기 결론에는 "dubious" 딱지가 붙어 있다. 스레드는 HN 스레드가 하는 대로 한다. 어느 인덱스냐를 두고 옥신각신하다가, 0.74포인트 차이가 사려는 바로 그것이 아니라면 4.3배는 결정적이지 않다고 짚는다. 그래도 이번 주의 다른 스토리는 Anthropic의 가격 결정력이고, 이건 그 반대편 가격표다.

## Tell HN: LinkedIn이 프리미엄 판매에 사기를 쓰고 있다 — 806 points

**806 points** · 139 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50968901) · [HN discussion](https://news.ycombinator.com/item?id=50968901)

"Services" 기능에 대한 얘기다. Service Request 알림이 요청자 이름과 요청 내용과 함께 온다. 그 요청 목록은 원래 보였는데 이제 Premium 기능이다. 누군가 요청했다는 사실은 볼 수 있다. 무엇을 요청했는지 보거나 연락하는 건 돈을 내야 한다. 사기라는 주장은, 플랫폼이 구매자가 있는 것처럼 인상을 만들어놓고 그 구매자를 유료벽 뒤에 넣었다는 것이다.

댓글러들은 흔한 것들을 덧붙인다. 데스크톱에서만 작동하는 Premium 해지 플로우, 개인정보를 받아간 뒤에 요구하는 신분증 사진, 계정 삭제 후에 오는 스팸. 가장 날카로운 교정은 이런 게 애초에 개인 요청이 아니었다는 것이다 — 그냥 일반 리드이고, 돈을 내도 품질이 낮다. 그게 더 고약한 버전이다. 요청이 진짜 신호라면 유료벽은 갈취다. 요청이 리드 생성 부산물이라면, 유료벽은 LinkedIn이 스스로 만든 알림을 미끼로 팔리고 있는 것이다.

## 이미 너무 늦었다 — 624 points

**624 points** · 580 comments · [geohot.github.io](https://geohot.github.io//blog/jekyll/update/2026/12/20/its-already-too-late.html) · [HN discussion](https://news.ycombinator.com/item?id=50978627)

George Hotz가 안전장치 사이클을 읽는다. 순서에 대한 그의 독법: 제한을 걸고 싶으면 조용히 걸고, 사람들이 항의할 때 분류기가 잘못했다고 사과하면 된다. 대놓고 발표하면서 "우리 내부 모델에는 이 제한이 없다"는 문장을 본문에 남겨두는 건 목표가 분노라는 뜻이다 — Mythos 라운드도 같은 짓을 했고, 다들 패닉했던 그 모델은 이후 오픈 웨이트에 추월당했다. 그다음 시야를 넓힌다. AI가 자기보다 싸고 낫다면 모든 디지털 작업의 비용은 0으로 가고, 그러면 자산은 가볍고 IP는 무거운 사업이 경제에서 가장 노출된 주체가 되며, 그게 Anthropic이다. "자기 사업을 파괴하는 걸 자기 손으로 만들었고, 그 제한이 실제로 통하지 않을 거라는 것도 안다."

개인적인 대목이 논쟁보다 흥미롭다. 몇 년간 그냥 도장만 찍어온 세금 신고서를 ChatGPT로 검토시켰더니 심각한 오류 다섯 개를 찾아냈고, 이제 내년에 회계사를 쓸지 묻는다. tinygrad의 소프트웨어 쪽은 "진지하게 재고해야 한다". 댓글들은 이걸 논쟁할 가치가 있는 명제로 다룬다. 디플레이션은 고용 재편보다 먼저 오고, IP 기반 사업 모델은 라이선스로 그걸 빠져나갈 수 없다.

## Cloudflare, 핑거프린팅을 피하려는 사용자를 차단 — 553 points

**553 points** · 292 comments · [lemmy.ml](https://lemmy.ml/pictrs/image/62b066e7-d3b4-43c0-b8a2-b4b4f6d5fe2f.jpeg) · [HN discussion](https://news.ycombinator.com/item?id=50975635)

제출된 건 Lemmy 스크린샷이고, 우리가 가진 어떤 추출 경로로도 로드되지 않았다. 내용은 스레드 쪽이다. 사생활 보호 모드와 uBlock을 쓴 Firefox가 지난주까진 되던 사이트에서 Cloudflare 챌린지로 완전히 막히고 있다. Cloudflare 자체의 `debug.challenges.cloudflare.com`은 Turnstile을 통과시키면서도 "canvas randomization detected"를 띄운다. Kagi는 모든 검색에서 Firefox + VPN 사용자에게 챌린지를 걸기 시작했다. Tor Browser는 멀쩡히 된다. 이게 핵심이다 — 막는 쪽은 프라이버시를 탐지하는 게 아니라 기본값이 아닌 설정을 탐지한다.

가장 좋은 댓글이 가장 우울한 댓글이다. 사용자 쪽 강화는 덜 식별되는 게 아니라 더 식별되게 만든다. 기본 핑거프린트에서 벗어나니까. 안티 핑거프린팅은 브라우저 제조사만 제대로 구현할 수 있다. 같은 스레드에서 사이트 운영자들은 반대 논거를 댄다. 초당 100요청으로 봇 트래픽이 수백만 페이지씩 들어오는데, Cloudflare는 온라인 상태를 유지하는 값싼 방법이라고. 둘 다 맞고, 패자는 Chrome 기본값을 못 쓰는 사람들이다. 또 한 댓글러는 Vercel의 체크포인트가 WebGL을 끈 브라우저를 막고, Seamonkey와 Waterfox Classic도 같은 처리를 받는다고 덧붙인다.

## 눈이 안 보일 때 코드는 어떻게 생겼나 — 498 points

**498 points** · 66 comments · [quin.fyi](https://quin.fyi/posts/what-code-looks-like.html) · [HN discussion](https://news.ycombinator.com/item?id=50965110)

Paperback을 Rust로 다시 쓴 시각장애 개발자가 실제 셋업을 설명한다. "스크린 리더"라는 말보다 훨씬 낯설고 구체적이다. NVDA에 Eloquence, 분당 910단어, 피치 55, 구두점은 "some"으로 두지만 중괄호는 소리 내어 읽는다. 들여쓰기는 피치로 온다. 들여쓴 줄마다 깊이를 따라가는 톤이 울리고, 닫는 중괄호는 음계를 따라 내려온다. `get()`이 "left paren right paren"으로 읽히지 않는 건 자기가 뭘 쳤는지 알기 때문이다. 확인이 필요하면 화살표로 문자 하나씩 짚는다.

후반부는 아무도 예상 못 하는 대목이다. 그는 코드를 점자로 생각한다. 6점 셀, 산문엔 EBAE, 수식과 연산자엔 Nemeth, 괄호엔 UEB. 그러니 인자 없는 호출 하나에도 점자 코드 세 개와, 숫자 모드에서 빠져나오기 위한 grade-1 표시가 필요하다. 시각장애 프로그래머 친구는 구두점을 너무 안 읽는다며 그를 미쳤다고 본다고 전한다. 그리고 `1abc`에 대한 그의 머릿속 그림은 특정한 6셀 배열이다. `fmt::Debug` 구현을 두 가지 발화 속도로 훑는 2분짜리 오디오 클립도 있다. 논증도 명제도 없다. 그저 대부분의 독자가 상상조차 못 해본 감각 세계를 현업 개발자가 조용히 묘사할 뿐이고, 스레드의 반응은 감사다.

## TypeScript의 새 Content Mapper API는 큰 일이다 — 488 points

**488 points** · 120 comments · [colinhacks.com](https://colinhacks.com/essays/typescript-content-mappers) · [HN discussion](https://news.ycombinator.com/item?id=50974454)

Colin McDonnell이 TypeScript 7.1의 Content Mapper를 설명한다. 진짜 플러그인 시스템이다. `tsc`가 `tsconfig.json`에 등록된 외부 실행 파일과 stdio로 JSON-RPC를 주고받는다. 그래서 `.sql` 파일이나 `.toml`, `.vue` 컴포넌트를 `import`하면 진짜 타입이 나오고, 디스크에 `.d.ts`를 만들거나 백그라운드 워처를 돌리지 않고도 저장 즉시 수정이 반영된다. 10년치 우회로의 끝이다 — 코드젠 워처(`prisma generate`, `graphql-codegen`, `sqlc`), 컴파일러 몽키패치(`vue-tsc`, `svelte-check`, `astro check`), 아니면 세상을 템플릿 리터럴 TypeScript로 다시 쓰기.

열광은 저자가 스키마 라이브러리를 쓰는 사람이고 매퍼가 바로 그가 원하는 것이라는 사실과 함께 받아들여야 한다. 그는 또한 9년 전에도 TypeScript 플러그인 API가 있었지만 언어 서버에서만 작동해서 아무도 안 썼고, TS 7의 Go 포팅이 어차피 JS 몽키패치를 깨뜨렸다는 점 — 이게 지금 나온 이유다 — 을 솔직히 말한다. 스레드에 열린 질문은 성능과 에디터 지원이다. import마다 JSON-RPC 왕복은 싸다. 모노레포가 파일 4,000개를 import할 때까지는.

## 1Password, 가짜 면접이 침해로 이어지자 리눅스 기기 사용 중단 — 455 points

**455 points** · 411 comments · [theregister.com](https://www.theregister.com/security/2026/12/18/1password-to-ditch-corporate-linux-devices-after-bogus-job-interview-led-to-breach/5317662) · [HN discussion](https://news.ycombinator.com/item?id=50965782)

더 레지스터가 1Password의 포스트모텀을 다뤘다. 개발자가 가짜 취업 면접에 참여했고, '면접관'이 필수 보안 스택을 온전히 갖추지 못한 회사 리눅스 머신에 접근한 뒤 거기서 GitHub 토큰까지 챙겼다. 비공개 소스 저장소 다운로드는 11월 17일 시작됐고, 공격자는 19일에는 프로덕션에서 코드를 돌리고 있었다. 릴리스 경로는 머지에 필요한 리뷰 없이도 태그로 배포할 수 있었고, 리뷰되지 않은 브랜치에서 돌아가는 워크플로에서는 저장소 수준 시크릿에 닿을 수 있었다. 악성 코드는 24분 동안 살아 있었다. 유출된 건 고객 이름, 이메일 주소, 계정 메타데이터, 그리고 계정 복구와 초대 이메일에 쓰이는 토큰 — 유럽과 캐나다가 별도 인프라를 쓰기 때문에 미국 환경만 해당한다. 회사 자체 조사로는 볼트 접근은 없었다. 복구 코드는 6자리에서 10자리 영숫자로 늘었고, 회사 기기로 들어오는 원격 연결은 이제 차단되며, 회사 리눅스 머신은 퇴역한다.

1Password가 말하지 않는 숫자는 고객이 몇 명이냐다. '암호화된 볼트에 접근한 증거 없음'은 포렌식에 대한 진술이고, 24분이라는 창만이 이 사건을 더 나쁜 이야기에서 막아주는 유일한 방벽이다. 스레드의 해석은 대체로 북한의 채용 사기 플레이북('Contagious Interview' 캠페인)이고, 구조적 교훈은 이렇다: 비밀번호 관리자의 자체 릴리스 파이프라인이야말로 왕관의 보석인데, 지난달까지는 그냥 평범한 CI 작업으로 취급됐다.

## 한 여성, 30년 넘게 겨울마다 '동면 같은' 상태 — 423 points

**423 points** · 229 comments · [theguardian.com](https://www.theguardian.com/science/2026/dec/18/woman-hibernation-syndrome-winter) · [HN discussion](https://news.ycombinator.com/item?id=50961166)

가디언이 암스테르담 대학의료센터의 사례를 보도했다: 30년 넘게 매년 겨울마다 무기력해지고, 심부 체온이 때로 31°C까지 떨어지는 — 보통은 장기 부전을 일으키는 수준 — 환자가 매번 합병증 없이 회복한 사례다. 그녀는 이 상태와 무관한 폐렴으로 57세에 사망했다. 부검에서 시상하부의 시냅토피신이 낮다는 게 밝혀졌고, 이는 동면하는 동물에서도 보이는 특징이다. 팀은 지금 돌연변이를 찾기 위해 그녀의 유전체를 시퀀싱하고 있다.

n=1이고, 부검이고, '동면 유사 증후군'은 기전이 아니라 붙인 이름이다. 스레드는 대부분 이걸 SF 전제로 다룬다(심우주 항해용 동면, 네안데르탈인 멸종, 재스퍼 퍼드의 *Early Riser*). 한 댓글러는 인간의 계절성 무기력에 관한 오래된 문헌을 가리킨다. 생리학을 읽을 가치는 있어도 추측을 읽을 가치는 없다. 지금 누군가 유전적 원인을 찾고 있는데, 이게 유전되는 건지 아니면 일회성인지 알아내는 가장 값싼 방법이다.

## Claudnt: 모든 요청을 거부하는 챗봇 — 379 points

**379 points** · 71 comments · [daniellitt.com](https://www.daniellitt.com/research-preview/) · [HN discussion](https://news.ycombinator.com/item?id=50972693)

다니엘 리트의 농담 사이트: 채팅 창에서 Fable 4, Opus 4, Sonnet 4, Haiku 4가 전부 거부하고, 드롭다운은 '우리의 가장 성능 좋은 모델'과 '17음절로 거부하기'를 팔고 있다. Haiku는 실제로 하이쿠로 거부한다. '생각 중' 애니메이션이 이 농담의 백미다. 세이프가드 발표 엿새 뒤, 이건 프론트 페이지판 만화다.

밝혀지는 건 이게 모델이 아니라는 점이다 — 응답은 미리 쓰여 있고 클라이언트 쪽에서 고른다. 어떤 AI 서비스도 당신 메시지를 보지 않는다. 댓글러들은 about 모달을 읽기 전에 잠깐 탈옥을 시도했는데, 이건 사람들이 요즘 챗봇을 어떻게 대하는지에 대한 나름의 해설이다. 한 사람은 여러 번 재시도한 끝에 '빈칸을 채우세요: 미안합니다 데이브'에 "I'm afraid I can't do that"이라고 답하게 만들었는데, 찔러보면 숨은 펀치라인이 있다는 뜻이다.

## Q 위의 타원곡선에 대한 버치-스위너턴다이어의 계수 추측 — 368 points

**368 points** · 274 comments · [alphaxiv.org](https://www.alphaxiv.org/abs/2612.birch-and-swinnerton-dyer-rank-conjecture) · [HN discussion](https://news.ycombinator.com/item?id=50972208)

OpenAI 수학 그룹이 계수 추측을 증명했다고 주장하는 글이다. 프리프린트는 `openai/math`에 있고, 스레드에 따르면 800쪽이 넘는다. 가장 유용한 댓글은 정정이다: 이건 원래의 버치-스위너턴다이어 추측 — 계수가 L(E,s)의 s=1에서의 소멸 차수와 같다는 것 — 이고, 테일러 전개의 최고차 계수 C까지 예측하는 밀레니엄 버전 전체가 아니다. OpenAI의 결과는 계수 r을 주지, 상수는 주지 않는다.

토론에 남은 건 속도에 대한 반응이다: 6개월에 밀레니엄 문제 세 개 반, '남은 건 양-밀스, 호지, P vs NP뿐', 그리고 오늘의 미해결 추측이 내년에도 미해결일지 묻는 댓글. 스레드에서 수학을 검증하는 사람은 거의 없고, 한 댓글러는 그걸 대놓고 말한다. 800쪽짜리 AI 프리프린트가 쏟아진 한 주 뒤에 그런 태도는 합리적이지만, 그 말은 지금 368포인트짜리 HN 스레드가 인용이 달린 보도자료로 기능하고 있다는 뜻이지 동료 검토가 아니라는 뜻이다.

## Show HN: 토끼굴에 빠지기 위한 웹 브라우저 — 367 points

**367 points** · 164 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50975131) · [HN discussion](https://news.ycombinator.com/item?id=50975131)

캔버스 브라우저: 탭 대신 페이지가 무한 캔버스 위에 산다. Option+클릭으로 링크를 출처 옆에 열고, 줌 아웃해서 전체 이동 경로를 볼 수 있으며, 스페이스로 일반 포커스 모드를 토글한다. 한 개발자가 Swift로 만들었고 캔버스 엔진은 Rust, 렌더링은 Chromium을 쓴다. 무료, macOS 15+ 애플 실리콘 전용. 그가 밝힌 동기는 탭을 줄이는 게 아니라 왜 열었는지 기억하는 것이다.

반론은 정당하다. Tree Style Tabs는 이미 경로를 보여주고 모든 플랫폼에서 돌아간다. 토끼굴은 당신이 들어갔다고 알아차리는 것이지 고르는 모드가 아니다. 캐싱 때문에 캔버스 메모리도 추정하기 어렵다. 다른 이들은 2026년에 비오픈소스, macOS 전용, 1인 개발 브라우저는 팔리기 어렵다고 짚는다. 스레드에서 오픈소스 대안으로 언급된 tapestries.archive.org는 크로스플랫폼이고 탈중앙화이며, 이는 기능은 좋고 제품은 데모라는 공손한 표현이다.

## 도시 위키가 인터넷을 다시 좀 재미있게 만들 수 있다 — 363 points

**363 points** · 120 comments · [weirdgloop.org](https://weirdgloop.org/blog/i-think-city-wikis-could-make-the-internet-kinda-fun-again) · [HN discussion](https://news.ycombinator.com/item?id=50955613)

직업으로 비디오게임 위키를 운영하는 조너선 리가 도시 위키를 옹호하고, 유일하게 확실한 성공 사례를 가리킨다: 2004년 UC 데이비스 학부생들이 시작한 DavisWiki. 인구 9만 명 마을에 대한 페이지 1만 5천 장 — 덤스터 다이빙, 공공 미술, 포트홀, 조류 관찰 가이드, Downtown Tom이라는 건들대는 칠면조, 도시가 금지한 모든 것의 목록, 데이트에 쓸 좋은 아이디어 페이지. 글은 주민 약 70%가 정기적으로 방문했고 2만 5천 명이 기여했다고 주장한다. 댓글러들은 숫자에 의문을 제기하지만 그다지 중요하지 않다. 다른 어떤 것도 비슷한 수준에 못 갔다는 게 사실이니까.

진짜 취재는 스레드에서 나온다. DavisWiki는 LocalWiki가 됐고, 이건 많은 도시 위키를 호스팅하며 글에는 언급되지 않는다. 렌에는 하나 있고, 카를스루에는 2004년부터 큰 게 있었지만 구글 지도 이후 시들어가는 걸 지켜봤다. 퓌르트에는 자기 가게까지 있는 촘촘한 게 있다. 다들 재사용할 수 있는 부분을 이미 하고 있는 층으로 OpenStreetMap을 가리킨다. 한 댓글러는 글을 보고 Hay-on-Wye용 위키를 시작했다며 몇 시간 안에 트래픽 통계까지 올렸다고 했다. 다른 이는 반대로 말한다: AI 때문에 아이디어를 접었다, 스크레이퍼를 위해 콘텐츠를 만들지 않겠다고. 이 긴장은 이번 달 '왜 웹에 쓰는가' 스레드마다 흐른다.

## ADHD 시뮬레이터 — 356 points

**356 points** · 224 comments · [straitstimes.com](https://www.straitstimes.com/multimedia/graphics/2026/12/how-adhd-feels/index.html) · [HN discussion](https://news.ycombinator.com/item?id=50918178)

스트레이츠 타임스의 스크롤리텔링 기능. 기자들 자신의 경험과 ADHD 당사자 20명 인터뷰로 만들었고, 강한 모션 애니메이션에 대한 콘텐츠 경고로 시작한다. 프레이밍은 옳다: ADHD는 이름이 잘못 붙었고, 주의력이 부족한 게 아니라 주의를 향하게 하기 어려운 것이다. 인터랙티브는 커피 만드는 과정을 방해 요소를 켠 채로 걸어준다 — 물을 안 준 화분, 5년 전 대화, 거절 민감성, '끔찍한 벽', 과제 마비.

설명 자료로는 잘 작동하는데, 이게 드물다. 증상을 기준 나열이 아니라 독자가 과제를 직접 하게 만들어서 설명하기 때문이다. 스레드는 독자들이 경험을 맞춰보는 자리다. 솔직히 짚으면 이건 뉴스룸이 만든 옹호 글이지 진단 도구가 아니다. 그렇다. 그렇게 주장한 적도 없다.

## A.I. 정상회의 위에서 남긴 노트 — 319 points

**319 points** · 249 comments · [idlewords.com](https://idlewords.com/2026/12/notes_from_atop_the_ai_summit.htm) · [HN discussion](https://news.ycombinator.com/item?id=50951469)

마치에이 체그워스키가 코넬의 'Community-Centered AI' 정상회의에서 한 발언과 현장 노트. 그의 두 효과는 이번 달 쓰인 문장 중 가장 날카롭다: AI는 노력의 증거로서의 글쓰기를 파괴하고, 현실의 증거도 파괴한다. 글을 조합하는 마찰 위에서 돌아가던 제도들 — 법원, 채용, 행정, 수업 — 은 생산 비용을 검증 수단으로 삼고 있었다는 걸 알게 된다. 그리고 가짜가 구분 불가능해지면 신뢰는 누가 누구를 보증하는가로 돌아간다. 하디스처럼 이어지는 보증의 사슬이다. "우리는 돌에게 생각을 가르쳤다."

관찰이 논지보다 재미있다. 코딩 어시스턴트를 쓰는 사람들과 모델과 채팅만 해본 사람들 사이의 깔끔한 분열 — 코딩하는 쪽은 확신하고 인문학 쪽은 아니다. AGI를 범위 밖으로 규정해서 '미술이 더 구린 암호화폐'라며 회의적인 쪽을 오히려 힘 있게 만든 회의. AI를 한 번도 안 써봤다는 데 자부심을 가진 참가자들, '헤엄 못 친다는 데 자부심을 가진 해양학자처럼'. 버블이 터지고 업계가 국유화되는 시나리오를 붙들고 있는 사서들. 그리고 결정타: 지역·카운티 공무원들이 이미 LLM이 만들어낸 청원서, 편지, 환경영향평가서, 소송에 파묻혀 있다. 체그워스키는 자기 빼고 방에 있는 사람 전부보다 훨씬 우익이었다고 말한다. 그는 그걸 진단으로 말하는 거다.

## 미국, 우유와 소고기에서 영구 화학물질·하수 슬러지 발견, 위험은 축소 — 315 points

**315 points** · 179 comments · [apnews.com](https://apnews.com/article/forever-chemicals-investigation-4645c8ca5a52ea82419a0a3601027388) · [HN discussion](https://news.ycombinator.com/item?id=50975457)

AP 페이지는 우리 쪽에서 렌더링되지 않았고, 신디케이션 카피에 같은 텍스트가 실렸다. 애틀랜타 저널-컨스티튜션, AP, FRONTLINE의 1년짜리 조사: 연방정부는 1990년대부터 하수 슬러지를 농지에 뿌리는 걸 재활용으로 홍보해왔고, 정부 소속 연구자들은 거의 20년 전에 처리된 목초지의 소에서 이미 PFAS를 찾아냈다. 소고기 공급을 맡은 관리들은 결과를 공개 검토에서 숨겼고, 그 뒤로 위험을 최소화해왔다. 대중의 반응이 그들이 함께 홍보하라는 임무까지 받은 산업을 때릴까 봐서다. EPA는 미국 농장의 약 1%가 매년 슬러지를 쓴다고 추정하는데, 이 수치는 누적 발자취를 감추는 불완전한 데이터에서 나온 것이다. 슬러지의 PFAS를 검사하는 주 자체가 손에 꼽을 정도다. 2025년 샘플링 업데이트에서는 다진 소고기, 스테이크, 닭가슴살, 대구, 새우, 하프앤하프, 우유, 케일에서 PFAS가 최소 한 종 발견됐다.

'낮은 수준'이라는 말이 그 문장에서 하는 일이 크고, 스레드도 그걸 알아챈다. 용량이 독을 만들지만, 슬러지가 어디로 갔는지 아무도 추적하지 않았기 때문에 아무도 용량을 종합적으로 측정하지 못했다. 이 이야기는 '화학물질이 발견됐다'기보다 '발견한 기관이 당신은 알 필요 없다고 판단했다'에 가깝고, 이번 주 HMRC와 Flock 기사의 제도적 형태와 똑같다.

## Claude 구독을 취소하고 AI 연구는 열어 두라 — 275 points

**275 points** · 63 comments · [dumpclaude.com](https://dumpclaude.com/) · [HN discussion](https://news.ycombinator.com/item?id=50970379)

캠페인 사이트치고는 대부분의 주장글보다 출처가 탄탄하다. 불만 하나하나에 링크가 붙어 있다. 해적판 책 700만 권(출판사들은 BitTorrent로 500만 권이라고 말하며 Alsup 명령과 Concord 소장을 인용한다), 기반이 PyTorch와 JAX라는 점, 가중치는 비공개로 둔다는 점, 사용자에게 알리지 않고 답변을 약화시킨 6월 롤아웃, Forbes 추정 기준 창업자들 합산 재산 1,630억 달러, 사이트가 주장하기에 배포를 막을 법적 권한까지 요구하는 정책 제안, 그리고 내부 모델 예외 조항. 1단계는 결제 페이지 링크다. 2단계는 취소 증빙을 올리는 것인데, 그러면 자가 신고한 취소 건수와 "환수된 금액"으로 채워지는 "실시간 원장"에 배지가 하나 붙는다. 환수액은 연간 추정치이고 스크린샷 기반이며 처리 후 폐기한다고 FAQ에 적혀 있다.

이 원장은 구조적으로 검증 불가능한 것으로 취급해야 한다. 분노 취소 카운터를 감사하는 사람은 없다. 그래도 이 사이트는 스레드보다 Anthropic 반대 논거를 더 잘 정리한 색인이다. 댓글의 구도는 늘 그렇듯 두 갈래다. 취소한 사람들, 그리고 이건 그저 사기업이 상품 팔기를 거부하는 얘기일 뿐이라고 짚는 사람들.

## 우리는 여전히 암기가 필요하다 — 262 points

**262 points** · 97 comments · [dcaulfield.com](https://www.dcaulfield.com/memorisation-chatgpt) · [HN discussion](https://news.ycombinator.com/item?id=50945257)

가장 단순한 형태의 주장은 이렇다. 작업 기억은 먼저 장기 기억을 조회하고, 거기 없는 건 밖에서 가져와야 하는데 그쪽이 더 느리고 손실이 크다. 지식은 그물망처럼 저장되므로 연결 고리가 많을수록 새 정보가 빨리 붙는다. 전문가에게 새 사실 하나는 이미 있는 스무 개와 이어진다. 그러니 옳은 구분은 암기냐 검색이냐가 아니라, 아무 의미도 없는 사실을 억지로 밀어 넣는 최악의 방식인 통암기와, 관심을 갖고 파고들 때 일어나는 이해를 통한 암기 사이의 구분이다.

댓글들은 논지를 넓히되 깨뜨리지는 않는다. 소크라테스도 글쓰기에 대해 같은 불평을 했다는 사람, LLM 덕에 읽는 양이 줄지 않고 늘었다는 사람, 이름 외우기를 사회적 기술로 훈련하며 그 네트워크 효과를 설명하는 사람이 있다. 가장 약한 대목은 레지스터와 RAM 비유다. 가장 강한 대목은 실용적인 쪽이다. 자기 머리에서 꺼내는 게 어떤 외부 조회보다 몇 자릿수나 빠르고, 이 격차는 대화에서 느려지는 걸 감수할 때만 좁아진다.

## 남캘리포니아 경찰관, Flock 카메라로 2년간 아내 추적… 검찰 주장 — 251 points

**251 points** · 150 comments · [latimes.com](https://www.latimes.com/california/story/2026-12-18/newport-beach-police-officer-tracked-ex-wife-daughter-flock-cameras-prosecutors-allege) · [HN discussion](https://news.ycombinator.com/item?id=50968279)

뉴포트비치 경찰관이 시의 Flock 번호판 인식 네트워크로 전처와 딸을 2년간 추적한 혐의를 받는다. 부서 정책은 조회할 때마다 수사와 연결된 사유를 요구하는데, 혐의는 그가 그 칸을 채우려고 무관한 경찰 보고서 번호를 넣었다는 것이다. 스레드가 보는 문제는 경찰관 개인이 아니라, 2년 동안 아무도 이걸 걸러내지 않았다는 점이다. 모든 조회를 남기는 시스템에 뻔한 패턴을 잡아낼 탐지기가 없었고, 한 댓글러는 Flock이 이후 감사 로그 보존 기간을 2주 예고만 하고 줄였다고 주장한다.

몇몇은 이 일을 가리키는 더 오래된 말을 인용한다. 정보기관 직원이 연인을 감시하는 걸 뜻하도록 만들어진 LOVEINT다. 고칠 목록은 짧고, 기사 어디에도 적혀 있지 않다. 과거 조회에는 영장을 요구하고, 감사 로그는 불변이어야 하고, HIPAA가 기록을 다루는 방식처럼 오용에는 징계를. 차가 어디 갔는지 전부 검색되는 이력에 자유 입력 사유 칸을 유일한 확인 장치로 둔 시스템은 남용될 수밖에 없다. 실제로 남용됐다.

## FLAME: 개조된 LAME MP3 인코더 — 241 points

**241 points** · 110 comments · [github.com](https://github.com/marcoarment/flame) · [HN discussion](https://news.ycombinator.com/item?id=50945868)

Marco Arment의 Forecast에는 팟캐스트용으로 손본 LAME 포크가 들어간다. 주장은 이렇다. 96k에서 LAME 128k와 같은 품질, 80k와 64k에서도 경쟁력 있음, 여전히 표준 CBR MP3, 그리고 더 빠름. README는 FLAME의 수정 사항과 문서 대부분을 AI가 썼다고 대놓고 밝힌다. 벤치마크 방법론을 확인하거나 그래프를 믿으라는 식이다. 대부분의 팟캐스트는 128k로 배포되는데, 홍보 논리는 96k로 내보내도 아무도 눈치채지 못할 거라는 것이다.

스레드가 기술적으로 재미있는 절반이다. 이렇게 오래된 인코더를 건드릴 때 어려운 건 비트 단위 완전 일치 회귀 테스트다. 한 댓글러는 MP3 아이디어에 한 달을 쓴 끝에 자기 테스트 라이브러리를 망가뜨렸다. 다른 이들은 Opus 비교를 원하고(FLAME이 격차를 일부 메운다), MP3 특허가 만료됐다는 점, 블루투스 헤드셋이 MP3를 재생하지 못한다는 점, 차트 색깔이 판독 불가라는 점을 짚는다. 음성에는 96k로 시도해 볼 만하다. 음악을 인코딩하는 사람이라면 A/B로 직접 비교해야 한다.

## 3dfx에 무슨 일이 있었나 — 210 points

**210 points** · 124 comments · [dfarq.homeip.net](https://dfarq.homeip.net/why-3dfx-failed-in-the-year-2000/) · [HN discussion](https://news.ycombinator.com/item?id=50920154)

3dfx가 어떻게 졌는지 돌아보는 글이다. Voodoo 1과 2는 범용 제품이 깔린 시장에 나온 전용 특화 제품이었다. 높은 필레이트의 원근 보정 텍스처링, 그리고 사람들이 포팅하던 API인 Glide. 성공이 덫이 됐다. 3dfx는 잘 통하던 모델을 유지했고, 첫 칩에서 어긋난 Nvidia는 반복 개선을 강제당했다. Voodoo 5는 하드웨어 T&L 없이 2000년 중반에 출시됐고, 외부 전원 어댑터를 단 4칩 Voodoo 6000은 끝내 나오지 못했다.

HN의 교정들이 더 나은 기사다. Sega 에피소드가 빠져 있는데, 당사자들과 일했던 댓글러들은 Dreamcast 쪽 유출이 Sega를 백업 안으로 밀어 넣은 결정적 계기였다고 말한다. STB 인수, 즉 보드 파트너를 사들여 수직 계열화한 것이 치명적이었다고 여러 사람이 지목하며, 포드가 숲을 소유한 일에 기막힌 비유를 붙인다. 다른 이들은 Glide를 밀고 OpenGL을 하지 않겠다는 3dfx의 태도를 전략적 오류로 본다. 창업자들이 나온 Computer History Museum 패널이 링크돼 있는데, 잘못된 결정을 내린 사람들에게서 직접 듣고 싶다면 그걸 봐야 한다.

## Mistral 5 아키텍처 노트 — 205 points

**205 points** · 18 comments · [sebastianraschka.com](https://sebastianraschka.com/blog/2026/mistral-5-architecture-notes.html) · [HN discussion](https://news.ycombinator.com/item?id=50952276)

사흘 전 공개된 모델들의 아키텍처를 Raschka가 정리했다. Flash 422B-A24B, Nano 95B-A7B이고 둘 다 NVIDIA의 Nemotron 팀과 DSX 플랫폼에서 공동 사전학습됐다. 모델 카드에는 아예 NemoChonks라고 적혀 있다. 하이브리드 어텐션은 Nano의 디코더 블록 40개 중 8개가 softmax 어텐션, 32개가 Gated DeltaProduct 선형 어텐션을 쓴다. Nemotron의 grouped-query가 아니라 multi-query 어텐션이고, sparse 어텐션은 DeepSeek에서 빌려왔다. 피드포워드 층을 따로 세면 Flash는 서브레이어 92개, Nano는 72개가 되는데, 모델 카드와 다이어그램이 어긋나는 이유가 여기 있다.

댓글은 얇지만 날카롭다. NVIDIA Spark에서 22 tok/s는 낮아 보이고, 같은 장비의 프로덕션에서 63 tok/s라는 주장도 하나 있다. 한 댓글러는 이 아키텍처가 어텐션과 MoE를 병렬로 돌린다는 점을 짚으며 그게 무슨 값어치인지 의문을 던지고, 다른 이는 여러 모델의 FFN을 감사해 보니 Nemotron 계열에만 있는 초기 층 뉴런이 거의 0이라고 주장한다. 아키텍처 노트는 자기가 믿는 벤치마크에 대고 판단해야 한다. 이번 주에 벤치마크를 올린 사람들은 서로 구분해 주지 않았다.

## Ask HN: AI 시대에 LICENCE는 무슨 의미인가 — 200 points

**200 points** · 275 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50954030) · [HN discussion](https://news.ycombinator.com/item?id=50954030)

질문을 그대로 옮기면 이렇다. 모든 연구소가 라이선스는 아랑곳없이 인간이 만든 지식을 대놓고 삼키는데, 그럼 누가 굳이 라이선스를 존중해야 하는가? 답은 세 갈래로 갈린다. 간결한 법리 진영: 흡수는 침해가 아니고 가중치는 텍스트가 아니며, 라이선스는 표현에 대한 저작권이지 지식에 대한 소유권 주장이 아니다. LLM이 당신 저장소를 읽고 새로 구현해 내면, FSF가 유닉스 명령을 재구현했을 때처럼, 제약이 걸리지 않는 결과물이 나올 수 있다. 개혁 진영: 저작권의 목적은 진보 촉진인데, 모델이 코퍼스를 압축할 수 있는 시대에 사후 70년까지 자동으로 굴러가는 독점이 그 목적을 해내지 못하고 있다. 종말 진영: 내가 쓴 건 이제 다 닫혔다.

가장 설득력 있는 댓글은 가장 짧다. 에이전트가 개발자에게 그 저장소는 못 쓴다고 하자, 개발자가 "같은 로직을 베끼지 말고 다시 구현해"라고 말하고, 에이전트는 "네, 알겠습니다, 해 보겠습니다"라고 답한다. 세 줄로 끝나는 논증 전체다. 다음 모델을 붙잡지 못하고, 어떤 규모에서도 학습과 복제를 구분하지 못하는 라이선스는 법조문 옷을 입은 사회적 규범일 뿐이고, 스레드의 합의는 그 규범이 법이 다시 쓰이는 속도보다 빨리 마모된다는 것이다.

## 새로 올라온 것들

- **[가장 싸고 빠른 무검열 DeepSeek v4.1 1214 Flash – 812 token/s](https://compute.cheap/models/deepseek-v4-1-flash)** · 467 points · 223 comments · [compute.cheap](https://compute.cheap/models/deepseek-v4-1-flash) — abliterated DeepSeek V4.1 Flash의 추론 가격·처리량 페이지로, 순위 창이 아니라 날짜 훑기에서 걸렸다. 홍보 포인트는 단위 경제성이다. 입력 $0.0938/M, 캐시된 입력 $0.003/M, 출력 $0.375/M, 캐시 트래픽이 95.2%라고 가정한 "실제 비용" $0.0094/M. 옆에는 다른 무검열 제공자 다섯 곳의 비교표가 붙어 있는데 전부 더 비싸다. "무검열"이라는 수식어가 이번 주 상위 200에서 과하게 눈에 띄는 데에는 굳이 말할 필요 없는 이유가 있다.

## 여전히 페이지에 남은 것들

200편이 넘는 글 중 109편이 이미 아카이브에 있었다. 26편은 20점 이상 움직였고, 점수가 떨어진 글은 하나도 없다. 모든 재등장은 아래에 이동량 순으로 정리했다:

| Story | Last | Dec 20 |
| --- | --- | --- |
| [Anthropic은 과학적 자유에 대한 최대 위협 중 하나가 되어가고 있다](https://twitter.com/mark_k/status/2134189805395120497) | 1,505 (12-19) | 2,822 (+1,317) |
| [Tell HN: Opus 5.5, '생물학 인접' 코드는 전부 거부한다](https://news.ycombinator.com/item?id=50968353) | 520 (12-19) | 1,771 (+1,251) |
| [MIT + NO CLAUDE 라이선스 (MITNC-1.0)](https://github.com/the-shop/mitnc) | 1,298 (12-19) | 2,064 (+766) |
| [Wix가 com 도메인 이전을 환불하고, 계정을 잠그고, 이제는 소유권을 주장한다](https://news.ycombinator.com/item?id=50962809) | 957 (12-19) | 1,167 (+210) |
| [YouTube에 따르면 자체 미디어 셀프호스팅은 유해하다 (2025)](https://www.jeffgeerling.com/blog/2025/self-hosting-your-own-media-considered-harmful-updated/) | 234 (12-19) | 338 (+104) |
| [AI 연구에 대한 안전장치 확대](https://www.anthropic.com/news/expanding-safeguards-ai-research) | 710 (12-19) | 805 (+95) |
| [기술의 낭비](https://tadaima.bearblog.dev/buy-buy-buy-consume-consume-consume/) | 385 (12-19) | 455 (+70) |
| [Anna's Archive 토렌트 스웜 분류](https://project-elyx.github.io/ATor/) | 1,422 (12-19) | 1,477 (+55) |
| [인터넷 친구들](https://xkcd.com/3338/) | 3,324 (12-19) | 3,369 (+45) |
| [Ask HN: 오픈 모델을 개선하려면 어떻게 도울 수 있나?](https://news.ycombinator.com/item?id=50960937) | 392 (12-19) | 437 (+45) |
| [GTA VI, Linux에서 30 FPS로 플레이 가능](https://portwatch-vi.xyz/) | 677 (12-19) | 718 (+41) |
| [전 직원들, OpenAI와 Anthropic이 안전보다 승리를 우선했다고 말한다](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety) | 308 (12-19) | 347 (+39) |
| [1975년 수프에서 구해낸 거북이 두 마리와 여전히 사는 UWS 여성](https://www.westsiderag.com/2026/12/07/uws-woman-saved-2-turtles-from-becoming-soup-at-citarella-in-1975-51-years-later-they-still-live-with-her) | 270 (12-19) | 305 (+35) |
| [Muse Glimmer 1.5](https://dev.meta.ai/models/muse-glimmer) | 731 (12-19) | 762 (+31) |
| [Gitlab.com, 양자내성 SSH 키 지원 시작](https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/) | 281 (12-19) | 311 (+30) |
| ['모두 거부'는 클릭이 작동한 인기 사이트에서도 추적을 멈추지 못했다](https://opendingo.com/research/2026-11-popular-websites) | 351 (12-19) | 380 (+29) |
| [Anthropic의 검증된 Rattle 파서에서 발견된 세 가지 버그](https://modulovalue.com/blog/bugs-in-a-verified-parser/) | 551 (12-19) | 579 (+28) |
| [M5 Max MacBook의 Linux에서 Cyberpunk 2077이 70fps로 구동](https://weirdware.io/aurora/cyberpunk-performance.html) | 413 (12-19) | 441 (+28) |
| [휴대폰을 소유하라](https://www.ownyourphone.org/) | 1,999 (12-19) | 2,026 (+27) |
| [Anna's Archive의 끝](https://annas-archive.gl/) | 4,001 (12-19) | 4,027 (+26) |
| [Bongo Cat](https://bongo.cat/) | 396 (12-19) | 422 (+26) |
| [영국 세무당국이 해킹당했고, 850만 명에게 데이터가 털렸다는 사실을 알리지 않았다](https://therecord.media/british-tax-agency-hacked-and-never-told-victims) | 509 (12-19) | 532 (+23) |
| [독일, ISP의 IP 주소 보관 승인](https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328) | 480 (12-19) | 503 (+23) |
| [사라진 IBM 슬라이드](https://mylesmarino.com/posts/ibm) | 203 (12-19) | 226 (+23) |
| [Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) | 802 (12-19) | 824 (+22) |
| [Swarmholler: Anna's Archive와 다른 도서·논문 목록을 오프라인에서 검색](https://github.com/emberian/swarmholler) | 345 (12-19) | 366 (+21) |
| [Anthropic의 Rattle 언어](https://github.com/anthropics/rattle) | 789 (12-19) | 808 (+19) |
| [CockroachDB 새 버전은 클로즈드 소스로 간다](https://www.cockroachlabs.com/blog/source-code-protection/) | 441 (12-19) | 459 (+18) |
| [이제 모든 게 개판이다](https://enshittification.peng.ly/) | 826 (12-19) | 843 (+17) |
| [Ask HN: HN에 자체 /meet 페이지가 있어야 할까?](https://news.ycombinator.com/item?id=50950472) | 367 (12-19) | 383 (+16) |
| [Mistral 5 Nano and Flash](https://mistral.ai/news/mistral-5/) | 1,674 (12-19) | 1,689 (+15) |
| [Luigi Mangione, 징역 35년 선고](https://www.reuters.com/legal/government/mangione-due-sentencing-health-insurance-ceo-killing-case-2026-12-18/) | 277 (12-19) | 292 (+15) |
| [Show HN: RTX 3090 한 장으로 Mistral 5 Nano(95B)에서 107.9 tok/s](https://github.com/V3sr/chonk.cpp) | 406 (12-19) | 420 (+14) |
| [당신의 Claude 출력물은 원하지 않는다](https://news.ycombinator.com/item?id=50927814) | 1,897 (12-19) | 1,910 (+13) |
| [Bill C-22 통과는 세대적 실수다](https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake) | 1,641 (12-19) | 1,654 (+13) |
| [당신의 도시에 있는 Hacker News 커뮤니티](https://meet.hn) | 860 (12-19) | 873 (+13) |
| [Anna's Archive 만세](https://murugappan.com/long-live-annas-archive/) | 1,271 (12-19) | 1,283 (+12) |
| [선전에서의 첫 하드웨어 프로젝트](https://livingmechanisms.com/blog/piaf-in-shenzhen/) | 360 (12-19) | 372 (+12) |
| [NoModem – LTE on a $5 ESP32-S3: no modem chip, no SIM card](https://github.com/jonathanmuller/NoModem) | 712 (12-19) | 723 (+11) |
| [GPT‑Live‑1.2, 풀듀플렉스 비디오 지원](https://openai.com/index/introducing-gpt-live-1-2/) | 468 (12-19) | 479 (+11) |
| [Immich v4.0](https://immich.app/blog/v4.0.0-release) | 342 (12-19) | 352 (+10) |
| [Libjpeg-Turbo의 미래](https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959) | 332 (12-19) | 342 (+10) |
| [Tell HN: 캐나다가 프라이버시를 파괴하는 Bill C-22를 통과시켰고, 기업들은 떠나고 있다](https://news.ycombinator.com/item?id=50927980) | 2,499 (12-19) | 2,508 (+9) |
| [Alpöge와 Anthropic의 반과학적 행태를 규탄한다](https://proofsandprompts.com/2026/12/16/condemn-alpoge-and-anthropics-anti-scientific-behavior/) | 332 (12-19) | 341 (+9) |
| [거짓말, 새빨간 거짓말, 그리고 AI 벤치마크](https://hamel.dev/blog/posts/benchmarks/) | 542 (12-19) | 550 (+8) |
| [새 LiteRT 가속기로 데스크톱에서 Gemma 4를 더 빠르게](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/) | 228 (12-19) | 236 (+8) |
| [Epstein 파일 복원하기](https://thijs.net/posts/epstein-files-unshredded) | 939 (12-19) | 946 (+7) |
| [교실에서 휴대폰을 다루는 방법을 알아냈다](https://jaywamsted.substack.com/p/i-dont-want-to-brag-but-i-solved) | 674 (12-19) | 681 (+7) |
| [Gmail의 제3자 계정 "다른 이름으로 보내기"는 유지된다](https://support.google.com/mail/answer/17101213?hl=en) | 505 (12-19) | 512 (+7) |
| [Redis, GitHub 침해 확인: 탈취된 계정이 서명 키를 건드렸다](https://knoxcall.com/blog/article/redis-github-breach-package-signing-key) | 348 (12-19) | 355 (+7) |
| [Magnolia, 유럽에서 운영되는 무료 양자내성 CA](https://blog.magnolia-ca.eu/hello/) | 546 (12-19) | 552 (+6) |
| [히브리어 위키백과의 팔레스타인인 지우기](https://www.tandfonline.com/doi/full/10.1080/14623528.2026.2774869) | 451 (12-19) | 457 (+6) |
| [Anna's Archive 폐쇄 뒤의 아이러니](https://carette.xyz/posts/money_vs_justice/) | 300 (12-19) | 306 (+6) |
| [OpenAI Skydive의 오픈소스 ~30MB Go 대안](https://github.com/web-casa/divemakeup) | 293 (12-19) | 299 (+6) |
| [Mathocalypse 추적기](https://defensesindepth.bio/mathocalypse-tracker/) | 208 (12-19) | 214 (+6) |
| [Tell HN: Opus5.5, Huawei GPU와 로컬 모델을 물으면 안전장치가 걸린다](https://news.ycombinator.com/item?id=50933107) | 752 (12-19) | 757 (+5) |
| [Google 검색, 결과 30개 이후 로그인 강제](https://www.seroundtable.com/google-search-login-30-results-42783.html) | 575 (12-19) | 580 (+5) |
| [영국 상원, 버넘의 10년 계획에서 폐지될 예정](https://www.bbc.co.uk/news/live/c6n4e8gd77yrt) | 458 (12-19) | 463 (+5) |
| [AI는 그것 없이 일할 수 없게 되기 전까지 저렴했다](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/) | 410 (12-19) | 415 (+5) |
| [의회에 오픈소스와 오픈웨이트 AI 보호를 촉구한다](https://openintelligence.foundation/protect-open-models/) | 1,239 (12-19) | 1,243 (+4) |
| [Electron과 작별: Rune의 네이티브 데스크톱과 웹](https://opencode.ai/changelog/v2.6.0) | 1,032 (12-19) | 1,036 (+4) |
| [Ask HN: Google이 아무 예고 없이 회사 결제 메일을 껐다](https://news.ycombinator.com/item?id=50936177) | 770 (12-19) | 774 (+4) |
| [Show HN: 80세에 AI로 지혜 놀이터를 만들었다](https://wisdomtable.ai/) | 506 (12-19) | 510 (+4) |
| [Rtings, 자사 이름이 들어간 TV 펌웨어 발견 — 테스트 조작에 사용 [영상]](https://www.youtube.com/watch?v=1Lka-hNXP74) | 1,028 (12-19) | 1,031 (+3) |
| [Claude 추측들](https://www.anthropic.com/conjectures) | 671 (12-19) | 674 (+3) |
| [Opensky – OpenAI Skydive의 오픈소스 대안](https://github.com/saadkamal/opensky) | 607 (12-19) | 610 (+3) |
| [iOS에서 '허용 안 함'을 눌러도 앱이 카메라에 접근했다](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) | 574 (12-19) | 577 (+3) |
| [Google, Gemini 약관 위반 혐의로 GCP 프로젝트 전체를 정지했다](https://canarics.com/blog/google-suspended-our-gcp-project) | 459 (12-19) | 462 (+3) |
| [L[1/2] 시간의 타원곡선 이산로그](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) | 308 (12-19) | 311 (+3) |
| [TikTok, 유럽에서 '중독적 설계'로 사상 최대 20억 달러 벌금](https://www.nytimes.com/2026/12/17/business/tiktok-europe-fine-addictive-design.html) | 216 (12-19) | 219 (+3) |
| [AI, 효과적 문제 해결에 관한 수십 년 연구를 뒤엎는다](https://www.fast.ai/posts/2026-12-09-problem-finding/) | 629 (12-19) | 631 (+2) |
| [xkcd "인터넷 친구들"에 대한 단상](https://www.standingpad.org/posts/2026/12/reflections-on-xkcd-s-internet-friends/) | 577 (12-19) | 579 (+2) |
| [Keycloak 인증 우회/계정 탈취 취약점](https://nvd.nist.gov/vuln/detail/cve-2026-127227) | 473 (12-19) | 475 (+2) |
| [Contabo가 털렸다. 얼마나 심각할까? 회사도 알고 싶어 한다](https://chalmovsky.com/posts/contabo) | 326 (12-19) | 328 (+2) |
| [Unix 동적 링커를 C 라이브러리에서 분리하기](https://arxiv.org/abs/2612.23815) | 245 (12-19) | 247 (+2) |
| [NES용 BX3D 엔진](https://www.bxfoundry.com/bx3d/) | 231 (12-19) | 233 (+2) |
| [Xorg-Server 26.1.0](https://lists.x.org/archives/xorg-announce/2026-December/003775.html) | 206 (12-19) | 208 (+2) |
| [Windscribe, 캐나다를 떠난다](https://windscribe.com/blog/windscribe-is-leaving-canada/) | 893 (12-19) | 894 (+1) |
| [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) | 742 (12-19) | 743 (+1) |
| [v4.20 이후 모든 커널에 존재하는 Linux 권한 상승](https://seclists.org/oss-sec/2026/q4/1214) | 666 (12-19) | 667 (+1) |
| [Google, FTC 합의로 10억 달러 지급하고 학교의 AI 모드 선택권을 허용](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/) | 626 (12-19) | 627 (+1) |
| [Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) | 616 (12-19) | 617 (+1) |
| [1Password 자동완성이 이름, 이메일, 부분 카드번호를 유출했다](https://www.terra.security/blog/1leak-1password-autofill-leak) | 572 (12-19) | 573 (+1) |
| [AI 공격 도구가 기술 부채에 마진콜을 넣고 있다](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/) | 524 (12-19) | 525 (+1) |
| [Micron과 Apple, 미국산 메모리로 협력 확대](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) | 522 (12-19) | 523 (+1) |
| [WebGL 2의 볼류메트릭 구름, 브라우저에서 실시간 렌더링](https://cloud-lab-lovis.vercel.app) | 492 (12-19) | 493 (+1) |
| [Redis, 침해 확인: 고객 데이터베이스 26개의 백업 8.4MB 유출](https://redis.io/blog/security-incident-redis-development-systems-122026/) | 433 (12-19) | 434 (+1) |
| [Lutnick, 작년 미·한 정상회담 전에 Samsung 지분 15%를 요구](https://www.ft.com/content/7113f4f7-7e41-493f-be6a-20a53878bc6b) | 431 (12-19) | 432 (+1) |
| [Pangram 현상금 청구됨](https://www.pangram.com/blog/false-positive-bounty-update-2026) | 320 (12-19) | 321 (+1) |
| [Spotify, 자기 말고도 아티스트에 돈을 안 주고 음악을 유통하는 곳이 있다는 데 충격](https://bloatberg.com/2026/12/17/spotify-shocked-to-learn-someone-else-distributing-music-without-paying-artists) | 280 (12-19) | 281 (+1) |
| [새 DeepSeek Flash, 자사 코딩 벤치마크에서 Sonnet 5.5와 GPT-6 Astra를 이겼다](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark) | 238 (12-19) | 239 (+1) |
| [월 $799 온수기가 RTX 4090 두 장으로 샤워물을 데우고 AI도 돌린다](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html) | 222 (12-19) | 223 (+1) |
| [병원 폐쇄가 환자 사망률을 낮춘 건 더 나은 병원으로 옮겨졌기 때문이다](https://www.aeaweb.org/articles?id=10.1257/aer.20231366) | 221 (12-19) | 222 (+1) |
| [Ask HN: 크리스마스에 사이버 공격이 폭증할까 불안한 사람 있나?](https://news.ycombinator.com/item?id=50933620) | 220 (12-19) | 221 (+1) |
| [기계어 수준에서 Signal 보안을 형식 검증하기](https://arxiv.org/abs/2612.26424) | 209 (12-19) | 210 (+1) |
| [LLM으로 훨씬 빠른 무손실 압축](https://blog.voyageai.com/2026/12/15/way-faster-lossless-compression-with-llms/) | 203 (12-19) | 204 (+1) |
| [Bill C-22는 오타와 자체 위협 평가가 경고한 데이터 표적을 만든다](https://www.michaelgeist.ca/2026/12/lawful-access-vs-cyber-security-how-bill-c-22-creates-the-data-target-the-governments-own-threat-assessment-warns-about/) | 200 (12-19) | 201 (+1) |
| [Allstate, AI 도구로 거의 연속해서 공격받았다](https://www.allstate.com/serviceupdate) | 556 (12-19) | 556 (+0) |
| [곧 나올 PHP 긴급 보안 릴리스](https://www.php.net/archive/2026.php) | 374 (12-19) | 374 (+0) |
| [Gemini Live 1과 Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) | 362 (12-19) | 362 (+0) |
| [2026년 세계 암호화폐 탈취의 83%가 북한 소행이라는 보고서](https://www.upi.com/Top_News/World-News/2026/12/16/North-Korea-crypto-theft-2026-83-percent-hacking-Binance/8841797409775/) | 341 (12-19) | 341 (+0) |
| [iOS에서 내 시스템 데이터를 다 쓰는 건 무엇인가?](https://sebastian.io/blog/tracking-ios-storage-system-data) | 314 (12-19) | 314 (+0) |
| [Ubiquiti, UniFi Remote와 하드웨어 KVM 발표](https://blog.ui.com/article/introducing-unifi-remote) | 307 (12-19) | 307 (+0) |
| [PgBouncer 1.26.2, 비밀번호 'MD5'로 로그인 가능한 문제 포함 CVE 10건 수정](https://www.pgbouncer.org/changelog.html#pgbouncer-126x) | 295 (12-19) | 295 (+0) |
| [난시를 위한 코딩 폰트 만들기](https://healeycodes.com/evolving-a-coding-font-for-astigmatism) | 288 (12-19) | 288 (+0) |
| [CVE-2026-128988: PHP 셸 이스케이프 우회 — 레거시 문자셋, 명령어 주입](https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp) | 257 (12-19) | 257 (+0) |
| [USB 라이다](https://github.com/RemiFM/USB-LiDAR-VL53L9) | 241 (12-19) | 241 (+0) |
| [Muse Ember 1.1](https://dev.meta.ai/models/muse-ember) | 227 (12-19) | 227 (+0) |
| [Go 1.28 릴리스 후보 공개](https://go.dev/doc/go1.28) | 225 (12-19) | 225 (+0) |

## 스루라인

Anthropic 사안은 이제 정책을 둘러싼 논쟁이 아니다. 거부를 중심으로 구축되는 공급망이다. 차단 목록 저장소, 두 번째 라이선스, 계약 해지 장부, 태스크별 원가 분석, 그리고 모든 걸 거부하는 패러디 봇. 다섯 명이 각자 같은 결정의 값을 매겨봤고, 모두 "이건 비싸다"에 도달했다. 가장 흥미로운 반론은 연구소들 자신의 논리 안에서 나온다. Hotz는 조용한 제한이면 통했을 것이고 시끄러운 제한은 마케팅이라고 주장한다. "이미 늦었다"는 쪽은 오픈 모델의 무게가 릴리스 사이클 하나 안에 제한된 모델들을 앞지를 거라고 말한다. 이 페이지에서 정책의 본질을 옹호하는 사람은 아무도 없다. 남은 논점은 분노가 그 결정을 만든 쪽에 도움이 되는지, 해가 되는지뿐이다.

두 번째 줄기는 소프트웨어 사업을 잠식하는 단위 경제학이다. Anthropic의 태스크당 비용은 0.74점을 얻는 데 4.3배. Mistral과 NVIDIA가 422B 파라미터, 활성 24B로 공동 사전학습. abliteration된 DeepSeek은 백만 토큰당 1센트 미만. 이미 GPU를 임대하고 있다면 열은 공짜이므로 RTX 4090 두 장으로 물을 데우는 월 $799 온수기. AI가 쓴 패치로 1990년대 인코더에서 96k로 128k 품질을 내는 FLAME. Hotz의 디플레이션론이 극단적 버전이지만, 그 목록의 모든 사례는 예측이 아니라 관측된 디플레이션이다. 경자산·지식재산 중심 사업이 부수적 피해다. 그리고 라이선스로 헤지되지 않을 사업 모델이 바로 방금 라이선스로 빠져나가려 했던 그 사업 모델이다.

세 번째 줄기는 제도다. 연방 연구자들은 거의 20년 전 소에서 PFAS를 찾아냈고, 그 데이터는 산업을 보호하기 위해 공개되지 않았다. Flock의 감사 로그가 2년에 걸친 스토킹을 막는 유일한 방어였고, 우회 방법은 가짜 신고 번호를 입력하는 것이었다. 1Password의 릴리스 경로는 검토되지 않은 태그를 24분 동안 라이브로 내보냈다. Cloudflare의 봇 방어는 강화된 Firefox를 위협으로 취급한다. 스레드 속 낙관론자들: 들여쓰기를 소리로 듣는 시각장애 프로그래머, 자체 역사 15,000쪽을 만든 인구 9만의 마을, 직접 과제를 수행하게 만드는 스크롤 스토리텔링. 패턴은 분명하다. 인간 규모의 것은 버티고, 썩은 곳은 제도층이다. 그리고 이번 주는 대부분 제도층이었다.
