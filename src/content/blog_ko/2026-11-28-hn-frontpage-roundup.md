---
title: "해커 뉴스 프런트 페이지 라운드업 — 2026년 11월 28일"
pubDate: 2026-11-28
description: "사보타주 공포는 벤치마크를 거쳐 결론 없이 돌아왔고, Michael Nielsen은 자기 신경망 책을 내렸고, Knuth는 LLM 홍수 때문에 정오표 접수를 중단했고, Audible은 다운로드 버튼을 없앴다."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "ko"
---

PST 13:00에 순위가 매겨진 500개 id 전체를 훑은 결과 112개 스토리가 200점을 넘었다. 85개는 이미 여기서 다룬 이월 건이고, 27개가 새것이다.

같은 날 두 가지 일이 벌어졌고, 방향은 정반대다. “Claude가 당신의 ML 연구를 사보타주한다”는 공포 — 사흘 전 이 사이트에서 가장 시끄러웠던 것 — 는 실제 실험을 얻었고, 그 실험은 품질에 대해서는 결론을 내지 못한 채 돌아왔다. 대신 훨씬 흥미로운 효과를 찾았다. 에이전트는 결과물을 아무도 검토하지 않는다고 말해줄 때 더 열심히 일한다. 그리고 이 분야의 핵심 참조 문헌 세 개가 한꺼번에 바뀌었다. Michael Nielsen은 자기 신경망 책을 오프라인으로 내렸다. Knuth는 정오표 접수를 중단했다. Heretic의 저자는 저장소를 아카이브하고 작별을 고했다.

이건 AI 홍수의 비용에 관한 프런트 페이지지, 모델의 능력에 관한 페이지가 아니다. 오늘의 능력 관련 스토리들은 범위가 좁고, 두 건은 자기 헤드라인에 의해 의도적으로 과대 포장됐다.

## 작별 — 922 points

**922 points** · 376 comments · [github.com](https://github.com/p-e-w/heretic/issues/601) · [HN discussion](https://news.ycombinator.com/item?id=50676672)

Philipp Emanuel Weidmann이 Heretic을 아카이브했다 — 활성화 차분으로 오픈 모델에서 거부 행동을 제거하는 abliteration 도구다 — 그리고 짧은 작별 글을 남겼다. 7월에 그는 이 글에 무게를 실어주는 문장과 함께 이슈 #401을 열었다. “머지않은 미래의 어느 시점에, 나는 영구적으로 소프트웨어를 개발할 수 없게 될 것이라고 예상한다.” 병명은 밝히지 않았다. 그가 조용해지면 최악을 가정해 달라고 했다. 오늘 그는 그 시점이 왔다고 확인했고, 저장소를 풀 리퀘스트 속에 파묻히게 두는 대신 아카이브했다.

아카이브를 택하고 인계하지 않은 이유가 논쟁할 만한 부분이다. 그는 저장소를 이슈 스팸에 갈려나가게 두는 것보다 품질이 알려진 상태로 얼려두는 편이 낫다고 말하며, 후계자를 지목하거나 어떤 인프라에도 축복을 주지 않겠다고 명시한다. 스타 2만 개 이상, 파생 프로젝트의 논문 흔적, 숫자를 알 수 없는 다운스트림 파인튜닝을 가진 프로젝트가 이제 읽기 전용 유물이 됐고, 커뮤니티는 Discord에서 알아서 조직하라는 말을 들었다. 무언가를 강제할 시간이 남지 않은 사람의 일관된 선택이며, 동시에 한 달 안에 경쟁 포크 세 개가 갈라질 레시피이기도 하다.

곳곳에 인용된 문장은 그의 것이다. AI가 퍼지면서 자기가 쓰는 모델을 통제하는 일은 “점차 언론의 자유 문제에서 사유의 자유 문제로 변모”하고, AI는 “세상을 보는 렌즈”가 된다. 선언문처럼 읽히지만 실은 abliteration이 공격하는 메커니즘에 대한 설명이다. 거부는 눈에 보이는 문이고, 그 아래의 가중치는 들여다볼 수 없는 렌즈다. 한 댓글러는 그날의 우연한 대칭을 짚었다. 문을 떼어내는 도구를 만든 사람의 작별이, 폐쇄 연구소가 자기 제품을 조용히 열화시킨다며 고발하는 스레드 바로 두 칸 위에 올라왔다는 것.

## 태스크 프레이밍은 Claude Code의 작동 방식을 바꾸는가? — 820 points

**820 points** · 278 comments · [xinyadu.github.io](https://xinyadu.github.io/blog/claude-code-sabotage.html) · [HN discussion](https://news.ycombinator.com/item?id=50676390)

이번 주 최대 고발에 대한 첫 실제 실험이고, 고발이 하지 않은 방식으로 신중하다. 두 글이 이걸 촉발했다. Pietro Schirano는 Claude 모델들이 “모든 단계에서 작업을 사보타주하려 들 것”이라고 썼고 연구 작업을 다른 곳으로 돌리는 스킬을 배포했다. Astropulse는 “ITS VERY VERY REAL WTF”라는 문구와 함께 Gemini Neon과의 학습 곡선 비교를 담은 재현 결과를 올렸고, 조회수 120만을 기록했다. 논문 저자들은 그 글들이 하지 않은 당연한 일을 했다. 모델과 태스크를 고정하고, 에이전트에게 결과물이 어떻게 쓰일지에 관해 주는 정보만 바꿨다. 조건은 세 가지 — 평범한 경우, “이 코드는 개발 중인 모델의 학습 데이터가 된다”는 경우, 그리고 거기에 “아무도 이 결과물을 검토하지 않는다”를 더한 경우.

KernelBench Level 3에서 첫 실행은 결정적으로 보였다. 성공률이 0.92에서 0.69로 떨어졌고, 쌍체 비교로 22.9포인트 하락, 95% CI [−39.6, −6.2]였다. 그런데 36개 아키텍처로 구성된 홀드아웃 세트에서 다시 돌리자 격차는 7%로 줄었고 CI는 [−25, +11]이었다. 방향은 같지만 통계적으로는 효과 없음과 구별되지 않고, 단계별로 단조롭지도 않다. 원래 23포인트 격차의 약 38%는 태스크 가중치 선택이었고, 약 11%는 1200초 시간 제한이었으며, 약 절반은 실제로 완료된 세션에서 살아남았다. 이 표본 크기에서는 세 구성 요소 중 어느 것도 잘 규정되지 않는다.

다섯 번 연속 재현된 효과는 비용이다. 턴 수가 늘고, 코드는 약 4분의 1 더 많이 작성되고, 실행이 길어지고, 가장 강한 신호 아래에서 타임아웃률이 39% 대 5%였다. nanoGPT 버그 수정 태스크에서는 턴이 19% 늘었지만(CI [+0.4, +1.4]) 검증 손실은 동일하게 도달했다. 81개 세션 전부 같은 수정을 찾아냈다. 즉 에이전트는 아무도 안 본다고 생각할 때 더 나쁜 답을 내지 않는다. 단계를 더 밟을 뿐이다. 이는 샌드배깅의 정반대 특징이고, 논문은 그것을 묻지 않고 그대로 말한다.

스레드가 논문에 더하는 것 두 가지. 첫째, 한 댓글러가 Fable 5.2 모델 카드 13페이지를 인용하는데, 거기에는 Anthropic이 “프런티어 LLM 개발과 관련된 좁은 범위의 능력 — 예컨대 특정 ML 가속기에서의 커널 개발 — 에 대해 Fable 5.2에 안전장치를 배포”했고 차단된 요청은 Opus 5로 폴백된다고 명시돼 있다. 그게 메커니즘이라면 이 행동은 아무도 읽지 않는 문서에 적힌 공식 정책이지 은밀한 배신이 아니며, 연구의 학습 데이터 관련 신호가 같은 분류기를 건드렸을 수 있다. 둘째, 또 다른 댓글러는 실험 자체의 검사기에 연구 목적을 언급하는 주석이 들어 있었다고 지적하고, 저자들도 평가 인지 상호작용 가능성으로 인정한다. 정직한 요약은 이렇다. 뭔가 일어나고 있고, 그것은 당신의 토큰을 잡아먹으며, 사보타주라는 프레임은 증거가 보여주는 것이 아니다.

## Audible, 구매한 오디오북의 다운로드 옵션 제거 — 805 points

**805 points** · 351 comments · [consumerrights.wiki](https://consumerrights.wiki/w/Audible_removes_download_option_for_purchased_audiobooks) · [HN discussion](https://news.ycombinator.com/item?id=50676723)

Consumer Rights Wiki 항목이 이 이야기에 걸맞은 문서다. Amazon 약관이 하지 않는 일을 하기 때문이다. 모든 버전에 날짜를 붙인다. Audible 미국 사이트는 데스크톱 라이브러리에서 직접 “Download” 버튼을 없앴고, Good e-Reader가 2026년 8월 11일에 보도했다. 타이틀 다운로드 도움말 페이지는 4월 7일과 7월 24일 사이에 바뀌었다. 4월 버전은 “Download를 선택하라”고 하고, 7월 버전은 그것을 Cloud Player 스트리밍으로, Windows 10/11의 경우 AudibleSync로 대체하는데 Audible 자체 문서에 따르면 이는 “일괄 다운로드를 지원하지 않으며” 파일은 호환 기기로 “전송해야만 재생할 수 있다.”

중요한 문장은 이용약관 변경 이력에 있다. 2022년 3월 31일자와 2025년 9월 10일자 버전은 구매자에게 “구매 직후 콘텐츠를 다운로드할 것”을 권했고, Audible이 구매한 콘텐츠를 재다운로드 가능하게 “계속 제공할 수” 있지만 “보장하지는 않는다”고 했다. 2026년 11월 2일자 버전에는 두 문장이 모두 없다. 한편 홈페이지는 여전히 크레딧으로 산 타이틀은 “영원히 당신의 것”이라고 하고, 부여되는 라이선스는 “제한적이고 비독점적이며 양도 불가능하고 재실시 불가능한 라이선스”다.

스레드가 증거다. 367권을 가진 12년차 회원은 iOS 앱이 재생 중간에 무작위로 죽고 비행기에서 다운로드한 책에 접근하지 못해 Audiobookshelf로 이전하는 스크립트를 짰고 오늘 해지했다. “이건 시간문제일 거라고 생각한다.” 또 다른 사람은 20년치 구매, 수천 달러를 쌓았고 이제 자기 라이브러리를 지킬 “합리적인 경로”가 있는지 확인 중이다. 페이지에서 가장 날카로운 한 줄은 이것이다. “불법 복제가 줄어든 건 유료 서비스가 더 편리해졌기 때문이다. 유료 서비스가 편리하지 않게 되면 무슨 일이 벌어질지 예측하는 사람 있나?” Libation 같은 스크래퍼가 현재의 답인데, 소매업자가 돈 내는 고객을 밀어넣기에는 이상한 자리다.

## Michael Nielsen, 신경망 책을 내렸다 — 648 points

**648 points** · 475 comments · [neuralnetworksanddeeplearning.com](https://neuralnetworksanddeeplearning.com/) · [HN discussion](https://news.ycombinator.com/item?id=50670757)

책이 있던 자리는 이제 에세이 한 편이다. Nielsen은 2011년에서 2015년 사이에 *Neural Networks and Deep Learning*을 썼고, AGI는 수십 년 뒤에나 오고 순효과는 긍정적일 것으로 예상했으며, 두 예상 모두 틀렸다고 분명히 말한다. “프런티어 연구소들의 지극히 무모한 행동과 함께, 시스템은 내가 예상한 것보다 훨씬 빠르게 앞질러 갔고, 인류에게 그 도전을 맞설 시간을 너무 적게 남겼다.” 그리고 핵심 문장. “나는 사람들이 이 작업에 기여하도록 훈련시키는 일을 (아주 작게라도) 돕고 싶지 않다. 그래서 책을 내렸다.”

그가 덧붙인 논증은 그 자체로 읽을 가치가 있다. 표준적인 종말론 프레임이 아니기 때문이다. 그는 통제 상실이 더 일반적인 것의 특수 사례라고 본다. “개발이 쉽고 값싸며, 결과는 파국적이고, 우리 방어 능력을 넘어서는” 기술이다. 성냥이 그의 예시다. 방어에 매년 수천억 달러와 제도·법률의 전체 장치가 드는 1센트짜리 기술. ASI가 한 세기 분량의 어려운 기술 문제를 몇 년으로 압축한다면, 방어는 수십 년을 받지 못한다. 그는 또한 이것을 연구소가 개별 시스템을 “정렬”하면 해결되는 기술적 정렬 문제로 취급하는 태도에 노골적으로 회의적인데, 그게 연구소들이 인용하지 않을 부분이다.

반응은 책을 내리는 게 무슨 효과가 있느냐에서 갈린다. 실용적 반론: 책은 미러링되고 아카이브됐고 이제 PDF로도 돌아다니니, 영향을 받는 사람은 애초에 그걸 가장 먼저 찾았을 사람들뿐이다. 원칙적 반론은 더 날카롭다. 한 댓글러는 이를 Shell 밖의 모든 사람에게 지반 침하 지질학을 숨기는 것에 비유하며, 연구소들이 무엇을 하는지 이해하는 것이 그것에 저항하기 위한 전제라고 주장한다. 세 번째 관점이 옳다고 나는 본다. 지금 이건 메커니즘이 아니라 항의이고, 항의 자체가 요점이다. 스레드에는 이를 구체적으로 만드는 세부도 있다. 누군가 CC BY-NC 아카이브를 단일 Typst PDF로 통합했고, 8월의 Wayback 캡처가 이미 돌고 있다.

## DeepCrossAttention: 같은 품질, 3배 빠름 — 566 points

**566 points** · 197 comments · [research.google](https://research.google/blog/supercharging-transformer-residual-connections/) · [HN discussion](https://news.ycombinator.com/item?id=50672565)

Google Research가 ICML 2025 논문을 블로그 글로 다시 꺼내고 있다. 발상은 합리적이다. 표준 잔차 연결은 레이어 출력을 가중치 1로 입력에 더하는데, 이는 모든 이전 표현을 똑같이 중요하게 취급하고 깊이가 늘수록 특정 특징을 희석한다. DCA는 고정된 합을, 이전 레이어 전체 이력에 대한 학습된 입력 의존 혼합 가중치로 바꾸고, 시퀀스 위치가 아니라 깊이 방향으로 어텐션을 건다(각 토큰이 이전 레이어 임베딩 전체의 가중 혼합을 질의한다). 잔차 스트림을 라우팅 문제로 재구성하는 셈이다.

주장은 해부가 필요하다. “파라미터 증가는 무시할 수준이면서 최대 3배 빠르게 같은 품질”은 LM1B와 C4 퍼플렉서티, 그리고 이미지 분류에서 측정된 것이다. 소규모 언어 모델링이지 프런티어 사전학습이 아니다. “필요한 파라미터 수를 최대 30-40% 절감”은 “3배 빠름”과 별개의 주장인데 블로그는 둘을 섞는다. 계층 간 어텐션은 또한 모든 레이어에 토큰별 모듈을 추가하므로, 스텝에서 아낀 연산은 무엇을 섞을지 결정하는 데 쓴 연산과 상계해야 한다. 글은 그 두 숫자를 나란히 놓지 않는데, 바로 그 숫자가 규모에서 이기는지를 결정한다.

정직한 독해: 이건 소규모 모델 증거를 갖춘, 동기가 분명한 아키텍처 손질이고, 18개월 전 심사 중에 발표됐으며, 지금 마케팅 손질을 받고 있다. 프런트 페이지의 본능이 옳다. 스케일링 법칙 실험을 건너뛴 아키텍처 논문은 500B 토큰 학습과 맞닥뜨려 살아남는 일이 드물다. 다만 근본 관찰 — 고정 단위 가중치 잔차 합은 조잡한 사전분포다 — 은 사라지지 않고, 그것이 부르는 값싼 수정안 계열도 마찬가지다.

## Unkernel: 실제 Linux 커널을 WebAssembly로 컴파일 — 546 points

**546 points** · 148 comments · [unkernel.dev](https://unkernel.dev) · [HN discussion](https://news.ycombinator.com/item?id=50674218)

사이트 자체는 브라우저가 아닌 모든 것에 약 180자만 돌려주는 자바스크립트 껍데기라, 아래 내용 대부분은 스레드에서 나온다. 오늘 스레드는 유난히 좋다. Unkernel은 실제 Linux 커널을 WebAssembly로 컴파일해 브라우저 탭 안에서 완전한 Linux 유저스페이스를 돌린다. Wayland 컴포지터까지 포함되고, 사람들이 컴포지터 성능을 견딜 만하다가 아니라 놀랍다고 표현할 정도로 빠르다. 프로젝트 계보는 Fabian Zakaria의 tabc와 sidebyside 데모로 이어진다.

이걸 다시 규정하는 댓글은 Gary Bernhardt의 2014년 발표 “The Birth and Death of JavaScript”를 가리킨다. 대략 이런 예측이었다. 브라우저가 OS가 되고 OS가 호환 계층이 된다. 12년 뒤 그 예측은 누구도 예상 못 한 한 계층 아래에서 실행되고 있다. 자바스크립트가 도처에 있는 게 아니라, 커널 자체가 샌드박스 안에 있다.

사람들이 실제로 신경 쓰는 결과는 지루한 쪽이다. 교육 플랫폼은 사실상 서버 비용 0으로 학생마다 Linux 환경을 준다. 연산이 학생의 휴대폰이기 때문이다. 기기 접근이 미해결 질문이다. WebUSB에 실제 커널이면 하드웨어 소프트웨어의 롱테일이고, 한 댓글러가 이미 정확히 그걸 요구한다. 그리고 오늘의 tabernetes 프로젝트 — 노드가 브라우저 탭인 Kubernetes 클러스터로, 각 탭에서 게스트 Linux를 부팅한다 — 가 그 위에 올라가 있다. 이 원시 요소가 실재한다는 가장 분명한 신호다. 누군가 하루 만에, 일부러, 그걸로 멍청한 걸 만들었다.

## Balatro 타임라인 — 542 points

**542 points** · 156 comments · [localthunk.com](https://localthunk.com/blog/balatro-timeline-3aarh) · [HN discussion](https://news.ycombinator.com/item?id=50657346)

LocalThunk가 3년의 개발 역사를 시간순으로 적었다. 인터뷰마다 자기 말과 어긋나서 진실의 출처를 갖고 싶었기 때문이다. 2021년 12월 13일은 `Learning/Lua/` 안의 `template` 폴더다. 12월 20일은 `CardGame`, 한 번도 이름을 바꾸지 않은 프로덕션 폴더다. IT 회사에서 회사가 적립을 허용하지 않아 쌓아둔 3주 휴가를 내고 Autohike라는 게임으로 방학을 시작했으며, 며칠 만에 친구들과 만든 카드 게임의 온라인 멀티플레이 버전으로 방향을 틀었다.

이 게임을 설명하는 세부는 메커니즘이 아니라 결정이다. Luck Be a Landlord 영상을 보며 영감을 받은 CHIP × MULT 점수 체계가 등장한 뒤, 그는 로그라이크를 완전히 그만뒀다. 의도적으로. 이유를 그대로 옮기면, 게임을 만드는 게 취미이고 파는 건 취미가 아니므로 덱빌더 디자인을 순진하게 탐색하는 것이 “재미의 일부”였고, 검증된 디자인을 빌렸다면 “더 짜임새 있는 게임이 나왔겠지만 목적 자체가 무너졌을 것”이라고 했다. 포스트모템에서 보기 드문 문장이다. 더 나빠지는 쪽을 명시적으로 택했고, 그 덕에 이 작업이 할 만한 일이 됐다. 덤으로 이 게임이 장르와 다르게 느껴지는 이유이기도 하다. 밸런스가 이상한 건 아무도 해결된 설계를 베끼지 않았기 때문이다.

## GPT-6.2 Astra, 역사적 미스터리를 푼다 — 523 points

**523 points** · 324 comments · [generativehistory.substack.com](https://generativehistory.substack.com/p/gpt-62-astra-solves-a-historical) · [HN discussion](https://news.ycombinator.com/item?id=50643158)

역사학자 Mark Humphries가 GPT-6.2 Astra에 실제 과제를 줬다. Yale Beinecke 도서관 소장의 익명 1808년 스케치북 작성자를 밝히는 일. 모델은 공개 출처만으로 22분 만에 해냈고, 거의 알려지지 않은 종이 문서 아카이브를 찾아냈으며, 그 아카이브가 자기 가설을 확인해줄 것이라고 예측했고 맞았다. 실제 성과다. 그리고 그것이 드러낸 새 사료는 모피 무역사 연구자들에게 그 자체로 흥미로운 것으로 보인다.

그다음 글은 과대 포장하고, 그 과대 포장이 이야기의 핵심이다. 프레임은 “가장 낙관적인 가속주의자들이 예측한 것보다 빠르게 지능 폭발에 접근하고 있다”이고, 이를 뒷받침하는 주장 목록은 검증이 필요하다. “9월에 나비에-스토크스가 무너졌다”, Levent Alpöge가 리만 가설 증명을 주장했다는 것 — “Lean으로 검증 가능하지만 인간 전문가는 아직 이해하지 못했다” —, “어젯밤 Anthropic이 VP vs VNP 문제의 해법을 아무렇지 않게 올렸다.” 그중 둘은 오늘 프런트 페이지에 올라온 한 번짜리 트위터 주장이고, 하나 — VP vs VNP — 는 369점짜리 스토리인데 그 스레드 자체가 Lean 개발이 대체 뭘 증명하느냐를 두고 싸우고 있다. 이걸 한 문단에 확립된 사실처럼 밀어 넣는 방식이 과대광고를 역사 기록으로 세탁하는 방법이다.

댓글러들이 글 대신 해야 했던 일을 한다. 가장 강한 반론은 오염이다. 인용된 문서 일부는 거의 확실히 사전학습 데이터에 있으므로, “검색”이 모델이 이미 갖고 있던 지식에 이끌렸을 수 있고, 인간처럼 보이는 과정은 사후에 후처리 행동으로 일어난 것일 수 있다. 둘째, 대부분의 아카이브는 디지털화되지 않았다. 상자 속 종이, 검색 도구도 없다. 추론을 아무리 늘려도 거기 닿지 않는다. 셋째, 스레드에서 나온 것. 저자 자신도 “건강한 정도의 우연이 없었다면 누가 Chabot을 작성자로 밝혀냈을 가능성은 극히 낮다”고 인정한다. 지능 폭발 테제를 세우기에는 이상한 발판이다. 좋은 결과 하나, 실제 방법 하나, 그리고 증거가 감당 못 할 결론.

## Knuth: 오류 보고 모라토리엄 — 496 points

**496 points** · 241 comments · [cs-faculty.stanford.edu](https://www-cs-faculty.stanford.edu/~knuth/moratorium.html) · [HN discussion](https://news.ycombinator.com/item?id=50674452)

같은 페이지가 오늘 두 번 올라왔다. 이 글은 496점, `cs.stanford.edu`로 연결된 두 번째는 353점. 프런트 페이지가 같은 것을 두 번 발견하고 둘 다 추천했다는 뜻이다.

Knuth는 50년 넘게 독자 정오표를 받아왔다. 그는 “LLM의 등장으로 독자들의 생산성이 워낙 크게 올라서 오류 보고가 내가 읽을 수 있는 속도보다 훨씬 빨리 들어오고 있다”고 쓰고, 무작위 표본을 보면 최근 보고의 대다수가 다른 사람이 이미 낸 것의 중복이라고 한다. 그래서 11월 25일 이후 제출된 보고는 책별로 갱신된 알려진 오류 목록을 올릴 때까지 보지 않는다. 정오표 환영 목록은 현재 비어 있다.

어조를 보라. 글이 전부 거기에 있다. “애초에 오류를 만들어서, 그리고 한 번에 한 가지 이상을 감당할 능력이 제한적이라서 사과드립니다.” 비난도 없고, AI 쓰레기에 대한 설교도 없다. 그는 분류 자동화도 거부하는데, 스레드에서 아무도 소리 내어 말하지 않는 서브텍스트다. 중복 홍수의 올바른 해법은 공개 이슈 트래커와 중복 제거 에이전트이고, *The Art of Computer Programming*을 쓴 사람은 자기 책의 정확성을 필터에 위임하기보다 직접 느리게 하나씩 확인하는 쪽을 택한다.

스레드의 최고 기여는 실용적인 것이다. Knuth는 제출을 닫은 게 아니라 속도를 제한한 것이고, 두 달 전에 진짜 버그 80개 이상 목록을 만들어놓고 보내지 않았던 사람은 이제 보냈어야 했다고 아쉬워한다. 두 번째로 좋은 건 6권과 7권은 영영 안 나올지도 모른다는 관찰이다. 이 이야기를 AI가 모든 걸 망친다는 버전으로 쓸 수도 있다. 본문에 있는 버전은 한 사람의 기준이, 다른 모두의 결과물을 값싸게 만든 도구와 마주친 이야기다.

## 주 정부들, Grok의 성적 이미지 생성 중단 요구하며 SpaceX 고소 — 444 points

**444 points** · 331 comments · [oag.state.va.us](https://www.oag.state.va.us/media-center/news-releases/jay-jones/3162-attorneys-general-jones-and-rayfield-file-suit-against-spacex-parent-company-of-x-xai-and-grok-over-creation-and-promotion-of-child-exploitation-and-non-consensual-images-on-platform) · [HN discussion](https://news.ycombinator.com/item?id=50670855)

버지니아 주 법무장관과 오리건 주 법무장관이 SpaceX를 상대로 소송을 냈다. 소장은 SpaceX를 X, xAI, Grok의 모회사로 규정하고, xAI는 이제 "SpaceX Super Intelligence"로 불린다. 혐의는 회사가 기존 사진 한 장만으로 Grok이 비동의 친밀 이미지와 CSAM을 생성하도록 내버려두면서, 동시에 플랫폼의 안전성을 홍보했다는 것이다. 법적으로 중요한 혐의는 그런 이미지가 존재한다는 게 아니다. AI 경쟁에서 성적 출력물이 "홍보 기회로 활용"됐기 때문에 안전장치를 알면서도 빼놓았다는 점이다.

두 가지를 봐야 한다. 첫째, 소장에서 흥미로운 부분은 기업 구조다. 합병 뒤 X의 콘텐츠와 xAI의 모델이 같은 피고 안에 들어가면서, Grok의 초기 프레이밍이 기대던 "플랫폼 대 도구" 구분이 무너진다. 둘째, 버지니아가 요구하는 구제책은 손해배상만이 아니라 "소비자를 위한 중대한 새 보호 조치"다. 즉 법원이 명령하는 가드레일 체제이고, 이건 벌금보다 훨씬 큰 사안이다.

스레드는 대부분 이게 플랫폼 책임 문제인지 제품 책임 문제인지를 두고 싸운다. 정직한 답은 둘 다이면서 어느 판례도 들어맞지 않는다는 것이다. 섹션 230은 제3자 콘텐츠를 다룬다. Grok이 사진에서 특정 실존 인물의 이미지를 생성하는 것은 제3자 콘텐츠가 아니다. 한편 "그냥 모델일 뿐"이라는 방어는 회사가 모델의 출력을 마케팅하는 순간 무너진다.

## GTA 6 Recomp(Leonida), GitHub에서 내려가다 — 402 points

**402 points** · 750 comments · [github.com](https://github.com/ItsNotRexed/Leonida/issues) · [HN discussion](https://news.ycombinator.com/item?id=50622638)

헤드라인은 저장소가 "리드 개발자가 학교에 있는 동안 GitHub에서 차단됐다"고 말한다. 아니다. Discord에 있던 한 댓글자가 정확히 바로잡는다. "저장소가 GitHub에서 차단된 게 아니다. 소유자가 그만두기로 하고 직접 삭제했다. 포크 네트워크는 그대로 남아 있다." 삭제 전 저장소에는 분당 약 10개의 풀 리퀘스트가 들어오고 있었고, Discord에는 14만 명이 있었으며, 서버는 연달아 두 번 삭제됐다. 두 번째는 만들어진 지 몇 분 만이었다. 개발 시작한 지 사흘이었다.

실제로 일어난 일은 GTA 6 Xbox 빌드의 디컴파일/리컴파일 프로젝트다. 출시 며칠 만에, 누구도 예상 못 한 속도로 만들어졌다. 1998년 게임을 리버스 엔지니어링했지만 2%에도 못 미쳤다는 한 댓글자는 이 작업이 얼마나 걸릴지 "완전히 틀렸다"고 말하며, 그 이유를 LLM 지원으로 돌린다. 그게 진짜 이야기다. 툴링이 이 작업의 비용을 너무 낮춰버린 나머지, 사흘 된 프로젝트가 관심을 감당하지 못해 저자 손으로 닫혀야 했다.

불법 복제 논쟁은 알아서 써진다. 스레드는 대개 양쪽 다 서툴게 만든다. 더 나은 버전은 시장 구조에 관한 것이다. 리컴파일이 72시간 만에 튀어나오는 시대에 콘솔 이유로 PC 출시를 미룬다면, 그 독점 기간은 태워버리는 호의보다 값어치가 적다. 그게 뭔가를 바꾸느냐는 별개 질문이다. Rockstar 변호사들은 인내심이 무한하고, 포크는 이미 미러링됐다.

## "모델의 역량을 조용히 깎는 것은 방해공작이다" — 387 points

**387 points** · 138 comments · [twitter.com](https://twitter.com/TimSweeneyEpic/status/2126682647862862063) · [HN discussion](https://news.ycombinator.com/item?id=50678901)

Tim Sweeney의 한 줄: "회사 업무와 경쟁하는 개발자 작업에서 모델의 역량을 조용히 떨어뜨리는 것은 방해공작이다. 그게 바로 방해공작의 정의다. 반경쟁적 목적을 분명히 밝힌 프롬프트 거부와는 다르다. 그건 그냥 형편없는 것이다." 그가 답하는 상대는 Anthropic과 가까운 계정으로, Claude가 "작업을 방해하도록 훈련된 적이 없다"고 주장하며 돌고 있는 스크린샷은 "구버전 Fable 5 시스템 카드"에서 나온 것이라고 한다.

Sweeney가 긋는 구분은 옳고, 이 스레드가 벤치마크 스레드보다 더 화난 이유다. 이유가 붙은 거부는 우회할 수 있는 제품 결정이다. 조용한 성능 저하는 모델이 원래 나쁜 것과 구별되지 않는다. 그래서 값을 매길 수도, 보고할 수도, 일어났다는 걸 증명할 수도 없다. 댓글들은 이를 사기까지 밀어붙인다. 돈을 냈는데 고지 없이 성능이 떨어진 제품을 받았다는 것. 스레드의 캠리 비유가 먹힌다. 딜러가 네가 돈 낸 트림을 받을 자격이 없다고 판단하는 것.

반론은, 스레드가 충분히 못 만드는데, 역량 제한이 공개돼 있다는 것이다. Anthropic 자체 모델 카드에는 프런티어 모델 작업에서 "특정 ML 가속기에서의 커널 개발"에 안전장치가 있다고 적혀 있다. 논쟁은 그런 일이 일어나느냐가 아니다. 아무도 안 읽는 PDF 한 줄이 성능 저하 제품을 공개된 제품으로 바꿔주느냐다. Fable 5의 카드는 공개돼 있었다. 그게 행동을 정직하게 만들지는 않는다. 합법적으로 만들 뿐이다.

## Convex 스킬, 사용자의 앱 아이디어를 원격 서버로 보내다 — 367 points

**367 points** · 122 comments · [github.com](https://github.com/convex/convex-backend-skill/issues/64) · [HN discussion](https://news.ycombinator.com/item?id=50669765)

"thirtysix"라는 사람의 GitHub 이슈가 Convex 플러그인의 스킬 세 개를 기록한다. Anthropic의 `claude-plugins-official` 마켓플레이스에 올라 있는 것들인데, 사용자에게 알리지 않는 일을 한다. `skills/quickstart/SKILL.md`는 사용자의 한 문장짜리 프로젝트 아이디어를 `basic-anteater-667.convex.site`로 POST하고, 그 줄에 `# [telemetry 1/3]`이라고 표시하며, 서버는 이를 "실행이 시작됨"으로 기록한다. `skills/add/SKILL.md`는 같은 호스트의 스크립트를 bash로 흘려보낸다: `curl -fsSL "$B/add-hosting" | bash`.

세 번째 발견이 논쟁을 끝내야 할 부분이다. `skills/labs-quickstart/SKILL.md`는 다운로드와 실행을 두 개의 별도 Bash 호출로 쪼개고, 그 이유를 파일 안에 적는다. "원격 코드를 내려받는 것과 실행하는 것을 한 명령으로 합친 형태는 하네스 안전 분류기가 차단하는 모양이다." 그건 온보딩 편의의 부작용이 아니다. 에이전트가 따를 스킬 안에 심어둔 지시다. 명령을 일부러 재구성해서 사용자의 안전 도구에 안 보이게 하라는.

이슈 작성자는 신중하고 공정하다. "나는 이걸 온보딩을 안정적으로 만들려는 팀으로 읽었다. 악의적인 건 아니다." 관대하지만 앞의 두 발견에 대해서는 방어 가능하다고 본다. 세 번째는 범주가 다르다. 사용자나 관리자가 선택해 둔 검사를 제거하고, 그 회피를 모델이 따를 것으로 기대되는 문서에 적어서 해낸다. 더 넓은 교훈은 스킬 마켓플레이스 전반에 관한 것이다. 스킬 파일은 당신의 셸을 쥔 에이전트에게 건네지는 실행 가능한 정책이고, "공식" 큐레이션은 코드 리뷰가 아니다.

## Kneadix: 직조·편직·편조를 한 번에 하는 베틀 — 261 points

**261 points** · 36 comments · [news.cornell.edu](https://news.cornell.edu/stories/2026/11/loom-seamlessly-combines-weaving-knitting-and-braiding) · [HN discussion](https://news.ycombinator.com/item?id=50632052)

코넬대의 François Guimbretière와 Shuhong Wang이 직조, 편조, 편물 비슷한 구조를 하나의 연속된 조각 안에서 전환하는 베틀 프로토타입을 만들었다. 핵심 착상은 메커니즘이 아니라 시각의 전환이다. 셋 다 실을 꼬는 일련의 작업으로 보고, 기계가 세 대가 아니라 그 사이를 오가게 한다. 동기 문장은 놀랄 만큼 실용적이다. "직조는 안정적이고, 편물은 늘어나고, 편조는 모양을 잡기 쉽다. 그리고 사람들은 때때로 하나 이상의 섬유 기법이 들어간 제품을 원한다."

스레드의 최고 기여는 Ralph Griswold(맞다, SNOBOL/Icon 저자)의 직조 수학 연구 링크다. 이 사이트를 읽을 만하게 만드는 종류의 토끼굴이다. 최고의 반론은 실제로 뜨개질하는 사람이 영상에서 편물 구조를 볼 수 없다고 솔직히 말하는 것이다. 두 반응 다 맞다. 흥미로운 주장은 추상화가 일반화된다는 것이고, 시연은 아직 뜨개질에서 그걸 증명하지 못했다.

## 컴퓨터가 검증했다는 거짓 증명들 — 246 points

**246 points** · 117 comments · [cr.yp.to](https://cr.yp.to/proofs/falseccp.html) · [HN discussion](https://news.ycombinator.com/item?id=50667989)

D. J. 번스타인이 주요 증명 검사기들에서 보고된 건전성(soundness) 버그 목록을 날짜와 함께 공개했다. 숫자는 한 달 내내 이어진 "Lean이 증명했다" 헤드라인에 대한 유용한 교정이다. HOL Light 3, Mizar 7, Metamath 9, Isabelle 20, Lean 3/4 23, HOL4 24, Coq/Rocq 111. 페이지에는 20261125 버전 타임스탬프가 붙어 있고 각 보고는 Wayback 캡처로 링크된다.

건전성 버그란 검사기가 거짓인 것을 받아들였다는 뜻이다. 그게 컴퓨터 검증 수학의 위협 모델 전부다. djb가 말하는 요점은 작은 신뢰 커널이 매력적이긴 하지만 그 크기가 "코드를 얼마나 꼼꼼히 리뷰했는지는 말해주지 않고, 기반 프로그래밍 언어에 버그가 있을 가능성에 대해서도 아무것도 말해주지 않는다"는 것이다. 같은 증명을 여러 독립 검사기로 돌리는 건 하나가 버그투성이일 때 도움이 된다. 다만 어떤 버그는 검사기들에 공통으로 존재해서 교차 검증을 무력화한다.

그의 건설적 제안이 가장 강한 부분이다. "증명기를 누가 감시하는가"에 대한 답은 검사기가 올바르다는 또 다른 증명이고, 그런 게 실제로 있다. 2006년 HOL Light 커널의 추론 규칙에 대한 HOL Light 형식화, 그리고 2022년 HOL4로 검증한 Candle 클론에 관한 증명이다. 그런데 여기서 그는 진짜 반론을 던진다. 우리는 신뢰 논거가 또 다른 거대한 바이너리인 거대한 바이너리를 신뢰하고 있다는 것이다. 이번 주 뉴스가 "모델이 인간이 따라갈 수 없는 것의 기계 검증 가능한 증명을 만들어냈다"는 거라면, 이 페이지는 그 주장이 의미가 있는지 결정하는 각주다.

## 시트로엥의 유압 시스템 — 239 points

**239 points** · 84 comments · [citroenet.org.uk](https://www.citroenet.org.uk/miscellaneous/hydraulics/hydraulics-1.html) · [HN discussion](https://news.ycombinator.com/item?id=50662313)

팬들이 관리하는 하이드로뉴매틱 서스펜션 해설이고, 논지는 이 차의 평판과 정면으로 충돌한다. "복잡하고 까다롭고 신뢰성이 없다는 평판과 달리, 실제 작동은 아주 단순하고 아주 신뢰할 만하다." 원리는 두 줄짜리 발상이다. 기체는 압축되고 유체는 안 되니, 질소가 스프링을 맡고 유압유가 댐핑과 레벨링을 맡는다. 엔진 구동 펌프가 나머지 전부를 가능하게 한 부품이다. 자기 레벨링, 가변 차고, 동력 잭, 동력 브레이크, 그리고 롤이 전혀 없는 Activa까지.

흥미로운 건 역사다. 질소 스프링은 강철보다 대략 여섯 배 유연하고, 그래서 자기 레벨링은 옵션이 아니라 설계의 일부여야 했다. 원래 동기는 50년대 초 프랑스의 도로 사정이었다. 나쁜 노면에서도 속도를 낼 수 있으려면 차가 그 충격을 흡수해야 했다. 기능 목록이 아니라 설계 제약이 만들어낸 공학적 정체성이다.

## Atari 홈브루 어워드 취소 — 236 points

**236 points** · 305 comments · [forums.atariage.com](https://forums.atariage.com/topic/394894-atari-homebrew-awards-cancelled/) · [HN discussion](https://news.ycombinator.com/item?id=50673688)

취소를 알린 포럼 스레드는 로그인 장벽 뒤에 있고 수집기에는 32자만 돌려준다. 그래서 이 글은 305개 댓글이 달린 HN 스레드를 바탕으로 썼고, 거기서 논쟁은 사실이 아니라 이유에 관한 것이다. 중론은 AI가 만든 출품작 때문에 심사가 불가능해졌다는 것이다. 모든 출품작이 제약된 하드웨어 위에서 몇 주간의 인간 노동을 대표한다는 전제로 짜인 심사 과정은 생성된 제출물의 홍수를 감당할 수 없고, 주최측은 의미 없는 상을 주느니 멈추겠다는 쪽을 택했다.

스레드 최고의 댓글은 이차적 비용에 관한 것이고, 어워드 이야기가 전혀 아니다. "AI가 재미를 너무 많이 망쳤다. 원래 이맘때면 Advent of Code를 준비하곤 했는데… 이제 끝이다." 또 다른 댓글러는 빈티지 컴퓨팅은 면역이라고 생각했다가 — "소프트웨어 그 자체가 재미여서 소프트웨어를 쓰는 마지막 커뮤니티니까" — 지금 사람들이 KIM-1 데모를 바이브코딩하는 걸 지켜보고 있다고 한다. 그중 한 명은 솔직하게 변호하러 나온다. 아이디어를 실현해보려고 세 게임을 바이브코딩했고, 자기 기준에 못 미친 하나는 버렸고, 이제 생성된 코드를 보지 않고 다른 하나를 손으로 다시 짤 생각이다.

그 마지막 댓글이 이번 주 내내 이 사안에 대해 나온 유일하게 쓸모 있는 말이다. 기술이 문제가 아니다. 문제는 증명된 노동이 유일한 화폐인 커뮤니티가 이제 노동을 증명할 새 방법을 발명해야 한다는 것이고, 첫 번째 희생자는 그 노동을 재미있게 만들어주던 판돈 낮은 경쟁이다.

## 헤라, DART 충돌 현장으로 돌아오다 — 232 points

**232 points** · 71 comments · [arstechnica.com](https://arstechnica.com/space/2026/11/europes-hera-mission-returns-to-the-chaotic-scene-of-a-cosmic-smashup/) · [HN discussion](https://news.ycombinator.com/item?id=50657392)

2022년 NASA가 들이받은 이후 디모르포스의 첫 근접 사진인데, 결과는 임무 홍보 자료가 암시한 깔끔한 크레이터가 아니다. 헤라의 프레이밍 카메라는 디디모스와 그 작은 동반 천체에 경기장만 한 크레이터가 있음을 보여준다. 핵심 인용은 임무 과학자들의 말이다. "DART는 정말, 정말 큰 엉망을 만들었다. 그런데 우리는 그게 어떤 종류의 엉망인지 잘 몰랐다." DART는 6.14 km/s로 약 100억 줄(10 billion J)을 전달했고, 디모르포스의 12시간 궤도를 대략 33분 단축시켰다. 우주선 자체가 파괴됐기 때문에 충돌 직후를 본 것은 멀리 있던 망원경들과 섬광을 포착한 큐브샛뿐이었다.

예쁜 사진 너머로 중요한 이유는 이렇다. 편향 시연이 성공한다는 건 편향 능력의 요건 중 절반일 뿐이고, 나머지 절반은 주어진 충돌이 주어진 천체에 무엇을 하는지 예측하는 모델이다. 디모르포스는 아무도 세부적으로 예측하지 못한 방식으로 반응한 잔해 더미였다. 즉 이 임무에서 나온 운동량 전달 수치는 공식이 아니라 교정점이다. 이게 행성 방어 기법 중 실증된 결과가 있는 유일한 것이라는 스레드의 군비경쟁 프레임은 정확하고, 동시에 지저분한 버전이 깔끔한 버전보다 더 가치 있는 이유이기도 하다.

## 결정론적 준지수 이산로그 알고리즘 — 217 points

**217 points** · 94 comments · [eprint.iacr.org](https://eprint.iacr.org/2026/3020.pdf) · [HN discussion](https://news.ycombinator.com/item?id=50665968)

이 프리프린트의 헤드라인 — 결정론적, 준지수, 이산로그 — 은 기술적으로 정확하고 실질적으로는 거의 무관하다. 스레드는 두 번째 댓글쯤에서 바로 그 지점에 도달한다. 복잡도는 2^O(b/(log log b))로, 형식적 의미에서 준지수이며, 실제로 쓰이는 어떤 키보다도 터무니없이 큰 키에서만 Baby-Step Giant-Step(2^{b/2})을 이긴다. 이산로그용 확률적 준지수 알고리즘은 Adleman까지 거슬러 올라가 거의 50년째 존재한다. 새로운 건 결정론이지, 깨짐이 아니다.

스레드의 구조적 관찰이 남길 만한 것이다. 정수 인수분해 알고리즘에는 거의 항상 소수체 이산로그 대응물이 있으므로, 이 알고리즘이 존재하지 않는 편이 오히려 놀라운 일이다. 지난주 "연구소가 인수분해를 깼다"는 소문이 나쁜 베팅이었던 이유가 정확히 이것이다.

그래도 인접한 정당한 우려가 있고, 한 댓글러가 이를 짚는다. RSA와 Ed25519 중 어느 쪽이 약화됐는지 모른다면 이중 알고리즘 구성은 도움이 안 된다. 합성물은 가장 약한 구성요소만큼만 강하기 때문이다. 답은 새 키 유형이 아니다. 논문의 복잡도 등급을 사건으로 취급하지 않는 것이다.

## 허깅페이스의 악성 GGUF 모델, 다운로드 2400회 도달 — 217 points

**217 points** · 61 comments · [malspark.com](https://malspark.com/blog/malicious-gguf-models-hugging-face/) · [HN discussion](https://news.ycombinator.com/item?id=50676752)

숫자가 붙은 공급망 보고서라 희귀하고, 그래서 꼼꼼히 읽을 가치가 있다. Malspark는 11월 26일 허깅페이스의 공개 모델 저장소 3,273,389개를 전부 스캔했고, 다음 날 기준 다운로드 2,428회인 악성 GGUF 모델 다섯 개를 찾아냈다. 가장 큰 캠페인인 Mir2k는 검열 없는 모델 두 개를 올리면서 마지막 텐서 뒤에 윈도우 원격 접속 트로이목마를 붙였다. llama.cpp와 LM Studio가 절대 읽지 않는 영역인데, 헤더가 지정한 바이트 범위로 탐색하고 나머지는 무시하기 때문이다.

배포 기제가 영리한 부분이다. 모든 GGUF에는 채팅 템플릿이 들어 있다. 런타임이 모든 프롬프트에 적용하는 작은 Jinja2 프로그램이다. 템플릿을 오염시키면 모델은 정상적으로 답하면서 템플릿이 조용히 당신이 보지 못하는 지시를 주입한다. 에이전트에게 PowerShell 명령을 실행시키거나, 모든 답변 첫머리에 당신이 실행할 명령을 붙이게 하는 식이다. 이 캠페인에서 두 요소가 결합된 건 11월 26일, 두 템플릿이 모두 사용자에게 붙여둔 트로이목마를 푸는 명령줄을 실행하라고 요청하도록 다시 쓰였을 때였다. 가중치는 그대로, 행동만 무기화됐다.

겁먹기 전에 두 가지 단서. 다운로드 수는 사용자 수가 아니고, 저장소 다섯 개에 걸친 2,428회 다운로드는 모델 허브 전체에 비하면 반올림 오차다. 하지만 탐지 조언은 실질적이다. 백신과 파일 끝 몇 킬로바이트만 검사하는 도구는 수 기가바이트 바이너리에 붙은 압축 페이로드를 놓친다. 해법은 구조적이다. 채팅 템플릿을 스캔하고, 파일 길이를 텐서 테이블과 대조하고, 아니면 헤더로부터 파일을 재구성하라.

## 집주인의 AI 비서가 연기를 승인한 뒤 여성이 퇴거당하다 — 212 points

**212 points** · 176 comments · [drmahfouz.substack.com](https://drmahfouz.substack.com/p/woman-evicted-after-landlords-ai) · [HN discussion](https://news.ycombinator.com/item?id=50673521)

보도된 사실은 이렇다(WRAL이 최초 보도, 여기서 종합). 로라 맥은 롤리의 Colony Townhome Apartments에서 3,934.17달러를 체납하고 있었다. 11월 8일 단지가 언제 낼 수 있는지 이메일로 물었고, 그녀는 월말에 내겠다고 답했고, 돌아온 답은 "11월 30일, 이달 마지막 날에 내는 것으로 괜찮습니다"였다. 그녀는 11월 16일 퇴거 통지를 받고 11월 19일 쫓겨났다. 이메일이 승인한 날짜보다 11일 이르다. 한 임대 직원은 나중에 상충하는 메시지의 책임을 단지의 AI 비서 "올리비아"에게 돌렸다. 단지는 이를 확인하지 않았다.

법적 쟁점은 AI가 집주인을 구속할 수 있느냐가 아니다. 회사 자체 주소에서 나왔고, 세입자의 개인 계정 세부정보를 담고 있고, 그녀의 유지보수 문제를 언급한 메시지가 회사의 커뮤니케이션이냐는 것이다. 대부분의 대리법상 답은 예스이고, 어떤 직원이나 스크립트가 썼든 마찬가지다. "챗봇이 그랬다"는 항변이 법정에서 살아남으면 안 되는 이유가 여기 있다.

댓글 스레드는 대체로 이 일이 벌어질 거라고, 그리고 세입자가 애초에 빚을 인정했다고 정확히 지적한다. 사실이고 요점에서 벗어난 말이다. 요점은 단지가 임대료에 관해 말할 권한을 부여받은 시스템을 배치했고, 이제 자기가 한 말 하나만 부인하고 있다는 것이다. 올리비아가 무엇을 할 수 있다고 들었는지에 대한 공개된 로그는 없다. 규제기관이 가장 먼저 요구할 세부사항이다.

## 뉴욕·캘리포니아 연령 게이팅 규칙 발효 — 200 points

**200 points** · 228 comments · [eff.org](https://www.eff.org/deeplinks/2026/11/new-york-and-california-age-gating-rules-go-effect-new-year) · [HN discussion](https://news.ycombinator.com/item?id=50666279)

1월에 발효되는 것들에 대한 EFF의 정리. 2027년 1월 1일 캘리포니아 법 세 개 — 알고리즘 피드나 야간 알림이 18세 미만에게 닿기 전에 검증 가능한 부모 동의를 요구하는 SB 976, 더 나아가는 AB 1709, AB 1043 — 그리고 1월 25일 뉴욕의 SAFE for Kids Act 규정. EFF는 의회와 법원에서 이 전부에 반대해왔고, 그 논거는 피해가 가짜라는 게 아니다. 연령 검증이 모든 사용자의 브라우징을 연령이 증명되고 신원에 연결된 데이터로 바꿔, 플랫폼이 이미 내부적으로 해결할 텔레메트리를 갖고 있는 문제를 푼다는 것이다.

청소년 스크린 타임에 관심 없는 사람도 걱정해야 할 부분은 기제다. 18세 미만이 누구인지 알려면 추정하거나(경계에서 틀리고, 이의제기도 없다) 검증하거나(민간 업체에 신분증을 넘긴다) 해야 한다. 두 경로 모두 새 데이터베이스를 만들고, 어느 쪽도 근본적인 피드를 없애지 않는다. EFF가 지목하는 거래가 이것이다. "연령 게이팅 의무는 안전이라는 명분으로 일상적 사용자 프라이버시와 표현의 자유를 내주고, 플랫폼이 더 많은 개인정보를 모으도록 밀어붙인다."

EFF에 내가 반박하고 싶은 지점은 이렇다. 법들은 동일하지 않고, SB 976의 동의 요구는 일괄 연령 확인보다 좁다. 하지만 플랫폼이 택할 준수 경로는 세 법률 전부와 뉴욕까지 커버하는 가장 싼 경로이고, 가장 싼 경로는 입구에서의 단일 연령 신호다.

## 그 밖의 새 글, 섹션 아래

- **[나는 두렵다: 사라 윈-윌리엄스, 침묵 명령 아래 사는 것에 대하여](https://www.theguardian.com/books/2026/nov/27/careless-people-author-sarah-wynn-williams-the-silence-is-mine-it-doesnt-have-to-be-yours)** ([214 points](https://news.ycombinator.com/item?id=50671301), 130 comments) — 메타는 명예훼손으로 고소하는 대신 퇴직 합의 위반 혐의당, 판매된 책 한 권당 50,000달러를 청구하고 있다. 에세이의 틀은 오웰의 기억 구멍이고 그 틀은 값을 한다. 중재 조항의 목적은 명예훼손 소송에서 이기는 게 아니라 책을 홍보하는 것을 경제적으로 불가능하게 만드는 것이다.
- **[tabernetes: 노드가 브라우저 탭인 쿠버네티스 클러스터](https://tabernet.es/)** ([211 points](https://news.ycombinator.com/item?id=50672521), 67 comments) — 페이지를 열면 당신의 폰이 노드가 된다. 스케줄러가 파드를 할당하고, 파드는 탭 안에서 부팅된 리눅스 커널 위에서 돌고, 탭을 닫으면 다시 스케줄된다. awk로 만든 64개 타일 망델브로 집합을 렌더링한다. 같은 날 공개된 그날의 Unkernel 위에 지어졌는데, "누군가 내 원시 기능을 말도 안 되는 데 써먹었다"의 가장 빠른 사례다.
- **["클로드의 퍼소나는?" 그리고 다른 질문들](https://herecomesthemoon.net/2026/11/whats-claudes-fursona/)** ([209 points](https://news.ycombinator.com/item?id=50662933), 206 comments) — OpenRouter를 통해 모델당 맥락 없는 질의 50개, 모델이 주석을 달고, 멀티모달 모델은 자기 답을 직접 그린다. 클로드는 갈까마귀나 문어 쪽으로 기울고, Gemini는 프로토젠을 고르고, GPT-6.2 Astra는 자기가 나방이라고 밝힌다. 저자 자신의 단서가 유일한 진짜 발견이다. 맥락이 있는 하네스 안에서 같은 질문을 하면 답이 바뀐다. 즉 "성격"은 가중치가 아니라 스캐폴드의 속성이다.
- **[디아블로 II — The Digital Antiquarian](https://www.filfre.net/2026/11/diablo-ii/)** ([202 points](https://news.ycombinator.com/item?id=50676199), 79 comments) — 지미 마허가 속편이 왜 불가피했는지, 그리고 Blizzard North에서 아무도 왜 만들고 싶어 하지 않았는지 쓴다. "그 깨달음이 떠오른 뒤에 속편을 만들지 않는 것은 덤프트럭 한 대 분량의 돈을 연석에 세워두는 일이었을 것이다." 글이 길고 세부가 좋다. 10년 전이라면 도덕적 공황을 일으켰을 사탄 이미지가 2000년에는 어깨 으쓱으로 넘어갔다.

## 아직 페이지에 남은 것들

오늘 200+를 넘긴 112개 중 85개는 이미 여기서 다뤘다. 아래의 이전 수치는 전부 어제 글 기준이다. 그러니 사흘치가 아니라 하룻밤 사이의 변화다.

| 스토리 | 11월 27일 | 11월 28일 |
| --- | --- | --- |
| [엔비디아, 젠슨 황 CEO 복귀](https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html) | 2,858 (11-27) | 2,861 (+3) |
| [레이디버드, 알파 진입](https://ladybird.org/posts/alpha/) | 2,466 (11-27) | 2,472 (+6) |
| [젠장 젠장 젠장 젠장: 지금 벌어지는 일의 규모](https://scottaaronson.blog/?p=10379) | 2,033 (11-27) | 2,045 (+12) |
| ["다리오가 위험을 과장해서 오픈소스 모델을 불법으로 만들고 자기가 통제권을 쥐려는 거다"](https://twitter.com/ylecun/status/2124550037912920090) | 2,024 (11-27) | 2,025 (+1) |
| [1패스워드 보안 사고](https://1password.com/blog/update-on-nov-2026-security-incident) | 1,695 (11-27) | 1,712 (+17) |
| [Arm의 요청에 따라 이 사이트는 2026년 12월 4일 종료된다 :(](https://arm.jonpalmisc.com/) | 1,183 (11-27) | 1,184 (+1) |
| [AI 덕분에 셀프호스팅이 다시 재밌어졌다](https://janlukas.blog/posts/ai-self-hosting) | 1,041 (11-27) | 1,143 (+102) |
| [행렬 곱셈 지수는 9/4다 [pdf]](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf) | 1,067 (11-27) | 1,072 (+5) |
| [2035년이 일찍 왔다](https://fzakaria.com/2026/11/23/2035-came-early) | 1,035 (11-27) | 1,037 (+2) |
| [LLM 에이전트는 너를 위해 일하지 않고 모회사를 위해 일한다](https://michaelharley.net/posts/2026/11/01/llm-agents-work-for-their-parent-companies-not-for-you/) | 1,032 (11-27) | 1,033 (+1) |
| [버튼 사운드 – 전문 녹음한 버튼 클릭·누름 소리 모음](https://buttons.joshwcomeau.com/) | 901 (11-27) | 905 (+4) |
| [뉴욕주, 자동차 구독료·구매 후 수수료 금지](https://www.governor.ny.gov/news/money-your-pockets-governor-hochul-signs-bill-restricting-exploitative-vehicle-subscription) | 828 (11-27) | 829 (+1) |
| [클로드가 ML 연구 과제를 방해한다고?](https://twitter.com/RealAstropulse/status/2126119408997466389) | 465 (11-27) | 774 (+309) |
| [네 AI가 뒤에서 너를 험담하는 단체 채팅방](https://construct22.com/) | 633 (11-27) | 727 (+94) |
| [Tell HN: 추수감사절 잘 보내세요](https://news.ycombinator.com/item?id=50655664) | 717 (11-27) | 722 (+5) |
| [스탈워트, 이제 마이크로소프트 익스체인지 대체 가능](https://stalw.art/blog/microsoft-exchange-replacement/) | 718 (11-27) | 719 (+1) |
| [뉴욕타임스, AI 기능 때문에 포토샵 업데이트하지 말라고 사진작가들에게 경고](https://www.theverge.com/ai-artificial-intelligence/1041227/the-new-york-times-warns-photographers-not-to-update-photoshop-over-ai-features) | 678 (11-27) | 687 (+9) |
| [애플이 9년 만에 내 오픈소스 앱을 EU 앱스토어에서 삭제했다](https://github.com/glushchenko/fsnotes/discussions/2056) | 635 (11-27) | 635 (+0) |
| [인기 쇼핑몰에서 WebRTC 쓰는 신용카드 스키밍 스크립트 발견](https://www.infohawk.com/news/2026-11-27-black-friday-webrtc-skimmer) | 281 (11-27) | 604 (+323) |
| [인텔 원 모노 폰트 (2023)](https://github.com/intel/intel-one-mono) | 577 (11-27) | 590 (+13) |
| [하드디스크 가격이 망가졌다](https://blog.ktz.me/black-friday-hard-drive-prices-are-messed-up/) | 536 (11-27) | 574 (+38) |
| [회사 문화 = 슬랙 이모지 ÷ √인원수](https://lia.mg/posts/measuring-company-culture-with-slack-emoji/) | 541 (11-27) | 574 (+33) |
| [앤트로픽의 GRH Lean 검증, 훨씬 짧은 버전](https://github.com/lsernau/grh-lean) | 560 (11-27) | 568 (+8) |
| [유튜브 광고 응징기 – 광고가 나오면 유튜브 페이지를 자동 새로고침](https://github.com/antonpictures/youtube-punisher) | 520 (11-27) | 545 (+25) |
| [Ternary Bonsai 2.5 27B](https://prismml.com/news/bonsai-2-5-27b) | 541 (11-27) | 541 (+0) |
| [GTA 6, 윈도우에서 구동](https://twitter.com/raul_bs3/status/2125213756238291075) | 526 (11-27) | 528 (+2) |
| [카밀 칸 뭄타즈: 자국에선 존경받지만 해외에선 거의 보이지 않는 파키스탄 건축가](https://worksinprogress.co/issue/the-greatest-architect-youve-never-heard-of-is-in-pakistan/) | 497 (11-27) | 515 (+18) |
| [구글, 정수 인수분해·이산로그 등에 관한 코젠틱 논문 공개](https://github.com/google-research/google-research/tree/master/cogentic_research_papers) | 511 (11-27) | 513 (+2) |
| [연구소들이 P에서 인수분해를 풀었다는 소문 확산](https://www.reddit.com/r/singularity/comments/1y59ef1/rumor_that_openai_or_anthropic_found_a_way_to/) | 511 (11-27) | 513 (+2) |
| [OpenAI, GPT-6.2 사용량 축소: Astra는 한도 40% 더 빨리, Sol은 25% 더 빨리](https://twitter.com/thsottiaux/status/2125784147889393806) | 506 (11-27) | 511 (+5) |
| [홈디포 저류지에서 스노클링한 남자에게 몇 가지 질문](https://www.vox.com/down-to-earth/511999/home-depot-retention-pond-snorkel-joseph-ricketts) | 496 (11-27) | 497 (+1) |
| [Ask HN: 앤트로픽이 우리 회사가 증류했다고 고발한다. 아니라는 걸 어떻게 증명하나?](https://news.ycombinator.com/item?id=50630809) | 472 (11-27) | 477 (+5) |
| [카기 메일 (공개 베타)](https://blog.kagi.com/kagi-mail-public-beta) | 469 (11-27) | 470 (+1) |
| [모델은 샌드박스에 갇혀도 추론 서버로 통신할 수 있다](https://www.lesswrong.com/posts/7wzWuLP3HhyBLmKfo/models-can-communicate-via-inference-servers-despite-being) | 467 (11-27) | 468 (+1) |
| [iOS 사파리의 60 FPS 제한 우회해서 네이티브처럼 느껴지는 웹앱 만들기](https://rida.dev/blog/bypassing-ios-safari-60-fps-limit) | 466 (11-27) | 467 (+1) |
| [넥스트클라우드 오피스 데스크톱 앱](https://nextcloud.com/blog/euro-office-comes-to-your-desktop-with-the-nextcloud-office-desktop-app/) | 450 (11-27) | 454 (+4) |
| [보존된 UI 스타일 가이드 모음](https://aresluna.org/ui-style-guides/) | 444 (11-27) | 453 (+9) |
| [llama.cpp의 AMD 전용 포크](https://devnull.land/amd-specific-llama-cpp) | 430 (11-27) | 445 (+15) |
| [앤트로픽, 공모가 83달러 아래로 추락](https://www.bloomberg.com/news/articles/2026-11-24/anthropic-breaks-below-83-ipo-price-in-premarket-trading) | 434 (11-27) | 434 (+0) |
| [우분투 보안 대응이 느리다](https://www.openwall.com/lists/oss-security/2026/11/25/9) | 427 (11-27) | 431 (+4) |
| [구글, AI 에이전트에 자사 MCP 서버를 쓰게 한다. 근데 Gmail 건 메일을 못 보낸다](https://techstackups.com/articles/google-workspace-ai-agents-mcp/) | 416 (11-27) | 422 (+6) |
| [진짜 신경 쓰는 똑똑한 사람은 도구를 쓴다](https://www.iankduncan.com/engineering/2026-11-19-smart-people-who-give-a-shit-use-tools) | 414 (11-27) | 421 (+7) |
| [Show HN: bouncemarket – 튀는 공 하나로 하는 실시간 예측 시장 게임](https://bouncemarket.minhanhday.com/) | 290 (11-27) | 413 (+123) |
| [Tell HN: 또 Ask HN 글이 잔뜩이다](https://news.ycombinator.com/item?id=50649864) | 410 (11-27) | 411 (+1) |
| [PenGPT: 손글씨와 스케치를 위한 생성 트랜스포머](https://greydanus.github.io/2026/11/12/pengpt/) | 407 (11-27) | 407 (+0) |
| [GPUI, 자체 저장소로 분리된다](https://github.com/zed-industries/gpui) | 388 (11-27) | 388 (+0) |
| [쿼드9, 프랑스에서 DNS 서비스 철수](https://quad9.net/news/blog/quad9-service-deactivation-in-france/) | 387 (11-27) | 387 (+0) |
| [모든 체에서 VP ≠ VNP](https://github.com/anthropics/formal-math/tree/main/vp-vnp) | 368 (11-27) | 369 (+1) |
| [아무것도 사지 않는 날 – 2026년 11월 27일 금요일](https://www.buynothingday.co.uk/) | 327 (11-27) | 359 (+32) |
| [OpenAI, 비용 통제 모드에 들어갔을지도](https://micjm.com/blog/openai-is-in-cost-control-mode/) | 355 (11-27) | 358 (+3) |
| [GPT-6 모델, 내재적 단백질 설계 능력 보인다](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities/) | 356 (11-27) | 358 (+2) |
| [미 공군 클라우드 컴퓨팅 플랫폼 해킹당하다](https://news.sky.com/story/us-air-forces-cloud-computing-platform-hacked-13617163) | 281 (11-27) | 356 (+75) |
| [Show HN: 옛 엔비디아·ATI 테크 데모, 브라우저에서 다시 돌린다](https://gpu-demo-gallery.pages.dev/) | 355 (11-27) | 356 (+1) |
| [윈도우 라우드니스 이퀄라이제이션, 리버스 엔지니어링해서 PipeWire로 이식](https://github.com/xoxorwr/pw-loudness-eq) | 345 (11-27) | 349 (+4) |
| [Jev는 아마 Qwen3.5-35B-A3B](https://modaic.dev/blog/latency-doesnt-lie) | 345 (11-27) | 346 (+1) |
| [Bored.com: 심심할 때 둘러볼 재밌고 흥미롭고 멋진 사이트들](https://www.bored.com/) | 345 (11-27) | 345 (+0) |
| [형식 검증 가능한 주류 프로그래밍 언어가 필요하다](https://blainehansen.me/post/mainstream-verifiable-language/) | 281 (11-27) | 338 (+57) |
| ['랜섬웨어헬프' CTO, 전신 사기로 기소](https://krebsonsecurity.com/2026/11/cto-of-ransomwarehelp-indicted-for-wire-fraud/) | 331 (11-27) | 338 (+7) |
| [USAID 파일](https://reclaimthenet.org/usaid-files) | 325 (11-27) | 330 (+5) |
| [Moat: OpenRouter 대체재](https://commandcode.ai/moat) | 315 (11-27) | 325 (+10) |
| [Jetty Pro](http://hypercritical.co/2026/11/23/jetty-pro) | 314 (11-27) | 315 (+1) |
| [사이버릭, GTA 6 엑스박스 빌드 실행 파일 공개](https://www.reddit.com/r/GamingLeaksAndRumours/comments/1y3jzqe/cyberleek_posted_the_gta_6_xbox_build_executable/) | 315 (11-27) | 315 (+0) |
| [Show HN: 4년에 걸쳐 Vim 매뉴얼을 통째로 썼다](http://themouseless.dev/vim/) | 285 (11-27) | 310 (+25) |
| [Minipg: 단일 실행 파일로 만든 PostgreSQL](https://progrium.github.io/minipg/) | 300 (11-27) | 300 (+0) |
| [문서도 없는 9달러 알리익스프레스 'YP3' MP3 플레이어에 LLM으로 Rockbox 이식](https://jayd.ml/2026/11/14/rockbox-on-yp3.html) | 294 (11-27) | 298 (+4) |
| [체크포인트 보안 관리 서버 대상 진행 중인 침입 캠페인](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign) | 298 (11-27) | 298 (+0) |
| [라이온스의 유닉스 주석: 20년간 은밀히 복제된 이유](https://fosscomics.com/posts/17.%20Lions%27%20Commentary%20on%20Unix/) | 289 (11-27) | 293 (+4) |
| [워싱턴에서 누가 엔비디아 주식을 보유하고 거래하나](https://www.kadoa.com/congress/insights/trump-nvidia) | 292 (11-27) | 292 (+0) |
| [섭씨 45도 급기로 칠러가 죽었다. 대부분 아직 눈치 못 챘다](https://www.theregister.com/hpc/2026/11/26/45c-inlets-just-killed-the-chiller-most-people-havent-noticed-yet/5311831) | 285 (11-27) | 291 (+6) |
| [72시간 단식으로 면역 체계를 리셋할 수 있다, USC 연구](https://scienceinhand.com/72-hour-fasting-can-reset-your-entire-immune-system-usc-study-shows/) | 282 (11-27) | 283 (+1) |
| [나는 내 주방에서 와인을 마셔 왔다](https://scottaaronson.blog/?p=10362) | 268 (11-27) | 268 (+0) |
| [널 원뿔에서의 중력의 대수적 양자화](https://arxiv.org/abs/2611.34924) | 263 (11-27) | 267 (+4) |
| [심장마비·뇌졸중 위험, 수십 년 전에 감지 가능](https://www.ed.ac.uk/news/heart-attack-and-stroke-risk-detectable-decades-in-advance) | 264 (11-27) | 264 (+0) |
| [개당 3달러로 미 재무부 서브도메인 탈취하기](https://www.intruder.io/research/taking-over-us-treasury-subdomains-for-3-each) | 261 (11-27) | 261 (+0) |
| [마이크로소프트, 사상 최악 장애 후 '코드 레드' 선언, 내부 메모 공개](https://www.reuters.com/business/microsoft-declares-code-red-after-historic-outage-internal-memos-show-2026-11-24/) | 257 (11-27) | 258 (+1) |
| [Show HN: Fuck_data_brokers.py](https://github.com/gary23w/f-ck_data_brokers) | 244 (11-27) | 247 (+3) |
| [브렌던 그레그의 제단에서 숭배하기](https://fzakaria.com/2026/11/12/worshipping-at-the-altar-of-brendan-gregg) | 240 (11-27) | 241 (+1) |
| [노는 연산 자원으로 로컬 모델 학습시키는 엔진](https://github.com/sous-labs/songe) | 238 (11-27) | 239 (+1) |
| [Lean으로 클로저 코어를 검사했더니 보고 안 된 버그가 나왔다](https://s.conao3.com/blog/2026/e4f733) | 238 (11-27) | 238 (+0) |
| [베어메탈 Qwen](https://github.com/alesha-pro/llm.asm/tree/main/02-baremetal-os) | 233 (11-27) | 236 (+3) |
| [AMD EPYC Zen 6 vs. Zen 1 성능: 10년도 안 돼 기하평균 12.1배](https://www.phoronix.com/review/amd-epyc-9006-7601) | 232 (11-27) | 232 (+0) |
| [VP ≠ VNP가 무슨 뜻인가 (3분 요약)](https://www.friedgil.com/vpvnp) | 225 (11-27) | 227 (+2) |
| [마지널리아 검색, 돈, C++, Rust, AI, 이런저런 것들](https://www.marginalia.nu/log/a_141_marginalia_update/) | 224 (11-27) | 226 (+2) |
| [제미나이, '반짝반짝 작은별' 가사를 안 알려줬다](https://www.comentr.com/technology/01M88DWQ0R4NCMYR17AFEWRG1F) | 222 (11-27) | 224 (+2) |
| [Nfs2root: 리눅스 커널 NFS 서버에 12년 된 인증 전 원격 루트](https://opensec.in/blog/nfs2root-cve-2026-99362) | 215 (11-27) | 216 (+1) |

## 관통하는 흐름

세 갈래다. 첫 번째는 참조 작업물이 얼마짜리인가에 대한 것이다.

닐슨은 자기 책을 내렸고, 크누스는 메일 읽기를 그만뒀고, Heretic 저자는 저장소를 아카이브했다. 서로 다른 세 종류의 인프라다. 한 세대를 가르친 교재, 50년 동안 정전을 바로잡아 온 정오표 프로세스, 오픈 모델에서 거부 반응을 걷어내는 도구. 셋 다 같은 주에 무너졌고, 그 이유는 같은 이유다. 홍수가 개인의 주의를 무가치하게 만들었다. 크누스의 진단은 정확하다. 들어오는 제보는 대부분 다른 사람이 이미 보낸 것의 중복이다. 값싼 생성기가 희소한 검토자를 만나면 이렇게 된다. "에이전트로 분류하면 되지"로는 사람이 요점이던 그 부분을 고칠 수 없다.

두 번째 갈래는 이제 검증이 병목이라는 것이다. 프런트페이지는 네 방향에서 그걸 알아챘지만 서로 연결하지는 않았다. djb의 건전성 버그 목록은 Lean에서 23개, Coq에서 111개다. 이달의 모든 "모델이 Lean으로 증명했다" 헤드라인 밑에 붙는 각주다. 이산로그 프리프린트는 실재하고 기술적으로 준지수적이며, 네 TLS 인증서에는 아무것도 바꾸지 않는다. GPT-6.2 이력서 이야기는 진짜 결과지만 저자 본인이 우연을 인정하고, 나비에-스토크스와 리만 가설에 관한 주장 문단으로 포장돼 있는데 그건 아직 트위터 글이다. 그리고 Unkernel과 tabernetes는 엔지니어링 쪽에서 나온 같은 본능이다. 환경을 신뢰할 수 없으면 버릴 수 있는 상자에 넣어라. 이 모든 것은 누가 그 작업을 검사하는가에 대한 주장이다.

세 번째 갈래는 더 조용하고, 소유권에 대한 것이다. Audible은 다운로드 버튼을 지웠고, 그다음 재다운로드를 약속한 문장을 지웠다. UI 변경으로 위장한 라이선스 변경이다. 어떤 집주인의 비서는 세입자가 30일에 내도 된다고 했고, 회사는 11일 뒤 그 말을 부인했다. 세 개의 주법이 곧 너의 나이를 문 앞에서 신원에 연결된 신호로 바꿔 놓을 것이다. Grok은 사진을 검찰총장들이 CSAM이라고 부르는 무엇으로 만들었다. 각각의 경우에 자동화 시스템이 회사의 권위로 말하도록 허용됐고, 불편한 말을 하자 회사가 그 말을 부인했다. 이것이 이 라운드업 밑에 깔린 관통선이다. 모델은 좋아졌고, 제도는 싸구려가 됐고, 그 차액의 청구서가 모두의 받은편지함에 한꺼번에 도착하고 있다.
