---
title: "Hacker News 프론트 페이지 라운드업 — 2026년 12월 10일"
pubDate: 2026-12-10
description: "자기 장부를 직접 맞춰본 메인테이너 한 명이 GitHub이 일회성 후원금의 6%만 지급해왔다는 걸 발견했고, 나머지 페이지는 하루 종일 누가 열쇠를 쥘 수 있는지를 두고 싸웠다."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "ko"
---

랭크된 ID 500개 중 165개가 13:00 PST 기준 200점을 넘겼다. 그중 124개는 지난 네 번의 라운드업에 나온 것들이다. 41개는 URL 기준으로 신규인데, 그중 둘은 지난 네 편이 이미 다룬 후속 기사다 — Soghoian의 글은 스치듯 언급됐고, LibreOffice 수치는 두 번째로 제출된 것 — 그래서 진짜 신규는 39개다.

페이지 상단은 거의 안 움직였다. NSA 권고문은 닷새째 2,783점, Amazon Ergo는 1,839점. 그런데 두 번째 자리는 새로 들어왔다. 1,000달러 후원에 60달러만 나간 GitHub 이야기를 쓴 메인테이너의 블로그 글이 하루 만에 2,697점, 댓글 732개를 찍었다. 그 아래에서 움직인 건 제품이 아니라 논쟁이었다 — Theta 400 → 595, AI 임원들 Ask HN 682 → 836, 솔리테어 426 → 548.

오늘 세 개의 이야기는 모두 같은 모양이다. 누군가가, 뒤늦게, 자기가 믿던 시스템이 다른 짓을 하고 있었다는 걸 발견한다. GitHub의 지급 공식. 기본 IIS 사이트에서 켜진 채 배포되는 .NET 런타임. 백업 업체의 파일 브라우저가 파일명을 base64 덩어리로 LinkedIn에 보내버린 일. 벤더가 먼저 잡아낸 건 하나도 없다.

## GitHub Sponsors, 1,000달러 후원에 1,000달러짜리 수수료를 물렸다 — 2,697 points

**2,697 points** · 732 comments · [hyperknot.com](https://hyperknot.com/blog/github-sponsors-fee-bug/) · [HN discussion](https://news.ycombinator.com/item?id=50837118)

Hyperknot은 OpenFreeMap을 운영한다 — 월 순방문자 2억 1,900만, 월 2 PB 트래픽, 자금은 전부 GitHub Sponsors에서, 월 1,100유로 정도. 다섯 달쯤 지나자 후원금이 서버 값을 덮었다. 그런데 GitHub의 "일회성 후원을 받았습니다" 메일이 돈으로 바뀌지 않는다는 걸 알아챘다.

계산이 이 이야기의 전부다. 조직에서 온 1,000달러 일회성 후원의 지급액은 60달러. GitHub의 조직 계정 처리 수수료가 6%다. 100달러 후원은 6달러. 50달러는 3달러. 지급액은 후원금에서 수수료를 뺀 값이 아니라 수수료 그 자체였다. 거래 내역을 뽑아봤다. 조직의 일회성 후원은 전부 정확히 6%가 지급됐고, 개인 후원 — 수수료 0% — 은 아무것도 지급되지 않았다. 0%니까, 공식이 계산한 값이 0이었다.

GitHub이 스레드에 나타나 맞는 말을 했다. 영향받은 메인테이너 20명 미만, 총액 2만 달러 미만, 수정 중. 액면 그대로 받아들여도 이 사건은 여전히 교훈적이다. 버그는 지급 공식의 부호 하나가 틀린 것이고, 양쪽 어디서도 대사를 하지 않아서 2년을 버텼다. GitHub 원장에는 거래가 정산 완료로 기록됐다. 메인테이너가 후원자에게 연락할 유일한 경로는 알림 메일에서 긁어낸 공개 감사 인사용 이메일 주소다. 플랫폼이 후원자에게 쪽지 하나 보낼 방법을 안 주니까. 이걸 잡아낸 건 자기 장부를 직접 맞춰본 사람 한 명이었다 — 오늘 .NET 취약점과 Backblaze 픽셀을 잡아낸 것도 같은 방식이다.

독일 댓글러가 가장 날카로운 지적을 남긴다. 은행이 이랬다면 BaFin이 나섰을 거고, 영업정지 권한도 있다. 후원 플랫폼은 그 테두리 밖에 있다. 교훈은 "GitHub를 감사하라"가 아니다. 대사 요구도 없고 규제기관도 없는 결제 제품은 결국, 가장 덜 믿는 사용자만이 발견하는 방식으로 틀린다.

## 암호학자 두 명이 NSA 목록을 읽는 법을 두고 갈린다 — 1,260 points

**1,260 points** · 523 comments · [soghoian.net](https://soghoian.net/blog/internet-needs-new-locks/) · [HN discussion](https://news.ycombinator.com/item?id=50826306)

**1,157 points** · 332 comments · [words.filippo.io](https://words.filippo.io/nsa-advisory/) · [HN discussion](https://news.ycombinator.com/item?id=50734452)

Chris Soghoian의 글은 수학이 아니라 목록에 관한 것이다. NSA의 승인 목록에는 이제 384비트 이상 타원곡선만 남았고, Mozilla는 널리 쓰이는 공개키 시스템 하나 이상에 상당한 진전이 있었다는 점을 인지하고 있다고 밝혔으며, Chrome은 2027년 3월 15일부로 P-256 인증서를 신뢰하지 않는다. Soghoian의 논지는 제도적이다. Logjam 때 침묵했고 Dual_EC_DRBG 캠페인을 돌린 기관이 이제 인터넷 전체가 무엇으로 암호를 갈아야 하는지의 주된 조언 출처가 됐고, 권고는 발견이 아니라 힌트로 도착하며, 근본 연구는 대중의 시야 밖으로 밀어내려 한다는 보도까지 있다. 그가 인용한 NYT 보도에서 Anthropic 연구자들은 공격 비용을 수억에서 수십억 달러로 잡았다.

Filippo Valsorda는 같은 권고문을 읽고 무엇을 해야 하는지에 대해 정반대 결론에 도달한다. 그의 글은 뭔가를 실제로 배포해야 하는 사람을 위한 줄 단위 해설이다. 256비트 곡선 — P-256, Curve25519/X25519/Ed25519 — 은 깨졌거나 가정보다 훨씬 약할 가능성이 크다. RSA 3072와 P-384는 창이 줄어드는 임시 답이다. ML-DSA와 ML-KEM은 괜찮고 전환은 이제 긴급하다. 양자내성 *인증*까지 포함해서, 그 말인즉 방금 "나중"에서 "지금"으로 옮겨갔다는 것이다. 격자에 대한 새로운 우려는 없다.

스레드는 스레드가 하는 대로 한다. 한 댓글러는 역사 기록을 확인해 NSA가 2015년부터 CNSSP-15에 따라 384비트 곡선을, 10년째 RSA-3k를 권고해왔다는 걸 찾아낸다. 목록은 바뀐 적이 없으니, 목록이 바뀌었다는 전제 위에 세운 분석은 찻잎점이다. 다른 한 명, 운영 엔지니어가 두 글 모두 풀지 못한 실무 문제를 짚는다. 오늘 TLS 키 교환에 X25519MLKEM768을 설정할 수는 있다. 그런데 Let's Encrypt는 양자내성 인증을 안 주고, ML-DSA나 하이브리드를 지원하는 상용 하드웨어 SSH 키도 없다. 이건 암호학에 대한 이견이 아니다. 제약이 신뢰냐 조달이냐에 대한 이견이고, 두 사람 다 자기 몫에 대해서는 맞다.

## Dario Amodei가 LibGen에서 500만 권을 토렌트하도록 승인했다, 소송 서류에 따르면 — 1,115 points

**1,115 points** · 639 comments · [twitter.com](https://twitter.com/i/trending/2130681329087906197) · [HN discussion](https://news.ycombinator.com/item?id=50826766)

제출 링크는 트위터 트렌드 페이지를 가리키는데 쓸모없다. 다만 스레드에 실제 문서가 있다. *Concord Music Group et al. v. Anthropic, Dario Amodei and Benjamin Mann*의 제3차 수정 소장, 12월 4일 제출, torrentfreak.com/images/concord-anthropic-tac.pdf에 미러. 헤드라인 말고 소장을 읽어라.

진술조서 인용과 함께 주장하는 내용은 이렇다. Anthropic 창업자들이 BitTorrent로 LibGen과 그 미러 PiLiMi에서 파일을 받아왔고 — 이 부분이 임원을 회사가 아니라 피고로 만든다 — Amodei가 그 토렌트를 "직접 논의하고, 지시하고, 승인했다"는 것, 그리고 최근 제출된 증거가 그가 여기에 "계획하고 참여했다"는 걸 보여준다는 것. 74항에는 Amodei가 OpenAI 동료들에게 LibGen을 "270만 권이 넘는 책과 5,800만 개의 과학잡지 파일"이라고 설명한 위키백과 항목을 공유하는 대목이 있고, 바로 위 항목은 그 도서관이 불법이라고 설명한다. 원고는 음악 퍼블리셔들 — Concord, Universal, ABKCO — 이고 가사 문제로 소송하며, 별첨 A에 714개 작품이 실려 있다. 헤드라인의 "500만 권"은 Bartz 기록에서 나온 수치지 이 소장에서 나온 게 아니다.

스레드에서 가장 좋은 정정은 시점이다. 이 일은 Amodei가 OpenAI에 있을 때 벌어졌으니 "Anthropic CEO"는 4년쯤 틀렸다. 가장 나쁜 주장은 이게 저작권 개혁 논쟁이라는 것. 법적으로는 아니다. *Bartz*는 적법하게 취득한 책으로 학습하는 건 공정이용이라고 이미 정리했다. 여기서 문제 삼는 건 취득이다. 그리고 소장은 "LibGen이 뭔지 몰랐다"는 항변이 74항에서, 피고 자신의 말로 죽도록 설계돼 있다.

## Cloudflare가 벨기에에서 1.1.1.1을 강제 철수한 사건 — 972 points

**972 points** · 595 comments · [blog.cloudflare.com](https://blog.cloudflare.com/1111-withdrawal-from-belgium/) · [HN discussion](https://news.ycombinator.com/item?id=50836021)

1월 2일, Cloudflare는 벨기에 IP 주소에서 오는 1.1.1.1 DNS 질의에 응답하지 않는다. 명령은 브뤼셀 프랑스어 상사법원이 권리자 두 곳 — DAZN과 The 12th Player — 의 요청으로 Cloudflare, Google, Cisco에 공동으로 내렸고, 위반 1일당 10만 유로의 과징금이 붙는다. Cloudflare는 항소했고, 가처분은 어차피 질 것으로 본다.

회사의 논리는 요약하지 말고 읽을 만하다. 공용 리졸버를 관할별로 필터링하려면 권리자가 관리하는 차단목록을 얹은 지역 봉쇄형 검열 장비를 만들어야 하고, 그걸 만드는 날 유럽의 다른 모든 법원이 줄을 선다. Quad9은 그걸 하느니 프랑스에서 이미 떠났다. 그래서 사용자가 리졸버를 잃는다.

실제로 깨질 건 아무도 관리하지 않는 롱테일이다. 공유기, 온도조절기, 센서는 1.1.1.1이 하드코딩된 채 출고된다. 소유자에게는 바꿀 설정도, 설정했던 기억도 없다. 그 기기들은 요란하게 죽지 않는다. "인터넷이 안 돼"로 죽고, 이걸 디버깅하는 사람은 자기 온도조절기가 어느 리졸버를 쓰는지 확인할 생각을 못 한다. 한 댓글러는 DNS 단위 차단을 있는 그대로 부른다. 편지 내용 때문에 우체국을 벌하는 것. 하지만 더 깊은 문제는 저작권 집행이, 부수 피해가 집행 메커니즘에 보이지 않는 층을 찾아냈다는 것이다.

## 덴마크 비영리 페이스북 대안, 이틀 만에 2년 목표를 넘겼다 — 806 points

**806 points** · 359 comments · [maccus.fr](https://maccus.fr/en/theta-danish-social-network/) · [HN discussion](https://news.ycombinator.com/item?id=50836606)

Theta는 협동조합이 운영하는 덴마크 소셜 네트워크다. 그룹 우선이고, 덴마크 재단 8곳이 자금을 대고 Os & Data가 운영한다. 12월 6일 베타를 열었다. Ritzau는 12월 8일 아침 기준 8만 6,000명으로 잡았고, Os & Data는 다음 날 AFP에 9만 8,000명이라고 말했다. 목표는 2028년 말까지 사용자 5만 명과 자원봉사 운영 그룹 500개였다.

대충 훑는 사람을 헷갈리게 할 우연이 하나 있다. 오늘 페이지에 Theta라는 두 번째 이야기가 있는데, 잠재 공간에서 신경망 가중치를 편집하는 모델이다. 다른 프로젝트, 다른 나라, 무관하다.

스레드의 회의론이 유용한 부분이다. 반사적이지 않고 구체적이어서. 비슷한 걸 만들어본 댓글러는 후원금으로 돌아가는 소셜 네트워크는 출시 스파이크 다음에 평평한 비용선이 오고, 둘은 모양이 다르다고 말한다. 다른 사람은 이게 성공할지를 가르는 차이를 짚는다. 덴마크 사람들이 페이스북에 묶여 있는 이유는 기능이 아니라, 동네 축구 클럽과 학교 학부모 모임과 스카우트가 전부 거기 있기 때문이다. 그룹 우선은 바로 그래서 맞는 베팅이다. 그리고 6개월 뒤 중요한 지표는 계정 9만 8,000개가 아니라, 그 그룹들 중 몇 개가 두 곳에 같은 글을 올리는 걸 그만뒀느냐다.

## 오클랜드가 교실 공기청정기를 설치한 뒤, 아이들이 학교를 덜 결석했다 — 722 points

**722 points** · 342 comments · [oaklandside.org](https://oaklandside.org/2026/12/04/after-oakland-installed-classroom-air-purifiers-kids-missed-less-school/) · [HN discussion](https://news.ycombinator.com/item?id=50828982)

2025년 1월과 2월, 오클랜드 학교 두 곳에서 진행한 연구는 교실과 공용 공간에 공기청정기를 설치한 뒤 공기 중 박테리아가 줄고 질병 관련 결석이 줄었다고 밝혔다. 학군은 이후 모든 유치원, 모든 특수교육 교실, 모든 보건실, 모든 본부 사무실에 기기를 넣었다.

단서는 두 개, 둘 다 타당하다. 파일럿은 두 학교였고, 하드웨어는 학군이 이미 협력하던 Protect/ED에서 왔다. 이건 학군 발표회지 동료심사 논문이 아니고, 발표하는 사람도 학군 직원이다. 그래도 효과 크기가 논거다. 학교 예산 공식을 바꿀 만큼의 결석률 감소는 작은 표본이 우연히 만들어내는 종류의 결과가 아니고, 메커니즘이 워낙 화려하지 않아서 조작할 유인도 없다.

댓글 스레드가 제일 재미있다. 절반이 이미 알고 있던 사람들이니까. 공기 전파는 2021년의 확립된 과학이었고, 제도적 관성에 의해 조용히 "확립 아님"이 됐다. 두 번째 진영은 CO2를 지적한다. 교실은 하루 종일 채워지고, 인지 수행능력은 그 축적을 따라가고, 아무도 측정하지 않는다. 정직한 요약은 이렇다. 우리는 2020년에 전 세계적 실험을 했고, 공기 관리가 공중보건 인프라라는 걸 배웠고, 그리고 멈췄다. 모든 교실의 청정기에는 로비 예산도, 끊을 리본도 가진 벤더가 없어서.

## 유럽이 미국 기술을 꺼리면서 LibreOffice 다운로드와 후원이 급증 — 635 points

**635 points** · 270 comments · [theregister.com](https://www.theregister.com/software/2026/12/08/libreoffice-downloads-and-donations-surge-as-europe-grows-wary-of-us-tech/5315394) · [HN discussion](https://news.ycombinator.com/item?id=50827884)

지난 라운드업에서 Document Foundation 자체 블로그로 351점에 다뤘던 같은 이야기고, 같은 수치를 The Register에서 다시 제출한 것이다. 그러니 635는 두 번째 데이터 포인트가 아니라 두 번째 독자층으로 봐라. 수치: 7월과 8월에 월 400만 다운로드 정도, 9월 450만, 10월 550만, 11월 거의 600만. 전분기 대비 45%가 넘는 성장이다.

Italo Vignoli의 프레이밍을 기억해두자. "40년의 실수"가 서구 디지털 인프라를 미국 기업 몇 곳에 몰아넣었고, 그 청구서가 한꺼번에 날아왔다. The Register의 해석은 더 직설적이다. 관세 위협과 변덕스러운 정책은 비즈니스에 나쁘고, 유럽 조달 담당자들은 이제 차단당할 위험에 맞서 전환 비용을 계산하고 있다.

다운로드는 이전이 아니다. 다운로드는 의도의 가장 싼 신호일 뿐이다. 하지만 후원액이 같이 움직인 건 다른 종류의 증거이고, 이게 단순한 호기심이 아니라는 걸 시사하는 쪽이다. 그래도 다음 분기에 봐야 할 숫자는 다운로드가 아니다. 큰 공공기관이 완료된 이전 사례를 발표하는지다. 유럽의 모든 "디지털 주권" 프로그램은 지금까지 사례 연구가 아니라 발표만 만들어냈다.

## Olo — BeOS의 정신으로 만든 리눅스 데스크톱 전체 — 575 points

**575 points** · 288 comments · [olo-desktop.com](https://olo-desktop.com/) · [HN discussion](https://news.ycombinator.com/item?id=50829167)

Wayland 윈도우 서버에, 하나의 공유 킷 위에 올린 Rust 네이티브 앱 24개. x86_64에서 Fedora 44와 45로 돌고, MIT 라이선스, GNOME은 건드리지 않고 나란히 설치된다. 모든 창 왼쪽 위에 탭, 창 안쪽에 메뉴 바, Deskbar, 워크스페이스마다 7가지 타일링 레이아웃, 그리고 공간형 파일 관리자. BeOS의 윈도우 모델을 다시 지은 것.

마케팅 문구에서 사람들이 탭을 닫게 만들 문장: "모든 창을 AI 에이전트가 직접 읽을 수 있다." 그 아래에 진짜 중요한 게 있다. Agent Armada는 Claude Code, Codex, Antigravity, Pi 세션을 상시 플릿으로 돌리고, 검증된 재개와 공유 볼트를 붙였다. 커맨드 팔레트는 당신의 선택을 로컬에서 학습한 작은 모델이 순위를 매긴다. 글쓴이가 스레드에 직접 나타나 사이트에 없는 걸 말했다. 이건 자기 데일리 드라이버고, 버그는 각오하라고. "겪치는 대로 에이전트한테 고치거나 추가하게 시킨다."

그 한 문장이 이 이야기의 핵심이다. 데스크톱 환경 — 윈도우 서버, 파일 관리자, 터미널, 텍스트 에디터, 존재하는 소프트웨어 범주 중 통합이 가장 빡센 곳 — 을 한 사람이 에이전트 노동으로 지었고, UI로 감동시키기 어려운 사람들에게 575점을 받을 품질로 내놨다. 댓글들은 Claude 냄새 나는 문구를 불평했고, 생성된 티가 난다는 지적은 맞다. 아마 진짜 그럴 거다. 하지만 결과물이 논증이다.

## Qwen-SVG — 543 points

**543 points** · 80 comments · [github.com](https://github.com/QwenLM/Qwen-SVG) · [HN discussion](https://news.ycombinator.com/item?id=50837516)

래스터 이미지가 아니라 SVG를 뽑는 전문 모델, Qwen 팀 작품. 스레드가 설명하는 "생각보다 훨씬 재미있는 이유"는 이렇다. SVG는 코드 출력이다. 그러니 SVG를 잘하는 모델은 편집 가능하고, 확대해도 안 깨지고, diff가 되는 걸 그릴 수 있는 모델이다. 결과물에 확산 모델 특유의 그 질감이 없어서 한눈에 "생성됨" 티도 안 난다.

배경에는 HN의 오랜 농담이 있다가 비공식 벤치마크로 굳은 게 있다. 작년에 누가 자전거 탄 3D ASCII 펠리컨을 올렸고, 그 포맷이 퍼졌고, 지금은 모델한테 학습시킨 적도 없는 벡터 아트로 시험해보는 2차 시장이 열렸다. 한 댓글러는 범용 모델을 SVG로 파인튜닝해봤지만 "결과가 제한적"이었고 전문 모델을 기다렸다고 한다. 이게 그거다.

붙잡아둘 회의론: 전문 모델은 곧 좁은 모델이고, 사람이 펠리컨을 보면서 매기는 "SVG를 잘함"은 벤치마크가 아니다. 그래도 방향은 맞다. 이미지 생성의 흥미로운 전선은 사실적인 사진이 아니라 사람이 고칠 수 있는 출력 포맷이고, 확산 파이프라인을 만드는 모두가 그 선의 반대편에 서 있다.

## Android 앱으로 iOS 27 실행하기 — 494 points

**494 points** · 169 comments · [github.com](https://github.com/tiann/iDroid) · [HN discussion](https://news.ycombinator.com/item?id=50833569)

tiann/iDroid는 iOS를 Android 앱으로 포장한다. 실제로 돌려본 사람들의 평: 부팅은 된다, 구멍투성이다. 스와이프 제스처를 Android가 먹어버려서 뒤로가기가 없고, 카메라 안 되고, wifi도 안 붙는다. 데모로는 좋고, 쓸 물건은 아니다.

값진 건 기술을 아는 사람들의 댓글이다. 이건 XNU 기반 포팅의 긴 계보에서 나온 최신작이다. 샤오미 박스에 Apple TV, iPod Nano에 watchOS, 리눅스 유저스페이스에 macOS. 이게 계속 벌어지는 이유는 모델이 기계어를 읽을 수 있게 된 순간 "바이너리"와 "소스"의 구분이 의미를 잃었고, Darwin 커널이 공개돼 있기 때문이다.

제출 글에 아무도 안 쓴 유스케이스가 어쩌면 진짜 중요한 것일지도 모른다. Apple 하드웨어 랙 없이 돌리는 iOS 자동 테스트. task manager용 Android 클라이언트를 만드는 댓글러는 Mac에서 PlayCover로 복호화된 IPA를 돌리면 되지만, 이런 게 나오면 루프에서 Mac을 빼버릴 수 있다고 한다. 그건 진짜 비용 센터다. "당신의 Pixel에서 iOS"는 스턴트고, "범용 ARM에서 iOS CI"는 제품이다.

## bitter lesson이 당신의 AI 공장을 먹어치웠다 — 455 points

**455 points** · 306 comments · [zmievsa.org](https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/) · [HN discussion](https://news.ycombinator.com/item?id=50727922)

Stanislav Zmiev의 주장. 10월에 나왔다가 지금 다시 도는 글이다. 모델 위에 얹는 모든 워크플로 레이어는 다음 모델이 먹어치운다. 코드 컴플리션, 프롬프트 엔지니어링, 하네스 엔지니어링, 스펙 주도 개발, 루프 엔지니어링, 소프트웨어 팩토리. 그가 이걸 묘비처럼 늘어놓으면서, 대부분은 도움이 안 되기 시작한 뒤에도 몇 달씩 계속 쓴다고 말한다.

그가 끌고 오는 증거가 이걸 핫테이크 이상으로 만든다. Dan Luu는 Zstd를 구현하는 에이전트에 테스트 지시 26개와 인기 테스트 스킬 몇 개를 돌려봤는데, "추가 지시 없음"이 평균을 이겼고 인기 스킬들은 그보다 못했다. Kun Chen은 에이전트한테 TDD를 시키면 더 나빠진다고 측정했다. DeepSWE에서는 거의 맨몸인 mini-swe-agent가 Claude Code, Codex CLI와 맞먹었다.

스레드에서 가장 센 반론은 이거다. 규제가 빡센 분야나 도메인 지식이 깊은 환경에서 뭐라도 출시해본 사람이라면 "스펙은 불필요하다"는 말은 제정신인 주장이 아니다. 아무도 안 적어둔 요구사항은 모델이 추론할 수 없고, 그게 바로 그 일이다. 두 번째 반론이 더 재밌다. 체스 비유는 양날이다. 1997년 소비자 하드웨어에 2026년 엔진 로직을 올렸다면 카스파로프와 딥 블루를 둘 다 이겼을 거라는 분석이 있다. 발전이 전부 탐색과 규모는 아니었다. 일부는 이해였고, 그건 살아남았다.

## Kimi K3.1 Pro, 새 사이버 레인지에서 Claude Mythos 5와 비슷한 성능 — 446 points

**446 points** · 152 comments · [aisi.gov.uk](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges) · [HN discussion](https://news.ycombinator.com/item?id=50826435)

AISI의 벤치마크인데, 헤드라인은 두 모델 중 어느 쪽이 아니라 오픈웨이트 격차에 관한 것이다. 2026년 10월에 나오고 11월에 오픈웨이트로 풀린 Kimi K3.1 Pro가, 2026년 6월의 클로즈드 프런티어인 Claude Mythos 5와 세 개의 새 사이버 레인지에서 동등하다. AISI가 7월에 추정한 4–7개월 격차가 그대로 유지되는 동안, 절대 성능은 계속 올라간다. 두 모델 다 가장 어려운 레인지는 끝내지 못했다.

점수보다 중요한 디테일. Kimi는 어떤 태스크도 거부하지 않았다. AISI는 탈옥할 필요도, abliterate할 필요도 없었고, 공개된 그대로 API로 썼다. 오픈웨이트 모델에서 "거부 없음"은 안전 속성이 아니라, 그걸 다운로드하는 누구에게 무엇이 열려 있는지에 대한 진술이다. AISI는 이제 레인지에 심어놓은 공격 경로 대신 강화된 방어가 들어간다고 말한다. 그래서 이전 비교보다 의미가 있다.

스레드는 국민국가급 스웜으로 외삽하는 쪽과, 이건 대부분의 댓글러가 처음 듣는 연구소의 내부 벤치마크일 뿐이라고 정확히 짚는 쪽으로 갈린다. 정직한 해석은 가운데다. 이런 숫자는 어떤 모델이 회사를 박살낼 거라고 말해주지 않는다. 능력이 더 이상 API 계약 뒤에 잠겨 있지 않다는 것, 그리고 정책이 따라잡을 시한이 중국 랩의 릴리스 일정으로 정해졌다는 것을 말해준다.

## 프런티어 AI 연방 규제 법안 — 418 points

**418 points** · 324 comments · [sarajacobs.house.gov](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf) · [HN discussion](https://news.ycombinator.com/item?id=50833479)

SAFE AI Act, Sara Jacobs 의원의 토론용 초안. 보도자료가 아니라 제대로 쓴 법안이다. 113쪽, 목차가 있고, 정의를 고민한 흔적이 있다. 정의를 읽어봐야 한다. 이런 법안은 대개 거기서 죽으니까.

프런티어 모델은 10^26 정수 또는 부동소수 연산. 그리고 결정적으로 그 임계값은 *누적*이다. 최초 학습에 이후의 파인튜닝, RL, 그 밖의 수정을 전부 더한 값이다. 프런티어 모델을 수정해서 만든 모델 — 파인튜닝, 증류, quantization, 프루닝, 병합 포함 — 도 그 자체로 프런티어 모델이다. 수정한 쪽이 새 CAISI(Center for AI Standards and Innovation)에 위험 임계값을 넘는 능력이 없음을 입증하지 않는 한. Title VII는 CAISI가 승인된 교정 계획이 나올 때까지 가중치 공개를 막게 한다. Section 802는 주의 수준과 무관하게 합리적으로 예측 가능한 제3자 피해에 개발자 책임을 지운다. 자금은 연 300M 달러, 그중 200M은 추가 조치 없이 배정된다. Title II–VII은 10년 뒤 일몰.

스레드는 한 점에서 만장일치고, 당파적이지 않다. 초안대로면 미국의 오픈웨이트 모델 개발은 끝난다. 파생 모델 조항이 quantization과 병합까지 닿고, 책임 조항은 엄격책임이고, 가중치 조항은 공개 금지다. 의도든 아니든 효과가 그렇고, 댓글들이 계속 꺼내는 비교 대상은 이걸 하나도 안 지는 중국 랩이다. §3의 "인공지능" 정의가 2023년 OECD 상투구 — 시스템이 "예측, 추천, 결정"을 한다는 — 라는 점도 짚어둘 만하다. 스프레드시트까지 덮을 만큼 넓다.

## .NET Framework 취약점, 인증 없이 코드 실행 가능 — 332 points

**332 points** · 135 comments · [radar.cloudflare.com](https://radar.cloudflare.com/zero-wire/dotnet-framework-aspnet-iis-rce) · [HN discussion](https://news.ycombinator.com/item?id=50828804)

Cloudflare의 자체 분석 글은 본문을 내주지 않는 차단에 걸려서, 이 섹션은 스레드를 바탕으로 썼다. 드물게도 여기서는 벤더보다 실무자들이 더 쓸모 있다. 결함은 구 Framework의 런타임 컴파일 파이프라인에 있고, IIS에서 돌리는 ASP.NET에서 인증 없이 도달 가능하다. .NET Core와 .NET 5 이후는 영향받지 않는다.

실제로 맞은 사람들이 준 운용상의 디테일 두 개. 첫째, IIS 기본 웹사이트는 .NET Framework를 기본 활성화한다. 그래서 전부 .NET Core로 옮긴 조직도 존재하는 줄 몰랐던 공격면을 그대로 안고 있었다 — 한 댓글러는 프로브가 정확히 그 경로로 들어왔다고 말한다. 둘째, Cloudflare 페이지는 12월 8일 기준 익스플로잇이 없다고 했는데 영국 NCSC는 이미 실제 악용을 인지하고 있었다. 오늘 밤 패치할지 결정하는 사람에게는 치명적인 차이다.

스레드의 더 큰 논점은 방어의 경제학이다. 서로 다른 세 사람이 관리형 서비스로 옮겼다고 말하는데, 더 좋아서가 아니라 "책임을 그쪽으로 넘길 수 있어서"다. 이건 진짜 시장 신호다. 자체 호스팅 인프라의 유지보수 부담이 유능한 팀이 따라갈 수 있는 선을 넘었고, 이제 WAF 청구서가 온콜 로테이션보다 싸다.

## 메타의 Universal Brain Model: 다섯 개 뇌 기기를 위한 단일 인코더, 113k시간 — 324 points

**324 points** · 206 comments · [github.com](https://github.com/facebookresearch/universal-brain) · [HN discussion](https://news.ycombinator.com/item?id=50832741)

EEG, MEG, 두개내 EEG, fMRI, fNIRS를 읽는 파운데이션 모델 하나. 113,000시간 분량의 기록으로 사전학습했고 NeuralBench의 74개 과제에 적응시켰다. 기기별 토크나이저가 공유 인코더로 들어가는 구조. MIT 라이선스, 스타 1.1k, 커밋 하나. 가중치와 논문 모두 공개됐다.

스레드에서 가장 쓸모 있는 댓글은 논문이 아니라 보도에 대한 정정이다. 이건 뇌 *활동*이지 생각이 아니고, 둘 사이의 거리는 CPU 팬과 연산 사이의 거리와 같다. 두 번째는 ECG로 심장 활동을 재구성하는 사람의 하드웨어론이다. 두개골 밖에서 쌍극자를 읽는 건 미결정 문제고, 모델이 커진다고 역문제가 쉬워지지는 않는다.

둘 다 맞고, 둘 다 이게 왜 중요한지는 놓쳤다. 아주 다른 다섯 가지 기록 모달리티에 일반화되는 단일 인코더는 나머지 모든 것의 화려하지 않은 전제조건이다. 임상 BCI, 수면 단계 판별, 발작 예측, 그리고 그렇다 — 어떤 댓글러가 즉시 떠올린 광고 활용까지. 과학의 핵심은 공유 표현이다. 위험은 생각 읽기가 아니다. 값싸고 범용적인 뇌 활동 모델이 "어떤 콘텐츠가 자극을 극대화하는가"를 측정 가능한 질문으로 만든다는 것, 그리고 지구상에서 그 모델과 광고 경매를 동시에 가진 회사는 하나뿐이라는 것이다.

## Backblaze 고객, 사용자 파일 이름을 LinkedIn으로 보낸 추적 픽셀 발견 — 318 points

**318 points** · 75 comments · [arstechnica.com](https://arstechnica.com/information-technology/2026/12/backblaze-customer-found-a-tracking-pixel-that-sent-user-file-names-to-linkedin/) · [HN discussion](https://news.ycombinator.com/item?id=50828924)

Bluesky 사용자가 B2 파일 인터페이스를 둘러보다 트래커 여러 개가 로드된 걸 발견했고, 그중 하나가 LinkedIn 것이었다. 보안 연구자 Simon Fondrie-Teitler가 추적했다. 파일 이름을 클릭하면 `px.ads.linkedin.com/wa/`로 요청이 나가는데, 페이로드는 노이즈처럼 보이지만 base64로 디코딩하고 gunzip하면 JSON이 나온다. 그 맨 아래 `attributes` 밑에 `data-file-details-name`과 함께 클릭한 파일 이름(경로 포함), 업로드 타임스탬프가 들어 있다.

Backblaze CEO는 해당 서드파티 도구를 로그인 후 페이지에서 제거했고 원인은 아직 조사 중이라고 한다. Ars Technica는 이 회사가 2021년에도 일부 웹사이트 페이지에 페이스북 픽셀을 실수로 배포한 적이 있다고 짚는다. "단발성 사고"가 "반복되는 패턴"이 되는 대목이다.

사람들이 불편해해야 할 기술적 디테일은 파일 이름이 아니다. 인코딩이다. 구조화된 메타데이터를 담은 base64+gzip 페이로드는 태그 관리자의 실수가 아니다. 누군가, 새어 나가면 안 된다는 걸 알았을 데이터에 일부러 불투명한 포맷을 골라 넣은 것이다. 게다가 경로는 가능한 가장 지루한 것이다. 돈 내는 고객 모두가 보는 페이지에 들어간 서드파티 스크립트 인클루드. 직접 쓰지 않은 코드는 감사할 수 없고, "제거했다"는 "얼마나 오래, 누가 받았나"에 대한 답이 아니다. 백업 회사의 제품은 아무도 당신의 파일 이름을 보지 않는다는 약속이다.

## 결국 지능 폭발은 2027년에 일어날 것 같다 — 266 points

**266 points** · 445 comments · [lesswrong.com](https://www.lesswrong.com/posts/f9PajMLmBYzmWzyDv/q3-5-timelines-update-looks-like-the-intelligence-explosion) · [HN discussion](https://news.ycombinator.com/item?id=50822139)

AI 2027 저자들과 Thomas Larsen 등이 타임라인을 수정했다. METR이 Anthropic의 AI 발전 속도가 역사적 평균의 약 2배(1.3배~3배 범위)라고 추정했고, 현재 가속의 약 80%가 AI 덕분이라고 봤기 때문이다. 그 결과 이들의 시나리오는 다섯 달 앞당겨졌다. 이제 이들은 (의도적 감속이 없다는 전제로) Superhuman AI Researcher를 2027년 어느 시점에 두고, 화이트칼라 업무 전부를 자동화할 수 있는 최상위 전문가 수준 AI에 35–65%를 건다.

이 글은 있는 그대로 읽어야 한다. 이 주제에 전문적 자본을 가장 많이 건 사람들이, 신뢰를 가장 적게 잃는 방향으로 수정한 공개 베팅이다. 그렇다고 틀린 건 아니다. 다만 그 업데이트는 벤더의 벤치마크와 똑같은 수준의 검증을 받을 자격이 있다.

스레드의 최고 반론은 "AI는 과대평가됐다"가 아니라 정의에 관한 것이다. 한 댓글러는 화이트칼라 업무의 상당 부분이 사회적·정치적 관계를 헤쳐가는 일이고, 지능이 부분적으로 그 관계에서 창발한다면 관계는 건드리지 않고 "업무"만 자동화한 모델은 그 직업을 자동화한 게 아니라 이미 문서화 가능했던 부분만 자동화한 것이라고 지적한다. 다른 좋은 댓글은 벤치마크 숫자가 올라가는 걸 보면서도 자기 하루에서는 안 보인다는 현업 엔지니어의 것이다. 두 관찰 모두 동시에 참일 가능성이 높다. 가장 만족스럽지 않고, 가장 그럴듯한 답이다.

## AI는 물과 전기를 얼마나 쓸까? — 258 points

**258 points** · 274 comments · [openai.com](https://openai.com/index/how-much-water-and-electricity-does-ai-use/) · [HN discussion](https://news.ycombinator.com/item?id=50828791)

OpenAI가 직접 낸 2026년 7월 수치라는 게 첫 번째로 유용한 점이다. 모델의 모델이 아니라, 그 요청을 처리한 데이터센터의 실제 요청 로그다. 두 번째는 범위다. 데이터센터에서 쓴 물과 전기를 만드는 데 쓴 물을 모두 보고하는데, 이 구분이 왜 공개 추정치들이 1,000배 넘게 벌어졌는지를 설명한다. "이메일 한 통에 물 한 병"부터 "프롬프트당 다섯 방울"까지.

프레이밍도 의심할 부분이다. 글은 자원 비용을 계속 질의의 속성으로 묘사한다. "ChatGPT나 Codex 질의에 답하는 데 드는 물과 전력의 양". 회사가 내린 조달 결정으로는 한 번도 쓰지 않는다. 한 댓글러가 정확히 잡아낸다. 인프라를 설명할 때는 "우리"를 쓰고, 자원 사용을 설명할 때는 주어를 통째로 뺀다. 거짓말은 아니다. 회계를 재무제표에서 사용자 쪽으로 옮기는 문법적 선택이다.

스레드는 이야기를 반대 방향으로 복잡하게 만드는 두 비교를 덧붙인다. 미국 골프장은 하루 약 14억 6,000만 갤런을 쓰고 데이터센터는 4,780만 갤런을 쓴다. 총량으로 보면 AI는 물 문제가 아니다. 그리고 국지적 질문은 총량 질문과 전혀 다르다. 스트레스 받는 유역에서 물을 끌어 쓰는 데이터센터의 영향은 전국 평균에는 보이지 않는다. 한계값 대 평균이 논쟁의 전부이고, 어느 벤더도 한계값은 공개하지 않는다. 사이트마다 달라지는 숫자니까.

## 애플, 기기 대금 미납 시 iPhone 앱 잠금 테스트 — 248 points

**248 points** · 242 comments · [geekspin.co](https://geekspin.co/apple-tests-locking-iphone-apps-over-missed-device-payments/) · [HN discussion](https://news.ycombinator.com/item?id=50835942)

애플이 12월 7일 공개한 지원 문서는 "Managed Financing"을 설명한다. iOS 27.2에서 iPhone 15 이상을 참여 리셀러를 통해 사면, 리셀러가 기기를 등록하고, 삭제할 수 없는 앱이 설치되며, 그 앱은 폰값을 다 낼 때까지 남는다. 연체하면 대출사가 Restricted Mode로 돌려 앱이 흐려지거나 "App Not Allowed"를 표시할 수 있다. 잔액이 정리되면 대출사가 앱을 제거한다.

프레이밍은 "iPhone을 더 쉽게 사는 방법"이다. 메커니즘은 선택된 애플리케이션에 대한 원격 킬 스위치이고, 운영자는 제3자 채권자이며, 폰 주인은 그걸 관리하는 소프트웨어를 지울 수 없다. 애플은 Support, App Store 같은 일부 앱은 제한할 수 없다고 하는데, 이게 핵심이다. 생태계에 붙잡아 두는 부분은 그대로 남는다.

기기 금융을 해본 댓글러들은 일부 시장에서 이미 서드파티 MDM으로 존재하던 방식이라고 말한다. 애플이 기존의 우회책을 제품화한 것이다. 더 흥미로운 스레드는 중고 시장에 미치는 영향이다. 중고 iPhone은 금융 상태를 알 수 없는 기기가 되고, 구매자는 확인할 방법이 없다. 그리고 프레이밍 질문은 스스로 답한다. 아무도 "사기 쉬워서" 폰을 할부로 사지 않는다. 진입 가격이 자기 지불 능력을 넘어섰기 때문에 산다. 그리고 지금 만들어지는 제품은 연체를 고통스럽게 만드는 장치다.

## 공짜로 얻는 증명(Proofs for Free) — 241 points

**241 points** · 77 comments · [elm-lang.org](https://elm-lang.org/news/proofs-for-free) · [HN discussion](https://news.ycombinator.com/item?id=50826406)

Elm의 뉴스 포스트는 렌더링되지 않았다. 페이지가 JavaScript 셸이라 모든 추출기에 20자만 돌려준다. 그래서 이 글은 스레드에서 출발했고, 스레드는 "correct"라는 단어에 힘을 쏟았다. 댓글러들이 재구성한 논지는 이렇다. 강한 타입 시스템이 있으면 컴파일되는 프로그램은 이미 일단의 성질을 공짜로 증명한 것이다. Wadler의 *Theorems for Free* 전통이다. 최상위 댓글의 반론이 기억할 만하다. 좋은 함수형 언어가 주는 건 *안전성*(나쁜 일 X는 절대 일어나지 않는다)이지 *정확성*이 아니고, 원문은 둘 사이 간극을 과대 포장해서 명세를 써본 적 없는 사람을 오도한다.

다른 실질적 댓글은 분류학적 논증이다. "구성상 정확(correct by construction)"은 "증명으로 정확"의 특수한 경우이고, 정확성 명제가 정의에 대한 귀납으로 증명 가능할 때 성립한다. 불변성이 쉽고 분산 합의 프로토콜이 어려운 이유다.

보안 취약점 글이 가득한 페이지에서 이 글이 241점을 받은 이유는 암묵적 피치다. 1인당 하루 20~30개의 PR을 처리하면 단위 테스트는 신뢰 장치라기보다 주문(incantation)에 가까워진다. 타입 수준 증명이 그 세계로 확장될지는 정말 열린 문제다. 하지만 "이 코드를 무엇이 보증하고, 그 보증 비용은 얼마인가"라는 질문은 AI가 만든 모든 diff에도 똑같이 던져지는 질문이고, 컴파일러가 거부한다는 답보다 나은 답은 아직 없다.

## Vevo, 운영 종료… 뮤직비디오는 남는다 — 239 points

**239 points** · 122 comments · [rollingstone.com](https://www.rollingstone.com/music/music-news/vevo-ending-operations-music-videos-1235672327/) · [HN discussion](https://news.ycombinator.com/item?id=50817238)

Vevo는 2009년 12월 8일 Google과 4대 메이저 레이블 중 3곳의 합작으로 출범했다. YouTube가 바로 그 자리가 되던 시점에 "뮤직비디오의 프리미엄 홈"을 만들려는 야심이었다. 17년 만에 이사회가 결정을 내렸다. 영업과 비디오 운영은 3월 30일까지 정리되고, 카탈로그는 YouTube에 남는다. 어차피 다들 거기서 보고 있었으니까.

부고는 저절로 써진다. YouTube가 이미 해결한 라이선스 문제를 풀려고 존재했던 프리미엄 브랜드. 하지만 구조적 디테일이 향수보다 흥미롭다. Vevo의 존재 이유 전체가, 레이블이 UGC 플랫폼보다 나은 광고 단가를 받을 수 있는 통제된 표면을 원했기 때문이다. 지금은 TikTok, Shorts, 레이블 자체 채널이 그걸 더 잘한다. 중간상의 마진은 0이 됐다.

로컬 사본을 챙겨두는 사람에게 하나. 영상이 사라지지 않는 건 YouTube가 유통이기 때문이지, Vevo 아카이브가 어딘가에 보존되고 있어서가 아니다. 20년 동안 단일 장애점이었던 단일 장애점이고, 스레드의 분위기를 보면 대부분은 이미 체념한 듯하다.

## DeepSeek, 상하이 IPO에서 2,500억 달러 밸류에이션 추진 — 237 points

**237 points** · 125 comments · [maccus.fr](https://maccus.fr/en/deepseek-ipo-250-billion/) · [HN discussion](https://news.ycombinator.com/item?id=50842707)

Reuters, 12월 10일, 사정에 정통한 두 사람. DeepSeek은 약 2,500억 달러를 원하고, 2027년 2월 6일까지 상하이 상장 신청서를 제출하며, 2027년 중순쯤 거래를 시작하는 게 목표다. 10월 밸류에이션의 거의 3배다. 가격도 정해지지 않았고 서류도 제출되지 않았다. 유출된 목표치이지 확정된 숫자가 아니다.

논쟁은 멀티플이다. 한 댓글러가 보도가 대부분 피하는 비교를 한다. Anthropic은 연환산 매출 약 600억 달러에 약 1.5조 달러로 상장했고, DeepSeek은 수억 달러 규모 매출(게다가 추론은 사용자에게 사실상 무료)로 2,500억 달러를 요구한다. 이게 버블인지, 아니면 국가가 하나 갖고 싶어 하는 전략적 국가 자산의 가격인지가 진짜 질문이고, Reuters 보도로는 답할 수 없다.

이 이야기가 물리적으로 어디서 왔는지도 짚을 만하다. maccus.fr. 스레드는 이곳을 AI 요약 뉴스를 찍어내는 마케팅 에이전시라고 지목한다. 사실은 Reuters로 거슬러 올라가고, 그 표기는 정직하다. 하지만 오늘 최다 득표 링크가 원출처가 아니라 애그리게이터인 두 번째 사례다. 스캔들은 아니다. 통신사 기사가 페이월 뒤에 있고 나머지 모두가 그걸 다시 쓰는 세상의 프런트페이지가 원래 그런 모습이다.

## Anthropic, Claude로 보안 시스템 크랙하는 것 차단 나서 — 233 points

**233 points** · 204 comments · [bbc.com](https://www.bbc.com/news/articles/cmg46px4gee7o) · [HN discussion](https://news.ycombinator.com/item?id=50825328)

**228 points** · 241 comments · [claude.com](https://claude.com/changelog/cyber-safeguards-cryptanalysis) · [HN discussion](https://news.ycombinator.com/item?id=50811208)

BBC 기사보다 Anthropic 자체 체인지로그가 훨씬 정확하니 그쪽을 읽어라. 12월 8일부로 사용 정책은 Claude로 널리 쓰이는 암호를 깨는 새롭거나 개선된 방법을 개발하거나, 그 보안이 의존하는 수학 문제를 푸는 행위를 금지한다. 세이프가드는 Opus 5.5, Fable 5.2, Mythos 5.2에서 이미 작동 중이고, Cyber Verification Program 고객까지 포함해 전원에게 적용되며, Opus 세션의 0.006%도 안 걸릴 것으로 본다. Anthropic은 이 변경이 정당한 작업을 막을 수 있다고 직접 밝힌다. 새 암호 설계, 정수론, 계산 복잡도 이론.

마지막 문장이 정직한 부분이자 결정적인 부분이다. 자기 모델이 타원곡선의 25년 된 미해결 문제를 밀어붙일 수 있다고 믿는 연구소가 내린 결론이, 고객이 질문을 못 하게 막는 것이다. 대체품을 만들려는 고객까지 포함해서. 스레드에 이미 올라온 사례들이 그 자연스러운 결과다. 펌웨어 작업이나 구형 아이패드 때문에 분류기에 걸린 사람들, 로컬 abliterated 모델로 옮겨간 사람들, 저수준 시스템을 건드리는 일에는 Claude를 아예 쓰지 않게 된 사람들.

댓글 하나가 짚은 전략적 요점이야말로 Anthropic이 걱정해야 할 지점이다. 경쟁자들 — 두 섹션 위 AISI 벤치마크 기준으로 아무것도 거부하지 않는 중국 오픈웨이트 모델까지 — 이 그 능력을 그대로 쥐고 있는 동안 자기 모델만 제한한다고 능력이 줄어드는 게 아니다. 줄어드는 건 그걸 이해하는 사람들 사이의 점유율이다. 그 능력이 진짜로 위험하다고 믿는다면 방어할 만한 거래일 수 있다. 하지만 이 제한이 업계의 답이 되겠다는 것이라면 방어 불가능하다. 업계에는 강제할 수단도 없고, 의견이 맞는 구성원도 없다.

## AlphaFold Kinome: 세포 내부 배선을 그리다 — 225 points

**225 points** · 32 comments · [deepmind.google](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/) · [HN discussion](https://news.ycombinator.com/item?id=50838361)

AlphaFold 3는 구조를 예측했다. Kinome은 *기능*을 예측한다. 정확히는 어느 키나아제가 어느 단백질의 어느 위치를 인산화하는지, 세포가 신호를 라우팅하는 방식이다. 그 관계 하나를 습식 실험실에서 확인하는 건 느리고 비싼 분석이다. 키나아제와 기질과 위치가 수만 개씩 있다. DeepMind는 EMBL-EBI와 함께 6개 종에 걸친 1억 5천만 건 이상의 예측을 AlphaFold 데이터베이스에 풀고, Google Antigravity용 스킬도 같이 내놓는다.

스레드에서 가장 쓸모 있는 댓글은 바로 이 일을 하는 사람이 적당히 조심스럽게 남긴 것이다. AlphaFold의 구조 예측은 직접 쓰기엔 불안할 만큼 신뢰도가 들쭉날쭉하다. 하지만 그 모델을 탐색 공간을 접어버리는 뭉툭한 도구로 쓰는 건 — 가설 1억 5천만 개를 뽑고, 중요한 것만 검증하는 건 — 다른 일이고 훨씬 안전한 응용이다. 지난 4년간 나온 단백질 모델 결과는 전부 이렇게 읽어야 한다. 그리고 그걸 입 밖에 내는 사람은 거의 없다.

실용적 가치는 빈 공간에 있다. 알려진 키나아제가 칠 것 같지 않은 예측 인산화 위치는 모델링 공백이거나, 진짜로 배정되지 않은 경로다. 어느 쪽이든 논문감이다. 좋은 데이터베이스 공개가 하는 일이 그렇다. 질문에 답하지 않고, 어떤 실험이 이제 돌릴 가치가 없는지를 알려준다.

## 입술 헤르페스(HSV-1), 이제 알츠하이머의 유력한 용의자 — 206 points

**206 points** · 98 comments · [sciencealert.com](https://www.sciencealert.com/common-herpes-virus-linked-to-44-higher-odds-of-alzheimers-major-study-finds) · [HN discussion](https://news.ycombinator.com/item?id=50831834)

*Open Forum Infectious Diseases*의 메타분석은 HSV-1 감염이 알츠하이머나 치매 위험을 48퍼센트 높이는 것과 연관된다고 본다. 그리고 기사는 그게 상대 위험률이지 절대 위험률이 아니라고 잘 밝혀둔다. 1퍼센트가 1.48퍼센트가 되는 것이다. (URL 슬러그는 아직 44라고 하고 본문은 48이라고 한다. 본문을 믿어라.) 근거는 관찰 연구라서 연관성은 세우지만 인과성은 못 세운다. 저자들도 그렇게 말한다.

스레드의 구조적 반론이 가장 좋고, 적대적이지도 않다. HSV-1 노출은 거의 보편적이다. WHO 기준으로 전 세계 50세 미만 성인의 약 3분의 2다. 그러니 "노출된" 사람과 "노출되지 않은" 사람을 비교하는 연구는 사실상 면역이 잘 처리하는 사람과 못 하는 사람을 비교하는 셈이다. 그게 진짜 변수라면 이 발견은 면역 능력에 관한 것이고, HSV-1은 원인이 아니라 표지자다. 그래도 여전히 유용하고, 완전히 다른 개입을 가리키게 된다.

이게 왜 2005년이 아니라 지금 이야기가 됐는지 짚어둘 만하다. 아밀로이드 가설은 10년을 임상 실패로 보냈고, 대안에 대한 확신이 떨어지면서 병원체를 들여다볼 의지가 올라갔다. 가설이 참일 좋은 이유는 아니다. 드디어 자금을 받을 좋은 이유는 된다.

## 그 밖에, 섹션 아래 새로 올라온 것들

- **[RAM 대재앙에서 살아남기: 리눅스의 swap, zram, zswap](https://blog.bosscher.ch/posts/linux_memory_hierarchy/)** · 318 points. 페이지에서 가장 쓸모 있는 시스템 글이다. 페이지 종류, swap이 있을 때와 없을 때 뭐가 회수되는지, 8GB에 디스크도 없는 머신에서 zram이 계산을 어떻게 바꾸는지.
- **[Ask HN: 글을 잘 쓰는 데 가장 좋은 자료와 예시는?](https://news.ycombinator.com/item?id=50820868)** · 408 points, 239 comments. 매년 돌아오는 스레드인데 여전히 웬만한 글쓰기 강의보다 낫다. 대부분 규칙이 아니라 구체적인 문장을 추천하기 때문이다.
- **[GPUI, 자체 저장소를 갖다](https://zed.dev/blog/gpui-own-repository)** · 290 points. Zed의 Rust UI 프레임워크가 에디터 저장소에서 나왔다. Apache 2.0, crates.io에 올라갔다. Nathan Sobo의 글은 Electron이 왜 천장이었는지에 대한 짧고 좋은 글이다.
- **[Gemini Transcribe 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/)** · 281 points. 구글의 음성-텍스트 릴리스. 일주일 사이 프런트페이지에 오른 세 번째 전사 모델 출시다.
- **[사모펀드가 반려동물 진료를 망치고 있다, 수의사와 보호자들 말한다](https://www.berkeleyside.org/2026/12/07/private-equity-veterinarian-pet-care)** · 267 points. 버클리 클리닉 네 곳이 인수됐고, 수의사 둘은 나와서 자기 병원을 열었고, 보호자 하나는 닥스훈트가 죽은 뒤 감시 사이트를 만들었다. 일반화되는 지역 취재.
- **[인간의 생각을 Qwen으로 옮기기](https://ruxytrace.com/research/thought-transfer/)** · 266 points. 1% 미만 어댑터가 공개 두개내 기록을 Qwen2.5-7B의 18번째 레이어로 매핑한다. 문장 100개 중 21개가 단어 하나 안 틀리고 돌아왔다. 저자들은 이식 전극과 협조하는 발화자가 필요하다는 걸 유난히 분명히 밝힌다.
- **[S3 Wormhole 출시](https://www.daemonology.net/blog/2026-12-02-Launching-S3-Wormhole.html)** · 264 points. Colin Percival의 AZ 간 데이터 전송 비용 승부수. 이게 영리한 라우팅인지, AWS가 다음 분기에 닫아버릴 관세 차익인지는 댓글에서 봐라.
- **[Fortinet, FortiManager 인증 우회 실공격 확인](https://www.fortiguard.com/psirt/FG-IR-26-290)** · 227 points, 그리고 **[Cisco Secure Email Gateway 무인증 루트 RCE](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW)** · 214 points. Fortinet 공지는 IOC와 확인해볼 파일 경로를 함께 준다. Cisco 페이지는 공지 본문이 404가 난다. 세태에 대한 코멘트가 그 자체로 되는 셈이다. 한 댓글러는 1년이 안 돼 시스코 메일에서 루트급 취약점이 네 개 나왔다고 센다.
- **[SwiftCrossUI](https://swiftcrossui.dev)** · 226 points. SwiftUI 모양의 API에 macOS, Linux, Windows, iOS, Android, tvOS 네이티브 위젯. 그대로 갈아끼우는 대체품은 아니고, 사이트의 솔직한 문구도 그렇게 말한다.
- **[라즈베리 파이 5, suspend to RAM 지원](https://blog.adafruit.com/2026/12/07/raspberry-pi-5-finally-sees-suspend-to-ram-support/)** · 220 points. 오래 요청받던 기능이 드디어 펌웨어에 들어갔다. 스레드는 곧바로 CM5와 블롭 리버스 엔지니어링을 묻는다.
- **[모든 소프트웨어는 구리다 (2007)](https://harmful.cat-v.org/software/)** · 220 points. Uriel의 목록이 다시 떠올랐다. 댓글 절반은 "suckless"가 신뢰성인지 그냥 오래된 것인지로 싸운다.
- **[핵융합 에너지를 향한 플라스마 물리 진전](https://www.fusionenergybase.com/articles/fusion-physics-part-2-plasma-physics-progress-towards-fusion-energy-lawson-criteria)** · 200 points. 로슨 조건, 가둠, 그리고 분위기를 망치는 댓글 하나. 1 GW 규모 D-T 핵융합용 삼중수소를 증식하려면 중수로 핵분열 500 GW급이 필요하다.

## 아직 페이지에 남아 있는 것들

200여 개 스토리 중 124개가 지난 네 번의 라운드업에서 다뤄졌다. 그중 44개가 마지막 보고 이후 8점 이상 움직였다:

| 스토리 | 이전 | 12-10 |
| --- | --- | --- |
| [Theta – 신경망 가중치로 직접 학습한 파운데이션 모델](https://weightspacelabs.ai/theta/) | 400 (12-09) | 595 (+195) |
| [우리는 왜 AI 경영진을 진지하게 받아들이는가?](https://news.ycombinator.com/item?id=50822944) | 682 (12-09) | 836 (+154) |
| [솔리테어, Windows 11에서 광고 띄우고 없애려면 연 $19.99 받는다](https://www.windowslatest.com/2026/12/09/solitaire-was-free-from-windows-3-0-to-windows-7-now-it-shows-mattress-ads-on-windows-11-and-wants-19-99-a-year-to-go-ad-free-on-one-pc-and-some-paying-players-say-ads-came-back/) | 426 (12-09) | 548 (+122) |
| [Anneal – Lean 4로 하는 Rust 프로그램 형식 검증](https://github.com/google/anneal) | 713 (12-09) | 769 (+56) |
| [EU, 뒷문으로 채팅 통제를 밀어넣고 있다](https://www.thomasfazi.com/p/the-eu-is-sneaking-mass-surveillance) | 1,029 (12-09) | 1,073 (+44) |
| [코닥, 장기 기록 보존용 마이크로필름 부활시키다](https://www.kodak.com/en/company/press-release/kodak-revives-microfilm-for-long-term-records-preservation/) | 451 (12-09) | 495 (+44) |
| [도널드 크누스의 강연 "Claude와 컴퓨터 프로그래밍의 예술"에 대하여](https://www.lesswrong.com/posts/g4fRpj6S9joAhSkWk/donald-knuth-near-the-end) | 1,061 (12-09) | 1,101 (+40) |
| [반-AI 동기가 궁금하다](https://twitter.com/ID_AA_Carmack/status/2130364067005251907) | 477 (12-09) | 517 (+40) |
| [Ask HN: 번아웃됐다](https://news.ycombinator.com/item?id=50808749) | 1,098 (12-09) | 1,135 (+37) |
| [Tell HN: 10년 전 HN에 도움을 청했다](https://news.ycombinator.com/item?id=50805617) | 1,514 (12-09) | 1,543 (+29) |
| [Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) | 1,278 (12-09) | 1,307 (+29) |
| [AI 현황, 2026](https://openrouter.ai/state-of-ai/2026) | 599 (12-09) | 625 (+26) |
| [Un cri de Cœur chiffré: 암호 연구에 LLM 사용을 제한하는 건 나쁘다](https://web.eecs.umich.edu/~paulgrub/essay.html) | 480 (12-09) | 504 (+24) |
| [로컬 LLM 개발, 이제 왔나?](https://blog.klabbet.com/2026/12/07/local-llm-development-is-here/) | 492 (12-09) | 507 (+15) |
| [인생에는 일곱 가지 비밀이 있지만 한 번에 하나만 기억할 수 있다](https://www.experimental-history.com/p/life-has-seven-secrets-but-i-can) | 355 (12-09) | 370 (+15) |
| [인텔, 여러 CPU 세대에 걸친 하이퍼스레딩 결함 확인](https://www.techpowerup.com/355512/intel-confirms-hyper-threading-flaw-across-multiple-cpu-generations-no-fix-planned) | 435 (12-08) | 449 (+14) |
| [Alpöge, ABC·Vojta 등 주요 정수론 추측 증명 주장](https://twitter.com/__alpoge__/status/2130080183470411888) | 776 (12-09) | 788 (+12) |
| [Rex, 이제 누구나 쓸 수 있다](https://www.superlogical.com/updates/rex-available-to-everyone) | 1,103 (12-06) | 1,114 (+11) |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | 1,024 (12-06) | 1,035 (+11) |
| [Ask HN: 배움은 시간 낭비인가?](https://news.ycombinator.com/item?id=50797973) | 1,013 (12-09) | 1,024 (+11) |
| [그래서 이제 모든 소프트웨어가 공짜라는 거야?](https://matduggan.com/so-all-software-is-free-as-in-money-now/) | 682 (12-09) | 693 (+11) |
| [에이전트 메모리에 대한 쓰라린 교훈](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory) | 705 (12-08) | 715 (+10) |
| [타원곡선은 얼마나 빨리 깰 수 있나?](https://ecdlp.live/) | 291 (12-07) | 301 (+10) |
| [오픈웨이트 모델은 얼마나 뒤처져 있나?](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) | 823 (12-06) | 832 (+9) |
| [CleanYourTV: Android TV와 Google TV에서 광고와 군더더기 제거](https://cleanyour.tv) | 604 (12-06) | 613 (+9) |
| [너희는 어느 삼위일체 이단에 빠졌느냐?](https://blesswrong.com) | 589 (12-06) | 598 (+9) |
| [최소한 세 번째 모바일 OS가 필요한 이유](https://blog.ovalerio.net/archives/3359) | 467 (12-07) | 476 (+9) |
| [OpenSSH, 복합 ML-DSA 87 / ECDSA p384 지원 추가](https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94) | 426 (12-07) | 435 (+9) |
| [21년 된 리눅스 커널 결함, 조작된 IPv6 패킷으로 방화벽 우회 가능](https://orca.security/resources/blog/21-year-old-linux-kernel-flaw-enables-firewall-bypass-via-crafted-ipv6-packets/) | 355 (12-08) | 364 (+9) |
| [P-256, ED25519, Curve25519로 SSH·PGP 키를 찾아 업그레이드하는 법](https://sethmlarson.dev/how-to-find-and-upgrade-256-bit-curve-keys) | 355 (12-06) | 364 (+9) |
| [FreeCAD 26.3 출시, 연 3회 릴리스로 전환](https://github.com/FreeCAD/FreeCAD/releases/tag/26.3) | 338 (12-08) | 347 (+9) |
| [리눅스에서 WebAssembly로 컴파일된 Android 17이 브라우저 탭에서 실행](https://wasmdroid.dev/) | 336 (12-08) | 345 (+9) |
| [프랭크 밀러 별세](https://www.hollywoodreporter.com/movies/movie-news/frank-miller-dead-batman-dark-knight-returns-sin-city-1236771716/) | 335 (12-09) | 344 (+9) |
| [미토콘드리아는 얼마나 뜨거운가?](https://matthewleighton.substack.com/p/how-hot-are-mitochondria) | 332 (12-07) | 341 (+9) |
| [게임스탑, 비트코인 전량 매도... 매입가 아래로](https://www.coindesk.com/business/2026/12/08/gamestop-exits-all-of-its-bitcoin-position-at-nearly-20-below-purchase-price) | 297 (12-09) | 306 (+9) |
| [DKIM은 불운한 시기에 나왔다. 아니면 CVE-2008-0166 20주년 축하](https://dreamstation.systems/personal/dkimdebian.html) | 235 (12-06) | 244 (+9) |
| [의원들, 신분 확인 업체의 데이터 보안 조사](https://krebsonsecurity.com/2026/12/lawmakers-probe-data-security-at-id-verification-firms/) | 208 (12-08) | 217 (+9) |
| [LLM UI 냄새와 피하는 법](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb) | 1,146 (12-09) | 1,154 (+8) |
| [Pelican Ride – 단일 pre 태그로 렌더링한 자전거 탄 3D ASCII 펠리컨](https://chetaslua.github.io/pelican-ride/) | 715 (12-08) | 723 (+8) |
| [Show HN: 3달러 셔츠에서 죽은 마이크로소프트 URL을 발견해 등록했다](https://defyallchallenges.com/) | 537 (12-09) | 545 (+8) |
| [아이오와의 납 폭발 이후](https://www.science.org/content/blog-post/after-lead-detonation-iowa) | 366 (12-09) | 374 (+8) |
| [줌의 자체 비디오 코덱에서 제로데이 RCE 발견](https://mrbruh.com/zoom/) | 336 (12-09) | 344 (+8) |
| [AI 수학이란 무엇인가: sub-n-log-n 곱셈 알고리즘 들여다보기](https://vitalik.eth.limo/general/2026/12/07/what_ai_math_is_like_a_look_into_the_sub-n-log-n_multiplication_algorithm.html) | 258 (12-08) | 266 (+8) |
| [왜 대형 제약사들은 항생제를 버렸나?](https://www.construction-physics.com/p/why-did-big-pharmaceutical-companies) | 237 (12-09) | 245 (+8) |

표에 대해 세 가지. 맨 윗줄은 오늘 가장 흥미로운 숫자이지 가장 큰 스토리가 아니다. Theta — 덴마크 소셜 네트워크가 아니라 가중치를 잠재 공간에 두는 그 모델 — 가 하루 만에 400 → 595로 갔다. 데모가 붙은 연구 글에서 이건 읽는 사람이 아니라 직접 돌려보는 사람의 서명이다. 836까지 간 AI 경영진 Ask HN은 새로 나온 결과물 없이 150점 넘게 오른 페이지의 유일한 스레드다. 논쟁에 그런 게 필요 없어서다. 그리고 암호 쪽 무리는 눈에 띄게 감속 중이다. OpenAI/Anthropic 공동 성명은 1,260에서 정체, P-256 부고는 498, OpenSSH 복합 키 커밋은 435다. 아직 오르는 건 누가 이 문제를 건드려도 되는지를 다룬 에세이 하나뿐이고, 그게 진짜 싸움이다.

## 관통하는 흐름

실이 세 갈래인데, 서로 엮인다.

**불일치를 찾아낸 건 고객이었다.** GitHub의 지급 버그는 한 메인테이너가 자기 거래 내역을 내보내다 발견했다. .NET 표면은 댓글러가 자기 기본 IIS 사이트에 아직 구형 런타임이 켜져 있는 걸 보고 발견했다. Backblaze의 픽셀은 돈 내고 쓰는 페이지에서 네트워크 탭을 보던 사용자가 발견했다. Cloudflare의 벨기에 사용자들은 1월 2일에 알게 될 거다. 조회가 멈추는데 아무것도 이유를 말해주지 않을 때. 모든 경우에 벤더의 모니터링은 이상 없다고 했다. 벤더가 약속한 것이 아니라 자기가 만든 것을 재고 있었으니까. 이 둘의 구분이 신뢰의 내용 전부이고, 그 간극을 메우는 값이 비싸다. 그래서 고객이 메울 때까지 아무도 안 메운다.

**암호 논쟁은 수학 이야기를 끝냈고 이제 제도적 권한 이야기다.** 오늘 올라온 두 에세이는 같은 사실 묶음 — 256비트 곡선은 뚫렸거나 뚫리기 직전이니 ML-KEM과 ML-DSA로 옮겨라 — 을 놓고 정반대 결론에 도달한다. 하나는 누가 그 목록을 썼는지 묻고, 다른 하나는 몇 월에 배포할 수 있는지를 묻기 때문이다. 스레드는 둘 다 고칠 수 없는 것으로 둘 다에 답한다. 모두가 필요하다고 동의하는 알고리즘을 지원하는 상용 하드웨어 키가 없다. 한편 SAFE AI Act는 이 문제 전체를 새 상무부 산하 센터 밑으로 넣으려 하고, 컴퓨트 임계값은 양자화까지 닿으며 엄격 책임 조항이 붙는다. 그리고 Anthropic은 자기 모델의 수학 능력에 대한 올바른 대응이 질문을 거부하는 것이라고 정했다. 이제 능력에 대해 이견이 있는 사람은 없다. 누가 그걸 관리하는가에 이견이 있고, 오늘 제안된 답은 전부 권한 시스템이다.

**그리고 남은 희소 자원은 인증의 가격뿐이다.** AISI의 구간을 보면 오픈웨이트 중국 모델이 이제 공격적 사이버 능력에서 6개월 된 폐쇄 프런티어 모델과 맞먹고, 과제를 하나도 거부하지 않았다. 즉 이제 희소한 것은 능력이 아니라 벤치마크 그 자체다. AlphaFold Kinome이 값진 건 돌리지 말아야 할 실험을 알려주기 때문이다. Olo가 존재하는 건 한 사람이 에이전트를 데스크톱 환경의 지루한 90퍼센트에 붙였기 때문이다. bitter-lesson 글은 워크플로 계층이 전부 죽었다고 주장하고, 그 스레드 안의 반론 — 1997년 하드웨어에 2026년 엔진을 얹었으면 딥 블루를 이겼을 것 — 이 살아남는다. 탐색과 규모로 보였던 것 일부는 결국 이해였고, 이해는 토큰으로 살 수 없다.

합쳐놓으면 이 페이지는 한 가지에 대해 이상하리만치 일관된다. 오늘 실제 반응을 얻은 스토리는 전부 누군가 검증할 수 있는 주장을 달고 있다. 거래 내역 내보내기, 요청 로그, 공개된 구간이 붙은 벤치마크, 반증 가능한 예측 1억 5천만 건이 담긴 데이터베이스 공개, 문단 번호와 증언 인용이 붙은 불만. 분위기로 업보트를 받은 건 데스크톱 스크린샷과 펠리컨이었다. 나머지는 전부 영수증을 달고 왔고, 그 영수증이 핵심이다.
