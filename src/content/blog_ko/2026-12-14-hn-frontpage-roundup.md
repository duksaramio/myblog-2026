---
title: "해커 뉴스 프런트 페이지 라운드업 — 2026년 12월 14일"
pubDate: 2026-12-14
description: "세 업체가 같은 날 컴퓨터 사용 에이전트를 내놓고, GitHub Sponsors는 개발자 돈을 붙잡고 있다가 걸렸으며, Azure 스토리지 에이전트 버그로 항공편이 열한 시간 막히고, HashiCorp의 컨트롤 플레인은 엿새째에 들어선다."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "ko"
---

랭크된 500개 id 중 166개가 13:00 PST 기준으로 200점을 넘었다. 어제보다 일곱 개 적다. 137개는 이미 이 아카이브 어딘가에 있다. 남은 29개 중 하나는 12월 11일에 다룬 HDCP 얘기의 후속 정리글이라, 새 글은 28개 — 지난주 중반 이후 가장 빽빽한 하루다.

두 가지가 동시에 벌어졌다. 프런티어 모델을 가진 업체는 모두 당신의 컴퓨터를 조종하는 에이전트를 내놨다: OpenAI의 Skydive, Google의 Gemini 에이전트, 컴퓨터 사용 모드를 얹은 DeepSeek 플래시 모델. 그리고 신뢰성 장부도 같은 24시간 안에 청구서가 날아왔다: Azure 자체 호스트 에이전트는 스토리지 플릿의 메모리를 열한 시간 동안 망가뜨렸고, Google의 Antigravity 에이전트는 오후 사이에 디스크에 287 GB짜리 로그 파일을 다시 썼으며, HashiCorp의 Terraform 컨트롤 플레인은 고객이 직접 넘겨야 하는 스위치를 달고 돌아올 준비를 하고 있다.

## 딥시크 V4.1 플래시 1214 — 1,598 points

**1,598 points** · 701 comments · [api-docs.deepseek.com](https://api-docs.deepseek.com/zh-cn/updates/) · [HN discussion](https://news.ycombinator.com/item?id=50889013)

DeepSeek 라인에서 가장 싼 모델의 포인트 릴리스다. 가격은 그대로, 모델 이름도 그대로(`deepseek-flash`), 벤치마크 표는 이제 가격 칸보다 덜 중요해지기 시작했다. 릴리스 노트 첫 줄이 기억할 부분이다: V4.1 Flash는 "NVIDIA와 Ascend 950DT GPU에서 공동 학습됐다" — NVIDIA 하드웨어와 화웨이의 Ascend가 체인지로그 한 문장에 같이 나온다. 이 모델은 여러 하네스 — DeepSeek Harness, Codex, Claude Code, OpenCode — 에서 컴퓨터 사용을 지원하고, 병렬 툴 호출이 비슷한 출력 길이에서 작업 전체 시간을 줄여준다고 주장한다.

자체 보고 수치: Terminal Bench 4.1 61.1, Terminal Bench Science 46.5, SWE-sweep 13.1, 오프라인 서브셋 기준 OSWorld V2.1 83.3, 비공개 칭화대 65문항 세트 기준 THU-ResearchMath 65.7. 어느 것도 10월 릴리스와 직접 비교할 수 없다. 10월은 Terminal-Bench 4.1이 아니라 4.0으로 채점됐고, 비공개 수학 테스트 세트는 검증할 수 있는 측정값이 아니라 주장이다. 어느 댓글러의 비교 표가 공정한 해석이다: Kimi K3.1 Pro 68.2, GPT-6.3 Astra 66.7, Claude Opus 5.5 65.8, Terminal-Bench 4.1에서 DeepSeek 61.1. 선두는 아니다. 가격에서는 큰 차이로 선두다.

주장이 검증되는 곳은 스레드고, 매 릴리스마다 같은 얘기다: 한 개발자는 코드 분석 작업에서 Astra 6.3과 DeepSeek 1214의 품질이 비슷하며 DeepSeek이 대략 두 배 빠르고 32배 싸다고 보고한다. 지출은 줄고 토큰 수는 오르는 OpenRouter 사용 그래프. 약리 화학자는 두 모델로 특허 구조 추출과 화합물 설계를 돌려보고, 수치에서는 Neon이 낫지만 둘 다 쓸 만하다고 본다. 그리고 읽어볼 만한 불평: 벤치마크는 비용과 속도를 무시한 채 품질 기준만 계속 올리는데, "충분히 좋음"이 실제로 이기는 축은 바로 그쪽이다. 두 사람은 영어 체인지로그가 있는데도 제출 링크가 중국어 페이지를 가리킨다고 짚는다.

## GitHub Sponsors는 여전히 오픈소스 개발자들에게 수천 달러를 안 주고 있다 — 1,545 points

**1,545 points** · 236 comments · [tadhglewis.dev](https://tadhglewis.dev/github-sponsors-not-paid/) · [HN discussion](https://news.ycombinator.com/item?id=50888574)

Tadhg Lewis는 2025년 7월 Tailscale에서 A$750 스폰서십을 받았고 131일을 기다렸다. GitHub 약관은 60일이라고 못 박고 있다. 그가 마침내 지원 답변을 받았을 때 돌아온 말은, 프로필이 아무 통지도 없이 검토 대기 상태로 수동 지급에 묶여 있었고 앞으로는 자동으로 지급될 거라는 것이었다. 그는 이어서 공개된 불만들을 뒤져 13명에 걸쳐 A$5,553이 미지급이거나 늦게 지급된 것을 세었다. 그리고 지난주 A$1,000당 A$1,000 수수료 얘기가 올라간 뒤 COO와 GitHub 직원 두 명에게 연락했지만 무시당했다고 말한다: "케어하려면 내가 해커 뉴스 글을 써야 하나요?"

GitHub의 답은 스레드에 GitHub 팀의 Cassidy가 달았다: 지급은 수동 검토를 거치고, 그 검토의 밀린 일감이 일부 지급을 늦췄으며, 지난주 일회성 스폰서십 버그와는 무관하고, 티켓을 한 번도 열지 않은 메인테이너들 것까지 포함해 대기 중인 검토를 처리하고 있다고. 이건 밀린 일감을 인정하고 수수료 버그와의 연관은 부정하는 것이다. 둘 다 사실일 수 있다 — 수수료 버그는 좋은 스크린샷을 만들어낸 반올림 오차였고, 이건 대기열이다.

이 서류가 들어갈 철은 "책임은 확성기가 있어야 진다"지만, 구체적인 요점은 더 작고 더 유용하다: 상태 플래그 하나와 지원 대기열이 2025년부터 사람들의 스폰서십 돈을 붙잡고 있었고, 해결 속도는 불만이 얼마나 공개적인지와 완벽하게 비례한다. 한 댓글러는 Sponsors에 US$1,000 정도가 "90일 대기, ETA 없음" 상태로 묶여 있다고 한다. 다른 사람은 돈이 도착할 거라고 더는 믿지 않아 스폰서십을 전부 취소했다고 한다. 작성자의 Stripe Connect 주장이 가장 약한 부분이다 — Stripe 자체 보류 기간 표는 대부분 국가에 90일, 미국에 2년을 허용하니, 이건 Stripe와의 약관 위반이 아니라 GitHub의 60일 약속에 대한 위반이다.

## Vulkan 1.4를 얹은 M4 Mac용 Gravity Linux — 646 points

**646 points** · 338 comments · [gravitylinux.org](https://gravitylinux.org/blog/m4-release/) · [HN discussion](https://news.ycombinator.com/item?id=50880229)

Gravity Linux는 모든 M4 계열 Mac과 MacBook Neo용 알파를 내놨다: KDE, GNOME 또는 Sway, GUI 설치 프로그램, USB-C로 연결하는 외부 모니터, 신음향 스택 개편, 그리고 GPU 드라이버에 Vulkan 1.4와 D3D12. 데모 수치는 구체적이다. M4 Mac mini에서 Elden Ring이 1080p에 40–45 fps로 돌고, 8 GB MacBook Neo에서 Skyrim이 돌며, 글은 M5 리버스 엔지니어링이 끝나 알파가 곧 나온다고 말한다. 설치는 macOS에서 `curl -fsSL https://install.gravitylinux.org | sh`.

정직함은 평균 이상이고 경고 문구는 뼈대를 지탱한다. 핵심 팀이 테스트한 기기는 네 대다. 두 대는 커뮤니티 테스트가 있다. 나머지 전부 — 모든 iMac, 모든 14인치 MacBook Pro — 는 데이터에서 외삽한 지원이라 개발자 모드 토글 뒤에 잠겨 있다. 지문 판독기는 작동하지 않고, HDR은 불안정하며, Thunderbolt 4 터널링은 기본 M4에서만 되고, 전력 소모는 macOS보다 조금 높다.

스레드의 기술적 이견이 흥미로운 부분이다. 두 오디오 스택을 다 읽은 한 댓글러는 Gravity의 인라인 DSP 모니터가 Asahi의 대역외 `speakersafetyd`보다 설계가 낫다고 주장한다. 프로세서가 샘플 전달을 멈추면 출력 자체가 없기 때문이다. 다른 이들은 이 규모의 프로젝트에 당연한 질문을 던진다: 얼마나 업스트림되는지, 그리고 LLM이 한 번도 본 적 없는 버그를 드라이버가 만나면 어떻게 되는지. 이 드라이버들이 Asahi의 업스트림 패치 위에 만들어졌다는 답이 공정한 변호다. 합리적인 입장은, 에이전트가 써낸 GPU 드라이버를 테스트된 기기 네 대를 기준으로 돌리는 OS는 일상용이 아니라 취미의 영역이라는 것이다 — 그리고 게임이 실제로 돌긴 한다는 것, 그건 회의론자들이 예상한 것보다 낫다.

## 나는 Canonical을 떠나며 나미비아에서 오픈소스 소프트웨어를 지원할 계획이다 — 593 points

**593 points** · 155 comments · [vurt.org](https://vurt.org/articles/leaving-canonical/) · [HN discussion](https://news.ycombinator.com/item?id=50882876)

Daniele Procida — Diátaxis, 지금 업계 절반이 서로에게 인용하는 문서 프레임워크의 저자 — 가 엔지니어링 디렉터 겸 문서 책임자로 5년 반을 보낸 뒤 12월 31일 Canonical을 떠난다. 이 글은 사실 업무 얘기인 사직서다: 문서 팀은 650명 회사의 4명에서 1,650명 회사의 40명으로 커졌다. 회사 자체 성장률의 몇 배다. 그는 내부 문서 인력과 공개 기술 저자 직군은 그보다 더 빨리 늘었다고 말한다.

좋은 일화가 두 개 있다. 그는 Mark Shuttleworth와 두 번 면접했고, 회사 문서를 어떻게 고칠지에 대해 두 시간 내내 대부분 반대했고, 계속 반대했고, 그래도 채용됐다. 그리고 첫 제안에는 사명이 "업계 전체의 문서 표준을 세우는 것"이 될 거라는 문장이 들어 있었는데, 면접 과정에서 그 누구도 꺼내지 않았던 포부다. 그는 쓴웃음 없이, 자기 의견을 삼키기로 결심했다가 실패했다고 덧붙인다.

스레드는 대체로 따뜻하다. HN 사직 글에서는 드문 일이다. 그 안에서 잡아당길 만한 줄기가 두 개 있다: 변화를 안에서 지켜본 한 댓글러는 제품 그룹들 사이에서 팀의 평판이 실제로 달라졌다고 말한다. 다른 사람은 이게 내부 문서인지 공개 문서인지, LLM은 어디에 들어가는지 묻는데 시원한 답은 없다. "AI가 문서를 쓸 것이다"라는 한 해 동안, 기술 작가 인력을 열 배로 늘린 회사는 반대 방향의 데이터 포인트다.

## 젊은 시청자들이 AI가 만든 콘텐츠에 흥미를 잃고 있다 — 563 points

**563 points** · 773 comments · [kidscreen.com](https://kidscreen.com/2026/05/04/report-young-viewers-are-rapidly-losing-interest-in-ai-made-content/) · [HN discussion](https://news.ycombinator.com/item?id=50883914)

KiDScreen이 Luminate의 *Generative AI in Music, Film & TV* 조사(13세 이상 2,000명)를 보도했다: 2025년 5월에서 11월 사이 AI가 쓴 영화와 쇼에 편안함을 느끼는 Gen Alpha와 Gen Z의 순비율이 −6%에서 −13%로 떨어졌고, 음악에서 AI에 대한 편안함은 −6%에서 −16%로 떨어졌다. 물어본 모든 범주 — 디지털 복제, 대본, 음악, 디자인, 디에이징 효과 — 에서 편안함이 줄었다. 기사 자체의 보도일은 2026년 5월 4일이고, 조사 기간은 2025년 11월에 끝난다.

스레드가 이 글에 가장 먼저 하는 일이 그 날짜 격차이고, 그건 맞는 지적이다. 마지막 데이터 포인트가 열세 달 전인 연구가 현재의 정서로 프런트페이지에 올라왔고, 최상위 답글은 2025년 5월의 AI 영상이 얼마나 조악했는지 짚는다. 그렇다고 발견이 틀린 건 아니다. 헤드라인의 "급격히"가 살짝 과장이라는 뜻이다 — 다만 6개월 사이 음악에서 10포인트 하락, 영화와 TV에서 부정 비율이 두 배가 된 건 아무것도 아니고, 더 나은 생성기가 한 해 동안 나왔는데 다시 측정하지 않았다는 사실 자체가 발견이다.

댓글이 데이터보다 낫다. 여러 부모가 "AI 같다"는 말이 아이들 사이에서 적극적인 욕설로 쓰이고, 전용 혐오 표정까지 있다고 보고한다. 다른 이들은 설문보다 메커니즘을 더 날카롭게 설명한다: 정교함은 노력을, 전문 용어는 전문성을 알리는 신호였는데, 값싼 생성이 두 신호를 한꺼번에 망가뜨렸고, 그래서 거부는 이제 미학적 판단이 아니라 대리 시험이다. 한 댓글러는 더는 구별할 수 없어서 콘텐츠 소비 자체를 줄였다고 한다. 또 다른 사람은 진술 선호 설문은 믿을 수 없다는 유용한 반론을 내는데, 맞는 말이지만 이 규모의 방향 변화를 반박하지는 못한다.

## Skydive — 531 points

**531 points** · 476 comments · [openai.com](https://openai.com/index/meet-skydive/) · [HN discussion](https://news.ycombinator.com/item?id=50895017)

오늘 macOS ChatGPT 데스크톱 앱에 출시된 OpenAI의 새 컴퓨터 사용 인터페이스. 말하거나 타이핑하면 화면을 조작한다. 스크린샷을 반복해서 찍는 대신 데스크톱 전체의 실시간 영상 피드를 스트리밍하고, 음성은 오디오 토큰으로 받는다. 앱 위에 주석을 그릴 수도 있다. 내세우는 건 능력이 아니라 지연 시간이다. Default 등급에서 기존 computer use보다 17배, Fastest에서 26배 빠르고, 정확도는 GPT-6.1 Terra와 "비슷한" 수준이며, OSWorld 2.1 작업당 약 2분으로 이전 기능의 11분과 비교된다. 같은 벤치마크에서 사람의 중위 시간은 1.6시간이다.

가격은 발표문이 묻어두는 부분이다. Skydive는 기존 ChatGPT와 Codex 한도를 그대로 쓰고, 헬프센터 표에는 주당 전체 허용 시간이 나와 있다. Pro 100에서 5시간, Pro 200에서 10시간, Pro 500에서 Default 속도로 25시간, Pro 500에서 Fastest로 2.7시간, Business Premium에서 5시간이다. 월 200달러 구독자가 한도를 전부 여기에 쓰면 얻는 게 이거다. 에이전트가 자기 컴퓨터를 쓰는 다섯 시간.

OpenAI는 화면 프레임과 마이크 오디오는 저장하지 않는다고 한다. 다만 안전 점검이 걸리면 프롬프트 기록, 화면에 있던 것의 텍스트 요약, 동작 로그는 남을 수 있다. 메시지를 보내거나 파일을 삭제하기 전에 검토를 위해 멈추고, 언제든 마우스를 사용자에게 넘겨준다. 스레드는 대략 3분의 2가 "Her 같다"이고 3분의 1이 "마이크 앞에서 대충 생각하는 느낌"이다. 더 흥미로운 반론은 데모에 망설임이 전혀 없다는 점이다. 실제 컴퓨터 작업은 대부분 읽는 것이다. 그 비판은 타당하다. 반대 논거는 11분 대신 2분이라는 게 도구의 형태 자체가 다르다는 것이고, 주 5시간 계량기는 OpenAI도 이게 아직 키보드를 대체하지 못한다는 걸 안다는 뜻이다.

## Arm에서 이 사이트를 계속 운영하라는 허락을 받았다 — 463 points

**463 points** · 64 comments · [arm.jonpalmisc.com](https://arm.jonpalmisc.com/?date=20261214) · [HN discussion](https://news.ycombinator.com/item?id=50894458)

Jon Palmisc의 커뮤니티 Arm 명령어 세트 레퍼런스가 삭제 요청을 받았고, 사이트가 12월 4일에 문을 닫을 예정이라는 이야기는 지난달 이 프런트페이지에 1,177점으로 올라왔다. 오늘 페이지는 두 줄짜리 업데이트다. 대응 후 Arm의 담당자들에게 연락이 닿아 통화를 몇 번 했고, 계속 운영해도 된다는 허락을 받았다. 세부 사항은 Arm 내부에서 법무와 정리했다. 사이트에는 이제 Arm과 제휴하거나 보증받은 커뮤니티 자료가 아니라는 명시적 문구와 표준 저작권 표시가 붙어 있다.

스레드는 긍정적이고 대체로 그럴 만하다. 더 날카로운 지적은 댓글에 있다. 삭제를 요구할 법은 없었다는 것, 즉 허락할 법도 없었다는 것. 그리고 해결책은 면책 문구와 대화 한 번이었다. 한 댓글러는 현재 페이지를 8월 Wayback 스냅샷과 비교해 바뀐 게 저작권 표시 한 줄과 명시적 커뮤니티 자료 면책 문구뿐이라고 지적한다. 또 다른 사람은 2023년 Arm이 취미 개발자에게 강경하게 나온 사례를 꺼낸다. 애초에 삭제 요청이 왜 나왔는지에 대한 Arm 측 설명은 아무도 갖고 있지 않고, 작성자 자신의 회고에도 없다.

유용한 교훈은 영웅담이 아니라 절차에 관한 것이다. 대형 벤더의 상표권·저작권 위협은 보내는 데 돈이 들지 않고 보통 반박되지 않아서, 마땅히 있을 때보다 훨씬 자주 먹힌다. 이번이 뒤집힌 건 대상에 공개된 청중이 있었고 상업적 위협이 없었기 때문이다. 대부분의 취미 사이트에는 둘 다 없다.

## HashiCorp HCP Terraform은 주말이 지난 뒤에도 여전히 다운 — 448 points

**448 points** · 287 comments · [status.hashicorp.com](https://status.hashicorp.com) · [HN discussion](https://news.ycombinator.com/item?id=50889233)

6일째다. 상태 페이지의 업데이트는 오늘 19:31 UTC에 갱신된 공지 HCSEC-2026-64와 일치하며, HCP Terraform 복구가 12월 14일 동부 시간 오후 8시 / 태평양 시간 오후 5시까지 이뤄질 것으로 예상된다고 한다. 또 중단 이후 HashiCorp은 고객이 자기 테넌트의 운영을 다시 켜야 하는 기능을 넣고 있으며, 이는 "자신의 재량과 통제로 운영을 재개"하기 위한 것이라고 한다. HCP Waypoint도 함께 영향을 받았고, 별개의 진행 중인 장애 두 건 — Infragraph 스냅샷과 Vault Dedicated 기능 — 은 각각 3일째로 올라 있다.

그 문장은 두 번 읽어야 한다. 고객이 켜는 스위치와 함께 서비스를 복구한다는 건 환경이 깨끗하다고 확신하지 못할 때 쓰는 표현이다. 이 아카이브는 그 침묵을 다룬 보도 — IBM CEO가 소통을 금지했다는 Gergely Orosz의 주장과 창업자 자신의 성명 — 를 실었는데, 이제는 그 보도보다 6일이라는 공백 자체가 더 중요한 사실이다. Terraform 컨트롤 플레인은 다운됐다가 다시 불러오면 끝나는 게 아니다. plan과 state가 그 안에 사는 팀에게는 이번 주 내내 쓰기 경로가 없었던 셈이다.

스레드에는 안팎의 이야기가 더해진다. 현직 직원이라 주장하는 계정은 내부 갈등이 있고 직원들이 제지당하고 있다고 말한다. 또 다른 댓글러는 자신의 무료 티어 서비스가 EC2, GitHub 아티팩트, 작업 로그와 함께 유출 경로 중 하나로 쓰였다고 한다. Mitchell Hashimoto의 성명도 링크돼 있다. 가장 실용적인 댓글은 가장 극적이지 않다. "CI가 죽어도 우리는 배포할 수 있다"를 목표로 삼자, 그리고 이 사건은 플랫폼 밖에 있는 런북이 필요한 사례라는 것.

## SØPHIA 앱은 WiFi와 Bluetooth로 위장 경찰차를 찾아낼 수 있다 — 438 points

**438 points** · 199 comments · [thedrive.com](https://www.thedrive.com/news/your-phone-can-spot-undercover-cop-cars-for-you-using-wifi-and-bluetooth) · [HN discussion](https://news.ycombinator.com/item?id=50839932)

39달러를 한 번 내는 Android 앱이다. WiFi 네트워크와 Bluetooth 기기를 스캔하고, 알려진 식별자를 분류하고, 워치리스트에 걸리면 알림을 띄우고, CSV나 JSON으로 내보낸다. The Drive의 전제는 현대 경찰차가 굴러다니는 IT 장비함이라는 것이다. 바디캠, 차내 라우터, 노트북, 텔레매틱스, 도킹 스테이션까지 스스로를 알리지 않고는 못 배기는 물건들이라, 도장 없는 Charger는 장비 랙처럼 전파를 뿜는다. 개발자 자신의 설명은 보도보다 절제돼 있다. 신호나 제조사 일치는 맥락일 뿐 소유나 사용의 증거가 아니고, 앱은 삼각측량을 하지 않는다.

스레드는 기사가 못 한 교정을 보탠다. SØPHIA는 여러 개 중 하나일 뿐이고, RF Sentinel은 무료 오픈 소스이며, 다른 댓글러들은 번호판 인식이나 BLE 비콘 기반 경찰차 탐지기를 만들었다. Raspberry Pi 버전을 만든 댓글러는 진짜 신호는 무선이 아니라 DMV 등록 스티커가 없다는 점이었다고 지적한다. TPMS 송신기는 타이어를 갈 때까지 유지되는 바퀴당 32비트 ID로, 어떤 핫스팟보다 차량 지문으로 낫다. 그리고 가장 유용한 회의론은 이거다. SDR이나 지향성 안테나 없이 앱이 보여주는 건 근처 WiFi와 BLE뿐이고, 그건 폰이 이미 볼 줄 안다. 가치는 전파가 아니라 분류 데이터베이스에서 나와야 한다.

## AI가 15일마다 공개 인터넷 하나 분량을 쓰고 있다 — 436 points

**436 points** · 287 comments · [sid.ai](https://www.sid.ai/research/llm-output-vs-human-text) · [HN discussion](https://news.ycombinator.com/item?id=50879862)

SID Research가 11월 14일자로 낸 논문은 2026년 LLM 출력 토큰이 인간이 쓴 모든 디지털 텍스트 — 인덱싱된 웹, 비공개 메시지, 문서 — 의 약 1.7배가 될 것으로 추정한다. 그리고 2026년 출력량은 2월 초에 이미 인덱싱된 공개 웹을 넘어섰다: 15일마다 웹 하나 분량의 토큰이다. 방법론은 출력 토큰만 세고(입력·캐시 토큰 제외), 이를 누적된 공개 텍스트 재고와 비공개 디지털 텍스트 추정치에 비교하며, AI가 쓴 텍스트를 의도적으로 인간 코퍼스 안에 남겨둔다. 그래서 어느 방향으로 틀려도 교차 시점이 보수적으로 잡힌다.

스레드의 첫 번째 반론이 가장 강하다: 생성되고 버려진 텍스트는 출판된 텍스트가 아니다. 누군가 가져오는 비유는 지금까지 만들어진 모든 영화의 영상을 CCTV가 매일 녹화한다는 것인데, 사실이긴 하지만 아무것도 알려주지 않는다. 여러 사람이 이걸 확장한다 — 아무도 안 읽는 채팅 답변, 같은 질문을 천 번 하는 것, 쓰고 버리는 에이전트 스크래치패드. 논문 자체도 처리된 토큰을 재는 것이지 주목도나 새로움을 재는 게 아니라는 걸 인정하지만, 헤드라인은 그렇지 않다.

인간 기준선의 방어 가능성에도 실제 문제가 있다. 비공개 텍스트 추정치는 2024년 수치에서 외삽한 것이고, 인덱싱된 웹 수치는 움직이는 인덱스의 스냅샷이다. 1.7×는 부호와 자릿수 정도의 주장으로 받아들여라. 더 유용한 양은 댓글 끝에 있다: 생성이 충분히 싸져서 이제 우리는 소비할 수 있는 양보다 많은 텍스트를 만들고 있고, 저장은 생성보다 3~4자릿수 싸다. 논문은 한 달 전에 나왔고 오늘 다시 떠올랐다. 스레드에서 방향이 틀렸다고 주장하는 사람은 없다. 다만 그게 뭘 벌어주느냐를 두고 다툰다.

## Google Antigravity CLI: 25MB짜리 백그라운드 작업 로그를 위해 3.5시간에 287GB 기록 — 429 points

**429 points** · 182 comments · [github.com/google-antigravity](https://github.com/google-antigravity/antigravity-cli/issues/1641) · [HN discussion](https://news.ycombinator.com/item?id=50888073)

11월 18일 Linux의 Antigravity CLI 1.5.11에 대해 제출된 버그 리포트. `run_command` 단계가 1초마다 상태 블록을 다시 그리는 테스트 러너를 백그라운드로 돌렸다. 모델의 턴이 끝났고, 작업을 취소하는 것도 없었고, 그때부터 CLI는 출력 파일 전체를 대략 1초에 한 번 잘라내고 다시 썼다. 로그는 25 MB에 달했고 계속 다시 쓰였다: 같은 inode를 5 ms마다 샘플링하면 파일이 0으로 떨어졌다가 1 MB 단위로 다시 올라갔고, 6초에 일곱 번이었다. `/proc/<pid>/io`는 10초에 252 MB 올랐다. 시작 이후 287 GB 기록. 같은 머신의 다른 Antigravity 프로세스들은 사흘 동안 0–3 GB였다.

스레드는 이걸 더 크게 키운다. GUI Antigravity 앱 사용자는 하루 대략 25 GB 쓰기를 보고한다. 열어둔 채 두면 계속 올라가는데, VM에서 디스크 드라이버 CPU가 튀는 걸 보고서야 알아챘다. 누군가는 같은 모양의 열린 Codex 이슈와 SSD 마모 산수를 링크한다. 또 다른 사람은 2023년 Chromium이 키 입력마다 키보드·내비게이션 타이밍을 SQLite DB에 쓰던 문제를 떠올린다. 고전적인 답글은 이렇다: 1초마다 파일을 다시 쓰는 버그는 로그가 아니라, 로깅을 부업으로 하는 디스크 마모 프로그램이다.

엔지니어링 관점은 append-only 출력 파일을 바이트 0부터 다시 쓰면 안 된다는 것이다. 고칠 것은 버퍼가 아니라 오프셋이나 원자적 rename이고, 이슈에는 제출 한 달 뒤에 1.5.30 라벨이 붙어 있다. 조달 관점은 에이전트 툴링이 SMART 테이블에서 눈에 띌 속도로 당신의 SSD에 쓰고 있다는 것이고, 아무도 그걸 벤치마크하지 않는다.

## CVE-2026-146431: Dropbear SSH 타이밍 누수로 ECDSA 개인키 추출 가능 — 323 points

**323 points** · 110 comments · [nvd.nist.gov](https://nvd.nist.gov/vuln/detail/cve-2026-146431) · [HN discussion](https://news.ycombinator.com/item?id=50883369)

2026.95 이전의 Dropbear SSH는 libtomcrypt의 ECDSA 서명 타이밍으로 개인키를 누수한다. nistp256 키를 복구하려면 32비트 시스템에서 연결 약 1,500번, 64비트에서 약 150만 번이 필요하고, 타이밍 차이는 네트워크 너머로 관측 가능하다. 즉 원격이고, 대상이 참을성이 있을 때만 실용적이다. CNA(MITRE) 점수는 AC:H에 8.7이고, NVD는 자체 점수를 부여하지 않았다. Dropbear가 OS의 libtomcrypt 사본에 링크되어 있다면 그 라이브러리에도 패치가 필요하다.

스레드의 실용 메모는 권고문보다 낫다. OpenWrt는 stable 릴리스에서 ECDSA가 기본 비활성화라, 설정대로라면 대부분의 OpenWrt 라우터는 노출되지 않는다. 누수되는 건 호스트 키다. 즉 로그인이 아니라 사칭이고, 사용자 인증 키도 ECDSA인 경우는 예외다. 그리고 가장 큰 인구 — 영원히 펌웨어를 받지 못할 임베디드 기기 — 는 패치할 수 없다. 어제 이 아카이브가 다룬 MediaTek 액세스포인트 드라이버와 같은 이야기다. Dropbear 메인테이너는 몇 년 전 Sunset이라는 Rust 대체 구현을 썼다. 그것은 Dropbear를 밀어내지 못했고, 올해 임베디드 CVE 행렬 이후로 보면 그건 사고가 아니라 선택처럼 보인다. SSH 포트를 WireGuard 뒤에 두면, 스레드의 나머지 완화 목록은 잠긴 LAN과 키 전용 인증이다.

## Opus와 Sonnet은 스킬에 적힌 규칙을 계속 어긴다 — 290 points

**290 points** · 222 comments · [ajaychavda.com](https://ajaychavda.com/blog/turn-off-superpowers-frontier-models) · [HN discussion](https://news.ycombinator.com/item?id=50872677)

Randal Olson은 실제 이슈 42개 — Longtail-SWE의 하드 스플릿 30개, SWE-bench-Live 12개 — 를 Codex로 세 모델에 대해 각각 Superpowers 플러그인 있이 없이 돌렸다. 플러그인을 켜면: Sol은 65.5% 대신 54.8%를 풀었고 이슈당 중간 비용은 $0.75에서 $2.19로 올랐다; Terra는 56.0%에서 53.6%로 떨어졌다; 가장 약한 Luna만 27.4%에서 34.5%로 나아졌다. 세 모델 모두 런타임과 비용이 늘었다. 저자 본인의 7주치 로그는 반대편에서 같은 이야기를 한다: Opus나 Sonnet이 스킬 텍스트에 이미 적혀 있던 규칙을 어긴, 차단된 툴 호출 3,787건 — 리뷰어가 코드를 고치려 하고, 오케스트레이터가 게이트 러너에게 넘기라고 지시받은 브랜치를 밀어붙이는 식이다.

거기서 끌어낸 결론은 좁고 반복할 가치가 있다: 스킬은 약한 모델을 돕고, 모델이 이미 단계를 스스로 짤 수 있으면 강한 모델을 해친다. 실제로 버티는 건 결과를 검사하는 스크립트다. 그들의 ship gate는 종료 코드로 판정한다 — 테스트 통과, 리뷰 파일 존재, 열린 P0/P1 파인딩 없음, 스크린샷이 목업과 일치 — 그리고 사람이 승인하지 않은 869번의 실행을 통과시켰다.

스레드에는 샘플 크기와, 이슈 42개 벤치마크가 기능 출시로 일반화되는지에 대한 상당한 반박이 있다. 둘 다 타당하다. 하지만 여기서 묘사되는 실패 모드는 대부분의 에이전트 툴링 주장과 달리 검증 가능하다: 하네스가 차단한 툴 호출을 전부 로그로 남기고, 그중 몇 개가 지시받은 내용을 무시한 프런티어 모델인지 세어보라. 숫자가 0이 아니라면, 산문은 컨트롤이 아니다.

## 글로벌 Azure 장애 — 266 points

**266 points** · 63 comments · [azure.status.microsoft](https://azure.status.microsoft/en-us/status) · [HN discussion](https://news.ycombinator.com/item?id=50880412)

Microsoft 자체 사건 이력은 창을 12월 13일 17:20 UTC부터 12월 14일 04:30 UTC까지로 잡는다 — 11시간 10분이다. 대상은 여러 리전에 걸친 Azure Storage 인프라 일부였다. 직접 원인은 스토리지 서버를 관리하는 소프트웨어인 Host Agent, RDAgent였다. 영향을 받은 머신에서 메모리 손상이 일어나 크래시하거나 시작 자체를 거부했고, 그 시점에 서버는 비정상이 되어 스토리지 서빙을 멈췄다. Microsoft는 19:20 UTC에 배포를 중단했고 새 실패의 속도는 안정됐다. 복구는 손으로 만들어야 했다: 엔지니어들이 수동 절차를 찾아내고, 영향을 받은 유닛의 7%에서 검증하고, 자동화했다 — 그러나 Ars Technica는 검증된 절차에서 자동 롤아웃까지 3시간 35분이 걸렸다고 지적하고, Microsoft 자체 보고서도 \"initial challenges with recovery tooling and permissions.\"를 언급한다.

읽어야 할 부분은 파급 범위다. 인도 최대 항공사 IndiGo는 수백 편을 취소했다. Ars가 인용한 Indian Express 보도에 따르면 승객 51,264명이 영향받았고 31,134명이 재예약, 3,497명이 환불받았다. Azure SQL, MySQL, Container Registry, Cosmos DB, Key Vault, Service Bus 모두 매트릭스에서 영향을 보였고, 같은 날 별도의 365 저하도 돌았다. Microsoft는 초기 조사에서 사이버보안 사건의 증거가 없었다고 하고, 메모리 손상의 근본 원인은 아직 조사 중이라고 한다 — 즉 지금까지의 답은 \"에이전트가 고장 났다\"이다.

스레드는 상태 페이지보다 진단적이다. 한 댓글러는 모든 리전을 죽일 만큼 빠르게 바이너리를 배포할 수는 없다고 주장한다. 그러니 잠재 버그이거나 설정 변경이고, Microsoft의 배포 중단은 후자를 지지한다. 또 다른 사람은 리전 탭을 보면 Azure 대부분은 멀쩡했다고 지적한다. 그래서 \"Azure가 죽었다\"보다 \"큰 부분집합의 스토리지 레이어가 죽었다\"가 더 정확했다. GitHub 상태는 내내 초록이었다. 그리고 가장 값싼 한 줄은 가동률 성과급에 대한 것인데, 그건 어느 클라우드 업체도 슬라이드에 올리고 싶지 않은 질문이다.

## Rust는 분산화가 필요하다 — 260 points

**260 points** · 179 comments · [jyn.dev](https://jyn.dev/rust-needs-to-decentralize/) · [HN discussion](https://news.ycombinator.com/item?id=50877748)

AI 재구현에 오픈소스가 어떻게 해야 하는지를 다루는 시리즈의 4편. 주장은 이렇다: Rust는 2000년의 GCC 위치에 있다 — 사실상 표준, 상표까지, 단일체, 문화적으로 분산화에 저항 — 그 결과는 2019년에 알려진 문제 대부분을 해결하지 못한 언어, 너무 오래 걸리는 RFC, 지반이 흔들릴 때 움직이지 못하는 프로젝트다. 제안된 해법은 라이브러리화, 커스텀 린트, 그리고 다른 구현이 존재할 수 있게 하는 실제 명세다. \"People are vibe-coding Rust compilers\"는 가정이 아니라 소제목이다.

스레드는 최선의 종류의 이견이다. 한 진영은 정체가 괜찮다고 말한다: C는 끝났고 작동하고, Rust도 작동하며, 새 기능을 요구하는 게 C++가 된 방식이다. 다른 진영은 단일 문화가 강점이라고 말한다: 버그까지 호환되는 포크는 무의미하고, 아닌 포크는 다른 언어다. 전 Rust 프로젝트 멤버(steveklabnik)는 거버넌스가 몇 년 전에 의도적으로 연방화되었고 최근 변화는 개혁보다 이름 바꾸기에 가깝다고 말한다. 글의 프레이밍에 대한 가장 강한 반박은 Swift와 Go도 진짜 포크가 없으면서 더 빨리 출시한다는 것이다 — 그건 구조가 아니라 결정 속도에 대한 논쟁이다.

## 의회에 말하라: 오픈 모델에 신분증 검사는 없다 — 250 points

**250 points** · 38 comments · [osaidefense.org](https://osaidefense.org/campaigns/stop-the-trace-act/) · [HN discussion](https://news.ycombinator.com/item?id=50892409)

H.R. 11301, TRACE Act에 반대하는 캠페인 페이지. 이 법안은 12월 9일 Josh Gottheimer, John Moolenaar 의원이 발의했고 하원 에너지·상무위원회에 계류 중이다. 페이지의 요약대로라면: 규제 대상 모델을 호스팅하는 사이트는 다운로드 전에 이름, 국가, 소속, 인증된 이메일과 전화번호를 요구받는다; 규제 대상 모델을 업로드하는 사람은 정부 ID를 낸다; 법안은 우려 대상 외국 법인의 모델과, 파인튜닝·병합·양자화로 그 모델에서 파생된 모든 것을 포함한다; 상무부는 크기 임계값을 정하고 나중에 모델을 지정할 수 있다; 호스트는 다운로드마다 날짜, 시간, IP를 보관한다; 그리고 소규모 호스트도 대형과 같은 의무를 진다.

파생 조항이 전부이고, 스레드도 그걸 본다. 미국인이 중국 오픈웨이트 모델을 파인튜닝하면 규제 대상 모델을 만든 것이고, 그걸 다운로드하는 사람은 등록을 하는 것이다. 댓글러들은 설득이 필요 없다 — 댓글 38개는 토론이 아니라 메일링 리스트다 — 하지만 두 가지는 유용한 지적이다: 공격자들은 자기 카드로 추론을 사지 않고 도난 자격증명을 쓴다. 그래서 다운로더를 신원 확인하는 건 파이프라인에서 범죄가 아닌 유일한 부분을 겨냥한다. 그리고 비AI 기업들은 이런 마찰에 경쟁적 이해가 있다. 모델에 라이선스·등록 체제가 생기면 자기 공급자가 집주인이 되기 때문이다.

이 아카이브는 TRACE Act를 프런티어 랩과 오픈 웨이트의 싸움으로 다뤄왔다. 오늘 항목은 그 싸움의 반대편이 지지 기반을 얻는 이야기다. 법안은 아직 법이 아니다. 페이지에는 ZIP 코드 조회와 전화 스크립트가 있다.

## Gemini Agent — 245 points

**245 points** · 128 comments · [gemini.google](https://gemini.google/overview/agent/) · [HN discussion](https://news.ycombinator.com/item?id=50893169)

Google이 Skydive가 팔고 있는 것과 같은 제품을 내놓은 버전. 출시된 페이지에는 \"coming soon.\"이라고 적혀 있다. 백그라운드 작업이 있는 하나의 연속된 대화; Gmail과 Calendar에서 조립해 뭔가 중요한 일이 있을 때까지 조용히 있는 아침 브리핑; 앱 사이를 넘어가는 작업; 미국, 캐나다, 호주에서 지역 사업체에 전화하고 미국에서 Google Pay로 결제하는 기능. 보내기, 예약, 구매 전에 묻는다. 무료, 미국·캐나다·호주·한국의 18세 이상 개인 계정 대상, 모바일·웹·데스크톱에서 — 댓글러들이 지적하듯, 이는 유럽 대부분이 일반 랜딩 페이지만 본다는 뜻이다.

롤아웃이 곧 전략 선언이다. 소비자 계정 먼저, Workspace 언급 없음, 서드파티 통합이나 MCP에 대한 언급도 없음. 에이전트는 플랫폼이 아니라 Google 계정의 기능이고, 그걸 유용하게 만드는 데이터 — 메일, 캘린더, 연락처 — 가 락인이다. 좋아한다는 한 댓글러는 몇 달 전에 불평했던 특정 농산물을 파는 가게를 이게 찾아줬다고 말한다. 또 다른 사람은 자기 계정이 Gmail 받은편지함 여러 개를 볼 수 없다는 게 걸림돌이라고 한다. 세 번째는 이게 당신 계정을 정지시킬 만한 일을 하면 어떻게 되느냐고 묻는다. 이 카테고리를 파는 누구도 답하지 않은 질문이다.

## 섹션 아래, 새로 올라온 것들

- **[AI 에이전트, 303개 모니터에서 뽑은 키로 HDMI HDCP 2.x 암호화를 깬다](https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/)** · 691 points · 247 comments — 이 아카이브가 12월 11일에 다룬 연구를 다시 정리한 글. 그 글은 지금 387포인트, 이 글은 691포인트다. 같은 Xusheng Li의 작업: 303개 모니터 모델에 걸친 814개 펌웨어 이미지, 개인 키 12개, 627개 파일에 박힌 LC128 시크릿, 5.5시간 만에 루팅한 OnePlus 7 Pro, 4K 넷플릭스를 복호화하는 FPGA 수신기. 딜레마는 그대로다 — 키를 폐기하면 최대 303개 모니터 모델의 4K 재생이 깨진다.
- **[오픈 웨이트 모델을 위한 결정적 BitTorrent 인포해시](https://github.com/pirateface/pirateface_cli/blob/main/docs/PACKING_SPEC.md)** · 320 points · 45 comments — 피스 크기, 파일 순서, 패딩, 그리고 `info` 키 6개를 고정해서 서로 다른 도구가 같은 모델 폴더에서 동일한 토렌트를 만들게 하는 패킹 스펙. 이유는 좋다: 인포해시가 다르면 스웜이 쪼개진다. 존재 이유는 더 좋다 — 이건 기술 프로젝트가 아니라 모델 라이선스를 우회하려는 배포 편법이다.
- **[Google Fi, 두 번째 5G망으로 Verizon 추가](https://blog.google/products-and-platforms/products/google-fi-wireless/super-network/)** · 273 points · 196 comments — 구글 블로그에 11월 10일자로 올라온 글이 오늘 프론트페이지에 왔다. 5G 통신사 두 곳, 자동 전환, 거기에 Wi-Fi까지. 스레드의 비판은 이 "슈퍼 네트워크"가 장애조치 마케팅을 입힌 T-Mobile 우선 요금제라는 것.
- **[고대 DNA, 중세까지 현대 견종의 흔적은 없다](https://arstechnica.com/science/2026/12/europes-dog-breeds-can-be-traced-back-to-the-middle-ages/)** · 226 points · 170 comments — 개들의 유전자를 재구성해 보니 중세까지 알아볼 만한 현대 견종은 없었다. 스레드에서 가장 좋아한 디테일은 독일 수녀원 유적에서 나온 닥스훈트형 동물 — 도그 쇼 클럽보다 몇 세기 앞선 것이다. 개는 인류의 첫 유전공학 프로젝트이자 가장 오래된 프로젝트다.
- **[OnePlus Pad 2 Pro에 네이티브 macOS 올리기](https://github.com/yzddmr6/onepluspad-2pro-macos/blob/main/README.en.md)** · 217 points · 98 comments — README의 설치 안내는 셸 명령이 아니라 에이전트 프롬프트다. 올해를 상징하는 장면이다. 스레드에선 같은 태블릿에 Linux도 된다고 말한다.
- **[Microsoft 365 서비스 저하](https://status.cloud.microsoft/#2026-12-14)** · 211 points · 94 comments — Azure 사고의 위성 같은 사건. 글자 하나 없는 상태 페이지다. Azure 스레드의 모두가 두 번째 사고인 줄 알았는데, 마이크로소프트 상태 페이지가 JS 없이는 아무 쓸모가 없기 때문이다.
- **[Show HN: No Slop UI](https://no-slop-ui.dev/)** · 207 points · 135 comments — 에이전트가 만든 인터페이스를 다시 쓰는 스킬. 스레드의 조언이 스킬보다 낫다: 에이전트에게 기존 디자인 시스템을 주고, 질문형 헤드라인은 금지하라고. 댓글러 두 명은 두 데모 페이지 모두 여전히 허접해 보인다고 말한다.
- **[혼자 법정에 가는 사람을 위한 민사소송 안내](https://free.law/justice-initiatives/litigant-portal/)** · 206 points · 66 comments — 변호사 없이 소송하는 사람을 위한 법률 지원 포털, 주로 소액소송용이다. 변호사인 댓글러들은 취지에는 찬성하면서 절차가 진짜 어려운 부분이라는 점을 신랄하게 짚는다. 여러 명은 문체가 AI가 쓴 것 같다고도 한다.
- **[전자기 결함 주입으로 스마트홈 기기 펌웨어 추출하기](https://github.com/vegantransistor/BoschSmartHome/blob/main/P2/README.md)** · 204 points · 27 comments — 코일 하나, 값싼 고전압 발생기, 글리치 벤치 — 대상은 Bosch 스마트홈 기기다. EMFI 선행 작업과 오래된 Siemens 글을 가진 댓글러가 노하우를 주고받는다. 스레드 전원이 궁금해하는 건 디버그 포트를 하드웨어로 태워 없앨 수 있느냐다.
- **[Ask HN: 뭐 하고 있어요? (2026년 12월)](https://news.ycombinator.com/item?id=50880426)** · 366 points · 1,210 comments — 페이지에서 댓글 수가 가장 많은 스레드이고, 오늘 누군가의 제품 얘기가 아닌 유일한 스레드다. 1단계 홍보는 건너뛰고 답글을 읽어라.
- **[Ask HN: 2026년 최고의 팟캐스트는?](https://news.ycombinator.com/item?id=50876124)** · 453 points · 499 comments — 연말 리스트 스레드. 드러나는 패턴은 아무도 프로그램을 추천하지 않는다는 것 — 사람들은 특정 에피소드를 추천한다.
- **[Ask HN: AI 불안은 어떻게 다루세요?](https://news.ycombinator.com/item?id=50890747)** · 443 points · 549 comments — 반복되는 답은 도구를 줄이는 게 아니라 일의 표면적을 줄이라는 것이다. 프로젝트 수를 줄이고, 방에 폰을 들고 오는 시간에 규칙을 두고, 모델이 못 하는 일에 시간을 더 쓰기.

## 아직 페이지에 남은 것들

200편이 넘는 글 중 137편은 이미 아카이브에 있었다. 59편은 마지막으로 다룬 뒤 5포인트 이상 움직였고, 점수가 내린 글은 없다:

| Story | Last | Dec 14 |
| --- | --- | --- |
| [새 서버에서의 첫걸음](https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/) | 281 (12-13) | 617 (+336) |
| [낡은 Echo Dot과 이야기해서 내 고향을 144 km² 오픈 월드로 만들었다](https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/) | 244 (12-13) | 412 (+168) |
| [Ask HN: 무엇에 낙관적인가요?](https://news.ycombinator.com/item?id=50872798) | 540 (12-13) | 683 (+143) |
| [사라져가는 화이트 크리스마스](https://www.adriankrebs.ch/blog/white-christmas/) | 332 (12-13) | 471 (+139) |
| [극한 더위에서 피부를 최대 12°C까지 식히는 설계된 섬유](https://www.kaust.edu.sa/en/news/engineered-fabric-cools-skin-by-up-to-12-degrees-celsius-in-extreme-heat) | 207 (12-13) | 311 (+104) |
| [HDCP 2.x 깨기 – Part 1: 펌웨어 속의 키](https://binary.ninja/2026/12/10/breaking-hdcp-2x-keys-in-the-firmware.html) | 292 (12-13) | 387 (+95) |
| [알츠하이머 논문에서 이미지 재사용을 찾아냈다](https://science.caseyhandmer.com/alzheimers/) | 686 (12-13) | 759 (+73) |
| [외교관들은 세상을 어떻게 보는가](https://asteriskmag.com/issues/15/how-diplomats-see-the-world) | 873 (12-13) | 940 (+67) |
| [고양이 쓰다듬기 시뮬레이터](https://pet-the-cat.pages.dev/) | 490 (12-13) | 542 (+52) |
| [Apple 비밀번호 재설정, 503 에러로 오프라인](https://iforgot.apple.com/) | 345 (12-13) | 390 (+45) |
| [Ask HN: 좋아하는 마이너 책은?](https://news.ycombinator.com/item?id=50865757) | 452 (12-13) | 486 (+34) |
| [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | 1,739 (12-13) | 1,769 (+30) |
| [컴파일 타임에 검사하는 메모리 안전 C와 C++](https://safe-c-project.github.io/) | 320 (12-13) | 350 (+30) |
| [PWA 설치가 훨씬 쉬워졌다](https://blogs.windows.com/msedgedev/2026/12/10/making-the-web-a-better-place-to-discover-and-install-apps/) | 304 (12-13) | 332 (+28) |
| [확장 리만 가설](https://math.mit.edu/~drew/erh/) | 458 (12-13) | 485 (+27) |
| [검색 밀수: AI는 자기 주장을 증명하려고 조사를 조작한다](https://www.danshapiro.com/blog/2026/12/search-smuggling/) | 756 (12-13) | 780 (+24) |
| [Seagate, 내년 HDD 공급량 전량 매진… 가격 올려 수요를 시험 중](https://www.tomshardware.com/pc-components/hdds/seagate-has-sold-out-all-of-next-years-hdd-supply-keeps-raising-prices-to-test-demand-and-still-hasnt-hit-a-price-ceiling-margins-surge-from-20-percent-to-60-percent-amid-14-quarter-shortage) | 263 (12-13) | 286 (+23) |
| [abc 추측 [pdf]](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) | 610 (12-13) | 632 (+22) |
| [STOP CSAM 법안을 막아라](https://blog.cryptographyengineering.com/2026/12/11/stop-the-stop-csam-act/) | 1,016 (12-13) | 1,033 (+17) |
| [Acorn Computers 공동 창업자 Chris Curry, 향년 80세로 별세](https://www.bbc.co.uk/news/articles/cw62p1pevy79o) | 275 (12-13) | 289 (+14) |
| [과학 논문에서 보고되지 않은 난수 생성을 적발하기](https://moreisdifferent.blog/p/detecting-random-number-generator) | 512 (12-13) | 525 (+13) |
| [TableTop-Beamer: 테이블탑 보드게임을 위한 대기 투영 매핑](https://github.com/McFredward/TableTop-Beamer) | 401 (12-13) | 413 (+12) |
| [Home Assistant 2026.12.2의 긴급 보안 업데이트](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/) | 272 (12-13) | 284 (+12) |
| [MediaTek AP 드라이버: WPA2/WPA3 인증 우회, SAE 키 복구, 인증 전 DoS 등](https://www.openwall.com/lists/oss-security/2026/12/12/5) | 390 (12-13) | 401 (+11) |
| [OpenAI, 매출 급감설이 돌고 있다](https://www.wsj.com/tech/ai/openai-financials-show-just-how-much-it-has-riding-on-new-model-launches-e6b6ac98) | 203 (12-13) | 214 (+11) |
| [Dario Amodei는 TRACE 법으로 오픈 LLM을 없애려는 건가?](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants) | 2,089 (12-13) | 2,099 (+10) |
| [Cloudflare, 벨기에에서 1.1.1.1 강제 철수](https://blog.cloudflare.com/1111-withdrawal-from-belgium/) | 1,205 (12-12) | 1,215 (+10) |
| [Ask HN: 배움은 시간 낭비인가?](https://news.ycombinator.com/item?id=50797973) | 1,029 (12-12) | 1,039 (+10) |
| [어텐션, 정말 그거 하나면 다 된다](https://nickalexander.org/attention-really-is-all-you-need.html) | 835 (12-13) | 844 (+9) |
| [암호학 연구자들의 성명](https://cryptography-letter.ai) | 566 (12-13) | 575 (+9) |
| [자전거를 도둑맞았다. 추적해서 되찾았다](https://duggan.ie/posts/my-bike-was-stolen-i-tracked-it-down-and-got-it-back) | 327 (12-13) | 336 (+9) |
| [우리가 사는 곳, 우리가 사지 않는 곳](https://wherewelive.bogachev.fr/) | 203 (12-13) | 212 (+9) |
| [OpenFace – 오픈소스 AI 모델을 위한 영구 아카이브](https://openface.co/) | 998 (12-13) | 1,005 (+7) |
| [Portable Markdown – PDF의 대안](https://portablemarkdown.com) | 569 (12-13) | 576 (+7) |
| [Ask HN: AI 배우는 데 좋은 기술서는?](https://news.ycombinator.com/item?id=50854831) | 364 (12-13) | 371 (+7) |
| [결국 지능 폭발은 2027년에 일어날 것 같다](https://www.lesswrong.com/posts/f9PajMLmBYzmWzyDv/q3-5-timelines-update-looks-like-the-intelligence-explosion) | 296 (12-12) | 303 (+7) |
| [Don McLean 별세](https://apnews.com/article/don-mclean-dead-american-pie-095dd9178ebf867f1994e44b65100dfa) | 293 (12-12) | 300 (+7) |
| [8 Gb/s 인터넷을 위해 집 네트워크를 10 Gb/s로 올렸다](https://louwrentius.com/i-upgraded-my-home-network-to-10-gbs-for-8-gbs-internet.html) | 244 (12-13) | 251 (+7) |
| [대규모 진화 전략: 강화학습을 넘어선 LLM 파인튜닝](https://arxiv.org/abs/2509.24372) | 222 (12-12) | 229 (+7) |
| [남극해, 껍데기를 녹이는 임계점에 다가서다](https://www.science.org/content/article/southern-ocean-nears-ominous-shell-dissolving-threshold) | 211 (12-13) | 218 (+7) |
| [GitHub Sponsors, 1,000달러 기부에 1,000달러 수수료를 떼갔다](https://hyperknot.com/blog/github-sponsors-fee-bug/) | 3,107 (12-13) | 3,113 (+6) |
| [Ask HN: 번아웃이 왔다](https://news.ycombinator.com/item?id=50808749) | 1,160 (12-12) | 1,166 (+6) |
| [Anneal – Lean 4로 Rust 프로그램 형식 검증하기](https://github.com/google/anneal) | 769 (12-10) | 775 (+6) |
| [Qwen-SVG](https://github.com/QwenLM/Qwen-SVG) | 760 (12-13) | 766 (+6) |
| [Claude, 내가 가진 Kindle 책의 DRM을 제거하는 걸 의심하고 스스로 종료했다](https://twitter.com/jcenters/status/2131159012800626885) | 522 (12-13) | 528 (+6) |
| [Apple Store 구독 체험 가입](https://consumerrights.wiki/w/Apple_Store_subscription_trial_sign-ups) | 486 (12-13) | 492 (+6) |
| [Ask HN: 좋은 글쓰기 자료나 예시는?](https://news.ycombinator.com/item?id=50820868) | 426 (12-12) | 432 (+6) |
| [Lean도 좋지만 Dafny는 들어봤나?](https://gavinray97.github.io/blog/lean-is-cool-but-have-you-heard-of-dafny) | 262 (12-13) | 268 (+6) |
| [인터넷엔 새 자물쇠가 필요하다. NSA가 고르게 두지 마라](https://soghoian.net/blog/internet-needs-new-locks/) | 1,310 (12-12) | 1,315 (+5) |
| [아드님이 오픈소스 AI 해커인가요?](https://trustmebrocertificateauthority.com/doc/cs/security/2026-12-10-treginaldgibbons-isyoursonanopensourceaihacker.html) | 1,157 (12-13) | 1,162 (+5) |
| [미 정부와 프런티어 AI 연구소들, 오픈 웨이트 모델을 죽이려 모의하나?](https://twitter.com/franzbruckhoff/status/2130839147124519241) | 979 (12-13) | 984 (+5) |
| [Windows 제로데이 14개를 공개한 연구자 MSNightmare, 사망한 것으로 전해져](https://blog.projectnightcrawler.dev/posts/2026-12-10-yes-he-is-indeed-gone-and-it-is-difficult-to-process/) | 639 (12-13) | 644 (+5) |
| [넷북을 돌려주세요](https://jetgirl.art/bring-back-netbooks-please/) | 601 (12-12) | 606 (+5) |
| [반-AI 동기가 궁금하다](https://twitter.com/ID_AA_Carmack/status/2130364067005251907) | 523 (12-11) | 528 (+5) |
| [GPT-6.3 Astra는 작업당 비용 약 4분의 1로 Claude Fable 5.2에 1포인트 뒤진다](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) | 520 (12-13) | 525 (+5) |
| [Intel, 여러 CPU 세대에 걸친 하이퍼스레딩 결함 확인](https://www.techpowerup.com/355512/intel-confirms-hyper-threading-flaw-across-multiple-cpu-generations-no-fix-planned) | 449 (12-10) | 454 (+5) |
| [Show HN: 아이들을 위해 레트로 게임 콘솔을 만들었다](https://simedw.com/2026/12/10/skiva-retro-console/) | 404 (12-13) | 409 (+5) |
| [Romacs: Rust로 만든 Emacs, 180배 빠르고 마침내 멀티스레드](https://thanosapollo.org/posts/romacs-intro/) | 275 (12-12) | 280 (+5) |
| [Show HN: P2P "인터넷" 만들기](https://github.com/plainprince/pwb) | 229 (12-13) | 234 (+5) |

## 관통하는 줄기

프론트페이지의 두 반쪽이 같은 날 만났고, 둘은 같은 주제다.

오늘 세 업체가 컴퓨터 사용 에이전트를 내놨다. OpenAI의 Skydive(유료, macOS 전용, $200 요금제에서 주당 5시간), Google의 Gemini 에이전트(무료, 4개국, Gmail과 Calendar 안에 산다), 그리고 모든 하네스에 컴퓨터 사용을 붙여 버린 DeepSeek의 flash 모델(둘 중 어느 것보다 훨씬 싸다). 어느 것도 컴퓨터가 할 수 있는 일의 돌파구가 아니다. 돌파구는 모델이 화면을 보고 클릭하는 속도와 값이다. 벤치마크는 다 같은 말을 한다 — 정확도는 지난 분기 모델과 비슷하고, 지연 시간은 5–17배 줄었고, 진짜 제품은 작업당 가격이다. 이기는 건 OSWorld 점수가 가장 좋은 놈이 아니라, 가격 때문에 그냥 켜둘 수 있는 놈이다.

페이지의 다른 반쪽은 인프라가 에이전트 하나만큼 망가지기 쉬운 상황의 이야기였다. Azure의 Host Agent가 자기 메모리를 망가뜨려 일부 스토리지 서버에서 부팅에 실패했고, 자동 복구 도구와 권한이 먹통이었으며 수동 절차를 즉석에서 검증·자동화해야 했기 때문에 첫 장애부터 복구까지 11시간이 걸렸다. 스토리지 에이전트 버그 하나에 IndiGo 항공 수백 편이 결항하고 51,000명이 영향을 받은 것이다. Google의 Antigravity는 25 MB 로그 파일을 매초 바이트 0부터 다시 쓰며 반나절 만에 개발자 SSD에 287 GB를 쏟았다. 같은 종류의 버그, 같은 주에. 그리고 HashiCorp의 Terraform 컨트롤 플레인은 고객이 직접 스위치를 눌러야 하는 조건으로 6일 만에 복구된다. 환경이 깨끗하다고 확신하지 못하는 벤더의 소리다. 셋 다 컨트롤 플레인 장애라는 점을 눈여겨 보라: 호스트 에이전트, CLI 작업 로그, SaaS 컨트롤 플레인이다. 다른 소프트웨어를 관리하는 소프트웨어는 이렇게 허술하게 굴어서는 안 되는 층인데, 에이전트급 세심함으로 출시되고 있다.

그 주변에는 누가 돈을 쥐고 누가 허락을 구해야 하는지에 대한 장부가 있다. GitHub Sponsors는 2025년부터 계정을 수동 지급 모드에 묶어 두는 버그가 있고, A$5,553의 지급 보류에 대한 해결 속도는 심각성이 아니라 세간의 이목을 따라간다. A$1,000 수수료 버그는 스크린샷이 퍼졌다는 이유로 며칠 만에 답을 받았고, A$750 보류는 131일과 지원 티켓 끝에 답을 받았다. Arm은 필요도 없는 삭제 요청을 보냈다가, 강요받지도 않은 허락을 내줬다. 같은 교훈을 반대 방향에서 보여주는 셈이다: 지레는 양쪽 방향 모두 선택 사항이다. 그리고 연구자 그룹 하나는 의회가 모델 다운로드를 중국 가중치 파일에서 파생된 모든 것에 대한 신원 확인으로 바꾸지 못하게 하려 한다.

페이지 자체는 거의 움직이지 않았다: 200포인트 이상 글 166편, 5포인트 넘게 오른 이어받기 글 59편, 내린 글은 없다. 가장 많이 움직인 건 새 글이 아니라 다시 읽힌 같은 글들이었다 — "새 서버에서의 첫걸음"은 617까지 거의 두 배가 됐고, Echo Dot 고향 마을은 412, 화이트 크리스마스 데이터 글은 471이다. 페이지 상단이 이렇게 끈적하면 뉴스는 새로 들어온 28편에 있다. 오늘 그것들은 대부분 에이전트였다: 당신의 컴퓨터를 운전하는 것들, 그리고 당신이 자는 동안 조용히 디스크에 287 GB를 쓰는 것들.
