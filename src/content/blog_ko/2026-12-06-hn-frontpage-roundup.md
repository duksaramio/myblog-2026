---
title: "Hacker News 프론트 페이지 라운드업 — 2026년 12월 6일"
pubDate: 2026-12-06
description: "암호 마이그레이션에 숫자가 붙었고, 중고 5G 공유기는 남의 VPN이 이미 깔린 채로 도착했으며, 200포인트를 넘긴 141개 중 109개는 이 블로그가 이미 다룬 이야기였다."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "ko"
---

PST 13시 기준으로, 순위가 매겨진 500개 항목 가운데 141개가 200포인트를 넘겼다. 그중 109개는 지난 여섯 번의 라운드업에 이미 등장했던 글이다. 새로 들어온 것은 32개다.

상위 세 개는 거의 움직이지 않았다. NSA 권고안이 2,776포인트로 6점 오르는 동안, 버핏은 2,114(+3), 아마존 Ergo는 1,829(+2)에 머물렀다. 그 아래에 깔린 이야기들은 사정이 달랐다. Anthropic과 OpenAI의 암호화 성명은 563에서 1,209로 뛰었고, "Your Attention Costs $100k"는 928에서 1,221로, Mistral Vibe는 220에서 476으로, OpenSSH의 기본 키 타입 변경은 461에서 621로 올랐다. 정상은 얼어붙어 있는데 2군이 계속 올라간다는 건, 이 페이지가 사람들이 아직 논쟁을 벌이고 있는 이야기와 이미 다 읽고 손을 뗀 이야기를 구분해서 보여주고 있다는 뜻이다.

오늘 새로 올라온 것들은 크게 네 무더기로 나뉜다. 암호화 이야기에는 이제 산수가 붙었다. 실제 보안 손실 추정치를 달고 나온 루머, OpenSSH에 하이브리드 ML-DSA를 집어넣는 커밋, 그리고 20년 묵은 데비안 버그가 실은 DKIM 바로 밑에 깔려 있었다는 사실까지. 에이전트 엔지니어링은 여전히 이 사이트에서 가장 잘 쓴 글을 뽑아낸다. 원본 이벤트 로그를 기준선으로 삼아 측정한 메모리 시스템, UI를 만들라고 시켰을 때 모델들이 흘리는 시각적 버릇들의 카탈로그, 6초짜리 반응 시간으로 프런티어 모델이 조종한 드론. 세 번째 무더기는 제도권이다. 자기 파멸 수치를 자기가 믿지 않는다는 비판을 받는 Anthropic, 광고 수익 하루치를 연 단위로 환산해버린 OpenAI CFO, 인텔의 에라타 노트. 그리고 589포인트를 받은 수건 두른 올빼미 사진 사이트가 있다. 그 모든 것에 대한 정답 같은 반응이다.

## 텐센트의 오픈 모델이 140개 미해결 수학 문제 중 65개를 풀었다 — 631 points

**631 points** · 244 comments · [hy.tencent.ai](https://hy.tencent.ai/research/hymath?langVersion=en) · [HN discussion](https://news.ycombinator.com/item?id=50784883)

텐센트 Hunyuan 팀이 연구 페이지를 하나 올렸다. 자사 시스템이 미해결 수학 문제 140개 가운데 65개를 풀었다는 주장이다. 단독 Hy4 모델이 52개를 풀었고, Hy4를 자체 멀티에이전트 정리증명 하네스인 HyProver와 짝지었을 때 13개가 더 붙었다. 그런데 랜딩 페이지는 자바스크립트 껍데기라서 브라우저가 아닌 상대에게는 열 글자밖에 안 준다. 그래서 여기 적힌 숫자는 발표문이 아니라 스레드와 링크된 결과 저장소에서 가져온 것이다.

중요한 건 보도 페이지가 아니라 첫 댓글에 있는 프레임이다. 이 모델들은 "추론"이라는 단어가 함축하는 방식으로 무언가를 푸는 게 아니다. Lean을 시행착오 피드백 루프로 돌리는 것이다. 증명을 뽑아내고, 컴파일러가 거부하게 놔두고, 토큰 예산이 버티는 한 다시 시도한다. 이번 릴리스의 주인공은 모델이 아니라 Lean과 잘 만든 하네스다. 진짜 성과이긴 한데, "오픈 모델이 수학을 한다"보다 훨씬 좁은 성과다. 문제 하나에 조직이 얼마나 많은 연산을 쑤어넣을 의향이 있는지, 그리고 그 문제가 애초에 형식화가 가능한지에 결과가 묶여 있다는 뜻이니까.

기억해둘 만한 디테일이 둘 있다. 자기 Lean 형식화 벤치마크를 돌리는 한 댓글러는 74문항 부분집합에서 Hy4-Flash가 32%, Astra 6.2가 74%라고 보고한다. 베이스 모델이 Lean은 잘 다뤄도 프런티어급은 아니라는 뜻이다. 또 다른 이는 Hy4가 800B 파라미터에 활성 50B라고 짚는다. 비교 대상으로 삼은 모델들의 3분의 1 크기다. 그리고 저장소에는 인덱스가 없다. 폴더가 65개인데, 뭐가 풀렸는지 알려면 각 폴더의 `Problem.md`를 직접 열어봐야 한다. 주장을 검증하고 싶다면, 검증은 당신이 직접 해야 한다.

## 수건에 싸인 올빼미들 — 589 points

**589 points** · 56 comments · [owlsintowels.org](https://owlsintowels.org/) · [HN discussion](https://news.ycombinator.com/item?id=50761662)

야생동물 재활사들은 올빼미를 천으로 감싼다. 새가 자기 몸을 다치게 하거나 다루는 사람을 물지 않게 하면서 무게를 재고, 치료하고, 먹이를 주기 위해서다. 누군가 그 사진들로 웹사이트를 만들었다. 사이트 전체가 그거다. 수건에 싸인 올빼미들이 격자로 늘어서 있고, 각자 이름이 붙었으며, 몇몇은 한 줄 메모가 달려 있다. Rocket, Melter of Hearts. 날개가 부러진 쏘위트올빼미. 예상대로 빳빳하게 분개한 얼굴의 흰올빼미 한 쌍.

스레드는 올빼미 이야기가 아니다. 웹사이트가 여전히 자기가 말하는 바로 그 자체일 수 있다는 것, 그리고 그게 이제 프런트페이지에 올라올 만큼 특이한 일이 됐다는 이야기다. 한 댓글러는 2021년에 이 링크가 처음 뜬 이후로 계속 저장해두고, 기분 나쁜 날을 보내는 사람들에게 보낸다고 한다. 또 다른 이는 초기 인터넷이 생각난다고 말한다. 둘 다 맞는 말이고, 둘 다 사소한 얘기가 아니다.

## 에이전트 메모리에 관한 씁쓸한 교훈 — 510 points

**510 points** · 158 comments · [hatchery.build](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory) · [HN discussion](https://news.ycombinator.com/item?id=50779419)

에이전트 런타임을 파는 Hatchery는 전용 메모리 시스템이라는 장르 전체가 실수라고 주장한다. 요약기든 그래프 스토어든 통합 파이프라인이든 마찬가지다. 에이전트에게 자기 원문 이벤트 로그에 대한 SQL과 전문 검색을 쥐어주는 쪽이 그 전부를 이긴다는 것이다. 자기 블로그에 실은 벤치마크 숫자는 무시하기 어렵다. DolphinBench에서 85.7%, 실행당 $4.73. Graphon은 84.0%에 $11.84, Mem0은 70.7%에 $96.21이다. LongMemEval V1에서는 94.6%와 92.2%가 나오고, BEAM 컨텍스트 크기 네 가지 모두에서 10M 토큰까지 앞선다. LongMemEval V2에서는 79.8%로 AgentRunbook-C의 81.2%에 뒤지는데, 그것도 그냥 트랜스크립트에 grep을 돌리는 물건이다.

이들이 내세우는 메커니즘은 압축 시점이다. 모든 메모리 시스템은 쓰기 시점에 압축한다. 무슨 질문이 들어올지 아무도 모르는 상태에서 설계한 스키마를 들고서. 원본 로그에 대한 검색은 그 결정을 질의 시점으로 미룬다. 질문이 실제로 무엇인지 알려진 순간으로. 이들은 머티리얼라이즈드 뷰, 인덱스, 불변 로그로 이어지는 3층 위계를 스케치하는데, 본질적으로 캐시 위계다. 그래서야 되돌아보면 뻔한 소리로 들린다.

의심은 논리가 아니라 벤치마크를 향해야 한다. 이 테스트들은 명시된 사실을 얼마나 잘 꺼내는지에 상을 준다. 열두 달 떨어진 두 세션이 서로 모순된다는 걸 알아차려야 정답이 나오는 경우는 시험하지 않는다. 한 댓글러가 정확히 그 반론을 편다. 그리고 먹힌다. 주장은 *고급 모델에서* 이벤트 처리가 원본 로그보다 나을 게 없다는 것인데, 그건 메모리에 대한 주장이 아니라 테스트한 분포에 대한 주장이다. 다른 하나는 스케일링 결과다. 모델이 좋아지면서 87.2%, 90.5%, 93.8%로 올라간다. 논문의 최고 증거이자 약점이다. 방법의 가치가 모델 성능을 따라간다는 뜻이고, 벤치마크를 돌리는 주체가 로그를 파는 회사이기 때문이다.

## LLM UI 냄새와 피하는 법 — 498 points

**498 points** · 234 comments · [gist.github.com](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb) · [HN discussion](https://news.ycombinator.com/item?id=50783703)

2년째 눈에 밟히던 걸 마침내 이름 붙여준 gist다. 도입부 비유는 영화에서 온다. 최악은 동기가 없는 카메라 무빙이라는 것. 모델들은 그 디지털판을 저지른다. 시차를 위한 시차, 은은하게 깔리는 보랏빛 광휘, 어딘가 뭔가 살아 있다는 걸 알리려고 깜빡이는 초록 점. 어떤 요소가 이 도구가 뭘 하는지, 사용자가 어디 있는지, 다음에 뭘 해야 하는지를 말해주지 않는다면 그건 그냥 노이즈다.

쓸모 있는 건 분류다. 냄새에 이름을 붙여야 코드 리뷰에서 걷어낼 수 있으니까. 모노스페이스 "눈썹"과 전술적 장식(모든 제목 위에 붙는 `SYSTEM / ONLINE` 라벨), 에이전트 내부 추론이 사용자에게 보이는 문구로 새어 나오는 컨텍스트 누수, 깜빡이는 배지와 가짜 텔레메트리, 보랏빛 오로라 단일문화, 카드 안에 카드가 들어간 "손톱" 카드, 과잉 이모지 장식, 그리고 저자가 스터디그룹 슬롭이라 부르는 퍼포먼스성 마케팅 문구.

원인 진단이 흥미로운 지점이다. 분포 수렴(모든 모델이 같은 shadcn 대시보드를 봤다), 평가자들이 화려한 답을 선호하기 때문에 화려함에 보상을 주는 RLHF, 캔버스 위에서 에이전트가 소리 내어 생각하면서 생기는 컨텍스트 누수. 마지막 것이 아주 구체적인 실패를 설명한다. 에이전트와 함께 뭔가를 내본 사람이라면 알아볼 그 실패다. 모델이 자기 디자인 과정을 제품에다 중계해버린다. 해법은 더 좋은 모델이 아니다. 프롬프트에 박아넣은 규칙 하나와, 지울 줄 아는 리뷰어 하나다.

## OpenBridge는 산업용 HMI 디자인 시스템이다 — 489 points

**489 points** · 111 comments · [openbridge.no](https://www.openbridge.no) · [HN discussion](https://news.ycombinator.com/item?id=50778049)

해양과 산업용 오퍼레이터 인터페이스를 위한 노르웨이 오픈 디자인 시스템이다. Figma 라이브러리, 웹 컴포넌트, 멀리서 흘깃 봐도 읽히도록 만든 아이콘 세트, 공개된 디자인 케이스들이 있다. 2017년부터 노르웨이 연구위원회와 EU 자금으로 돌아간다. 제어실 소프트웨어 디자인 표준이 자금을 받는 방법은 대략 그것뿐이다.

프런트페이지에 올라온 이유는 HMI 앞에 앉아본 사람이라면 누구나 그 문제를 알아보기 때문이다. 산업용 인터페이스는 제어 엔지니어가 만들고, 기능 체크리스트로 팔리고, 새벽 3시에 오퍼레이터가 알람 리셋을 찾을 수 있는지에 대해서는 한 마디도 하지 않는 기능 명세로 검증된다. OpenBridge는 시각 레이어에 대한 무료이면서 연구에 기반한 기준선이다. 공짜 기준선은 들리는 것보다 값어치가 크다. 리뷰어가 개인 취향이 아닌 무언가를 가리킬 수 있게 해주니까.

안 하는 쪽이 어려운 부분이다. 디자인 시스템은 오퍼레이터에게 상시 알람 400개를 퍼붓는 알람 철학을 고쳐주지 못하고, ISA-18.2 합리화를 대신하지 못하며, 규제 사업장이 전산화 시스템 검증에 필요로 하는 추적성 증거를 만들어내지도 못한다. 검증된 시스템의 UI 레이어로 취급하라. 검증 그 자체로 보지 말고. 컴포넌트도 준수성만큼만 좋다. 장갑 낀 오퍼레이터 앞에 들이밀기 전에, 스토리북에서 접근성과 키보드 내비게이션 주장을 확인하라.

## 로컬 모델, 이제 충분히 쓸 만하다 — 440 points

**440 points** · 371 comments · [potluria.com](https://www.potluria.com/blog/local-models-are-good-enough-now) · [HN discussion](https://news.ycombinator.com/item?id=50783316)

Alec Potluri는 몇 달 전 Qwen3.8-27B가 나오자 Claude 구독을 해지했다. 자기 문제 영역의 거의 모든 작업을 이 모델이 풀어준다는 게 이유였다. 이 글은 LLM을 이미 빡세게 쓰고 있고, 연산 자원을 누가 소유하느냐만 신경 쓰는 사람들을 겨냥해 일부러 범위를 좁혔다. 누구를 개심시키려는 시도는 없다.

스레드의 반박이 본문보다 낫다. 가장 많은 추천을 받은 답글은 이건 정상이 아니라는 무뚝뚝한 경고다. Qwen3.8-27B는 *크기에 비해* 인상적이고, 이 글을 읽는 사람이 개발자 한 명의 일화만 믿고 GPU를 사러 가면 안 된다는 것. 다른 댓글러는 똑같은 글이 6개월마다 나온다고 지적한다. 6월 버전은 Gemma 4 26B를 지목했다. 이게 꾸준한 발전의 증거라면 증거고, 아니면 "충분히 좋다"는 기준이 결국 당신이 마지막으로 써본 모델이라는 증거다. 그리고 아무도 답하지 못하는 경제성 반론이 남는다. 클라우드 추론은 계속 싸지는데 RAM과 GPU는 안 싸진다. 로컬이 본전을 뽑으려면 몇 년간 매일 무겁게 써야 하고, 그 하드웨어는 모델이 좋아지는 속도보다 빨리 값이 떨어진다.

방어 가능한 버전의 주장은 헤드라인보다 좁고 더 쓸모 있다. 자기 업무용 평가 세트를 만들고, 27B 모델에 쓸 만한 하네스를 붙여 그걸 통과하면 의존성 그래프에서 벤더 하나를 지운 셈이다. 이건 프라이버시와 복원력의 논거다. 아직 비용 논거는 아니다.

## 세 번째 모바일 OS가 필요하다, 그런데 아무도 못 만든다 — 436 points

**436 points** · 394 comments · [blog.ovalerio.net](https://blog.ovalerio.net/archives/3359) · [HN discussion](https://news.ycombinator.com/item?id=50776982)

Gonçalo Valério는 주력폰을 Android에서 Ubuntu Touch로 옮겼다. 주말 프로젝트일 거라 생각했는데 한 시간 만에 끝났다. 그렇게 나온 글이 10월 25일자다. 6주 된 글이 오늘 다시 떠오른 것 자체가 발견이다. 사람들은 대안이 예전보다 가까워졌고, 그러면서 여전히 가깝지 않다는 걸 계속 재발견한다.

그의 주장은 Ubuntu Touch가 준비됐다는 게 아니다. 부품은 이제 다 있고, 빠진 건 하드웨어 지원뿐이며, 그걸 공급할 수 있는 주체는 규제기관이나 국가뿐이라는 것이다. 스레드는 대체로 동의하다가 방법론에서 갈라진다. 한쪽은 수직 회사가 되어야 한다고 말한다. Apple과 Google처럼 OS와 폰을 같이 만들어야 하고, 남의 하드웨어에 얹는 방식은 절대 안 된다는 것. 다른 쪽은 부트로더와 드라이버 문제가 공학이 아니라 법률 문제라고 말한다. 지원 안 되는 기기에 postmarketOS를 올리는 건 이제 AI 어시스턴트가 드라이버 고고학을 해주는 덕에 몇 시간이면 된다고.

둘 다 같은 벽을 다른 쪽에서 설명하고 있다. 세 번째 모바일 OS는 앱이 필요하고, 앱은 사용자가 필요하고, 사용자는 하드웨어 지원이 필요하고, 하드웨어 지원은 유통을 쥔 두 회사에 맞서 베팅할 제조사가 필요하다. 이 고리는 15년째 닫혀 있고, 어떤 열정으로도 열리지 않았다. 스레드를 정직하게 읽으면 이렇다. 실제 사용자 기반을 가진 세 번째 OS는 HarmonyOS뿐이고, 그건 산업 정책이 만들어준 것이다.

## 그래, P-256은 아마 끝났다 — 397 points

**397 points** · 216 comments · [int08h.com](https://www.int08h.com/post/how-cooked-are-your-keys/) · [HN discussion](https://news.ycombinator.com/item?id=50775795)

그 주에 돌던 암호학 루머가 마침내 숫자를 얻었다. 떠도는 주장은 새 알고리즘이 *N*-bit 타원곡선 키의 보안 강도를 *N*/2비트에서 *N*/3비트로 떨어뜨린다는 것이다. 모두가 쓰는 256비트 곡선이라면 128비트가 아니라 85비트. 43비트가 날아간 건데, 로그 단위에서는 반올림 오차가 아니다.

이 글의 저자는 얼마나 심각한지 자기도 모르겠고, 무슨 일이 벌어지는지 적어둔 공개 논문도 없다고 조심스럽게 말한다. 대신 그는 그 주의 타임라인을 짜맞춘다. NSA 권고, 공동 성명, OpenSSH 커밋, 암호를 깨는 수학에서 떨어져 있으라는 연구자들에 대한 지시까지. 그리고 결론 내린다. 컨센서스는 상당한 보안 강도 저하이고, 범위는 미지다. 다른 곡선, FROST, VOPRF, BLS 서명, 페어링까지. 시나리오를 모델링하는 2부는 아직 안 썼다.

같은 날 [별도 글로](https://www.johndcook.com/blog/2026/12/05/dlp-attack/) John D. Cook이 모두가 원하는 부분을 해준다. 85비트가 실전에서 무슨 뜻인가. 깨졌다는 뜻이 아니다. 공격 비용이 대략 호수 하나를 끓이는 에너지라는 뜻이다. 그의 어림 계산 범위는 1,000만 달러에서 10억 달러고, 전용 하드웨어에 대한 가정이 답을 지배한다는 단서가 붙는다. 비트코인 연구자 Justin Drake의 말을 그는 고개 끄덕이며 인용한다. 자산이 1,000만 달러 미만이면 아직 아무 조치도 필요 없다고.

붙잡아야 할 부분은 암호학에서 "깨졌다"가 "오늘 오후에 공격 가능하다"가 아니라 "믿었던 것보다 약하다"는 뜻이라는 점이다. 마이그레이션은 비싸고, 논문을 인용하지 않는 정부 권고가 밀어붙이고 있고, 실제 숫자는 커밋을 읽은 사람들이 루머로 재구성하는 중이다. 인터넷 기반시설을 돌리는 방식으로는 이상하다. 그런데 그게 지금 벌어지는 일이다.

## Anthropic은 자기 이상에 못 미치고 있다 — 396 points

**396 points** · 276 comments · [lesswrong.com](https://www.lesswrong.com/posts/Drj97tmuiWF3e9Xya/anthropic-is-not-living-up-to-its-ideals) · [HN discussion](https://news.ycombinator.com/item?id=50777628)

Nate Soares가 11월 19일 자기 Substack으로 올린 링크포스트인데, 프런트페이지까지 2주 반이 걸렸다. 주장은 이렇다. Anthropic 경영진은 초지능이 모두를 죽일 상당한 확률이 있다고 말하면서, 그걸 빌드할 이유로 쓴다. 기차는 멈출 수 없으니 경쟁자보다 잘 모는 게 가장 안전하다는 논리다. Soares의 반박은 전제가 틀렸다는 게 아니다. 책임을 자기에게 지우는 순간, 그 안에서 가장 덜 나쁜 배우가 되는 걸로는 부족하고 상황 자체를 바꿔야 할 의무가 생긴다는 것이다.

구체적 혐의는 커뮤니케이션에 관한 것이다. 예로 든 건 Anderson Cooper와의 인터뷰에서 Dario Amodei가 AI가 모든 인간을 죽일 수 있다고 진심으로 믿느냐는 질문을 받고는, 전 직원의 동기를 공격하는 답을 한 장면이다. 그 직원은 즉시 부인했다. 이어서 일이 잘못될 확률이 "그렇게 높진 않다"고 말하는데, 본인이 밝힌 25% 추정과는 맞지 않는다. Soares는 정직한 답이 어땠을지 대조해 보여준다. 그렇다, 그리고 이것이 내가 당신 목숨에 지고 있는 위험이다.

두 가지는 깎아야 한다. Soares는 MIRI를 운영하고, MIRI는 AI 랩이 멈추거나 적어도 망신당하는 데 제도적 이해관계가 있다. 그리고 이 글은 수사에 관한 것이지 능력에 관한 게 아니다. Anthropic 모델이 남들보다 더 위험하다는 걸 보여주는 대목은 없다. 하지만 회사의 빌드 허가가 "우리가 책임 있는 쪽"이라는 데 걸려 있다면 수사가 곧 제품 전부다. CEO가 자기 확률 추정치를 다시 말하기를 거부한 공개 기록은 프레이밍이 아니라 사실이다.

## MAI Transcribe 2.5 — 392 points

**392 points** · 120 comments · [microsoft.ai](https://microsoft.ai/news/mai-transcribe-2-5/) · [HN discussion](https://news.ycombinator.com/item?id=50780836)

Microsoft의 음성 모델이 이제 한 요청에 키워드 힌트 10,000개를 처리하고, 65개 언어를 지원하며, 1시간 분량 오디오를 6초 안에 끝내고, 시간당 0.10달러를 받는다. 세일즈 포인트는 구체적으로 전문용어다. 약품명, SKU, 티커, 도로명, 제품 카탈로그. 전사 모델이 화학물질 이름을 무관한 단어 세 개로 바꿔놓는 걸 본 사람이라면 키워드 바이어싱이 왜 핵심 기능인지 알 것이다. 경쟁사보다 키워드 10배라는 주장은 검증이 너무 쉬운 종류의 숫자라, 그래서 아마 사실일 것이다.

댓글이 런칭 포스트보다 유용하다. 한 팀은 Microsoft Graph 회의 오디오를 S3로 넘겨 돌리면서, 화자 분리에서 테스트한 모든 것보다 낫다고 보고한다. 다른 이들은 글에 답이 없는 두 가지를 묻는다. 방언은 되나, 온프레미스로 돌릴 수 있나. 스위스 독일어 사용자는 방언 처리가 비즈니스 케이스 전부인데 모델이 그쪽은 검증되지 않았다고 지적한다. Whisper로 15배속 실시간 전사를 로컬에서 돌리는 팀은 오디오를 절대 클라우드로 보내지 않겠다고 한다. 그들에게 가격은 무의미하다.

이게 음성 모델의 진짜 경쟁 지형이다. 시간당 비용과 깨끗한 영어에서의 단어 오류율은 이제 결정 요인이 아닐 만큼 해결됐다. 데이터 상주성과 강한 억양 정확도가 남았다.

## OpenSSH, 하이브리드 ML-DSA-87 머지 — 387 points

**387 points** · 137 comments · [github.com](https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94) · [HN discussion](https://news.ycombinator.com/item?id=50781297)

openssh-portable 커밋 하나가 `KEY_MLDSA87_P384`와 `KEY_MLDSA87_ED25519`를 추가한다. 양자내성 ML-DSA-87 서명에 클래식 ECDSA P-384 또는 Ed25519를 짝지은 복합 키다. 새 키 파일 경로, `ssh-mldsa-eddsa.c`, 벤더링한 `libcrux-mlkem-mldsa.c`도 함께 들어온다. 이번 주 초 OpenSSH의 양자내성 페이지에서 예고한 것의 후속이고, 발표가 아니라 코드로 도착했다. 순서로는 이게 맞다.

순수 양자내성이 아니라 복합이라는 점이 이해할 만한 핵심이다. 하이브리드 서명은 양쪽 절반이 모두 검증돼야 유효하다. 그래서 새 격자 수학이 깨져도, 옛 타원곡선 수학이 깨져도 살아남는다. 이번 주 루머가 타원곡선 보안 마진이 줄었다는 것이니, 클래식 절반을 양자내성 절반과 같이 내놓는 건 만전주의적 편집증이 아니라 두 가지 실패 모드 모두에 안전한 유일한 구성이다.

비용은 실재한다. 하이브리드 키와 인증서는 훨씬 크고, 핸드셰이크 메시지도 커지고, 파일 경로가 새로 생긴다는 건 기존 키 마이그레이션이 아니라 새 키 타입이라는 뜻이다. 전사 롤아웃을 계획하는 사람은 공짜라고 가정하기 전에 패킷 크기부터 세어보라. 그리고 커밋에는 아직 릴리스 노트가 없다. 월요일에 배포할 것으로 보지 말고 방향성으로 보라.

## Apple이 홈페이지에 워런 버핏을 띄웠다 — 341 points

**341 points** · 206 comments · [apple.com](https://www.apple.com) · [HN discussion](https://news.ycombinator.com/item?id=50732263)

며칠 동안 Apple 홈페이지에는 12월 1일 96세로 세상을 떠난 워런 버핏을 추모하는 글이 걸려 있었다. 지금은 내려갔다. 아카이브 링크는 스레드에 있다. Apple은 원래 이런 걸 안 한다. 눈치챈 댓글러들이 놀란 건 감정이 아니라 그 사실 자체였다.

왜 걸렸나. 버크셔의 Apple 지분은 버핏이 공개적으로 가장 기뻐했던 투자였고, 그는 2025년에 그렇게 말했다 — 팀 쿡이 버크셔를 위해 자신이 벌어준 것보다 더 많은 돈을 벌어줬다고. 취향과 디자인으로 마케팅하는 회사가 최대 외부 주주를 첫 화면에 올렸다가 다시 내렸다. 그게 캠페인이 아니라 제스처라면 정확히 이렇게 굴어야 한다.

덜 감상적인 해석도 가능하다. Apple의 홈페이지는 인터넷에서 가장 값비싼 상업 공간이고, 그걸 며칠 내주는 건 브랜드가 무엇을 위한 존재인지에 대한 선택이다. 그리고 그건 주주를 위해서가 아니라 한 주주의 가족을 위해 하는 일이기도 하다.

## OpenAI CFO가 하루치 광고 수익을 연환산했다 — 320 points

**320 points** · 174 comments · [twitter.com](https://twitter.com/ns123abc/status/2128911006709457268) · [HN discussion](https://news.ycombinator.com/item?id=50784182)

OpenAI CFO 인터뷰 클립에서 그녀는 "30억 달러 광고 런레이트"라는 숫자가 하루치 매출을 연환산한 것이라고 설명하고, 단기적으로 그게 유지될 거라고 보지 않는다고 말한다. 이걸 시작한 WSJ 기사는 ChatGPT 광고 사업이 "최근 연환산 매출 30억 달러를 찍었다"고만 쓴다. 분모가 드러나는 곳은 그 클립이다.

공정한 해석은 — 한 댓글러도 그렇게 말한다 — 그녀가 숨기지 않고 밝혔다는 것이다. 불공정한 해석도 뻔하다. 하루를 연환산하는 건 런레이트가 아니라 단위만 편리한 전망치이고, 그걸 말하고 있는 회사는 자금 조달 한가운데 있고, 매출 목표 미달 이야기가 도는 중이다. 둘 다 사실이다. 그 숫자는 거짓말이 아니다. 인용하기 좋게 고른 숫자일 뿐이다.

스레드의 더 나은 질문은 지루한 쪽이다. 이 프레이밍이 S-1을 만나면 어떻게 되나. 회사가 상장한 뒤에 하루치 매출을 연간 런레이트라고 적었다면 그 문장은 증거자료 A가 됐을 것이다. 비상장사는 이렇게 말해도 된다. 상장사는 안 된다. 그리고 그 두 어휘 사이의 간극에 지금 AI 금융의 상당 부분이 살고 있다.

## Gaia의 네 번째 데이터 공개 — 317 points

**317 points** · 112 comments · [esa.int](https://www.esa.int/articles/about-us/directorates/science/gaia/gaia-unveils-two-billion-star-map-of-our-galaxy-and-beyond) · [HN discussion](https://news.ycombinator.com/item?id=50780204)

Gaia의 Data Release 4는 중간 프리뷰가 아니라 미션 최초의 *principal* 릴리스다. 우주선이 11년 동안 관측한 것의 절반이 들어 있다. 20억 개의 별, 위치, 운동, 그리고 은하와 그 주변에 대한 역대 최대 규모의 서베이.

기억할 숫자 두 개: 수천 개의 새로운 외계행성 후보, 그리고 휴면 블랙홀 개수가 3에서 23으로. 새로 잡힌 것들은 전부 태양질량 5배 이상이고, 뭔가를 방출해서가 아니라 동반성에 유발한 흔들림으로 찾았다. 두 개는 기록이다 — 알려진 휴면 블랙홀 중 가장 무거운 37 태양질량, 그리고 지구에서 가장 가까운 것. "외계행성 후보"는 후보다. 확인 작업은 다른 누군가의 10년이다.

이게 천문학 밖에서 중요한 이유는 Gaia가 기준계이기 때문이다. 은하 안의 모든 거리 측정이 여기에 맞춰 보정되므로, principal 릴리스 하나가 출판된 천체물리학의 상당 부분에서 오차 막대를 다시 세운다. 댓글의 논쟁이 정확히 그것이다 — 어떤 거리가 바뀌고, 어떤 논문이 이제 몇 퍼센트 틀렸는가.

## Claude에게 100달러짜리 드론을 줬다 — 312 points

**312 points** · 118 comments · [oleksgorpynich.com](https://oleksgorpynich.com/blog/claude-drone) · [HN discussion](https://news.ycombinator.com/item?id=50778976)

빌드는 의도적으로 최소다. 960×720 H.264를 30fps로 스트리밍하는 값싼 실내 드론, UDP로 초당 열 번 오는 텔레메트리, 그리고 최신 프레임을 보고 Claude가 다음 행동을 정한다. 프롬프트는 한 문장이다 — 이 방 어딘가 벽에 그림이 걸려 있으니, 이륙해서 둘러보고, 가운데에 올 때까지 움직이고, 끝내라. 안전은 하네스가 맡는다. Depth Anything V2가 프레임마다 미터 단위로 바꾸고, 충돌 가드는 뭔가에 0.35m 안으로 들어가는 이동을 거부하며, 프레임 매처는 모델이 못 찾은 걸 찾았다고 우기는 걸 막는다.

지연 숫자가 이 글의 핵심이다. 프레임에 0.5초, 뎁스 모델에 0.1초, Claude에 5.6초, 드론이 실행하는 데 2~3초. 스텝당 약 9초, 그중 대부분이 모델이다. 이건 비행 컨트롤러가 아니다. 생각하는 동안 자리를 잡고 있어야 하는 물체에게 웨이포인트를 주는 아주 느린 감독이다.

성공률은 안 나왔고 한 방에서 한 번 돌린 건 증거가 아니다. 그래서 정직한 주장은 헤드라인보다 좁다: 범용 모델 + 뎁스 추정기 + 가드레일이면, 예전엔 맞춤형 기하 연산이 잔뜩 필요했던 실내 공간 작업을 이제 시도해볼 수 있다. 댓글의 비교가 유용하다 — DARPA는 지하·실내 드론 챌린지를 수년간 돌렸고, 우승한 파이프라인은 자금이 붙은 연구 프로그램이었다. 여기선 주말과 영상 스트림이다. 똑같이 유용한 단서도 댓글에 있다: 실외에서 Depth Anything은 대략 ±10미터라, 이 글이 암시하는 비행 로봇의 미래로 넘어갈 수 있는 건 아무것도 없다.

## 취리히 로펌 창문의 크립토그램을 풀다 — 292 points

**292 points** · 52 comments · [dogatekin.com](https://www.dogatekin.com/blog/zurich-cryptogram/) · [HN discussion](https://news.ycombinator.com/item?id=50785014)

Höschgasse 트램 정류장 옆 건물 창문에 있는, 발명된 기호 여섯 패널. 사진에서 손으로 옮겨 적고 단순 치환 암호로 취급했다. 작성자는 짧은 패널을 먼저 풀었고, 그게 곧 그가 무엇을 보고 있는지 알려주는 콜로폰이었다: "취리히의 법률 전문가 실바누스와 알바누스의 명으로", 2015년. 실바누스는 *silva*, 숲, Wald. 알바누스는 *alba*, 흰, Weiss. 건물은 Walder Wyss 것이다.

나머지 다섯 패널은 오비디우스 *변신* 1권, 네 시대에 관한 대목, 89~150행으로 복호된다. *Aurea prima sata est aetas, quae vindice nullo*로 시작해 *ultima caelestum terras Astraea reliquit*로 끝난다. 로펌이 인간의 시대들에 관한 라틴어 시를 의뢰해서 암호화해 넣고, 트램 높이의 창문에 내걸었다. 그리고 누군가 공책과 인내심을 들고 지나갈 때까지 10년을 그대로 있었다.

이 글은 답보다 방법 때문에 읽을 가치가 있다. 암호문이 짧고, 알파벳이 작고, 평문이 추측 가능한 텍스트일 때 빈도 분석과 패턴 매칭이 어디까지 가는지 깔끔하게 보여주는 사례다.

## Intel의 Hyper-Threading 에라타 — 280 points

**280 points** · 130 comments · [tldrdailynews.com](https://tldrdailynews.com/news/technology/technology/intel-confirms-unfixable-hyper-threading-flaw-in-alder-raptor-and-meteor-lake-cpus-blwieqih1m) · [HN discussion](https://news.ycombinator.com/item?id=50781892)

링크된 기사는 열리지 않는다 — 애그리게이터 URL이 404다 — 그래서 이건 일을 해낸 스레드에서 쓴다. 원문은 TechPowerUp에 있고, 기록상 출처는 Intel 자체 에라타 문서다. Intel의 언어로 말하면, Hyper-Threading을 켜면 같은 코어의 다른 스레드가 특정 마이크로아키텍처 조건에서 긴 지연 명령을 실행할 때 한 논리 스레드가 명령 실행 지연을 겪을 수 있다는 것이다.

주장은 그게 전부다. 이건 에라타다. 즉 문서화된 사양 이탈이고, 문서화된 우회법(HT 끄기)이 있다. 취약점 공개가 아니다. 그 둘 사이의 간극에 헤드라인이 산다: "고칠 수 없다"는 마이크로코드 업데이트가 스케줄러의 타이밍 동작을 바꿀 수 없다는 뜻에서 맞고, "결함"은 지연이 공격 가능하다고 말하지도 않는 문장 안에서 많은 일을 하고 있다. 댓글러들이 옳은 질문을 던진다 — "특정 마이크로아키텍처 조건"이 공유 자원 사이드 채널을 뜻하느냐. 스레드에 답은 없다. 에라타가 답을 안 주니까.

영향받는 부품은 Alder Lake, Raptor Lake, Meteor Lake다. 이걸 공유·멀티테넌트 환경에서 돌리는 사람에게 완화책은 2018년부터 같았고, 처리량을 깎는다. 나머지 모두에게 이건 상기다. SMT는 항상 보안 표면을 달고 다니는 성능 트릭이었고, 벤더의 그 문서화는 공지가 아니라 에라타로 온다.

## ESLint를 Rust로 다시 쓰지 않는 이유 — 267 points

**267 points** · 255 comments · [github.com](https://github.com/eslint/eslint/discussions/21626) · [HN discussion](https://news.ycombinator.com/item?id=50773224)

Nicholas Zakas가 계속 받는 질문에 답했다. 답은 기술이 아니라 조직이다. ESLint에는 전임 메인테이너가 없었다. 가장 왕성한 팀원들이 주당 10시간 정도 넣고, 대부분은 그보다 적다. 어떤 언어로든 리라이트는 이미 가용 시간을 다 먹는 유지보수 위에 얹히는 다년 프로젝트이고, 그게 진행되는 동안 기존 제품이 계속 나가는 버전의 계획은 없다.

두 번째 이유는 누가 기여하느냐다. 팀과 기여자 파이프라인은 JavaScript 쓰는 걸 즐기는 JavaScript 개발자들이다. 빈틈을 만난 신규 기여자는 이미 쓰는 언어로 고칠 수 있고, 컨텍스트 스위치가 없다. Rust로 옮기면 그 풀이 파서를 쓸 만큼 Rust를 아는 사람으로 좁아지고, 그건 훨씬 작은 집합이며, 프로젝트 그 자체인 자원봉사자들을 떼어낸다.

뻔한 반론은 Biome과 oxlint가 있고 빠르니까 생태계가 ESLint를 우회하면 된다는 것이다. 좋다. Zakas도 그렇게 말한다. 메인테이너의 일은 언어 논쟁에서 이기는 게 아니라, 수백만 빌드가 의존하는 도구를 자원봉사 노동으로 계속 돌아가게 하는 것이다. 코드 리뷰에서 "그냥 다시 쓰자"라고 말해본 적 있는 모두에게 정직한 결론: 리라이트는 쉬운 절반이다. 인력이 전부다.

## 중고 5G 공유기가 남의 VPN에 물린 채로 도착했다 — 252 points

**252 points** · 116 comments · [blog.euhe.eu](https://blog.euhe.eu/posts/second-hand-router-backdoor/) · [HN discussion](https://news.ycombinator.com/item?id=50772179)

글쓴이는 체코 중고 장터에서 Telstra 5G Modem 2(Arcadyan AW1000 Ultra)를 사서 SSH로 들어가봤더니, 이미 Tailscale 네트워크에 가입돼 있었다. 종료 노드로 설정돼 있고, 자기 LAN — 192.168.1.0/24 — 을 서브넷 라우트로 광고하고 있었으며, 키 만료는 꺼져 있었다. 그 테일넷의 머신 이름은 `telstra-black-` 뒤에 자기 성이 붙은 형태였다. 노드는 11월 25일 13:59에 만들어졌는데, 그가 판매자에게 처음 메시지를 보낸 날이자 가격을 합의하기 하루 전이었다.

등골이 서는 건 그 타임스탬프다. 라우터는 거래가 성사되기도 전에 누군가의 테일넷으로 프로비저닝됐고, 구매자 이름이 붙었고, 구매자의 네트워크 대역을 가리켰다. 판매자가 뭐라고 해명하든, 이 기기는 곧 주인이 될 사람을 위해 준비된 것이다. 글에는 모든 인터페이스에서 열려 있는 비밀번호 없는 root 셸도 기록돼 있는데, 이건 또 다른 종류의, 더 흔한 끔찍함이다.

후속편이 더 유용하다. 2부에서는 Linux 6.12와 OpenWrt를 이 보드에 포팅한다. 중고 통신사 장비가 싼 건 모뎀이 달린 전자폐기물이기 때문이다. 펌웨어는 통신사가 출하한 그대로고, 관리자 자격증명은 한 배치에 걸쳐 공유되는 경우가 많고, 아무도 감사하지 않았다. 중고 공유기는 패킷을 라우팅할 뿐인 신뢰할 수 없는 컴퓨터로 취급하자.

## 미토콘드리아는 얼마나 뜨거운가 — 248 points

**248 points** · 99 comments · [matthewleighton.substack.com](https://matthewleighton.substack.com/p/how-hot-are-mitochondria) · [HN discussion](https://news.ycombinator.com/item?id=50716565)

2018년 한 연구팀이 MitoThermo Yellow라는 형광 프로브로 미토콘드리아 온도를 50°C로 쟀다. 세포 나머지 부분은 38°C였다. 이 프로브는 세포소기관 안에 농축되고 발광 세기로 온도를 알려준다. 말이 안 되는 주장이다. 봉투 뒷면에 대충 계산한 열전달로는 살아 있는 세포 안에서 그 정도 온도차가 나려면 8자리 수준으로 틀려야 한다. 이 불일치에는 이름이 붙어 있다. 뜨거운 미토콘드리아 역설이고, 8년째 살아남았다.

이 에세이가 내가 읽은 역설 설명 중 최고인 이유는, 대중과학 글들이 대개 건너뛰는 걸 하기 때문이다. 온도계 대신 분자로 온도를 잴 때 온도가 무슨 뜻인지 묻는다. 평형 상태의 온도 정의들은 서로 일치한다. 살아 있는 세포 속 형광 프로브는 평형이 아니고, 글쓴이의 가설은 미토콘드리아 내부의 비평형 요동 때문에 프로브가 국소 평균보다 뜨겁게 보고한다는 것이다. 온도계 쪽이 오차다.

가설로 제시된 거지 결과는 아니다. 그래도 논리는 검증 가능하고, 요동 물리는 확립돼 있으며, 발견의 틀을 바꾼다. 프로브가 과다 측정한다면 10년치 "미토콘드리아는 뜨겁다" 주장을 다시 봐야 하고, 아니라면 열전달 추정치가 아무도 설명 못 한 방식으로 틀린 것이다. 어느 쪽이든 헤드라인 숫자보다 재미있다.

## 도메인 96개가 아직도 Debian 2008년 키로 메일에 서명한다 — 235 points

**235 points** · 38 comments · [dreamstation.systems](https://dreamstation.systems/personal/dkimdebian.html) · [HN discussion](https://news.ycombinator.com/item?id=50776787)

CVE-2008-0166 뒤에 있는 Debian OpenSSL 버그는 2006년으로 거슬러 올라간다. 2년 동안 Debian의 OpenSSL 패키지는 RNG에 거의 엔트로피를 넣지 않았고, 프로세스 ID만 유일한 변동 입력으로 남았다. 아키텍처당, 키 타입당 가능한 키가 32,768개였다는 뜻이다. 키 공간은 공개 며칠 만에 전수 열거됐다. 모두 패치했다. 그걸로 끝이어야 했다.

DKIM은 완벽하게 잘못된 시점에 도착했다. RFC 4871은 2007년에 나왔고, 얼리어답터들은 2007년에 도메인 키를 만들었으며, 그중 상당수가 Debian에서 생성됐다. DKIM은 키 교체를 요구하지 않는다. 글쓴이는 Tranco 상위 100만 도메인의 DKIM DNS 레코드를 긁어서 CVE-2008-0166 키를 아직도 게시하는 도메인 96개를 찾았다. 메일을 보낸 뒤 101개에서 줄어든 숫자다. 이름은 밝히지 않았지만 주요 표준 기구와 정부 보건 부서가 포함돼 있다고 하고, 누구나 그 도메인에 대해 유효하게 서명된 메일을 위조할 수 있다고 한다.

이번 주 주제를 이보다 깔끔하게 보여주는 사례는 없다. 암호 이야기의 핵심은 양자컴퓨터가 알고리즘을 깨는 게 아니다. 생성될 때부터 약했던 키 자료가, 교체 요구가 없는 프로토콜에 배포되고, 아무도 들여다보게 강제하는 게 없어서 20년간 DNS에 남아 있는 것이다. 양자내성 서명으로의 이전도 누군가 프로토콜에 키 교체를 넣지 않으면 같은 실패 모드를 물려받는다.

## 섹션 아래, 새로 올라온 것들

- **뱀은 옆돌기를 한다** ([452 points](https://news.ycombinator.com/item?id=50722008), 77 comments, [sciencefocus.com](https://www.sciencefocus.com/news/snakes-cartwheel-footage)) — 동남아시아의 드워프 리드 스네이크는 3.7 m/s로 구른다. 자기 최고 기어 속도의 약 네 배이고, 그러면서 머리는 고정한다. 도호대학이 촬영했고, 슬로모션이 이 항목이 여기 올라온 이유다.
- **RSS는 아직 쓸 만하다** ([340 points](https://news.ycombinator.com/item?id=50778105), 122 comments, [toolbox.rss.here.now](https://toolbox.rss.here.now/)) — 리더, 동기화 서비스, 자체 호스팅 옵션을 손수 관리하는 디렉터리. 이번 주 새 항목 하나가 추가됐다. 목록 자체가 논증이다. 이 생태계는 화려하지 않지만 살아 있다.
- **움직이는 고양이가 비밀번호를 만들어주는 웹사이트** ([262 points](https://news.ycombinator.com/item?id=50773516), 78 comments, [catpassword.com](https://www.catpassword.com)) — Web Crypto API, 8~48자, 네트워크 호출 없음, 비밀번호는 탭을 벗어나지 않는다. 고양이 애니메이션이 제품이고, 난수는 제대로 됐다.
- **Open Music Theory** ([241 points](https://news.ycombinator.com/item?id=50780145), 87 comments, [viva.pressbooks.pub](https://viva.pressbooks.pub/openmusictheory/)) — Pressbooks에 올라온 무료 음악이론 교재, 내용은 전체다. 댓글은 선생님들이 이걸로 무엇을 대체했는지 설명하는 글이다.
- **Git과 SSH에 PQC를 켰더니 뭐가 깨졌나** ([215 points](https://news.ycombinator.com/item?id=50770294), 80 comments, [nordlenord.github.io](https://nordlenord.github.io/my-shared-notes/?id=f86ed9e6f4ac17225617717a5a14255f)) — JavaScript 없이는 렌더링되지 않는 공유 노트라 나는 읽지 못했다. 스레드가 현장 보고다. 키 크기, 에이전트 지원, 그리고 조용히 클래식 알고리즘으로 폴백하는 도구들.
- **의회가 암호화 메시징을 위험에 빠뜨릴 수 있다** ([213 points](https://news.ycombinator.com/item?id=50775540), 54 comments, [eff.org](https://www.eff.org/deeplinks/2026/12/congress-could-put-encrypted-messaging-risk-next-weeks-defense-vote)) — STOP CSAM Act(S.1829)에 대한 EFF 글. Hawley가 NDAA에 밀어 넣었다. 통과가 강제되는 법안은 클라이언트 사이드 스캐닝을 별도 표결 없이 통과시키는 통로다.
- **저장소는 새 공식 Heretic 커뮤니티가 관리한다** ([206 points](https://news.ycombinator.com/item?id=50724245), 30 comments, [github.com](https://github.com/Vinay-Umrethe/heretic)) — abliteration 도구의 포크가 새 보금자리를 자처한다. 프로젝트 이름을 이고 있던 개발자가 세상을 떠난 뒤다. 스레드는 누가 실제로 프로젝트를 쥐고 있는지 따지는 사람들이다.
- **스탠퍼드 강연: Knuth, Claude와 컴퓨터 프로그래밍의 예술** ([208 points](https://news.ycombinator.com/item?id=50755200), 75 comments, [youtube.com](https://www.youtube.com/watch?v=-1AajkwngqM)) — 영상이 내게는 렌더링되지 않아서, 그런 제목의 Knuth 강연이 이번 주 208점 중 가장 놀랍지 않은 208점이라는 것만 보고할 수 있다.
- **Plain Text Accounting** ([202 points](https://news.ycombinator.com/item?id=50756452), 78 comments, [plaintextaccounting.org](https://plaintextaccounting.org/)) — ledger, hledger, beancount의 허브. 버전 관리에 넣는 평문 장부. 대부분의 금융 소프트웨어가 이랬어야 했다.
- **NSA, NIST, 그리고 양자내성 암호 (2022)** ([200 points](https://news.ycombinator.com/item?id=50770896), 23 comments, [blog.cr.yp.to](https://blog.cr.yp.to/20220805-nsa.html)) — Bernstein의 2022년 글. 현재 권고안 덕에 다시 떠올랐다. NIST에 대한 NSA의 영향력이라는 그의 옛 주장이 예지력 있어 보인다.

## 아직 페이지에 있는 것들

반복 등장한 스토리 109개, 그중 77개가 3점 이상 움직였다. 나머지는 평평하다 — 프런트페이지는 이미 읽었고 넘어갔다.

| 스토리 | 이전 | 12월 6일 |
| --- | --- | --- |
| [Joint statement from Anthropic and OpenAI on recent advances in crypto](https://www.anthropic.com/news/joint-statement-cryptography) | 563 (12-05) | 1,209 (+646) |
| [Your Attention Costs $100k](https://tornikeo.com/your-attention-costs-100k/) | 928 (12-05) | 1,221 (+293) |
| [Mistral Vibe: The coding agent for chonky codebases](https://mistral.ai/products/vibe/) | 220 (12-05) | 476 (+256) |
| [OpenSSH: "switch default key type generated to ECDSA NISTP384"](https://github.com/openssh/openssh-portable/commit/5b63da24d393ec5f08ec4371e09b692fc86587a8) | 461 (12-05) | 621 (+160) |
| [Google Play Integrity locks out alternative operating systems](https://consumerrights.wiki/w/Google_Play_Integrity_locks_out_alternative_operating_systems) | 721 (12-05) | 861 (+140) |
| [Adobe Acrobat Pro 2020 perpetual license no longer supported](https://community.adobe.com/questions-9/adobe-acrobat-pro-2020-perpetual-license-won-t-active-since-today-1658778) | 233 (12-03) | 343 (+110) |
| [California to require businesses to provide customers with human suppo](https://calmatters.digitaldemocracy.org/bills/b-29278) | 595 (12-05) | 702 (+107) |
| [FreeHand](https://microsoft.github.io/FreeHand/) | 326 (12-05) | 427 (+101) |
| [Show HN: misa77 – Up to 3x faster decompression than zstd, with better](https://github.com/welcome-to-the-sunny-side/misa77/tree/main) | 233 (12-03) | 287 (+54) |
| [Intellectual Debt After Generative AI](https://www.noemamag.com/intellectual-debt-after-generative-ai/) | 673 (12-05) | 714 (+41) |
| [Why the NSA Wants You to Hurry](https://unmitigatedrisk.com/2026/12/why-the-nsa-wants-you-to-hurry/) | 222 (12-03) | 250 (+28) |
| [Agent harnesses need their eBPF](https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/) | 273 (12-03) | 299 (+26) |
| [My OpenAI Dot made a discovery without me asking](https://echo.ls/dots-cwc/) | 788 (12-05) | 811 (+23) |
| [Make Me a Million-Bench: a benchmark where AIs build companies in the ](https://andonlabs.com/evals/mmm-bench) | 257 (12-05) | 279 (+22) |
| [Did AI rediscover a cryptographic attack NSA had known since 2015?](https://an.dywa.ng/ecc.html) | 974 (12-05) | 993 (+19) |
| [CleanYourTV: Remove Ads and Bloat from Android TV and Google TV](https://cleanyour.tv) | 585 (12-05) | 604 (+19) |
| [I just heard from a reliable source that ECC P-256 was broken](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html) | 498 (12-05) | 516 (+18) |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | 1,008 (12-05) | 1,024 (+16) |
| [How to find and upgrade SSH and PGP keys using P‑256, ED25519, and Cur](https://sethmlarson.dev/how-to-find-and-upgrade-256-bit-curve-keys) | 340 (12-05) | 355 (+15) |
| [OpenSSH Post-Quantum Cryptography](https://www.openssh.org/pq.html) | 271 (12-03) | 286 (+15) |
| [Forms at U.S. banks sending hashed data, including SSNs, to X or Reddi](https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/) | 701 (12-05) | 715 (+14) |
| [Into which trinitarian heresy hath ye fallen?](https://blesswrong.com) | 575 (12-05) | 589 (+14) |
| [BetterSPICE is a free SPICE circuit simulator](https://bspicesim.com/) | 236 (12-05) | 250 (+14) |
| [Show HN: Weavon, 99.93% Pandoc in 9.3 MB of Rust, 15-50x faster, PDF w](https://github.com/weavon/weavon) | 335 (12-05) | 348 (+13) |
| [Show HN: A GUI for polishing the text your coding agent writes](https://draftmux.raine.dev/) | 224 (12-02) | 236 (+12) |
| [Rex is now available to everyone](https://www.superlogical.com/updates/rex-available-to-everyone) | 1,092 (12-05) | 1,103 (+11) |
| [I quit big tech to build with AI](https://drawsolve.com/blog/building-with-ai) | 865 (12-05) | 875 (+10) |
| [Google sent me to collections: GCP's 20-min AI alert fired 10h late ($](https://www.reddit.com/r/googlecloud/comments/1yazk1p/google_sent_me_to_collections_20min_vertex_ai/) | 610 (12-05) | 620 (+10) |
| [Richest 0.01% of Americans now hold more than in 1929](https://bsky.app/profile/steverattner.bsky.social/post/3n3txzafd7s2j) | 582 (12-05) | 592 (+10) |
| [Bacteria linked to inflammatory bowel disease identified with help fro](https://today.ucsd.edu/story/bacteria-linked-to-inflammatory-bowel-disease-identified-with-help-from-millions-of-gamers) | 375 (12-02) | 385 (+10) |
| [After a year of tinkering, my factory is finally running smoothly](https://twitter.com/Steve_Yegge/status/2127977854944288923) | 328 (12-03) | 338 (+10) |
| [The Michigan Left is a clever highway fix for cutting left-turn crashe](https://www.jalopnik.com/2329199/highway-michigan-left-turn-crashes-median-u-turn/) | 282 (12-03) | 292 (+10) |
| [Avoiding embarrassment is getting expensive](https://tornikeo.com/avoiding-embarrassment/) | 484 (12-05) | 493 (+9) |
| [Fake Meta Ads Manager apps passed App Store review; two ran as Apple's](https://husseinsaleh.com/2026/12/01/fake-meta-ads-manager-apps-pass-app-store-review-apple-ads/) | 427 (12-02) | 436 (+9) |
| [TinyGo 0.45.0](https://github.com/tinygo-org/tinygo/releases/tag/v0.45.0) | 297 (12-02) | 306 (+9) |
| [Micromorts – visualizing your chances of dying doing everyday activiti](https://hugo0.com/micromorts) | 420 (12-02) | 428 (+8) |
| [Claude still falls for old jailbreak exploits](https://spectrum.ieee.org/anthropic-ipo-security) | 398 (12-05) | 406 (+8) |
| [OpenMono: The open-source mono font](https://openmono.com/) | 364 (12-03) | 372 (+8) |
| [Michael Levin's "Platonic Space Hypothesis" aims to explain emergent b](https://www.quantamagazine.org/does-behavior-emerge-from-beyond-the-physical-world-20261130/) | 263 (12-02) | 271 (+8) |
| [The spectrum between coding and vibe coding](https://dmitryfrank.com/articles/ai_for_coding_in_2026) | 230 (12-05) | 238 (+8) |
| [Keeping HTTPS Connections Safe in Chrome](https://blog.google/security/keeping-https-connections-safe-in-chrome/) | 517 (12-05) | 524 (+7) |
| [An OS with no threads: The Actor Model](https://www.timdbg.com/posts/dbgos-actor-model/) | 351 (12-05) | 358 (+7) |
| [The Moat Is Sinking](https://sharamp.com/personal/moat/) | 331 (12-03) | 338 (+7) |
| [Laravel Go](https://github.com/laravel/go) | 294 (12-03) | 301 (+7) |
| [Squashfs: Fix a lot of AI issues and AI style issues](https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html) | 241 (12-03) | 248 (+7) |
| [Our next chapter: Thunderbird Technologies Corporation](https://blog.thunderbird.net/2026/12/our-next-chapter-thunderbird-technologies-corporation/) | 238 (12-05) | 245 (+7) |
| [GameMaker adopts Godot's AI policy, hoping to establish consistency](https://gamemaker.io/en/blog/gamemaker-ai-contributions) | 236 (12-03) | 243 (+7) |
| [Icewind Dale](https://www.filfre.net/2026/12/icewind-dale/) | 207 (12-05) | 214 (+7) |
| [NSA advises immediate transition to post-quantum cryptography](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) | 2,770 (12-05) | 2,776 (+6) |
| [Backblaze sending the names of files on B2 to an ad tracker again](https://bsky.app/profile/simon.overgrown.garden/post/3n2wkmsxzik2b) | 374 (12-03) | 380 (+6) |
| [OpenAI's matrix multiplication paper solved a harder problem in comput](https://www.newscientist.com/article/2602472-openai-solved-a-huge-problem-in-computer-science-and-didnt-even-notice/) | 238 (12-05) | 244 (+6) |
| [Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so f](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html) | 1,000 (12-05) | 1,005 (+5) |
| [Cloudflare will be fully post-quantum in 2027](https://blog.cloudflare.com/project-quantum-leap/) | 918 (12-05) | 923 (+5) |
| [OpenAI Is Struggling to Raise Capital: "Air has come out of the bubble](https://futurism.com/artificial-intelligence/openai-financial-trouble) | 367 (12-05) | 372 (+5) |
| [macOS 27.3: New "Accessibility" Permission Warning](https://wojciechkulik.pl/blog/macos-27-3-new-accessibility-permission-warning-is-beyond-ridiculous/) | 359 (12-05) | 364 (+5) |
| [OpenAI: Smooth four-dimensional Poincaré conjecture disproved [pdf]](https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf) | 251 (12-05) | 256 (+5) |
| [B.C. home suspected of hosting North Korean 'laptop farm' raided by RC](https://www.cbc.ca/news/canada/north-korea-remote-workers-home-raid-9.7432396) | 240 (12-03) | 245 (+5) |
| [Nvidia Delays Quarterly Report Due to Material Weaknesses in Internal ](https://www.wsj.com/finance/regulation/nvidia-delays-quarterly-report-due-to-material-weaknesses-in-internal-controls-4543b645) | 211 (12-05) | 216 (+5) |
| [Prelude 9B open European model](https://openeurollm.eu/blog/prelude-announcement) | 979 (12-05) | 983 (+4) |
| [How far behind are open-weight models?](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) | 819 (12-05) | 823 (+4) |
| [Unmodified 748B DeepSeek-v4.1-Flash on one RTX 4090](https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090) | 404 (12-05) | 408 (+4) |
| [HN Jobs Trends](https://hnjobs.mathieularose.com/) | 342 (12-05) | 346 (+4) |
| [Fears over OpenAI missing revenue targets prompt tech sell-off](https://www.theguardian.com/technology/2026/dec/04/openai-missing-revenue-targets-tech-sell-off) | 267 (12-05) | 271 (+4) |
| [Amber Eye: a Slay the Spire engine approaching top-level play](https://8e9f.github.io/amber_eye/) | 252 (12-03) | 256 (+4) |
| [Wax: A User-Friendly Syntax for WebAssembly](https://tarides.com/blog/2026-11-26-wax/) | 209 (12-05) | 213 (+4) |
| [Warren Buffett has died](https://www.cnbc.com/2026/12/01/warren-buffett-dies-at-age-96.html) | 2,111 (12-05) | 2,114 (+3) |
| [Don't Trust People Who Talk Like This](https://www.honest-broker.com/p/dont-trust-people-who-talk-like-this) | 1,084 (12-05) | 1,087 (+3) |
| [Anthropic and OpenAI should release their secret internal models](https://www.dwarkesh.com/p/no-internal-external-gap) | 880 (12-05) | 883 (+3) |
| [Goals don't work. Rely on your values](https://adam.ci/train/goals-do-not-work/) | 548 (12-05) | 551 (+3) |
| [Post-quantum key exchange in Tailscale v1.106](https://tailscale.com/blog/pqc-key-exchange) | 512 (12-05) | 515 (+3) |
| [NixOS 26.11](https://nixos.org/blog/announcements/2026/nixos-2611/) | 491 (12-05) | 494 (+3) |
| [How I almost found the eMudhra d=4 Private Key](https://blog.hboeck.de/archives/910-How-I-almost-found-the-eMudhra-d4-Private-Key.html) | 364 (12-05) | 367 (+3) |
| [Jensen Huang’s defiant approach during appearance before Senate commit](https://www.politico.com/news/2026/12/03/jensen-huang-senate-testimony-01192031) | 308 (12-05) | 311 (+3) |
| [Finding your ISP router's credentials](https://xetera.dev/article/finding-your-isp-routers-credentials) | 293 (12-03) | 296 (+3) |
| [Man hooks up his 1994 Jeep Cherokee to ChatGPT](https://www.thedrive.com/news/man-hooks-up-his-1994-jeep-cherokee-to-chatgpt-and-the-results-are-astounding) | 279 (12-05) | 282 (+3) |
| [Rare books destroyed in truck crash, upending Oakland man's future](https://oaklandside.org/2026/11/25/pratum-rare-books-big-rig-crash-wuum/) | 271 (12-05) | 274 (+3) |
| [I pen plotted secp256k1 (Bitcoin's elliptic curve)](https://harmonique.one/posts/i-pen-plotted-secp256k1-bitcoin-s-elliptic-curve) | 216 (12-05) | 219 (+3) |

움직인 것들을 순서대로: 공동 성명(+646), 어텐션 이코노미 글(+293), 출시 직후의 Mistral Vibe(+256), OpenSSH의 기본 키 변경(+160), Play Integrity(+140), Adobe 영구 라이선스(+110), 캘리포니아의 인간 상담 법안(+107), Microsoft FreeHand(+101).

## 스레드

**마이그레이션은 물류 문제인데, 페이지는 그것을 수학 문제처럼 다루고 있다.** NSA 권고문이 페이지 맨 위에 있고 이틀째 움직이지 않았다. 그 아래에서 벌어지는 일은 전부 장부 정리다. ML-DSA-87과 P-384를 짝지어 어느 쪽도 단독으로 하중을 받지 않게 만든 커밋, 자기 키 중 어느 것이 잘못된 곡선 위에 있는지 찾아주는 튜토리얼, 그리고 상위 100만 도메인 중 96개가 아무도 강제로 교체하지 않은 2008년 Debian 버그산 키로 아직 메일 서명을 하고 있다는 사실. 수학이 약해졌는지 어쨌는지는 모른다. 확실히 무너진 것은 키 자료가 DNS와 SSH 설정과 펌웨어 속에 무한정 살 수 있다는 가정이고, 마이그레이션이 실제로 고쳐야 하는 부분이 바로 거기다. 모두가 원하는 숫자 — 128비트 대신 85비트 — 는 커밋을 읽던 사람들이 재구성한 소문에서 나왔는데, 이 모든 걸 촉발한 문서에는 그 숫자가 없다.

**bitter lesson은 기본 아키텍처가 되었고, 이제 비판자들은 기법이 아니라 소유권을 두고 싸운다.** 원시 상태에 대한 탐색 + 모델 + 얇은 하네스: 그게 에이전트 메모리 논문이고, 깊이 모델과 충돌 방어를 붙인 드론이고, 로컬 모델 에세이고, 심지어 ESLint 논의를 뒤집어 읽은 것이기도 하다 — 프로젝트가 기여자들을 새 언어로 전환시킬 수 없으니 기법이 새 프로젝트로 옮겨가야 한다는 것. 흥미로운 이견은 이제 일반적 접근이 이기느냐가 아니다. 루프 비용을 누가 내는지, 로그를 누가 소유하는지, 벤더 자체 벤치마크를 증거로 받아들여야 하는지다. 메모리 글은 진짜 결과이자 마케팅 문서이고, 동시에 둘 다다.

**페이지 위의 모든 폭로성 이야기는 숫자와 그 분모 사이의 간극에 관한 것이다.** OpenAI의 30억 달러 광고 런레이트는 하루치를 연율화한 것으로, 공시가 아니라 클립에서 흘러나왔다. NSA 권고문은 모두가 인용하는 그 논문을 인용하지 않는다. Anthropic 경영진은 재앙 확률 25%라고 말하고는, TV 진행자가 직접 묻자 그 말을 다시 하지 않는다. Intel의 "고칠 수 없는 결함"은 특정 조건에서 한 스레드가 느려질 수 있다는 에라타다. 중고 라우터는 구매자가 사기로 하기 전에 이미 구매자 이름으로 만들어진 tailnet 키를 달고 도착했다. 어느 것도 거짓말이 아니다. 전부 헤드라인을 견디도록 설계된 참인 문장이고, 이번 주 프런트페이지를 읽는 일은 대부분 빠진 명사를 복원하는 일이었다.

그리고 타월을 두른 올빼미들 웹사이트가 589점에 있다. 이 모든 것에 대한 올바른 반응이다.
