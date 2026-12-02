---
title: "중국 오픈 AI 모델에 대한 열기는 정말 식었을까? 2026년 말 '프론티어 과열 진정'과 '범용 인프라 장악'의 이면"
description: "DeepSeek-R1이 시장을 뒤흔든지 약 2년 뒤, 서구권 피드에서 중국 오픈 웨이트 모델 이야기는 잠잠해진 듯 보입니다. 하지만 정작 Hugging Face 다운로드, OpenRouter 토큰의 60% 이상, 미국 기업 오픈 웨이트 지출의 89%를 중국 모델이 휩쓸고 있습니다. 열기는 식고 사용량은 폭발한 2026년 말의 역설을 해부합니다."
pubDate: 2026-12-02
image: "/og-image.png"
tags: ["Deep Dive", "오픈 웨이트", "중국 AI", "DeepSeek", "Qwen", "Kimi", "GLM", "OpenRouter", "Hugging Face", "AI 경제학"]
lang: "ko"
---

2026년 12월 실리콘밸리 피드를 훑어보면 누구나 비슷한 인상을 받기 쉽습니다. 중국의 오픈 웨이트(open-weight) AI 모델을 둘러싼 열풍이 한풀 꺾였다는 느낌입니다.

불과 2년 가까이 전, DeepSeek-R1은 서구 시장에 유성처럼 떨어졌습니다. 미국의 AI 해자(moat)를 둘러싼 공황과 기술주 급락을 불러왔고, 항저우나 베이징에서 새 가중치(weights)가 공개될 때마다 헤드라인을 장식했습니다. 반면 오늘날 분위기는 눈에 띄게 조용합니다. 샌프란시스코와 런던의 최상위 폐쇄형 연구소들이 다시 프론티어 벤치마크를 주도하고 있고, 로컬 GPU 애호가들은 수조(trillion) 파라미터급 전문가 혼합(MoE) 체크포인트가 데스크톱에 들어가지 않는다고 불평하며, 알리바바는 주력 모델인 `Qwen4-Max`를 폐쇄형 API 장벽 뒤에 출시했습니다.

그렇다면 중국 오픈 모델에 대한 열기는 정말로 식어버렸을까요?

이 하나의 질문에는 서로 다른 두 가지 층위가 섞여 있습니다. 하나는 사실관계(*2026년 말 실제 채택률, 가격, 벤치마크 격차에 무슨 일이 벌어지고 있는가?*)이고, 다른 하나는 전략적 판단(*2027년을 앞둔 개발자, 기업 구매자, 투자자에게 이 분화가 무엇을 의미하는가?*)입니다. 차트를 한 장이라도 보기 전에 먼저 **반증 기준(falsifiability criteria)**부터 못 박아 두겠습니다. 만약 중국 모델이 Hugging Face와 OpenRouter에서 개발자 점유율을 잃고 있거나, 반대로 비오염(uncontaminated) 프론티어 에이전트 평가에서 미국 폐쇄형 모델과의 격차를 완전히 지웠다는 증거가 나온다면, "열기는 식었지만 구조적 채택은 급증했다"는 우리의 가설은 틀린 것이 됩니다.

실제 데이터는 어느 쪽 극단도 아니었습니다. 2026년 말의 진짜 풍경은 단순한 흥망성쇠보다 훨씬 흥미롭습니다.

> [!IMPORTANT]
> **포렌식 핵심 요약:**
> 1. **'열기가 식었다'는 착시는 과열 버즈와 인프라(배관)를 혼동한 데서 옵니다:** 미디어의 충격과 로컬 취미 커뮤니티의 열광은 2026년 가을 들어 분명히 식었습니다. 하지만 실제 개발자 및 프로덕션 사용량은 **역대 최고치**입니다. 중국 모델은 현재 **Hugging Face 전체 다운로드의 약 41%**([Hugging Face 2026년 봄 보고서](https://huggingface.co/blog/huggingface/state-of-os-hf-spring-2026)), **OpenRouter 토큰 사용량의 약 60–65%**([OpenRouter, 2026년 11월 26일](https://openrouter.ai/blog/insights/is-jevons-paradox-holding/)), 그리고 **미국 기업 오픈 웨이트 지출의 89%**를 차지합니다(Menlo Ventures 2026년 11월 보고서, [Dealroom 요약](https://dealroom.co/news/170568-chinese-models-take-89-of-us-enterprise-open-source-ai-spend-led-by-kimi/)).
> 2. **압도적 토큰 물량 뒤에 가려진 초소형 매출 비중:** OpenRouter 기준 혼합 토큰 단가가 올해 들어 **약 83% 급락**하고 10월 이후 플랫폼 총 지출 증가세가 멈추면서(수요 가격탄력성이 2분기 **5.5**에서 4분기 **1.2**로 하락), 오픈 웨이트 모델은 **기업 토큰 사용량의 19%**를 처리하면서도 **전체 기업 AI 지출에서는 4%**만 차지합니다. 고마진 폐쇄형 시장은 여전히 Anthropic(`55%`)과 OpenAI(`31%`)가 장악하고 있습니다.
> 3. **여섯 가지 현실적 마찰이 '프론티어 추월' 서사를 꺾었습니다:** 2026년 10월, 비공개 테스트 비중을 `60%`로 높인 Artificial Analysis **Intelligence Index v5**에서 폐쇄형 대비 오픈 모델 격차가 기존 **약 3점**에서 **12–26점**으로 다시 벌어졌습니다([Artificial Analysis](https://artificialanalysis.ai/trends), [AI Weekly](https://aiweekly.co/alerts/artificial-analysis-intelligence-index-v5-widens-open-vs-closed-model-gap-to-12)). 동시에 알리바바는 오픈소스 주역 린쥔양(Junyang Lin)의 이탈([KrASIA](https://kr-asia.com/alibaba-scrambles-after-sudden-departure-of-qwen-tech-lead)) 이후 `Qwen4-Max`를 비공개로 전환했고, 1조+ 파라미터 MoE 모델들은 소비자용 GPU를 소외시켰으며, Thinking Machines·NVIDIA·Meta·Mistral 등 서구 오픈 진영이 Hugging Face에 강하게 복귀했습니다.
> 4. **결론:** 중국 오픈 모델은 실패한 것이 아니라 **범용재(commodity)화**되었습니다. 고수익 자율 에이전트 최전선은 (당분간) 미국 폐쇄형 연구소에 내준 대신, 대량·저비용 에이전트 실무 계층의 표준 배관으로 자리 잡았습니다.

---

### '열기(Excitement)' 치환 테스트: 두 가지 정의, 정반대의 답

"중국 오픈 모델의 열기가 끝났는가?"를 두고 두 전문가가 입씨름할 때, 대부분은 *"열기"*라는 모호한 단어를 전혀 다른 뜻으로 씁니다. 이 단어를 측정 가능한 두 가지 정의로 바꿔 끼워 보면 모순은 즉시 사라집니다.

* **정의 A (바이럴 충격, 프론티어 동급 기대감, 로컬 하드웨어 커뮤니티의 열광):** 새 중국 오픈 웨이트 모델이 나올 때마다 X 타임라인을 도배하고, 투자자들이 엔비디아 밸류에이션을 의심하며, 미국 최상위 폐쇄형 모델과의 동급 성능을 약속하고, 게이머의 RTX 4090이나 5090 위에서 매끄럽게 돌아가는가? 정의 A 기준으로 보면 **예, 열기는 2026년 10월 이후 뚜렷하게 식었습니다.**
* **정의 B (개발자 채택, 파인튜닝 생태계 중력, 실서비스 토큰 처리량):** 전 세계 개발자, 스타트업, 기업들이 중국 오픈 웨이트 모델을 기록적인 규모로 다운로드·파생 개발하고 실서비스 에이전트 트래픽을 태우고 있는가? 정의 B 기준으로 보면 **아니오—행동으로 드러난 선호도(revealed preference) 기준 열기는 사상 최고입니다.**

2000년대 후반의 리눅스(Linux)나 PostgreSQL을 떠올려 보면 쉽습니다. 웹 백엔드의 3분의 2를 조용히 돌리는 데이터베이스 엔진을 두고 아무도 매일 축하 파티를 열지는 않습니다. 어떤 기술이 *"충격적인 도전자"*에서 *"값싼 기본 배관"*으로 넘어가는 순간, 실제 사용량이 수직 상승하는 바로 그 시점에 소셜미디어의 아드레날린은 오히려 식기 마련입니다.

---

## 1. 채택의 역설: 기록적인 배관 점유율, 조용한 계산대

중국 오픈 모델이 퇴조 중인지 아니면 뿌리를 깊게 내리고 있는지 확인하기 위해, 2026년 여름부터 11월 사이에 공개된 독립적인 1차 데이터 네 가지를 교차 검증했습니다: **Hugging Face** 허브 원격 측정치, **OpenRouter** 유료 API 라우팅 로그, **Menlo Ventures** 기업 구매자 조사, 그리고 **Artificial Analysis** 독립 벤치마크입니다.

| 검증 지표 (2026년 말) | 실제 데이터가 보여주는 현상 | '열기 냉각' 가설 지지? | 1차 출처 |
| :--- | :--- | :--- | :--- |
| **Hugging Face 개발자 생태계 중력** | 중국 모델이 **Hub 다운로드 약 41%**를 차지하며 미국을 추월. Hub 역대 최다 '좋아요' 모델은 **Qwen 3.8 27B**(2026년 8월 출시, 3개월 미만 기간에 약 19k 좋아요). **Qwen 파생 모델은 180,000개 이상**, **Kimi K3**는 출시 첫 달 수직 상승. | **아니오** (빌더 채택 역대 최고) | [Hugging Face 봄 보고서](https://huggingface.co/blog/huggingface/state-of-os-hf-spring-2026) & [가을 보고서](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026) |
| **OpenRouter 토큰 물량** | 2026년 전체 유료 토큰 처리량이 **연초 대비 44배** 폭증. 중국 오픈 웨이트(DeepSeek, GLM, Kimi, Qwen, MiniMax)가 **전체 토큰의 약 60–65%** 차지(11월 말 DeepSeek 단독 약 39%). | **아니오** (압도적 일선 작업용 모델) | [OpenRouter 제번스 보고서](https://openrouter.ai/blog/insights/is-jevons-paradox-holding/) (2026년 11월 26일) |
| **미국 기업 오픈 웨이트 지출** | 미국 기업 오픈 웨이트 지출의 **89%**를 중국 모델이 점유: **Kimi 61%**, **DeepSeek 15%**, **GLM 11%**, **Qwen 3%** (Meta Llama는 **7%**). | **아니오** (오픈 카테고리 사실상 석권) | Menlo Ventures *2026 State of Enterprise AI* ([Dealroom 요약](https://dealroom.co/news/170568-chinese-models-take-89-of-us-enterprise-open-source-ai-spend-led-by-kimi/)) |
| **전체 기업 AI 지출 대비 비중** | 오픈 웨이트는 **기업 토큰의 19%**를 처리하지만 **전체 기업 AI 금액 기준으로는 4%**에 불과. **Anthropic(55%)**과 **OpenAI(31%)**가 거대한 폐쇄형 지출의 `86%`를 장악. | **예** (매출 존재감은 극소) | Menlo Ventures *2026 State of Enterprise AI* (2026년 11월) |
| **비오염 프론티어 벤치마크** | **Artificial Analysis Intelligence Index v5**(2026년 10월, 비공개 세트 `60%`) 도입 후, 폐쇄형 대비 오픈 모델 격차가 **약 3점**(v4.3)에서 **12–26점**으로 확대. | **예** (프론티어 동급 서사 약화) | [Artificial Analysis Trends](https://artificialanalysis.ai/trends) & [AI Weekly](https://aiweekly.co/alerts/artificial-analysis-intelligence-index-v5-widens-open-vs-closed-model-gap-to-12) |

### 통계 감사: 멱법칙(Power-Law) 편중과 제번스의 역설 둔화

단순 헤드라인 비율만 보면 분모와 분포를 놓치기 쉽습니다.

1. **Hugging Face의 극단적 멱법칙 꼬리:** [Hugging Face 2026년 여름 보고서](https://huggingface.co/blog/state-of-open-models-summer-2026)는 2026년 1~8월 사이 공개 모델 저장소가 `243만 개`에서 `296만 개`로 늘었지만, **전체 모델의 85.6%는 누적 다운로드 200회 미만**이며 **상위 1.5%의 저장소가 전체 다운로드의 99.2%를 차지한다**고 경고합니다. 중국의 41% 점유율과 Qwen의 18만 개 이상 파생 모델은 중국 모델 전반의 균등한 성공이라기보다 최상위 소수 생태계의 초집중을 반영합니다.
2. **토큰은 폭증하고 지출은 멈췄다:** 2026년 11월 26일 OpenRouter가 발표한 분석([*Is Jevons Paradox holding?*](https://openrouter.ai/blog/insights/is-jevons-paradox-holding/))은 핵심 퍼즐을 풀어줍니다. 2026년 상반기까지는 토큰 가격이 내려갈수록 수요가 더 크게 폭증해 총 지출까지 늘어나는 전형적 '제번스의 역설'이 작동했습니다. 하지만 하반기 들어 연결고리가 급격히 약해졌습니다. **2026년 연초 대비 토큰 물량은 44배** 뛰었고(7월 이후로도 월간 약 39% 성장 지속), **혼합 토큰 단가는 약 83% 하락**한 반면, **총 지출 증가는 7.6배**에 그쳤고 **10월 초 이후로는 사실상 제자리걸음**을 했습니다. 분기별 수요 가격탄력성은 **1분기 5.4**, **2분기 5.5**에서 **3분기 1.6**, **4분기 1.2**로 떨어져, 구매자들이 가격 인하분을 예산 확대가 아니라 순수 비용 절감으로 흡수하는 임계치(`1.0`) 턱밑까지 내려왔습니다.

```mermaid
xychart-beta
    title "OpenRouter 2026년 분기별 토큰 수요 가격탄력성 (로그 토큰/가격 변화율)"
    x-axis ["Q1 2026", "Q2 2026", "Q3 2026", "Q4 2026"]
    y-axis "수요 탄력성 (1.0 초과 = 총 지출 증가)" 0 --> 6
    bar [5.4, 5.5, 1.6, 1.2]
    line [5.4, 5.5, 1.6, 1.2]
```

이 차트 한 장이 많은 것을 설명합니다. 기업과 코딩 에이전트 개발자들은 중국 오픈 웨이트 토큰을 수돗물처럼 들이켜고 있습니다. `GLM-5.2`가 단일 턴 HTML 웹 디자인 평가에서 `Claude Fable 5`를 앞질렀거나 맞먹으면서도 출력 토큰 100만 개당 가격이 `$50` 대비 `$4.40`(약 10분의 1 수준)에 불과했던 것처럼([Hugging Face 가을 보고서](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026)), 단가가 워낙 싸기 때문에 글로벌 API 라우터 물량의 60% 이상을 점유해도 월가의 기업 매출 순위표에서는 존재감이 작아 보이는 것입니다.

---

## 2. 열광의 온도가 실제로 식은 여섯 가지 이유

물량과 매출의 착시를 걷어내고 보더라도, 2026년 하반기에는 분명히 분위기가 식을 만한 구조적 변화가 일어났습니다. "중국 오픈소스의 천하통일" 서사에서 김을 뺀 여섯 가지 구체적 원인입니다.

### 1. 비오염 에이전트 벤치마크가 다시 벌려놓은 프론티어 격차 (2026년 10월)

1년 넘게 오픈 웨이트 진영의 가장 강력한 무기는 "공개 리더보드에서 중국 오픈 모델이 미국 최고 폐쇄형 모델에 불과 **3점** 차로 따라붙었다"(Artificial Analysis 구형 v4.3 기준)는 사실이었습니다.

하지만 2026년 10월 말 Artificial Analysis는 데이터 오염과 단순 질의응답을 걸러내기 위해 **Intelligence Index v5**로 판을 갈았습니다([평가 방법론](https://artificialanalysis.ai/methodology/intelligence-benchmarking), [AI Weekly](https://aiweekly.co/alerts/artificial-analysis-intelligence-index-v5-widens-open-vs-closed-model-gap-to-12)). 지식 노동(`AA-Briefcase`, `AutomationBench-AA`, `GDP.pdf`), 코딩(`FrontierCode 2.0`, `Terminal-Bench 4.0`), 과학(`Terminal-Bench-Science`, `CritPt v2`), 일반 정확도(`AA-Omniscience v1.1`, `HLE-Diamond`) 네 영역을 `25%`씩 균등 배분하고, 전체 점수의 **약 60%를 비공개·보유(held-out) 테스트 세트**로 전환했습니다.

공개 벤치마크 패턴 암기가 막히고 다단계 터미널·저장소 실전 과제가 투입되자 순위가 갈렸습니다.
* **Claude Opus 5.5**, **GPT-6 Astra / 6.1 Sol**, **Gemini 4** 계열 등 미국 최상위 폐쇄형 모델은 50점대 중후반을 유지했습니다.
* 반면 오픈 웨이트 모델들은 엄격해진 비공개 프레임워크 아래 **12~16점씩 일제히 하락**했습니다. **Kimi K3.1 Pro**가 `46`점으로 약 **12점 차**, 다운로드 가능한 **DeepSeek V4.1 Flash**와 **GLM-5.3**은 `32`점대까지 내려가며 최상위 폐쇄형 모델과 **26점 격차**가 벌어졌습니다.

물론 [Hugging Face 가을 보고서](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026)가 짚듯 `GPQA Diamond`(Kimi K3 `93.5%` vs. GPT-5.6 Sol `94.1%`)나 `Terminal-Bench 2.1`(`88.3%` vs. `88.8%`) 같은 표준 코딩·과학 벤치마크에서 최상위 오픈 모델은 여전히 폐쇄형 대비 **2~5개월** 뒤처진 수준까지 따라붙어 있습니다. 두 사실은 모순되지 않습니다. 오픈 웨이트는 일상 코딩과 지식 작업에서는 이미 놀라울 만큼 근접했지만, 막대한 강화학습(RL)과 전용 하네스가 결합된 **비공개·장기 에이전트 평가에서는 미국 폐쇄형 연구소들이 다시 확실한 해자를 입증**했고, 이것이 "오픈=프론티어 동급" 열기를 식혔습니다.

### 2. 플래그십 '개방성'의 균열: 폐쇄형 Max 모델, 핵심 이탈, MaaS 제한

2025년의 구도는 명쾌했습니다. "미국은 닫고, 중국은 연다." 2026년 말에는 중국 쪽에서도 이 이분법이 깨졌습니다.
* **알리바바 Qwen 리더십 충격과 `Qwen4-Max` 비공개 전환:** 2026년 3월, Qwen의 기술 총괄이자 오픈소스 전도사였던 **린쥔양(Junyang Lin)**과 핵심 연구진들이 돌연 사임했습니다([KrASIA](https://kr-asia.com/alibaba-scrambles-after-sudden-departure-of-qwen-tech-lead)). 이어 11월 알리바바는 2조 4,000억 파라미터 규모의 플래그십 **`Qwen4-Max`**(활성 71B, 1M 컨텍스트)를 **오직 알리바바 클라우드용 폐쇄형 API/클라우드 모델로만 출시**했고, 오픈 웨이트 공개는 추후 하위 Qwen 4 모델로 미뤘습니다.
* **DeepSeek의 점진적 궤도:** 시장이 손꼽아 기다리던 차기 쇼크 모델 **DeepSeek-R2**는 학습 및 하드웨어 전환 병목 보도 속에 단독 충격파로 등장하지 못했습니다. 대신 DeepSeek은 4월 V4 프리뷰, 7월 **V4-Flash**(`284B` / 활성 `13B`), 8월 **V4-Pro**(`1.6T` / 활성 `49B`), 9~10월 **V4.1-Flash**로 이어지는 안정적 V 시리즈 개선에 집중했습니다([YottaLabs](https://www.yottalabs.ai/post/deepseek-v4-release-date-specs-how-to-access-2026)). 모두 **MIT 라이선스**로 풀려 실무자들에겐 축복이었지만, 시장을 뒤흔들 드라마는 줄었습니다.
* **1조 파라미터 이상 모델의 라이선스 장벽:** [Hugging Face 가을 보고서](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026)는 라이선스 양극화를 짚습니다. `20B–40B` 실용 모델은 MIT·Apache 2.0을 유지하는 반면, **`Kimi-K3`**와 **`GLM-5.3`** 같은 1조 파라미터 이상 프론티어 모델은 경쟁 클라우드의 상업적 재호스팅을 막는 **서비스형 모델(MaaS) 예외 조항**을 달고 나오기 시작했습니다.

### 3. 1조 파라미터 '메모리 장벽'이 로컬 취미 생태계를 소외시켰다

2024~2025년 오픈소스 열기의 상당 부분은 듀얼 RTX 3090/4090이나 Mac Studio에서 `7B–70B` 양자화 모델을 직접 돌리던 `r/LocalLLaMA` 커뮤니티에서 나왔습니다. 2026년 중국 프론티어 연구소들은 이들을 두고 멀리 떠나버렸습니다.

[Hugging Face 2026년 여름 오픈 모델 보고서](https://huggingface.co/blog/state-of-open-models-summer-2026)에 따르면 중국 연구소들은 작은 모델부터 키우는 **"단계적 성장(progression)을 아예 건너뛰었습니다."** 2026년 거의 매달 중국의 최대 오픈 모델 크기가 미국을 앞질렀고, 월간 최고 파라미터는 **754B에서 2조 7,800억(2.78T)**에 달했습니다. **Moonshot, MiniMax, Xiaomi, Z.ai**는 `70B` 이하 모델을 거의 내지 않았고, Ant Group과 Meituan까지 1조 파라미터 선을 넘었습니다.

문제는 하드웨어 물리학입니다. 희소 MoE가 토큰당 `32B`나 `49B`만 활성화하더라도 **전체 가중치가 메모리(VRAM/RAM)에 올라가 있어야** 합니다. 4비트 양자화를 해도 1조 파라미터 모델은 **500 GB 이상의 메모리**가 필요합니다. 24 GB나 32 GB GPU 한 장을 가진 개인 개발자에게 1.6T '오픈 웨이트' 모델은 사실상 폐쇄형 API와 다를 바 없습니다. 결국 전 체급(`<1B`부터 `35B`까지)을 꾸준히 낸 곳은 알리바바 Qwen과 텐센트 정도였습니다.

### 4. 2026년 가을, 서구권 오픈 웨이트 진영의 반격

중국 연구소들이 오픈 웨이트 뉴스를 독점할 수 있었던 데는 Llama 4 이후 주춤했던 서구권의 공백도 컸습니다. 하지만 2026년 가을 판도가 바뀌었습니다. [Hugging Face 가을 보고서](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026)는 서구권의 가속 페달을 기록합니다.
* **Thinking Machines Lab의 `Inkling-2-Mini`**: 공개 `13일` 만에 좋아요 `6,921개`를 기록하며 서구권 최단 기록을 세웠습니다.
* **NVIDIA `Nemotron 3.5 Lightning`**: 누적 다운로드 `244만 회`를 돌파했습니다.
* **Meta `Muse-Glimmer-30B`(Apache 2.0)**: `125만 회` 다운로드를 기록했고, **Mistral Large 4**와 **Reflection**도 가세했습니다.

이제 오픈 웨이트 무대에서 중국이 유일한 주인공이 아니니, 관심도 자연스럽게 분산되었습니다.

### 5. 규제·보안 시선 아래 이뤄지는 '조용한 실무 사용'

미국 기업들의 중국 오픈 웨이트 의존도가 높아지면서 공급망 안보, 데이터 경유지, 증류(distillation) 논쟁에 대한 워싱턴의 감시도 강해졌습니다([Lawfare](https://www.lawfaremedia.org/article/america-needs-homegrown-open-weight-models)). 그러자 OpenRouter 같은 라우터들은 미국 내 GPU에서만 추론이 이뤄지도록 보장하는 미국 리전 내 라우팅(in-region routing)을 도입했습니다. 그 결과 독특한 침묵이 생겼습니다. **서구 스타트업들은 뒤에서 DeepSeek이나 GLM 가중치를 미국 서버에 띄워 비용을 80%씩 아끼면서도, 공개 석상에서는 굳이 자랑하지 않게 된 것입니다.**

### 6. 일상화: '스푸트니크'가 '상수도 배관'이 될 때

마지막으로 인간의 관심은 놀라움에 무뎌집니다. DeepSeek-R1이 충격적이었던 이유는 "무한한 엔비디아 클러스터와 미국 폐쇄형 연구소만 프론티어 AI를 만든다"는 통념을 깼기 때문입니다. 2026년 12월 현재, 중국 연구소가 빠르고 값싼 고효율 MoE 코딩 모델을 내놓는 일은 평범한 화요일 일상일 뿐입니다. 전기와 수도는 고장 나기 전까지 아무도 찬양하지 않습니다.

---

## 3. 원인과 결과 분리하기: 왜 열기의 방향이 달라졌는가?

"중국 모델이 망가졌다"거나 "미국 규제로 막혔다"는 식의 단순 논리를 피하기 위해, 2026년 말의 데이터를 네 가지 경쟁 가설로 교차 검증했습니다.

| 인과 가설 | 검증 메커니즘 | 2026년 말 실증 판정 |
| :--- | :--- | :--- |
| **직접 인과** | AA v5 비공개 평가 격차 확대, `Qwen4-Max` 비공개화, 1T+ MoE VRAM 장벽, MaaS 라이선스 제한이 오픈소스 열광을 직접 식혔다. | **강력히 지지됨** — 2026년 가을 연구자·로컬 커뮤니티 체감 변화의 시점과 정확히 일치. |
| **역인과** | 프론티어 가중치를 공짜로 풀어도 서구권 홍보·평판 수익이 줄어들자, 수익 압박을 받던 중국 대기업(알리바바 등)이 폐쇄형 수익화로 돌아섰다. | **부분 지지** — 2026년 3월 이후 막대한 학습 비용을 무료 인지도만으로 정당화하기 어려워진 알리바바의 선회를 설명. |
| **숨은 제3변수 (교란 요인)** | 2026년 AI 경쟁의 무게중심이 *정적 사전학습*에서 *장기 에이전트 RL·비공개 툴 하네스·기업 유통망*으로 이동하면서 미국의 컴퓨팅·자본 우위가 다시 부각되었다. | **핵심 구조적 동인** — AA v5 점수 격차와 오픈 모델의 '저마진 배관 장악'을 동시에 설명. |
| **상호 피드백 루프** | 출혈 가격 경쟁(`-83%` 단가 하락)으로 API 매출 증가가 정체되자(4분기 탄력성 `1.2`), 연구소들이 폐쇄형 플래그십·MaaS 제한으로 피신했고, 이것이 다시 오픈소스 열기를 식혔다. | **확인된 악순환/피드백 고리** — OpenRouter 11월 제번스 둔화와 알리바바·Moonshot의 상업화 선택을 직결. |

이 네 가지 힘이 맞물리며 2026년 말 AI 스택은 서로를 지탱하는 두 개의 층으로 뚜렷이 갈라졌습니다.

```mermaid
flowchart TD
    subgraph SG1["폐쇄형 프론티어 계층 (미국 기업 AI 지출의 '86%')"]
        U1["미국 프론티어 연구소<br/>(Anthropic, OpenAI, Google)"] --> U2["고강도 에이전트 RL & 전용 하네스<br/>(AA v5 비공개 평가에서 12-26점 우위)"]
        U2 --> U3["고마진 기업 AI 예산 독점<br/>(오픈 웨이트는 전체 지출의 '4%')"]
    end

    subgraph SG2["오픈 웨이트 범용 계층 (OpenRouter 토큰의 '60-65%')"]
        C1["중국 오픈 웨이트 연구소<br/>(DeepSeek, Qwen, Kimi, GLM)"] --> C2["80-90% 저렴한 추론 비용<br/>& Hugging Face 다운로드 '41%'"]
        C2 --> C3["가격 전쟁 & 제번스 둔화<br/>(단가 '-83%', 4분기 탄력성 '1.2')"]
        C3 --> C4["수익화 압박:<br/>'Qwen4-Max' 폐쇄화, MaaS 제한 & 1T+ MoE"]
    end

    C4 -->|"로컬 GPU 애호가 소외;<br/>커뮤니티 열기 냉각"| U2
    U3 -->|"비용 민감형 에이전트 루프는<br/>미국 내 호스팅된 값싼 중국 가중치로 분산"| C2
```

---

## 4. 부정적 시각: 누가 손해를 보고 있으며, 무엇이 보이지 않는가?

어떤 승리 서사에도 보이지 않는 패자와 청구서가 존재합니다. 화려한 채택률 이면의 네 가지 그늘입니다.

* **마진 함정에 빠진 오픈 웨이트 연구소:** 프론티어에 근접한 가중치를 무료로 푸는 순간 잔인한 가격 발견이 시작됩니다. `DeepSeek`, `Zhipu`, `Moonshot`이 토큰 백만 개당 몇 센트 수준으로 서로 단가를 깎아내리는 동안 소비자 잉여는 전부 개발자가 가져가고(4분기 탄력성 `1.2`), 천문학적 설비투자(Capex)와 R&D 적자는 모델 연구소가 떠안습니다. `Qwen4-Max`의 폐쇄 전환이나 MaaS 재판매 제한은 배신이 아니라 생존 본능에 가깝습니다.
* **사이에 낀 로컬 개발자:** `27B–35B` 모델들은 여전히 소비자 GPU에서 훌륭히 돌아가지만, 최상위 지능을 `754B–2.78T`에 밀어 넣는 흐름은 '오픈 웨이트'를 사실상 **데이터센터 전용 오픈 웨이트**로 바꿔놓았습니다. 클라우드 사업자만 돌릴 수 있다면 개인에게는 닫힌 것과 비슷합니다.
* **서구 스타트업의 그림자 공급망 리스크:** [Lawfare](https://www.lawfaremedia.org/article/america-needs-homegrown-open-weight-models)가 지적하듯 미국 기업 오픈 웨이트 지출의 `89%`가 중국계 모델로 쏠린 현상은 잠재적 정책 뇌관입니다. 지금 당장 MIT/Apache 라이선스 가중치를 미국 GPU 위에서 돌리더라도, 향후 연방 조달 금지, 수출통제 연계 감사, 차세대 체크포인트의 라이선스 변경이 닥치면 고통스러운 재이식 비용을 치를 수 있습니다.
* **생존자 편향과 묘지(Graveyard) 감사:** 승자만 보면 착시가 생깁니다. 현대 오픈 웨이트 시대를 연 **Meta Llama**는 Menlo Ventures의 2026년 말 조사에서 미국 기업 오픈 웨이트 지출 비중이 **7%**까지 주저앉았습니다(최근 `Muse-Glimmer-30B`로 재건을 시도 중이지만 갈 길이 멉니다). 그리고 Hugging Face에 올라온 약 300만 개 모델 중 **85.6%**는 평생 다운로드 200회도 넘기지 못한 채 조용히 잊혔습니다.

---

## 5. 포렌식 최종 판정: 우리가 실제로 보는 그림

"중국 오픈 AI 모델"을 두고 *"OpenAI를 파산시킬 것"*이라거나 *"이제 끝났다"*는 식의 이분법으로 접근하면 데이터를 놓칩니다. 상황에 따라 명확한 **조건부 판단(If-Clauses)**이 필요합니다.

* **만약** 단위 경제성이 제품 생존을 가르는 **대량 코딩 루프, 문서 파이프라인, 합성 데이터 생성, 저비용 에이전트 하위 작업**을 구축한다면: 리전 내(in-region) 호스팅되는 중국 오픈 웨이트 실무 모델(`DeepSeek V4.1-Flash`, `Qwen 3.8`, `GLM-5.x`, `Kimi K3`)은 여전히 **지구상에서 대체 불가능한 가성비 기본값**입니다.
* **만약** 15점의 정확도 우위가 10배 비싼 토큰 비용을 거뜬히 상쇄하는 **고위험 기업 환경의 장기·자율 에이전트**를 배포한다면: 현재 비오염 평가에서 실질적 우위를 가진 **미국 폐쇄형 프론티어 모델**(`Claude Opus 5.5`, `GPT-6`, `Gemini 4`)을 쓰는 편이 합리적입니다.
* **만약** GPU 1장(`24–32 GB` VRAM)으로 **로컬 개발**을 하는 빌더라면: 1조+ 파라미터 쇼케이스 모델은 무시하고, `Qwen 3.8 (27B)`, Meta `Muse-Glimmer-30B`, Thinking Machines `Inkling-2-Mini`가 치열하게 맞붙고 있는 **`20B–40B` 체급**에 집중해야 합니다.

### 2027년 확률 가중 시나리오

| 2027년 시나리오 | 부여 확률 | 구조적 동인 및 예상 전개 |
| :--- | :---: | :--- |
| **기본 시나리오: 이원화된 균형 (Bifurcated Equilibrium)** | **55%** | 미국 폐쇄형 연구소가 비공개 에이전트 평가에서 3~9개월 리드와 전체 기업 AI 매출 `80%+`를 유지. 중국 연구소는 개방형 `20B–40B` 실무 모델 + 폐쇄형/MaaS 제한 `1T+` 플래그십의 하이브리드 전략으로 글로벌 토큰 물량의 `50–65%`를 계속 장악. |
| **중국 오픈 모델 약세 시나리오: 폐쇄화 + 규제 압박** | **25%** | 연산 비용 회수를 위해 알리바바 `Qwen4-Max`처럼 폐쇄형 API로 선회하는 중국 연구소가 늘고, 서구 오픈 진영(`Thinking Machines`, `NVIDIA`, `Meta`, `Mistral`)의 약진과 미·EU 공공 조달 규제가 서구 프로덕션 스택 내 중국 비중을 잠식. |
| **강세 시나리오: 제2의 'DeepSeek 모멘트'** | **20%** | 중국 연구소가 깔끔한 MIT/Apache 라이선스로 혁신적인 RL 기반 에이전트 아키텍처를 공개해, 미국 가격의 10분의 1 수준으로 Artificial Analysis v5+ 비공개 격차를 지워버리며 다시 한 번 글로벌 충격파를 일으킴. |

**최종 판정:** "열기가 식은 것 같다"는 당신의 직관은 정확한 문화적 변화를 포착했습니다. 다만 방향을 거꾸로 해석하기 쉽습니다. **중국 오픈 모델에 대한 '열기'가 식은 것은 패배해서가 아니라, 미국 폐쇄형 연구소들이 고마진 에이전트 최전선을 다시 넓히는 바로 그 순간 중국 모델들이 지루하지만 없어서는 안 될 '범용 인프라 배관'으로 정착했기 때문입니다.** 기술 세계에서 보이지 않는 배관이 되는 일은 소셜미디어에서 더 이상 화제가 되지 않지만, 대개 다음 10년의 표준을 거머쥐는 방식이기도 합니다.

---

### 검증된 1차 출처

* Hugging Face — [State of Open Source on Hugging Face: Fall 2026](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026) (2026년 11월 30일)
* Hugging Face — [State of Open Models: Summer 2026](https://huggingface.co/blog/state-of-open-models-summer-2026)
* Hugging Face — [State of Open Source on Hugging Face: Spring 2026](https://huggingface.co/blog/huggingface/state-of-os-hf-spring-2026)
* OpenRouter — [Is Jevons Paradox holding?](https://openrouter.ai/blog/insights/is-jevons-paradox-holding/) (2026년 11월 26일)
* Artificial Analysis — [Trends & Leaderboards](https://artificialanalysis.ai/trends) 및 [Intelligence Benchmarking Methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking)
* AI Weekly — [Artificial Analysis Intelligence Index v5 Widens Open vs Closed Model Gap](https://aiweekly.co/alerts/artificial-analysis-intelligence-index-v5-widens-open-vs-closed-model-gap-to-12) (2026년 10월)
* Menlo Ventures *2026 State of Enterprise AI* — [Chinese Models Take 89% of U.S. Enterprise Open-Source AI Spend](https://dealroom.co/news/170568-chinese-models-take-89-of-us-enterprise-open-source-ai-spend-led-by-kimi/) (2026년 11월, Dealroom 요약)
* KrASIA — [Alibaba Scrambles After Sudden Departure of Qwen Tech Lead](https://kr-asia.com/alibaba-scrambles-after-sudden-departure-of-qwen-tech-lead) (2026년 3월)
* YottaLabs — [DeepSeek V4 Release Date, Specs & Licensing](https://www.yottalabs.ai/post/deepseek-v4-release-date-specs-how-to-access-2026) (2026년)
* Lawfare — [America Needs Homegrown Open-Weight Models](https://www.lawfaremedia.org/article/america-needs-homegrown-open-weight-models) (2026년)
