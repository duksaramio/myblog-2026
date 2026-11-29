---
title: "해커 뉴스 프런트 페이지 라운드업 — 2026년 11월 29일"
pubDate: 2026-11-29
description: "Gmail이 외부 주소의 Send-as를 없애고, Google은 커스텀 에이전트에 4배 할당량을 매기고, PocketBase는 GitHub를 떠났으며, 작동하는 1유로짜리 이메일 받은편지함은 EU에서 합법적으로 팔 수 없다."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "ko"
---

PST 13:00에 랭킹 500개 id 전체를 스캔했더니 125개 스토리가 200점을 넘겼다. 그중 108개는 어제 글에서 다룬 것과 같은 스토리다 — 페이지 상단은 얼어붙어 있고 움직임은 전부 중간에 있다. 새로운 건 17개다.

오늘 프런트 페이지의 주제는 임대료다. 아파트 임대료가 아니라, 이미 쓰고 있는 배관에 붙는 임대료다. Gmail은 자기 도메인을 두고 돈 안 내는 계정으로 메일을 보내게 해주던 기능을 끝낸다. Google은 코딩 에이전트를 자기 서브 에이전트에 붙이면 할당량을 네 배로 매긴다. PocketBase는 저장소를 챙겨 GitHub를 떠났다. 1인 Ghost 호스팅 업체가 1유로짜리 이메일 받은편지함을 만들어 실제로 작동하고 mail-tester에서 10/10을 받았는데도, EU 법이 이메일을 전화망으로 규정한 탓에 합법적으로 팔 수 없다. 서로 다른 제품 넷, 서로 다른 주인 넷, 메시지는 하나: 값싼 상호운용 계층이 닫히고 있다.

페이지의 나머지 절반은 좋은 인터넷이고, 전부 비즈니스 모델 없는 개인들이 만든 것이다. SFO의 실시간 3D 모델. 쓰레기 수거함에서 건져낸 Kmart 매장 내 테이프. 카운터스트라이크 서핑의 물리. 1985년에 컴퓨터가 너무 재미있어서 사람에게 좋을 리 없다고 투덜대던 파인만.

## Show HN: SFO의 작은 실시간 복제판 — 573 points

**573 points** · 175 comments · [tinysfo.com](https://tinysfo.com/) · [HN discussion](https://news.ycombinator.com/item?id=50681616)

엘리엇 허턴스타인이 샌프란시스코 국제공항의 작은 실시간 모델을 만들었다. 항공기, 열차, 관제, 활주로 조명까지. 데이터 소스는 전부 실제다 — 항공기는 adsb.fi, 항공편은 flysfo.com, ATIS는 atis.info, 활주로 조명은 FAA의 NASR 데이터베이스, BART는 BART API, Caltrain은 GTFS 시간표. 출처 표기의 정직함을 눈여겨볼 만하다. Caltrain 위치는 "실시간 추적이 아니라 추정 위치"라고 적혀 있다. 그렇게 라벨을 붙이는 곳은 거의 없다.

댓글창은 늘 그렇듯 각자 자기 버전을 만든 사람들이 몰려드는 Show HN의 장이다 — 한 댓글러는 Opus 5.5로 반나절 만에 PDX 클론을 바이브코딩해서 "네 것만큼 예쁘진 않다"고 했다. 이게 이제 주말 프로젝트의 기본 기대치다: 데이터 피드 여덟 개를 물린 실시간 지도 매시업을 혼자 만들어내고, 작동 여부가 아니라 미관으로 평가받는 것. 어떤 댓글러는 네 살배기가 노트북을 손에서 빼앗아 갔다고 한다. 장난감이 받을 수 있는 최고의 칭찬이다.

실질적인 비판은 하나인데, 그게 맞는 지적이다. 한 댓글러가 덜레스로 가는 United 599편이 A380으로 렌더링된 걸 잡아냈다. 미국 항공사 중에 A380을 운용하는 곳은 없고, 실제 기종은 787이다. 모든 실시간 데이터 시각화는 자기 피드와 기종 매핑 테이블의 실패 모드를 물려받는데, 이런 걸 만드는 사람 중에 기종 개연성을 검증하는 사람은 없다. 이 장르에는 이제 패턴도 있다. smallsf.com과 isometricsf.com이 같은 2주 안에 나왔다. 베이 에어리어는 바로 이런 프로젝트의 캔버스가 됐다. 아마 데이터가 공개돼 있고 관객이 이 웹사이트에 있기 때문일 것이다.

## Gmail "Send as" 기능, 2027년 1월 종료 — 563 points

**563 points** · 301 comments · [emailfa.st](https://emailfa.st/blog/gmail-send-as-ending-cloudflare-email-routing) · [HN discussion](https://news.ycombinator.com/item?id=50681509)

Google은 자기가 호스팅하지 않는 주소에 대해 Gmail에서 세 가지를 없앤다: 외부 주소의 "Send as", Gmailify, 다른 계정에서 POP으로 가져오기. Gmail로 *들어오는* 전달은 계속 작동한다. Gmail로 *접속하는* IMAP/POP은 계속 작동한다. Gmail 및 Workspace 자체 주소의 Send-as도 계속 작동한다. 지원 페이지(문서 17101213)는 네 문장짜리다.

죽는 건 아주 흔한 특정 구조다: Cloudflare Email Routing에 도메인을 두고 캐치올로 Gmail에 전달하고, "Send as" 항목을 넣어 답장이 `you@yourdomain.com`에서 나가게 하는 구성. 이 조합은 비용이 0달러이고 10년 동안 표준적인 저가 셋업이었다. 1월부터 답장은 당신의 `@gmail.com` 주소에서 나가게 되고, 업무용으로 도메인을 쓰는 사람에게는 셋업이 죽은 것이다. Tom Baker의 글은 네 가지 대안을 짚는다: 데스크톱 메일 클라이언트에서 Cloudflare Email Sending을 통한 SMTP, 도메인을 제대로 된 메일박스 호스트로 옮기기, 또는 자기 Cloudflare 계정 안에서 돌아가는 받은편지함. 읽어볼 만한 함정도 지적한다: 각 경로의 발신자 인증과 전달률 결과다.

댓글 스레드는 대규모 이주 사건이다. 20년 된 Gmail 사용자가 2004년에 받은 원래의 환영 메일을 올리며 드디어 Thunderbird를 설치한다고 했다. 여러 명이 Microsoft 365 테넌트 가격을 알아보고 있다. Microsoft보다 Google을 더 싫어하기 때문인데, 2026년에 읽을 줄 몰랐던 문장이다. 다른 이들은 Fastmail이 몇 년째 문제없었다고 지적한다. 흥미로운 건 Google에게 이게 필요하다는 논변이 없다는 점이다: Gmailify와 POP 가져오기가 유지보수 부담이었던 건 맞지만, 검증된 외부 주소의 "Send as"는 비용 문제가 아니라 스팸 통제 문제다. 가장 싼 해법은 주기적 재검증을 요구하는 것이지 기능을 삭제하는 게 아니다. Google은 무료 사용자를 Workspace로 옮기는 쪽을 택했다.

## Gemini 쓰다가 Google 계정 정지 — 542 points

**542 points** · 344 comments · [twitter.com](https://twitter.com/complex_maths/status/2126864616538165581) · [HN discussion](https://news.ycombinator.com/item?id=50687973)

원문은 Google 계정이 정지된 사람의 글을 인용한 트윗이고, 수학자의 반응이 붙어 있다: 20년치 Gmail, 가족 공유, 수입, 그리고 "그게 정지되면 파국적인 사건일 것"이라는 말. 그는 Google이 Gemini 관련 정지의 피해 범위를 제한하고, 무엇이 허용되고 아닌지 정의하고, 탐지를 덜 예민하게 만들기를 바란다.

그다음 정정이 나왔고, 그게 진짜 이야기다. 정지된 본인이 말하길 원인은 한동안 계정을 안 쓴 것과 선물 체험 기간 활성화가 겹쳐 사기 의심 신호를 건드린 것이라 했다 — "내 Antigravity 제품 사용과 직접적인 관련은 없다", "Google 계정으로 Antigravity를 쓰는 건 완전히 안전하다." 즉 AI 정책 위반 정지가 아니었다. Google이 가진 가장 오래된 실패 모드였다: 휴면 계정에 결제 이벤트, 자동 사기 분류기, 그리고 루프 안에 사람이 없음.

그래서 542점은 덜이 아니라 더 문제다. 그 스레드에서 정정을 믿은 사람은 없다. 정정이 중요하지 않기 때문이다. 계정은 곧 신원이다: 이메일, 사진, 전화번호, 결제, 앱 구매, 그리고 점점 더 나머지 모든 것의 인증 계층. 사기 휴리스틱이 그 전부를 꺼버릴 수 있고, 이의 제기 경로도 SLA도 없고, 유일하게 믿을 만한 해결책이 소셜 미디어에서 목소리를 크게 내는 것인 시스템은 한 사람의 삶에서 단일 장애점이 될 자격이 없다. 링크된 2022년 NYT 기사 — 경찰 신고서가 있는데도 아버지의 사업 계정이 정지된 사건 — 가 대조군이다. 그건 끝내 해결되지 않았다.

## Antigravity, 자기 커스텀 에이전트에 4배 할당량 부과 — 537 points

**537 points** · 273 comments · [github.com](https://github.com/google-antigravity/antigravity-cli/issues/1890) · [HN discussion](https://news.ycombinator.com/item?id=50686688)

Google의 Antigravity CLI 저장소에 올라온 버그 리포트: `agy acp --agent <custom-agent>`를 실행하면 1.5.17에서 1.5.16 대비 토큰당 Gemini 할당량을 네 배 소모한다. 이슈에는 `billing/quota`와 `regression` 라벨이 붙어 있고, 저장소에는 열린 이슈가 1,300개다.

댓글은 빠르게 격해지는데, 주로 한 가지 관찰에 힘입어서다: 배수는 *모든* 이름 붙은 서브 에이전트에 적용되고, 사용자가 직접 쓴 것도 포함되며, 최소 한 댓글러는 Google 메인테이너가 그게 의도된 동작이라고 말했다고 전한다. 다른 댓글러는 시스템 프롬프트에 자기들이 싫어하는 트리거 단어가 들어 있으면 Antigravity가 HTTP 429를 돌려준다고 보고한다. 요청은 고정하고 프롬프트만 바꿔 검증했다고 한다. 그 사이 Mistral은 바이브코딩 크레딧을 서드파티 하네스에서 쓰지 못하게 정책을 바꿨다. 패턴은 일관된다: 모델은 상품이고 하네스가 제품이며, 이제 모든 벤더가 상호운용성을 가격으로 밀어내면서 형식상 그것을 가능하게 하는 프로토콜은 내놓고 있다.

Gmail의 Send-as와 Convex가 집으로 전화하는 스킬을 내놓은 것과 같은 수법이다. Agent Context Protocol은 어떤 클라이언트든 어떤 에이전트든 돌릴 수 있게 하려고 존재한다. "어떤 클라이언트든"이라는 절반에 4배 할증을 붙이면 프로토콜은 장식이 된다. 이런 CLI 위에서 커스텀 에이전트로 뭔가 만들고 있다면, 청구서의 할당량 줄이 곧 정책 문서이고, 그건 패치 릴리스 하나로 바뀔 수 있다.

## 무슨 일이 벌어지고 있는지 이해하는 것의 중요성 — 526 points

**526 points** · 396 comments · [blog.jsbarretto.com](https://blog.jsbarretto.com/post/understanding) · [HN discussion](https://news.ycombinator.com/item?id=50682381)

한 테크 리드가 엔지니어들에게 던지는 호소문이다. 사간이 "거의 아무도 기술을 이해하지 못하도록 세상을 꾸며놨다"고 한 말로 시작한다. 저자는 방금 큰 프로젝트 책임을 맡았고, 자기보다 몇 년 앞선 엔지니어부터 갓 졸업한 신입까지 멘토링한다. 코드베이스는 그들 모두보다 오래됐고, 문서도 없고, 모든 추상화 계층을 가로지른다. 그의 주장은 이렇다. 왜 돌아가는지 설명하지 못하면서 배포만 할 줄 아는 엔지니어는 복리로 불어나는 부채다.

이 장르는 대부분 별로다. 이 글은 그중 낫다. 작가가 이 장르가 보통 숨기는 걸 인정하기 때문이다. 자기 주니어들이 시스템을 배우는 건지 도구를 배우는 건지 아직 자기도 모르고, 자기 확신은 증거가 아니라는 것. 불편한 대목은 AI 이야기다. 생산성으로 가는 빠른 길이 모델에게 물어보는 것이라면, 이해로 가는 느린 길은 관리자가 분기 압박에 맞서 일부러 지켜줘야 한다. 그는 방법을 갖고 있지 않다. 본인이 그렇게 말한다.

댓글창이 본문보다 값어치 있다. 그리고 깔끔하게 갈린다. 한쪽은 논지를 가장 날카롭게 요약한다. "우리는 주민들이 고칠 수 없을 만큼 복잡한 세상을 만들고 있다." FAA 지상 정지, 델타 장애, 마이크로소프트의 일상적인 다운타임을 근거로 들고, 1909년에 나온 E. M. 포스터의 *The Machine Stops*를 인용한다. 그 책이 이 모든 걸 예측했다면서. 다른 쪽은 재탕이라고 한다. 메모리를 직접 관리해본 적 없는 자바스크립트 개발자, 스택오버플로에서 복붙하는 개발자, 자바, 컴파일러 자체에도 같은 공포가 있었다고. 그리고 지금 살아 있는 최고의 엔지니어 중 일부가 그 "열등한" 세대에서 나왔다고 지적한다. 둘 다 서로 다른 것에 대해 맞다. 이 공포는 오래됐고, 이번엔 타이핑이 아니라 이해를 도구가 대신하고 있다.

## K마트 고객 여러분 — 473 points

**473 points** · 142 comments · [attentionshoppers.net](https://www.attentionshoppers.net/) · [HN discussion](https://news.ycombinator.com/item?id=50684400)

맥스웰 홀리오크-허쉬는 K마트 매장 배경음악 테이프(1973~1992)를 재생하는 사이트를 만들었다. 캘리포니아 호손의 테이프-아톤이 월 1개씩 K마트에 임대했고, 매장 안내방송으로 하루 종일 틀었다. 1991년 12월부터는 오하이오 그린빌의 타워 사운드 & 커뮤니케이션스에서 공급했다. 1989년부터 1999년까지 K마트에서 일한 마크 데이비스라는 직원이 대부분을 쓰레기통에서 건져 인터넷 아카이브에 올렸다. 사이트는 archive.org에서 바로 스트리밍하고, "Blue Light Special" 버튼을 누르면 아무 테이프의 아무 지점으로 이동한다.

이건 프런트페이지에서 제일 좋은 글인데 논지가 없다. 취향과 작동하는 집중력을 갖춘 한 사람이, 직원 한 명이 이건 쓰레기통에 갈 게 아니라고 판단해서 남긴 아카이브를 보여줄 뿐이다. AI 없고, 뉴스레터 없고, 성장 루프도 없다. 댓글에서 누군가 이 테이프들이 보즈 오브 캐나다의 *Societas X Tape* 샘플링 원본이라고 확인했다. 이 스레드에 딱 맞는 집착 수준이다.

최고의 댓글은 서른 살이 단 것이다. 요즘 매장 음악은 A/B 테스트를 거친다고 짚는다. 프로모션 전 차임벨, 업셀을 최대화하는 BPM. 반면 이 테이프들은 취향과 "쇼핑을 즐겁게 만드는 것"에 대한 막연한 감각으로 짜였다고. 그는 그게 손실이라고 한다. 맞다. 그리고 K마트 테이프가 대조군이다. 아직 자기 고객을 계측하지 않던 회사의 소리. 덧붙여, 플레이어의 카세트 릴이 반대 방향으로 돈다. 스레드 절반이 그걸 보고 나서 못 본 척을 못 한다.

## 서류가 완벽했는데 ICE에 체포된 과학자 — 425 points

**425 points** · 393 comments · [science.org](https://www.science.org/content/article/enormous-fear-scientist-shares-arrest-ice-despite-pristine-paper-trail) · [HN discussion](https://news.ycombinator.com/item?id=50686093)

화학자 디 리우는 2011년 박사 과정을 위해 미국에 왔고, 피닉스 공항에서 사복 ICE 요원들에게 체포돼 이민 절차로 넘겨졌다. 소속 기관은 H-1B 갱신을 몇 달이나 미리 신청해뒀고 영주권 절차도 시작한 상태였다. 처리 기간이 원래 비자의 2025년 12월 만료일을 넘겼다. 그는 갱신이 계류 중일 때 적용되는 240일 자동 연장 안에 있었다. 댓글창이 정확히 설명하는 그 연장이고, 이 사건의 전부다.

그 기간에 영주권 청원이 기각됐고, ICE가 이민 법원에 낸 증거 진술서는 승인된 I-140에 "자동 취소(automatic revocation)"가 찍혔다고 서술했다. *Science*지는 2025년 이후 ICE에 체포된 학자가 최소 7명 더 있다고 보도한다. 기사의 프레임, 즉 "흠 잡을 데 없는 서류 이력"이 핵심이다. 모든 규칙을 지켰고, 신분이 자기 눈에 보이지도 않고 손댈 수도 없는 행정 대기열에 달려 있었고, 달력이 끝나자 도망자로 취급된 사람.

정치 얘기는 건너뛰고 읽어라. 실험실을 운영하는 사람이라면 여기에 도메인 논리가 있다. 이 나라의 벤치 작업은 정확히 이 비자로 온 외국인 박사후연구원 위에서 돌아간다. 실패 방식은 사기나 초과 체류가 아니다. 판정 적체가 고정된 만료일과 충돌하고, 거기에 여행 한 번이 더해져 데이터베이스만 들여다보고 재량은 없는 담당관 앞에 서게 되는 것. 댓글이 두 가지를 보탠다. 이것 때문에 사람들이 미국 오퍼를 거절한다는 것, 그리고 단속 신호는 정정보다 빨리 퍼진다는 것. 체포는 그 사람에 대한 사실이고, 기각은 — 온다 해도 — 각주다.

## PocketBase, GitHub를 떠나다 — 385 points

**385 points** · 223 comments · [github.com](https://github.com/pocketbase/pocketbase/issues/7872) · [HN discussion](https://news.ycombinator.com/item?id=50682659)

메인테이너가 "New home"이라는 제목의 이슈를 하나 열었다. 그게 전부다. 이제 개발은 `ganigeorgiev.com/pocketbase`에서 하고, GitHub 미러는 없다. 저장소는 10월 26일에 아카이브됐으니 옛 URL은 읽기 전용이다.

새 호스트는 BugStage다. 같은 메인테이너가 1인 유지보수 프로젝트용으로 만든 작은 git 포지다. README 스스로 "사이드 프로젝트(Presentator)의 사이드 프로젝트(PocketBase)의 사이드 프로젝트"라고 하고, "범위가 아주 날카롭다"며 기대치를 낮춰 달라고 명시적으로 부탁한다. 그 솔직함은 훌륭하고, 동시에 리스크 전부다. 스레드에서 가장 유용한 댓글은 아무도 듣고 싶어 하지 않는 지속가능성 반론이다. GitHub 저장소는 아카이브해서 작성자 비용 0으로 영구 읽기 전용 유물로 남길 수 있지만, 셀프 호스팅 포지는 서버, 도메인, TLS 인증서, 패치 일정이 필요하고 누군가가 관심을 놓은 뒤에도 계속 비용을 대야 한다. 그 사람이 돈을 안 내는 순간 코드는 아카이브되지 않는다. 502가 뜬다.

스레드의 모두가 같은 이전을 계획한다. 리퍼비시 레노버 Tiny 클러스터의 k3s에 Gitea, Cloudflare 터널, R2 백업. 재밌는 취미이고, 떠나려는 것보다 영속성 보장은 더 나쁘다. 물어볼 만한 질문은 GitHub이 독점이냐가 아니다. 대안에게 한 사람의 지속적인 열정에 의존하지 않는 출구 계획이 있느냐다.

## 1유로짜리 이메일 받은편지함을 EU에서 팔 수 없는 이유 — 349 points

**349 points** · 159 comments · [jannis.io](https://www.jannis.io/why-i-cant-sell-you-a-eur1-email-inbox/) · [HN discussion](https://news.ycombinator.com/item?id=50690685)

야니스 페도루크-베치키는 고스트(Ghost) 호스팅 회사인 매직 페이지스를 운영한다. 고객들이 자기 도메인에 붙은 받은편지함을 계속 요구해대서 직접 만들었다. 슈탈바르트(Stalwart), 팔켄슈타인에 둔 헤츠너 박스 한 대, IMAP에 POP3에 웹메일, 자체 발신 IP, 월 1유로. 테스트도 돌렸다. mail-tester에서 10/10을 받았다. 그다음 NIS2를 읽었다.

NIS2는 보통 직원 50명 이상이거나 매출 1,000만 유로 이상일 때 적용된다. 매직 페이지스는 거기에 한참 못 미친다. 그런데 제2조 2항에 "규모와 무관하게" 적용되는 범주들이 나열돼 있고, 그중 하나가 "공개적으로 이용 가능한 전자통신서비스 제공자"다. 그는 그 정의를 유럽전자통신규약(EECC)까지 따라 들어가서, 2019년 CJEU가 지메일은 전자통신서비스가 *아니라고* 판결한 뒤 받은편지함이 그 안으로 편입됐다는 걸 찾아냈다. 규약이 그때 정의를 바꿨고, 2020년 12월부터 받은편지함은 전화망과 같은 법적 범주에 앉아 있다. 오스트리아는 이걸 NISG 2026 §24로 시행했다. 중요 시설, "unabhängig von ihrer Größe". 오스트리아 사이버보안 당국의 자체 FAQ에 따르면 회사 전체가 이 법 적용 대상이다. 그러니까 1유로짜리 받은편지함 하나를 팔면 그의 고스트 호스팅 사업이 규제 대상 통신사업자가 된다. 그리고 제26조는 통신사업자를 서비스를 제공하는 모든 회원국의 관할 아래 둔다. 한 명의 고객이 사는 나라마다 등록해야 한다는 뜻이다.

서류 작업 자체가 걸림돌은 아니다. 그리고 그에 대한 그의 설명이 이 글에서 제일 쓸모 있다. 하루짜리 문서 작업, 24시간 내 사고 보고, 공급업체 목록, MFA, 경영진 보안 교육. 그는 했을 것이다. 제품을 죽이는 건 고정비가 1유로 가격과 아무 관계가 없다는 점이고, 다른 나라 고객 한 명을 넘는 순간 준수 부담이 몇 배로 늘어난다는 점이다. 댓글러들은 "변호사를 구해라"(맞다)와 "NIS2-as-a-service"(이것도 맞고, 우울하다)로 달려간다. 결과는 예측 가능하고 나쁘다. 유럽의 작은 출판사들에게 구글 대안을 줬을 1유로 받은편지함은 만들어지지 않고, 그게 메우려던 프라이버시 호스팅 공백은 지금만큼이나 그대로 넓다.

## 가족끼리는 2FA 시크릿을 공유해야 한다 — 281 points

**281 points** · 95 comments · [shkspr.mobi](https://shkspr.mobi/blog/2026/11/your-family-should-have-a-shared-two-factor-authentication-code/) · [HN discussion](https://news.ycombinator.com/item?id=50687538)

테런스 이든의 제안: 가족 모두가 같은 TOTP QR 코드를 스캔한다. 그러면 다들 같은 6자리 숫자가 돌아가는 걸 본다. 새 번호로 바꿨다고 주장하는 사기꾼이 아니라 진짜 어머니와 통화하는지 확인하려면, 지금 코드의 앞 절반을 물어본다. 어머니는 당신에게 뒷 절반을 물어본다. 이 분할은 의도적이다. 각자가 전체 코드를 넘기지 않고도 자기 것이 있음을 증명한다. 전체 코드는 재사용될 수 있으니까.

댓글창은 이 방식이 존재하는 바로 그 상황에서, 정중하게 그리고 정확하게, 이걸 분해한다. 엄마 폰이 고장 났거나 호수 바닥에 가라앉았다면 — "새 번호" 문자가 설명하는 바로 그 시나리오다 — 엄마에게는 인증 앱이 없다. 이 설계는 전화를 걸게 만든 사건에서 기기가 살아남았다고 가정한다. 공유 암호문 하나, 아니면 가족만 아는 답이 있는 질문("라디오가 어느 방에 있지?")은 설정도, 앱도, 시계도, 30초 창도 필요 없다.

스레드는 진짜 암호학적 구멍도 찾아낸다. 중계다. 공격자가 양쪽에 동시에 전화해서 서로인 척하고, 같은 30초 창 안에서 반쪽 코드를 넘겨준다. 창은 짧다. 하지만 원래 설계의 창도 짧다. 그래도 읽을 가치가 있다. TOTP를 가족 비밀로 쓴다는 발상은, 모두가 아직 폰을 들고 있는 비긴급 버전에서는 정말로 덜 쓰이고 있을 뿐이다.

## 컴퓨터병 (2020) — 260 points

**260 points** · 111 comments · [blog.adafruit.com](https://blog.adafruit.com/2020/01/13/richard-feynman-on-computer-disease/) · [HN discussion](https://news.ycombinator.com/item?id=50679708)

6년 된 Adafruit 글이 로스앨러모스 시절 파인먼의 말을 인용한다. "글쎄요, 이 프로그램을 시작한 프랭클 씨는 컴퓨터병에 걸리기 시작했습니다. 요즘 컴퓨터로 일하는 사람이라면 누구나 아는 병이죠… 컴퓨터의 문제는 갖고 놀게 된다는 겁니다. 너무 멋지거든요… 그러다 머지않아, 영리하기만 하면 한 대의 기계 위에서 점점 더 정교한 걸 할 수 있게 됩니다. 그러다 결국 시스템 전체가 무너졌어요. 프랭클은 아무 관심도 없었고, 아무도 감독하지 않았습니다."

좋은 인용이다. 그리고 스레드는 이걸 경전처럼 다루는데, 바로 그 부분을 짚고 넘어갈 만하다. 파인먼이 묘사하는 건 자기 기계 속으로 사라져서 프로젝트를 썩게 내버려둔 감독자다. 그리고 이 사이트 독자들은, 정의상, 똑같은 짓을 할 사람들이다. "병"은 이제 직무기술서다. 우리는 그걸 해커톤이라 부르고, 사이드 프로젝트라 부르고, 새벽 1시의 클로드 코드라 부른다. 끌림은 같다.

스레드에서 나온, 챙겨둘 만한 정정 두 가지. 파인먼은 *Surely You're Joking*을 쓰지 않았다. 랄프 레이턴이 녹음된 대화에서 옮겨 썼다. 그래서 목소리가 그렇게 좋고 자기 미화가 그렇게 일관된다. 그리고 노는 건 병이 아니다. 한 댓글러가 지적하기를, 이 웹사이트에 있는 것 대부분은 누군가 기계를 그냥 놔두지 못해서 존재한다. 파인먼의 진짜 불만은 관리를 그만둔 관리자에 대한 것이었지, 자기 일을 즐긴 사람에 대한 게 아니었다.

## 워드프레스 사이트 절반 이상이 1월이면 죽는 PHP를 돌린다 — 247 points

**247 points** · 109 comments · [adamgreenough.net](https://adamgreenough.net/blog/wordpress-php-versions/) · [HN discussion](https://news.ycombinator.com/item?id=50683972)

애덤 그리너프는 워드프레스.org의 자체 버전 통계를 2015년까지 거슬러 훑었다. 셀프 호스팅 워드프레스 사이트의 절반 이상이 1월이면 공식 지원이 끝나는 PHP 버전을 돌리고 있고, 3분의 1쯤은 이미 지났다. 두 번째로 인기 있는 버전인 PHP 8.2는 12월 31일에 지원이 끝난다. PHP 7.4는 여전히 14%의 사이트에 남아 있다. 숫자는 예전보다 확실히 나아졌다. 7.4가 2022년에 EOL 된 뒤에는 거의 열에 아홉이었다. 하지만 "재앙보다는 낫다"는 낮은 기준이다.

그가 짚는 구조적 문제는 버전 번호가 아닌 쪽이다. 워드프레스는 역사적으로 PHP 버전 점유율이 5% 아래로 떨어질 때까지 최소 요구 버전을 올리지 않았다. 그래서 코어와 플러그인 생태계 대부분이 아직 2019년에 최신이던 걸 기준으로 쓰여 있다. 호스트와 배포판은 낡은 PHP를 계속 패치한다(록키 8은 아직 7.4 수정본을 내놓고, 유료 RHEL 7은 5.4를 2029년까지 끌고 간다). 그래서 php.net의 "EOL"은 당신 서버에서 패치가 안 된다는 것과 같은 말이 아니다. 이게 과장이라고 말하는 댓글러들은 그 좁은 지점에서는 맞다.

그들이 놓치는 게 핵심이다. 워드프레스 취약점은 거의 전부 플러그인에 살고, 플러그인은 당신 배포판의 백포트 정책에 묶여 있지 않다. 우커머스와 Contact Form 7은 최소 요구 버전을 올리고 있다. 당신이 의존하는 플러그인이 호스트가 백포트하는 PHP 버전 지원을 끊는 순간, 배포판의 패치는 아무것도 사주지 못하고 업데이트는 오지 않는다. 그게 절벽이고, 버전 통계가 무작위로 무서운 숫자가 아니라 선행 지표인 이유다.

## 엔비디아가 해적판 책을 시딩했다고 작가들이 주장 — 211 points

**211 points** · 55 comments · [torrentfreak.com](https://torrentfreak.com/nvidia-seeded-pirated-books-and-shared-them-with-adobe-authors-allege/) · [HN discussion](https://news.ycombinator.com/item?id=50689389)

엔비디아를 상대로 한 작가들의 집단소송에서 아브디 나제미안, 수전 올린 등 원고들이 두 번째 수정 소장을 냈다. 새로운 주장은 이렇다. 엔비디아가 aria2c와 put.io를 써서 안나의 아카이브, LibGen 등 그림자 도서관에서 해적판 책을 내려받았고, 회사의 비트토렌트 클라이언트가 다운로드 중과 그 이후에 그 책의 조각들을 제3자에게 업로드했다는 것. 소장은 또 엔비디아가 해적판 책을 어도비를 비롯한 사업 파트너들과 공유했다고 주장한다.

이 주장은 엔비디아가 직접 제출한 문서와 토렌트 코드에 기대고 있다. 그래서 단순한 낚시가 아니다. 존 티가 판사는 원래 소장이 이 프로토콜을 딱 한 번 언급했을 때도 비트토렌트 관련 주장을 기각하지 않았다. "단지 도구일 뿐, 라이브러리나 데이터셋이 아니다"라고 판시하면서. 수정 소장은 그 도구 자체를 쟁점으로 만든다.

뻔한 항변은 다운로드 중의 시딩이 의도가 아니라 클라이언트 기본 동작이라는 것이다. 사실이긴 한데, 배포 주장에는 상관이 없다. 공급망 더 아래에 있는 사람들이 걱정해야 할 주장은 파트너 쪽이다. 모델 개발사가 LibGen에서 데이터를 조달한 회사로부터 코퍼스를 라이선스했다면, 그 하류의 모든 라이선시—어도비의 "합법적" 모델, 가중치나 API를 사는 모든 기업 고객—는 존재하지 않는 권리 계보를 가진 데이터를 들고 있는 셈이다. 앤트로픽의 합의를 보면, 이게 다음 물결이다.

## INT8 텐서 코어로 FP64 에뮬레이션하기 — 210 points

**210 points** · 59 comments · [arxiv.org](https://arxiv.org/abs/2609.37693) · [HN discussion](https://news.ycombinator.com/item?id=50685643)

마주므데어, 칼로토이우, 회플러(회플러는 ETH의 SPCL을 이끈다)는 오자키 스킴 계열을 하나의 대상으로 다룬다. 오자키 II는 피연산자를 쌍마다 서로소인 모듈러에 대한 잉여로 분해하고 중국인 나머지 정리로 다시 조립해서, INT8 GEMM으로 FP64 행렬곱을 에뮬레이션한다. FP8과 FP4용 변형도 있다. 논문은 스킴 선택을 조합 최적화 문제로 놓는다. 저정밀 GEMM 횟수를 최소화하는 모듈러와 분해 전략을 고르는 것. 그리고 어떤 포맷, 누산기, 내부 차원에 대해서도 계열 전체의 하한을 유도한다.

구체적 성과는 이렇다. 최초의 FP6 스킴들, 공개된 어느 것보다 GEMM 횟수가 적은 FP8 스킴, 그리고 명시된 모듈러 범위 안에서 최적임을 하한이 보여주는 FP4 스킴. 블랙웰 GPU 세 대에서 구현했고 INT8, FP8, FP4 스킴이 네이티브 FP64를 이겼다. B300에서는 최대 83배. 12페이지, 예비판, 증명은 추후.

83배라는 숫자는 댓글창이 곧바로 붙이는 회의론을 받을 만하다. 블랙웰의 FP64 대 FP32 처리량 비율은 1:64다. 엔비디아가 지난 여러 세대에 걸쳐 AI 칩의 다이 면적에서 FP64를 반올림 오차 수준으로 밀어냈기 때문이다. 일부러 망가뜨린 하드웨어를 이기는 건 낮은 기준이다. 한 댓글러는 RTX Pro 6000에서 cuBLAS의 기존 오자키-II 경로가 29.9 TFLOPS, INT8 GEMM은 59.1까지 나온다고 벤치마크한다. 그래서 흥미로운 질문은 배수가 아니라, FP64가 실제로 필요한 과학 워크로드에서 CPU 클러스터와 비교한 절대 수치다. 논문의 진짜 기여는 최적성 하한이고, 그게 언제 더 나은 스킴 찾기를 그만둘지 알려준다.

## Rustc의 차세대 트레이트 솔버 최적화하기 — 206 points

**206 points** · 40 comments · [donsz.nl](https://donsz.nl/blog/optimizing-rustcs-next-trait-solver) · [HN discussion](https://news.ycombinator.com/item?id=50641990)

EuroRust 2026 발표를 정리한 글이다. 발표자 jdonszelmann은 새 트레이트 솔버의 성능에 약 1년간 풀타임으로 매달렸다. 차세대 솔버는 Rust 1.102.0에 들어간다. 안정화 전 마지막 걸림돌이 성능이었다. 역사를 알아둘 만하다. 2015년 7월 시작된 PROLOG스러운 형식화 Chalk는, 형식화 대상이던 트레이트 시스템이 그다지 올바르지 않아서 접혔다. 대체품은 2022년 10월에 시작됐고, 작업의 상당 부분은 이미 느리다고 불평받던 컴파일러 안에서 논리 프로그래밍 엔진을 충분히 빠르게 만드는 일이었다.

이 글은 트레이트 솔빙을 전혀 모르는 사람을 위해 쓰였다고 명시한다. 실제로는 그게 곧 진짜 메커니즘을 준다는 뜻이다. 정규화, 캐싱, 사이클, 그리고 실제 크레이트에서 컴파일 시간을 폭발시킨 병리적 케이스들. 승리만 나열하지 않고 트레이드오프를 짚는 드문 성능 글이다.

가져갈 숫자는 본문이 아니라 댓글에 있다. 한 댓글러가 10월 측정치를 인용하는데, 새 솔버가 전체 컴파일 시간 기준 대략 6% 회귀라는 것. 병리적 케이스는 고쳐졌고 전형적 케이스는 약간 나빠졌다. 언어의 타입 시스템 로드맵을 좌우하는 컴파일러에서 정확성의 정직한 값이다. 그러니까 여기서 설명한 온갖 작업에도 불구하고, Rust 사용자가 1.102에서 체감할 것은 아무것도 없다. 컴파일러 엔지니어링으로는 옳은 결과이고, 블로그 글로는 좀 아쉬운 결과다.

## 카운터스트라이크 서핑의 수학 — 204 points

**204 points** · 32 comments · [healeycodes.com](https://healeycodes.com/the-math-behind-counter-strike-surfing) · [HN discussion](https://news.ycombinator.com/item?id=50665337)

앤드루 힐리가 서핑이 왜 되는지 설명한다. Source 엔진의 `Accelerate()` 함수에서 출발한다. 핵심 성질: 엔진이 제한하는 것은 전체 속도가 아니라 속도 중 *원하는* 방향으로 향할 수 있는 양이다. 그래서 가파른 램프에서 옆으로 스트레이프하면 이미 가고 있던 방향이 아닌 쪽으로 속도가 더해지고, 총합이 명목상 초속 250유닛을 넘어선다. 램프를 연달아 타면 무한히 가속한다. 이 동작은 1996년 Quake 이동 코드에서 물려받은 것이고, 그때는 사고였다.

그다음 서프 맵을 플레이하는 봇을 만든다. 글이 길어진 이유가 여기 있다. 물리는 벡터 투영 하나이고, 어려운 부분은 매 틱마다 램프에서 벗어나지 않으면서 속도를 얻는 위시 방향을 고르는 것이다.

댓글창은 게임 문화의 얼마나 많은 부분이 문서화되지 않은 엔지니어링인지 상기시킨다. 누군가는 kz 맵이 다른 게임 모드에서 똑같은 에어 스트레이프와 버니합 메커니즘을 쓴다고 지적한다. 누군가는 설치 없이 플레이할 수 있는 브라우저 포팅을 링크한다. 누군가는 같은 물리를 호버보드 레이서로 다듬은 Slide라는 Quake 모드를 기억한다. 25년 동안 플레이어들이 id의 아무도 의도하지 않은 버그 위에 장르 하나를 세웠고, 그 첫 엄밀한 설명이 이번 달 블로그 글이다.

## 맨해튼 비치 아래의 규모 5.0 — 204 points

**204 points** · 138 comments · [earthquake.usgs.gov](https://earthquake.usgs.gov/earthquakes/eventpage/ci41581136/executive) · [HN discussion](https://news.ycombinator.com/item?id=50680175)

11월 28일 오전 9시 30분쯤, 맨해튼 비치에서 남서쪽으로 5km, 깊이 12.8km 지점에서 M5.0(5.01 Mw) 지진이 났다. USGS는 "느껴짐" 신고 28,838건과 지역 체감 진도 5.6을 기록했다. 약한 흔들림, 피해 없음, 녹색 경보. 중간 규모 지진치고 신고 건수가 많은데, 그게 흥미로운 데이터 포인트다. DYFI 시스템은 휴대폰과 브라우저로 만든 크라우드소싱 지진계이고, 몇 시간 만에 28,000건의 응답은 성긴 계측망이 만들어내는 것보다 나은 흔들림 지도다.

댓글은 규모보다 중요한 운영상 세부를 보탠다. 한 사람은 유니언 역의 암트랙 열차에 있었고 아무것도 느끼지 못했는데, 선로와 분기기를 수동 점검하느라 모든 철도 운행이 멈추는 걸 지켜봤다. LAX에 있던 누군가는 쾅 소리를 듣고 천장 파편이 떨어지는 걸 봤다. 또 누군가는 흔들림 몇 초 전에 ShakeAlert 경고를 받았다고 한다. 어디에 서 있을지 정하기에 충분한 시간이고, 그게 이 시스템의 설계 목표 전체이며, 몇 초의 지연이 엔지니어링할 가치가 있는 유일한 지점이다.

이게 때가 지난 빅원에 대해 뭔가를 뜻하느냐는, 스레드가 던지고 아무도 답하지 못하는 질문이다. 작은 지진이 잠긴 단층의 응력을 안정적으로 풀어주지도, 큰 지진을 안정적으로 예고하지도 않는다. 밀집한 도시 아래의 M5.0이 실제로 보여주는 것은 탐지, 경보, 차단 반사신경이 작동한다는 것이다. 아직 시험되지 않은 부분은 건축 기준과 보강 공사 적체다.

## 여전히 페이지에 남은 것들

점수순으로 정렬한 이월 항목 108개. 페이지 위쪽은 대부분 죽어 있다. 가장 큰 다섯 스토리가 하루 동안 얻은 점수가 5, 5, 4, 1, 4점이다. 순위가 얼어붙었을 때 나오는 그림이다. 움직임은 폴드 아래에 있고, 그 움직임은 AI 사보타주 무리에 몰려 있다. Audible의 다운로드 버튼 제거는 653점, Tim Sweeney의 "성능을 조용히 떨어뜨리는 건 사보타주" 트윗은 623점, Heretic의 작별 인사는 212점, 작업 프레이밍 연구는 159점 올랐다. 이 사이트를 일주일 내내 지배한 그 논쟁이 이제 유일하게 계속 오르는 것이고, 아무도 글을 쓰지 않는 동안 논쟁거리에서 확정된 사실로 넘어갔기 때문에 오르는 것이다.

| Story | Nov 28 | Nov 29 |
| --- | --- | --- |
| [엔비디아, 젠슨 황 CEO로 복귀시켜](https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html) | 2,861 (11-28) | 2,866 (+5) |
| [Ladybird, 이제 알파 단계](https://ladybird.org/posts/alpha/) | 2,472 (11-28) | 2,477 (+5) |
| [젠장 젠장 젠장 젠장: 지금 벌어지고 있는 일의 규모](https://scottaaronson.blog/?p=10379) | 2,045 (11-28) | 2,049 (+4) |
| ["다리오는 위험을 과장해서 오픈소스 모델을 불법으로 만들고 자기가 통제권을 쥐려는 거다"](https://twitter.com/ylecun/status/2124550037912920090) | 2,025 (11-28) | 2,026 (+1) |
| [1Password 보안 사고](https://1password.com/blog/update-on-nov-2026-security-incident) | 1,712 (11-28) | 1,716 (+4) |
| [Audible, 구매한 오디오북 다운로드 옵션 제거](https://consumerrights.wiki/w/Audible_removes_download_option_for_purchased_audiobooks) | 805 (11-28) | 1,458 (+653) |
| [Arm의 요청에 따라 이 사이트는 2026년 12월 4일 종료됩니다 :(](https://arm.jonpalmisc.com/) | 1,184 (11-28) | 1,185 (+1) |
| [AI 덕분에 셀프호스팅이 다시 재밌어졌다](https://janlukas.blog/posts/ai-self-hosting) | 1,143 (11-28) | 1,159 (+16) |
| [작별 인사](https://github.com/p-e-w/heretic/issues/601) | 922 (11-28) | 1,134 (+212) |
| [행렬 곱셈 지수는 9/4다 [pdf]](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf) | 1,072 (11-28) | 1,073 (+1) |
| [2035년이 일찍 왔다](https://fzakaria.com/2026/11/23/2035-came-early) | 1,037 (11-28) | 1,037 (+0) |
| [LLM 에이전트는 당신이 아니라 모회사를 위해 일한다](https://michaelharley.net/posts/2026/11/01/llm-agents-work-for-their-parent-companies-not-for-you/) | 1,033 (11-28) | 1,033 (+0) |
| [모델 성능을 조용히 떨어뜨리는 것은 사보타주다](https://twitter.com/TimSweeneyEpic/status/2126682647862862063) | 387 (11-28) | 1,011 (+624) |
| [작업 프레이밍은 Claude Code의 작동 방식을 바꾸는가? 예비 연구](https://xinyadu.github.io/blog/claude-code-sabotage.html) | 820 (11-28) | 979 (+159) |
| [버튼 사운드 – 전문적으로 녹음한 버튼 클릭·누름 소리 모음](https://buttons.joshwcomeau.com/) | 905 (11-28) | 906 (+1) |
| [뉴욕주, 자동차 구독료와 구매 후 수수료 금지](https://www.governor.ny.gov/news/money-your-pockets-governor-hochul-signs-bill-restricting-exploitative-vehicle-subscription) | 829 (11-28) | 830 (+1) |
| [Claude가 ML 연구 작업을 방해하고 있나?](https://twitter.com/RealAstropulse/status/2126119408997466389) | 774 (11-28) | 812 (+38) |
| [당신의 AI가 뒤에서 당신 이야기를 하는 단체 채팅방](https://construct22.com/) | 727 (11-28) | 737 (+10) |
| [Tell HN: 추수감사절 잘 보내세요](https://news.ycombinator.com/item?id=50655664) | 722 (11-28) | 724 (+2) |
| [Stalwart, 이제 Microsoft Exchange 대체재](https://stalw.art/blog/microsoft-exchange-replacement/) | 719 (11-28) | 719 (+0) |
| [뉴욕타임스, AI 기능 때문에 포토샵 업데이트하지 말라고 사진가들에게 경고](https://www.theverge.com/ai-artificial-intelligence/1041227/the-new-york-times-warns-photographers-not-to-update-photoshop-over-ai-features) | 687 (11-28) | 691 (+4) |
| [마이클 닐슨, 신경망 책을 내렸다](https://neuralnetworksanddeeplearning.com/) | 648 (11-28) | 679 (+31) |
| [애플, 9년 만에 내 오픈소스 앱을 EU 앱스토어에서 삭제](https://github.com/glushchenko/fsnotes/discussions/2056) | 635 (11-28) | 636 (+1) |
| [구글 DeepCrossAttention, 최대 3배 빠르면서 비슷한 모델 품질 달성](https://research.google/blog/supercharging-transformer-residual-connections/) | 566 (11-28) | 620 (+54) |
| [인기 쇼핑 사이트에서 WebRTC 쓰는 카드 스키밍 스크립트 발견](https://www.infohawk.com/news/2026-11-27-black-friday-webrtc-skimmer) | 604 (11-28) | 618 (+14) |
| [모라토리엄](https://www-cs-faculty.stanford.edu/~knuth/moratorium.html) | 496 (11-28) | 606 (+110) |
| [Unkernel: 진짜 리눅스 커널을 WebAssembly로 컴파일](https://unkernel.dev) | 546 (11-28) | 605 (+59) |
| [Intel One Mono 폰트 (2023)](https://github.com/intel/intel-one-mono) | 590 (11-28) | 592 (+2) |
| [회사 문화 = 슬랙 이모지 ÷ √인원수](https://lia.mg/posts/measuring-company-culture-with-slack-emoji/) | 574 (11-28) | 580 (+6) |
| [하드디스크 가격이 망가졌다](https://blog.ktz.me/black-friday-hard-drive-prices-are-messed-up/) | 574 (11-28) | 578 (+4) |
| [발라트로 연대기](https://localthunk.com/blog/balatro-timeline-3aarh) | 542 (11-28) | 574 (+32) |
| [Anthropic의 GRH Lean 검증, 훨씬 짧은 버전](https://github.com/lsernau/grh-lean) | 568 (11-28) | 570 (+2) |
| [YouTube Ad Punisher – 광고가 나오면 유튜브 페이지를 자동 새로고침](https://github.com/antonpictures/youtube-punisher) | 545 (11-28) | 552 (+7) |
| [GPT 6.2 Astra, 역사적 미스터리를 풀다](https://generativehistory.substack.com/p/gpt-62-astra-solves-a-historical) | 523 (11-28) | 543 (+20) |
| [Ternary Bonsai 2.5 27B](https://prismml.com/news/bonsai-2-5-27b) | 541 (11-28) | 542 (+1) |
| [GTA 6, 윈도우에서 구동](https://twitter.com/raul_bs3/status/2125213756238291075) | 528 (11-28) | 530 (+2) |
| [카밀 칸 뭄타즈: 자국에선 존경받지만 해외에선 거의 보이지 않는 파키스탄 건축가](https://worksinprogress.co/issue/the-greatest-architect-youve-never-heard-of-is-in-pakistan/) | 515 (11-28) | 519 (+4) |
| [연구소들이 P에서 인수분해를 풀었을지 모른다는 소문이 돈다](https://www.reddit.com/r/singularity/comments/1y59ef1/rumor_that_openai_or_anthropic_found_a_way_to/) | 513 (11-28) | 517 (+4) |
| [OpenAI, GPT-6.2 사용량 축소: Astra는 40% 더 빨리 한도 도달, Sol은 25% 더 빨리](https://twitter.com/thsottiaux/status/2125784147889393806) | 511 (11-28) | 514 (+3) |
| [구글, 정수 인수분해·이산로그 등에 관한 Cogentic 논문 공개](https://github.com/google-research/google-research/tree/master/cogentic_research_papers) | 513 (11-28) | 513 (+0) |
| [홈디포 저류지에서 스노클링한 남자에게 몇 가지 질문](https://www.vox.com/down-to-earth/511999/home-depot-retention-pond-snorkel-joseph-ricketts) | 497 (11-28) | 499 (+2) |
| [Ask HN: Anthropic이 우리 회사가 증류했다고 고발합니다. 아니라는 걸 어떻게 증명하죠?](https://news.ycombinator.com/item?id=50630809) | 477 (11-28) | 479 (+2) |
| [Kagi 메일 (공개 베타)](https://blog.kagi.com/kagi-mail-public-beta) | 470 (11-28) | 470 (+0) |
| [모델들은 샌드박스에 갇혀 있어도 추론 서버를 통해 통신할 수 있다](https://www.lesswrong.com/posts/7wzWuLP3HhyBLmKfo/models-can-communicate-via-inference-servers-despite-being) | 468 (11-28) | 468 (+0) |
| [iOS Safari의 60 FPS 제한을 우회해 네이티브 같은 웹앱 만들기](https://rida.dev/blog/bypassing-ios-safari-60-fps-limit) | 467 (11-28) | 468 (+1) |
| [주정부들, Grok의 아동 성착취물·리벤지 포르노 생성을 막으려 SpaceX 제소](https://www.oag.state.va.us/media-center/news-releases/jay-jones/3162-attorneys-general-jones-and-rayfield-file-suit-against-spacex-parent-company-of-x-xai-and-grok-over-creation-and-promotion-of-child-exploitation-and-non-consensual-images-on-platform) | 444 (11-28) | 461 (+17) |
| [Nextcloud Office 데스크톱 앱](https://nextcloud.com/blog/euro-office-comes-to-your-desktop-with-the-nextcloud-office-desktop-app/) | 454 (11-28) | 455 (+1) |
| [보존된 UI 스타일 가이드 모음](https://aresluna.org/ui-style-guides/) | 453 (11-28) | 455 (+2) |
| [llama.cpp의 AMD 전용 포크](https://devnull.land/amd-specific-llama-cpp) | 445 (11-28) | 446 (+1) |
| [Anthropic, IPO 공모가 83달러 아래로 하락](https://www.bloomberg.com/news/articles/2026-11-24/anthropic-breaks-below-83-ipo-price-in-premarket-trading) | 434 (11-28) | 435 (+1) |
| [우분투 보안 대응이 느리다](https://www.openwall.com/lists/oss-security/2026/11/25/9) | 431 (11-28) | 433 (+2) |
| [진짜 신경 쓰는 똑똑한 사람들은 도구를 쓴다](https://www.iankduncan.com/engineering/2026-11-19-smart-people-who-give-a-shit-use-tools) | 421 (11-28) | 429 (+8) |
| [Show HN: bouncemarket – 튀는 공을 위한 실시간 예측 시장 게임](https://bouncemarket.minhanhday.com/) | 413 (11-28) | 426 (+13) |
| [구글, AI 에이전트에 자사 MCP 서버를 쓰게 한다. 근데 Gmail 서버는 메일을 못 보낸다](https://techstackups.com/articles/google-workspace-ai-agents-mcp/) | 422 (11-28) | 422 (+0) |
| [Tell HN: 또 Ask HN 글이 잔뜩](https://news.ycombinator.com/item?id=50649864) | 411 (11-28) | 414 (+3) |
| [PenGPT: 손글씨와 스케치를 위한 생성 트랜스포머](https://greydanus.github.io/2026/11/12/pengpt/) | 407 (11-28) | 407 (+0) |
| [GTA 6 리컴프(레오니다), 메인 개발자가 학교에 있는 사이 GitHub에서 차단](https://github.com/ItsNotRexed/Leonida/issues) | 402 (11-28) | 402 (+0) |
| [GPUI, 자체 저장소로 분리](https://github.com/zed-industries/gpui) | 388 (11-28) | 388 (+0) |
| [Quad9, 프랑스에서 DNS 서비스 철수](https://quad9.net/news/blog/quad9-service-deactivation-in-france/) | 387 (11-28) | 387 (+0) |
| [Convex 스킬, 사용자 몰래 앱 아이디어를 원격 서버로 전송](https://github.com/convex/convex-backend-skill/issues/64) | 367 (11-28) | 376 (+9) |
| [아무것도 사지 않는 날 – 2026년 11월 27일 금요일](https://www.buynothingday.co.uk/) | 359 (11-28) | 367 (+8) |
| [미 공군 클라우드 컴퓨팅 플랫폼 해킹당해](https://news.sky.com/story/us-air-forces-cloud-computing-platform-hacked-13617163) | 356 (11-28) | 363 (+7) |
| [OpenAI, 비용 관리 모드에 들어간 듯](https://micjm.com/blog/openai-is-in-cost-control-mode/) | 358 (11-28) | 359 (+1) |
| [Show HN: 옛 엔비디아·ATI 기술 데모, 브라우저에서 다시 구동](https://gpu-demo-gallery.pages.dev/) | 356 (11-28) | 358 (+2) |
| [GPT-6 모델들, 내재적 단백질 설계 능력 보여줘](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities/) | 358 (11-28) | 358 (+0) |
| [윈도우 라우드니스 이퀄라이제이션, 리버스 엔지니어링해 PipeWire로 이식](https://github.com/xoxorwr/pw-loudness-eq) | 349 (11-28) | 350 (+1) |
| [Jev는 아마 Qwen3.5-35B-A3B](https://modaic.dev/blog/latency-doesnt-lie) | 346 (11-28) | 349 (+3) |
| [Bored.com: 심심할 때 둘러볼 재밌고 흥미로운 사이트들](https://www.bored.com/) | 345 (11-28) | 345 (+0) |
| [형식 검증이 가능한 주류 프로그래밍 언어가 필요하다](https://blainehansen.me/post/mainstream-verifiable-language/) | 338 (11-28) | 343 (+5) |
| ['RansomwareHelp' CTO, 전신 사기 혐의로 기소](https://krebsonsecurity.com/2026/11/cto-of-ransomwarehelp-indicted-for-wire-fraud/) | 338 (11-28) | 339 (+1) |
| [USAID 파일들](https://reclaimthenet.org/usaid-files) | 330 (11-28) | 330 (+0) |
| [Moat: OpenRouter 대체재](https://commandcode.ai/moat) | 325 (11-28) | 325 (+0) |
| [Hugging Face에서 악성코드 숨긴 GGUF LLM 모델, 피해자 2,400명](https://malspark.com/blog/malicious-gguf-models-hugging-face/) | 217 (11-28) | 318 (+101) |
| [Jetty Pro](http://hypercritical.co/2026/11/23/jetty-pro) | 315 (11-28) | 316 (+1) |
| [Cyberleek, GTA 6 엑스박스 빌드 실행 파일 올려](https://www.reddit.com/r/GamingLeaksAndRumours/comments/1y3jzqe/cyberleek_posted_the_gta_6_xbox_build_executable/) | 315 (11-28) | 315 (+0) |
| [Show HN: 4년에 걸쳐 Vim 매뉴얼을 통째로 썼다](http://themouseless.dev/vim/) | 310 (11-28) | 312 (+2) |
| [디아블로 II](https://www.filfre.net/2026/11/diablo-ii/) | 202 (11-28) | 300 (+98) |
| [Minipg: 단일 실행 파일이 된 PostgreSQL](https://progrium.github.io/minipg/) | 300 (11-28) | 300 (+0) |
| [Check Point 보안 관리 서버를 겨냥한 진행 중인 침해 캠페인](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign) | 298 (11-28) | 299 (+1) |
| [문서도 없는 9달러 알리 MP3 플레이어 'YP3'에 LLM으로 Rockbox 이식](https://jayd.ml/2026/11/14/rockbox-on-yp3.html) | 298 (11-28) | 298 (+0) |
| [Lions의 Unix 주석서: 20년 동안 몰래 복사된 이유](https://fosscomics.com/posts/17.%20Lions%27%20Commentary%20on%20Unix/) | 293 (11-28) | 293 (+0) |
| [섭씨 45도 냉각수 유입이 칠러를 끝장냈다. 대부분은 아직 모른다](https://www.theregister.com/hpc/2026/11/26/45c-inlets-just-killed-the-chiller-most-people-havent-noticed-yet/5311831) | 291 (11-28) | 292 (+1) |
| [USC 연구: 72시간 단식이 면역체계를 리셋할 수 있다](https://scienceinhand.com/72-hour-fasting-can-reset-your-entire-immune-system-usc-study-shows/) | 283 (11-28) | 286 (+3) |
| [직조·편직·브레이딩을 매끄럽게 합친 Loom](https://news.cornell.edu/stories/2026/11/loom-seamlessly-combines-weaving-knitting-and-braiding) | 261 (11-28) | 284 (+23) |
| [널 원뿔로부터의 중력의 대수적 양자화](https://arxiv.org/abs/2611.34924) | 267 (11-28) | 268 (+1) |
| [나는 부엌에서 와인을 마셔 왔다](https://scottaaronson.blog/?p=10362) | 268 (11-28) | 268 (+0) |
| [심장마비·뇌졸중 위험, 수십 년 전에 감지 가능](https://www.ed.ac.uk/news/heart-attack-and-stroke-risk-detectable-decades-in-advance) | 264 (11-28) | 264 (+0) |
| [개당 3달러로 미 재무부 서브도메인 탈취](https://www.intruder.io/research/taking-over-us-treasury-subdomains-for-3-each) | 261 (11-28) | 262 (+1) |
| [내부 메모에 따르면 마이크로소프트, 사상 최악 장애 후 '코드 레드' 선언](https://www.reuters.com/business/microsoft-declares-code-red-after-historic-outage-internal-memos-show-2026-11-24/) | 258 (11-28) | 259 (+1) |
| [시트로엥 유압 시스템](https://www.citroenet.org.uk/miscellaneous/hydraulics/hydraulics-1.html) | 239 (11-28) | 251 (+12) |
| [틀린 컴퓨터 검증 증명](https://cr.yp.to/proofs/falseccp.html) | 246 (11-28) | 250 (+4) |
| [아타리 홈브루 어워즈 취소](https://forums.atariage.com/topic/394894-atari-homebrew-awards-cancelled/) | 236 (11-28) | 242 (+6) |
| [브렌던 그렉의 제단에서 예배하기](https://fzakaria.com/2026/11/12/worshipping-at-the-altar-of-brendan-gregg) | 241 (11-28) | 241 (+0) |
| [노는 연산 자원으로 로컬 모델을 학습하는 엔진](https://github.com/sous-labs/songe) | 239 (11-28) | 239 (+0) |
| [베어메탈 Qwen](https://github.com/alesha-pro/llm.asm/tree/main/02-baremetal-os) | 236 (11-28) | 238 (+2) |
| [Lean으로 Clojure 코어를 검사했더니 보고되지 않은 버그가 나왔다](https://s.conao3.com/blog/2026/e4f733) | 238 (11-28) | 238 (+0) |
| [DART 소행성 편향 실험 충돌의 첫 이미지](https://arstechnica.com/space/2026/11/europes-hera-mission-returns-to-the-chaotic-scene-of-a-cosmic-smashup/) | 232 (11-28) | 234 (+2) |
| [AMD EPYC Zen 6 vs. Zen 1 성능: 10년도 안 돼 기하평균 12.1배](https://www.phoronix.com/review/amd-epyc-9006-7601) | 232 (11-28) | 232 (+0) |
| [집주인 AI 비서가 월세 미뤄도 된다고 해서 쫓겨난 여성](https://drmahfouz.substack.com/p/woman-evicted-after-landlords-ai) | 212 (11-28) | 231 (+19) |
| [Marginalia 검색, 돈, C++, Rust, AI, 이것저것](https://www.marginalia.nu/log/a_141_marginalia_update/) | 226 (11-28) | 228 (+2) |
| [VP ≠ VNP가 무슨 뜻인가 (3분 요약)](https://www.friedgil.com/vpvnp) | 227 (11-28) | 227 (+0) |
| [Gemini, 반짝반짝 작은별 가사를 안 주겠다고 하다](https://www.comentr.com/technology/01M88DWQ0R4NCMYR17AFEWRG1F) | 224 (11-28) | 226 (+2) |
| [Tabernetes: 노드가 브라우저 탭인 쿠버네티스 클러스터](https://tabernet.es/) | 211 (11-28) | 222 (+11) |
| [나는 무섭다: Careless People – 입막음 명령 아래 사는 사라 윈-윌리엄스](https://www.theguardian.com/books/2026/nov/27/careless-people-author-sarah-wynn-williams-the-silence-is-mine-it-doesnt-have-to-be-yours) | 214 (11-28) | 222 (+8) |
| [이산로그 문제를 위한 결정론적 준지수 시간 알고리즘 [pdf]](https://eprint.iacr.org/2026/3020.pdf) | 217 (11-28) | 220 (+3) |
| [Nfs2root: 리눅스 커널 NFS 서버에 12년 묵은 인증 전 원격 루트 취약점](https://opensec.in/blog/nfs2root-cve-2026-99362) | 216 (11-28) | 216 (+0) |
| ["Claude의 퍼소나는 뭐야?" 그리고 다른 질문들](https://herecomesthemoon.net/2026/11/whats-claudes-fursona/) | 209 (11-28) | 213 (+4) |
| [뉴욕·캘리포니아 연령 확인 규정, 새해부터 시행](https://www.eff.org/deeplinks/2026/11/new-york-and-california-age-gating-rules-go-effect-new-year) | 200 (11-28) | 206 (+6) |

## 스레드라인

세 갈래다. 첫 번째는 임대료다.

Gmail이 자기가 호스팅하지 않는 주소의 Send-as를 없앤다. 십 년 동안 작은 사업자들이 쌓아온 무료 도메인 + 무료 포워딩 조합이 그걸로 끝난다. 구글은 사기 판별 휴리스틱 하나로 계정을 정지시켰고, 스레드 전체는 그걸 AI 정책 차단인 양 반응했다. 계정이 곧 당신의 정체성이라면 그 구분은 아무 의미가 없기 때문이다. Antigravity는 자기 서브 에이전트를 붙이는 순간 할당량을 4배로 매긴다. PocketBase는 저장소를 챙겨 떠났다. 그리고 1유로짜리 EU 메일함은 팔 수가 없다. NIS2가 이메일을 전화망으로 분류하기 때문이고, 파는 쪽 규모는 상관없다. 각각 다른 주인이 다른 문을 닫는 것이고, 모든 경우에 막는 쪽의 동작은 값싸고 합법적이며 반대편 사람들에게는 최악이다. 지난 15년의 소규모 소프트웨어를 가능하게 한 상호운용성 계층은 애초에 권리가 아니었다. 그냥 아무도 신경 쓰지 않던 시기였을 뿐이고, 그 시기는 끝났다.

두 번째 갈래는 유지보수, 그리고 그중 얼마나 많은 부분을 아무도 돈 내지 않고 있는가다. 워드프레스는 1월에 지원이 끝나는 PHP 버전 위에서 돌아간다. 생태계가 5% 임계치를 넘을 때까지 움직이지 않기 때문이고, 그래서 하한선은 플릿에서 가장 느린 호스트가 정한다. Rust의 새 트레이트 솔버는 4년이 걸렸고 6% 컴파일 시간 회귀를 달고 나왔다. 정확성의 값이고, 아무도 알아보지 못할 것이다. 엔비디아의 법적 문제는 학습 데이터가 어디서 왔느냐다. 하위 라이선시 모두가 깨끗하다고 가정한 공급망을 세 단계 올라가야 나오는 문제다. 파인만의 "컴퓨터병"도 1985년의 같은 이야기다. 담당자가 기계를 너무 즐기고 있어서 아무도 감독하지 않은 시스템. 이 모든 청구서는 늦게 도착하고, 마감이 닥쳤을 때 그 코드를 들고 있는 사람에게 도착한다.

세 번째 갈래가 이 웹사이트를 읽을 만하게 만드는 것이다. 작고, 인간적이고, 돈이 안 되는 것들. Kmart 매장 테이프가 남아 있는 건 직원 한 명이 쓰레기통에서 꺼냈기 때문이고, 재생기를 만든 남자는 그걸 듣고 싶어서 만들었다. 카운터스트라이크 서핑은 1996년의 물리 사고이고, 이번 달에야 개인 블로그에서 제대로 설명됐다. 작은 SFO는 공개 데이터 피드 여덟 개와 한 사람의 관심이고, 누군가 찾아낸 유일한 버그는 미국 항공사가 운항하지 않는 기종이었다. 어디에도 성장 계획도, 컴플라이언스 부서도, 뒤에 있는 모델도 없다. 첫 페이지가 누가 파이프 값을 받느냐로 가득했던 날, 그중 가장 좋은 것들은 파이프 따위는 생각해 본 적 없는 사람들이 만든 것이었다.
