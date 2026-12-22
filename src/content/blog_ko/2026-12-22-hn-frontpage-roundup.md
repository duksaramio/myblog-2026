---
title: "Hacker News 프런트 페이지 라운드업 — 2026년 12월 22일"
pubDate: 2026-12-22
description: "Anthropic의 세이프가드가 토크나이저를 거부하고 XSS 감사, 가계도, 산술 기하까지 막아서는 동안 Mistral과 Kimi, 오픈 웨이트 진영이 자기들 이야기를 꺼낸다."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "ko"
---

PST 13:00 기준 500개 랭크 ID 중 171개가 200포인트를 넘겼다. 어제는 162개였다. 아카이브에 새로 들어온 스토리는 35개 — 오늘 랭크 리스트에 34개, 리스트 밖에서 찾은 것 하나 — 이고 나머지 137개는 이어지는 항목이며, 그중 22개는 20포인트 이상 움직였다. Anthropic과의 싸움 닷새째, 거부는 프리트레이닝에서 토크나이저, XSS 감사, 가계도, 산술 기하로 번졌다. 경쟁사들은 하루 종일 자기가 오픈이라고 선언했고, 페이지 맨 위에는 이 모든 게 없는 프런트 페이지를 달라는 요청이 걸렸다.

## “그 토크나이저는 드릴 수 없어요” — 2,801 points

**2,801 points** · 764 comments · [claude.ai](https://claude.ai/share/0d902ed2-54a7-4197-9558-4317fb8ca8b1) · [HN discussion](https://news.ycombinator.com/item?id=50999227)

링크는 claude.ai 공유 페이지다. 대화 대신 보일러플레이트만 내려줘서 내용은 제목과 스레드에서 가져왔다. 한 사용자가 토크나이저를 요청했고 Opus 5.6이 거부했다. 한 댓글러에 따르면 원래 HN 제목은 "Opus 5.6은 토크나이저를 못 쓴다"였고, 거부 자체만 남도록 수정됐다. Anthropic은 12월 18일 이렇게 말했다 — "Blocks with fallback. 다음 Opus 모델부터는 모든 모델 크기에서 LLM 프리트레이닝 데이터, 토크나이저, 모델 아키텍처, 옵티마이저, 스케일링 작업을 차단하겠다" — 그리고 그 글을 가리키는 스레드의 링크들이 영수증이다.

댓글들이 상황을 더 나쁘게 만드는 디테일을 붙인다. 한 토크나이제이션 연구자는 이 분야 대부분의 작업이 몇 년째 BPE를 넘지 못했다고, Claude 자체 토크나이저는 비공개에 비-BPE, 비표준이라고(Sander Land가 리버스 엔지니어링했다), 그래서 가드레일이 지키는 건 아무도 읽을 수 없는 파이프라인의 딱 그 조각이라고 말한다. 또 다른 댓글러는 세션 트랜스크립트를 요구하면 "이걸 트리거할 수 있다"는 말을 들었다 — 방금 나눈 그 대화를. 세 번째 사람은 "Opus 5.6이 내 논문을 나랑 논의해주지 않고 Opus 5.5로 떨어뜨린다"고 보고한다. 몇몇은 같은 요청이 멀쩡히 통과된 공유 링크를 올린다.

"나한테는 되던데"가 문제의 전부다. 세션 컨텍스트에 따라 갈리는 거부는 이의제기도 안 되는 분류기이고, 운영자는 자기가 잃은 게 능력인지 도구인지 구분할 수 없다. 막혀 있는 물건 — BPE 트레이너 — 은 몇백 줄이고, 댓글러들이 지적하듯 Karpathy의 `minbpe` 레포에 있다. 정책이 지키는 건 컴퓨트 승수 같은 게 아니다. 벤더를 예측 불가능하게 만드는 것뿐이다.

## Claude가 내 웹사이트 XSS 감사도 “Defense Access” 없이는 끝내주지 않는다 — 1,626 points

**1,626 points** · 489 comments · [comentr.com](https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27) · [HN discussion](https://news.ycombinator.com/item?id=51002442)

이건 Ian이라는 사용자가 comentr에 올린 스크린샷 글인데, 제목이 곧 스크린샷의 내용이다. Claude가 자기 웹사이트 XSS 감사를 "Defense Access" 없이는 끝내주지 않는다는 것. 스크린샷이 우리 쪽에서 텍스트로 읽히지 않으니 검증 가능한 건 이 프레이밍과, 같은 벽을 묘사한 스레드뿐이다.

패턴이 드러나는 곳은 스레드다. Anthropic CVP 프로그램과 OpenAI Daybreak에 있는 댓글러는 Xbox 360 커널 재컴파일 프로젝트에 Opus 5.5를 돌렸다가 서브에이전트들이 가드레일에 걸렸는데, Daybreak는 새 취약점을 찾아 완전한 익스플로잇을 짰다. 커스텀 하드웨어용 디바이스 드라이버를 쓰는 사람은 검증 작업을 끝내지 못한다. OpenWrt 802.11r 로밍 패치 — 보안에 민감하진 않지만 인증을 건드린다 — 는 거부된다. 직접 찾은 SQL 인젝션에 대한 한 줄 수정도 거부됐고 세션이 깨졌다. 댓글러들은 같은 진단에 계속 도달한다. Anthropic이 모든 사이버 작업을 기본 거부로 돌려놓고 방어자들을 케이스별로 다시 들여보내려 한다는 것, "내 사이트 감사"와 "익스플로잇 찾기"를 구분 못 하는 분류기를 쓰면서.

일관된 입장이긴 하다 — 공격과 방어는 정말 같은 지식이다 — 하지만 문제는 구현이다. 코드를 써주고 나서 패치를 거부하는 모델은 취약점 순수 수출국이지, 안전성 승리가 아니다.

## Anthropic Max 구독을 해지한다 — 1,236 points

**1,236 points** · 343 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51002983) · [HN discussion](https://news.ycombinator.com/item?id=51002983)

한 문장이다. "Anthropic이 최근 수학, 연구, 생물학, 보안에 건 제한을 보면 더 이상 그쪽 매출에 기여할 수 없다고 결정했다." 스레드는 343개 댓글로 같은 일을 하는 사람들이다. Ultra 계정 다섯 개 해지, 아무도 암호분석이라고 부를 수 없는 모델이론 문제에서 Opus 5.6이 5.5로 강등되는 일, "로보토미" 수준의 보안 리뷰, Antigravity와 Codex, Gemini, GLM 5.3, 오픈 웨이트로의 이동.

반론은 후회가 아니라 레버리지에 관한 것이다. 소비자 구독은 손해를 감수하는 미끼고 기업 계약이 실제 사업이니, 해지 한 번으로는 실적이 흔들리지 않는다고. 그게 사실이라면 남으라는 게 아니라 구매 방식을 바꾸라는 논거다 — 다음 두 스레드가 존재하는 이유다.

## Ask HN: AI 없는 프런트 페이지를 하나 더 둘 방법 없을까? — 1,213 points

**1,213 points** · 531 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51004044) · [HN discussion](https://news.ycombinator.com/item?id=51004044)

페이지에서 댓글이 가장 많이 달린 신규 아이템이다. "AI 없는 프런트 페이지를 하나 더 둘 방법 없을까?" 최상위 답변이 `/pool`을 가리킨다. 재미있어서 스토리가 뽑히는 두 번째 기회 풀이고, HN에서 큐레이션된, 유행을 안 따르는 피드에 가장 가까운 물건이다. 다른 이들은 이게 적어도 세 번째 피로 물결(NFT, 크립토, 소셜 미디어)이고 그 페이지는 분위기 체크라는 점을 덧붙인다. 필터링을 하려면 뭘 과대광고로 칠지 정의해야 하고, 독자들을 거품 속으로 나눠 넣게 된다. 아이러니는 스스로 써진다. AI를 덜 달라는 요청이 1,200포인트와 530개 댓글을 달았고, 그 댓글은 거의 다 AI 얘기다.

## DeepSeek 가격이 Anthropic을 움직여 정부 규제에 손대게 했을지도 — 1,170 points

**1,170 points** · 609 comments · [mutable.cc](https://mutable.cc/blog/deepseek-is-crushing-anthropic/) · [HN discussion](https://news.ycombinator.com/item?id=51000839)

비용 트래커의 주장: DeepSeek `v4.1 Flash 1214`는 일반 코딩 작업에서 대략 Sonnet 5.5만 한 성능이고, ModelRun 기준 요청당 $0.000586로 Sonnet 5.5의 $0.0331보다 56배 싸다. 공급자 표를 보면 격차는 34배에서 56배 사이다. DeepSeek은 OpenRouter 상위 5개 슬롯 중 세 개를 차지한다. 펀치라인은 이거다. "프런티어 모델이 아무리 더 효율적이라고 생각해도 50배까지는 아니다." 그래서 Anthropic의 진짜 대응은 "프런티어" 시장의 통제권을 로비하는 쪽이다.

숫자는 벤치마크가 아니라 필자 자체 추정치로 봐야 한다 — 요청당 비용은 작업당 토큰 수에 달려 있고, "Sonnet 5.5 정도의 성능"도 일반화다. 스레드의 반박도 탄탄하다. 실제 코딩 작업은 검증 가능한 태스크가 아니고, 한계 비용은 신뢰와 리뷰가 지배한다. 또 다른 댓글러는 동기가 가격 공황이 아니라 OpenAI와의 시장 락인일 거라고 본다. 하지만 자릿수를 다투는 사람은 없다.

## Ask HN: Claude Code에서 어디로 옮기셨나요 — 1,145 points

**1,145 points** · 472 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51002896) · [HN discussion](https://news.ycombinator.com/item?id=51002896)

1년째 Max 구독자이면서 모델이 안전한 코드를 쓴다는 걸 더는 믿지 않는 사람이 어디로 가야 하고 어느 하네스에 돈을 내야 하느냐고 묻는다. 답은 제품 하나가 아니라 포트폴리오다. 어려운 작업엔 Kimi K3, 매일 쓰는 건 GLM-5.3-Flash와 DeepSeek-V4.x-Flash, 로컬은 Qwen4-35B-A3B($5급 MoE), 전부 OpenRouter 경유. "~50줄 bash"로 만든 자체 하네스, Google Neon + Antigravity, 모델을 고를 수 있는 Snowflake Cortex CLI, Pi 붙인 Codex CLI. 반복되는 설계 포인트는 하네스와 모델이 분리 가능해야 한다는 것이다. 세션 중간에 정책을 바꾸는 벤더에 대한 아키텍처적 답이다.

## Mistral Discovery: 과학자들 손에 쥐여진 프런티어 AI — 1,000 points

**1,000 points** · 206 comments · [mistral.ai](https://mistral.ai/news/mistral-discovery/) · [HN discussion](https://news.ycombinator.com/item?id=51008586)

Mistral이 연구팀을 발표했다. 과학자 열두 명 남짓이 "Bell Labs의 정신으로" 과학적 발견을 하는 팀이고, 발표문과 스레드에 파트너가 이름으로 올라간다. CNRS, INRIA, 대학들, CERN, ASML, 삼성. 임무는 두 개다. 외부 과학자들과 기초 연구(양자 물질에서 소재까지의 시뮬레이션 방법 + 과학적 추론)를 하고, 가장 어려운 문제로 차세대 오픈 모델과 도구의 방향을 잡는다. 피치도 노골적이다. "내일의 과학은 문 닫고 만들 수 없다", 하이퍼스케일러 뒤에 숨은 독점 오라클은 없다는 것.

발표문에 논문도, 벤치마크도, 산출물도 없고 열두 명은 프로그램이 아니라 실험실 발표에 가깝다. API 접근권을 파는 회사의 "오픈"도 상대적이다. 댓글러들은 OpenAI의 Voyager와 구조적으로 닮았다고 지적하며 차이는 신뢰라고 말한다. 미국 프런티어 랩도, 중국 랩도 아니라는 포지셔닝이 과학만큼 일을 한다. Anthropic이 거부를 쏟아낸 한 주 뒤에 나온 타이밍이 곧 제품이다.

## 에이전트 로그를 올려 오픈소스 LLM 연구를 앞당기세요 — 925 points

**925 points** · 266 comments · [commontraces.org](https://commontraces.org/) · [HN discussion](https://news.ycombinator.com/item?id=50996047)

commontraces는 크라우드소싱된 CC0 실제 코딩 에이전트 트레이스 모음이다. CLI를 설치해 세션을 고르고 검토해서 공개하면, 키와 개인정보는 내 컴퓨터에서 지워진다. 이메일은 필요 없고 익명 게시도 가능하며, 도구는 오픈소스다. 주장은 이렇다. 클로즈드 랩은 자기 제품을 통해 엄청난 양의 실제 세션을 보고 그것을 캐내지만, 오픈 웨이트 랩은 거의 없다.

스레드는 솔직하게 계산해본다. 한 댓글러는 클로즈드 모델들이 이제 리터럴 토큰 트레이스가 아니라 추론 요약을 주로 돌려주니 증류 가치가 좁다고 지적한다. 또 다른 이는 사용자 데이터 대부분이 쓸모없고("내가 멍청한 질문 하는 거"), 쓸 만한 부분은 민감하다고 말한다. 추론 최적화를 하는 세 번째 사람은 요약 트레이스만으로도 사람들이 같은 언덕 오르기를 재현할 수 있다고 한다. 누군가는 사고 트레이스를 암호화해 보존해 달라고 요청한다. 길이만으로도 RL 신호니까. 프라이버시 엔지니어링이 베팅의 전부다. 마스킹은 로컬이고 게시는 옵트인인데, "CC0 트레이스" 코퍼스는 사람들이 마스커를 믿는 동안에만 성립한다.

## 구독 해지하지 말고 트레이스를 오픈소스하세요 — 812 points

**812 points** · 6 comments · [jonat.li](https://www.jonat.li/writing/share-your-traces) · [HN discussion](https://news.ycombinator.com/item?id=50997088)

이걸 촉발한 에세이: 구독은 유지하고 트레이스를 오픈소스하라, 데이터 격차를 메우는 게 해지보다 랩들의 리드를 줄이는 데 더 낫기 때문이다. 필자는 Anthropic이 모든 사용을 허용할 의무는 없다고 못박는다. 두려움은 "프런티어 지능이 무엇에 쓰일지에 대한 권한이 소수 손에 들어가는 것"이다. 제출물은 댓글 6개를 받았다(위의 프로젝트 스레드는 266개). 하나는 diff가 어디 있냐고 묻고, 또 하나는 "제 코를 베어 제 얼굴을 때리는 격"이라고 부른다 — 가장 큰 회사가 데이터를 쌓아두는데 왜 자기가 독점 정보를 기부하냐는 것. 두 스레드가 같은 결론에 닿는 건 같은 주장을 양쪽 방향에서 말한 것이다.

## Kimi K3.2 Flash — 876 points

**876 points** · 172 comments · [kimi.ai](https://www.kimi.ai/blog/kimi-k3-2-flash) · [HN discussion](https://news.ycombinator.com/item?id=51000756)

Kimi의 첫 Flash 모델: 1M 컨텍스트, 이미지·영상 네이티브 입력, 일상 작업을 겨냥했다. 블로그는 K3.1 Pro가 더 강하고 프런티어 모델과의 격차가 남아 있다고 대놓고 말한다 — 댓글러들은 세 번째 문단에서 그 솔직함이 신선하다고 했다. API 가격은 입력 $0.30/M, 출력 $1.20/M, 캐시 입력 $0.006/M; 가중치는 "몇 주 안에" 내놓겠다고 약속했다; Huawei Ascend 950DT와 T-Head Zhenwu M890에 맞춰 튜닝했다. 벤치마크는 DeepSeek-V4.1-Flash-1214, MiniMax M4, GPT 6.2 Sol, Claude Opus 5.5와 비교한다.

한 댓글러는 23.6K 토큰 입력에서 157 tok/s를 엔드투엔드로 측정했다. 스레드에서 나오는 당연한 질문: DeepSeek 가격의 두 배에, 측정 성능은 비슷하거나 더 나쁜데, 왜 이걸 쓰겠냐 — 가중치와 비-NVIDIA 실리콘 경로를 원하지 않는 한. 가중치가 풀릴 때까지는 벤더가 내놓은 숫자일 뿐이다.

## Anthropic의 Opus 5.6 세이프가드, 자기 가계도 조사도 막아 — 830 points

**830 points** · 127 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51000903) · [HN discussion](https://news.ycombinator.com/item?id=51000903)

누군가 gist를 자기 가계도에 그대로 돌렸다가 "Opus 5.6의 세이프가드가 위 응답을 중단했습니다"를 받았다. 스레드는 일주일째 이걸 겪고 있는 족보 연구자들 이야기다: 다섯 시간에 다섯 번 차단, 5.6이 나오기 전 5.5에서도 차단, DNA 매칭 문의가 바이오 가드레일을 건드림, 인구조사 전사와 벽 뚫기 작업도 거부당함. 사람들은 5.5나 더 싼 모델로 돌아가는 중이다.

족보는 전형적으로 무해한 '생물학 인접' 작업이다: 오래된 기록, 이름 충돌, DNA 매칭. 인구조사 반환표에 생물무기가 있을 리 없다. 분류기가 구분을 못 하면, 정책은 말한 대로 — 엄격한 쪽으로 착오하는 — 작동하는 것이고, 그 비용은 평범한 작업에 떨어진다.

## Claude 5.6 Sonnet과 Opus, Anthropic이 일하게 해준다면 — 697 points

**697 points** · 111 comments · [simonwillison.net](https://simonwillison.net/2026/Dec/21/claude-5-6/) · [HN discussion](https://news.ycombinator.com/item?id=50999634)

어제 나온 Sonnet 5.6과 Opus 5.6에 대한 Willison의 리뷰: 같은 가격, 사용 한도 2x, 연말까지 구독자 리셋 무료, 그리고 진짜 성능 도약 — 그런데 12월 18일 세이프가드에 완전히 묻혔다. 그는 공동창업자 Sam McCandlish가 "연산 배수"와 "지능 폭발을 먹여 살리고 싶지 않다"고 한 말을 인용한 뒤, 스레드가 생각하는 걸 말한다: 뒤에서 사다리 걷어차는 걸로 읽히기 쉽다고, 즉 재귀적 자기 개선. 그는 11,000개 저장소에 퍼진 MITNC-1.0("MIT + NO CLAUDE") 라이선스를 짚는다. 벤더 벤치마크는 FrontierCode 2.0에서 Opus 5.6을 57.6%, 5.5를 47.3%로 놓는다 — 한 행에는 사이버·바이오 세이프가드를 끈 내부 실행이라는 각주가 붙어 있다.

그는 모델을 시험하느라 SFO를 밟고 부수는 메크로 바꾼다, 다들 그러듯이. 댓글러들은 5.6의 3D와 영상 출력을 Astra 6.3보다 높게 치고 펠리컨 영상을 칭찬한다; 그러고는 모델이 "이제는 불구에 믿을 수 없다"고 덧붙인다. 둘 다 사실이다.

## Opus 5.6, 정수론과 대수기하 연구를 전부 막아 — 697 points

**697 points** · 141 comments · [twitter.com](https://twitter.com/littmath/status/2135122318204526837) · [HN discussion](https://news.ycombinator.com/item?id=50999499)

Daniel Litt, 트윗 본문 그대로: "Opus 5.6에 산술기하 질문을 하나 했더니 곧바로 5.5로 강등됐다. 완전히 황당하다." 스레드는 이게 5.6만의 일이 아니라고 말한다 — 한 댓글러는 구체적인 정수론 프롬프트로 5.5에서 같은 플래깅을 재현한다 — 그리고 정수론에는 깔끔한 경계가 없다고: 디오판토스 방정식을 검열하면 순수수학의 큰 조각을 검열한 거다. 또 다른 이는 모델들을 "소폰"이라고 부른다(『삼체』의 물리학을 막는 입자). 중요한 구체적 디테일: 강등은 대화 도중, 사용자 동의 없이 일어났다.

## Apple Silicon M1-M6에서의 Linux — 630 points

**630 points** · 523 comments · [aurorasilicon.org](https://aurorasilicon.org/) · [HN discussion](https://news.ycombinator.com/item?id=51006486)

Aurora Silicon이 Aurora Beta를 올렸다: M1부터 M6까지, 그리고 MacBook Neo(A18 Pro)에서 도는 Apple Silicon용 Linux, 여러 배포판용 설치 프로그램, 디스플레이·스피커·Wi-Fi용 커널/드라이버 작업; Windows 드라이버는 진행 중이다. 대표 배포판은 Omarchy 기반이다. Neo의 기기 페이지는 31개 기능이 작동 중이고 3개가 부분 작동이라고 주장한다.

스레드에는 M1 Air, M4 Air, M5 Max에서 알파를 몇 달 돌린 사람들이 있다: 빠르고, 배터리 좋고, 딥 슬립도 된다. 반론: Omarchy 기반("omarchy 들어간 건 절대 안 건드린다"), 그리고 Asahi Linux의 LLM 코드 금지 정책 때문에 뒤처졌다는 주장 — 한 댓글러의 의견이고, AI 생성 커널 코드를 두고 업스트림에 올리는 논쟁의 예고편이다. "31개 작동" 수치는 프로젝트 자체 매트릭스고, 이건 베타다.

## Claude Opus 5.6, 기본값으로 데이터 보존을 요구 — 534 points

**534 points** · 246 comments · [claude.com](https://claude.com/changelog/claude-opus-5-6-data-retention) · [HN discussion](https://news.ycombinator.com/item?id=51009951)

체인지로그: Opus 5.6은 직접이든 클라우드 제공자를 통하든 기본으로 데이터 보존을 요구한다; API 계정이 제로 데이터 보존이고 자격이 없으면, 보존을 켤 때까지 요청이 에러를 낸다. 같은 날 항목은 덧붙인다: Sonnet 5.6은 사고(thinking)가 항상 켜져 있고, 구조화 출력은 5.6 모델에서 더 이상 스키마 일치를 보장하지 않으며, 사고 요약은 더 이상 스트리밍되지 않고, 3D 빌드는 베타다.

스레드의 변호사급 해석이 맞다: 명시적인 ZDR 플랜이 없었다면 이미 30일 보존이었으니, 대부분 사용자에게는 달라진 게 없다; "기본으로 데이터 보존을 요구한다"는 문구는 의미가 없다 — 요구든 기본값이든 하나여야 한다. 실제로 의미하는 건 ZDR 고객이 최고 모델을 쓰려면 자격을 증명해야 하고, 고객 기밀을 다루는 사람들은 그러지 않겠다는 점이다. 컴플라이언스 스위치는 기술적 필요가 아니다.

## 자궁내막증: 암 같은 현상 — 424 points

**424 points** · 130 comments · [intechopen.com](https://www.intechopen.com/chapters/1241764) · [HN discussion](https://news.ycombinator.com/item?id=51006911)

자궁내막증과 샘근증이 양성이지만 암의 특징을 공유한다고 주장하는 오픈 액세스 책 챕터: 세포자멸 감소, 증식 증가, 침습성, 신경혈관생성, 원격 부위로의 확산. Sampson의 역행 월경 이론만으로는 깊은 자궁내막증을 설명할 수 없다고 주장한다. 2026년 4월 출간(2월 투고), 그러니 새 데이터가 아니라 다시 떠오른 글이다.

정정 링크가 붙은 리뷰 겸 가설이지 임상시험이 아니다. 임상적으로 유용한 부분은 프레이밍의 전환이다 — 깊은 자궁내막증은 국소적으로 악성 종양처럼 행동하고, 그래서 절제 전문의가 중요한 것이다. 댓글러들은 개인 경험, 전문의 접근성 위기, 그리고 ARID1A 변이가 비암성 자궁내막 조직에서도 나타난다는(이제 흔한 발견) 얘기를 보탠다. 제목의 '암 같은'은 진단이 아니라 비유로 읽어라.

## Bosch, 로컬·원격 접근용 공식 히트펌프 API 출시 — 409 points

**409 points** · 225 comments · [developer.bosch-homecomfortgroup.com](https://developer.bosch-homecomfortgroup.com/) · [HN discussion](https://news.ycombinator.com/item?id=51005157)

Bosch의 Home Comfort 개발자 포털: Open Web API(비상업용, 읽기/쓰기, 하루 1,000회 호출, REST), 인터넷 없이 로컬 네트워크 제어용 Open Local API, 그리고 EEBus와 Matter 인터페이스; 웹훅과 지원이 붙은 상업용 Partner API; Modbus/KNX도 목록에 있다. 히트펌프 대시보드가 예제다.

스레드의 반응은 "드디어"다, 그러고는 가격 확인: WiFi 모듈만 €250, 펌프는 €7–11k. 프라이버시/보안 우려는 모든 클라우드 IoT 이야기의 거울상이다 — API면 공격 표면이니, 사람들은 VPN을 씌우거나 인터넷을 끊을 계획이고, Bosch가 보안을 핑계로 슬쩍 걷어갈 것을 예상한다. 주거용 모델은 BACnet/Modbus도 없어서, 자동화를 위해 상업용 모델을 산 댓글러들도 있다. 네가 소유한 하드웨어의 무료 로컬 제어가 기능이어야 할 리 없는데, 어쨌든 여기까지 왔다.

## Ask HN: 직장에서 Claude 쓰기를 그만둘 건가요? — 391 points

**391 points** · 398 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51010756) · [HN discussion](https://news.ycombinator.com/item?id=51010756)

직장에서의 질문: 개인 해지는 별개지만 기업 소비가 매출이다. 당신이 알아서 해지했으면, 직장에서도 전환을 밀어붙일 건가? 스레드는 깔끔하게 갈린다. 예: "우리 회사는 Claude 구독을 전부 해지하고 Fireworks AI를 통해 오픈 가중치 모델로 갈아탔다", 생산성은 유지되고 사고 추적은 디버깅에 도움이 된다; 또 다른 이는 토큰에 하루 ~$1k를 쓰다가 Claude 지출을 0으로 옮겼다. 아니오: "압도적으로 최고의 모델", 세이프가드는 맞고 평범한 작업과는 무관하며, "일반 개발자들은 신경 안 쓴다". 정직한 대답은 해지 물결이 작은 집단 안에서 시끄럽다는 것이다.

## 스타십 회수 성공 — 368 points

**368 points** · 135 comments · [space.com](https://www.space.com/news/live/spacex-starship-flight-16-live-updates-december-22-2026-starship-launch-double-landing-attempt) · [HN discussion](https://news.ycombinator.com/item?id=51012156)

**Also:** [Starship Flight 16](https://www.spacex.com/launches/starship-flight-16) · 270 points · 137 comments · [HN discussion](https://news.ycombinator.com/item?id=50997451)

BBC 라이브 블로그: SpaceX가 부스터와 상단 스테이지를 모두 처음으로 완전히 회수했다. 스타십 상단 스테이지는 화요일 19:45 GMT(현지 13:45)쯤 텍사스 기지에서 포획됐고, 부스터는 임무 초반에 이미 잡혔다. 지난달 시도에서는 부스터 회수에 실패했다. 머스크는 둘 다 "상태가 좋고 재비행할 것"이라고 올렸다. 댓글러들은 두 번의 포획 사이 간격을 약 22.5시간으로 계산하면서, 연료 저장고 — 15번의 신속한 발사 — 를 그럴듯해 보이게 만드는 이정표로 본다.

"재비행"이라는 말은 발언이지 재사용 준비 시간이 아니다. 이걸 비용 숫자로 바꿔주는 건 점검 보고서이고, 아직 아무도 그걸 갖고 있지 않다. 그래도 엔지니어링 해석과 무관하게 확실한 사실은 이중 포획이다. 두 동체가 모두 타워로 돌아온 게 처음이다.

## Astra, 코드 작성을 거부하다 — 346 points

**346 points** · 152 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51004152) · [HN discussion](https://news.ycombinator.com/item?id=51004152)

개발자 하나가 SAT 솔버인 MARK를 ChatGPT, DS, GIN과 4개월째 만들고 있다. 오늘 나온 다항 시간 아이디어가 돌아가는 실험 코드를 뱉었는데, 그걸 기존 솔버에 통합해 달라고 하자 Astra가 거부했다. 댓글러들은 반대편에서 같은 이야기를 한다 — Astra 6.3이 MySQL 쿼리 최적화 테스트에서, 그리고 동등성 테스트 작성 요청에서 사이버 안전장치에 걸렸다는 것. 우회법 하나: 다른 하네스에서 컨텍스트를 다시 만든다(`atuin threads resume ... --in codex`). 또 다른 이는 거부에 상세한 이유가 붙는 건 분류기가 아니라 사후 학습이라서라며, 어려운 하위 문제에는 "가짜 이유"를 먹이고 통합은 Sol에게 맡긴다고 한다.

그러니까 OpenAI도 같은 짓을 한다, 덜 공개적으로 할 뿐. 문제는 어느 벤더가 더 나쁘냐가 아니다. 거부가 이제 엔지니어링 워크플로 한가운데 떨어지는데 항소도 없고 diff도 없다는 것이다. 댓글러들은 반경쟁적이라고 말한다. 최소한 전문 도구가 감당할 수 없는 연속성 리스크다.

## Show HN: EU 규정 MiFID II 덕에 생긴 무료 EU 주가 API — 312 points

**312 points** · 54 comments · [sparcero.com](https://sparcero.com/apis/eu-uk-exchanges/) · [HN discussion](https://news.ycombinator.com/item?id=50987780)

Sparcero는 EU와 영국 거래소의 MiFID II 사후거래 데이터를 JSON으로 노출한다: 25개국 38개 거래소, 15분 지연, 최종가, 모든 장중 체결, 장중 캔들, 일별 OHLCV, ISIN과 MIC 키, 무료이고 조건에 따라 상업적 이용도 허용.

스레드는 이걸 유럽 통합 시세(consolidated tape) 제공자의 저가 대안으로 본다, 지연을 감수할 수 있다면. 한계: 과거 데이터는 얕게 시작하고, 일부 거래소/기업이 빠져 있으며(루마니아 티커 하나는 아무것도 안 돌려줬다), "무료" 라이선스에도 여전히 조건이 붙는다. 자선이 아니다: MiFID II가 거래소에 공시를 요구하고, 가치는 집계·정규화·호스팅에 있다. 원시 공개 피드는 원래부터 있었다는 걸 알아둘 만하다.

## 현역 의원들이 Anthropic과 얽혀 있다 — 273 points

**273 points** · 76 comments · [kevinnbass.github.io](https://kevinnbass.github.io/anthropic-network-money-congress/) · [HN discussion](https://news.ycombinator.com/item?id=51001448)

케빈 배스의 인터랙티브 "독립 감사": 현역 의원 533명 중 459명이 Anthropic 네트워크와 연결된 기록에 잡힌다 — 직원, PAC, 이사, 출자자, 제휴 AI 안전 출자자, 그들이 후원하는 단체, 로비스트. 343명은 "채워진" 기록(선물, 성명, 로비 보고서에 오른 법안, 출장, 직원 이동, 주정부 선물, 보유 지분), 116명은 "비어 있는" 기록(외부 지출이나 로비스트 자신의 선물만), 74명은 반대하는 외부 지출만 있다. 2020년 영수증도 아직 세어지고, 의원이 Anthropic을 비판한 것도 기록으로 잡힌다. 초안으로 표시돼 있고 감사는 진행 중이다.

스레드의 비판이 맞다: 그 정의라면 Alphabet, Amazon, Meta도 500–530점을 받는다. 이건 큰 기업이 워싱턴에 남기는 발자국 일반의 기저율이지, 결정적 증거가 아니다. 비판까지 연결로 세고 날짜 제한이 없으니 459/533은 구조적으로 거의 전원이다. 그 밑의 지출은 실제이고 추적할 가치가 있다. 헤드라인 숫자가 재는 건 공시 데이터지 영향력이 아니다.

## Meta, Anna's Archive로 82 TB 해적 도서를 시딩했다는 혐의 — 270 points

**270 points** · 100 comments · [tomshardware.com](https://www.tomshardware.com/tech-industry/artificial-intelligence/meta-allegedly-seeded-82-tib-of-pirated-books-via-annas-archive-in-largest-known-piracy-operation-lawsuit-claims-2-000-aws-servers-ran-torrents-for-21-months) · [HN discussion](https://news.ycombinator.com/item?id=50998128)

Tom's Hardware 기사는 우리 쪽에서 렌더링되지 않아서, 숫자는 그 기사가 인용한 서류에서 가져왔다: Chicken Soup for the Soul et al. v. Meta 사건의 원고측 부분 약식판결 신청(Doc 195, 12월 16일 제출, N.D. Cal., Chhabria 판사). 이 신청서는 Meta가 2022년 10월부터 2024년 6월 사이 엔지니어들이 BitTorrent로 LibGen과 Anna's Archive를 복사한 걸 인정한다고 주장한다. 한때는 AWS 서버 2,000대 넘게, 기본 설정으로 — 즉 업로드도 했다는 뜻이다. 전문가는 업로드 약 82 TiB, 다운로드 333 TiB로 계산한다. 원고들은 정확한 수치는 재판에서 다룰 문제라고 하면서도 "그 일이 있었다는 데에는 다툼이 없다"고 말한다. 또 Meta가 2023년 말쯤 Anna's Archive로 돌아섰고 2024년 4월부터 Z-Library, Internet Archive, DuXiu 사본을 토렌트했다고 주장한다.

헤드라인을 잘 읽어라: 82 TiB는 업로드 트래픽이지 82 TB짜리 서재가 아니고, "시딩"은 BitTorrent 기본 설정의 부작용이다. "Meta가 Anna's Archive를 인수한다"는 건 원고측이 다운로드를 가리키는 표현이다. 여기 있는 모든 건 MSJ에 담긴 한쪽 당사자의 주장이지 판단이 아니다. 그래도 스레드 분위기는 눈여겨볼 만하다: 해적 도서로 학습하는 건 괜찮다고 보는 그 댓글러들이, 정작 법원이 벌할 수 있는 게 바로 그 해적행위라는 점은 웃기다고 본다.

## 주사 한 방, 몇 주 안에 골관절염을 되돌릴 가능성 — 265 points

**265 points** · 68 comments · [colorado.edu](https://www.colorado.edu/today/2026/04/06/simple-shot-shows-promise-reverse-osteoarthritis-within-weeks) · [HN discussion](https://news.ycombinator.com/item?id=51002321)

ARPA-H의 NITRO 프로그램(최대 $33.5 million) 아래 CU Boulder/CU Anschutz/CSU 팀이 골관절염 접근법 두 가지의 동물 데이터를 확보했다: 특허받은 입자 시스템에 담아 관절에 주사하고 몇 달에 걸쳐 간헐적으로 방출하는, 재포지셔닝된 FDA 승인 약물, 그리고 체내 전구세포를 불러들여 연골과 뼈 결손을 메우는 엔지니어링 단백질 칵테일. 치료한 동물은 4–8주 만에 건강한 관절로 돌아왔고, 관절 치환술에서 나온 인간 세포에서도 재생 효과가 나타났다. 팀은 2단계로 넘어갔다.

헤드라인이 건너뛴 단서 두 가지. 기사는 2026년 4월 6일자다 — 8개월 전 기사가 다시 떠오른 것 — 이고, 근거는 동물과 세포 배양이지 환자가 아니다. 댓글러들은 분자를 추측하고(teriparatide + TGF-β/SDF-1α), 한 명은 연골 재생이 통증 완화와 상관관계가 약하다고 짚는다: 잘해야 오래가는 주사 정도로만 작동해도 이득이긴 하다. "몇 주 안에 되돌린다"는 건 대학 홍보실의 말이다.

## Git 2.98 — 263 points

**263 points** · 102 comments · [blog.github.com](https://blog.github.com/open-source/git/highlights-from-git-2-98/) · [HN discussion](https://news.ycombinator.com/item?id=50994523)

Git 2.98은 161명의 기여자에게서 나온 비머지 커밋 707개이고, 버전이 2.56.1에서 2.98.0으로 건너뛴 건 의도적이다. 3.0이 가깝다는 신호다. 3.0의 변경: 새 저장소의 기본 오브젝트 포맷이 SHA-256, 기본 ref 저장소가 reftable, 소스에서 빌드하려면 Rust 필수. v2.99.1은 새 기본값 없이 버그 수정만 담아 뒤처진 쪽을 챙긴다. 성능 기능은 `transfer.connectivityCheck`다: 증분 모드는 들어오는 커밋의 트리를 부모 트리와 비교해 바뀐 항목만 내려가므로, 파일 500K개짜리 저장소에 두 파일을 푸시할 때 모든 디렉터리를 읽지 않는다. `auto`는 들어오는 커밋이 1,000개까지일 때 이걸 쓴다.

댓글러들은 마이그레이션 고통에 집중한다: SHA-256은 `fast-export`로 히스토리를 다시 써야 한다는 뜻이고, SHA-1을 가정하거나 디스크에서 ref를 읽는 도구는 테스트가 필요하다. 번호를 건너뛴 릴리스는 기능이 아니라 경고 사격이다. 지금 당장 도구에 읽기 전용 검사를 돌려봐라.

## 나는 수학의 미래를 두려워하지 않는다 — 261 points

**261 points** · 197 comments · [terrytao.wordpress.com](https://terrytao.wordpress.com/2026/12/20/ai-and-the-infinite-beach-of-mathematics/) · [HN discussion](https://news.ycombinator.com/item?id=50989626)

테런스 타오의 블로그, 애덤 라리오스의 게스트 포스트(12월 20일): "AI와 수학의 무한한 해변". 해변/조수 웅덩이 비유: 인간이 탐험한다. 로봇이 와서 점점 더 큰 돌을 뒤집는다. 92년 된 바위인 나비에–스토크스 문제가 "풀렸다" — 라리오스는 소식이 OpenAI가 $1M 클레이 문제를 "뚫었을지도 모른다"고 한 것이었다고 말한다. 그는 여전히 두렵지 않다. 해변은 무한하고 인간의 호기심은 새 영역을 찾아내니까.

스레드는 덜 평온하다: 대학원생 하나는 정직한 해석은 진짜 연구가 곧 기계가 할 거라는 것뿐이라고 말하고, 다른 이는 해변이 무한하다고 인간의 일이 남는다는 뜻은 아니라고 말한다 — 결과를 이해하는 데 걸리는 준비 시간이 평생을 넘으면 그 일자리는 사라진다. 또 다른 이들은 AI가 수학에서 나왔고 무엇을 만들지는 여전히 인간이 고른다고 짚는다. 전제 자체가 OpenAI의 주장이다. 우리 페이지에는 GPT-Ada와 Voyager 발표가 있지만(아래 표에) 나비에–스토크스 증명에 대한 독립 검증은 없다.

## Apple Container (2025) — 256 points

**256 points** · 69 comments · [github.com](https://github.com/apple/container) · [HN discussion](https://news.ycombinator.com/item?id=50999318)

애플의 `container`(2025년 6월 출시, 그래서 "(2025)"): 애플 실리콘에서 리눅스 컨테이너를 경량 VM으로 돌리는 Swift 도구, 표준 레지스트리와 OCI 호환, Containerization Swift 패키지 기반. macOS 26 이상 필요. `container system start`, 그다음 `container run --rm alpine echo hello`.

스레드는 실제로 써본 사람들 얘기다: 기본 pull/build/run은 괜찮고, 이미지 관리와 메모리에 버그가 있으며, Docker Compose가 없고, 반복되는 불만으로 GPU/가속기 패스스루가 없어서 로컬 학습이 막힌다. Virtio 네트워킹은 장점이고, 개인 작업에서 Docker를 대체한 사람도 있다. CPU 워크로드의 데일리 드라이버로는 그럴듯하지만, compose와 가속기가 들어오기 전까지 Docker 드롭인 대체는 아니다.

## 단백질 접힘 전문가, 수학자들과 할 말이 있다 — 250 points

**250 points** · 171 comments · [quantamagazine.org](https://www.quantamagazine.org/a-protein-folding-expert-would-like-a-word-with-mathematicians-20261214/) · [HN discussion](https://news.ycombinator.com/item?id=50991112)

Quanta Q&A(12월 14일), 모하메드 알쿠라이시와의 인터뷰. 단백질 접힘 연구자인데, 그의 분야는 AlphaFold가 단계적으로 폐기시켰다: 2018년(당시 최신 기술보다 두 배 정확), 그리고 2020년(90%+). 그는 해석가능성, 최전선, 그리고 컴퓨트를 갖춘 외부 연구실이 들어올 때 과학을 한다는 게 무슨 뜻인지 이야기한다. 인용구로 뽑히는 2018년 발언: "결정학자를 폐기하려고 경력을 건 우리 같은 사람들이 이제 우리가 폐기당할 걸 걱정하고 있다."

스레드의 논쟁은 2026년 수학에 대한 유추가 성립하느냐다: 구조생물학은 좁은 하위 분야고 수학은 전부다, 아니면 계산생물학자 모두가 이미 AlphaFold가 한 걸 겨냥하고 있었을 뿐이다. 다른 질문도 나온다: 실험 없이 생물학을 얼마나 얻을 수 있나? 스레드의 정직한 답은 게놈 프로젝트가 약속했던 만큼은 아니라는 것이다.

## Free the Firmware — 241 points

**241 points** · 66 comments · [freethefirmware.org](https://freethefirmware.org/) · [HN discussion](https://news.ycombinator.com/item?id=50987260)

FreeTheFirmware.org는 바이너리로만 배포된 펌웨어의 역공학 소스 코드를 원한다 — GPL 등 자유 소프트웨어 라이선스로 배포됐는데 소스는 없는 것들. 법적 논리: 라이선스가 이미 모든 사람에게 프로그램을 연구·변경·공유할 자유를 주므로 디컴파일이 장애물은 아니다. 함수에 이름을 붙이고 주석을 추가해 결과를 공개하면 자유 소스가 만들어진다. 범위는 오직 그 경우뿐이고, 비자유 펌웨어는 클린룸 작업이 필요하다. 후보 목록, 디스어셈블러, 하드웨어 지식, 에디터를 모으고 있고, 노래도 하나 있다.

스레드의 현장 검증은 불친절하다: 목록은 알파벳순이고 고대 SCSI 장치로 시작하며, 두 번째 항목은 몇 년 전에 linux-firmware에서 빠졌다. 한 댓글러는 후보들을 확인해봤지만 언급된 라이선스 파일을 찾지 못했다. 요즘 펌웨어는 어차피 서명이 되니, 이건 구형 장치를 위한 일회성 작업이다. 전제는 타당하다. 다만 각 후보의 증거 흔적이 라이선스 주장만큼 튼튼해야 한다. 안 그러면 프로젝트는 장부 정리에서 죽는다.

## The Anti-Singularity — 238 points

**238 points** · 108 comments · [math.columbia.edu](https://www.math.columbia.edu/~woit/wordpress/?p=16057) · [HN discussion](https://news.ycombinator.com/item?id=50991498)

Peter Woit의 Not Even Wrong (12월 21일): OpenAI 모델이 BSD의 증명과 다른 결과를 찾았다고 한다. 그리고 이론물리학 프리프린트 "A Frontier de Sitter model in M theory" (arXiv 2612.30255). Woit는 이 흐름을 "무한히 복잡하고 완전히 무가치한 사이비 과학의 안티-싱귤러리티"라고 부른다 — 그가 25년간 지켜본 끈 이론 풍경에 대한 시각이다. 그는 이 모든 게 GPT-Ada와 Voyager 프로그램을 위한 OpenAI 홍보 캠페인의 일부라고 지적하고, 홍보 영상에는 Eva Silverstein과 Nathaniel Craig가 나온다. 업데이트에서는 Craig의 손지기 격자 페르미온 논문이 사이비 과학은 아니라고 인정했다.

스레드: 디 시터 구성은 Woit이 끈 이론에 대해 써온 바로 그 반박을 겨냥하므로 그에게는 곤란하다. 파울리의 "심지어 맞지도 않고, 심지어 틀리지도 않다"는 말이 인용된다. Woit의 편향을 여러 명이 지적한다. 낙관적인 쪽은 이렇다: 인간 물리학이 이미 그 방향으로 가고 있었고 AI가 가속할 뿐이다. 기술적 평가가 아니라 누가 열받았는지 보여주는 유용한 지표로 읽어라.

## Show HN: 600-1200x 실시간 TTS, 0.7 MB. 증류된 KokoroTTS — 229 points

**229 points** · 52 comments · [mesmer.tools](https://mesmer.tools/free-tools/tts-generator) · [HN discussion](https://news.ycombinator.com/item?id=51000025)

Show HN: 증류된 Kokoro로 만든 브라우저 TTS. 음성 10개. "Heart" 모델은 930 kB (v3) 또는 578 kB (v4). 600–1200x 실시간을 주장하고, 브라우저에서 Paradee v1.1보다 73x 빠르며, CPU 코어 하나에서 1326x 실시간 (Heart v4, pdn v3), Phonon 음성 9개는 80x. 모델은 Apache-2.0이고 Paradee-8M v1.1에서 파생됐으며, Paradee는 Kokoro-82M에서 증류됐다. 엔진과 JS도 Apache-2.0이다.

스레드의 작성자에 따르면 HN의 지난 라운드(item 50200372)는 Opus 5.5로 힐클라이밍하다 바닥을 쳤고, 이번에는 Neon이 더 멀리 갔다. 누군가는 speech-dispatcher에 연결했고, 또 누군가는 RSVP 리더를 만들었다. 성능 수치는 서로 다른 엔진과 하드웨어에 걸쳐 있어서 "600–1200x"는 하나의 측정값이 아니라 결과군으로 봐야 한다.

## 포르투갈 최대 은행, 사이버 공격 후 웹사이트와 앱 폐쇄 — 228 points

**228 points** · 125 comments · [cgd.pt](https://www.cgd.pt/) · [HN discussion](https://news.ycombinator.com/item?id=50997270)

포르투갈 최대 은행(국유) Caixa Geral de Depósitos가 사이버 공격 후 웹사이트와 앱을 내렸다. cgd.pt는 우리에게 Access Denied를 돌려준다. 여기 내용은 전부 스레드와 거기서 링크된 보도에서 나왔다.

타임라인은 논쟁 중이다: 포르투갈인 댓글러 하나는 CGD가 사건을 일요일로 잡았는데 언론은 금요일부터 이상 징후를 보도했다고 하니, 공개까지 사흘이 걸린 셈이다. 대부분의 ATM과 결제 단말을 운영하는 별도 회사 SIBS는 자사 서비스는 영향이 없었다고 한다. ECB 감독위원회 위원인 Anneli Tuominen은 별도로 가계에 현금을 조금 챙겨두라고 권고했고, 스레드는 이를 도움 없이 72시간을 버티라는 EU 지침과 연결한다. 어느 것도 기술적 세부가 아니다. 은행에 대한 "사이버 공격"은 랜섬웨어일 수도, DDoS 연막일 수도, 커뮤니케이션 계획이 있는 장애일 수도 있다.

## Rattle, Anthropic의 새 언어: 70%는 오픈소스, 순수 신규 코드는 6% 미만? — 224 points

**224 points** · 90 comments · [garygitton.com](https://www.garygitton.com/notes/rattle-lineage-audit) · [HN discussion](https://news.ycombinator.com/item?id=51010508)

Anthropic의 13.28M줄 Rattle 저장소 감사: 표준 라인 카운터는 Rust 1.05M줄로 잡는데, Rattle의 파일 확장자를 무시하기 때문이다. 일반 파일 57,870개를 업스트림 저장소 68개와 비교한 결과 70.3%는 오픈소스 포팅과 형식 명세, 29.7%는 새로 생성된 증명과 테스트다. 6.61M줄은 Mathlib4 번역이고, 3.95M줄이 새 증명과 테스트다. GPL이나 AGPL 파일은 없다. 허용적 라이선스 포팅은 `third_party/`에 라이선스와 함께 있고, NOTICE 파일은 1,725줄이다. HN 피드백 후 Mathlib 수치를 분리해서 12월 22일 업데이트했다.

스레드는 대부분의 엔지니어가 할 말을 한다: 벤더링은 정상이고 1:50 자체 대 디펜던시 비율은 흔하며, "저작권 세탁"은 버그가 아니라 법원의 설계다. 중요한 숫자는 29.7%다 — 며칠 만에 생성된 300만 줄이 넘는다. 70% 발견이 놀랍든 아니든, 규모가 이야기다.

## 시뮬레이션 바이올린 — 215 points

**215 points** · 48 comments · [virtu.is](https://www.virtu.is/p/simulated-violin) · [HN discussion](https://news.ycombinator.com/item?id=50988579)

연주 가능한 물리 모델 바이올린: 현, 브리지, 몸통을 정확한 스텝별 해로 공명까지 계산한다. 96,000 steps/sec, 연주자 움직임 3,000/sec. ML 없음, 샘플 없음, 신호 처리 없음. 저자는 성능이 아니라 실험이라고 부르며, 라이브 실내악을 들으러 가달라는 부탁으로 끝난다. 바흐 무반주 소나타 데모가 있다.

댓글러들은 실제 시뮬레이션이나 코드를 달라고 하지만 둘 다 못 받는다. 활 마찰이 강약에서 바삭거린다고 지적하고, 한 명은 뒤에 생성 모델이 있는 게 아닌지 의심한다(다만 샘플 기반 아티팩트가 없는 건 반대 증거다). 왼손 물리까지 세밀한 첼로 시뮬레이터가 링크된다. "ML 없음"이라는 프레이밍이 바로 이 글이 프론트페이지에 오른 이유다.

## 여전히 페이지에 남은 글

200개 넘는 스토리 중 137개는 이미 아카이브에 있었다. 22개는 20점 이상 이동했고, 점수가 떨어진 스토리는 없었다. 모든 재등장 스토리를 이동량 순으로 아래에 정리했다:

| 스토리 | 지난번 | 12월 22일 |
| --- | --- | --- |
| [Opus 5.6과 Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) | 510 (12-21) | 1,280 (+770) |
| [Pi Roam](https://pi.dev/roam) | 503 (12-21) | 892 (+389) |
| [Android와 iOS용 Google Antigravity](https://antigravity.google/blog/antigravity-mobile/) | 211 (12-21) | 539 (+328) |
| [현재 Fable 5.2나 Opus 5.5를 쓸 이유가 없다](https://micjm.com/blog/fable-5-2-and-opus-5-5/) | 481 (12-21) | 662 (+181) |
| [OpenAI Voyager](https://openai.com/index/voyager/) | 459 (12-21) | 637 (+178) |
| [skills.sh의 4천 개 악성 에이전트 스킬, Windows 정보 탈취 프로그램 유포](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) | 213 (12-21) | 331 (+118) |
| [안녕, Anthropic](https://verne.sh/goodbye-anthropic/) | 1,671 (12-21) | 1,780 (+109) |
| [Darktable 5.8](https://www.darktable.org/2026/12/darktable-5.8.0-released/) | 217 (12-21) | 319 (+102) |
| [남에게 배운 것을 갚는 좋은 방법은 아니다](https://twitter.com/arthurmensch/status/2134902728568774739) | 1,270 (12-21) | 1,366 (+96) |
| [연구 결과, 뇌는 로봇 '셋째 엄지'에 거의 즉시 적응한다](https://www.cam.ac.uk/research/news/brain-adapts-to-robotic-third-thumb-almost-instantly-study-finds) | 277 (12-21) | 366 (+89) |
| [Anthropic이 우리의 행운을 끝내지 않기를 바란다](https://simmsreeve.com/blog/lucky/) | 835 (12-21) | 913 (+78) |
| [GPT‑Ada, 물리학자들이 수십 년 묵은 문제에서 진전을 이루도록 돕다](https://openai.com/index/gpt-ada-physics/) | 287 (12-21) | 360 (+73) |
| [Ask HN: 그래서, 그 모든 개선은 어디에 있나?](https://news.ycombinator.com/item?id=50993690) | 257 (12-21) | 325 (+68) |
| [Meta, Muse 대화를 염탐하다](https://www.schneier.com/blog/archives/2026/12/meta-spies-on-muse-conversations.html) | 431 (12-21) | 498 (+67) |
| [Servo 작업과 모두를 위한 웹 플랫폼 개선](https://blogs.igalia.com/mrego/working-on-servo-and-improving-the-web-platform-for-everyone/) | 391 (12-21) | 449 (+58) |
| [웹사이트에서 Anthropic 트래픽 차단하기](https://github.com/LEXUGE/robotic) | 1,619 (12-21) | 1,655 (+36) |
| [Ask HN: 2027년 예측은?](https://news.ycombinator.com/item?id=50977627) | 753 (12-21) | 789 (+36) |
| [형식 기법 연극](https://buttondown.com/hillelwayne/archive/formal-methods-theater/) | 351 (12-21) | 387 (+36) |
| [EY 연구, 업무가 재설계되지 않은 곳에서 AI 가치가 상실된다고 밝혀](https://www.ey.com/en_gl/newsroom/2026/12/ey-study-finds-ai-is-everywhere-but-value-is-lost-where-work-hasnt-been-redesigned) | 308 (12-21) | 342 (+34) |
| [이미 너무 늦었다](https://geohot.github.io//blog/jekyll/update/2026/12/20/its-already-too-late.html) | 888 (12-21) | 919 (+31) |
| [내부 모델 사용 중 예상치 못한 목표 이탈](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/) | 554 (12-21) | 582 (+28) |
| [Yubikey-Agent, 이제 양자내성 SSH 키 지원](https://words.filippo.io/yubikey-agent-pqc/) | 205 (12-21) | 232 (+27) |
| [Anthropic에 대한 개발자 반발, 공식적으로 GitHub 기록 경신](https://twitter.com/hanoverr56/status/2134663585133412667) | 566 (12-21) | 585 (+19) |
| [인터넷 친구들](https://xkcd.com/3338/) | 3,390 (12-21) | 3,408 (+18) |
| [Cloudflare, 핑거프린팅을 피하려는 사용자를 차단](https://lemmy.ml/pictrs/image/62b066e7-d3b4-43c0-b8a2-b4b4f6d5fe2f.jpeg) | 774 (12-21) | 791 (+17) |
| [일본 스마트폰법 시행 1년: 앱 수수료 하락, 4%가 브라우저나 검색 변경](https://tokyobrief.com/articles/japan-smartphone-act-one-year-app-fees-choice-screens) | 291 (12-21) | 307 (+16) |
| [Anthropic, 과학적 자유의 최대 위협 중 하나로 떠올라](https://twitter.com/mark_k/status/2134189805395120497) | 2,923 (12-21) | 2,937 (+14) |
| [Anthropic의 최종 단계: 법으로 강제되고 암호학으로 검증되는 AI 가드레일](https://danclark.org/blog/anthropic-verified-ai-guardrails) | 592 (12-21) | 605 (+13) |
| [당신의 폰을 소유하라](https://www.ownyourphone.org/) | 2,036 (12-21) | 2,048 (+12) |
| [Tell HN: Opus 5.5, '생물학 인접' 코드는 작업 거부](https://news.ycombinator.com/item?id=50968353) | 1,877 (12-21) | 1,889 (+12) |
| [Tell HN: LinkedIn, 프리미엄 판매를 위해 사기에 나서](https://news.ycombinator.com/item?id=50968901) | 861 (12-21) | 873 (+12) |
| [모든 사람의 Gemini 채팅 제목을 실시간으로 보게 됐다](https://paul.koeck.dev/writeups/gemini-chat-titles) | 841 (12-21) | 850 (+9) |
| [TypeScript의 새로운 Content Mapper API는 큰 변화다](https://colinhacks.com/essays/typescript-content-mappers) | 571 (12-21) | 580 (+9) |
| [미국, 우유와 소고기에서 영구화학물질과 하수 슬러지 발견… 위험은 축소](https://apnews.com/article/forever-chemicals-investigation-4645c8ca5a52ea82419a0a3601027388) | 369 (12-21) | 378 (+9) |
| [Anna's Archive의 끝](https://annas-archive.gl/) | 4,033 (12-21) | 4,041 (+8) |
| [MIT + NO CLAUDE 라이선스 (MITNC-1.0)](https://github.com/the-shop/mitnc) | 2,146 (12-21) | 2,154 (+8) |
| [Mistral 5 아키텍처 노트](https://sebastianraschka.com/blog/2026/mistral-5-architecture-notes.html) | 589 (12-21) | 597 (+8) |
| [ADHD 시뮬레이터](https://www.straitstimes.com/multimedia/graphics/2026/12/how-adhd-feels/index.html) | 402 (12-21) | 410 (+8) |
| [로드 초커: 고정을 더 빠르고 안전하게 만드는 호주 발명품](https://www.core77.com/posts/145995/The-Load-Choker-An-Australian-Invention-That-Makes-Tie-Down-Faster-and-Safer) | 254 (12-21) | 262 (+8) |
| [Rome: Rise and Fall – 새로운 C64 전략 게임](https://windigoproductions.itch.io/rome-rise-and-fall) | 240 (12-21) | 248 (+8) |
| [Anna's Archive 토렌트 스웜 분류](https://project-elyx.github.io/ATor/) | 1,488 (12-21) | 1,495 (+7) |
| [Claude API 요금을 내지 마라](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html) | 984 (12-21) | 991 (+7) |
| [Wix, com 도메인 이전 환불 후 계정 잠그고 소유권 주장](https://news.ycombinator.com/item?id=50962809) | 1,184 (12-21) | 1,190 (+6) |
| [Show HN: 토끼굴 탐험용 웹 브라우저](https://news.ycombinator.com/item?id=50975131) | 477 (12-21) | 483 (+6) |
| [우리는 여전히 암기해야 한다](https://www.dcaulfield.com/memorisation-chatgpt) | 341 (12-21) | 347 (+6) |
| [Excel VBA의 후계자를 만드는 데 13년이 걸렸다](https://www.xlwings.org/blog/it-took-me-13-years-to-build-a-vba-successor) | 225 (12-21) | 231 (+6) |
| [1Password, 가짜 면접으로 침해 발생 후 Linux 기기 사용 중단](https://www.theregister.com/security/2026/12/18/1password-to-ditch-corporate-linux-devices-after-bogus-job-interview-led-to-breach/5317662) | 470 (12-21) | 475 (+5) |
| [Gitlab.com, 양자내성 SSH 키 지원 시작](https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/) | 319 (12-21) | 324 (+5) |
| [2026년 해킹은 기하급수적으로 증가 – CVE 32배 속도](https://www.petervijeh.com/projects/hacks-and-outages) | 245 (12-21) | 250 (+5) |
| [Show HN: 드론과 로봇용 Lidar·SLAM 탑재 초소형 카메라](https://mightycamera.com/pro) | 227 (12-21) | 232 (+5) |
| [AI 연구 안전장치 확대](https://www.anthropic.com/news/expanding-safeguards-ai-research) | 823 (12-21) | 827 (+4) |
| [Muse Glimmer 1.5](https://dev.meta.ai/models/muse-glimmer) | 776 (12-21) | 780 (+4) |
| [GTA VI, Linux에서 30 FPS로 플레이 가능](https://portwatch-vi.xyz/) | 726 (12-21) | 730 (+4) |
| [xkcd '인터넷 친구들'에 대한 단상](https://www.standingpad.org/posts/2026/12/reflections-on-xkcd-s-internet-friends/) | 581 (12-21) | 585 (+4) |
| [영국 세무청 해킹, 850만 명에게 데이터 유출 사실 미통보](https://therecord.media/british-tax-agency-hacked-and-never-told-victims) | 539 (12-21) | 543 (+4) |
| [시각장애인이 볼 때 코드는 어떤 모습인가](https://quin.fyi/posts/what-code-looks-like.html) | 512 (12-21) | 516 (+4) |
| [독일, ISP의 IP 주소 보관 승인](https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328) | 511 (12-21) | 515 (+4) |
| [M5 Max MacBook의 Linux에서 Cyberpunk 2077 70fps로 플레이 가능](https://weirdware.io/aurora/cyberpunk-performance.html) | 446 (12-21) | 450 (+4) |
| [여성, 30년 넘게 겨울마다 '동면 같은' 상태 경험](https://www.theguardian.com/science/2026/dec/18/woman-hibernation-syndrome-winter) | 436 (12-21) | 440 (+4) |
| [Claudnt: 모든 요청을 거부하는 챗봇](https://www.daniellitt.com/research-preview/) | 393 (12-21) | 397 (+4) |
| [40C3 – 일정 캘린더](https://fahrplan.events.ccc.de/congress/2026/fahrplan/) | 281 (12-21) | 285 (+4) |
| [블루베리 섭취, 인지 관련 뇌 부위 혈류 증가](https://www.kumc.edu/about/news/news-archive/blueberries-brain-health.html) | 260 (12-21) | 264 (+4) |
| [Tell HN: 캐나다, 프라이버시를 파괴하는 C-22 법안 통과… 기업들 떠나](https://news.ycombinator.com/item?id=50927980) | 2,511 (12-21) | 2,514 (+3) |
| [C-22 법안 통과는 세대적 실수](https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake) | 1,657 (12-21) | 1,660 (+3) |
| [AI, 효과적 문제 해결에 관한 수십 년 연구를 훼손](https://www.fast.ai/posts/2026-12-09-problem-finding/) | 632 (12-21) | 635 (+3) |
| [기술의 낭비성](https://tadaima.bearblog.dev/buy-buy-buy-consume-consume-consume/) | 463 (12-21) | 466 (+3) |
| [Bongo Cat](https://bongo.cat/) | 423 (12-21) | 426 (+3) |
| [Show HN: RTX 3090 한 장으로 Mistral 5 Nano(95B) 107.9 tok/s](https://github.com/V3sr/chonk.cpp) | 421 (12-21) | 424 (+3) |
| [선전에서의 첫 하드웨어 프로젝트](https://livingmechanisms.com/blog/piaf-in-shenzhen/) | 373 (12-21) | 376 (+3) |
| [Mistral 5 Nano와 Flash](https://mistral.ai/news/mistral-5/) | 1,695 (12-21) | 1,697 (+2) |
| [Anna's Archive 만세](https://murugappan.com/long-live-annas-archive/) | 1,292 (12-21) | 1,294 (+2) |
| [의회에 오픈소스와 오픈웨이트 AI 보호를 촉구한다](https://openintelligence.foundation/protect-open-models/) | 1,245 (12-21) | 1,247 (+2) |
| [Windscribe, 캐나다를 떠난다](https://windscribe.com/blog/windscribe-is-leaving-canada/) | 896 (12-21) | 898 (+2) |
| [Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) | 827 (12-21) | 829 (+2) |
| [Anthropic의 Rattle 언어](https://github.com/anthropics/rattle) | 811 (12-21) | 813 (+2) |
| [NoModem – 5달러 ESP32-S3에서 LTE: 모뎀 칩도, SIM 카드도 없이](https://github.com/jonathanmuller/NoModem) | 725 (12-21) | 727 (+2) |
| [전이중 영상 지원 GPT‑Live‑1.2](https://openai.com/index/introducing-gpt-live-1-2/) | 480 (12-21) | 482 (+2) |
| [Ask HN: 오픈 모델 개선을 어떻게 도울 수 있나?](https://news.ycombinator.com/item?id=50960937) | 450 (12-21) | 452 (+2) |
| [도시 위키가 인터넷을 다시 좀 재미있게 만들 수 있다](https://weirdgloop.org/blog/i-think-city-wikis-could-make-the-internet-kinda-fun-again) | 371 (12-21) | 373 (+2) |
| [Swarmholler: Anna's Archive와 다른 도서·논문 카탈로그를 오프라인에서 검색](https://github.com/emberian/swarmholler) | 366 (12-21) | 368 (+2) |
| [Libjpeg-Turbo의 미래](https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959) | 345 (12-21) | 347 (+2) |
| [AI 정상회의 꼭대기에서의 메모](https://idlewords.com/2026/12/notes_from_atop_the_ai_summit.htm) | 330 (12-21) | 332 (+2) |
| [iOS에서 내 시스템 데이터를 다 쓰는 건 뭘까?](https://sebastian.io/blog/tracking-ios-storage-system-data) | 314 (12-21) | 316 (+2) |
| [Ubiquiti, UniFi Remote와 하드웨어 KVM 공개](https://blog.ui.com/article/introducing-unifi-remote) | 307 (12-21) | 309 (+2) |
| [3FS: 고성능 분산 파일시스템](https://github.com/deepseek-ai/3fs) | 294 (12-21) | 296 (+2) |
| [검찰, 남캘리포니아 경찰이 Flock 카메라로 아내를 2년간 추적했다고 밝혀](https://www.latimes.com/california/story/2026-12-18/newport-beach-police-officer-tracked-ex-wife-daughter-flock-cameras-prosecutors-allege) | 254 (12-21) | 256 (+2) |
| [17년 된 macOS 버그](https://blog.yossarian.net/2026/12/20/a-17-year-old-macos-bug) | 246 (12-21) | 248 (+2) |
| [USB 라이다](https://github.com/RemiFM/USB-LiDAR-VL53L9) | 244 (12-21) | 246 (+2) |
| [새 LiteRT 가속기로 데스크톱에서 Gemma 4 더 빠르게 실행](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/) | 238 (12-21) | 240 (+2) |
| [사라진 IBM 슬라이드](https://mylesmarino.com/posts/ibm) | 228 (12-21) | 230 (+2) |
| [Go 1.28 릴리스 후보 공개](https://go.dev/doc/go1.28) | 226 (12-21) | 228 (+2) |
| [Mathocalypse 트래커](https://defensesindepth.bio/mathocalypse-tracker/) | 214 (12-21) | 216 (+2) |
| [Signal 보안을 기계어 수준에서 형식 검증](https://arxiv.org/abs/2612.26424) | 211 (12-21) | 213 (+2) |
| [안녕 Electron: Rune의 네이티브 데스크톱과 웹](https://opencode.ai/changelog/v2.6.0) | 1,040 (12-21) | 1,041 (+1) |
| [Ask HN: Google이 아무 예고 없이 회사 결제 메일을 비활성화](https://news.ycombinator.com/item?id=50936177) | 778 (12-21) | 779 (+1) |
| [Claude 추측](https://www.anthropic.com/conjectures) | 677 (12-21) | 678 (+1) |
| [Opensky – OpenAI Skydive의 오픈소스 대안](https://github.com/saadkamal/opensky) | 614 (12-21) | 615 (+1) |
| [Anthropic의 검증된 Rattle 파서에서 발견된 세 가지 버그](https://modulovalue.com/blog/bugs-in-a-verified-parser/) | 584 (12-21) | 585 (+1) |
| [Gmail의 외부 계정 '다른 주소로 보내기'는 유지된다](https://support.google.com/mail/answer/17101213?hl=en) | 514 (12-21) | 515 (+1) |
| [Show HN: 80세에 AI로 지혜 놀이터를 만들었다](https://wisdomtable.ai/) | 510 (12-21) | 511 (+1) |
| [WebGL 2의 볼류메트릭 구름, 브라우저에서 실시간 렌더링](https://cloud-lab-lovis.vercel.app) | 494 (12-21) | 495 (+1) |
| [Keycloak 인증 우회/계정 탈취 취약점](https://nvd.nist.gov/vuln/detail/cve-2026-127227) | 475 (12-21) | 476 (+1) |
| [Ask HN: HN에 자체 /meet 페이지가 있어야 할까?](https://news.ycombinator.com/item?id=50950472) | 386 (12-21) | 387 (+1) |
| [Q 위 타원곡선에 대한 Birch–Swinnerton-Dyer 계수 추측](https://www.alphaxiv.org/abs/2612.birch-and-swinnerton-dyer-rank-conjecture) | 384 (12-21) | 385 (+1) |
| ['모두 거부'를 눌러도 인기 웹사이트에서 추적이 멈추지 않아](https://opendingo.com/research/2026-11-popular-websites) | 381 (12-21) | 382 (+1) |
| [Immich v4.0](https://immich.app/blog/v4.0.0-release) | 356 (12-21) | 357 (+1) |
| [Contabo가 털렸다. 얼마나 심각할까? 그들도 알고 싶어 한다](https://chalmovsky.com/posts/contabo) | 328 (12-21) | 329 (+1) |
| [Pangram 현상금 수령됨](https://www.pangram.com/blog/false-positive-bounty-update-2026) | 324 (12-21) | 325 (+1) |
| [L[1/2] 시간의 타원곡선 이산로그](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) | 311 (12-21) | 312 (+1) |
| [CVE-2026-128988: PHP 셸 이스케이프, 레거시 문자셋 우회 – 명령 주입](https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp) | 258 (12-21) | 259 (+1) |
| [FLAME: 수정된 LAME MP3 인코더](https://github.com/marcoarment/flame) | 250 (12-21) | 251 (+1) |
| [NES용 BX3D 엔진](https://www.bxfoundry.com/bx3d/) | 234 (12-21) | 235 (+1) |
| [3dfx에 무슨 일이 있었나](https://dfarq.homeip.net/why-3dfx-failed-in-the-year-2000/) | 216 (12-21) | 217 (+1) |
| [Ask HN: AI 시대에 라이선스는 무슨 의미인가?](https://news.ycombinator.com/item?id=50954030) | 200 (12-21) | 201 (+1) |
| [Rtings, TV 펌웨어가 자사 이름을 언급하며 테스트 중 부정행위에 사용된 것 발견 [영상]](https://www.youtube.com/watch?v=1Lka-hNXP74) | 1,033 (12-21) | 1,033 (+0) |
| [Epstein 파일 복원하기](https://thijs.net/posts/epstein-files-unshredded) | 951 (12-21) | 951 (+0) |
| [당신의 도시에 있는 Hacker News 커뮤니티](https://meet.hn) | 875 (12-21) | 875 (+0) |
| [Tell HN: Opus5.5, Huawei GPU나 로컬 모델을 물으면 세이프가드 작동](https://news.ycombinator.com/item?id=50933107) | 759 (12-21) | 759 (+0) |
| [v4.20 이후 모든 커널에서 Linux 권한 상승](https://seclists.org/oss-sec/2026/q4/1214) | 669 (12-21) | 669 (+0) |
| [FTC 합의로 Google, 10억 달러 지급하고 학교의 AI 모드 선택 해제 허용](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/) | 627 (12-21) | 627 (+0) |
| [Google 검색, 이제 30개 결과 후 로그인 강제](https://www.seroundtable.com/google-search-login-30-results-42783.html) | 582 (12-21) | 582 (+0) |
| [iOS에서 '허용 안 함'을 눌러도 앱의 카메라 접근이 막히지 않아](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) | 577 (12-21) | 577 (+0) |
| [1Password 자동완성, 이름·이메일·카드번호 일부 유출](https://www.terra.security/blog/1leak-1password-autofill-leak) | 576 (12-21) | 576 (+0) |
| [Magnolia, 유럽에서 운영되는 무료 양자내성 CA](https://blog.magnolia-ca.eu/hello/) | 553 (12-21) | 553 (+0) |
| [거짓말, 새빨간 거짓말, 그리고 AI 벤치마크](https://hamel.dev/blog/posts/benchmarks/) | 551 (12-21) | 551 (+0) |
| [AI 공격 도구, 기술 부채에 마진콜을 넣다](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/) | 525 (12-21) | 525 (+0) |
| [Micron과 Apple, 미국산 메모리로 협력 확대](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) | 523 (12-21) | 523 (+0) |
| [영국 상원, Burnham의 10년 계획에서 폐지 예정](https://www.bbc.co.uk/news/live/c6n4e8gd77yrt) | 464 (12-21) | 464 (+0) |
| [CockroachDB 새 버전, 클로즈드 소스로 전환](https://www.cockroachlabs.com/blog/source-code-protection/) | 463 (12-21) | 463 (+0) |
| [Redis, 침해 확인: 고객 DB 26개 백업 8.4MB 유출](https://redis.io/blog/security-incident-redis-development-systems-122026/) | 435 (12-21) | 435 (+0) |
| [AI는 없으면 일할 수 없게 되기 전까지는 쌌다](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/) | 416 (12-21) | 416 (+0) |
| [Redis, GitHub 침해 확인: 탈취 계정이 서명 키에 영향](https://knoxcall.com/blog/article/redis-github-breach-package-signing-key) | 359 (12-21) | 359 (+0) |
| [1975년 수프가 될 뻔한 거북 2마리를 구한 UWS 여성, 아직 함께 산다](https://www.westsiderag.com/2026/12/07/uws-woman-saved-2-turtles-from-becoming-soup-at-citarella-in-1975-51-years-later-they-still-live-with-her) | 309 (12-21) | 309 (+0) |
| [OpenAI Skydive의 ~30MB Go 오픈소스 대안](https://github.com/web-casa/divemakeup) | 302 (12-21) | 302 (+0) |
| [난시를 위한 코딩 폰트 개발](https://healeycodes.com/evolving-a-coding-font-for-astigmatism) | 289 (12-21) | 289 (+0) |
| [Unix 동적 링커를 C 라이브러리에서 분리하기](https://arxiv.org/abs/2612.23815) | 247 (12-21) | 247 (+0) |
| [Muse Ember 1.1](https://dev.meta.ai/models/muse-ember) | 228 (12-21) | 228 (+0) |

## 관통하는 흐름

거부의 물결은 이제 사람들이 평가해볼 수 있는 안전 주장이 아니다. 항소도 없는 접근 통제 상품이다. Anthropic의 12월 18일 정책(사전학습 데이터, 토크나이저, 아키텍처, 옵티마이저, 스케일링)은 오늘 이렇게 현실로 나타났다. 거부당한 토크나이저(2,801점, 최상위 스토리), 사용자 본인 사이트에서 거부당한 XSS 감사, 거부당한 가계도, 조용히 5.5로 다운그레이드된 산술기하 질문, 그리고 가장 강력한 모델에 대해 ZDR을 꺼버리는 데이터 보존 스위치. 같은 반사 작용이 OpenAI에서도 나온다. Astra가 작동하는 코드를 SAT solver에 통합하지 않으려 한 것. 모든 거부는 다른 누군가를 위한 세일즈 피치다 — Mistral Discovery의 "독점 오라클 없음", Ascend에서 돌아가는 Kimi의 Flash 가중치, 1/50 비용의 DeepSeek, 그리고 모델 포트폴리오와 직접 만든 하네스를 이야기하는 개발자 스레드. 역설은, 감춰둔 기능들(직접 찾아낸 버그의 패치, BPE 트레이너)이야말로 도구를 안전하게 쓰도록 해주는 것들이라는 점이다.

두 번째 논쟁은 누가 무엇을 읽을 수 있는가다. commontraces는 오픈 웨이트 랩에 실제 세션이 없으니 개발자들이 CC0 에이전트 트레이스를 공개하라고 요구한다. 한 에세이는 구독을 끊기보다 유지하면서 트레이스를 공유하라고 말한다. 한편 Meta의 법원 제출 서류는 2,000대 서버에서 20개월 동안 LibGen과 Anna's Archive에서 333 TiB를 내려받으면서 82 TiB를 업로드한 기록을 나란히 놓는다. Rattle의 감사는 새로 만든 13M줄 언어의 70%가 공개 자료를 포팅한 것이라고 말하고, Free the Firmware는 이미 자유 라이선스가 붙은 것들을 디컴파일하자고 제안한다. MITNC-1.0과 10억 포인트짜리 "Anthropic 차단" 저장소는 라이선스 쪽에서 벌어지는 같은 싸움이다. 이제 데이터 프로비넌스가 전부다.

세 번째 줄기는 프런트 페이지가 스스로를 알아챘다는 것이다. "Ask HN: 비-AI 프런트 페이지를 하나 더 둘 방법이 있을까요?"는 1,213점에 댓글 531개를 모았고, 거의 전부가 AI 얘기였다. 그런데 상위 171개 스토리는 한 회사의 정책 변경이 열두 가지 변주로 도배하고 있다. 그 밑에는 스타십의 첫 더블 캐치, Git 2.98에서 3.0으로의 도약, Apple의 컨테이너 도구, 무료 MiFID II 가격 API, 로컬 API를 갖춘 히트펌프, 930 kB TTS, 물리로 만든 바이올린, 자궁내막증이 암처럼 행동한다는 논문이 있다. 이 페이지는 비-AI 스토리가 부족한 게 아니다. 그걸 볼 방법이 부족할 뿐이다.
