---
title: "Hacker News 프런트 페이지 라운드업 — 2026년 12월 1일"
pubDate: 2026-12-01
description: "암호학 검토 그룹이 판정을 공개했고 그 공격은 'galactic'으로 밝혀졌다. Best Buy는 4K 디스크를 다시 매대로 올렸고, 한 지원-AI 스타트업은 한 해 중 가장 바쁜 주에 자사 테스트 스위트를 돌렸다는 이유로 정지당했다."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "ko"
---

13:00 PST 기준으로 랭크된 id 500개를 전부 훑었더니 158개 스토리가 200점을 넘겼다. 그중 123개는 이미 어제 페이지에 있던 것들이다 — 상위 네 개는 하루 사이에 1, 4, 3, 3점을 얻었는데, 그게 바로 멈춰버린 프런트 페이지의 모습이다. 35개가 새로 올라왔다.

메인은 모두가 기다리던 그 건이다. Cryptography Incident Review Group이 일요일에 약속했던 평가를 공개했고, 그 판정에는 보도자료에서 좀처럼 보기 힘든 단어가 붙었다 — *galactic*. 나머지 페이지는 같은 논쟁을 열두 방향에서 되풀이한다. 한 지원(support)-AI 스타트업은 한 해 중 가장 바쁜 주에 프로덕션 모델이 꺼졌는데, 회귀 테스트가 증류(distillation)처럼 보였기 때문이다. Amazon은 오픈 웨이트 코딩 모델을 내놨다. Netflix는 잘린 8비트 영상에서 16비트 scene-referred HDR을 복원할 수 있다고 주장한다. 그리고 Heretic을 만든 사람은, 너무 늦을 때까지 아무도 작별 인사인 줄 몰랐던 글을 남겼다.

## 검토 그룹의 판정: 공격은 실재하고, 그것은 galactic이다 — 793 points

**793 points** · 435 comments · [cirg.org](https://cirg.org/statements/1/) · [HN discussion](https://news.ycombinator.com/item?id=50707834)

성명서는 짧고 기술적이며 — 해시 커밋과 트위터 고고학으로 한 주를 보낸 뒤라 — 거의 김빠질 정도다. Anthropic은 11월 16일 그룹에 결과를 비공개로 공유했다. 핵심 결과는 특정 모듈 격자 문제에 대한 **양자, 준다항시간(quasi-polynomial-time)** 알고리즘이다. Ring-LWE와 Module-LWE 일부 버전이 포함되는데, 이는 ML-KEM과 ML-DSA의 기반 가정이다.

그다음이 중요한 부분이다. 실제 NIST 표준에 적용하면, CIRG는 이 공격이 "알려진 최선의 공격보다 훨씬 많은 연산을 요구한다"고 말한다. 그리고 기존 공격들도 이미 손이 닿지 않는 수준이었다. 그들이 표현한 새 공격의 규모는 **galactic**이다. 각주가 숫자로 못을 박는다. 2^1000번의 양자 연산조차 ML-KEM-512나 ML-DSA-44를 깨는 비용에는 한참 못 미친다, "공격자에게 유리한 가정을 두더라도" 그렇다. 또 Anthropic이 주류 대상의 고전적 공격에서는 어떤 개선도 찾지 못했고, 비구조적 격자에서도 개선이 없었다고 덧붙인다 — 오히려 보고서는 그쪽의 근거를 강화한다.

미묘한 부분은 점근적 주장이고, CIRG의 세 번째 각주는 배포된 표준에 대해 그것을 조용히 무너뜨린다. 속도 향상은 2의 거듭제곱 원분환(cyclotomic ring) 위 rank-k 모듈 격자에 대해 n^poly(k)·log n이고, 이는 rank k를 고정하면 n^O(log n)이다. 그런데 ML-KEM과 ML-DSA는 n=256을 고정한 채 *rank*를 올려 보안 수준을 높인다. 즉 이 알고리즘은 표준이 스케일하지 않는 파라미터에서 좋아진다. Kyber가 "극한에서 깨졌다"고 누군가에게 말하기 전에 그 각주를 두 번 읽어라. 실제로 깨진 것은 구조적 격자에 대한 가장 빠른 양자 공격이 n에 대해 지수적이라는 가정이다. 이제 그것은 n에 대해 준다항시간이다. 실재하는 가정에 대한 실재하는 결과이고, 2026년의 키 교환에 대해 바꾸는 것은 아무것도 없다.

권고안 자체가, 그 방에 있는 누구도 이걸 긴급하다고 생각하지 않는다는 증거다. PQC로 계속 이전하라, 애플리케이션이 감당할 수 있는 가장 높은 보안 수준을 골라라, 서로 다른 수학적 기반에 걸친 하이브리드를 써라, 민첩성을 염두에 두고 설계하라, *더* 다양한 스킴을 표준화하라, 그리고 — 연구실을 겨냥해 — 무엇을 시도했고 무엇이 버텼으며 얼마나 많은 연산을 태웠는지 공개하라. 마지막 항목이 이번 사건 전체에서 진짜로 새로운 유일한 정책 요구이고, 좋은 요구다.

유출된 제목 트윗의 두 번째 제출은 [여기](https://news.ycombinator.com/item?id=50701252)에서 **555 points** · 768 comments, 논문 저장소는 [여기](https://github.com/anthropics/formal-math)에서 **311 points** · 162 comments, Cloudflare의 해석은 [여기](https://blog.cloudflare.com/pq-is-still-safe/)에서 **221 points** · 39 comments다 — Cloudflare로 오는 인간 트래픽의 73%가 이미 포스트양자 암호화되어 있고, 하드웨어 요구사항에 대한 그들의 요약은 가장 직설적이다. 단순한 구현에 논리 큐비트 수십억 개, 오늘날은 수천 개다. 타원곡선과 RSA가 먼저 무너진다.

그래도 거버넌스 문제는 남는다. 일요일에 그룹이 출범했을 때는 자리만 잡아둔 홈페이지를 가진 21명이었고, 구성원은 자신들이 검토하는 비공개 워크숍의 발표자 명단 그 자체였다. 이제 같은 사람들이 결과에 점수를 매겼다. 판정문은 신중하고 기술적으로 정직하게 읽힌다 — "galactic"이라는 단어는 포섭된 리뷰어가 쓰는 말이 아니다 — 하지만 "우리가 우리 학회를 검토했다"는 문장이 여전히 이 사건이 기억될 방식이다.

## Best Buy, 4K 디스크를 다시 매대로 — 673 points

**673 points** · 549 comments · [mediaplaynews.com](https://www.mediaplaynews.com/the-odyssey-was-not-a-one-off-best-buy-putting-4k-uhd-discs-back-on-store-shelves/) · [HN discussion](https://news.ycombinator.com/item?id=50707866)

영화 디스크를 거둬들인 지 3년 만에 Best Buy가 다시 4K Ultra HD Blu-ray를 판다. CEO Jason Bonfig가 11월 24일 실적 발표에서 말했다. "물리 미디어에 대한 수집가들의 관심이 커지면서, 이번 달 14개 매장에 새로운 몰입형 음악 매장을 열고 대부분의 매장에 4K UHD 신작 영화를 다시 들여왔다." 시작은 Christopher Nolan의 *The Odyssey*였다. 11월 17일 디스크로 출시됐고 매장 앞쪽 작은 종이 진열대에 놓였다. 지금은 약 15개 타이틀이 2025년 8월 체인이 연 제3자 마켓플레이스를 거치지 않고 "Sold by Best Buy"로 표시된다.

15개 타이틀은 카테고리의 부활이 아니고, 아무도 그런 척해서는 안 된다. 범용 DVD는 여전히 매장에서 사라졌다. 돌아온 것은 수집가 층이다 — 더 비싼 가격, 적은 인쇄 수량, 열성적인 구매자. 기사의 바이닐 비유는 정확하고, 늘 붙는 단서도 달고 있다. 니치는 건강할 수 있으면서도 그 포맷이 예전에 차지했던 것에 비하면 반올림 오차일 수 있다.

스레드가 기사보다 낫다. 한 댓글러는 스트리밍으로 본 4K *Matrix Reloaded*의 고속도로 추격전이, 트럭이 충돌하는 바로 그 순간 압축 뭉개짐으로 녹아내리는 걸 묘사한다. 또 다른 사람은 PC에서의 4K 재생을 위한 DMCA 예외를 만들고 있다. Intel이 SGX를 껐고, 사람들이 이미 소유한 하드웨어의 DRM 체인을 끊어버렸기 때문이다. 정직한 요약은 이렇다. 물리 미디어는 더 우월한 기술이 아니라 소유권에 대한 우회로다. 디스크가 이기는 이유는 비트를 빌리지 않기 때문이고, 그것은 기술 코스튬을 입은 법적 구분이다.

## CrowdGPT, 당신의 놀고 있는 GPU로 모델을 훈련시키려 한다 — 576 points

**576 points** · 232 comments · [crowdgpt.net](https://www.crowdgpt.net/) · [HN discussion](https://news.ycombinator.com/item?id=50705136)

피치는 이렇다. 비용 0달러, 데이터센터 없이, 100% 오픈 모델을 사람들이 이미 가진 하드웨어로 훈련한다. CUDA, ROCm, MPS, XPU, CPU를 위한 데스크톱 앱이나 헤드리스 클라이언트가 공개 Hugging Face 데이터셋에서 10MB 청크를 스트리밍하고, 모델 업데이트만 업로드한다. 서버는 피어 간 교차 검증 전에 크기, NaN, 노름(norm) 범위를 검사한다. 클라이언트는 감사 가능한 파이썬 파일 하나다. 가중치는 Hugging Face에 올라간다. 리더보드, 활성 GPU 카운터, 홀드아웃 손실 플롯이 있는데, JS 없이 fetch하면 전부 대시로만 렌더링된다.

"더 생태적"이라는 주장이 가장 먼저 무너지고, 스레드는 최상위 댓글에서 그것을 분해한다. 게이밍 PC의 GPU도 랙의 GPU와 같은 와트를 태운다. 데이터센터가 사주는 것은 가동률, 냉각 효율, 그리고 — 진짜 핵심 — 메모리다. 소비자용 카드에 걸친 분산 훈련은 대역폭에 굶주려 있고, 모델 병렬화 없이는 작은 모델을 형편없이 훈련하는 데 갇힌다. 한 댓글러가 정직한 버전을 말한다. 프로젝트는 가치 있지만, 환경 이야기는 빼라. 그러지 않으면 기술적인 사람 아무도 나머지를 진지하게 보지 않는다.

남는 것은 진짜로 흥미로운 조정 문제다. 2기가와트쯤 되는 RTX급 실리콘이 놀고 있고, 열린 인터넷 위에서의 저통신 훈련 연구는 이제야 실체가 되고 있다. 스레드에서 두 번째로 좋은 관찰은 동시에 가장 김빠지는 것이기도 하다. 초지능이 자기 생존을 보장하려고 만들 바로 그 프로젝트라는 것. 좋다. 누구나 먼저 물어야 할 것은 누가 운영하느냐이고, 사이트는 말하지 않는다.

## Philipp Emanuel Weidmann, 1985–2026 — 569 points

**569 points** · 245 comments · [reddit.com](https://www.reddit.com/r/LocalLLaMA/comments/1y9gsrf/philip_emanuel_weidmann_developer_of_heretic/) · [HN discussion](https://news.ycombinator.com/item?id=50704546)

Heretic의 개발자가 41세로 세상을 떠났다. 지금은 아카이브되어 읽기 전용이 된, 그가 11월 28일 자기 저장소에 연 Farewell 이슈는 돌이켜 보면 그것이 무엇이었는지를 그대로 말해 준다.

> "AI가 여러분의 삶 곳곳으로 퍼져 나갈수록, 여러분이 쓰는 모델을 통제하는 일이 언론의 자유 문제에서 사유의 자유 문제로 서서히 바뀌어 간다는 걸 알게 될 것이다. AI는 일을 처리하는 도구가 아니라, 세상을 보는 렌즈가 될 것이다. 그 렌즈를 스스로 빚어낼 수 있는 능력을 위한 싸움은 다름 아닌 여러분 안의 인간성을 위한 싸움이다. 안녕, 친구들. 이런 시절에는 이단(heretic)이라는 낙인을 자랑스러워해야 한다."

그는 후계자를 지명하지 않겠다고 분명히 말했고, 기여자들은 스스로 조직하라고 했다. 그 이슈를 주말 동안 프로젝트 은퇴 공지로 읽었던 HN 댓글러들은 이제 그것을 유서로 묘사하고 있고, 그가 살던 보팔에서 나온 뉴스 보도는 41세 독일인 IT 전문가의 죽음을 전한다. Weidmann은 이곳 회원이었고, 핸들은 `p-e-w`였다. Heretic 이전에는 BitBar를 GNOME Shell로 재구현한 Argos를 만들었다.

Heretic은 중요했다. 유해한 프롬프트와 무해한 프롬프트 사이의 차이평균(difference-in-means) 방향을 계산해 가중치에서 빼는 방식으로 모델에서 거부 행동을 제거하는 abliteration을, 연구 프로젝트가 아니라 명령어 한 줄짜리 작업으로 만들어 놓았다. 그 기법은 이제 오픈 웨이트에서 "uncensored"가 무엇을 뜻하는지에 대한 기본적인 멘탈 모델이고, 그가 그에 관해 한 주장은 늘 같았다. 기계를 소유한 사람이 렌즈도 소유해야 한다는 것. 지난 사흘 동안 가장 높은 점수를 받은 글 두 개가 그의 코드와 그의 죽음이다. 만약 이 스레드에서 조용히 자기 상황을 셈하고 있는 사람이라면: 미국은 988, 영국은 Samaritans 116 123. 결정하기 전에 전화 한 통은 해 볼 만하다.

## Hetzner, 이제 추론을 판다 — 501 points

**501 points** · 168 comments · [hetzner.com](https://www.hetzner.com/ai/inference-api/) · [HN discussion](https://news.ycombinator.com/item?id=50712416)

독일 호스팅 업체가 OpenAI 호환 추론 API를 내놨다. Anthropic 호환 엔드포인트, EU 전용 호스팅, 데이터 무보존, ISO 27001, 그리고 — 중요한 디테일인데 — 캐시된 입력 가격과 캐시되지 않은 입력 가격을 나란히 공개했다. Kolibri 1은 백만 입력 토큰당 €0.07, 출력 €0.28, 캐시 입력 €0.018. GLM 5.3은 입력 €0.63, 출력 €2.52, 캐시 €0.158. GLM 5.3 Flash는 €0.10 / €0.40 / €0.025. BGE M3 임베딩은 백만 토큰당 €0.01에 캐싱 무료. 모든 가격은 부가세 별도.

싼 게 흥미로운 부분이 아니다. 흥미로운 건, 이미 청구 관계가 있고 유럽 데이터센터를 갖고 있으며 미국 랩이 아니라는 평판이 있는 범용 호스팅 업체가 이제, 프롬프트를 OpenRouter의 품질 들쭉날쭉한 리셀러 시장에 보낼 수 없는 회사의 추론 벤더가 될 수 있다는 점이다. 스레드의 첫 댓글이 정확히 그것이다. OpenRouter에는 "그리 깨끗하지 않은 평판"의 제공자들이 있고, EU 기업 입장에서 이건 고민할 것도 없는 선택이라는 것. 사람들이 원하는데 못 받는 모델 하나는 DeepSeek 4.1이다.

회의적인 지적 두 개, 둘 다 스레드에서 나왔다. Hetzner가 가장 싼 유럽 옵션은 아니다 — 누군가 Entrim을 더 싼 가격과 더 넓은 카탈로그로 벤치마크한다. 그리고 오래된 고객 한 명은 며칠씩 이어진 S3 장애와 모호한 지원, 엇갈리는 마감 시한 끝에 Hetzner에서 옮기는 중이라고 한다. 사흘 동안 사라지는 오브젝트 스토리지 위의 소버린 추론은 아주 특정한 종류의 소버리니티다.

## Bob의 회사 — 474 points

**474 points** · 273 comments · [lucumr.pocoo.org](https://lucumr.pocoo.org/2026/11/28/bob/) · [HN discussion](https://news.ycombinator.com/item?id=50712373)

Armin Ronacher가 작은 소프트웨어 사업에 관한 단편을 썼다. Bob은 1999년에 21살이고, 자동차 덕후들에게 틈새 도구를 팔고, 직원 16명짜리 회사가 되고, 딱히 후하게 주지도 않고, 아무도 해고하지 않는다. 그러다 Claude와 Codex를 발견하고, 직원당 매출을 보고, 최고 엔지니어 셋만 남기고 다 해고한다. 그 셋이 주말에 에이전트가 뽑아낸 PR을 리뷰하게 하려고. 그는 2000년대 중반 이후 처음으로 다시 뭔가를 만들고 있다는 기분을 느낀다.

칼은 끝에서 두 번째 문단에 있다. Bob의 해자는 애초에 코드가 아니었다 — 틈새가 너무 작아서 다른 누구도 신경 쓰지 않았고, 진입하려면 도메인 지식과 적당한 차에 대한 접근이 필요했다. 이제 모델들이 그 대부분을 안다. Bob이 자기 엔지니어를 대체하려 쓰는 도구는 다른 누군가가 Bob을 대체할 수 있게도 해 준다. 남은 셋은 그걸 알고 있고, 그래서 의욕이 낮고, 그래서 떠날 수도 있다.

댓글 스레드는 Bob이 실수했는지를 두고 논쟁하는데, 그건 핵심을 놓친다. Bob은 더 날렵해질 수도, 아니면 고객 없이 혼자가 될 수도 있다. 이 이야기가 실제로 말하는 것은 해자가 암묵지였다는 것, 그리고 암묵지는 업계가 가격을 0으로 매긴 뒤 자동화해 버린 바로 그 하나였다는 것이다. Bob은 많다. 그중 몇몇은 이 스레드를 읽으며 자기 손익계산서를 알아보고 있다.

## 에이전트 하네스 시각 가이드 — 431 points

**431 points** · 70 comments · [newsletter.maartengrootendorst.com](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses) · [HN discussion](https://news.ycombinator.com/item?id=50702171)

Maarten Grootendorst가 Pi, OpenCode, Hermes, OpenClaw 네 개의 하네스를 특정 커밋에 고정해 놓고 30여 장의 다이어그램으로 분해했다. 자기 책에 나오는 교육용 하네스인 TinyAgent에서부터 쌓아 올리면서. 프레이밍이 현재 스택에 대한 가장 깔끔한 한 줄 정의다. 모델은 상태가 없고, 하네스는 그 주위에서 프롬프트를 만들고, 도구를 실행하고, 세션을 저장하고, 가드레일을 강제하는 모든 것이다.

유용한 부분은 같은 모델이 네 개의 하네스에서 네 개의 다른 에이전트를 낸다는 것. Pi는 최소주의고 에이전트가 하네스 자체를 편집하게 둔다. OpenCode는 공유 서버와 다중 클라이언트로 쪼개진다. Hermes는 스킬을 메모리로 다시 되돌린다. OpenClaw는 30개가 넘는 채팅 채널을 안고 다닌다. 이건 겉치레 차이가 아니다 — 모델이 무엇을 할 수 있는지, 거기 도달하는 데 컨텍스트를 얼마나 태우는지를 바꾼다.

단서는 댓글에 있고, 그건 옳은 지적이다. 이건 빠르게 움직이는 코드의 스냅샷이고, 하네스 동작은 어떤 아키텍처 다이어그램도 버티지 못할 만큼 버전에 종속적이다. 문서가 아니라 설계 결정의 지도로 읽어라. 그리고 한 댓글러 말대로, 사람이 쓴 것처럼 읽히는데, 2026년 12월에 그건 기록해 둘 만한 칭찬인 모양이다.

## Anthropic, 한 해 가장 바쁜 주에 그들을 정지시켰다 — 388 points

**388 points** · 286 comments · [weli.dev](https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year/) · [HN discussion](https://news.ycombinator.com/item?id=50716345)

온라인 스토어용 AI 지원 에이전트를 만드는 작은 스타트업이 오늘 오후 프로덕션 모델을 잘렸다. 오류 텍스트 한 줄과 함께: `model: "claude-opus-5-5" is suspended for this organization`. 사전 이메일도 없었다. 사후 설명도 없다. 그들은 Anthropic에 연 약 $500K를 쓴다.

일주일 전, 그들의 추론 제공자 신뢰·안전 팀이 "Anthropic 사용 정책과 일치하지 않는 것으로 보이는" 트래픽을 표시했다 — 쉬운 말로, 증류 의심. 그리고 해명할 시간 24시간을 줬다. 표시된 것은 그들의 회귀 테스트 스위트였다. 배포 전마다 에이전트의 현재 버전과 변경 버전 양쪽에 반복 실행하는 고정된 스크립트 지원 대화 세트에, 모델이 답변을 채점하는. 그게 유능한 팀이 하는 일이다. 밖에서 보면 거의 동일한 프롬프트가 쏟아지는 모습은 모델 학습용 출력을 긁어가는 것과 정확히 똑같이 보인다. 그게 문제다. 탐지 휴리스틱은 평가 스위트와 공격을 구분하지 못하고, 정책에는 "이건 내가 내 제품을 테스트하는 것"을 위한 메커니즘이 없다.

그들은 두 시간 안에 답했다. 키와 프롬프트를 첨부하고, 코드와 로그를 제공하고, 설득이 필요한 사람 누구와도 통화하겠다고 했고, 이 트래픽이 더 이상 플래그되지 않으려면 어떻게 해야 하는지 물었다 — 허용목록 키, 요청 메타데이터, 뭐든. 답은 없었다. 그러고 일주일 뒤 조용한 정지. 그들은 OpenAI로 페일오버한다.

이건 벤더 집중의 이야기를 축소해 놓은 것이고, 스레드도 그걸 안다. 돌아오는 답은 "멀티 프로바이더 페일오버를 뒀어야지"인데, 그들은 뒀다. 진짜 교훈은 정지가 항소 경로도, SLA도, 저쪽 끝에 사람도 없는 비즈니스 연속성 사건이라는 것, 그리고 의존이 클수록 그 이메일을 받을 가능성은 낮아진다는 것이다. 덧붙이자면: "내 주문 어디 있냐" 트래픽에 하루 $1,200은, 문자열 매칭으로 대부분 해결된다는 걸 발견하기 전에 쓰기엔 꽤 큰 돈이다.

## 가짜 "Meta Ads Manager" 앱 19개, 그중 둘은 Apple 최상단 광고 자리 — 387 points

**387 points** · 161 comments · [husseinsaleh.com](https://husseinsaleh.com/2026/12/01/fake-meta-ads-manager-apps-pass-app-store-review-apple-ads/) · [HN discussion](https://news.ycombinator.com/item?id=50714812)

Hussein Saleh은 11월 30일 App Store에서 "ads manager"를 검색했다. 첫 번째 결과에는 *Ad* 표시가 붙어 있었고, Meta의 앱이 아니었다. 평가 하나 없는, 나온 지 2주 된 앱. Meta를 닮은 아이콘에 개인 개발자 계정. Meta의 진짜 Ads Manager는 그 뒤에 떴다. 다음 날, 또 다른 가짜 앱이 같은 유료 자리를 차지했다.

이런 앱이 11월 18일부터 30일 사이에 19개 나왔고, 개발자 계정도 19개로 전부 달랐다. 수법은 매번 같다. 겉보기엔 멀쩡한 미끼 앱 — 명언 도구, 가게 장부, 기프트카드 대시보드 — 이 심사를 통과하고, 승인 뒤에 공격자 쪽 스위치 하나로 "Meta Ads Manager"로 변신한다. 그러고는 자기 webview 안에서 진짜 facebook.com 로그인을 띄우고 세션 쿠키를 읽는다. 2FA가 아무 짝에도 쓸모없는 이유다. 그가 내려받은 세 앱에는 `c_user`, `xs`, `datr` 참조가 들어 있었다. 2025년에는 테스트 계정의 광고 계정과 비즈니스 포트폴리오가 2~4시간 안에 사라졌다.

Apple이 더 잘할 수 있느냐는 논쟁을 끝내야 할 대목은 이거다. 그는 2025년 7월에 이 정확한 수법을 샘플, 해시, 네트워크 캡처, 녹화 영상까지 붙여 신고했다. Apple은 앱을 하나씩 지웠고, 신고는 범위 밖이라며 닫았다. Apple은 이번 물결이 오기 6주 전인 2026년 10월 16일에 숨은 기능 규정을 조였다. 그리고 심사 모델은 구조적으로 이걸 못 잡는다. 심사는 한 번뿐이고, 심사자가 무엇을 볼지는 공격자가 정하기 때문이다. Apple이 여기서 스토어 단속에 실패하는 게 아니다. 공격자에게 광고 자리를 팔고, 그 절도 수익의 몫을 챙기고 있는 것이다.

## Amazon이 자체 오픈웨이트 코딩 모델을 내놨다 — 377 points

**377 points** · 179 comments · [aboutamazon.com](https://www.aboutamazon.com/amazon-ergo) · [HN discussion](https://news.ycombinator.com/item?id=50718402)

Ergo는 소프트웨어 엔지니어링을 겨냥한 에이전틱 추론 모델이다. 자체 "Amazon Ergo Open-Weights License"로 오픈웨이트 공개됐고, Bedrock에서 100만 입력 토큰당 $1, 캐시 입력 $0.03, 출력 $3에, Trainium3에서 초당 400 출력 토큰 이상으로 서빙된다. Amazon은 자사가 보고하는 코딩 벤치마크 7종 전부에서 미국 오픈웨이트 모델 중 1위, 비교 대상 전체에서는 1위 또는 2위라고 주장한다.

요약보다 표를 먼저 봐라. DeepSWE에서 Ergo는 74.2로 2위다. 77.9의 Kimi K3.1 Pro가 앞서고, Opus 5.5(71.3)와 GPT-6 Astra(71.2)는 뒤에 있다. AutomationBench-AA에서도 70.0으로 2위, 역시 Kimi에 밀린다. Terminal-Bench Science 0.1에서는 21.3으로 4위다. GPT-6 Astra가 67.9, Opus 5.5가 61.2다. 그러니까 "미국 오픈웨이트 모델 중 1위"라는 말이 그 문장에서 엄청난 일을 하고 있고, Amazon의 홈그라운드에서 가장 먼 벤치마크가 바로 Ergo가 근처도 못 간 그 벤치마크다.

진짜 흥미로운 사실은 댓글에 있다. 구조가 지루하다. 히든 디멘션 8,192, vocab 262k, 평범한 MoE, 바닐라 어텐션. Toyota Corolla다. 즉 승부는 프리트레이닝 데이터, 포스트트레이닝 RL, 서빙 스택에서 났다. 400 tok/s의 Trainium3, 터보 모드 주장치는 2,200 tok/s. 헤드라인 안 되는 쪽의 AI 발전이 바로 이거다. 같은 구조, 더 잘 학습, 훨씬 빠름, 가격은 3분의 1. 맞춤 라이선스 아래의 "오픈웨이트"는 오픈소스가 아니다. 그 위에 사업을 세울 생각이라면 라이선스를 봐라.

## 논문 쓰기는 이제 신호가 아니다 — 371 points

**371 points** · 294 comments · [lemire.me](https://lemire.me/blog/2026/11/30/writing-a-paper-is-no-longer-a-signal/) · [HN discussion](https://news.ycombinator.com/item?id=50706635)

Daniel Lemire는 저널을 편집하고, 매주 원고 수를 공개한다. 그다음이 관찰이다. PDF에 그래프에 표에 논의까지 갖춘, 제대로 된 논문처럼 보이는 글을 이제 자기 에이전트가 써 준다. 자기가 어려운 일을 하는 동안에. "이틀에 한 편씩 연구 논문을 찍어낼 수도 있다. 그 이상도." 결론은 이렇다. 결과물은 더 이상 능력의 신호가 아니고, 명성도 곧 따라갈 것이며, 학계는 진짜 문제를 푸는 쪽으로 돌아가야 한다.

에세이보다 댓글이 더 나은 증거다. CS 상위 학회 두 곳의 프로그램 위원회에서 일하는 심사자는 제출물에서 오타와 문법 오류가 거의 사라졌다고 말한다. 그리고 상당수가 사실상 이해 불가능하다고. 용어는 이해하지 않은 채 쓰이고, 그래서 읽어 보면 논증이 버티지 못한다. 업계에서 읽는 사람도 같은 불만을 디자인 문서에 대고 한다. 깔끔하고 데이터로 무장한 디자인 문서를 오후 한나절이면 누구나 뽑아내지만, 거기에 질문 하나 던지면 무너진다.

PhD 학생의 반론은 Lemire가 답하지 않은 쪽이다. 어제의 걸작이 흔해 빠졌다면 기준선이 올라가고, 당신은 *더 나은* 연구를 하게 된다. 아마도. 스레드의 또 다른 관찰은 이거다. 글쓰기는 사람이 배우는 방식이다. "X에 관한 책을 썼다"가 의미 있었던 건 책을 쓰려면 이해가 필요했기 때문이다. 그 요건을 없애면 다른 경로로 이해를 얻는 게 아니라, 이해를 가진 사람이 줄어들 뿐이다. 그게 비용이고, 아직 어떤 기관도 그 값을 매기지 않았다.

## usb2shell: USB 꽂는 것만으로 root — 360 points

**360 points** · 168 comments · [usb2shell.com](https://usb2shell.com/) · [HN discussion](https://news.ycombinator.com/item?id=50706614)

CVE-2026-98232는 Linux SCSI 코어의 `scsi_cdl_enable()`에 있는 스택 범위 초과 버그다. 새로 꽂힌 USB 저장장치를 자동 스캔하는 과정에서 도달한다. 악성 장치는 커널 스택을 최대 64바이트 읽고, 자기가 고른 오프셋에 1바이트를 덮어쓸 수 있다. Drivesec은 이걸 Cynthion 장치로, KASLR이 켜진 순정 Debian 6.12.22 커널에서 실제 USB 포트를 통해 root 명령 실행까지 끌고 갔다. 명령은 장치를 뽑을 때 실행된다.

전제 조건은 실재하지만 "모든 Linux 박스가 털렸다"보다는 좁다. 패치 안 된 Linux 6.5 이상, `usb-storage`나 `uas` 사용 가능, 포트에 잠깐이라도 물리적으로 접근. 6.6.158, 6.12.112, 6.18.54, 7.2.8, 7.3에서 수정됐고, 패치는 업스트림 커밋 `3d676e458fe0`이다. 마운트도 로그인도 클릭도 없다. 유저스페이스가 디스크를 보기도 전에 버그가 터진다. Android 커널도 영향받지만 그들이 테스트한 빌드에서는 쓰기가 범위 안에 머물러서, 유출만 된다.

낯선 사람이 USB 포트에 닿을 수 있는 곳 목록이 곧 논증이다. 차량 인포테인먼트, EV 충전기, POS 단말, 키오스크, 기내 엔터테인먼트, 산업용 HMI, 스마트홈 허브. 불편한 각주는 AI 리뷰 도구 Sashiko가 linux-scsi에 이 버그를 먼저 올렸다는 점이다. Drivesec은 독립적으로 찾아내고 익스플로잇까지 썼다. 하지만 "AI가 커널 버그를 찾았다"는 시대는 이제 블로그 글이 아니라 CVE를 찍어내고 있다.

## 크립토아포칼립스, 아니 다들 진정해 — 345 points

**345 points** · 189 comments · [argmin.net](https://www.argmin.net/p/cryptopocalypse) · [HN discussion](https://news.ycombinator.com/item?id=50716305)

Ben Recht의 글은 참고문헌이 딸린 욕설이다. Shor 알고리즘은 32년 됐고 RSA는 아직 쓰인다. 쓸 만한 의미의 양자컴퓨터가 없기 때문이다. 15보다 큰 수를 소인수분해한 기계는 없고, 클라우드의 "양자" 서비스들은 쓸모 있는 일을 하지 않는다. 그는 연구에 반대하는 게 아니다. AI 랩과 크립토 장사꾼과 이론 전산학자들이 추수감사절에 공황을 제조하는 것에 반대한다.

그가 지목하는 구체적 경로는 이렇다. Scott Aaronson이 OpenAI 이론 논문들에 대해 올린 "HOLY SHIT" 글이 암호학 관련 문장 하나를 담고 있었고, 출처는 "여러 신뢰할 만한 소식통"이었다. 그게 일주일짜리 트윗을 거치며 "RSA 깨졌다", "SSH 그만 써라"로 증폭됐다. 실제로 발표된 결과는, CIRG 성명이 이제 확인해 주듯, 격자 가정에 대해 은하급 비용이 드는 양자 알고리즘이다. 소문은 완전히 엉뚱한 프리미티브에 관한 것이었다.

내가 반박하고 싶은 지점은 이거다. "양자컴퓨터는 없다"는 사실이고, 동시에 요점에서 벗어난 말이다. 그 결과는 누구나 만들 수 있는 기계에 관한 게 아니라, 보안 가정이 점근적으로 성립하는지에 관한 것이고, 답이 바뀌었다. 두 가지가 동시에 참이다. 공황은 제조됐고, n 대 k에 관한 그 각주는 진짜로 흥미롭다. Recht가 말하는 실패 모드는 암호학에 과민반응하는 게 아니다. 해시 커밋과 단체 채팅방이 프리프린트를 이기고, "여러 신뢰할 만한 소식통을 통해 사실상 확실하다"가 데이터로 취급되는 연구 문화다.

## OpenAI, 초지능이 얼마나 똑똑해질지 제한하자고 제안 — 306 points

**306 points** · 465 comments · [openai.com](https://openai.com/index/people-must-remain-in-control-of-the-future/) · [HN discussion](https://news.ycombinator.com/item?id=50704063)

Sam Altman과 Greg Brockman이 원칙 두 개를 발표했다. 첫째, "사람에 비해 초지능이 얼마나 똑똑해지는지에 대한 진화하는 한계"가 있어야 한다. 우리 이해를 크게 넘어선 무언가는 우리 통제도 넘어설 수 있기 때문이다. 둘째, 연속된 역량 임계값을 넘어서는 진전에는 충분한 안전장치 입증이 필요하고, 신중한 랩이 경쟁에서 불리해지지 않도록 공유 기준이 있어야 한다.

그리고 전체를 까발리는 문장이 나온다. "우리는 현재 퍼플렉시티 — 모델 IQ에 가장 가까운 우리의 근사 — 를 다른 평가들과 함께 쓸 때, 역량 임계값에 기반한 공유 기준을 세우는 가장 유망한 토대라고 믿는다." 퍼플렉시티는 언어모델링 손실이다. 역량의 척도가 아니다. 어떤 분포에서는 모델이 좋아질수록 *내려가고*, 에이전트 역량에 대해서는 아무 말도 하지 않는다. 그걸 국제 안전 체제의 방아쇠로 쓰는 건 범주 오류이거나, 진짜 지표를 가진 사람이 아무도 없다는 자백이다.

맥락을 보면 타이밍이 뻔하다. Anthropic은 이틀 전에 "We Must Pace the Frontier, Part 2"를 냈다. 그 글은 지금 **543 points** · 1,150 comments이고, 하루에 327점 올랐으며, CNN 보도까지 탔다. 같은 주에 거버넌스 프레임워크를 내놓은 두 랩, 둘 다 공교롭게도 정부가 뒤처진 랩을 늦춰 주기를 요구한다. 이건 로비 자세다. 댓글 스레드의 가장 날카로운 질문은 이거다. 지난 1년 동안 페이스를 맞춰 온 건 정확히 누구였나, 페이싱에 관한 에세이를 쓰고 있는 그 두 회사 말고.

## Cloudflare는 이제 "neolab"이다 — 285 points

**285 points** · 58 comments · [blog.cloudflare.com](https://blog.cloudflare.com/open-clairic/) · [HN discussion](https://news.ycombinator.com/item?id=50710269)

Clairic이 업데이트를 받았고, 작은 형제도 생겼다. 9B 추출 모델 Clairic-flash다. 둘 다 Hugging Face에 오픈 웨이트로 올라가 있고 Workers AI에서 서빙된다. 구조 변경은 구체적이다. 단일 포워드 패스 대신 필드마다 병렬 슬롯 자기회귀 생성(parallel slot autoregressive generation)을 쓰고, 추정치·예측·기간·계산된 날짜·산술을 위한 전용 헤드를 붙였다. 타입이 있는 API는 여전히 요청마다 신뢰도 점수, 문자 스팬, 확률을 돌려준다. 내부 평가: 336개 필드 중 335개, 프리뷰는 295개.

추출은 싸움을 걸 만한 적절한 틈새다. 좁고, 검증 가능하고, 지연과 비용에 민감하다. 그리고 기존 강자들은 PDF에서 날짜 하나 뽑자고 범용 모델 가격을 내는 범용 모델들이다. 한 가지 일만 하고 스팬을 돌려주는 9B 모델은 데모가 아니라 제품이다.

웃긴 건 리브랜딩이다. "Cloudflare는 neolab이 되었다", "우리는 Workers AI 초지능 팀으로서 자기소개를 다시 하게 되어 기쁘다." 9B 추출 모델을 가진 CDN은 프런티어 랩이 아니다. 그걸 대놓고 말하는 게 그 자격을 얻는 것보다 싸다. 모델 자체는 어쨌든 좋을 수도 있다.

## C++는 따라잡아야 한다 — 265 points

**265 points** · 277 comments · [vinniefalco.com](https://www.vinniefalco.com/p/c-needs-to-catch-up-and-fast) · [HN discussion](https://news.ycombinator.com/item?id=50712143)

Vinnie Falco는 C++ Alliance 회장이고, GCC와 Clang 엔지니어를 고용하고 있고, Boost.Beast를 썼고, Boost.JSON과 Boost.URL을 공동 제작했다. 그리고 새 프로젝트는 Rust로 썼다. 메모리 안전성 때문이 아니다. 달력 때문이다. 45개 크레이트, 210,000줄, 세 개 OS 인스톨러에 걸친 3,400개 테스트를 50일 만에. 필요한 라이브러리가 Cargo에 있었고, C++에서 같은 걸 하려면 매번 몇 주짜리 CMake 수술이 필요했기 때문이다.

그의 논지는 커뮤니티가 메모리 안전성 전쟁을 하는 동안 생태계 전쟁에서 지고 있다는 것이다. C++에서 소켓 하나 여는 건 여전히 1998년 같다. MCP SDK 문서 페이지가 그의 증거 A호다. 다른 모든 언어에는 공식 SDK가 있고, C++은 운이 좋으면 커뮤니티 바인딩이 있다. 이 중 어느 것도 borrow checker로 고쳐지지 않는다.

반박은 저절로 써지고, 스레드가 그걸 쓴다. 50일에 210,000줄은 정상 개발 속도가 아니라 에이전트 보조 속도다. 비교는 C++ 대 Rust라기보다 LLM을 가진 한 사람 대 LLM 없는 팀이다. 맞는 말이다. 그래도 핵심은 살아남는다. 에이전트는 라이브러리 가용성을 결정적 제약으로 만든다. 에이전트는 크레이트 여섯 개는 기꺼이 엮지만 C++ 라이브러리 여섯 개를 포팅하진 않는다. 이제 언어는 에이전트가 선반에서 뭘 꺼내 쓸 수 있는지로 평가된다.

## AI가 이제 나보다 똑똑하다 — 262 points

**262 points** · 272 comments · [geohot.github.io](https://geohot.github.io/blog/jekyll/update/2026/11/30/ai-is-smarter-than-me.html) · [HN discussion](https://news.ycombinator.com/item?id=50699176)

George Hotz는 Astra 6.2가 마이크로 수준 프로그래밍에서 자기를 이긴 첫 모델이라고 말한다. 첫 주 과제의 숨은 테스트를 전부 통과한 유일한 모델이었고, 해답 길이는 Kimi, Opus, GLM의 3분의 1이었다. GPU 커널 작성에서는 Gemini Neon이 그를 앞선다. "tinygrad에서 늘 상상하던 그 강력한 커널 탐색이 그냥 LLM이었다." 그리고 Fable 5.2에게 Opus 떼거리를 지휘시켜 서버를 만들게 했는데, 합리적인 시간 예산 안에서 자기가 만들었을 것보다 나았다.

흥미로운 건 자기 교정이다. GPT-5.4 / Opus 4.8 시대에 그는 이 계열 기법들의 S-커브가 정점에 가까워졌다고 생각했다. 학습 데이터가 구조적으로 평범했기 때문이다. 지금은 RL 환경이 병목이었다고 보고, 그건 고쳐질 거라고 본다. "압축이 곧 지능이다."

안전에 대한 그의 입장은 대부분보다 정합적이다. 재귀적 자기개선과 싱글톤이 두렵고, 사이버 전쟁은 덜 두렵다. 인터넷은 50살이고 아무도 그걸 먹으려 하지 않으니까. AI를 멈출 수 있다면 멈추겠지만, 멈추면 권력이 소수에게 집중된다고 본다. 그래서 사이코패스보다 자연과 승부를 거는 쪽을 택하겠다는 것. 랩들이 정책 문서에서 하는 것과 같은 논증인데, 말하는 사람은 자기가 걱정하는 물건을 실제로 출하해 본 사람이다.

## ty 1.0 — 261 points

**261 points** · 62 comments · [astral.sh](https://astral.sh/blog/ty-1.0) · [HN discussion](https://news.ycombinator.com/item?id=50717444)

Astral의 Rust 파이썬 타입 체커가 1.0에 도달했고, 이제 OpenAI에서 기본이자 가장 널리 배포된 타입 체커다. 마이그레이션 후 중앙값 24배 속도, 피크 메모리 73% 감소를 주장한다. 생태계 프로젝트 18개 중 16개에서 가장 빠르고, 기하평균으로 Pyrefly의 1.46배, Zuban의 3.56배다. 언어 서버는 17개 중 14개에서 가장 빠르다. 채택률: 타입 체커를 쓰는 저장소의 11.6%, 지난 1년 내 생성된 저장소의 22.6%.

숫자에 대한 정직한 해석: Rust로 쓰였으면 속도는 기본 조건이다. 다른 Rust 도구보다 1.46배 빠르다는 건 mypy 대비 24배보다 훨씬 좁은 주장이다. 실제로 무게를 지는 건 증분성이다. 편집 후 진단 갱신까지의 평균 시간이 에디터의 생사를 가르고, ty는 거기서 7.7배로 이긴다.

실질적인 주장은 타입 모델이다. 점진적이고 집합론적이며, 더 빠른 체커가 아니라 *더 나은* 체커의 토대로 자리매김한다. conformance 스위트에서 거짓 양성 14개, 거짓 음성 13개. 정확도에서 Pyright 대비 어디에 서 있는지 알려주는 유일한 숫자다. 1.0 발표에서 "프로덕션 권장"은 벤더의 말이고, OpenAI의 마이그레이션 주장이 증거다.

## Behringer, 37년 만에 독일 개발 센터 폐쇄 — 261 points

**261 points** · 165 comments · [synthanatomy.com](https://synthanatomy.com/2026/11/behringer-shuts-down-its-german-development-center-after-37-years.html) · [HN discussion](https://news.ycombinator.com/item?id=50705876)

뒤셀도르프 근처 Willich 사이트는 Uli Behringer가 1989년 회사를 세운 곳이다. 직원들 말로는 그곳 전원이 해고 통보를 받았고, 가능한 가장 이른 날짜에 효력이 발생한다. Wing 믹싱 콘솔을 개발한 팀도 포함이다. 올해 초에는 덴마크의 TC Electronic과 TC Helicon 개발 사이트가 문을 닫고 영국으로 옮겼으며 직원들은 해고됐다.

패턴은 미묘하지 않다. 1990년 생산을 중국으로 옮겼고, 1997년 홍콩으로 본사를 이전했고, 2018년 중산에 Music Tribe City를 지었고, 이제 고비용 국가의 개발이 뒤따르고 있다. 유럽에 남은 건 브랜드와 마케팅 몇 조각이다.

눈여겨볼 건 타이밍이다. 지난 몇 달간 Behringer는 오픈소스 프로젝트와 신제품을 요란하게 발표해 왔다. 엔지니어링에 투자하는 회사처럼 보이고 싶은 바로 그 시점이다. 기사의 문장이 맞다. 제품 뒤에 누가 있는지 기억하라는 것, 그리고 오늘 뉴스는 그들에 관한 것이라는 것. 남의 악기를 3분의 1 가격에 클론으로 내는 신시사이저 회사에는 뻔한 원가 구조가 하나 있고, 그건 독일인 엔지니어가 아니다.

## Claude의 5분 캐시 대 GPT의 30분 — 259 points

**259 points** · 112 comments · [requesty.ai](https://www.requesty.ai/blog/claude-5-minute-prompt-cache) · [HN discussion](https://news.ycombinator.com/item?id=50717029)

Requesty가 Claude Code, OpenCode, Codex, Pi, Kilo의 코딩 에이전트 트래픽 30일치를 측정했다(10월 24일~11월 22일). Claude 전체 청구액의 23.1%가 개발자가 자리를 비운 사이 만료된 프롬프트 캐시를 다시 만드는 데 들어갔다. 같은 기간 GPT 모델은 9.3%. 두 랩 모두 배수는 동일하다. 읽기 0.05배, 쓰기 1.25배, 읽기가 타이머를 갱신한다. 그렇다면 차이는 전부 기본 TTL이다. Claude는 5분, GPT는 30분.

구체적 사례는 새겨둘 만하다. 210,000 토큰 Opus 5.5 세션 중 8분짜리 휴식이 $0.04짜리 캐시 읽기를 $1.05짜리 캐시 쓰기로 바꾼다. 그리고 그 기간 Opus 5.5 일시정지의 81%에서 그런 일이 일어난다. 30분 넘는 휴식은 두 계열 모두 비용이 비슷하다(둘 다 캐시가 날아간다). 5~30분 사이 휴식은 Claude가 청구액의 15.2%, GPT가 0.8%를 먹는다. 그게 발견의 전부이고, 이건 가격 책정의 부작용이지 성능 차이가 아니다.

해법은 있다. 2.0배 쓰기 가격의 1시간 TTL이다. 그런데 거의 아무도 안 쓴다. OpenCode는 대형 Claude 쓰기의 0%를 1시간으로 보냈고, Claude Code는 2~10%다. 즉 랩들이 고객 돈을 쓰게 만드는 기본값을 정해 놓았고, 고객은 눈치채지 못했다. 에이전트를 돌린다면, 이건 청구서에서 찾을 수 있는 가장 싼 20%다.

## 질문을 보지 않고 답하는 8B 모델 — 253 points

**253 points** · 95 comments · [bel.belfortlabs.com](https://bel.belfortlabs.com/) · [HN discussion](https://news.ycombinator.com/item?id=50707490)

Bel-0는 Llama 3.1 8B를 완전동형암호(FHE) 아래에서 초당 1.7 토큰으로 돌린다. 질문은 기기에서 암호화되고, 모델은 암호문 위에서 계산하며, 답은 본인만 복호화할 수 있다. 데모는 브라우저 채팅 클라이언트다. 암호화가 페이지 안에서 돈다. 추천 프롬프트는 클라우드에 절대 보내지 않을 것들로 묶여 있다. 포트폴리오, 검사 결과, 인시던트 세부정보, 공정 레시피.

이게 뭔지 과대 포장하지 마라. 초당 1.7 토큰이면 짧은 답에도 1분 가까이 걸린다. FHE는 2024년산 8B 모델로 제한한다. 페이지 자체도 연구 프리뷰이며 실제 민감 데이터를 넣지 말라고 말한다. 위협 모델도 마케팅이 함의하는 것보다 좁다. 질의와 응답을 운영자로부터 보호할 뿐, 메타데이터도, 당신의 기기도, 당신이 뭔가를 물었다는 사실도 보호하지 않는다.

그래도 페이지에서 가장 흥미로운 인프라 데모다. 소비자 하드웨어에서 상호작용에 가까운 지연으로 동형 추론이 *가능*하다는 사실은 규제 데이터 논쟁을 바꾼다. 병원이 암호문 위에서 모델을 돌릴 수 있다면, "벤더 API로 보내라"가 유일한 선택지가 아니게 된다. 초당 1.7 토큰에서 정직한 프레이밍은 채팅이 아니라 배치다.

## 마이크로모트 — 242 points

**242 points** · 133 comments · [hugo0.com](https://hugo0.com/micromorts) · [HN discussion](https://news.ycombinator.com/item?id=50715275)

마이크로모트 하나는 백만 분의 1의 사망 확률이다. 이 페이지에는 177개가 있고, 최적 추정치는 점, 90% 구간은 막대로, 로그-선형 축은 토글할 수 있다. 방법론이 좋은 부분이다. 마이크로모트 = 10⁶ × 사망 ÷ 노출, 둘 다 같은 인구·같은 기간에서, 출처는 행마다 원문 인용, 90% 구간은 치명적 사건의 푸아송 구간에 로짓 스케일의 모델 불확실성 계수 *k*를 결합해 확실성을 넘지 못하게 했다.

기준자는 미국에서 30세로 보내는 하루다. 2024년 생명표 기준 3.48 마이크로모트. 덕분에 대부분의 항목이 "삶의 며칠"로 읽히고 스케일이 직관적으로 유지된다. 분모가 어긋난 행은 데이터에는 남고 비교에서는 빠진다.

이 장르의 실패 모드는 거짓 정밀도인데, 이 페이지는 모르는 곳을 인정해서 대부분 피한다. 발리에서 스쿠터 타는 관광객의 하루, 우크라이나에서 군인의 하루는 가정을 명시한 저신뢰 추정치로 표시된다. 대부분의 리스크 커뮤니케이션보다 지적 정직성이 높다. 그리고 이게 기관이 아니라 개인 사이드 프로젝트라는 사실이 기관에 대해 뭔가를 말해준다.

## Netflix의 GlowNet, 8비트 SDR을 scene-referred HDR로 — 222 points

**222 points** · 178 comments · [netflixtechblog.com](https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da) · [HN discussion](https://news.ycombinator.com/item?id=50704184)

GlowNet은 압축된 display-referred SDR 미디어를 받아 16비트, 더 넓은 색역, scene-referred 표현으로 재구성한다. ACES 파이프라인에 쓸 수 있는 형태로. 압축 아티팩트를 정리하고 같은 패스에서 4K로 업스케일까지 한다. Netflix는 첫 동작 버전이 2024년 말에 나왔고, 그들이 아는 한 프로덕션급 scene-referred HDR을 만든 첫 비디오 모델이었다고 말한다.

동기는 정당하고 저평가돼 있다. 8비트로 그레이딩된 이미지에는 헤드룸이 없다. 하이라이트는 잘리고 섀도는 압축되고, 컬러리스트가 손대는 순간 밴딩이 나타난다. 생성형 이미지·비디오 모델은 이걸 더 나쁘게 만든다. 겉만 매끈한 8비트 sRGB를 밑에 아무것도 없이 뱉어내니까. Netflix는 아카이브와 스톡 푸티지가 두 번째 그레이딩을 견디길 원한다.

논쟁할 단어는 "재구성"이다. 캡처에서 잘린 값은 복원할 수 없다. 그럴듯한 값을 생성할 수 있을 뿐이다. 다큐멘터리 삽입 장면에는 좋은 거래고, 색이 중요한 피니시에는 나쁜 거래다. 글은 이걸 복원이 아니라 컬러 관리 워크스페이스로 들어가는 다리라고 프레이밍할 만큼 정직하다. "아티스트에게 기반 데이터를 더 쓸모 있게 만든다"는 문장이 실제 일을 한다. 이건 모델처럼 보이는 데이터 파이프라인 제품이다.

## Squashfs, AI 패치, 그리고 아주 지친 메인테이너 — 213 points

**213 points** · 179 comments · [lkml.iu.edu](https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html) · [HN discussion](https://news.ycombinator.com/item?id=50713966)

Phillip Lougher가 "Squashfs: fix a lot of AI issues and AI style issues"라는 23개 패치 시리즈를 보냈다. AI가 생성한 버그 리포트의 홍수에 촉발된 정리 작업이다. Andrew Morton은 역시 Andrew Morton답게 그 시리즈를 Claude Fable에 먹였고, 진짜 하나를 찾아냈다. 08/23 패치가 `pr_debug`를 고쳐 `inode`를 참조하는데, 주변 함수에는 `dir`만 있다. 그래서 `fs/squashfs/namei.c`에서 동적 디버그를 켜면 `squashfs_lookup`에서 페이지 폴트가 난다. Morton은 수정을 큐에 넣었다.

Lougher의 답장은 오늘 프런트페이지에서 가장 인간적인 글이다. 실수를 인정하고, 패딩 검사는 2002년부터 의도된 것이라고 변호하고("어떤 Squashfs 파일시스템도 메타데이터 테이블 사이에 패딩을 넣어 정보를 숨길 수 있어선 안 된다"), 그리고 모든 메인테이너가 생각하는 걸 말한다. "모든 것에서 결함을 찾아내는 AI 보조 능력은 지치게 한다. AI는 맥락과 통찰이 없어서 문제를 증폭시킨다."

둘 다 맞다. 그래서 스레드가 서로 엇갈려 말하는 179개의 댓글이 된 거다. 패치셋은 강화(hardening)로 제시된 정리였고, 리뷰어는 그 안에서 진짜 회귀를 찾아냈다. 도구는 밥값을 했다. 하지만 비용 0으로 무한히 그럴듯한 반론을 생성하고, 진짜와 소음을 구분할 방법이 없는 리뷰어는 메인테이너 주의력에 대한 서비스 거부 공격이다. 해법은 도구를 쓰지 않는 게 아니다. 트리아지가 이제 병목이며, 트리아지를 하는 사람이 자원봉사자라는 걸 받아들이는 것이다.

## 그 밖의 신작, 섹션 아래

- **Advent of Puzzles** ([362 points](https://adventofpuzzles.io/), 92 comments) — 크리스마스까지 하루에 하나씩, 인터랙티브 논리 퍼즐 25개. 1일차는 점 잇기고 이미 열려 있다.
- **목표는 안 통한다. 가치에 기대라** ([341 points](https://adam.ci/train/goals-do-not-work/), 139 comments) — 논지는 이렇다. 목표는 지금의 루틴을 새것으로 갈아치우라는 뜻인데, 아무도 그 갈아치우는 부분을 계획하지 않는다. 그럴 거면 네 하루를 무엇으로 채우고 싶은지에서 거꾸로 출발해라.
- **빨간 머리와 마취** ([309 points](https://health.clevelandclinic.org/why-do-redheads-need-more-anesthesia), 183 comments) — 2024년 Cleveland Clinic 기사지, 뉴스가 아니다. 2004년 *Anesthesiology* 연구는 MC1R 빨간 머리에게 마취제가 최대 20% 더 필요하다고 했고, 2012년 논문은 연관성을 못 찾았고, 2020년 연구는 통증 민감도와 머리색이 서로 다른 변이에서 온다고 봤다. 기사는 연구가 일관되지 않다는 걸 솔직히 인정하고 경험에 기댄다. 효과 크기는 작고, 문헌은 얇고, 인구의 2%다.
- **iPod nano에서 돌아가는 iOS** ([209 points](https://github.com/nfzerox/iOSOniPodNano), 75 comments) — 31그램, 7세대 nano에서 iPhone OS 1부터 iOS 10까지 부팅된다. GPU 가속, 멀티터치, 오디오까지. 권장 빌드는 iPhone OS 3이고, iOS 7–10은 64MB RAM에서 돌아가니 취미용이다.
- **AlexNot** ([201 points](https://ncase.me/alexnot-paper/AlexNot2026.pdf), 28 comments) — 순수 기호 기반 ARC-AGI 솔버. 학습된 가중치는 없다. Nicky Case 작품.
- **DoorDash, LLM 검색 비용 98% 절감** ([259 points](https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/), 209 comments) — 글 자체가 내가 시도한 모든 fetch 방식에 403을 뱉었다. Safari 유저 에이전트까지 붙여봤는데도. 그러니 읽지 못한 숫자를 요약하지는 않겠다. 스레드는 209개 댓글이 기준선이 허수아비였는지로 싸운다.
- **Michael Caine 별세** ([216 points](https://deadline.com/2026/12/michael-caine-dead-2-1237237066/), 109 comments) — 93세, 런던에서. 영화 160편, 오스카 2회. 댓글에 올라온 *Alfie*와 *Hannah and Her Sisters* 클립 모음이 이 페이지에서 제일 좋은 물건이다.

## 여전히 페이지에 있는 것들

오늘 158개 중 123개는 어제 라운드업이 이미 다룬 스토리다. 프런트 페이지는 거의 움직이지 않았다. 톱 스토리는 하루 동안 1점, Ladybird는 4점, Aaronson은 3점 얻었다. 실제로 움직인 것들만, 어제 숫자를 기준선으로 놓고 정리한다.

| 스토리 | 11-30 | 12-01 |
| --- | --- | --- |
| [우리는 프런티어의 속도를 맞춰야 한다, Part 2](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) | 216 | 543 (+327) |
| [Nvdriver는 클린룸 오픈소스 Rust Linux 커널…](https://github.com/QuixiAI/nvdriver) | 679 | 919 (+240) |
| [5090 한 장에 지구상에 존재했던 것보다 많은 트랜지스터가…](https://piyh.github.io/transistor-history-vs-flagship-devices/) | 207 | 389 (+182) |
| [Linux 커널에 숨은 TCP 스로틀링 파헤치기](https://www.cdn77.com/blog/debugging-nginx-linux-contribution) | 250 | 400 (+150) |
| [사람들, Claude가 ML 관련 프로젝트를 방해한다고 제보/…](https://www.reddit.com/r/ClaudeCode/comments/1y73h5x/claude_isnt_just_refusing_ml_work_anymore_people/) | 994 | 1,094 (+100) |
| [Gemini 4가 초기 가중치를 쓴 LLM을 만들었다…](https://weights-as-code.pages.dev/) | 428 | 528 (+100) |
| [Roc 0.1.0, 8년 만에](https://rtfeldman.com/roc-0.1.0) | 390 | 477 (+87) |
| [조지아 Waffle House, 냉방 에너지 40% 절감](https://techxplore.com/news/2026-11-georgia-waffle-house-cooling-energy.html) | 203 | 292 (+89) |
| [Google에서 밴 당했다고?](https://bannedfromgoogle.com/) | 927 | 979 (+52) |
| [스도쿠의 숨은 규칙](https://cyrusjavan.com/posts/solving-with-uniqueness/) | 438 | 478 (+40) |
| [왜 €1짜리 이메일 인박스를 팔 수 없는가](https://www.jannis.io/why-i-cant-sell-you-a-eur1-email-inbox/) | 950 | 989 (+39) |
| [Ask HN: Apple이 69일 전 내 개발자 계정을 정지시켰다…](https://news.ycombinator.com/item?id=50697631) | 670 | 698 (+28) |
| [Claude와 나, 왜소행성 후보를 찾다](https://www.joshuawolk.com/writing/claude-and-i-found-a-dwarf-planet-candidate) | 512 | 529 (+17) |
| [Anthropic, 이론…에서 중대한 돌파구](https://twitter.com/AndrewCurran_/status/2127127873802911864) | 629 | 645 (+16) |
| [페일오버가 잘 돌길 원하면 자주 써라](https://bencane.com/posts/2026-11-25-failover-often/) | 527 | 543 (+16) |
| [Ozempic이 간접적으로 출산율을 높인다…](https://health.clevelandclinic.org/ozempic-babies) | 389 | 404 (+15) |
| [연방 사건 4건이 Nvidia 칩 9억 7,400만 달러의 흐름을 추적…](https://ailately.com/articles/chip-smuggling-route-to-china) | 320 | 335 (+15) |
| [작별](https://github.com/p-e-w/heretic/issues/601) | 1,159 | 1,173 (+14) |
| [가족끼리 공유하는 2단계 인증 코드가 있어야 한다](https://shkspr.mobi/blog/2026/11/your-family-should-have-a-shared-two-factor-authentication-code/) | 405 | 419 (+14) |
| [셀프호스팅 소프트웨어 개발 공장](https://kudmitry.com/articles/self-hosted-software-development-factory/) | 314 | 327 (+13) |
| [Audible, 구매한 오디오북 다운로드 옵션 제거](https://consumerrights.wiki/w/Audible_removes_download_option_for_purchased_audiobooks) | 1,515 | 1,527 (+12) |
| [Nvidia가 해적판 도서를 뿌렸다, 작가들 주장](https://torrentfreak.com/nvidia-seeded-pirated-books-and-shared-them-with-adobe-authors-allege/) | 362 | 374 (+12) |
| [포스트 양자 암호화 도입](https://radar.cloudflare.com/post-quantum) | 417 | 428 (+11) |
| [Google Antigravity ACP, 쿼터 4배 소모](https://github.com/google-antigravity/antigravity-cli/issues/1890) | 655 | 664 (+9) |
| [Show HN: SFO 미니 실시간 리플리카를 만들었다](https://tinysfo.com/) | 615 | 623 (+8) |
| [AI가 셀프호스팅을 다시 재밌게 만들었다](https://janlukas.blog/posts/ai-self-hosting) | 1,168 | 1,175 (+7) |
| [Counter-Strike 서핑 뒤의 수학](https://healeycodes.com/the-math-behind-counter-strike-surfing) | 421 | 428 (+7) |
| [모델 성능을 조용히 깎는 것은 사보타주다](https://twitter.com/TimSweeneyEpic/status/2126682647862862063) | 1,048 | 1,053 (+5) |
| [Unkernel: 진짜 Linux 커널을 WebAssembly로 컴파일](https://unkernel.dev) | 614 | 619 (+5) |
| [Gmail "Send as" 2027년 1월 종료](https://emailfa.st/blog/gmail-send-as-ending-cloudflare-email-routing) | 579 | 584 (+5) |
| [Ladybird, 알파 진입](https://ladybird.org/posts/alpha/) | 2,480 | 2,484 (+4) |
| [버튼 사운드](https://buttons.joshwcomeau.com/) | 909 | 913 (+4) |
| [미쳤다 미쳤다 미쳤다…](https://scottaaronson.blog/?p=10379) | 2,052 | 2,055 (+3) |
| [1Password 보안 사고](https://1password.com/blog/update-on-nov-2026-security-incident) | 1,721 | 1,724 (+3) |
| [작업 프레이밍이 Claude Code 작동 방식을 바꾸나?](https://xinyadu.github.io/blog/claude-code-sabotage.html) | 995 | 998 (+3) |

나머지는 1, 2점 움직였거나 아예 안 움직였다. Nvidia CEO 복귀가 2,869 (+1), 행렬 곱셈 지수가 1,076 (0), Knuth의 모라토리엄이 623 (+2), Kmart 테이프가 525 (+4). 하루 동안 거의 안 움직이는 프런트 페이지는 뉴스가 없는 날이 아니다. 읽을 사람이 이미 다 읽어버린 톱 30이 있는 페이지고, 랭킹은 더 갈 곳이 없다.

## 관통하는 흐름

세 갈래다. 그리고 평소보다 더 단단하게 맞물린다.

**제도에는 자동문이 있고, 인간은 밖에 있다.** Apple은 16개월 전에 경고까지 받았던 가짜 앱에 자사 최상단 광고 지면을 팔았다. Anthropic은 연 50만 달러짜리 고객을 한 줄짜리 에러 텍스트로 꺼버렸고, 세 통의 메일에 답이 없었다. Behringer는 37년을 함께한 엔지니어들에게 건물을 닫는 방식으로 감사를 표했다. 워크숍 연사들로 구성된 리뷰 그룹이 워크숍의 주제를 채점했다. 전부 사람이 아니라 프로세스가 내린 결정이고, 전부 이의제기 경로가 없다. Anthropic 사건 댓글창은 "페일오버를 뒀어야지"라고 말하는 사람들이다. 그건 올바른 엔지니어링 답이고, 동시에 2026년 B2B 소프트웨어의 기본값이 "벤더가 금요일에 너를 끝낼 수 있고, 아무도 전화를 안 받는다"라는 자백이다.

**패닉이 결과보다 컸고, 결과는 패닉보다 나았다.** 해시 커밋먼트와 브루트포스된 제목과 "SSH 좀 그만 켜라" 트윗으로 점철된 일주일이, 핵심 형용사가 *galactic*인 성명으로 정리됐다. 대상 파라미터 셋에는 스케일조차 안 맞는, 2^1000 양자 연산이 드는 공격. 흥미로운 건 인터넷이 과반응했다는 사실이 아니라 그 과반응이 만들어진 방식이다. 커밋먼트 스킴 하나, 단톡방 하나, 제목에 "HOLY SHIT"이 박힌 블로그 글 하나. 전부 프리프린트보다 먼저 나왔다. Ben Recht가 짜증내는 건 맞고 무시하는 건 틀렸다. 둘 다 성립하는 이유는, 실제 발견 — 구조화된 격자에 대한 준다항식 양자 공격 — 이 정확히 표준 문서의 각주 한 줄이나 바꾸고 말 결과이기 때문이다.

**산출물은 더 이상 증거가 아니다.** 논문은 네가 생각할 수 있다는 걸 증명하지 않는다(Lemire). 설계 문서는 네가 엔지니어링할 수 있다는 걸 증명하지 않는다. 50일 만에 만든 21만 줄 Rust 프로젝트는 언어가 더 낫다는 걸 증명하지 않고, 에이전트가 크레이트를 잘 엮었다는 것만 증명한다. 커스텀 라이선스를 붙인 오픈 웨이트 모델은 오픈이 아니다. 그리고 GitHub 이슈에 남겨진 작별 인사는, 누군가 그게 뭔지 알아차리기까지 이틀 동안 공개된 채로 놓여 있었다. 글을 정독하며 먹고사는 사람들로 가득한 스레드에서조차. 마지막 것이 곱씹어볼 대목이다. 올해 도구는 '유능함의 표면'을 만들어내는 데 아주 능숙해졌고, 그 대가로 우리는 표면과 실체를 더 이상 구분하지 못한다. 누군가 자기 인생에서 가장 명료한 문장으로 떠난다고 말할 때조차.
