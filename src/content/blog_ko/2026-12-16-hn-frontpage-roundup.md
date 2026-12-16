---
title: "해커 뉴스 프런트 페이지 라운드업 — 2026년 12월 16일"
pubDate: 2026-12-16
description: "안나의 아카이브가 어둠 속으로, AI가 생성한 프리프린트가 준지수 타원곡선 이산로그를 주장하고, 구글이 의사결정 모델과 사이버 방어 모델을 내놓았으며, 올스테이트는 AI 도구들이 자사를 끊임없이 공격했다고 밝혔다."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "ko"
---

랭크된 500개 id 중 145개가 13:00 PST 기준으로 200점을 넘었다. 어제는 120개였다. 28개는 아카이브에 새로 들어왔고, 나머지 117개는 지난번에도 있던 글이다. 그중 거의 아무도 움직이지 않았다 — 일곱 개가 20점 이상 올랐고, 잃은 글은 없다. 새로 온 건 진짜 새것이다: 사이트 하나가 사라졌고, 타원곡선 암호를 깬다고 주장하는 프리프린트가 올라왔고, 구글 모델 둘이 나왔고, 아무도 다시 만들지 않은 시스템에 AI 시스템이 무슨 짓을 하는지 가리키는 글이 잔뜩이다.

## 미국 의회는 오픈 소스와 오픈웨이트 AI를 보호해야 한다 — 1,140 points

**1,140 points** · 385 comments · [openintelligence.foundation](https://openintelligence.foundation/protect-open-models/) · [HN discussion](https://news.ycombinator.com/item?id=50913048)

Open Intelligence Foundation의 공개 서한은 의회에 내는 청원서이고, 죽이고 싶은 법안 이름을 다 대놓고 적어놨다: 초지능 금지법, SAFE AI 법, MONITOR 법, RSI 안전법, 원격 접속 보안법, 거기에 상무부 규정과 반도체 수출 규정까지. 표적은 초당적 TRACE 법, H.R. 11301이다. 서한에 따르면 이 법은 플랫폼이 지정된 외국산 모델이나 그 파생물을 업로드·다운로드하는 사람 모두에게서 개인식별정보를 수집하고, 신원과 모델을 엮은 기록을 보관하도록 요구한다.

서한의 논지는 하나다. 모델은 지식이고, 지식은 문 앞에서 허가증을 검사할 수 없다. 판례 넷을 인용한다 — Lamont v. Postmaster General(1965), Bernstein v. Department of State(1996), Junger v. Daley(2000), Sorrell v. IMS Health(2011) — 그리고 비유가 흔들리지 않게 못을 박는다: 외국 물리학 논문을 읽는 데 등록하라는 건 아무도 하지 않는다. 한 댓글러는 더 오래된 선례를 붙인다. 1662년 출판허가법에서는 Stationers' Company에 신고하지 않고는 인쇄기를 설치할 수 없었다.

스레드가 더해주는 건 실제 메커니즘이다. 한 댓글러가 준수 부담을 그대로 인용한다: 모든 다운로더의 연락처, 본인 확인 정보, 결제 데이터; 개인 업로더의 신분증; 단체 업로더의 설립 기록과 실소유자 확인; 그리고 업로드·다운로드 시각, IP 주소, 모델 식별자를 담은 활동 로그. 이제 이걸 "어차피 증류하니까 오픈 웨이트는 이미 해결된 문제"라는 주장에 대고 읽어보라. 규제 체계는 연구소와 GitHub에서 README를 읽는 애를 구별하지 않는다. 이게 이틀 연속 오픈 모델 청원이라는 점도 기억해둘 만하다 — osaidefense의 "No ID Checks for Open Models" 캠페인은 어제 표에서 540점이었고 오늘은 560점이다. 이 싸움의 돈은 무언가에 반대하는 쪽에 있고, 조직화는 프런트 페이지에서 이기고 있지만 의회에서는 그런지가 분명치 않다.

## Anna's Archive의 끝 — 1,051 points

**1,051 points** · 245 comments · [annas-archive.gl](https://annas-archive.gl/) · [HN discussion](https://news.ycombinator.com/item?id=50924202)

사이트 자체 공지는 네 문단이다. "집행 조치로 보이는 일이 일어나서, 서버 접근이 차단됐다." 자원봉사자들은 괜찮고, 데이터는 그들 손에 없다. 데이터는 "대부분 자원봉사자들과 소수 기업들이 백업해뒀고", 기부금도 잠겨서 환불이 안 되며, 마지막 전체 git 트리는 숫자로 된 IP 주소에 있다고 적혀 있다. 앞으로의 "공식" 메시지를 위한 PGP 키가 있고, 포크하면 이름을 쓰지 말라는 명시적 지시도 있다. 누가 버튼을 눌렀는지는 한 마디도 없다.

댓글은 애도와, 아직 아무도 안 쓴 부검 사이에 갈려 있다. 스레드에서 가장 쓸모 있는 숫자: 전체 데이터베이스가 1.1PB이고, 지금 클라우드 가격이면 월 4,000달러쯤 된다. 그리고 Spotify 카탈로그 — 싸움에 끌려 들어온 그 책들 — 때문에 일이 빨라졌다는 추측. 다른 댓글러들은 왜 카탈로그를 시더들로 복원할 수 없는지 묻는다. 정직한 답은 토렌트가 분류가 엉망이라 붙잡고 있던 사람이 적다는 것. 또 다른 사람은 Z-Library와 LibGen을 부분 대체로 가리킨다. "누군가 다른 놈이 호스팅할 거다"와 같은 답이고, 맞는 말이지만 핵심은 아니다.

어려운 질문은, 도메인 하나와 서버 한 세트에 의존하는 아카이브에 이게 뭘 말해주느냐다. Anna's Archive는 몇 년 동안 `.gl`, `.pk`, `.gd`로 미러를 만들고 아무도 사칭할 수 없게 증명 체인을 공개했는데, 십 년이 아니라 하루 만에 꺼졌다. PGP 키로 서명한 성명서는 서버가 사라진 뒤를 위한 계획이지, 서버를 지키는 계획이 아니다.

## Rtings, TV 펌웨어에서 자기 이름이 테스트를 속이는 데 쓰인 걸 발견 — 980 points

**980 points** · 311 comments · [youtube.com](https://www.youtube.com/watch?v=1Lka-hNXP74) · [HN discussion](https://news.ycombinator.com/item?id=50912948)

1차 자료는 YouTube 영상인데 스크래핑이 안 되니, 이 절은 Ars Technica의 기사와 스레드에 기댄다. RTINGS는 저더 점수가 왜 점점 좋아지는지 조사하다가 LG, 삼성, TCL, 하이센스 펌웨어에서 자기 이름을 찾았다. LG 코드에는 읽을 수 있는 문자열이 그대로 있었다 — "RTINGS pattern(%u) 25to60(%u) 5554(%u)" — 그리고 펌웨어에는 아주 특정한 히스토그램을 잡는 감지기가 들어 있다: 검은 배경에 흰 사각형. 감지기가 맞아떨어지면 TV는 60Hz 신호 안의 25fps 콘텐츠에 대해 프레임 케이던스를 고친다. 검은 배경을 아주 어두운 회색으로 바꾸면 그 개선이 사라진다.

RTINGS에 따르면 삼성은 저더를 실제로 고쳤고 LG는 테스트만 고쳤다. LG의 대응은 12월 1일 배포된 펌웨어 업데이트 43.22.38이고, RTINGS가 직접 시험해 실제 콘텐츠에서 저더가 고쳐진 걸 확인했다 — "RTINGS를 언급하지 않고" 고친다는 점은 인정하면서도 SDR 밝기와 화이트 밸런스 기능은 여전히 RTINGS를 참조한다고 짚었다. Ars에 대한 LG의 입장은, 이 "코드명"들은 평가 과정에서 찾은 개선점을 넣을 때 쓴 것이고 "특정 테스트 환경에서만 작동하도록 설계된 기능을 뜻하지는 않는다"는 것이다. 하이센스의 변명은 더 노골적이다. 언급은 튜닝 라운드에서 나온 "엔지니어링 메모"이고, "우리 화면이 테스트 패턴처럼 보일 때 켜지는 스위치"가 아니라는 것. TCL은 코멘트가 없다.

스레드는 이 이야기를 불편해하면서, 그 불편함이 오히려 이야기를 낫게 만든다. 여러 댓글러는 RTINGS 테스트 자체가 인위적이라고 주장한다 — TV가 4K로 업스케일된 480p 콘텐츠의 원래 해상도를 감지하는 건 현실성이 없고, 쉬운 경우만 푼 엔지니어는 사기를 친다기보다 어리석은 걸 안 만들기로 한 것에 가깝다는 것. 디젤게이트 비유가 나오고, 더 날카로운 비유도 나온다: 리뷰어가 매출을 움직이는 존재가 되는 순간 리뷰어의 테스트가 곧 스펙이고, 스펙은 맞춰서 조정된다. RTINGS는 벤치마크를 바꿨다고 한다. 맞는 대응이고, 동시에 해법은 감시자를 재귀적으로 감시하는 것이라는 자백이기도 하다.

## 우리 반에서 휴대폰을 다루는 법을 알아냈다 — 609 points

**609 points** · 479 comments · [jaywamsted.substack.com](https://jaywamsted.substack.com/p/i-dont-want-to-brag-but-i-solved) · [HN discussion](https://news.ycombinator.com/item?id=50915069)

중학교 교사 21년차 Jay Wamsted는 해법이 규칙이 아니었다고 말한다. 그는 쿨한 선생님이었다 — 책상 앞에 엎드려, 가방에 넣고, 음악은 도움되면 허용 — 그런데 통하지 않았다. 지금 그의 방법은 휴대폰 호텔과 구호 하나다. "우리 뇌는 휴대폰이 몸에서 떨어져 있을 때 제일 잘 돌아간다." 이게 통하게 만든 부분은, 그도 자기 휴대폰을 호텔에 넣었다는 것이다. 일부러 티 나게. 그러자 학생들이 따라했다. 자리표가 모자라면 그는 연설과 투척을 다시 하고, 학생 여섯 명쯤이 걸어 나와 자기 휴대폰을 "기억해낸다".

이건 교육정책 이야기가 아니라 리더십 이야기이고, 댓글 스레드도 그렇게 다룬다 — 많이들 고등학교 시절 기억이 사람마다 어떻게 다른지에 대한 이야기다. 댓글의 반대편 무게추: 캔자스주는 이번 가을 법으로 수업 종부터 종까지 휴대폰을 금지했다. 교실 기술이 법령과 경쟁하는 셈이다. 그리고 이 기술은 공짜가 아니다. 교사 본인의 휴대폰이 상자에 들어가야 하고, 이 조건은 휴대폰이 가족 비상 연락 수단이기도 한 사람에겐 어색한 부분이다. 흥미로운 주장은 십 대들이 모델링에 반응한다는 게 아니다. 규칙이 늘 실패한 이유는 "내 말대로 해라"라고 하면서 교사 주머니 속 휴대폰은 반대말을 했기 때문이라는 거다.

## Gemini Decision 2 — 601 points

**601 points** · 175 comments · [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) · [HN discussion](https://news.ycombinator.com/item?id=50911482)

구글의 "decision 모델"은 텍스트를 생성하지 않는다. 입력 — 텍스트, 이미지, 오디오, 비디오, PDF — 과 고정된 질문 세트를 받아서, 한 번에 각 선택지의 확률 점수를 돌려준다: 예/아니오, 객관식, 또는 루브릭 채점. 내세우는 건 산문이 아니라 레이턴시와 비용이다: 종단간 120–170 ms, 입력 토큰 백만 개당 $0.10, 출력 토큰 $0, Decision 1과 같은 가격. 구글은 지난달 출시 이후 API로 300억 건의 결정이 채점됐다고 말하고, Decision 2는 Artificial Analysis Decision Index에서 79점으로 공동 1위, 13점 올랐다.

나열된 유스케이스는 돈이 되는 따분한 것들이다: 계약서와 긴 에이전트 트랜스크립트(256K 컨텍스트)에 수십 개의 컴플라이언스·루브릭 검사 돌리기, 비디오 프레임 판정, 모델 간 쿼리 라우팅, 툴 선택, 검색 후보 리랭킹. 이게 되면 솔직한 해석은 이거다. 사람들이 지금 LLM 에이전트라고 부르는 것의 상당 부분은 코트를 입은 분류일 뿐이고, 분류에는 생성형 모델도, 토큰당 청구서도 필요 없다.

스레드의 최고 관찰은 decision 모델에는 결정 모양의 문제가 필요하고, 대부분의 작업은 그런 모양이 아니라는 것. 사람들은 2년 동안 채팅 모델에서 참/거짓 같은 답을 뽑으려고 프롬프트를 개조해왔으니 수요는 실재하지만, "하나의 공유 입력에 수백 개의 예/아니오 질문 던지기"는 소프트웨어를 쓰는 다른 방식이다. 나머지 스레드는 가격 구경이다. 출력 토큰이 0이니 질문을 하나 추가할 때마다 거의 공짜이고, 그건 우리가 알던 LLM 가격의 끝이거나 Anthropic과 OpenAI가 한 분기 안에 번들로 넣을 레이어를 선점하는 땅따먹기다.

## Gemini Titanium — 549 points

**549 points** · 254 comments · [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) · [HN discussion](https://news.ycombinator.com/item?id=50921547)

Titanium은 사이버보안 모델이고, 구글 Fairwind 사이버방어 프로그램 안의 새 "Fairwind Beacon" 티어를 통해 검증된 파트너에게 제공된다. 구글은 에이전트를 쓰는 공격자들에 대한 직접 대응이라고 프레이밍한다: "표준 방어로는 더 이상 충분하지 않다." 숫자는 전부 벤더가 돌린 것이다: Chromium의 멀티프로세스 C++ 코드베이스에서 CodeMender 에이전트로 동급 경쟁 모델보다 5배 많은 검증된 취약점(그중 이전에 알려지지 않은 것 140개), 97% 이상의 케이스에서 더 높은 품질의 패치. Wiz의 Red Agent는 370시간 넘는 에이전트 작업이 아무것도 못 찾은 뒤 15분 만에 완전한 인증 우회를 찾았다. Mandiant는 독립 프로그램 하나를 99.05% 바이트 단위로 재구성했고(기존 사이버 모델은 1% 미만), 9대·취약점 37개 테스트 네트워크에서 알려진 모든 권한 상승 경로를 2시간 안에 훑었다. 48시간 접근을 받은 외부 연구자 다섯 명은 제로데이 100개 이상을 보고했다.

이 주장들의 신뢰성이 열린 질문이고, 스레드는 구글이 자기 제품을 벤치마크할 수 있는지보다 더 흥미로운 지점에서 갈린다. 댓글러들은 프레이밍의 비대칭을 짚는다: 구글은 리버스 엔지니어링을 위험하다고 하면서 검증과 "최강의 보안 통제"를 요구하는 파트너 티어로 공격 능력을 판다. Wiz는 이미 Titanium을 프로덕션 펜테스팅 워크플로에 넣는다고 말한다, "스웜 기능"까지 포함해서. 48시간 접근 창에서 제로데이 100개 이상은 올해 가장 성공적인 버그헌팅 결과이거나 중복과 저심각도 발견의 집계다 — 글은 확인된 게 몇 개인지 말하지 않고, 전부 책임 있는 공개 중이라고만 한다.

운영상의 걱정은 글이 다루지 않는 것이다. 이 능력을 가진 프론티어 모델이 검증된 파트너만 쓸 수 있다면, 비공개 티어가 해자가 되고 공개 티어는 따라잡기에 머문다. 랩들이 사실상 우리 나머지가 돌리는 소프트웨어를 누가 테스트할지 정하는 셈이다. Fairwind 프로그램에 대한 새 비판은 아니지만, 5배라는 숫자와 15분 우회가 그걸 구체적으로 만든다.

## AI 공격 툴, 테크 부채에 마진콜을 날리다 — 484 points

**484 points** · 276 comments · [krebsonsecurity.com](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/) · [HN discussion](https://news.ycombinator.com/item?id=50914441)

Brian Krebs의 글은 지금까지 AI 공격 툴링 물결에 대한 최고의 기술적 설명이다. 2026년 7월 GitHub에 나온 ARTEX는 언론 보도 뒤 10월에 내려졌고, 그때까지 코드는 CyberStrikeAI, Cairn 같은 이름의 변종 수십 개로 포크됐다. 이 플랫폼들은 자연어 지시를 받아 에이전트를 띄우고, 알려진 취약점, 패스워드 스프레이, 노출된 자격증명, 커밋 히스토리를 병렬로 훑는다 — 파트너·공급사 포털과 모바일 백엔드까지 포함해서. FBI의 12월 5일 권고는 ARTEX가 "플래그십 애플리케이션보다 보안 주의를 덜 받는 시스템"에 강하다는 디테일을 더한다.

논지는 테크 부채라는 이자 지불이다: 보안 모델은 공격자에게 모든 걸 찔러볼 인력이 없다고 가정했는데, 툴이 그걸 지운다. Risky Business의 Patrick Gray: "지하 세계에는 모든 걸 공격할 만큼의 인력 시간이 없다. AI가 그걸 바꾼다." Krebs가 전 CISA 국장 Chris Krebs를 인용한 것: 중국 범죄 조직이 MSS 요원과 같은 운영 셋업을 쓸 수 있으니 귀속이 얇아진다. 그리고 운영자 품질은 낮다 — Cairn 패널들이 열린 채로 발견됐고, 작업 기록과 에이전트 로직이 평문으로 보였다.

스레드에서 가장 강한 반응은 공세가 아니라 엔드포인트에 관한 것이다. "인터넷을 열려 있고 연결된 상태로 두면서 이런 AI 툴이 공격 표면을 극적으로 넓히는 걸 장기적으로 해결할 방법은 보이지 않는다"고 한 댓글러가 쓰고, 질문 하나로 줄인다: 인터넷 노출을 줄이는 게 유일한 답인가? 그게 마진콜이다. 툴은 시끄럽고 요란해서 탐지가 가능하지만, 누군가 집에 있어서 보고 있을 때만 그렇다 — 그리고 뚫리는 회사들은 마지막 인수 이후 보조 시스템을 확인하지 않은 곳들이다. 이 이야기에 새 취약점 클래스는 없다. 이용 비용이 붕괴해서 소유자 없는 모든 서비스가 부채가 됐을 뿐이다.

## 구글, FTC 합의로 10억 달러 지불하고 학교의 AI 모드 선택 해제 허용 — 458 points

**458 points** · 185 comments · [reuters.com](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/) · [HN discussion](https://news.ycombinator.com/item?id=50921426)

Reuters 페이지와 FTC 보도자료 둘 다 내 fetcher에 아무것도 안 돌아왔으니, 이건 Chalkbeat와 CBS 보도, 그리고 스레드의 소장 인용에서 나온 것이다. 구글은 COPPA 위반 혐의로 기록적인 10억 달러를 내고 합의한다: 13세 미만 사용자에게 명확히 고지하거나 부모 동의를 받지 않고 Gemini를 기본 켜짐으로 둔 건. 그리고 학교가 AI 오버뷰와 다른 AI 기능이 없는 Search 버전을 쓰게 한다. FTC의 Mufarrige: "강력한 신기술과 아이들이 언제 어떻게 상호작용할지는 기술 회사가 아니라 부모가 정한다." 구글의 Chris Phillips는 선택은 학교에 있고 학년별 통제가 있다고 말하면서, 구글은 여전히 Search의 "책임 있게 설계된" AI 기능이 학생에게 도움이 될 수 있다고 믿는다고 쓴다.

벌금이 아니라 기사가 되는 건 맥락이다. 11월 초 구글은 자사 검색엔진을 쓰는 학교가 AI 오버뷰를 포함한 AI 기능을 받아들여야 한다고 했고, 뉴욕시와 LA를 포함한 교육구들은 기능을 직접 끄는 우회로를 썼다. FTC의 조건은 구글이 더 이상 논의 대상이 아니라고 한 걸 되돌려 놓는다: 선택 해제가 이제 우회가 아니라 지원되는 설정이다. 10억 달러는 기사에서 두 번째로 큰 것; 첫 번째는 벤더가 제품과 분리할 수 없다고 우긴 기능이 토글이었다는 사실이다.

한 댓글러의 조언 — 행위자와 제품은 제쳐두고 FTC 소장을 읽어라 — 이 옳은 방법이고, 스레드의 관찰은 가장 악질적인 행동이 AI 기능이 아니라 기본값과 끄기를 거부한 것이었다는 점이다. 스레드에서 아무도 답하지 못하는 질문은 10억 달러가 뭘 사는가다: FTC 보도자료는 어디로 가는지 말하지 않고, 이 행정부의 이전 TikTok 합의금은 워싱턴의 프로젝트로 갔다. 피해자를 지원하지 않는 기록적 벌금은 가격표다.

## 브라우저에서 실시간 렌더링하는 WebGL 2 볼류메트릭 구름 — 413 points

**413 points** · 80 comments · [cloud-lab-lovis.vercel.app](https://cloud-lab-lovis.vercel.app) · [HN discussion](https://news.ycombinator.com/item?id=50917360)

브라우저 데모: WebGL 2 볼류메트릭 구름을 오빗 컨트롤과 드래그 회전으로 실시간. 글도 없고 해설도 없고 그냥 물건만. 댓글들이 리뷰 역할을 한다: 한 패러글라이더 조종사는 적운 물리가 없다고 한다 — 열기 강도 없고, 성장 없고, 소멸 없고 — 타당한 말이고 데모가 주장하는 바와는 무관하다. 다른 댓글러들은 캔버스에서 탭 하나로 돌아간다는 것 자체에 공을 준다.

시뮬레이션이 아니라 렌더링 엽서로 볼 만하다. "왜"가 궁금하면, 스레드의 요지는 볼류메트릭 구름이 셰이더 바운드 문제이고 예술은 레이마치 스텝 수와 노이즈 베이스에 있지 어떤 새 API에 있지 않다는 것. WebGL 2는 멀티패스 FBO로 해낸다; WebGPU면 더 빠르겠지만 대부분 사람이 보게 될 건 폴백 경로다.

## Ask HN: 동료가 바이브코딩한 툴 쓰고 있나? — 408 points

**408 points** · 332 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50908326) · [HN discussion](https://news.ycombinator.com/item?id=50908326)

질문: 바이브코딩한 사내 툴 데모를 몇 달 봤는데 "여기서 다운로드하세요"가 마지막 슬라이드였고, 아무도 남의 툴을 안 쓰는 것 같다. 왜? 스레드의 답들은 꽤 일관돼서 하나의 발견이 된다. 만드는 데는 이제 20분; 동료의 별난 툴을 배우고 그 버릇을 우회하는 게 자기 걸 다시 프롬프트하는 것보다 마찰이 크다. 한 툴즈팀 멤버는 모든 걸 셋으로 나눈다: 자기만 쓰는 툴, 자기만 쓰지만 몇 명에게 알려준 툴, 모두를 위해 만든 툴 — 그리고 세 번째는 힘든 일이라고 한다: 인터페이스, 조합, 문서화. 다른 이들은 다듬기는 여전히 빌드 비용의 몇 배이고 그걸 내는 사람이 적다고 덧붙인다.

결과가 읽을 만한 부분이다. 한 댓글러의 걱정은 공격 표면: 팀당 공유 툴 하나가 아니라 툴 열 개, 각자 누군가의 노트북에 자기 의존성 트리를 달고. 다른 이는 소프트웨어가 제품이기를 멈추고 회의 노트처럼 된다는 것 — 자기가 만들고, 다시 쓸 수도 있고, 공유할 수도 있고, 일주일 뒤엔 아무도 기억 못 하는 것. 가장 흔한 묘사는 "자연선택"이다: 내부 툴 동물원에서 대부분은 죽고 몇 개가 딱 한 사람을 위해 살아남으며, 가치는 필요할 때 재생성해주는 모델을 소유한 쪽에 쌓인다.

열린 질문은 이게 일시적 도입 문제인지 정착 상태인지다. 스레드는 정착 쪽으로 기운다. 툴을 쓰는 비용은 거의 0인데 남의 걸 이해하는 비용은 아니라면, 조직도가 곧 소프트웨어다: 모두가 자기 사본을 갖고, 공유 라이브러리가 만들어야 할 것이었다는 걸 아무도 인정할 필요가 없다.

## 개인정보 및 보안 고지: Health100 개인건강기록 프라이버시 정책 — 402 points

**402 points** · 115 comments · [health100.com](https://www.health100.com/phr_privacy_policy) · [HN discussion](https://news.ycombinator.com/item?id=50910525)

이 이야기는 그대로 올라온 프라이버시 정책이고, HN 스레드가 대신 읽어줬다. 문서는 길고 늘 그렇듯 층을 쌓아 서술한다: 무엇을 수집하는지(식별자, 진단·검사 결과·치료 계획·약물·심박수·혈압·체중, 그리고 생체 정보로 간주될 수 있는 업로드를 포함한 "정신적 또는 신체적 건강 데이터"), 어떻게 쓰는지, 누구와 공유하는지. 사람들이 반응하는 대목은 판매에 관한 부분이다. "귀하의 개인정보와 관련된 판매, 공유 또는 타깃 광고는 귀하가 동의하지 않는 한 수행하지 않습니다" — 그리고 동의하면 "당사는 귀하의 개인정보(민감 개인정보 또는 민감 데이터 포함)의 각 범주를 사용해 귀하에게 타깃 광고를 표시할 수 있습니다." AI 고지는 요즘 이런 모든 정책이 쓰는 표현 그대로다: 커뮤니케이션은 "제3자 공급업체가 제공하며 귀하의 입력으로 훈련되는" AI 서비스나 봇을 통해 처리될 수 있다. 비식별화 또는 집계 데이터는 정책 범위 밖이라고 명시하며 상업적 목적으로 쓰일 수 있다.

댓글러들은 대체로 두 가지를 분명히 한다: 이 앱은 처방전을 받는 데 필수가 아니고, Health100은 CVS Health의 자회사라는 것 — 정책 자체에도 "CVS Health 환자 및 가입자" 전용 항목이 따로 있다. 한 댓글러는 문제를 이렇게 요약한다: 동의하면 데이터로 광고를 팔고 "익명화된" 데이터로 모델을 훈련하는데, 자유 서술 건강기록에서 익명화는 실재하지 않는 개념이다. 또 다른 이: "PHR 서비스를 사용하지 않으려면 동의하지 마십시오"가 동의 모델의 전부이고, 대안이 기록을 아예 갖지 않는 것이라면 광고에 건강 데이터를 쓰는 동의는 의미가 없다.

더 다뤄져야 할 대목은 비식별화 예외 조항이다. 모든 주 프라이버시법은 비식별 데이터를 소비자 통제 밖으로 두는 걸 허용하고, 이 정책은 비식별 또는 집계 정보가 "데이터 분석과 우리 기술·데이터 모델·기타 시스템 개선을 포함하되 이에 국한되지 않는 상업적 목적"에 쓰일 수 있다고 단정한다. 건강 앱이 자유 서술 임상 노트를 안전할 만큼 비식별화할 수 있는지는 어려운 기술 질문이다. 정책은 그 질문에 답하지 않고, 그냥 범주로 선언한다. 그게 2025년부터 2026년까지 업계의 컴플라이언스 전략 전체를 한 문단으로 압축한 것이다.

## 러트닉, 작년 미-한 정상회담 전 삼성에 15% 지분 요구 — 388 points

**388 points** · 382 comments · [ft.com](https://www.ft.com/content/7113f4f7-7e41-493f-be6a-20a53878bc6b) · [HN discussion](https://news.ycombinator.com/item?id=50918608)

FT 기사는 내가 가진 어떤 추출기로도 페이월에 막혀 있어서, 세부는 그걸 받아간 한국 매체들과 스레드에서 나온다. FT는 복수의 소식통을 인용해, 하워드 러트닉 상무장관이 2025년 8월 이재명 대통령의 미-한 정상회담 출국 직전에 전화를 걸어 한국의 3,500억 달러 투자 약속에 더해 삼성전자 지분 15%를 요구했다고 보도했다 — 그 통화에 이 대통령이 여행을 취소할까 고민할 만큼 화가 났고, 트럼프가 이후 러트닉을 질책했으며, 회담은 8월 25일 예정대로 열렸다는 것이다. 서울은 부인했다. 러트닉은 X에서 부인하며 FT에 정정과 사과를 요구했고, 김정관 산업통상자원부 장관이 "완전히 터무니없고 용납할 수 없는 가짜 뉴스"라고 말한 것을 인용했다.

스레드의 반응은 대체로 FT 보도를 사실로 가정하는 쪽으로 균일한데, 그 가정은 반복하기보다 이름 붙여둘 만하다. 진지하게 받아들일 구체적 근거는 타임라인이다: 워싱턴이 칩스법 보조금 대가로 외국 칩 제조사 지분을 검토 중이라는 로이터 보도도 당시 서울이 부인했고, "이건 관례가 아니니 일어나지 않았다"는 식의 부인은 2026년에 별로 좋아 보이지 않는다. 조심할 이유: 익명 소식통 여러 명에게서 나온 단일 출처는 결국 출처 하나이고, 당사자 둘 다 부인하며, 메모는 아무도 내놓지 않았다.

어느 쪽이든 중요한 건 이 이야기가 모델에 대해 시사하는 바다. 정상회담 대가로 한 회사 지분 15%를 요구하는 것은 틱톡 거래, 엔비디아의 대중국 칩 협약, 재무부의 AI 연구소 지분 참여와 같은 논리다: 법률 없이, 개인 통화와 투자 약속으로 집행하는 산업정책. 스레드의 걱정은 러트닉이 요구했다는 게 아니다. 답은 아니었는데도 회담이 열렸다는 것, 즉 지렛대가 비공식적이었다는 것이고, 비공식 지렛대는 설계상 예측 불가능하다.

## AI는 우리가 없이는 일을 못 하게 될 때까지 값이 쌌다 — 371 points

**371 points** · 424 comments · [thepricer.org](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/) · [HN discussion](https://news.ycombinator.com/item?id=50911359)

ThePricer의 글은 가격비교 사이트가 가격비교에 대해 쓴 글이라, 보도가 아니라 타임라인으로 읽어야 한다: 2023년부터 월 20달러, 그리고 계속 조여온다 — 2025년 8월 Anthropic의 Max 주간 한도, 2026년 5월 Gemini의 사용량 계산 전환, 6월 xAI의 SuperGrok 공유 한도, 11월 DeepSeek의 무료 사용 축소, 이번 달 OpenAI의 ChatGPT와 Codex를 하나의 공유 한도로 통합. 구체적 사례: 한 사용자가 12월 15일에 지금은 두 표면 모두에 적용되는 5시간 한도에 걸려 구독을 취소했다. 핵심: "우리는 정확히 얼마를 내는지 안다. 정확히 얼마를 받는지는 모른다." 검토한 네 서비스 중 어디도 주당 토큰 수를 공개하지 않는다.

가장 강한 대목은 글이 인용한 Anthropic 연구다: AI 코딩 어시스턴트를 써본 적 없는 연구자 960명, 400명에 두 달간 Claude Max 제공, 560명은 대조군. 무료 접근이 끝나자 수령자의 31%가 Max를 결제했고 대조군은 14%였으며, 처치군은 실제 데이터 연구 프로젝트를 14% 더 시작했지만 제출 논문의 뚜렷한 증가는 없었다. 양쪽 모두에 깔끔한 증거다: 무료 접근은 두 배 넘는 전환율로 사람들이 새 일을 더 시작하게 만들지만, 그 일이 발표 가능해진다는 것은 보여주지 않는다.

댓글은 논의를 가격 이론으로 바꾼다. "우리가 10달러를 써서 100달러짜리를 만들 수 있다고 생각했을 때 AI는 싸 보였다. 이제 누구나 그걸 5달러에 만들 수 있다는 걸 알면 그리 싸 보이지 않는다." 이게 핵심 전부를 두 문장으로 말한다: 구독은 대체한 것에 비하면 싸고, 모두가 가진 뒤의 가치에 비하면 비싸다. 사용량 한도가 그 증거다 — 공급자가 정액 상품을 용량 제약 상품으로 바꾸는 지점이 바로 거기다. 월 20달러에 바가지는 아무도 안 당한다. 계량기가 공개되지 않은 채 계량기로 옮겨지고 있을 뿐이다.

## Allstate, AI 도구들에게 거의 연속으로 공격당해 — 325 points

**325 points** · 249 comments · [allstate.com](https://www.allstate.com/serviceupdate) · [HN discussion](https://news.ycombinator.com/item?id=50921788)

Allstate의 서비스 업데이트는 12/15자로 CEO 톰 윌슨이 서명한 고객 서한이다: 지난 몇 주간 이 보험사는 "기술 시스템을 침투하거나 무력화하도록 설계된 인공지능 도구들에 거의 연속으로 공격을 받았고", 적극적으로 방어했으며, 그 결과 고객 서비스를 지원하는 운영체제의 롤링 장애가 발생했다. 백업 계획으로 청구를 처리했고, 연체료는 환급했고, 실효된 정책은 복원했고, 손해는 구제했으며, Allstate는 "인공지능의 적절한 규제를 옹호할 것"이라고 한다. 애매한 표현은 FAQ에 있다: "귀하의 민감 정보가 접근되었다고 판단되면, 맞춤형 지원으로 보호를 돕겠습니다." "접근되었다"가 아니다. "만약"이다.

위의 Krebs 글과 나란히 놓으면 윤곽이 분명하다: 표적 안에서 본 ARTEX급 캠페인의 모습이다 — 지속적이고 자동화되어 보조 시스템을 때리고, 피해자가 격리 조치로 멀쩡한 시스템을 내리게 만든다. 그리고 CEO는 자기 회사 신고서가 데이터가 유출됐는지 말하지 않는 상태에서 규제를 위해 대중 정치를 하고 있다. 스레드에서 가장 많이 반복된 말은 모든 대기업이 이걸 겪고 있고 Allstate가 더 투명하게 말하고 있을 뿐이라는 것인데, 아마 맞고, 안심도 되지 않는다: 편지를 받는 사고는 고객 대면 장애까지 간 사고라는 뜻이다.

## AlphaFold Kinome: 세포 내부 배선 지도 그리기 — 323 points

**323 points** · 55 comments · [deepmind.google](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/) · [HN discussion](https://news.ycombinator.com/item?id=50838361)

격차: 알려진 단백질 인산화 부위의 95% 이상에서 어느 키나아제가 인산염을 붙이는지 아무도 모른다. 키나아제는 세포의 스위치고, 키놈은 스위치의 집합이다; 어느 것이 어느 부위에 작용하는지 모르면 배선도가 없다. 표준 실험 경로는 펩타이드 스크리닝인데, 느리고, 인간과 생쥐 키나아제에 편향돼 있고, 전체 길이 단백질이 키나아제 주위에서 실제로 어떻게 접히는지 볼 수 없다.

AlphaFold 3 위에 만든 AlphaFold Kinome은 키나아제, 전체 길이 표적, 보조인자를 3D로 함께 모델링하고 주어진 부위에 대해 인간 세린/트레오닌 활성 키나아제 372개 전체의 순위를 매긴다. DeepMind의 결과: 알려진 키나아제가 평균 상위 12위 안에 드는데, 습식 실험 펩타이드 스크린은 상위 33위다 — 생물학자가 시험해야 할 후보 목록을 3분의 2 줄인 셈이다. 사용하려는 사람에게 가장 중요한 건 신뢰도 장치다: 쌍별 확률에 5단계 부위 신뢰 점수, 신뢰도가 낮은 부위에서는 추측 대신 모델이 기권하며, 낮은 신뢰도는 노이즈 많은 질량분석 검출과 상관한다. 카탈로그화된 인간 부위의 약 80%가 상위 4단계에 있고, Very High 단계에서는 실제 키나아제의 중앙값 순위가 5다.

6개 종에 걸친 1억 5천만 개 예측이 EMBL-EBI와 함께 AlphaFold Database에 공개된다. 분열효모도 포함되는데, 이는 포유류와 10억 년 넘게 갈라진 생물이다 — 모델은 인간과 생쥐 데이터로만 훈련됐고, 3D 인식 화학을 학습했기에 일반화한다. 스레드는 제대로 된 검증을 한다: 인산화 상태 검증은 어렵지만 가능하고, 걱정은 중요한 부위에서 예측이 맞는지이며, 대부분 부위에는 습식 실험 진실값이 없다. 372개 중 중앙값 순위 5는 발견이 아니라 실험 계획 도구다. 그래도 키나아제 연구실이 일주일을 쓰는 방식이 크게 바뀌는 건 맞다.

## Opensky – OpenAI Skydive의 오픈소스 대안 — 315 points

**315 points** · 92 comments · [github.com](https://github.com/saadkamal/opensky) · [HN discussion](https://news.ycombinator.com/item?id=50920909)

Skydive는 어제 프론트페이지에 올라온 OpenAI의 데스크톱 에이전트다(당시 1,651점, 지금 1,688점). Opensky는 MIT 라이선스 클론이다: macOS, Windows, Linux용 데스크톱 에이전트로 음성이나 텍스트를 받아 앱을 열고, 버튼을 가리키고, 클릭하고, 스크롤하고, 창을 넘나들며 타이핑한다. Codex를 통해 ChatGPT에 연결하거나, 화면을 Gemini Live로 스트리밍하거나, Ollama와 Whisper로 오프라인 실행한다 — 비교표에서 화면을 공급업체로 보내지 않는 유일한 구성이다. 버전 0.8.0, 서명 및 공증된 Mac 빌드, Windows 바이너리, AppImage.

스레드의 반응이 흥미로운 부분이다. 한 댓글러는 이틀 만에 커밋 356개라며 사소한 게 아니라고 짚는다 — 진짜 여러 명이 달린 스프린트이고, 건강한 신호이거나 메인테이너가 빨리 머지하는 신호다. 더 큰 질문은 "출시된 제품의 오픈 대안"이 제품의 다음 릴리스와 마주쳐도 살아남느냐다; 이 범주는 흡수되는 관행이 있다. 두 번째 질문은 README가 정직하게 답하는 것이다: 로컬 경로는 직접 돌리는 모델이 필요하고, 로컬 7B와 Gemini Live의 품질 격차가 사람들이 기능을 쓰는지 데모를 보는지 가르는 바로 그 격차다.

## 2026년 전 세계 암호화폐 절도의 83%, 북한 소행 — 310 points

**310 points** · 211 comments · [upi.com](https://www.upi.com/Top_News/World-News/2026/12/16/North-Korea-crypto-theft-2026-83-percent-hacking-Binance/8841797409775/) · [HN discussion](https://news.ycombinator.com/item?id=50916849)

TRM Labs는 12월 7일까지의 암호화폐 절도 총액을 약 90억 달러로 집계하는데, 작년 전체보다 210% 늘었고 그중 74억 달러가 북한 해커 소행이다 — 전 세계 총액의 83%로, 2020년 7%에서 2025년 63%로 올랐다. 한 사건이 대부분을 차지한다: 10월 바이낸스에서 빠져나간 63억 6천만 달러로, FBI는 북한 국영 행위자 소행으로 귀속했고, TRM은 해커들이 온라인 지갑의 송금을 승인하는 시스템을 장악한 뒤 20분 만에 거의 끝났다고 말한다. 바이낸스를 빼도 북한은 약 10억 5천만 달러, 즉 나머지 손실의 40%다. DOJ는 29억 달러 넘게 동결·압수·반환하는 데 도왔다고 한다.

스레드의 첫 질문은 기사가 답하지 않는 것이다: "DPRK가 훔쳤다"와 "북한의 핵·미사일 프로그램을 지원한다" 사이의 사슬이 성립하는지, 아니면 자금이 중국 중개인들을 통해 세탁되는지. 두 번째는 집중도다: 한 거래소의 핫월렛 승인이 20분 거래의 단일 장애점이라면 그건 암호화폐 문제가 아니라 접근제어 문제다. TRM 자체의 경고가 남겨둘 만하다 — 자금이 움직이는 속도 때문에 "동결과 회수에 쓸 수 있는 창이 매우 좁다"는데, 이는 압수 절차가 절도보다 느리다는 점잖은 표현이다.

## Ask HN: 해커 뉴스가 느려지고 있나? — 280 points

**280 points** · 139 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50910683) · [HN discussion](https://news.ycombinator.com/item?id=50910683)

스레드는 며칠째 페이지 이동이 느려진 게 맞는지 묻고, dang이 첫 댓글로 답한다. "맞다, 봇/스크래퍼/크롤러의 새 물결에 맞고 있다. 시간을 좀 내서 들여다보려는 중이다." 그게 전부다. 인터넷 배관으로는 꽤 좋은 사례다 — 모두의 AI 파이프라인이 퍼먹는 그 사이트가, 그 파이프라인들이 퍼먹는 탓에 느려지고 있다. 다른 사람들은 로그아웃 상태로 읽으면 더 빠르다, Firefox가 Chrome보다 Cloudflare 스로틀링을 더 세게 받는다, 어떤 페이지는 가끔 10–15초가 걸린다고 덧붙인다.

스레드 나머지는 사람들이 본 대응책 목록이다. 에이전트를 겨냥한 함정 페이지, 에이전트에게 접근 키를 따려고 게임을 시키는 사이트, 경로에 일부러 Hatetris 서버를 넣자는 제안. 모두가 수렴하는 생각은 옥스퍼드 리뷰 때와 같다. 사람에게 무료로 읽히는 콘텐츠라면 기계에게도 기계 스케일로 무료로 읽히고, 남은 레버는 비용과 지연뿐이다. 대량으로 읽히는 게 비즈니스 모델인 사이트는 이제 도서관이 될지, 요청 제한 걸린 API가 될지 정해야 한다. HN의 답은 20년 동안 "도서관"이었다.

## L[1/2] 시간에 푸는 타원 곡선 이산 로그 — 252 points

**252 points** · 114 comments · [github.com](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) · [HN discussion](https://news.ycombinator.com/item?id=50914594)

칭화대의 Kaiyi Zhang이 오늘 날짜로 올린 37쪽 프리프린트가, 명시적 유한체 위 일반 곡선의 타원 곡선 이산 로그 문제에 대해 두 결과를 주장한다. 정리 1.1은 어떤 절대 상수 $c$에 대한 최악 시간 $L_q[1/2, c]$, 정리 1.2는 $L_q[1/2, \sqrt{12}]$이고 본문에 증명이 붙어 있다. 첫 번째는 이전 릴리스에서 만든 기계의 Lean 4 전체 형식화가 받쳐주고, 두 번째는 3–10절에 수학적 증명이 있지만 특정 함의에 대한 Lean 보충일 뿐 종단간 검증은 없다. 출처 절은 뭐보다 먼저 읽어야 하는 대목이다. "OpenAI Codex가 알고리즘 설계, 수학적 논증, 형식화, 실험, 집필에 크게 기여했다. 이 프리프린트는 주로 AI가 생성했다. 이 버전 기준으로, 사람이 확인하고 이해한 부분은 아직 없다."

정리하면, 아무도 사람이 검증하지 않은 알고리즘이 타원 곡선 암호를 최악의 경우 준지수 시간에 깨뜨릴 수 있다는 주장이다. 그게 사실이고 실용적이라면 ECDSA와 Ed25519가 끝난다 — TLS, SSH 키, 인터넷 대부분의 서명을 떠받치는 기본 요소다. 실용적이지는 않다. $L[1/2, \sqrt{12}]$는 준지수 바운드이고, tptacek이 지적하듯 그 바운드 때문에 실제 곡선을 상대로는 공격이 불가능하며, Pollard's rho와의 교차점은 상상 가능한 어떤 컴퓨팅 양보다도 멀다. 은하 알고리즘이다. 뉴스는 점근적 주장이고, 상수 때문에 달력 위에서는 아무것도 바뀌지 않는다.

스레드가 분위기를 어떤 요약보다 잘 담는다. "매일 해커뉴스를 열 때마다 새롭고 잠재적으로 세상을 뒤집을 발견이 튀어나오는 게 정말 비현실적이다." 몇몇 댓글러는 논문을 진지하게 본다 — 한 명은 전 IACR 편집위원이던 Yu Yu가 공유했다고 짚는데, 그렇지 않으면 AI 슬롭으로 읽힐 글에 어느 정도 신뢰를 준다. Nick Sullivan은 ecdlp.live에 해설을 올려뒀다. 또 다른 사람은 같은 저자의 동반 프리프린트가 이진체에서 다항 시간 이산 로그($O(n^{14})$, 그러면 문제가 P에 들어간다)를 주장한다고 찾아낸다. 정직한 입장은 이렇다. 아무도 읽지 않은 기계 생성 증명이 있고, 다른 정리를 다루는 형식화가 있고, 이제 수학 뉴스의 정상적인 모양은 그런 것이다.

## Anthropic과 OpenAI SDK가 내 Go 바이너리를 75 MB 키웠다 — 243 points

**243 points** · 124 comments · [jo3-l.dev](https://jo3-l.dev/posts/chonky-sdk/) · [HN discussion](https://news.ycombinator.com/item?id=50906767)

불평은 이렇다. 기본적인 LLM 호출만 하는 작은 Go 프로젝트가 100 MB 넘는 바이너리로 컴파일됐고, 그중 75 MB가 두 SDK에서 나왔다. 진단이 이 글의 백미다. Go 링커는 프로그램 어딘가에서 상수가 아닌 메서드 이름으로 런타임 리플렉션을 쓰면 데드 코드 제거를 전역으로 꺼버리는데, 정적 사이트 컴포넌트라면 어디서나 쓰는 표준 라이브러리의 `html/template`이 정확히 그런 짓을 한다. 프로그램이 `openai.Client`와 `anthropic.Client` 타입 값을 들고 있었으니 링커는 한 번도 호출하지 않은 서비스 메서드를 500개쯤 끌어왔다. `html/template`을 빼자 Anthropic SDK는 25 MB에서 8 MB로, OpenAI는 51 MB에서 25 MB로 줄었다.

남은 크기는 SDK 자체의 선택이다. 큰 유니온 타입용 생성 코드, API 표면 하나만 가져올 빌드 태그나 서브패키지가 없는 것, 그리고 글의 곁들이는 한 방 — Anthropic Go SDK는 빌드에 2 GB가 필요하고, 레포 루트에 파일이 너무 많아 README까지 스크롤하는 데 1분이 걸린다. AWS용 Go SDK도 크지만, 기본 기능에 이 정도는 아니다.

스레드의 반박은 실용적이다. 한 댓글러는 두 SDK에 Gemini 등까지 넣은 Go 데스크톱 앱을 배포하면서 다른 레이어에서 덜어내 다운로드 크기를 작게 유지한다고 말한다. 고칠 수 있는 문제라는 것. 아무도 다투지 않는 건 설계 비판이다. Go SDK에 2 GB 빌드가 있으면 안 된다. Go의 모든 것이 API를 import한다고 세상 전체를 함께 내보내지 않는다고 가정하기 때문이다. 호출 한 번에 클라이언트 전체를 import하는 코드를 에이전트가 더 많이 쓰게 될수록 import 비용은 배포 비용이 되고, SDK를 만드는 사람들은 신경 쓸 유인이 없다.

## AI는 효과적인 문제 해결에 관한 수십 년 연구를 무너뜨린다 — 221 points

**221 points** · 95 comments · [fast.ai](https://www.fast.ai/posts/2026-12-09-problem-finding/) · [HN discussion](https://news.ycombinator.com/item?id=50921804)

fast.ai의 주장은 — 연구는 Nathan Cooper의 공으로 — 50년치 연구가 말하는 건 문제 해결의 어려운 부분이 옳은 문제를 찾는 것이고, AI 모델은 끝으로 건너뛰도록 학습된다는 것이다. 제약이 명확한 잘 정의된 문제를 받아 해를 낸다. 고전 인용은 시카고 예술원(Art Institute of Chicago)에서 한 1960년대 Getzels과 Csikszentmihalyi의 연구다. 물체 27개를 주고 한 시간을 준 학생들이 빠른 배치자와 긴 탐험가로 갈렸다. 평론가들은 탐험가의 작업을 더 독창적이라고 평가했고, 5년 뒤 탐험가들이 미술 경력에서 더 성공했다. 가장 빨리 시작한 쪽이 분야를 떠났을 가능성이 가장 컸다.

글은 이어서 분자생물학과 산업디자인에서의 재현 연구를 훑는다. "어느 유전자"를 찾도록 점화된 사람들은 실패한 실험을 돌리고 막히는 반면, "이 변칙을 설명하는 건 무엇인가"로 다루는 사람들은 문제를 다시 쓴다. 주장은 AI가 풀이를 못한다는 게 아니라, 학습 신호가 주어진 문제에 대한 답을 보상한다는 것이고, 그 연구들에서 측정되는 스킬은 어떤 문제가 제기될지를 정하는 스킬이라는 것이다.

스레드의 가장 좋은 반박은, 그 연구들이 AI에 관한 주장을 증명하는 게 아니라 스스로 문제 찾기를 택한 사람들에 관한 것이라는 점이다. 한 댓글러는 모델이 모든 걸 혼자 해야 한다고 가정하면 당연히 옳은 문제를 짚지 못할 것이고, 사람이 프레이밍을 주면 현재 모델들은 파트너로 잘 작동한다고 말한다. 양쪽 다 공정한 독법이 있다. "이걸 풀어"로 학습하면 문제를 찾는 쪽보다 풀어달라는 요청에 답하는 쪽이 선택되고, 사용 패턴이 이 도구를 문제를 찾는 데 쓸지 더 빨리 끝내는 데 쓸지 정할 것이다.

## 스페인 법원, LaLiga 요청대로 Proton에 사이트 차단 명령 — 219 points

**219 points** · 149 comments · [twitter.com](https://twitter.com/ProtonVPN/status/2132843995231666445) · [HN discussion](https://news.ycombinator.com/item?id=50906352)

원문은 Proton 자체 블로그 포스트이고, 꽤 좋은 문서다. 스페인 판사 Antonio Fuentes Bujalance는 LaLiga의 차단 목록을 즉시 적용하라, 아니면 벌금과 형사 절차를 감수하라고 Proton에 명령했고, Proton은 항소 중이다. Proton이 인용한 판결문은 LaLiga가 "무차별 훑기"로 목록을 만들 수 있다고 하고, "이 목록에 오류가 있을 수 있어 보인다"고 인정한다. 판사가 Proton이 처리를 자동화할 수 있는지에 대해 "기술적 확신이 없다"고 한 대목도 있고, 사전 검토 없이 차단 목록을 LaLiga에 맡기는 게 "그리 정통적이지 않을 수 있다"고 인정하며, 입증 책임을 뒤집는다 — "Proton이 특정 요청을 차단하지 않기로 하면, 이유를 증명해서 그렇게 해야 한다." LaLiga 목록에는 자기 로고와 위키미디어 공용 페이지도 들어 있고, Proton은 항목 20만 개짜리 목록이 경기 시작 14분 전에 왔다고 말한다. 항목당 4밀리초다.

타이밍이 이 글에서 가장 치명적인 사실이다. LaLiga는 경기일마다 레퍼런스를 미리 보내겠다고 약속했고, 수신 확인이 붙은 Proton의 항소는 목록이 대개 경기가 끝난 뒤에, 때로는 며칠 뒤에 온다는 걸 보여준다. 겨냥한 방송을 막지 못하는 차단 제도는 검열만 낳는다. 그리고 이 사건은 템플릿이다. 판사는 목록이 정확하다고 판단하지 않았고, Proton이 항목 하나씩 정확하지 않음을 증명해야 한다고 판단했다.

스레드 반응은 예상대로다 — 스포츠 회사들을 DNS에서 잘라내라 — 그리고 배경이 상황을 더 나쁘게 만든다. 2026년 2월 판결이 이미 Proton과 NordVPN에 불법 방송과 연결된 IP를 차단하라고 명령했고, LaLiga는 그 뒤로 계속 동적 목록 요청을 걸어왔다. 이번에 다른 점은 판사가 오류를 볼 만큼 목록을 읽고도 차단 집행을 명령했다는 것이다.

## 아직 섹션에 없는 새 글들

- **[Micron과 Apple, 미국산 메모리로 파트너십 확대](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/)** · 343 points · 140 comments · [apple.com](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) — Apple의 자체 5G 모뎀용 메모리를 Micron의 버지니아주 매너서스 팹에서 사들이는 데 약 85억 달러를 약정했다. Micron 1α 공정의 LPDDR5X, "미국 내 첫 LPDDR5X 생산"이고 2028년에 시작해 2030년 이후까지 이어진다. Micron은 버지니아에 10억 달러를 더 넣고, 주 총투자는 35억 달러를 넘는다. 스레드에서 나오는 진짜 질문은 타임라인 하나다. 2028년은 지금의 메모리 부족에서 너무 멀고, 이 발표는 공급망 승리로 포장한 발주서다.
- **[ZRuby: Zig로 구현한 Ruby](https://github.com/tenderlove/zruby)** · 292 points · 50 comments · [github.com](https://github.com/tenderlove/zruby) — Aaron Patterson의 Zig로 짠 Ruby. Prism 파서, MMTk 가비지 컬렉터, 최적화 컴파일러를 갖춘 레지스터 VM, 그린 스레드, Ractor, RBS 타입 강제, 실험적 C 확장 레이어, 내장 샘플링 프로파일러까지. CRuby 부트스트랩 스위트는 알려진 실패 7개로 통과하고, CI에서는 `ruby/spec` 파일 약 3,790개 중 약 2,970개가 돈다. 지금은 CRuby보다 느리다. 목표는 큰 컴파일 단위의 AOT에 투기적 JIT. ZJIT에 넣기 전에 컴파일러 기법을 만져보려고 시작했다고 말하는데, 로드맵이 README에서 가장 정직한 부분이다. 드문 Ruby 기능을 버리고 속도를 얻는 노골적인 거래다.
- **[Ubiquiti, UniFi Remote와 하드웨어 KVM 공개](https://blog.ui.com/article/introducing-unifi-remote)** · 250 points · 103 comments · [blog.ui.com](https://blog.ui.com/article/introducing-unifi-remote) — UniFi Endpoint를 통한 화면 공유, Site Manager에서 설치한 에이전트로 Mac과 Windows 원격 데스크톱, 부팅이 안 되는 기계를 위한 4K 영상·BIOS 레벨 제어의 PoE 하드웨어 KVM. Network와 Endpoint만 있으면 라이선스가 없다. 댓글은 오픈소스 70달러 대안 JetKVM과 비교하고, PiKVM 클론 이후 KVM-over-IP 쪽이 붐볐다는 걸 짚는다. UniFi의 명분은 이미 랙의 나머지와 묶여 있다는 것이다.
- **[수학의 신화: 황금비](https://plus.maths.org/myths-maths-golden-ratio)** · 212 points · 68 comments · [plus.maths.org](https://plus.maths.org/myths-maths-golden-ratio) — 그레샴 칼리지 강연 정리 글이 파르테논, 피라미드, 사람의 배꼽, 조개 껍데기 같은 주장을 훑고 황금비가 대부분 없다는 걸 찾아낸다. "측정"은 골라낸 것이고, 직사각형은 나중에 그린 것이며, 저자는 수학을 응용하며 지낸 경력에서 φ를 정확히 두 번 만났다고 말한다. 한 댓글러가 공평한 반론을 덧붙인다. 관련된 루트 사각형 계열은 회화 구도에 쓰였으니 신화에도 실천의 알맹이가 있다. 나머지 스레드는 실제로 존재하는 피보나치와 해바라기 나선으로 흘러간다.
- **[병원 폐업은 환자를 더 나은 병원으로 옮겨 사망률을 낮춘다](https://www.aeaweb.org/articles?id=10.1257/aer.20231366)** · 209 points · 126 comments · [aeaweb.org](https://www.aeaweb.org/articles?id=10.1257/aer.20231366) — Chandra, Dalton, Staiger의 AER 논문. 20년 넘는 메디케어 청구 데이터로 환자 3,000만 명 넘게, 진단 5종, 폐업을 자연실험으로 쓴다. 발견: 병원 품질 지표는 사망률과 재입원에 대한 병원의 인과 효과를 10% 미만으로 과대평가하지만, 비용과 재원 기간 효과는 40%에 가깝게 과대평가한다. 평균적으로 폐업은 환자가 더 나은 병원으로 옮겨가면서 사망률을 낮추지만 분산이 크다. 스레드는 주로 해석 이야기다. "품질" 점수는 누구를 받느냐로 병원을 줄 세우는 것이고, 평균 효과는 더 나쁜 병원으로 옮겨가는 환자들을 가린다.
- **[기술 업계는 50년치 소프트웨어 공학 지혜를 버리고 있다](https://slissner.com/posts/has-the-tech-industry-just-gone-mad/)** · 208 points · 181 comments · [slissner.com](https://slissner.com/posts/has-the-tech-industry-just-gone-mad/) — 짧은 선언문. AI가 기계적인 부분을 싸게 만든 건 좋다. 하지만 "기술 부채를 대규모로 고칠 도구가 있다"는 말이 고치는 데가 아니라 더 빨리 내보내는 데 쓰이고 있다. 그리고 "지금 수준에서는 책임 있는 사람 사용자가 길들이지 않으면 엔트로피 기계에 시스템 품질을 망가뜨리게 두는 것이다." 스레드의 반박이 맞다. 30년째 아무도 제대로 된 공학 관행을 따르지 않는다는 소리는 있어 왔고, 글의 소중한 것 목록은 뻔하며, 새로운 건 불평이 아니라 양이 열 배로 늘었다는 것이다.

## 아직 페이지에 남은 것들

200개가 넘는 스토리 중 117개가 이미 아카이브에 있었다. 20점 이상 움직인 것은 단 일곱 개뿐이다 — iOS 제로데이가 2,465점으로 이제 이날의 확실한 선두다 — 그리고 점수가 빠진 것은 하나도 없다. 모든 재등장 항목을 이동량 순으로 아래에 정리했다:

| Story | Last | Dec 16 |
| --- | --- | --- |
| [Apple의 무응답 후 연구자가 iOS 제로데이 공개](https://github.com/lostfnm/hotd0g) | 1,229 (12-15) | 2,465 (+1,236) |
| [OpenPilot 1.0](https://blog.comma.ai/openpilot1.0/) | 208 (12-15) | 1,085 (+877) |
| [LLM 시대의 Go 기여](https://go.dev/blog/llm-era) | 205 (12-15) | 507 (+302) |
| [Ask HN: 점점 멍청해지는 것을 어떻게 멈추나요](https://news.ycombinator.com/item?id=50906074) | 401 (12-15) | 650 (+249) |
| [루프 엔지니어링의 원칙](https://jonathannen.com/principles-of-loop-engineering/) | 461 (12-15) | 579 (+118) |
| [GPT-6.3 Astra는 영상 제작과 3D 모델링에 괴물이다](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) | 883 (12-15) | 939 (+56) |
| [DeepSeek-v4.1-Flash-1214](https://api-docs.deepseek.com/zh-cn/updates/) | 2,309 (12-15) | 2,356 (+47) |
| [Skydive](https://openai.com/index/meet-skydive/) | 1,651 (12-15) | 1,688 (+37) |
| [GitHub Sponsors는 여전히 오픈소스 개발자에게 수천 달러를 지급하지 않는다](https://tadhglewis.dev/github-sponsors-not-paid/) | 1,750 (12-15) | 1,775 (+25) |
| [Arm으로부터 이 사이트를 계속 운영해도 좋다는 허가를 받았다](https://arm.jonpalmisc.com/?date=20261214) | 929 (12-15) | 950 (+21) |
| [의회에 말하라: 오픈 모델에 신분증 검사를 하지 마라](https://osaidefense.org/campaigns/stop-the-trace-act/) | 540 (12-15) | 560 (+20) |
| [MacBook은 입력을 느낄 수 있다: 내장 모션 센서로 키 입력을 읽는다](https://github.com/ds-kimi/keytremor) | 449 (12-15) | 467 (+18) |
| [Gemini Agent](https://gemini.google/overview/agent/) | 615 (12-15) | 632 (+17) |
| [해킹을 당하고 나서 로컬 보안을 더 세심하게 다루게 되었다](https://mrlokans.work/posts/towards-a-more-secure-local-environment/) | 414 (12-15) | 430 (+16) |
| [AI가 인문학과 사회과학 논문으로 관심을 돌릴 때까지 기다려 보라](https://twitter.com/paulg/status/2132515722815316160) | 319 (12-15) | 334 (+15) |
| [애지중지하는 것을 버려라: 네트워크 엣지는 없어져야 한다](https://taggart-tech.com/edge/) | 201 (12-15) | 215 (+14) |
| [Let's Encrypt에서 P-384 인증서를 받는 방법](https://sslboard.com/blog/p384-certificates-lets-encrypt.md/) | 257 (12-15) | 271 (+14) |
| [집이 없다](https://ethanmarcotte.com/wrote/no-home/) | 534 (12-15) | 548 (+14) |
| [외교관들은 세상을 어떻게 보는가](https://asteriskmag.com/issues/15/how-diplomats-see-the-world) | 955 (12-15) | 968 (+13) |
| [Oxide의 기술 리뷰](https://rfd.shared.oxide.computer/rfd/0801) | 499 (12-15) | 511 (+12) |
| [Ask HN: AI 불안감을 어떻게 다루나요?](https://news.ycombinator.com/item?id=50890747) | 665 (12-15) | 676 (+11) |
| [HashiCorp HCP Terraform은 주말이 지나도 여전히 다운 상태](https://status.hashicorp.com) | 709 (12-15) | 720 (+11) |
| [Show HN: Grad – 개발자를 위한 오픈소스 포스트 트레이닝 스택](https://github.com/gradiated/grad) | 218 (12-15) | 228 (+10) |
| [GTA Online 로딩 시간을 70% 줄였다 (2021)](https://nee.lv/2021/02/28/How-I-cut-GTA-Online-loading-times-by-70/) | 406 (12-15) | 415 (+9) |
| [Google Antigravity CLI: 25MB 백그라운드 작업 로그에 약 3.5시간 동안 287GB 기록](https://github.com/google-antigravity/antigravity-cli/issues/1641) | 539 (12-15) | 548 (+9) |
| [NIH 원장, "하바나 신드롬" 연구가 조작되었고 비윤리적이라고 말하다](https://arstechnica.com/health/2026/12/nih-director-says-havana-syndrome-research-was-manipulated-unethical/) | 256 (12-15) | 264 (+8) |
| [프랑스 재무부 정보 시스템에 대한 무단 접근](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/) | 302 (12-15) | 310 (+8) |
| [알고리즘 임금 실험이 간호 업계를 불안정하게 만든다](https://ainowinstitute.org/publications/research/same-gig-different-pay) | 220 (12-15) | 227 (+7) |
| [GPUI Kit 1.0](https://github.com/longbridge/gpui-kit/releases/tag/v1.0.0) | 245 (12-15) | 252 (+7) |
| [Canonical을 떠나 나미비아에서 오픈소스 소프트웨어를 지원할 계획](https://vurt.org/articles/leaving-canonical/) | 615 (12-15) | 622 (+7) |
| [어텐션만으로 정말 충분하다](https://nickalexander.org/attention-really-is-all-you-need.html) | 844 (12-14) | 851 (+7) |
| [iOS와 Android 시뮬레이션](https://peachsim.com/why) | 251 (12-15) | 257 (+6) |
| [Opus와 Sonnet은 스킬에 적힌 규칙을 계속 어긴다](https://ajaychavda.com/blog/turn-off-superpowers-frontier-models) | 303 (12-15) | 309 (+6) |
| [극심한 더위에서 피부를 최대 12°C까지 식혀주는 공학적 직물](https://www.kaust.edu.sa/en/news/engineered-fabric-cools-skin-by-up-to-12-degrees-celsius-in-extreme-heat) | 311 (12-14) | 317 (+6) |
| [암호학 연구자들의 성명](https://cryptography-letter.ai) | 575 (12-14) | 581 (+6) |
| [STOP CSAM 법안을 멈춰라](https://blog.cryptographyengineering.com/2026/12/11/stop-the-stop-csam-act/) | 1,033 (12-14) | 1,039 (+6) |
| [Dario Amodei는 TRACE 법안으로 오픈 LLM을 파괴하려는가?](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants) | 2,099 (12-14) | 2,105 (+6) |
| [OnePlus Pad 2 Pro에서의 네이티브 macOS](https://github.com/yzddmr6/onepluspad-2pro-macos/blob/main/README.en.md) | 217 (12-14) | 222 (+5) |
| [Ask HN: AI를 배우기 위한 기술 서적?](https://news.ycombinator.com/item?id=50854831) | 371 (12-14) | 376 (+5) |
| [Cosmopolitan v5.0](https://github.com/jart/cosmopolitan/releases/tag/5.0.0) | 407 (12-13) | 412 (+5) |
| [Jank가 ClojureNative로 이름을 바꾼다](https://jank-lang.org/blog/2026-12-11-clojurenative/) | 462 (12-13) | 467 (+5) |
| [Ask HN: 2026년 최고의 팟캐스트?](https://news.ycombinator.com/item?id=50876124) | 469 (12-15) | 474 (+5) |
| [GPT-6.3 Astra는 작업당 비용이 약 4분의 1이면서 Claude Fable 5.2에 1점 뒤진다](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) | 525 (12-14) | 530 (+5) |
| [과학 논문에서 보고되지 않은 난수 생성 탐지](https://moreisdifferent.blog/p/detecting-random-number-generator) | 525 (12-14) | 530 (+5) |
| [Claude는 생각을 지어낸 언어로 숨기려 했다. 한 언어학자가 이를 해독하다](https://twitter.com/echinaceous/status/2130878499208724658) | 540 (12-13) | 545 (+5) |
| [새 서버에서의 첫 단계](https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/) | 634 (12-15) | 639 (+5) |
| [혼자 법정에 출두하는 사람들을 위한 민사 법원 안내](https://free.law/justice-initiatives/litigant-portal/) | 206 (12-14) | 210 (+4) |
| [고대 DNA는 중세까지 현대 개 품종의 흔적이 없음을 보여준다](https://arstechnica.com/science/2026/12/europes-dog-breeds-can-be-traced-back-to-the-middle-ages/) | 226 (12-14) | 230 (+4) |
| [더 많은 사람이 해야 할 친절한 일](https://unturnedhovel.bearblog.dev/a-really-kind-thing-more-people-should-do/) | 256 (12-13) | 260 (+4) |
| [글로벌 Azure 장애](https://azure.status.microsoft/en-us/status) | 266 (12-14) | 270 (+4) |
| [orjson의 패치되지 않은 치명적 취약점](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/) | 281 (12-13) | 285 (+4) |
| [미국 사이버보안 기업 Kryptos Logic이 Predator 스파이웨어를 구동한 코드를 제공](https://www.lighthousereports.com/investigation/hidden-exploits/) | 296 (12-15) | 300 (+4) |
| [오픈 웨이트 모델을 위한 결정적 BitTorrent 인포해시](https://github.com/pirateface/pirateface_cli/blob/main/docs/PACKING_SPEC.md) | 320 (12-14) | 324 (+4) |
| [컴파일 시점에 검사되는 메모리 안전 C와 C++](https://safe-c-project.github.io/) | 350 (12-14) | 354 (+4) |
| [Apple의 비밀번호 재설정이 오류 503으로 오프라인이었다](https://iforgot.apple.com/) | 390 (12-14) | 394 (+4) |
| [Show HN: 아이들을 위해 레트로 게임 콘솔을 만들었다](https://simedw.com/2026/12/10/skiva-retro-console/) | 409 (12-14) | 413 (+4) |
| [확장 리만 가설](https://math.mit.edu/~drew/erh/) | 485 (12-14) | 489 (+4) |
| [Claude는 내가 소유한 Kindle 책에서 DRM을 제거한다고 의심하고 스스로 종료했다](https://twitter.com/jcenters/status/2131159012800626885) | 528 (12-14) | 532 (+4) |
| [Portable Markdown – PDF를 대신하는 형식](https://portablemarkdown.com) | 576 (12-14) | 580 (+4) |
| [젊은 시청자들이 AI 제작 콘텐츠에 흥미를 잃고 있다](https://kidscreen.com/2026/05/04/report-young-viewers-are-rapidly-losing-interest-in-ai-made-content/) | 581 (12-15) | 585 (+4) |
| [Gemini Transcribe 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/) | 587 (12-12) | 591 (+4) |
| [사모펀드가 반려동물 진료를 악화시킨다, 수의사와 주인들 말하다](https://www.berkeleyside.org/2026/12/07/private-equity-veterinarian-pet-care) | 616 (12-13) | 620 (+4) |
| [14개의 Windows 제로데이를 공개한 연구자 MSNightmare, 사망한 것으로 전해져](https://blog.projectnightcrawler.dev/posts/2026-12-10-yes-he-is-indeed-gone-and-it-is-difficult-to-process/) | 644 (12-14) | 648 (+4) |
| [최악의 렌터카](http://blog.rongarret.info/2026/12/worst-car-rental-ever.html) | 702 (12-12) | 706 (+4) |
| [당신의 아들은 오픈소스 AI 해커인가?](https://trustmebrocertificateauthority.com/doc/cs/security/2026-12-10-treginaldgibbons-isyoursonanopensourceaihacker.html) | 1,162 (12-14) | 1,166 (+4) |
| [우리가 사는 곳, 그리고 사지 않는 곳](https://wherewelive.bogachev.fr/) | 212 (12-14) | 215 (+3) |
| [Show HN: No Slop UI](https://no-slop-ui.dev/) | 216 (12-15) | 219 (+3) |
| [Rust는 탈중앙화가 필요하다](https://jyn.dev/rust-needs-to-decentralize/) | 260 (12-14) | 263 (+3) |
| [Lean도 멋지지만, Dafny는 들어봤나요?](https://gavinray97.github.io/blog/lean-is-cool-but-have-you-heard-of-dafny) | 268 (12-14) | 271 (+3) |
| [Microsoft 365 서비스 성능 저하](https://status.cloud.microsoft/#2026-12-14) | 319 (12-15) | 322 (+3) |
| [CVE-2026-146431: Dropbear SSH 타이밍 누수로 ECDSA 개인 키 추출 가능](https://nvd.nist.gov/vuln/detail/cve-2026-146431) | 330 (12-15) | 333 (+3) |
| [PWA 설치가 훨씬 쉬워졌다](https://blogs.windows.com/msedgedev/2026/12/10/making-the-web-a-better-place-to-discover-and-install-apps/) | 332 (12-14) | 335 (+3) |
| [TRACE 법안에 대한 메모](https://neilmacintyre.com/posts/trace-act/) | 350 (12-13) | 353 (+3) |
| [TableTop-Beamer: 탁상 보드게임을 위한 분위기 프로젝션 매핑](https://github.com/McFredward/TableTop-Beamer) | 413 (12-14) | 416 (+3) |
| [SØPHIA Android 앱은 WiFi와 블루투스로 잠복 경찰차를 찾아낼 수 있다](https://www.thedrive.com/news/your-phone-can-spot-undercover-cop-cars-for-you-using-wifi-and-bluetooth) | 450 (12-15) | 453 (+3) |
| [전 세계 여권, 비자, 이민 시스템 침해](https://eaton-works.com/2026/12/10/god-mode-at-the-border/) | 517 (12-13) | 520 (+3) |
| [Vulkan 1.4를 지원하는 M4 Mac용 Linux; M5 출시 임박; Gravity Linux 릴리스](https://gravitylinux.org/blog/m4-release/) | 662 (12-15) | 665 (+3) |
| [Ask HN: 무엇에 낙관적인가요?](https://news.ycombinator.com/item?id=50872798) | 702 (12-15) | 705 (+3) |
| [알츠하이머 논문에서 재사용된 이미지를 발견했다](https://science.caseyhandmer.com/alzheimers/) | 769 (12-15) | 772 (+3) |
| [검색 밀수: AI는 자기 주장을 입증하려고 연구를 조작한다](https://www.danshapiro.com/blog/2026/12/search-smuggling/) | 786 (12-15) | 789 (+3) |
| [미국 정부와 최첨단 AI 연구소들이 오픈 웨이트 AI 모델을 없애려는 음모를 꾸미나?](https://twitter.com/franzbruckhoff/status/2130839147124519241) | 984 (12-14) | 987 (+3) |
| [Evangelion UI](https://www.ff.bio/ui/evangelion) | 1,084 (12-15) | 1,087 (+3) |
| [OpenAI, 매출 증가율이 크게 둔화된 것으로 전해져](https://www.wsj.com/tech/ai/openai-financials-show-just-how-much-it-has-riding-on-new-model-launches-e6b6ac98) | 214 (12-14) | 216 (+2) |
| [대규모 진화 전략: 강화학습을 넘어선 LLM 파인튜닝](https://arxiv.org/abs/2509.24372) | 229 (12-14) | 231 (+2) |
| [Show HN: P2P "인터넷" 만들기](https://github.com/plainprince/pwb) | 234 (12-14) | 236 (+2) |
| [Home Assistant 2026.12.2의 치명적 보안 업데이트](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/) | 284 (12-14) | 286 (+2) |
| [Seagate, 내년 HDD 공급 물량 전부 매진 후 수요 테스트를 위해 가격 인상](https://www.tomshardware.com/pc-components/hdds/seagate-has-sold-out-all-of-next-years-hdd-supply-keeps-raising-prices-to-test-demand-and-still-hasnt-hit-a-price-ceiling-margins-surge-from-20-percent-to-60-percent-amid-14-quarter-shortage) | 292 (12-15) | 294 (+2) |
| [AI는 15일마다 공용 인터넷에 해당하는 분량을 쓴다](https://www.sid.ai/research/llm-output-vs-human-text) | 450 (12-15) | 452 (+2) |
| [Ask HN: 좋아하는 마이너 장르 책은?](https://news.ycombinator.com/item?id=50865757) | 494 (12-15) | 496 (+2) |
| [고양이 쓰다듬기 시뮬레이터](https://pet-the-cat.pages.dev/) | 549 (12-15) | 551 (+2) |
| [AI 에이전트, 303개 모니터의 키로 HDMI HDCP 2.x 암호화를 깨다](https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/) | 702 (12-15) | 704 (+2) |
| [GitLab, 모든 인스턴스에 프롬프트 인젝션을 푸시하다](https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/) | 782 (12-15) | 784 (+2) |
| [전자기 결함 주입으로 스마트홈 기기 펌웨어 추출하기](https://github.com/vegantransistor/BoschSmartHome/blob/main/P2/README.md) | 210 (12-15) | 211 (+1) |
| [Artex: AI 자율 침투 테스트 시스템](https://github.com/BaaRai/ARTEX) | 216 (12-15) | 217 (+1) |
| [Crush v1.0](https://github.com/charmbracelet/crush/releases/tag/v1.0.0) | 264 (12-13) | 265 (+1) |
| [Radius](https://earendil.com/posts/radius/) | 321 (12-13) | 322 (+1) |
| [Grafana, 옵저버빌리티를 위한 오픈 웨이트 모델 공개](https://grafana.com/press/2026/12/10/grafana-labs-introduces-specialized-open-weight-and-decision-models/) | 353 (12-13) | 354 (+1) |
| [코드 시각화는 큰 도움이 된다](https://www.robimoller.com/blog/article/2026/12/visualizing-code-helps-a-lot) | 375 (12-15) | 376 (+1) |
| [Ask HN: 무엇을 하고 계신가요? (2026년 12월)](https://news.ycombinator.com/item?id=50880426) | 378 (12-15) | 379 (+1) |
| [MediaTek AP 드라이버: WPA2/WPA3 인증 우회, SAE 키 복구, 인증 전 DoS 등](https://www.openwall.com/lists/oss-security/2026/12/12/5) | 401 (12-14) | 402 (+1) |
| [취약점 홍수는 40년의 기술 부채다 [pdf]](https://spaf.cerias.purdue.edu/pers/Spafford-DontBlameTheAuditor-preprint.pdf) | 409 (12-15) | 410 (+1) |
| [HashiCorp, 침해 사고 후 44시간째 업데이트가 없다](https://twitter.com/GergelyOrosz/status/2131369752366821563) | 410 (12-15) | 411 (+1) |
| [오래된 Echo Dot과 대화해서 고향을 144km² 오픈 월드로 만들었다](https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/) | 419 (12-15) | 420 (+1) |
| [사라져가는 화이트 크리스마스](https://www.adriankrebs.ch/blog/white-christmas/) | 480 (12-15) | 481 (+1) |
| [Apple Store 구독 체험 신청](https://consumerrights.wiki/w/Apple_Store_subscription_trial_sign-ups) | 492 (12-14) | 493 (+1) |
| [Qwen-SVG](https://github.com/QwenLM/Qwen-SVG) | 766 (12-14) | 767 (+1) |
| [OpenFace – 오픈소스 AI 모델을 위한 영구 아카이브](https://openface.co/) | 1,010 (12-15) | 1,011 (+1) |
| [게임 속 차량 프로그래밍](https://wassimulator.com/blog/programming-vehicles-in-games) | 211 (12-15) | 211 (+0) |
| [사전 학습 데이터는 정렬 이탈에 큰 역할을 할 수 있다](https://alignment.anthropic.com/2026/pretraining-misalignment/) | 251 (12-12) | 251 (+0) |
| [Google Fi, 두 번째 5G 네트워크로 Verizon 추가](https://blog.google/products-and-platforms/products/google-fi-wireless/super-network/) | 278 (12-15) | 278 (+0) |
| [Acorn Computers 공동 창업자 Chris Curry, 80세로 별세](https://www.bbc.co.uk/news/articles/cw62p1pevy79o) | 289 (12-14) | 289 (+0) |
| [Don McLean 별세](https://apnews.com/article/don-mclean-dead-american-pie-095dd9178ebf867f1994e44b65100dfa) | 300 (12-14) | 300 (+0) |
| [HDCP 2.x 깨기 – 1부: 펌웨어 속의 키](https://binary.ninja/2026/12/10/breaking-hdcp-2x-keys-in-the-firmware.html) | 387 (12-14) | 387 (+0) |
| [IBM, HashiCorp 사건 관련 소통 금지](https://twitter.com/GergelyOrosz/status/2131474363119800642) | 468 (12-15) | 468 (+0) |
| [넷북을 돌려주세요](https://jetgirl.art/bring-back-netbooks-please/) | 606 (12-14) | 606 (+0) |
| [abc 추측 [pdf]](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) | 634 (12-15) | 634 (+0) |
| [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | 1,777 (12-15) | 1,777 (+0) |

## 스루라인

오늘의 이야기 중 셋은 접근에 관한 같은 이야기이고, 각각 문을 다른 곳에서 찾아낸다. Anna's Archive는 법정에서 진 게 아니다. 서버를 잃었고, 비상 계획이라던 게 PGP 키와 "그 이름 쓰지 말라"는 메모 한 장이었다는 게 드러났다. Proton은 판사가 오류가 있다고 인정한 목록을 차단하라는 말을 듣는다 — 막으려던 매치가 이미 지나고 나서 도착하는 목록이다. 그리고 반대 진영이 인용하는 TRACE Act는 모델을 내려받기 앞에 등록 양식을 붙이려 한다. 이 스택에서 국가가 사용자를 셀 수 있는 단 한 자리다. 세 경우 모두 배분되는 건 누가 무엇을 봐도 되는지이고, 세 경우 모두 그 기제는 아무도 이유를 대지 않아도 되는 목록이다.

두 번째 줄기는 비용이고, 양쪽으로 동시에 움직인다. Gemini Decision 2는 출력을 0으로, 입력을 백만 토큰당 10센트로 매긴다. 결정 계층은 상품이고 마진은 하네스에 있다는 말이다. Krebs와 Allstate는 반대편이다: 네트워크를 찌져보는 비용이 무너졌고, 남은 건 아무도 그럴 시간이 없다고 가정하던 모든 시스템이다. "AI는 우리가 없으면 일을 못 하게 될 때까지 싸구려였다"가 소비자 쪽 버전이다 — 가격표는 여전히 $20라고 말하고, 한도는 더 적게 준다고 말하고, ChatGPT와 Codex 사이의 공유는 용량이 언제나 진짜 상품이었다고 말한다. 한편 LLM SDK 두 개를 넣은 Go 바이너리는 100 MB다. 그래서 "싸다"와 "공짜다"는 시스템이 아니라 청구서에 관한 주장이다.

세 번째 줄기는 검증이고, 이제 주장과 사실 사이에 남은 건 그것뿐이다. Rtings는 TV가 문제가 아니라 테스트를 고치는 걸 잡아냈고, 펌웨어 업데이트 하나와 함께 코드명이 "특정 테스트 환경에서만 작동하도록 설계된 기능을 의미하지는 않는다"는 성명을 받아냈다. AI가 만든 프리프린트 하나는 타원곡선 이산로그를 깼다고 주장하면서, 어느 부분도 사람이 검증과 이해를 동시에 한 적이 없다고 대놓고 말한다. 스레드에서 나온 가장 좋은 답은 그 상한이 은하 규모라는 것 — 즉 네 TLS 키가 아니라 논문에 관한 뉴스다. AlphaFold Kinome은 좋은 쪽의 모범 사례다: 자기 유보를 직접 공개한다. 신뢰도 점수가 모르는 때를 알려 주고, 1억 5천만 개 예측 목록을 쓸 만하게 만드는 게 바로 그 기능이다.

페이지 전체 밑에 깔린 건 동의 모델이다. Health100의 정책은 "민감한 개인정보" — 진단명과 심박수 — 를 기반으로 한 광고에 참여하도록 해 주고, 비식별화 데이터는 적용 범위 밖에 통째로 둔다. 제시된 대안은 "PHR Services를 사용하지 마십시오"다. Allstate는 데이터가 접근됐는지에 대한 FAQ 답을 "만약"으로 시작해 놓았다. 유럽 판사는 목록에 오류가 있을 수 있다는 이유로 심사를 VPN 업체에 맡긴다. 어느 것도 범죄가 아니다. 전부 약관이고, 이 페이지가 교실에서, GitHub 스레드에서, 의회에 보낸 공개서한에서 은근히 던지는 질문은 누가 그걸 쓸 권리가 있느냐다.
