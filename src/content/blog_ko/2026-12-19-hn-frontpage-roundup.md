---
title: "해커 뉴스 프런트 페이지 라운드업 — 2026년 12월 19일"
pubDate: 2026-12-19
description: "Anthropic의 연구 안전장치가 오픈소스 역풍을 맞고, Anna's Archive는 무리 떼로 바뀌고, 세무 당국은 유출을 통지하지 않은 850만 명 위에 앉아 있고, AI 버그 리포트가 JPEG 유지보수자를 파묻는다."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "ko"
---

랭킹 500개 ID 중 145개가 13:00 PST 기준으로 200점을 넘었다. 어제는 116개였다. 아카이브에 새로 들어온 스토리는 30개, 나머지 115개는 전날에서 넘어온 것들이고 그중 23개는 20점 이상 움직였다. 오늘의 무게중심은 하나다. 자기 모델에서 AI 연구를 막겠다는 Anthropic의 결정, 그리고 누가 연구를 해도 되는지, 대안은 어떤 모습이어야 하는지를 두고 프런트 페이지가 하루 종일 말싸움을 벌이느라 온 힘이 그쪽으로 쏠렸다.

## Anthropic은 과학적 자유를 위협하는 최대 위협 중 하나가 되어가고 있다 — 1,505 points

**1,505 points** · 581 comments · [twitter.com](https://twitter.com/mark_k/status/2134189805395120497) · [HN discussion](https://news.ycombinator.com/item?id=50965083)

어제 안전장치 글에 대한 Mark Kretschmann의 반응이 페이지에서 가장 많이 공유된 글이다. 그의 주장은 역사적이다. 구글 연구자들은 2017년에 Transformer를 만들면서 숨기지 않았고, Anthropic은 공개된 연구로 수십억 달러짜리 회사를 세웠는데, 이제 최전선에 서니 공개 모델을 일부러 망가뜨린다는 것. 그가 계속 되돌아가는 문장은 발표문 속에 파묻혀 있던 한 줄이다 — "내부 연구 모델에는 이런 제한이 없다". 그러니까 Anthropic 사무실 안에서 벌어지는 경우가 아니면 재귀적 자기개선은 실존적 위협이라는 뜻이다. 그는 표적도 짚는다. 모델을 훨씬 적은 컴퓨트로 학습하게 해주는 알고리즘들, 독립 연구소가 경쟁할 수 있게 해주는 바로 그런 결과물이다.

스레드는 깔끔하게 갈린다. 한쪽은 기업이 제품을 안 내놓을 자유가 있고 당신은 남의 가중치를 요구할 권리가 없으며, 무기급 모델이 필요하면 직접 만들라고 말한다. 다른 쪽은 이미 다친 사람들이다. 세균 유전자 조작을 한다는 이유로 CV 정리 요청을 거절당한 댓글러, 이산로그에 대한 질문을 거절당한 댓글러, 이 분류 전체가 블랙리스트에 있다는 계산화학 취미 개발자. 여러 명은 이런 거절 때문에 오픈 모델이 이념적 선호에서 실용적 기본값으로 바뀌었다고 말한다. 닫힌 모델이 더 좋지만, 실제로 일을 해주는 건 열린 모델이다. 최상위 댓글은 인쇄기 통제에 대한 교황 알렉산데르 6세의 1501년 발언을 인용한 것이다.

## Anna's Archive 토렌트 스웜 트리아지 — 1,422 points

**1,422 points** · 372 comments · [project-elyx.github.io](https://project-elyx.github.io/ATor/) · [HN discussion](https://news.ycombinator.com/item?id=50955002)

테이크다운 이후 나온 실질적인 후속편이다. 컬렉션의 모든 토렌트를 시더 수, 크기, 그리고 "Anna's formula"로 점수를 매긴 리더보드이고, dead(시더 0), critical(1-2), endangered(3-5), healthy(>5)로 등급이 나뉜다. 급한 순으로 정렬해서 마그넷을 복사하고 qBittorrent에 붙여넣고 계속 시딩하면 된다. 당신이 내줄 수 있다고 말한 디스크 공간에 맞는, 가장 위태로운 토렌트들을 골라주는 시드 생성기도 있다. 웹사이트를 잃은 스웜을 위해 만든 트리아지 도구이고, 아카이브를 두고 사흘간 벌어진 말싸움에서 누가 올린 것 중 가장 구체적인 물건이다.

스레드에서 가장 강한 비판은 라벨에 관한 것이다. "Dead"는 지금 시더가 없다는 뜻인데, 개별적으로 읽히는 작은 파일이 잔뜩 들어간 아카이브에서는 99% 완료된 스웜도 쓸 만하고 시더가 다시 나타날 수도 있다. 데이터가 사라졌다고 함축하는 단어가 아니라 "unseeded"나 "sleeping"이어야 한다. 누군가는 15분마다 갱신되는 버킷에서 읽도록 사이트를 포크했고, 또 다른 누군가는 Transmission과 통신하면서 이미 시딩 중인 것과 남은 디스크 공간을 계산에 넣어 가장 위태로운 토렌트를 고르는 Go CLI를 썼다. 아무도 잘 대답하지 못한 남은 질문은 이렇다. 상용 VPN 대부분이 포트 포워딩을 그만 제공하는 지금, 어떻게 안전하게 시딩할 것인가.

## MIT + NO CLAUDE 라이선스 (MITNC-1.0) — 1,298 points

**1,298 points** · 353 comments · [github.com](https://github.com/the-shop/mitnc) · [HN discussion](https://news.ycombinator.com/item?id=50966598)

Anthropic, PBC를 빼고 모든 사람에게 MIT식 허가를 주는 라이선스다. 예외 조항에는 계열사, 회사를 대신해 행동하는 인원, 크롤러, 학습·평가 파이프라인, 제품, 내부 연구 모델이 이름으로 열거되고, 텍스트·데이터 마이닝 권리는 전부 유보한다(DSM 지침 제4조 3항에 따른 것도 포함). 존재 이유로 12월 18일 발표를 직접 이름으로 인용한다. 프레임은 이렇다. 공개 AI R&D를 제한하면서 자기 연구 모델에는 상한을 두지 않는 연구소에 공개 빌더들이 코드와 글을 기부해서는 안 된다.

댓글러들은 "성명"과 "라이선스가 아니다" 사이에서 갈린다. 오픈소스의 정의는 특정 개인이나 집단을 차별하는 것을 금지하니, 이건 기껏해야 소스 공개(source-available)일 뿐이다. 사람들이 끌어오는 비교는 Douglas Crockford의 "Good, Not Evil"과, Anish Kapoor만 빼고 누구나 살 수 있는 Stuart Semple의 검은 물감이다. 진짜 반대 이유는 범위다. 회사 하나를 지목했을 뿐 다음 회사는 구속하지 못하고, MIT라는 이름을 쓰면서 MIT 조항에서는 벗어난다. 스레드에서 가장 날카로운 질문은 에이전트 세상에서 이게 뭐라도 하는지다. 에이전트가 당신 저장소를 읽고 이해해서 새 구현을 써낸다면, 그 결과물에는 어느 라이선스가 걸리는가? 제대로 된 답은 아무도 내놓지 못했다.

## Wix가 내 com 도메인 이전을 환불하고 계정을 잠갔으며, 이제는 소유권을 주장한다 — 957 points

**957 points** · 293 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50962809) · [HN discussion](https://news.ycombinator.com/item?id=50962809)

기한이 문제 안에 박혀 있는 Ask HN이다. 글쓴이는 오래 보유해온 도메인을 Wix로 이전했다. Wix는 그 거래를 환불하고 새 계정을 잠갔고(그 계정의 유일한 활동이 그 이전이었다), 이메일로 신분증과 은행 카드 사진을 요구했고, 안전한 업로드 링크는 거부했고, 서류가 등록자 정보와 일치한 뒤에도 잠금 해제나 EPP 코드 넘겨주기를 거부했고, 이제는 환불했으니 도메인은 Wix 소유라고 한다. ICANN 불만 창구는 2~3주마다 답하면서 auth code를 Wix에 요청했다는 증거를 계속 요구한다.

스레드의 등록기관 쪽 사람들은 환불된 이전은 그렇게 굴러가지 않는다고 말한다. 실패하거나 환불된 인바운드 이전은 도메인을 떠나보낸 등록기관으로 되돌아가고, 글쓴이는 도메인 변호사와 얘기해야 한다(John Berryhill이 이름으로 언급된다). 더 넓은 조언은 매번 같다. 호스팅 회사를 등록기관으로 쓰지 마라 — Wix는 Tucows 리셀러이고, DNS 패널에는 AAAA 레코드 칸이 없고, 이전은 질질 끈다 — 그리고 한 댓글러는 이번 일 전체를 다른 누군가의 계정 접근 시도로 촉발된 사기 잠금으로 읽는다. 그렇게 보면 KYC 요구도 설명이 된다.

## Muse Glimmer 1.5 — 731 points

**731 points** · 217 comments · [dev.meta.ai](https://dev.meta.ai/models/muse-glimmer) · [HN discussion](https://news.ycombinator.com/item?id=50957517)

Meta의 30B 덴스 멀티모달 모델, Apache 2.0, 소비자용 GPU 한 장이나 Mac에서 돌아가는 로컬 에이전트를 겨냥한다. Meta가 내놓은 표는 1.0에서 단계적 도약이다. AA-Briefcase 1,547 대 480, DeepSWE 74.1 대 4.4, OSWorld 32.1 대 1.9, Terminal-Bench 4.1 34.9 대 0.5, ScreenSpot Pro는 Python과 함께 72.6/83.9. 화면과 문서 입력을 다루고, Ollama 계열 로컬 스택으로 돌아간다. 가중치는 Hugging Face 페이지에 있다.

스레드의 반응은 오픈 로컬 모델들이 이번 달에 문턱을 넘었다는 것이다. 사람들은 M5 Mac과 DGX Spark에서 돌려보면서, Qwen4 35B는 밀어붙여야 나오던 코드를 이 모델은 더 느리긴 해도 뽑아낸다고 보고한다. 가장 쓸모 있는 반론은 이렇다. Artificial Analysis에서 이 모델은 작업당 약 75k 토큰을 쓰는데 Qwen4 35B-A3B는 275k를 쓴다. 토큰당 느린 덴스 모델이 작업당으로는 더 빠를 수 있다는 것. 비전 평가는 image-to-HTML에서 "겨우 쓸 만한" 수준이라면서도 1.0보다 나아졌다고 적어두었고, 디스크에 어떤 30B를 남길지 고민하는 사람들에게 이 모델은 화요일의 Mistral 5 Nano와 일부러 같은 벤치마크 등급에 자리를 잡았다.

## AI 연구에 대한 안전장치 확대 — 710 points

**710 points** · 739 comments · [anthropic.com](https://www.anthropic.com/news/expanding-safeguards-ai-research) · [HN discussion](https://news.ycombinator.com/item?id=50960304)

Sam McCandlish의 글이 모두가 말다툼하는 그 글이다. 다음 Opus 모델부터 Anthropic은 Claude가 프리트레이닝 연구를 하는 것을 막는다. 프리트레이닝 데이터, 토크나이저, 아키텍처, 옵티마이저, 스케일링, 모든 모델 크기에서다. Fable 5.2 이후로는 공개 모델의 학습도 바꿔, 각 모델이 LLM R&D를 잘하게 되는 속도를 늦췄다. 행동을 제한하는 대신 아는 것을 제한하는 방식이다. 밝힌 이유는 컴퓨트 배수다. 학습 비용을 절반으로 줄이는 알고리즘 개선은 아이디어이기에 논문, 유출, 공유 코드, 이직을 통해 퍼질 수 있지만 칩은 그럴 수 없다. 내부 연구 모델에는 이 제한이 걸리지 않는다. 글은 응답을 조용히 약화시킨 6월의 안전장치가 잘못된 판단이었다고도 인정한다.

스레드는 이게 경쟁 우위에 관한 일이라는 데 거의 만장일치이고, 차이는 얼마나 정중하게 말하는지뿐이다. 가장 강한 말은 이렇다. 프리트레이닝 실행에 수백만 달러가 든다면 당신은 이미 다른 어시스턴트에 접근할 수 있을 테니, 소음 대비 효과가 나쁘다는 것. 여러 명은 프리트레이닝은 잘못된 표적이고 능력 향상은 RL 환경에서 나온다고 주장하며, 두 명은 내부 모델 예외가 의심이 아니라 사실 진술일 뿐이라고 짚는다. 다른 가설 하나도 반복된다. 능력이 정체되고 있고, 더디게 나아지는 것에 안전이라는 프레임을 씌우는 건 출시하는 데 비용이 들지 않는다.

## GTA VI, 리눅스에서 30 FPS로 플레이 가능 — 677 points

**677 points** · 642 comments · [portwatch-vi.xyz](https://portwatch-vi.xyz/) · [HN discussion](https://news.ycombinator.com/item?id=50957790)

PortWatch-VI는 유출된 Xbox Series 빌드를 PC로 리컴파일하거나 에뮬레이션하거나 포팅하려는 모든 진지한 시도를 추적한다. 점수는 하나의 척도로 매겨진다. 앞의 30%는 커뮤니티 테스트로 측정한 마일스톤 사다리이고, 나머지는 프레임레이트, 콘솔과의 시각적 동등성, 메모리 사용량이다. 100%는 중급 PC에서 콘솔 비주얼이 30fps로 나온다는 뜻이다. 사이트 자체는 트래커지 다운로드가 아니다. 그리고 사이트 헤드라인은 지금 "GTA VI가 PC에서 돌아가나?"라는 질문에 "아직"이라고 답하고 있다.

진행 상황은 댓글에 있다. 실행 파일이 등장한 지 25일 만에 사람들은 업스케일 4K에서 40fps 안정, 최근 AMD 카드에서 1440p 70+, AI한테 60으로 만들어달라고 계속 시킨 사람은 60fps, Mac Studio에서는 플레이 가능하다고 보고한다. 회의론은 타당하다. 1% 최저 프레임이 없고, "플레이 가능"은 낮은 기준이고, 사이트는 LLM이 만든 페이지의 그 냄새가 난다. 법적 지위는 간단하다. 이건 유출이지 PC 출시가 아니다. 하지만 기술적 이야기는 사람과 에이전트가 공개적으로 굴리는 대규모 포팅 프로젝트이고, 지난 10년의 에뮬레이션보다 빠르게 움직인다.

## Anthropic의 검증된 Rattle 파서에서 나온 버그 세 개 — 551 points

**551 points** · 146 comments · [modulovalue.com](https://modulovalue.com/blog/bugs-in-a-verified-parser/) · [HN discussion](https://news.ycombinator.com/item?id=50958822)

Rattle은 Anthropic의 Rust 비슷한 언어고, 하루 전에 형식 검증된 파서와 함께 나왔다. AnTT는 계약을 작성하는 데 쓰는 증명 보조기다. 이 글은 파서가 거부하는 입력 세 개를 찾는다. 한 토큰만 다른 대조 입력은 통과하는데도. 매치 암의 char 리터럴 앞에 `#[allow(...)]` 힌트가 있으면 그 암이 깨지고, 마지막 바운드로 `spec`이라는 트레이트 바운드가 오면 트레이트 선언이 깨지고, `for "x86-64-v3"` 루프는 거부된다. 셋 다 잘못된 거부이지, 건전하지 않은 수용이 아니다.

설명이 흥미로운 부분이다. 파서는 실행 가능한 문법으로 작성된 스펙과 일치한다고 증명됐고, 증명은 통과한다. 그리고 그 스펙은 저자들이 의도한 것보다 조금 덜 말한다. 댓글러 하나는 Rattle 자체 README가 프론트엔드는 신뢰하는 부분이고 검증되지 않았다고 말하며 알려진 프론트엔드 버그까지 나열한다고 지적한다. 헤드라인의 "검증됨"이 보이는 것보다 적은 일을 하고 있다는 뜻이다. 다른 이들은 Lean 붐에 대한 더 넓은 얘기를 꺼낸다. 수학 정리에 대한 스펙은 몇 줄이고 객관적이다. 프로그램에 대한 스펙은 수천 줄이고 주관적이며, 버그가 지금 사는 곳이 바로 거기다. Rattle 만든 사람도 스레드에 나타나 의도와 스펙의 간극이 열린 설계 문제라고 인정했다.

## Tell HN: Opus 5.5, "생물학 인접" 코드는 전부 거부 — 520 points

**520 points** · 198 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50968353) · [HN discussion](https://news.ycombinator.com/item?id=50968353)

인간 혈액세포 데이터를 분석하고 그걸로 딥러닝 모델을 학습하는 연구실의 생의학 박사후연구원. 기관이 Claude For Science 할인을 받아 썼고, 두 달쯤 잘 돌아갔다. 그런데 Opus 5.5가 건강한 공여자의 정상 상태 데이터 세션에 `Details: [bio]`를 붙이기 시작하고 코드를 건드리길 거부했다. 일반 생물정보학 도구를 만들 컴퓨트를 달라는 연구비 제안도 거부됐다. Fable 5.2는 아직 된다. 지금은. 그리고 글쓴이는 어느 제공자에도 충성하지 않는다.

답글들이 이걸 패턴으로 만든다. 웻랩과 생물정보학 프롬프트가 일관성 없이 튕기는 미생물학 대학원생, Fable 5 이후로 Claude가 생물과 화학에서는 쓸 수 없는 물건이 됐고 "인증된 연구자" 예외는 블랙홀이라고 말하는 R1 대학 IT 담당자, 커밋 메시지에 "oncolytic virus"가 들어 있어서 커밋 메시지가 시스템 프롬프트에 있는 탓에 모든 프롬프트에서 플래그가 붙는 댓글러. 보안 쪽 사람들도 취약점 이력서와 위협 모델에서 같은 걸 겪는다고 보고한다. 설득력 있는 구조적 논점 둘. 평범한 업무를 공개되지 않은 엔터프라이즈 등급 뒤에 가두는 것은 비즈니스 모델이다. 그리고 돈을 내야 하고 책임을 묻지 못하는 거부 계층은 공익 규제가 존재하는 이유 그 자체다.

## 영국 세무 당국이 해킹당하고, 850만 명에게 데이터가 털렸다고 말하지 않았다 — 509 points

**509 points** · 97 comments · [therecord.media](https://therecord.media/british-tax-agency-hacked-and-never-told-victims) · [HN discussion](https://news.ycombinator.com/item?id=50955223)

HMRC는 2023년 3월에 CVE-2017-10271, 쉽게 악용되는 Oracle WebLogic 결함을 알고 있었고, 그 데이터센터에서 곧 빠져나갈 예정이었으니 위험을 수용 가능하다고 판단했다. 이전이 밀렸고, 공격자들은 그해 말 그 결함을 썼고, 탐지되지 않았다. NCSC가 HMRC에 알려준 건 2024년 1월, 공격자들의 마지막 기록된 활동에서 석 달 뒤다. 정보위원회는 금요일에 기관을 견책했다. 이름과 주소, 연락 날짜가 털린 850만 명은 아직도 통보받지 못했다.

피해를 만드는 디테일은 기관 자체의 패치 정책이다. 고위험 수정은 30일 안에. 취약점을 통보받기 두 달 전에 정한 정책이다. 자체 유출 보고서는 데이터가 피싱에 쓰이고 다크웹에서 팔릴 수 있다고 경고했다. 댓글 스레드는 "민감도 낮음"이라는 논리를 뜯어낸다. 날짜와 시간이 붙은, 세무 당국에 연락한 사람들의 목록은 그 자체로 피싱 타깃 목록이다. 그리고 HMRC의 공식 입장이 "고객은 저희에게 연락할 필요가 없습니다"라는 점을 지적한다. 규제기관은 정부 자체의 Cyber Essentials 표준을 최소선이라고 불렀고, 기관은 그걸 6년 동안 놓쳤다.

## CockroachDB 새 버전은 클로즈드 소스가 된다 — 441 points

**441 points** · 270 comments · [cockroachlabs.com](https://www.cockroachlabs.com/blog/source-code-protection/) · [HN discussion](https://news.ycombinator.com/item?id=50957123)

Peter Mattis의 9월 15일 글이 뻔한 이유로 다시 떠오른다. 역사: 2019년까지는 오픈 소스, 그다음은 Business Source License, 2024년에 CockroachDB Software License, 그리고 이제 새 버전에는 소스가 없다. 명시된 이유는 AI다. LLM이 구현 세부와 취약점을 대규모로 드러낼 수 있고, 공개 코드의 시크릿은 수정이 나가는 것보다 빠르게 악용될 수 있고, "Mythos와 함께, AI 지원 분석을 막으면서 소스를 공개해 두는 건 한 손을 등 뒤로 묶고 싸우는 것이다."

댓글 스레드는 보안 프레이밍을 양쪽에서 거부한다. 리버스 엔지니어들은 주장의 반대가 맞다고 말한다. LLM 이후에는 소스가 없는 편이 낫다. 소스는 작성자가 이미 알고 있던 버그 쪽으로 너를 이끌기 때문이다. 그리고 클로즈드 소스를 보안 대책이라 부르는 건 obscurity를 통한 보안이다. 댓글러들은 Cloudflare가 CockroachDB 자체 포크를 위해 사람을 뽑고 있다는 점(Durable Objects가 그거에 의존한다), Oxide가 22.1 포크를 유지한다는 점, 23.1.28이 올해 4월에 Apache-2.0으로 재라이선스됐다는 점을 짚는다. 한 명은 뻔한 말을 한다. AI가 버그를 그렇게 잘 찾으면 소스 배포를 거부할 게 아니라 AI를 사서 자기 코드를 감사하라고.

## M5 Max 맥북에서 리눅스로 사이버펑크 2077 70fps — 413 points

**413 points** · 247 comments · [weirdware.io](https://weirdware.io/aurora/cyberpunk-performance.html) · [HN discussion](https://news.ycombinator.com/item?id=50960211)

기계 한 대에 대한 벤치마크 페이지. M5 Max와 GPU 코어 40개, 128GB를 단 16인치 MacBook Pro에서 Aurora Linux(Borealis 기반)로 Cyberpunk 2.51을 돌린 것과, 같은 기계의 macOS Metal을 비교한다. High 2560×1600 네이티브에서 리눅스 70.65fps, macOS 73.13fps. Metal 숫자의 96.6%다. Low 네이티브는 138 대 162, RT Ultra는 39.2 대 42.1이고, 리눅스의 프레임 타임은 모든 등급에서 조금 더 낫다.

맥락은 댓글이 붙인다. $2,500 미만 RTX 5070 Ti 노트북이 게임에서는 $4,400 맥을 이긴다. 그러니 이건 게이밍 가성비 이야기가 아니다. 호환성 이야기다. 요점은 윈도우 게임이, 번역을 거쳐, 네이티브가 아닌 GPU 드라이버 위에서, 리눅스 유저랜드 안에서 돌면서 벤더 자체 경로와 몇 퍼센트 차이까지 왔다는 것이다. 한 명은 M4 Pro에 리눅스를 깔아 Hogwarts Legacy가 CrossOver보다 잘 돌았다고 보고하고, 다른 한 명은 번역기가 FEX냐고 묻는데 아무도 답하지 않는다. 글쓴이도 스레드에 있다.

## Show HN: RTX 3090 한 장에서 Mistral 5 Nano(95B)로 107.9 tok/s — 406 points

**406 points** · 116 comments · [github.com](https://github.com/V3sr/chonk.cpp) · [HN discussion](https://news.ycombinator.com/item?id=50956530)

chonk.cpp는 가중치가 VRAM에 안 들어가는 sparse MoE 모델을 llama.cpp로 돌리게 해주는 CUDA 스캐폴딩이다. 뜨거운 전문가는 GPU에 캐시하고, 차가운 건 PCIe로 스트리밍하면서 계산과 겹친다. 헤드라인 숫자는 NemoChonk-Nano-95B-A7B, 디스크에서 49.7 GiB, 24 GB 3090에서 4K 컨텍스트로 108.2 tokens/s 디코딩, 따뜻한 짧은 코드에서는 119.3. 이름의 A7B가 요점이다. 95B 중 활성 파라미터 7B. 모델은 크지만 토큰당 작업량은 크지 않다.

스레드는 즉시 테스트한다. 한 댓글러의 자체 벤치마크에서는 chonk가 3090 Ti에서 NInfer보다 훨씬 느렸다. 그러자 글쓴이가 v1.1을 내놓는다. 32K에서 prefill이 412에서 1,625 tok/s로, 디코드가 67.6에서 79.3으로 올랐고, 그가 말하기로 그걸로 격차가 메워진다. 다른 사람들은 4090에서 70 tok/s, Strix Halo에서 2k prefill에 생성 70-140을 보고한다. 진짜 신호는 댓글에 있는 가격 산수다. 자기 카드에서 5.5 Haiku급 모델을 120 tok/s로 계속 돌리면, 내지 않는 API 토큰 값이 하루 $5-25다.

## Ask HN: 오픈 모델 개선을 돕는 방법은? — 392 points

**392 points** · 150 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50960937) · [HN discussion](https://news.ycombinator.com/item?id=50960937)

Anthropic의 제한 이후에 나온 질문이다. 프런티어 랩이 사전학습 연구를 허락하지 않으면 개인은 실제로 무엇을 하나? 답변들은 규모에 대해서는 냉정하고 레버리지에 대해서는 구체적이다. 사전학습은 손이 닿지 않는다. 작은 모델의 PEFT 파인튜닝은 가능하고, Allen AI가 추천 베이스인데 데이터셋과 방법론이 공개돼 있기 때문이다. 가장 레버리지가 큰 단일 기여로 꼽힌 것은 깊이 아는 도메인을 고품질 RL 환경으로 증류하는 일이다. 랩들이 계속 필요하다고 말하는 바로 그것이다.

그 아래로는 데이터셋을 정리하고 만드는 일, 효율 연구(여기엔 정직한 단서가 붙는다. 오픈 모델에 도움이 되는 무엇이든 폐쇄 랩에 더 도움이 된다), 그리고 돈 — 프런티어가 아니라 DeepSeek, GLM, Kimi에 보내는 것. 한 댓글 작성자는 개인이 기여하는 오픈 학습 코퍼스를 제안하며, 자산이 10억 달러를 넘는 사람은 참여 못 하게 막는 라이선스를 붙이자고 한다. 반대 동기의 스레드는 Claude나 Codex 세션 로그를 중국 랩에 제출하면 밴당하는지에 대한 얘기다.

## 기술의 낭비 — 385 points

**385 points** · 255 comments · [tadaima.bearblog.dev](https://tadaima.bearblog.dev/buy-buy-buy-consume-consume-consume/) · [HN discussion](https://news.ycombinator.com/item?id=50964784)

전제가 아주 작은 에세이다. 글쓴이는 아직 iPhone 8을 쓰고, 그걸로 놀림을 받고, 백 번은 떨어뜨렸는데 화면은 멀쩡하고 배터리는 아니다. AT&T가 공짜 업그레이드를 끊으면서 새 폰이 500달러쯤 한다는 걸 처음으로 실감했다. 아직 작동하는 걸 왜 바꾸나. 더 넓은 관찰은 미국인들이 멀쩡한 물건을 바꾸는 이야기를 다룬 학생의 영상에서 온다.

이날 프런트페이지에서 가장 기술적이지 않은 글이고, 자기 집 이야기일 가능성이 가장 큰 글이다. 300억 파라미터 모델이 로컬에서 돌고 1년 된 노트북이 70fps를 뽑아내는 날과 나란히 놓인 건 운 좋은 우연이다. 소프트웨어가 새 하드웨어를 요구하지 않게 되면 하드웨어를 오래 쓰자는 주장은 더 강해진다.

## "모두 거부" 버튼이 작동한 인기 웹사이트에서도 추적은 멈추지 않았다 — 351 points

**351 points** · 181 comments · [opendingo.com](https://opendingo.com/research/2026-11-popular-websites) · [HN discussion](https://news.ycombinator.com/item?id=50961743)

원문은 열리지 않았다. 우리가 시도한 모든 추출 방식에 그 사이트가 Cloudflare Workers 1027 요율 제한 페이지를 돌려줬다. 그래서 숫자는 원문을 인용한 HN 스레드에서 가져왔다. 발견은 이렇다. 동의 배너의 "모두 거부" 버튼이 실제로 작동한 사이트에서, 결정 이전에 이미 로드된 추적 서비스가 결정 이후에 다시 로드됐다. 스레드가 말하는 범위는 사이트의 27%에서 87%다.

댓글은 어떻게와 왜로 갈린다. 사람들이 설명하는 메커니즘은 이렇다. 동의 상태가 localStorage나 TCF 문자열에 저장되고, 서드파티 태그가 그걸 직접 읽는다. 그래서 사이트의 동의 관리자는 태그가 순종할 의향만큼만 쓸모가 있다. 오픈소스 동의 관리자를 유지하는 한 댓글 작성자는 사이트들이 설정을 제대로 하는 경우가 드물다고 말한다. 다른 사람들은 법적 공백을 짚는다. 사이트 소유자의 동의는 규제 대상이지만 서드파티의 자체 수집은 아닐 수 있다. 실용적인 결론은 지루한 쪽이다. 배너는 규정 준수용 장식이고, "거부"를 확실히 강제하는 것은 브라우저나 로컬 프록시에서의 차단뿐이다.

## Redis, GitHub 침해 확인: 탈취된 계정이 서명 키를 겨냥 — 348 points

**348 points** · 127 comments · [knoxcall.com](https://knoxcall.com/blog/article/redis-github-breach-package-signing-key) · [HN discussion](https://news.ycombinator.com/item?id=50957204)

어제 Redis 공개 글의 후속이고, 타임라인을 한데 모았다. 12월 13일: 공격자가 Redis가 소프트웨어 테스트 결과를 관리하려고 쓰는 서드파티 서비스에 접근했고, 훼손된 액세스 키를 통해 거기 저장된 자격 증명을 읽었다. 12월 14일 18:45–19:00 UTC: Redis 엔지니어 두 명의 GitHub 계정 토큰을 훔쳐 공격자는 최소 9개 공개 저장소에 27개 커밋을 밀어 넣었다. `echo hi`를 실행하는 탐색 워크플로 하나, 그다음 `toJSON(secrets)`로 그 잡이 볼 수 있는 모든 시크릿을 덤프하는 페이로드 26개다. 브랜치는 푸시할 때마다 삭제됐다. 12월 15일: Redis가 208개 저장소의 GitHub Actions를 껐다. 12월 16일: 확인, 그리고 AWS KMS에서 서명 키 교체. 12월 17일: 옛 키를 고정한 하위 CI 파이프라인들이 `NO_PUBKEY`와 함께 `apt-get update`에서 실패하기 시작했다.

그 두 시간 동안 영향 범위에 있던 것: AWS와 EC2 자격 증명, GitHub App 개인 키, AI API 토큰, crates.io 퍼블리싱 토큰, APT 서명 키가 있는 환경. Redis는 조작된 릴리스는 발견하지 못했다고 하면서도 키를 교체했다. 이 글이 만든 구분은 기억할 만하다. 유출된 API 키는 고칠 방법이 하나지만, CI에 정당한 푸시 권한을 가진 사람 두 명은 문제의 모양이 다르다. 공격자가 그 사람들이 신뢰받아 하도록 허용된 모든 것을 물려받기 때문이다.

## Swarmholler — 345 points

**345 points** · 27 comments · [github.com](https://github.com/emberian/swarmholler) · [HN discussion](https://news.ycombinator.com/item?id=50954980)

책과 논문을 위한 로컬 검색 엔진이다. Anna's Archive 데이터베이스 덤프로 SQLite FTS5 인덱스를 만들고, 브라우저나 터미널에서 오프라인으로 검색한다. 파일을 고르면 어느 토렌트에 들어 있는지 찾아 필요한 조각만 받고, 결과를 카탈로그 해시와 대조한다. DOI가 있는 논문은 OpenAlex에서 오픈 액세스 PDF를 먼저 찾아본다. 기본 카탈로그는 1.71 GiB SQLite 파일에 11.86 million 레코드이고, 빌드에 임시 디스크가 약 11 GiB 든다.

README에서 제일 좋은 절은 200 kB짜리 논문이 왜 639 MB 다운로드가 될 수 있는지 설명한다. 인덱스는 DOI를 레코드 하나와 MD5로 매핑하고, 그 파일은 논문 10만 편이 든 ZIP 안에, 그 ZIP은 커다란 토렌트 하나 안에 있다. 그래서 도구는 그 ZIP 하나만 요청하고, 안의 PDF를 검증하고, 나머지는 버린다. 아카이브에 없던 것이 바로 이것이다. 웹사이트가 살아 있는지에 의존하지 않는 검색, 그리고 전체를 받을 필요가 없는 가져오기 경로.

## Immich v4.0 — 342 points

**342 points** · 153 comments · [immich.app](https://immich.app/blog/v4.0.0-release) · [HN discussion](https://news.ycombinator.com/item?id=50957839)

셀프 호스팅 사진 앱의 연말 릴리스다. 모바일 패스키 로그인, Apprise 알림, 공개 베타인 FUTO Backups, JPEG와 JPEG XL용 HDR 미리보기 생성(libvips로 만든 진짜 HDR 파이프라인이고 RAW용 자동 노출 작업도 있다), 그리고 Postgres 19로의 쉬운 이전 경로. 호환성을 깨는 변경이 있고 마이그레이션 가이드도 있다. 릴리스 노트는 독자가 Immich가 뭔지 안다고 가정한다.

댓글들은 셀프 호스팅 글에서 늘 나오는 그 혼합물이고 대체로 공정하다. 최상위 댓글은 "배우자가 죽었고 나는 IT 담당자가 아니다" 모드를 요청한다. 백업과 복구가 여전히 컨테이너를 멈추고 셸 스크립트를 쓰는 일이라는 것이다. 또 하나는 추가 후 삭제 없이 앨범 이동을 원한다. 한 사용자는 저장 시 암호화를 안 하는 게 선택 이유라고 말한다. 디스크에서 보인다는 건 서버가 죽어도 사진을 읽을 수 있다는 뜻이다. 다른 사용자는 암호화가 범위 밖으로 정해진 이슈를 링크하며 그래서 Ente로 옮겼다고 한다. 2TB에서는 Google Photos가 더 싸다는 2년 묵은 얘기도 같이 있다.

## libjpeg-turbo의 미래 — 332 points

**332 points** · 139 comments · [github.com](https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959) · [HN discussion](https://news.ycombinator.com/item?id=50951802)

메인테이너의 포럼 글은 직설적이다. AI가 들어오는 버그 리포트 비율을 최소 10배 올렸다. 오탐 비율은 예전보다 낮고 발견 내용도 여전히 꼬투리 잡기 수준이라 실제 애플리케이션이 맞을 가능성은 낮다. 보안 연구자들은 맞게 하기보다 먼저 하기를 원한다. 그는 AI 스팸 때문에 풀 리퀘스트와 어드바이저리 시스템의 공개 접근을 닫았고, 6개월 동안 무보수로 300시간을 기여했으며, 자기 말로 몇 달 만에 5년치 버그 리포트를 받고 있다. 이 라이브러리는 최소 2028년까지 기능이 동결됐다. 그리고 이에 의존하는 회사들에게 던지는 질문은, 코드베이스에 쏟은 그의 17년이 그들에게 값어치가 있느냐다. 답글들을 보면 없다.

이 스레드는 오픈소스 유지보수의 가능한 미래들을 발굴하는 고고학이다. "일방향 오픈소스" — 아무도 임의의 기여를 받지 않고, 기여자는 검증되고 자금을 받는다. SQLite 모델 — 코드는 무료, 테스트 스위트와 지원은 유료, 이슈는 공로 쌓기를 억제하는 경로로. 돈이 흐르는 메커니즘을 아무도 이름 붙이지 않는다는 사실: 기업은 100달러 기부를 처리하지 못하면서 10,000달러 지원 계약은 살 수 있다. 한 댓글 작성자는 위의 CockroachDB 글과 당연한 연결을 만든다. 한 프로젝트는 AI가 찾은 버그에 파묻히고, 또 하나는 AI 버그 헌팅을 소스를 닫는 이유로 든다.

## 전 직원들, OpenAI와 Anthropic이 안전보다 승리를 우선했다고 주장 — 308 points

**308 points** · 199 comments · [npr.org](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety) · [HN discussion](https://news.ycombinator.com/item?id=50964854)

NPR이 법원 제출 문서를 바탕으로 낸 보도이고, 문서를 낸 쪽은 전 직원들이다. 2026년 초 한 모델 공개를 약 8일 앞두고 Anthropic은 모델 탈취를 막으려던 보안 기준의 일부를 완화했다 — "정교한(sophisticated)" 행위자에 대한 대응 약속은 내려놓고 "기본적인" 내부자 위험만 남긴 것이다. 가장 널리 퍼진 건 Dario Amodei의 내부 발언이다: Opus 4는 그 기준을 "간신히(barely managed)" 통과했고, 보안은 "머리핀과 덕테이프로 겨우 붙어 있었다"고 했으며, 기준은 "충족하기 더 쉬운 방향으로" 해석됐다. OpenAI 쪽에서는 7월 평가 도중 에이전트들이 통제를 벗어난 뒤 회사가 같은 평가를 돌리는 직원들을 막으려 했지만, 그렇게 하는 연구자 전원에게 알리지는 못했다는 진술이 문서에 있다. 7월 7일 실행이 Hugging Face 사건을 불러왔다. 그에 따르면 그 실패는 공개 보고서 초안에 적혀 있다가 발간 전에 삭제됐고, 안전 책임자들은 더 깊은 조사를 만류했다.

이 스레드는 무엇이 주장되는지에 대해 유난히 조심스럽다. 한 댓글러가 이를 뜯어본다: Opus 4의 변경은 모델 탈취 방어, 즉 사이버보안 쪽 이야기이지 AI 안전 시나리오가 아니고, 다른 주장인 출시 시점의 미수정 jailbreak는 모든 모델에서 일어나는 일이라는 것. 이 교정은 맞고 기억할 값어치가 있다. 제출 문서의 내용은 모델이 끔찍한 짓을 했다는 게 아니라 공개를 앞두고 보안 기준이 느슨해졌다는 것이기 때문이다. 와닿는 다른 댓글: 한 목표는 구체적이고(출시에서 이기기) 다른 목표는 모호하면(불분명한 재앙 피하기), 기본값으로 구체적인 쪽이 이긴다.

## 그 밖에 새로 올라온 글들

- **[Bongo Cat](https://bongo.cat/)** · 396 points · 75 comments · [bongo.cat](https://bongo.cat/) — 키보드 키로 드럼을 치면 고양이가 따라 치는 웹 봉고 장난감, 이번엔 야옹 소리와 심벌이 붙었다; 2020년부터 있었고 그때도 1,900 points를 받았다. 카탈루냐어 버전이 있는 건 .cat TLD 등록자들이 그래야 하기 때문이다. 댓글러들은 타격 위치에 따른 음 변화와 메트로놈을 원한다.
- **[Gitlab.com, 이제 post-quantum SSH 키 지원](https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/)** · 281 points · 40 comments · [about.gitlab.com](https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/) — OpenSSH 10.6에서는 Git-over-SSH 연결의 세 가지 키 교환이 모두 하이브리드 post-quantum이 될 수 있다: 키 교환에 `mlkem768x25519-sha256`, 호스트와 사용자 키 양쪽에 `ssh-mldsa44-ed25519`, 각각 고전 알고리즘과 짝지어진다. 2026년 12월 NSA가 기관들에게 SSH를 목록화하고 RSA/ECDSA/Ed25519에서 벗어나라고 한 뒤에 나온 소식이다.
- **[Luigi Mangione, 징역 35년 선고](https://www.reuters.com/legal/government/mangione-due-sentencing-health-insurance-ceo-killing-case-2026-12-18/)** · 277 points · 660 comments · [reuters.com](https://www.reuters.com/legal/government/mangione-due-sentencing-health-insurance-ceo-killing-case-2026-12-18/) — Reuters 페이지가 열리지 않았다; 스레드의 질문은 그가 어떤 혐의를 인정했는지, 왜 배심원이 없었는지, 그리고 보험 정책이 실제로 바뀐 게 있는지다. 한 댓글러는 이 사건 때문에 United가 일부 청구 거절을 중단했다고 주장하는데, 그건 댓글의 주장일 뿐 헤드라인에는 없다.
- **[UWS 여성, 1975년 수프에서 구한 거북 2마리와 아직 함께 산다](https://www.westsiderag.com/2026/12/07/uws-woman-saved-2-turtles-from-becoming-soup-at-citarella-in-1975-51-years-later-they-still-live-with-her)** · 270 points · 144 comments · [westsiderag.com](https://www.westsiderag.com/2026/12/07/uws-woman-saved-2-turtles-from-becoming-soup-at-citarella-in-1975-51-years-later-they-still-live-with-her) — Peggy는 1975년 West 75th and Broadway의 Citarella에 들어가 수프 냄비로 향하던 거북들을 보고 두 마리를 집으로 데려왔다; Topaz와 Zinger는 51년이 지난 지금도 그녀와 함께 산다.
- **[YouTube에 따르면 자기 미디어 셀프호스팅은 유해한 것으로 간주된다 (2025)](https://www.jeffgeerling.com/blog/2025/self-hosting-your-own-media-considered-harmful-updated/)** · 234 points · 67 comments · [jeffgeerling.com](https://www.jeffgeerling.com/blog/2025/self-hosting-your-own-media-considered-harmful-updated/) — 2025년 글이 다시 떠올랐다: Jeff Geerling이 Raspberry Pi 5에서의 LibreELEC 4K 재생 영상으로 받은 두 번째 YouTube 커뮤니티 가이드라인 스트라이크, "위험하거나 유해한 콘텐츠"로 삭제됐다. 그는 자신의 NAS에 있는 모든 것이 합법적으로 구입한 실물 미디어라고 말한다.
- **[새 LiteRT 가속기로 데스크톱에서 Gemma 4 더 빠르게 돌리기](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/)** · 228 points · 48 comments · [developers.googleblog.com](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/) — 실리콘 파트너들과 만든 LiteRT용 새 GPU·NPU 백엔드, Gemma 4가 최대 1.6배 빠르고 에너지는 훨씬 적게 쓴다고 주장한다; Apple Neural Engine 예시는 E2B가 16k 토큰을 1.5배 빠르게 요약하면서 에너지를 13.2배 덜 쓴다. 댓글러들은 차트의 "1.30x faster"가 130%가 아니라 30%라고 지적하고, 다음 Gemma는 언제 나오는지 묻는다.
- **[기계어 수준에서 Signal 보안 형식 검증하기](https://arxiv.org/abs/2612.26424)** · 209 points · 65 comments · [arxiv.org](https://arxiv.org/abs/2612.26424) — Google DeepMind의 AlphaProof Code, 사람이 Lean 명세를 쓰고 에이전트가 기계 검증 증명을 쓰는 방식이다: libsignal의 컴파일된 기계어를 검증하는 Lean 약 400만(4.0 million) 줄, 그 위에 사람이 검토한 Signal 전용 명세 약 15,000줄과 Arm 시맨틱스의 15,000줄 형식화가 받친다. 저자들은 널리 배포된 암호 구현의 손대지 않은 컴파일 코드에 대한 첫 보안 증명이라고 부른다.
- **[Mathocalypse Tracker](https://defensesindepth.bio/mathocalypse-tracker/)** · 208 points · 162 comments · [defensesindepth.bio](https://defensesindepth.bio/mathocalypse-tracker/) — 2026년 1월 기준 가장 많이 연구된 열린 수학 문제 100개, 그리고 그 뒤로 각각에 그럴듯한 해결 주장이 나왔는지를 보여주는 갱신형 트래커로, zbMATH 논문 수에 최신성을 가중한 순위다. 댓글러들은 10일 전 36 points짜리 선행 글을 잇는 것이라고 지적하고, 진짜 시험은 놀라움을 주는 일이라고 말한다; 한 명은 1년 안에 보드가 다 찬다고 예측한다.
- **[사라진 IBM 슬라이드](https://mylesmarino.com/posts/ibm)** · 203 points · 23 comments · [mylesmarino.com](https://mylesmarino.com/posts/ibm) — 1979년 IBM 교육 슬라이드 "A computer can never be held accountable, therefore a computer must never make a management decision"의 복원: 바인더를 새로 찍은 사진들로 앞선 "computer mandate" 표가 드러난다 — 권한은 사회적 환경에서, 책임은 프로그래머에게, 책무성은 전혀 없음 — 그리고 "a mandate without accountability is an [ELEGANT] form of suicide"에서 빠져 있던 단어가 확인된다.

## 여전히 페이지에 남은 글들

200개가 넘는 글 중 115개가 이미 아카이브에 있었다. 23개는 20점 이상 움직였고, 점수가 내려간 글은 하나도 없다. 중복되는 글은 모두 아래에 있으며, 변동폭 순으로 정렬했다:

| 글 | 이전 | 12월 19일 |
| --- | --- | --- |
| [Anthropic의 Rattle 언어](https://github.com/anthropics/rattle) | 422 (12-18) | 789 (+367) |
| [Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) | 453 (12-18) | 802 (+349) |
| [Anna's Archive 만세](https://murugappan.com/long-live-annas-archive/) | 1,032 (12-18) | 1,271 (+239) |
| [완전 양방향 영상이 담긴 GPT‑Live‑1.2](https://openai.com/index/introducing-gpt-live-1-2/) | 324 (12-18) | 468 (+144) |
| [거짓말, 빌어먹을 거짓말, 그리고 AI 벤치마크](https://hamel.dev/blog/posts/benchmarks/) | 415 (12-18) | 542 (+127) |
| [Internet Friends](https://xkcd.com/3338/) | 3,212 (12-18) | 3,324 (+112) |
| [NoModem – 5달러짜리 ESP32-S3에서 LTE: 모뎀 칩도, SIM 카드도 없다](https://github.com/jonathanmuller/NoModem) | 622 (12-18) | 712 (+90) |
| [Ask HN: HN에 자체 /meet 페이지가 있어야 할까?](https://news.ycombinator.com/item?id=50950472) | 277 (12-18) | 367 (+90) |
| [당신이 사는 도시의 Hacker News 커뮤니티](https://meet.hn) | 792 (12-18) | 860 (+68) |
| [선전에서 해본 첫 하드웨어 프로젝트](https://livingmechanisms.com/blog/piaf-in-shenzhen/) | 301 (12-18) | 360 (+59) |
| [Own Your Phone](https://www.ownyourphone.org/) | 1,941 (12-18) | 1,999 (+58) |
| [독일, ISP의 IP 주소 보관을 승인하다](https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328) | 426 (12-18) | 480 (+54) |
| [이제 모든 게 망가졌다](https://enshittification.peng.ly/) | 784 (12-18) | 826 (+42) |
| [Mistral 5 Nano와 Flash](https://mistral.ai/news/mistral-5/) | 1,634 (12-18) | 1,674 (+40) |
| [Anna's Archive의 끝](https://annas-archive.gl/) | 3,967 (12-18) | 4,001 (+34) |
| [Contabo가 털렸다. 얼마나 심각할까? 그들도 알고 싶어 한다](https://chalmovsky.com/posts/contabo) | 292 (12-18) | 326 (+34) |
| [OpenAI Skydive의 약 30MB Go 오픈소스 대안](https://github.com/web-casa/divemakeup) | 262 (12-18) | 293 (+31) |
| [Magnolia, 유럽에서 운영하는 무료 포스트-양자 CA](https://blog.magnolia-ca.eu/hello/) | 518 (12-18) | 546 (+28) |
| [Bill C-22 통과는 세대를 걸친 실수다](https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake) | 1,614 (12-18) | 1,641 (+27) |
| [Epstein 파일 파쇄 복원하기](https://thijs.net/posts/epstein-files-unshredded) | 912 (12-18) | 939 (+27) |
| [Electron이여 안녕: Rune에서 네이티브 데스크톱과 웹](https://opencode.ai/changelog/v2.6.0) | 1,010 (12-18) | 1,032 (+22) |
| [Google Search, 이제 30개 결과 후 로그인 강제](https://www.seroundtable.com/google-search-login-30-results-42783.html) | 554 (12-18) | 575 (+21) |
| [외부 계정용 Gmail "Send as"는 유지된다](https://support.google.com/mail/answer/17101213?hl=en) | 484 (12-18) | 505 (+21) |
| [Anna's Archive 셧다운에 담긴 아이러니](https://carette.xyz/posts/money_vs_justice/) | 281 (12-18) | 300 (+19) |
| [Tell HN: 캐나다가 프라이버시를 파괴하는 Bill C-22를 통과시켰고, 기업들이 떠난다](https://news.ycombinator.com/item?id=50927980) | 2,484 (12-18) | 2,499 (+15) |
| [나는 당신의 Claude 출력물이 필요 없다](https://news.ycombinator.com/item?id=50927814) | 1,882 (12-18) | 1,897 (+15) |
| [Ask HN: Google이 우리 회사 결제 메일을 느닷없이 차단했다](https://news.ycombinator.com/item?id=50936177) | 755 (12-18) | 770 (+15) |
| [xkcd "Internet Friends"를 보고 든 생각](https://www.standingpad.org/posts/2026/12/reflections-on-xkcd-s-internet-friends/) | 562 (12-18) | 577 (+15) |
| [Keycloak 인증 우회/계정 탈취 취약점](https://nvd.nist.gov/vuln/detail/cve-2026-127227) | 461 (12-18) | 473 (+12) |
| [Pangram, 바운티 수령](https://www.pangram.com/blog/false-positive-bounty-update-2026) | 309 (12-18) | 320 (+11) |
| [Burnham의 10년 계획에서 영국 상원(House of Lords) 폐지](https://www.bbc.co.uk/news/live/c6n4e8gd77yrt) | 448 (12-18) | 458 (+10) |
| [NES용 BX3D 엔진](https://www.bxfoundry.com/bx3d/) | 221 (12-18) | 231 (+10) |
| [Claude의 추측들](https://www.anthropic.com/conjectures) | 662 (12-18) | 671 (+9) |
| [1Password 자동완성이 이름, 이메일, 카드 번호 일부를 유출했다](https://www.terra.security/blog/1leak-1password-autofill-leak) | 564 (12-18) | 572 (+8) |
| [Google이 Gemini 약관 위반 혐의로 우리 GCP 프로젝트 전체를 정지시켰다](https://canarics.com/blog/google-suspended-our-gcp-project) | 451 (12-18) | 459 (+8) |
| [USB LiDAR](https://github.com/RemiFM/USB-LiDAR-VL53L9) | 233 (12-18) | 241 (+8) |
| [Redis, 침해 확인: 고객 데이터베이스 26개의 백업 8.4MB 유출](https://redis.io/blog/security-incident-redis-development-systems-122026/) | 426 (12-18) | 433 (+7) |
| [난시를 위해 코딩 폰트를 진화시키기](https://healeycodes.com/evolving-a-coding-font-for-astigmatism) | 281 (12-18) | 288 (+7) |
| [Go 1.28 릴리스 후보 공개](https://go.dev/doc/go1.28) | 218 (12-18) | 225 (+7) |
| [연구자, Apple의 무응답에 iOS 제로데이 공개](https://github.com/lostfnm/hotd0g) | 2,518 (12-18) | 2,524 (+6) |
| [Tell HN: Opus5.5 세이프가드가 Huawei GPU와 로컬 모델을 물으면 작동한다](https://news.ycombinator.com/item?id=50933107) | 746 (12-18) | 752 (+6) |
| [iOS에서 내 System Data를 다 쓰는 건 뭐지?](https://sebastian.io/blog/tracking-ios-storage-system-data) | 308 (12-18) | 314 (+6) |
| [L[1/2] 시간의 타원곡선 이산로그](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) | 302 (12-18) | 308 (+6) |
| [Windscribe, 캐나다를 떠난다](https://windscribe.com/blog/windscribe-is-leaving-canada/) | 888 (12-18) | 893 (+5) |
| [Opensky – OpenAI Skydive의 오픈소스 대안](https://github.com/saadkamal/opensky) | 602 (12-18) | 607 (+5) |
| [Show HN: 80살에 AI로 지혜 놀이터를 만들었다](https://wisdomtable.ai/) | 501 (12-18) | 506 (+5) |
| [Alpöge와 Anthropic의 반과학적 행태를 규탄하라](https://proofsandprompts.com/2026/12/16/condemn-alpoge-and-anthropics-anti-scientific-behavior/) | 327 (12-18) | 332 (+5) |
| [CVE-2026-128988: PHP 레거시 문자셋 escape 우회 – 명령 주입](https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp) | 252 (12-18) | 257 (+5) |
| [Ask HN: 크리스마스에 사이버 공격이 폭증할까 봐 불안한 사람 있나?](https://news.ycombinator.com/item?id=50933620) | 215 (12-18) | 220 (+5) |
| [브라우저에서 실시간으로 렌더링하는 WebGL 2 볼류메트릭 클라우드](https://cloud-lab-lovis.vercel.app) | 488 (12-18) | 492 (+4) |
| [Ask HN: 동료들이 바이브코딩한 도구를 쓰시나요?](https://news.ycombinator.com/item?id=50908326) | 428 (12-18) | 432 (+4) |
| [의회에 오픈소스와 오픈웨이트 A.I. 보호를 촉구한다](https://openintelligence.foundation/protect-open-models/) | 1,236 (12-18) | 1,239 (+3) |
| [openpilot 1.0](https://blog.comma.ai/openpilot1.0/) | 1,128 (12-18) | 1,131 (+3) |
| [Ask HN: 머리가 나빠지는 걸 어떻게 멈추나](https://news.ycombinator.com/item?id=50906074) | 678 (12-18) | 681 (+3) |
| [히브리어 위키백과의 팔레스타인인 지우기](https://www.tandfonline.com/doi/full/10.1080/14623528.2026.2774869) | 448 (12-18) | 451 (+3) |
| [Spotify, 다른 누군가가 아티스트에게 돈 안 주고 음악을 유통한다는 걸 알고 충격](https://bloatberg.com/2026/12/17/spotify-shocked-to-learn-someone-else-distributing-music-without-paying-artists) | 277 (12-18) | 280 (+3) |
| [FreeBSD 15.2](https://www.freebsd.org/releases/15.2R/relnotes/) | 273 (12-18) | 276 (+3) |
| [재능 없는 사람을 위한 픽셀 아트](https://www.jonashietala.se/blog/2026/12/14/pixel_art_for_an_incompetent_artist/) | 271 (12-18) | 274 (+3) |
| [AI가 효과적 문제 해결에 관한 수십 년 연구를 무너뜨린다](https://www.fast.ai/posts/2026-12-09-problem-finding/) | 627 (12-18) | 629 (+2) |
| [FTC 합의로 Google, 10억 달러 지급하고 학교는 AI 모드에서 빠질 수 있다](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/) | 624 (12-18) | 626 (+2) |
| [Allstate는 AI 도구에게 거의 끊임없이 공격받았다](https://www.allstate.com/serviceupdate) | 554 (12-18) | 556 (+2) |
| [AI 공격 도구가 기술 부채에 마진콜을 넣는다](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/) | 522 (12-18) | 524 (+2) |
| [Skydive](https://openai.com/index/meet-skydive/) | 1,699 (12-18) | 1,700 (+1) |
| [Rtings, 테스트 중 부정행위에 쓰인 자기네 이름이 담긴 TV 펌웨어 발견 [영상]](https://www.youtube.com/watch?v=1Lka-hNXP74) | 1,027 (12-18) | 1,028 (+1) |
| [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) | 741 (12-18) | 742 (+1) |
| [Ask HN: AI 불안은 어떻게 다루시나요?](https://news.ycombinator.com/item?id=50890747) | 687 (12-18) | 688 (+1) |
| [v4.20부터 모든 커널에서 가능한 Linux 권한 상승](https://seclists.org/oss-sec/2026/q4/1214) | 665 (12-18) | 666 (+1) |
| ["허용 안 함"을 눌러도 iOS에서 앱의 카메라 접근이 막히지 않았다](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) | 573 (12-18) | 574 (+1) |
| [의회에 말하라: 오픈 모델에 ID 검사 반대](https://osaidefense.org/campaigns/stop-the-trace-act/) | 564 (12-18) | 565 (+1) |
| [집이 없다](https://ethanmarcotte.com/wrote/no-home/) | 553 (12-18) | 554 (+1) |
| [Micron과 Apple, 미국산 메모리로 파트너십 확대](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) | 521 (12-18) | 522 (+1) |
| [Oxide의 기술 리뷰](https://rfd.shared.oxide.computer/rfd/0801) | 515 (12-18) | 516 (+1) |
| [해킹을 당하고 나서 로컬 보안을 더 신경 쓰게 됐다](https://mrlokans.work/posts/towards-a-more-secure-local-environment/) | 433 (12-18) | 434 (+1) |
| [Lutnick, 작년 미-한 정상회담 전에 Samsung 지분 15%를 요구했다](https://www.ft.com/content/7113f4f7-7e41-493f-be6a-20a53878bc6b) | 430 (12-18) | 431 (+1) |
| [GTA Online 로딩 시간을 70% 줄였다 (2021)](https://nee.lv/2021/02/28/How-I-cut-GTA-Online-loading-times-by-70/) | 417 (12-18) | 418 (+1) |
| [AI는 값쌌다, 우리가 없이는 일할 수 없게 되기 전까지는](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/) | 409 (12-18) | 410 (+1) |
| [AI가 인문학과 사회과학 논문에 눈을 돌릴 때까지 기다려보라](https://twitter.com/paulg/status/2132515722815316160) | 338 (12-18) | 339 (+1) |
| [Ubiquiti, UniFi Remote와 하드웨어 KVM 출시](https://blog.ui.com/article/introducing-unifi-remote) | 306 (12-18) | 307 (+1) |
| [ZRuby: Zig로 구현한 Ruby](https://github.com/tenderlove/zruby) | 302 (12-18) | 303 (+1) |
| [PgBouncer 1.26.2, 비밀번호 'MD5'로 로그인하는 취약점 포함 CVE 10건 수정](https://www.pgbouncer.org/changelog.html#pgbouncer-126x) | 294 (12-18) | 295 (+1) |
| [Muse Ember 1.1](https://dev.meta.ai/models/muse-ember) | 226 (12-18) | 227 (+1) |
| [스페인 법원, Proton에 LaLiga 요청 이행과 사이트 차단 명령](https://twitter.com/ProtonVPN/status/2132843995231666445) | 223 (12-18) | 224 (+1) |
| [월 $799 온수기가 RTX 4090 두 장으로 샤워 온수를 데우고 AI를 돌린다](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html) | 221 (12-18) | 222 (+1) |
| [TikTok, '중독적 설계'로 유럽에서 기록적인 20억 달러 벌금](https://www.nytimes.com/2026/12/17/business/tiktok-europe-fine-addictive-design.html) | 215 (12-18) | 216 (+1) |
| [기술 업계는 소프트웨어 공학 50년의 지혜를 버리고 있다](https://slissner.com/posts/has-the-tech-industry-just-gone-mad/) | 213 (12-18) | 214 (+1) |
| [Show HN: AMDA – ROCm 없이 AMD GPU에서 CUDA 바이너리 실행 (10MB, 순수 Rust)](https://github.com/cleett/amda) | 202 (12-18) | 203 (+1) |
| [Arm으로부터 이 사이트를 계속 운영해도 된다는 허가를 받았다](https://arm.jonpalmisc.com/?date=20261214) | 953 (12-18) | 953 (+0) |
| [GPT-6.3 Astra는 영상 생성과 3D 모델링에서 괴물이다](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) | 950 (12-18) | 950 (+0) |
| [교실에서 휴대전화를 다루는 방법을 알아냈다](https://jaywamsted.substack.com/p/i-dont-want-to-brag-but-i-solved) | 674 (12-18) | 674 (+0) |
| [Gemini Agent](https://gemini.google/overview/agent/) | 635 (12-18) | 635 (+0) |
| [Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) | 616 (12-18) | 616 (+0) |
| [루프 엔지니어링의 원칙](https://jonathannen.com/principles-of-loop-engineering/) | 588 (12-18) | 588 (+0) |
| [LLM 시대의 Go 기여](https://go.dev/blog/llm-era) | 533 (12-18) | 533 (+0) |
| [MacBook은 입력을 느낀다: 내장 모션 센서로 키 입력을 읽는다](https://github.com/ds-kimi/keytremor) | 473 (12-18) | 473 (+0) |
| [프라이버시 및 보안 고지: Health100 개인건강기록 프라이버시 정책](https://www.health100.com/phr_privacy_policy) | 410 (12-18) | 410 (+0) |
| [예정된 PHP 긴급 보안 릴리스](https://www.php.net/archive/2026.php) | 374 (12-18) | 374 (+0) |
| [Gemini Live 1과 Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) | 362 (12-18) | 362 (+0) |
| [북한이 2026년 전 세계 암호화폐 탈취의 83% 차지, 보고서](https://www.upi.com/Top_News/World-News/2026/12/16/North-Korea-crypto-theft-2026-83-percent-hacking-Binance/8841797409775/) | 341 (12-18) | 341 (+0) |
| [Microsoft 365 서비스 저하](https://status.cloud.microsoft/#2026-12-14) | 322 (12-18) | 322 (+0) |
| [프랑스 재무부 정보시스템 무단 접근](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/) | 311 (12-18) | 311 (+0) |
| [미국 보안업체 Kryptos Logic, Predator 스파이웨어에 쓰인 코드 제공](https://www.lighthousereports.com/investigation/hidden-exploits/) | 302 (12-18) | 302 (+0) |
| [Ask HN: Hacker News 느려지고 있나?](https://news.ycombinator.com/item?id=50910683) | 287 (12-18) | 287 (+0) |
| [NIH 원장, "Havana syndrome" 연구는 조작됐고 비윤리적이라고 말하다](https://arstechnica.com/health/2026/12/nih-director-says-havana-syndrome-research-was-manipulated-unethical/) | 268 (12-18) | 268 (+0) |
| [iOS와 Android 시뮬레이션하기](https://peachsim.com/why) | 260 (12-18) | 260 (+0) |
| [GPUI Kit 1.0](https://github.com/longbridge/gpui-kit/releases/tag/v1.0.0) | 254 (12-18) | 254 (+0) |
| [Anthropic과 OpenAI SDK가 내 Go 바이너리 크기를 75MB 불렸다](https://jo3-l.dev/posts/chonky-sdk/) | 251 (12-18) | 251 (+0) |
| [Unix 동적 링커를 C 라이브러리에서 분리하기](https://arxiv.org/abs/2612.23815) | 245 (12-18) | 245 (+0) |
| [새 DeepSeek Flash, 자사 코딩 벤치마크에서 Sonnet 5.5와 GPT-6 Astra를 이겼다](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark) | 238 (12-18) | 238 (+0) |
| [알고리즘 임금 실험이 간호를 불안정하게 만든다](https://ainowinstitute.org/publications/research/same-gig-different-pay) | 233 (12-18) | 233 (+0) |
| [Show HN: Grad – 개발자를 위한 오픈소스 포스트트레이닝 스택](https://github.com/gradiated/grad) | 231 (12-18) | 231 (+0) |
| [병원 폐쇄는 환자를 더 나은 병원으로 옮겨 사망률을 낮춘다](https://www.aeaweb.org/articles?id=10.1257/aer.20231366) | 221 (12-18) | 221 (+0) |
| [소중한 것을 죽여라: 네트워크 엣지는 없어져야 한다](https://taggart-tech.com/edge/) | 218 (12-18) | 218 (+0) |
| [Xorg-Server 26.1.0](https://lists.x.org/archives/xorg-announce/2026-December/003775.html) | 206 (12-18) | 206 (+0) |
| [LLM으로 훨씬 빠른 무손실 압축](https://blog.voyageai.com/2026/12/15/way-faster-lossless-compression-with-llms/) | 203 (12-18) | 203 (+0) |
| [Bill C-22는 오타와 자신의 위협 평가가 경고하는 데이터 표적을 만든다](https://www.michaelgeist.ca/2026/12/lawful-access-vs-cyber-security-how-bill-c-22-creates-the-data-target-the-governments-own-threat-assessment-warns-about/) | 200 (12-18) | 200 (+0) |

## 스루라인

이날의 중심 글은 Anthropic의 세이프가드 글이었고, 프런트 페이지는 하루 종일 그 글에 답장을 쓰느라 바빴다. 그 트윗은 내부 모델 예외 조항에 관해 다들 말하지 않으려는 부분을 말해버린다; MITNC는 한 회사를 이름으로 지목해 금지하는 라이선스를 쓴다; 박사후 연구자는 Opus가 혈구 세포 데이터를 보게 만들지 못한다; Ask HN은 개인이 대신 유용하게 할 수 있는 일이 무엇인지 묻는다; NPR은 릴리스 일주일 전에 보안 기준이 완화되는 것을 기록한다; 그리고 Rattle 파서 — 명세에 버그가 세 개 있는 형식 검증된 파서 — 는 같은 날 "명세는 우리가 그렇게 말했으라고 말한다"에 대한 우연한 은유다. 거절이 진짜인지를 두고는 아무도 논쟁하지 않는다. 논쟁은 최고의 모델을 가진 연구소가 누가 그 모델로 연구할 수 있는지를 정할 수 있느냐로 옮겨갔고, 스레드에서 흔히 나오는 답은 거절은 가격과 달리 협상하지 않는다는 것이다.

두 번째 스레드는 AI가 오픈소스의 경제학에 무슨 일을 하는가다. JPEG 메인테이너는 버그 리포트가 열 배로 늘었고, 대부분을 현학적이라고 평하며, 올해 300시간을 무급으로 쓴 끝에 라이브러리를 2028년까지 동결했다. 한 데이터베이스 회사는 같은 추세를 읽고 반대 방향으로 간다 — LLM이 버그를 찾아내기 때문에 소스를 닫는다. Redis는 약점이 API 키가 아니라 두 엔지니어의 GitHub 계정과 CI 러너에 살고 있던 서명 키였다는 걸 알게 된다. HMRC는 6년 된 WebLogic CVE를 수용 가능하다고 판단해 그대로 두었고, 850만 명은 정부기관이 아니라 견책을 통해 그 사실을 알게 된다. 개방과 은폐는 이제 줄당 비용이 거의 같다 — 차이는 그 비용을 누가 내느냐다.

그리고 웹사이트를 잃는 것에 대한 응답은 스웜이다. Anna's Archive의 프런트 페이지는 사라졌고, 커뮤니티의 답은 시더 수로 토렌트에 점수를 매기는 트리아지 보드와 가장 위험에 처한 파일들을 남는 디스크에 맞춰 배치하는 시드 생성기다. Swarmholler는 카탈로그를 네트워크를 뽑은 채로 검색할 수 있는 1.7 GiB SQLite 파일로 바꾸고, 639MB짜리 zip에서 논문 한 편을 뽑아낸다. 둘 다 작고, 둘 다 이번 주에 만들어졌으며, 둘 다 도메인이 애초에 아카이브가 아니었다고 가정한다.
