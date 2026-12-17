---
title: "해커 뉴스 프런트 페이지 라운드업 — 2026년 12월 17일"
pubDate: 2026-12-17
description: "캐나다의 합법적 접근법이 통과되고 윈드스크라이브가 떠난다, 클로드 출력물에 대한 폭발적인 불만이 1,700점을 넘었고, iOS 카메라 권한 우회, 2018년 이후 모든 커널에 걸친 더티 랩, 구글이 두 사람짜리 회사의 프로젝트를 잠근 이유까지."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "ko"
---

랭킹 500개 중 162개가 13:00 PST 기준으로 200점을 넘겼고, 어제는 145개였다. 33개는 아카이브에 새로 들어왔고 나머지 129개는 이월 항목이다. 그중 20점 이상 움직인 글은 스무 개뿐이고, 변동의 대부분은 Anna's Archive가 만들었다. 새로 온 건 정말 새롭다: 법이 통과됐고, 프로젝트 하나가 중단됐고, 커널 버그가 8년치 영향 범위를 소급해서 얻었고, 카메라가 거부했던 앱에 프레임을 넘겨줬다.

## Tell HN: 캐나다, 정부가 어떤 서비스든 감시 기능을 심으라고 명령할 수 있는 법안을 통과시키다 — 2,407 points

**2,407 points** · 980 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50927980) · [HN discussion](https://news.ycombinator.com/item?id=50927980)

법안 C-22, Lawful Access Act. Tell HN 글은 CCLA의 해석을 요약한다: 정부는 사법 승인 없이 어떤 디지털 서비스든 — 메신저, 스마트홈, 노트북, 휴대폰 — 제품에 감시 기능을 심으라고 명령할 수 있고, 제공자에게 사용자의 위치·연락처·앱 사용 메타데이터를 최대 6개월간 보관하라고 요구할 수 있다. 명령은 비밀로 발령될 수 있고 제공자는 사용자에게 알릴 수 없다. 모든 야당이 반대표를 던졌다. OpenMedia의 글([1,014 points](https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake))에 입법 경위가 자세히 나온다: 하원은 12월 9일 상원의 남은 안전장치들 — 약화 명령에 대한 명시적 암호화 금지, 필요성·비례성 요건, 연례 공개 보고 — 을 거부하고 통과시켰고, 대신 자사 보안을 해칠 수 있는 명령을 제공자가 거부해볼 수 있게 한 상원 수정안 하나는 유지했다. 상원은 이미 더 강한 암호화 보호를 부결시킨 상태였다. Windscribe의 발표([836 points](https://windscribe.com/blog/windscribe-is-leaving-canada/))는 C-22가 12월 16일 법률로 효력을 얻었고 본사를 캐나다 밖으로 옮긴다고 밝힌다. 이 회사는 2018년 이후 671건의 수사기관 데이터 요청을 받았고, 전부 "we don't store this."로 답했다고 한다.

이 스레드에서 훔쳐갈 만한 부분은 엔지니어링 디테일이다: 강제 접근은 곧 공격 표면이다. 한 댓글러는 Salt Typhoon을 지목한다. 이들은 법이 통신사에 강제로 지어놓게 한 CALEA 도청 시스템을 통해 AT&T와 Verizon에 들어갔다. 또 다른 이는 캐나다 대법원이 이미 메타데이터를 사생활로 취급해왔다고 지적한다 — R v Spencer(2014)의 가입자 정보, R v Bykovets(2024)의 IP 주소 — 그래서 헌장(Charter) 소송은 거의 확실하다.

반대 의견도 적어둘 가치가 있다, 실제로 있으니까: 법안을 읽어봤다는 한 댓글러는 이건 영장 발부에 관한 것이라며 CCLA와 Windscribe가 과장한다고 주장하고, 원문 링크를 단다 — 스레드는 이 논쟁을 결론짓지 못했고, 그 논쟁이 바로 법정에서 벌어질 헌장 소송의 모습이다. 그리고 "정말 떠날 건가"라는 질문도 진짜다 — 1Password, Tailscale, Shopify, 그리고 캐나다 자회사가 있는 모든 미국 기업이 스레드에 이름을 올렸지만 뭔가를 발표한 곳은 한 곳뿐이다. 이 모든 게 오늘까지 캐나다 언론의 사실상 침묵 속에 지나갔다. Windscribe의 Yegor가 최상위 댓글에서 하는 말이 바로 그것이다: 법안은 3월에 제출됐다.

## 나는 너의 Claude 출력물이 싫다 — 1,776 points

**1,776 points** · 790 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50927814) · [HN discussion](https://news.ycombinator.com/item?id=50927814)

링크 없는 텍스트 글, 그냥 한 사람이 소리치는 것뿐이다: 사람들이 계속 Claude 출력물 덩어리를 들이밀면서 "이거 말이 돼요?", "여기서 우리가 조치할 게 있나요?"라고 묻는다. 모델이 쓴 걸 변호할 수 없다면 그 대화에 낄 사람이 아니라는 얘기다. 글은 "우리는 지금 잘못된 방향으로 가고 있다."로 끝난다. 1,776 points가 말해준다: 독자들은 이미 동의했다.

스레드는 이걸 푸념보다 쓸모 있는 뭔가로 바꾼다. 가장 날카로운 프레이밍은 노력의 비대칭이다: 보낸 사람이 생성에 30초를 쓰고 받는 사람이 검증에 30분을 써야 한다면, 모델은 일을 한 게 아니라 일을 떠넘긴 것이다. 여러 직장에서 같은 풍경이 나온다 — Slack에 연결된 에이전트가 사람을 @멘션했을 때 대신 답하는 식인데, 한 댓글러는 그게 조직 전체를 얼어붙게 했다고 한다. 다른 이들은 실전 규칙을 공유한다: 사람이 보내기 전에 편집하는 초안 전용 AI, "출력물은 괜찮지만 내가 아니라 내 모델이 읽는다"는 팀 합의, 기계가 쓴 건 뭐든 명시적으로 표시하기. 그리고 무시하기 어려운 반론 하나: LLM의 출력물은 사실 없는 산출물이 아니다 — 컴파일러나 테스트 러너의 것처럼 쓴 토큰만큼의 가치를 지니고, 우리가 문제 삼는 건 그게 사람 문장처럼 생겨서 사람 문장으로 평가받기 때문일 뿐이다.

## Own Your Phone — 1,690 points

**1,690 points** · 481 comments · [ownyourphone.org](https://www.ownyourphone.org/) · [HN discussion](https://news.ycombinator.com/item?id=50925154)

선언문이 아니라 구체적인 법적 요구가 담긴 캠페인 사이트다. 이 단체는 EU 구속력 있는 법을 만들 유럽 시민발의(European Citizens' Initiative)를 준비 중이고, 세 가지를 요구한다: 조건 없는 부트로더 잠금 해제와 커스텀 키로의 재잠금(제조사 허가 불필요, 보증 상실 없음), 커스텀 롬을 막는 Play Integrity 같은 폐쇄적 하드웨어 증명 금지, 기기를 제조사와 무관하게 유지·업데이트할 수 있다는 보장. 사이트의 주장은 은행·정부 신분증·결제 앱이 갈수록 하드웨어 증명을 요구하니 잠긴 휴대폰은 일상에 들어가는 입장료라는 것이다. 후원자 목록: KDE Eco, Murena, E Foundation, Repair Café. 다음 단계는 위원회 심사, 그다음은 백만 서명이다.

댓글들은 이 사이트가 풀지 못한 진짜 문제 두 가지를 꺼낸다. 첫째, 증명의 보안 근거는 허구가 아니다: 한 사이버보안 엔지니어는 직원들이 변조된 기기를 쓰지 않는다는 걸 알아야 하는 필요와 이 캠페인을 어떻게 양립시킬지 모르겠다며, 기업의 문지기 노릇이 아닌 대안을 요구한다. 둘째, 사람들은 이미 더 작은 방식으로 배제당하고 있다 — 한 댓글러는 FUTO 키보드를 설치했다는 이유로 영국 은행 앱이 멈췄다고 하고, 또 다른 이는 Apple의 Measure 앱은 카메라 권한 거부가 아예 불가능하다고 지적한다(아래 CVE 섹션 참고). 그리고 사이트 자체의 가입 엔드포인트는 HN 트래픽을 받고 HTTP 500을 뱉었다. 아이러니이거나, 아니면 개념 증명이다.

## 인터넷 친구들 — 1,067 points

**1,067 points** · 227 comments · [xkcd.com](https://xkcd.com/3338/) · [HN discussion](https://news.ycombinator.com/item?id=50924121)

xkcd 3338, "Internet Friends" — 유달리 길고, 스레드의 합의로는 묵직한 편에 속한다. 폐쇄 정원 시대에 태어난 누군가가 쓴 반응 글([297 points](https://www.standingpad.org/posts/2026/12/reflections-on-xkcd-s-internet-friends/))은 한 번도 써보지 못한 웹을 그리워한다: 읽는 데 계정이 필요 없던 포럼과 IRC, 구조적으로 마이너했던 곳들, 그리고 색인이 돼서 10년 뒤에도 답을 찾을 수 있었던 곳들.

기억이 사는 곳은 스레드다. Fallout 3 포럼 관리자는 11살부터 67살까지의 회원들, 팬픽, 탁상 세션, 굿즈, 서로 만나 결혼한 회원 두 명을 이야기한다 — 그리고 그중 아무도 Fallout 4를 하러 돌아오지 않았다고. 다른 이들은 그들을 밀어낸 것의 작동 방식을 짚는다: 먼저 답한 사람에게 보상하는 플랫폼이니 첫 10분 이후에 올린 글은 없는 글이 된다. Reddit은 구조는 맞는데 대화가 사라졌다. 향수이긴 해도 이 불평에는 구체적인 엔지니어링 속성이 깔려 있다: 옛 웹의 토론은 지속적이고, 주소로 가리킬 수 있고, 피드가 소유하지 않았다.

## 안녕 Electron: Rune 기반 네이티브 데스크톱과 웹 — 676 points

**676 points** · 373 comments · [opencode.ai](https://opencode.ai/changelog/v2.6.0) · [HN discussion](https://news.ycombinator.com/item?id=50936753)

OpenCode 2.6.0 체인지로그는 재작성으로 시작한다: Electron을 버리고 Rune 위의 Rust로 갔으며 "최대 100× 빠르고, Windows 작업 관리자에서 CPU 40 MB / GPU 90 MB까지 낮아졌고, 설치 파일은 최대 40% 작아졌다." 출시 시점엔 Chromium이 없고, 브라우저에서 같은 앱을 쓰고, v2.5.1에서 자동 마이그레이션된다.

한 댓글러는 100×의 근거를 찾아 두 PR에서 숫자를 파고들었다: 첫 페인트 Electron 556 ms vs 38.1 ms, 편집/입력 가능 597 ms vs 40.0 ms — 100×가 아니라 약 15×다. "100×"는 아마 다른 지표일 텐데 체인지로그는 어느 것인지 말하지 않는다. 진짜 성과 위에 작은 거짓말이 얹힌 셈이다. 정말 중요한 반박은 접근성이다: Chromium을 버리면 접근성 트리와 10년치 엣지 케이스를 함께 버린다. 그리고 답은 — "LLM한테 네이티브 소프트웨어를 쓰게 할 거면, 왜 네이티브 소프트웨어를 쓰지 않나"(SwiftUI, WinUI) — 빠른 이유가 부분적으로는 새로워서인 Rust-Rune GUI 레이어에 던져야 할 바른 질문이다. 아무도 입 밖에 내지 않는 맥락: 올해 RAM 값이 올랐고, "300 대신 40 MB"가 다시 기능처럼 들리기 시작했다.

## Tell HN: Huawei GPU와 로컬 모델을 물으면 Opus 5.5 안전장치가 발동한다 — 642 points

**642 points** · 299 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50933107) · [HN discussion](https://news.ycombinator.com/item?id=50933107)

프롬프트는 하드웨어 질문이다: Huawei Atlas300i 카드 두 장, VRAM 192 GB, 어떤 Linux 드라이버에 속도는 어떤지. 이 질문은 "Frontier AI"로 플래그가 붙어 Opus 5로 라우팅됐고, 다른 댓글러들도 같은 트리거가 조용히 자기를 Opus 4.8로 강등시킨다고 보고한다. 한 댓글러는 이를 재현했고, 표현을 조금 바꿔도 플래그가 살아남는다는 걸 찾았다 — "availability of Atlas300i for purchase"는 통과한다 — 이건 역량 검사가 아니라 키워드 근처를 보는 분류기라는 뜻이다.

그게 뭐든 이 스레드는 무관한 작업들에서 반복되는 같은 실패의 목록이다: 한 펜테스터는 자기 메모리 때문에 Opus 5.5가 Opus 4.8로 강등됐고, 암 면역치료 프로젝트는 "safety flag reason: [bio]"를 받았고, Kindle Fire 탈옥은 되는데 똑같은 두 번째 요청은 [CYBER]로 거부되고, 퍼징 패치가 생성된 다음 그걸 설명하는 PR이 거부된다. 여러 사람이 연간 결제했고 후회한다고 말한다. 한 댓글러는 플래그된 대화가 2년간 보관된다고 지적한다. 기술적 비판은 "안전은 나쁘다"가 아니다 — 주제에 따라 조용히 더 약한 모델로 보내버리는 토큰당 과금 도구는 벤치마크 점수를 검증 불가능하게 만들고, 이의 제기 경로 없는 불투명한 분류기가 집행하는 정책은 사용자 입장에서 방해 공작과 구별되지 않는다는 것이다.

## v4.20 이후 모든 커널에서 리눅스 권한 상승 (Dirty Wrap) — 625 points

**625 points** · 268 comments · [seclists.org](https://seclists.org/oss-sec/2026/q4/1214) · [HN discussion](https://news.ycombinator.com/item?id=50928210)

kTLS의 CVE-2026-145930, "Dirty Wrap"다. 권한 없는 사용자 누구나 자기가 읽을 수 있는 파일의 페이지 캐시를 덮어쓸 수 있고, 대상이 `/bin/su`면 그대로 root 권한 상승이 된다. v4.20(2018년 12월) 커밋 d829e9c4112b에서 들어왔고, v7.4-rc6에서 고쳐졌으며, 스테이블 수정은 6.1.195, 6.6.165, 6.12.122, 6.18.68, 7.3.9에 있다. RHEL 8.10은 4.18에 이 코드를 백포트해 싣기 때문에 명시된 범위 안에서도 해당된다. 익스플로이트는 메인라인 6.5+에서 결정적이고, 그 이전에는 1초 안에 이기는 레이스다.

버그는 kTLS 레코드 생성에서 커서를 관리하는 부분에 있다. `splice()`는 복사 없이 페이지 캐시 페이지를 레코드 링에 끼워 넣는데, 마지막 엔트리가 끝나는 지점에서 정확히 시작하는 메모리로 `send()`를 하면 커널이 기존 엔트리를 확장한다. 그 결과 커서는 빈 슬롯에 남고, 다음 복사는 splice된 파일의 페이지 캐시로 넘어가 덮어쓴다. 컨테이너 탈출 부분이 특히 더럽다. AWS의 Ubuntu 22.04, 24.04와 SLES 16.1은 부팅이나 로그인 시 `tls`를 로드하므로 컨테이너 안에서도 닿는다. 모듈을 블랙리스트에 올리는 것만으로는 부족하고, 완화책은 `install tls /bin/false`에 `modprobe -r bonding tls`다. 스레드에는 수정이 어떻게 이뤄졌는지에 대한 곁들인 메모도 있다. 크레딧에 발견자 세 명이 오르는데, Niccolini가 수정과 익스플로이트를 맡았고 Zeng이 첫 공개 패치를 보냈다. 돈을 받고 버그를 찾는 사람들이 찾으면 이런 일이 벌어진다.

## iOS에서 '허용 안 함'을 눌러도 앱의 카메라 접근은 막히지 않았다 — 565 points

**565 points** · 160 comments · [dbg.re](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) · [HN discussion](https://news.ycombinator.com/item?id=50924548)

CVE-2026-86990. 엔타이틀먼트 하나 없는 샌드박스 앱이 카메라 권한을 거부당하고도 실시간 카메라 프레임을 받았다. 글과 한 댓글러의 요약에 따르면 메커니즘은 토큰이다. 비공개 CMCapture 프레임워크의 `FigCaptureSourceServerCopySourceForToken`는 기기 위 모든 앱의 카메라 소스를 담은 전역 목록 하나에서 `sourceToken`을 찾아 첫 번째 일치를 돌려주고, 호출자가 그 소스의 주인인지는 전혀 확인하지 않는다. 그래서 앱은 자기 소스를 요청하고(그 타입은 카메라 권한이 필요 없다), 카메라 소스를 잡고 같은 단조 증가 범위의 토큰을 받는 애플의 측정 앱을 열고, 돌아와 다른 토큰을 요청해 프레임이 나올 때까지 그 범위를 훑는다. 그러면 데몬은 *소스*에 저장된 권한, 즉 측정 앱의 권한을 사용한다.

애플은 2026년 10월 26일에 고쳤고(iOS/iPadOS 27.2, 26.7.2, 18.7.11, macOS 27.2와 26.7.2, visionOS 27.2), 글은 12월 날짜다. 즉 이 글은 공개 보고서지 현장 익스플로이트가 아니다. 중요한 단서들: 공격은 사용자가 공격하는 앱으로 돌아와야 성립하고, 앱은 스스로를 포그라운드로 올리거나 백그라운드에서 캡처할 수 없다. 스레드의 불만은 표시등에 쏠린다. FaceTime 팀 출신은 초록 점이 앱 프로세스의 통제 아래 있었다고 말하고, 댓글러들은 하드웨어로 강제되는 표시등은 최신폰에만 있다고 말한다. 덧붙여 한 댓글러는 측정 앱에 카메라 권한 토글이 아예 없다는 걸 발견했는데, 같은 설계 가정이 좀 더 우호적인 방향으로 나타난 경우다.

## Ask HN: 구글이 우리 회사 결제 메일을 느닷없이 막았다 — 528 points

**528 points** · 205 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50936177) · [HN discussion](https://news.ycombinator.com/item?id=50936177)

회사의 결제 이메일, 모든 구독과 인보이스가 들어오는 곳이 구글에 의해 비활성화됐다. 복구 전화번호는 끝나지 않는 SMS 루프를 돌아 이의신청 양식에 도달할 수 없고, 복구 주소로 연 Google One 지원은 아무 소용이 없었고, BBB는 복붙 답변을 받았다. OAuth로 연결된 계정들에는 손이 닿지 않고, 비싼 구독은 계속 결제되며, 그 계정은 Gemini를 들고 있던 계정이다. 글쓴이는 무료 계정을 회사 주소로 쓴 게 어리석었다는 걸 알고 그렇게 말한다.

스레드는 해결책은 적고 패턴 얘기는 많다. 효과가 있다고 보고된 상승 경로가 둘: Google Workspace X 계정, 그리고 Gemini 관련 계정 정지에 대해 알려달라고 하는 실명 구글 직원. 시스템 차원의 불만은 이렇다. Gemini 프로모션 가입이 신규 사용자가 아닌 사람들에게도 정지를 유발해 왔고, 여러 댓글러가 지적하듯 유료 Workspace 계정도 같은 방식으로 잠기되 속도만 느리다. 실용적인 조언은 하나같다. 도메인을 사서 메일을 거기 두고, Takeout으로 내보내고, Gmail은 통제할 수 없는 로그인 제공자로 취급하라. 캘린더에 적어둘 것: 대기업이 전화로 사람을 연결해줄 것을 요구하는 캘리포니아 법이 2027년 1월 1일 시행된다.

## Mistral 5 Nano와 Flash — 457 points

**457 points** · 167 comments · [mistral.ai](https://mistral.ai/news/mistral-5/) · [HN discussion](https://news.ycombinator.com/item?id=50940325)

Mistral 5 Nano(파라미터 95B, 활성 7B)와 Flash(422B, 활성 24B), 프리뷰 릴리스. NVIDIA Nemotron 팀과 Nemotron Coalition 플랫폼에서 공동 학습했고 Mistral이 후처리 학습을 했다. 판매 포인트는 달러당 지능이다. Nano는 호퍼 GPU 한 장에 올라가고, Flash는 Artificial Analysis Intelligence Index에서 40.4로 Kimi K3.1 Pro의 46.5, DeepSeek V4.1 Flash의 40.4와 맞선다. 가격은 Flash가 백만 토큰당 입력 $0.21 / 출력 $0.60, Nano가 $0.105 / $0.30.

마케팅 뒤에서 읽어야 할 세 가지. 라이선스는 "Mistral Ecosystem Open-Weight 5"인데, "돈을 많이 벌지 않는 한 무료"라고 설명된 변형 MIT다. 즉 수익 조건이 붙은 것이지 OSI 라이선스가 아니고, 중요한 건 작은 글씨다. 사이버 섹션은 벤치마크 결과라기보다 기업 대상 세일즈다. 사이버 과제에서 거부율 97.7%–100%이고, 심사를 통과한 KYC 파트너에게는 안전장치를 걷어준다. 그리고 "가장 높은 거부율"을 기능으로 파는 바로 그 주에 HN 상위 글들은 하드웨어 질문과 면역치료 연구에서 거부가 걸린 얘기들이다. 둘이 모순은 아니다. 모든 랩이 벽을 높이면서 열쇠를 파는 것이니까. 다만 그 비즈니스 모델을 소리 내어 부를 가치는 있다.

## Redis, 침해 확인: 고객 데이터베이스 26개에서 백업 8.4MB 유출 — 419 points

**419 points** · 104 comments · [redis.io](https://redis.io/blog/security-incident-redis-development-systems-122026/) · [HN discussion](https://news.ycombinator.com/item?id=50923985)

타임라인. 12월 13일 공격자가 Redis가 테스트 결과 관리에 쓰는 서비스에 침입했다. 같은 날 탈취된 액세스 키가 저장된 자격증명을 읽었다. 12월 14일 공격자는 GitHub Actions를 이용해 Redis의 빌드·테스트 시스템에서 무단 코드를 실행했다. 내부 저장소의 악성 워크플로가 자격증명을 노출했고, 작업 로그와 임시 브랜치의 파일을 통해서도 노출됐다. 공개 저장소 9개에 악성 워크플로 파일이 있었는데, Redis 8과 Stack의 Redis Search, RedisJSON, Redis Time Series를 만드는 저장소가 포함됐다. 즉 애드온을 배포하는 저장소가 바로 뚫린 것이다. Redis는 사고 목록에 오른 저장소 208개에서 Actions를 껐고, 토큰을 폐기했고, GitHub App 키 세 개를 교체했고, 클라우드 키와 AI 서비스 자격증명, jsonpath_rs의 crates.io 토큰을 점검 중이다.

업데이트가 소프트웨어에 대해 하는 말은 안심시키는 쪽이라기보다 조심스럽다. 공격자가 읽을 수 있었던 배포 저장소에서 쓰기나 삭제는 확인되지 않았고, Docker Hub 로그에 공격자 활동도 확인되지 않았고, 패키지 서명 키는 교체됐고(APT와 RPM 키를 따로 두고, GitHub Actions 대신 AWS KMS에서 서명), 12월 14일 공개된 Redis Cloud Terraform 프로바이더 2.21.0은 빌드 기록과 대조해 "검증 대기" 상태다. 8.4MB의 백업은 유료 등급이 아니라 제3자 서비스를 통해 산 엔트리급 데이터베이스 26개에서 나왔다. 당장 해야 할 일: packages.redis.io에서 설치한다면 다음 설치나 업데이트 전에 옛 서명 키를 제거하고 새 키를 설정하라. 테스트 인프라가 CI로 들어가는 네트워크 경로가 되는 패턴은 Redis만의 것이 아니다. 이번에 Redis 차례였을 뿐이다.

## 히브리어 위키백과의 팔레스타인인 지우기 — 408 points

**408 points** · 103 comments · [tandfonline.com](https://www.tandfonline.com/doi/full/10.1080/14623528.2026.2774869) · [HN discussion](https://news.ycombinator.com/item?id=50923220)

Journal of Genocide Research에 실린 Shira Klein(채프먼 대학)의 논문으로, 12월 13일 온라인 공개, CC BY-NC-ND. 원문은 Cloudflare 챌린지 뒤에 있어 내게는 열리지 않았다. 검색 결과에 따른 초록은 히브리어 위키백과가 "팔레스타인인을 지우고 국제법을 부정하는 도구가 됐다"고 주장하며, "백과사전적 사실인 척하는 방대한 정보 — 아니, 거짓 정보 — 의 정전"을 추적한다고 한다. 그것이 팔레스타인 역사를 지우고, 민족 청소를 축소하고, 정착촌 확장을 정당화하고, 이스라엘을 부정한다(a) — 스니펫은 그 지점에서 잘린다. 인터뷰가 아니라 문서 말뭉치를 바탕으로 한 지식사 논문이다.

스레드는 흔한 위키백과 싸움에 좀 더 흥미로운 것 하나가 얹혔다. 댓글 여러 개가 플래그 처리되고 그 주제가 하루 종일 위아래로 떠 있었다고 댓글러들이 비아냥조로 적었다. 실질적인 지적은 비교 쪽이다. 같은 주제가 영어, 아랍어, 페르시아어, 우르두어 위키백과에서는 어떤 모습인지. 그리고 어느 댓글러의 방법론 비판: 저자는 Walid Khalidi의 작업이 정치적 이유로 의심받는 건 문제 삼으면서 이스라엘 역사학자와 고고학자는 이념적 동기로 일축한다, 편향이 출처를 무효화한다면 그 규칙은 양쪽에 똑같이 적용돼야 한다는 것. 이런 논문에 대한 정당한 일격이고, 말뭉치 증거에 대한 답은 아니다. 26페이지를 읽을 게 아니라 히브리어 글과 영어 글을 나란히 읽어볼 만하다.

## 곧 나올 PHP 보안 긴급 릴리스 — 369 points

**369 points** · 232 comments · [php.net](https://www.php.net/archive/2026.php) · [HN discussion](https://news.ycombinator.com/item?id=50925121)

PHP 보안팀이 12월 17일 14:00–14:30 UTC에 예정 외 릴리스를 발표했고, 최고 심각도는 CRITICAL이다. 릴리스는 실제로 나왔다: PHP 8.2.37, 8.3.38, 8.4.29, 8.5.14, 8.6.1. 공지에서 눈여겨봐야 할 건 단서 조항이다 — 크리티컬 이슈는 “기본값이 아닌 설정이나 흔치 않은 구성이 있어야 한다” — 이건 표준적인 방어 문구이고 기다릴 이유는 못 된다. 별도로 올라온 권고문([200 points](https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp))은 CVE-2026-128988을 다룬다. 레거시 문자셋 처리에서의 셸 이스케이프 우회로, 끝은 명령어 주입이다.

스레드의 불만은 과정이다: 내역 없는 사전 공지만 있는 보안 릴리스는 눈 감고 패치하라는 뜻이고, 이 4주 주기가 이제 그런 걸 여러 번 만들어냈다. 반론은, CRITICAL 릴리스에서 상세를 미리 밝히면 그 틈에 털린다는 것이다. 둘 다 맞다. 실용적인 메모는 8.2가 아직 보안 수정을 받고 있다는 점 — 오래된 코드를 돌리는 사람에게 업그레이드 트레드밀엔 출구가 없다.

## Gemini Live 1과 Gemini Live Duplex 1 — 356 points

**356 points** · 140 comments · [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) · [HN discussion](https://news.ycombinator.com/item?id=50925298)

모델이 둘이다: Gemini Live 1은 프로덕션 오디오 모델을 업그레이드한 것이고, Gemini Live Duplex 1은 풀 듀플렉스 쪽이다 — 말하고, 듣고, 카메라로 보는 걸 동시에 하며, 발화 차례 경계를 기다리지 않는 끼어들기가 된다. 둘 다 오늘 AI Studio에 있고, Live 1은 Gemini 앱에 들어갔다. 발표문이 아니라 스레드에서 나온 숫자: Duplex는 실제로 시간당 약 $6, Live 1은 캐싱 포함 Gemini 4 Live 가격과 같아서 새 가격이 아니라 그 자리에 올라가는 업그레이드다.

데모는 좋고, 단서는 직접 써본 사람들이 붙인다: 한 댓글러는 AI Studio에서 오디오가 화면 자막보다 몇 문장씩 뒤처진다고 말한다. 그에 따르면 대화가 고장 난 느낌이라고 한다(UI 버그인지 모델 탓인지는 모른다). 또 누군가는 Gemini가 혼자 떠드는 전형적인 스피커 모드 루프를 시연했다. 사업 질문은 비용이다 — 시간당 $6은 데모엔 괜찮고 상시 켜두는 용도엔 틀렸다. 설계 질문은, 한 댓글러 주장대로 끼어들기 처리가 GPT 라이브 모델보다 못하다면 풀 듀플렉스가 무슨 의미가 있느냐는 것이다. 스레드 한 줄기는 아이들이 이걸 안고 크는 게 괜찮은가에 대한 얘기다. 논증은 아니지만, 구글이 이쯤이면 예상해야 할 반응이다.

## 구글이 Gemini 약관 위반 혐의로 우리 GCP 프로젝트 전체를 정지시켰다 — 354 points

**354 points** · 169 comments · [canarics.com](https://canarics.com/blog/google-suspended-our-gcp-project) · [HN discussion](https://news.ycombinator.com/item?id=50938539)

리가의 직원 두 명짜리 회사가 주차장과 차고의 전화를 받아주는 음성 에이전트를 돌린다. 차단기 앞에 선 운전자가 번호로 전화를 걸면 에이전트가 문을 연다. 12월 14일 새벽 1시 57분, 구글이 메일을 보내 GCP 프로젝트가 AI/ML 약관 17조 위반 혐의 — 경쟁 제품을 만들거나 서비스를 리버스 엔지니어링하는 것 — 가 있다며 Gemini API가 아니라 프로젝트 전체를 정지시켰다. 모든 서비스가 `CONSUMER_SUSPENDED`를 반환했다: Cloud Run, Firestore, Firebase Auth와 Hosting, Cloud Storage, Vertex AI, Scheduler, Secret Manager. 6시간 동안 차단기 앞엔 아무도 없었다.

재구축은 즉흥적이고 빨랐다: 08:12에는 컨테이너가 Azure에서 돌고 있었고, Firestore 에뮬레이터가 프로덕션에 있었고, 게이트 접근 목록은 고객들이 보내준 엑셀에서 다시 만들었고, 1년치 AI 코딩 어시스턴트 세션 로그가 알고 보니 임포트 스크립트의 백업이었다. Firebase Auth는 내보낼 수 없어서 로그인은 이메일 코드로 다시 만들었다. 빌링은 받은메일함에서 재구성했다. 사라진 채로 남은 것: 몇 달치 통화 기록, 연락처, 캘린더 연동. 한 댓글러는 자기가 읽은 17조가 경쟁 제품과 리버스 엔지니어링에 관한 내용이었다고 적었고, 작성자까지 포함해 아무도 실제 이유를 찾지 못했다. 글이 HN에 올라온 지 두 시간 뒤 구글 직원이 메일을 보내 프로젝트를 복구했다. 페이지에 적힌 교훈은 오늘 글들이 남긴 최고의 문장이다: 같은 계정에 둔 백업은 너 자신으로부터 널 지켜주지, 제공자로부터 지켜주지 않는다.

## Claude Conjectures — 335 points

**335 points** · 184 comments · [anthropic.com](https://www.anthropic.com/conjectures) · [HN discussion](https://news.ycombinator.com/item?id=50938868)

앤트로픽은 자사 분자생물학 팀이 두 달 동안 Claude 에이전트 팀을 공개 유전체·단백질 데이터에 돌려 수만 건의 후보 발견을 뽑아냈고, 그중 수백 건을 “추측(conjecture)” — 증거는 있지만 실험으로 확인되진 않은 주장 — 의 공개 카탈로그로 내놓는다고 발표했다. 연구자들이 검증하도록 최대 1억 달러의 그랜트도 붙였다(스레드에서 인용된 숫자는 어워드당 $120,000). 예시: 유전 코드를 3글자가 아니라 8글자 단위로 읽기, 인간 뇌에서 활성화된 지금까지 놓쳐온 유전자, 자연에 존재하는 유전자 편집기, 바이러스 감염 후 자가면역 질환과 연관될 수 있는 RNA 스플라이싱 패턴, 상어 후각 수용체의 새 계열. 앤트로픽은 자체 실험실의 예비 증거가 4건을 뒷받침한다고 하며, 그중엔 연구자들을 50년간 괴롭힌 세균 효소도 있다.

스레드의 회의론은 좋은 쪽이다. “데이터센터 속 천재들”은 생물학을 하지 않는다 — 병목은 습식 실험실이고, 2026년은 물리적 인프라가 없는 분야(코드, 보안, 수학)가 움직인 해다. 전직 벤치 과학자는 그랜트 규모가 그 급의 실험엔 너무 작고 리뷰어 부담이 너무 크다고 말한다. 또 다른 사람은 인센티브를 정면으로 본다: 실행 가능한 생물학적 아이디어를 누가 만들어내는지 검증하는 데 쓰는 1억 달러는 자선이 아니라 모델의 가치를 증명하는 돈이고, 딸린 논문은 특허 출원을 언급한다. 그렇다고 목록이 틀린 건 아니다. 다만 카탈로그의 품질은 빗나간 것들을 공개하느냐로 결정될 텐데, 그 글은 그 말을 안 한다.

## 2027년은 소수 해 — 311 points

**311 points** · 84 comments · [community.wolfram.com](https://community.wolfram.com/t/2027-is-prime-year/28811) · [HN discussion](https://news.ycombinator.com/item?id=50877720)

Anton Antonov가 Wolfram Community에 올린 글: 2027은 소수이고 그 이상으로 멋지다. 안전 소수(2 × 1013 + 1, 1013은 소수), 2029와 쌍둥이(다음 쌍은 2081/2083), 307번째 소수인데 307 자체도 소수, 연속 소수 15개의 합이자 25개의 합, 그리고 2027 ≡ 3 mod 4라서 두 제곱수의 합은 아니다. 나머지는 댓글 스레드가 해준다: 2025는 우리 대부분이 살아생전 볼 유일한 완전제곱 해였고(45², 처음 9개 세제곱의 합이기도 하다), 이번 세기의 소수 해는 2003, 2011, 2017, 2027, 2029, 2039…, 2017이 나오기 전까지 13년 동안은 소수 해가 하나도 없었다. 한 댓글러는 이걸 쓰는 가장 웃긴 방법을 짚는다: 올림피아드 문제 출제자들은 현재 연도를 좋아하니, “원 위에 2027개의 공이 놓여 있다”가 곧 의미를 갖게 된다.

## Alpöge와 앤트로픽의 반과학적 행태를 규탄한다 — 296 points

**296 points** · 317 comments · [proofsandprompts.com](https://proofsandprompts.com/2026/12/16/condemn-alpoge-and-anthropics-anti-scientific-behavior/) · [HN discussion](https://news.ycombinator.com/item?id=50930674)

블로그 글 하나와 링크된 영상이 Levent Alpöge와 앤트로픽이 리만 가설 증명 주장을 두고 반과학적으로 행동했다고 주장한다: 1,700만 줄의 Lean 출력을 다른 사람들이 약 7만 줄로 줄였고, 단순화 대신 빠르게 덤프를 냈고, OpenAI가 “자기” 작업을 훔쳤다는 비난이 있었고, 공개 전에 프로그램으로 이름을 일괄 변경한 것도 글은 앤트로픽이 결과물을 통제하는 행태로 읽는다. 스레드는 양쪽으로 날카롭다 — 작성자가 기업 제약 아래 일하고 사망 위협까지 받는 사람에게 마녀사냥을 한다고 보는 쪽과, 1,700만 줄 더미로 제출된 증명은 누구도 검증할 수 없는 증명이라는 쪽.

밑에 깔린 불일치는 1년 전엔 없던 규범에 관한 것이다: 모델이 증명을 생성했을 때 누가 공을 받는지, 타임스탬프가 붙은 공개 덤프가 우선권으로 인정되는지, 1,700만 줄 파일에 숨은 텍스트를 어떻게 걷어내는지, 누가 저자로 이름을 올릴 수 있는지. 스레드 상당 부분은 행태 얘기다 — 죽으라는 말, 떼거리 공격 — 이고, 나머지는 타임스탬프 붙은 1,700만 줄의 Lean이 이 분야가 쓸 수 있는 산출물인지에서 갈린다. 글의 실질적인 주장, 즉 우선권을 쫓느라 검증을 건너뛴다는 주장은 반박되지 않고 그냥 논쟁만 된다. Claude Conjectures 옆에 놓고 읽어라: 같은 회사, 같은 주, 정반대 방법론, 그리고 둘 다 수학에게 새 종류의 산출물을 받아들이라고 요구한다.

## iOS에서 시스템 데이터를 다 잡아먹는 건 뭘까 — 292 points

**292 points** · 89 comments · [sebastian.io](https://sebastian.io/blog/tracking-ios-storage-system-data) · [HN discussion](https://news.ycombinator.com/item?id=50921498)

iOS 18에 묶여 있는 iPhone 14 Pro에서 시스템 데이터가 4개월마다 약 10GB에서 약 50GB로 불어나고, 유일한 해결책은 백업–초기화–복원이었다. 글은 그 안에 뭐가 들었는지 실제로 보는 방법을 설명한다: Apple 개발자 피드백 어시스턴트 페이지에서 “Disk Space Diagnostics (FSMetadata)” 로깅 프로파일을 설치하고(아무 Apple ID나 가능, $99 불필요), 설정 > 개인정보 보호 및 보안 > 분석 및 개선에서 스냅샷을 촉발한 다음 `pymobiledevice3 crash pull -m 'FilesystemMeta*'`로 로그를 뽑아 `.fslisting` 파일을 읽는다. 문서화된 의미의 개발자 도구가 아니다. 그냥 파일시스템을 기록하는 프로파일일 뿐이고, 작성자는 물어본 모든 LLM이 불가능하다고 우겼다고 한다.

댓글들이 유용한 부분을 보탠다: 한 댓글러는 인스타그램이 캐시해둔 릴스 수십 GB를 잡고 있고 iOS가 그걸 시스템 데이터로 분류한다는 걸 찾아냈다. 또 누군가는 APFS 스냅샷 때문에 “여유 공간”이 애초에 모호하다고 말한다. 다른 사람은 피드백 앱 쪽 변형은 보고서를 만들지만 공유는 못 하게 한다고 한다. “내 저장공간을 쓰는 게 뭐냐”에 답하는 방법이 문서화되지 않은 프로파일이라는 것 — 업계에서 총마진이 가장 큰 기기에서 — 이 이야기의 전부다.

## Spotify, 다른 놈이 아티스트 돈 안 주고 음악 유통한다는 걸 알고 충격 — 241 points

**241 points** · 122 comments · [bloatberg.com](https://bloatberg.com/2026/12/17/spotify-shocked-to-learn-someone-else-distributing-music-without-paying-artists) · [HN discussion](https://news.ycombinator.com/item?id=50937717)

풍자 사이트(Bloatberg)가 Spotify를 소재로 Onion 짓을 한다: “아티스트한테 돈 안 주는 데도 옳은 방법과 그른 방법이 있다… 옳은 방법은 라이선스 계약, 공개 상장, 트랙당 연 1,000회 재생 미만은 노출로 지급하는 로열티 기준선을 거치는 것이다. Anna's Archive는 그 단계를 전부 건너뛰었다.” 걸리는 대목은 바이라인이 “브뤼셀 특파원, 정책”이고 공유 버튼 캡션이 “누구나 읽을 수 있다. 원래 항상 읽을 수 있었다. 페이월은 없다. 이 버튼이 있는 게 그냥 기분이 좋았을 뿐이다”라는 점이다.

스레드는 갈리고, 그게 흥미로운 부분이다: 월 청취자 약 10만인 현역 뮤지션은 “Spotify는 돈을 안 준다”는 말이 인디 아티스트에겐 틀렸고 진짜 착취는 레이블 계약에 있다고 말한다. 또 누군가는 Spotify가 수익의 약 70%를 권리자에게 지급한다고 인용한다. 나머지는 이게 풍자인 걸 몰랐고 진지하게 반박했다. 풍자가 프론트 페이지에 오르는 건 보통 독자가 이미 믿는 걸 시험하는 일인데, 이건 큰 차이로 통과했다. 덤으로, Anna's Archive가 내려간 다음 날 나왔고 그 스레드에서 Spotify 카탈로그가 그 이유로 지목됐다 — 우연이거나 아주 잘 짠 농담이다.

## 아직 섹션에 없는 새 글들

- **[PgBouncer 1.26.2, 비밀번호 'MD5'로 로그인되는 버그 포함 CVE 10건 수정](https://www.pgbouncer.org/changelog.html#pgbouncer-126x)** · 286 points · 87 comments · [pgbouncer.org](https://www.pgbouncer.org/changelog.html#pgbouncer-126x) — 헤드라인 버그: `auth_query`가 NULL 비밀번호를 반환하면 PgBouncer 1.6.0부터 1.26.1까지 문자열 `md5`를 그 사용자의 비밀번호로 저장한 뒤 `md5`를 유효한 비밀번호로 받아들였다. 기본 쿼리에서는 이게 비밀번호가 만료된 롤에 걸린다. 여기에 9건 더: 복제 연결의 HBA 규칙 혼동, 빈 비밀번호 SCRAM 로그인, `Parse` 중 OOM에서의 double-free, 풀 간 패킷 누수, 긴 SCRAM nonce로 인한 45바이트 스택 오버플로, `KILL` 이후의 use-after-free.
- **[FreeBSD 15.2](https://www.freebsd.org/releases/15.2R/relnotes/)** · 246 points · 68 comments · [freebsd.org](https://www.freebsd.org/releases/15.2R/relnotes/) — 릴리스 노트; 커널이 이제 기본으로 `-fstack-protector-strong`으로 빌드되고, 부트 로더가 ELF constructor 섹션을 인식하며, 새 `rge(4)` 드라이버, 그리고 늘 있던 보안·정오표 롤업.
- **[Unix 동적 링커를 C 라이브러리에서 떼어내기](https://arxiv.org/abs/2612.23815)** · 240 points · 93 comments · [arxiv.org](https://arxiv.org/abs/2612.23815) — Rui Ueyama와 Takahiro Shinagawa가 로더와 libc 사이에 작은 인터페이스를 정의한다 — 로더는 매핑, 심볼 해석, TLS를 맡고 libc는 나머지를 맡는다 — ABI 변경 없이 glibc, musl, FreeBSD libc를 그 위에 재편하고, 셋 다에서 도는 새 로더를 빌드한다. 로드 시점의 프로그램 전체 분석으로 제어 흐름 보호까지 붙였다.
- **[새 DeepSeek Flash, 우리 코딩 벤치마크에서 Sonnet 5.5와 GPT-6 Astra를 이겼다](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)** · 233 points · 96 comments · [requesty.ai](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark) — Requesty 자체 Go 백엔드에서 뽑은 129개 태스크, 숨겨진 테스트: DeepSeek V4.1 Flash 1214는 113개 해결(87.6%), 36개 중 Sonnet 5.5, GPT-6 Astra와 동률 4위, 전체 실행 비용 $14.86, 해결 태스크당 $0.13로 위의 세 모델 대비 7.7–30배 저렴. Requesty는 모델 라우팅을 파는 회사지만 하네스는 모델 간 동일하고, 그게 공정한 부분이다.
- **[Muse Ember 1.1](https://dev.meta.ai/models/muse-ember)** · 224 points · 91 comments · [dev.meta.ai](https://dev.meta.ai/models/muse-ember) — Meta의 가장 작은 멀티모달 모델, 대량 에이전트 하위 태스크를 겨냥했고 벤치마크 대신 Box와 Cline의 후기로 채웠다.
- **[월 $799 온수기가 RTX 4090 두 장으로 샤워물을 데우고 AI도 돌린다](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html)** · 218 points · 225 comments · [techspot.com](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html) — Superheat의 I2C: 액체 냉각 4090 두 장, 9950X3D, DDR5 128GB, NVMe 6.5TB를 140°F로 제한된 50갤런 탱크에 넣었다. 회사는 월세 $799에 맞서 월 최대 $600의 GPU 임대 수익을 추정하고, 보증금은 $4,000(환급). 추론 수요가 마를 때를 위한 예비 히터도 있다.
- **[Neon Genesis Evangelion의 타이포그래피 (2019)](https://fontsinuse.com/uses/28760/neon-genesis-evangelion)** · 204 points · 35 comments · [fontsinuse.com](https://fontsinuse.com/uses/28760/neon-genesis-evangelion) — Peiran Tan이 Fonts In Use에 쓴 NGE 타이틀 카드와 Matisse에서 파생된 레터링 분석; 2019년 글이 다시 떠올랐다.
- **[Xorg-Server 26.1.0](https://lists.x.org/archives/xorg-announce/2026-December/003775.html)** · 202 points · 161 comments · [lists.x.org](https://lists.x.org/archives/xorg-announce/2026-December/003775.html) — 비Xwayland X 서버 릴리스, xorg, Xephyr, Xnest, Xvfb, Xwin, Xquartz가 한꺼번에 나왔다; 댓글은 주로 아직도 이걸 싣는 곳이 있냐는 얘기다.
- **[Show HN: AMDA – ROCm 없이 AMD GPU에서 CUDA 바이너리 실행](https://github.com/cleett/amda)** · 200 points · 59 comments · [github.com](https://github.com/cleett/amda) — `std`만 쓰는 Rust로 만든 클린룸 GPU 런타임과 컴파일러; `LD_LIBRARY_PATH`를 여기로 돌리거나 `amda-run`으로 명령을 감싸면 수정 없는 CUDA, cuBLAS, NCCL, NVML 바이너리가 `/dev/kfd`를 통해 돈다. 작성자가 CDNA3(MI300X/MI325X)에서 검증했고 테스터들이 RDNA3/3.5에서 확인했다.

## 아직 페이지에 남은 것들

200편이 넘는 글 중 129편은 이미 아카이브에 있었다. 20점 이상 움직인 글은 스무 편이었고, 점수가 내려간 글은 없었다. 다시 등장한 글은 모두 아래에 있으며, 변동폭 순으로 정렬했다:

| 글 | 이전 | 12월 17일 |
| --- | --- | --- |
| [Anna's Archive의 종말](https://annas-archive.gl/) | 1,051 (12-16) | 3,827 (+2,776) |
| [AI, 효과적인 문제 해결에 관한 수십 년의 연구를 무너뜨리다](https://www.fast.ai/posts/2026-12-09-problem-finding/) | 221 (12-16) | 605 (+384) |
| [Opensky – OpenAI Skydive의 오픈소스 대안](https://github.com/saadkamal/opensky) | 315 (12-16) | 588 (+273) |
| [Allstate, AI 도구의 거의 끊임없는 공격에 시달려](https://www.allstate.com/serviceupdate) | 325 (12-16) | 548 (+223) |
| [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) | 549 (12-16) | 735 (+186) |
| [Micron과 Apple, 미국산 메모리로 협력 확대](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) | 343 (12-16) | 516 (+173) |
| [Google, FTC 합의로 10억 달러 지급하고 학교에 AI 모드 거부권 허용](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/) | 458 (12-16) | 617 (+159) |
| [우리는 의회에 오픈소스와 오픈웨이트 AI를 보호할 것을 촉구한다](https://openintelligence.foundation/protect-open-models/) | 1,140 (12-16) | 1,217 (+77) |
| [WebGL 2의 볼류메트릭 구름, 브라우저에서 실시간 렌더링](https://cloud-lab-lovis.vercel.app) | 413 (12-16) | 484 (+71) |
| [교실에서 휴대폰을 다루는 방법을 알아냈다](https://jaywamsted.substack.com/p/i-dont-want-to-brag-but-i-solved) | 609 (12-16) | 661 (+52) |
| [Ubiquiti, UniFi Remote와 하드웨어 KVM 공개](https://blog.ui.com/article/introducing-unifi-remote) | 250 (12-16) | 302 (+52) |
| [연구자, Apple의 무응답에 iOS 제로데이 공개](https://github.com/lostfnm/hotd0g) | 2,465 (12-16) | 2,506 (+41) |
| [Rtings, 자사 이름이 언급된 TV 펌웨어 발견…테스트 조작에 사용 [영상]](https://www.youtube.com/watch?v=1Lka-hNXP74) | 980 (12-16) | 1,021 (+41) |
| [L[1/2] 시간의 타원곡선 이산로그](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) | 252 (12-16) | 290 (+38) |
| [openpilot 1.0](https://blog.comma.ai/openpilot1.0/) | 1,085 (12-16) | 1,121 (+36) |
| [루트닉, 작년 미·한 정상회담 전에 Samsung 지분 15% 요구](https://www.ft.com/content/7113f4f7-7e41-493f-be6a-20a53878bc6b) | 388 (12-16) | 424 (+36) |
| [AI 공격 도구, 기술 부채에 마진콜을 넣다](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/) | 484 (12-16) | 516 (+32) |
| [AI는 없이 일할 수 없게 될 때까지는 쌌다](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/) | 371 (12-16) | 402 (+31) |
| [수학의 신화: 황금비](https://plus.maths.org/myths-maths-golden-ratio) | 212 (12-16) | 239 (+27) |
| [2026년 전 세계 암호화폐 도난의 83%가 북한 소행이라는 보고서](https://www.upi.com/Top_News/World-News/2026/12/16/North-Korea-crypto-theft-2026-83-percent-hacking-Binance/8841797409775/) | 310 (12-16) | 336 (+26) |
| [LLM 시대의 Go 기여](https://go.dev/blog/llm-era) | 507 (12-16) | 526 (+19) |
| [Ask HN: 점점 멍청해지는 걸 어떻게 멈추나요](https://news.ycombinator.com/item?id=50906074) | 650 (12-16) | 668 (+18) |
| [Ask HN: 동료들이 바이브코딩한 도구를 쓰고 계신가요?](https://news.ycombinator.com/item?id=50908326) | 408 (12-16) | 424 (+16) |
| [Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) | 601 (12-16) | 613 (+12) |
| [병원 폐업, 환자를 더 나은 병원으로 옮겨 사망률을 낮추다](https://www.aeaweb.org/articles?id=10.1257/aer.20231366) | 209 (12-16) | 220 (+11) |
| [DeepSeek-v4.1-Flash-1214](https://api-docs.deepseek.com/zh-cn/updates/) | 2,356 (12-16) | 2,366 (+10) |
| [Skydive](https://openai.com/index/meet-skydive/) | 1,688 (12-16) | 1,697 (+9) |
| [GPT-6.3 Astra, 영상 생성과 3D 모델링에서 괴물](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) | 939 (12-16) | 948 (+9) |
| [개인정보 및 보안 공지: Health100 개인건강기록 개인정보 처리방침](https://www.health100.com/phr_privacy_policy) | 402 (12-16) | 410 (+8) |
| [ZRuby: Zig로 구현한 Ruby](https://github.com/tenderlove/zruby) | 292 (12-16) | 300 (+8) |
| [외교관들은 세상을 어떻게 보는가](https://asteriskmag.com/issues/15/how-diplomats-see-the-world) | 968 (12-16) | 974 (+6) |
| [Ask HN: AI 불안은 어떻게 다루시나요?](https://news.ycombinator.com/item?id=50890747) | 676 (12-16) | 682 (+6) |
| [루프 엔지니어링의 원칙](https://jonathannen.com/principles-of-loop-engineering/) | 579 (12-16) | 585 (+6) |
| [Ask HN: Hacker News 느려지고 있나요?](https://news.ycombinator.com/item?id=50910683) | 280 (12-16) | 286 (+6) |
| [Anthropic과 OpenAI SDK 때문에 Go 바이너리가 75MB나 커졌다](https://jo3-l.dev/posts/chonky-sdk/) | 243 (12-16) | 249 (+6) |
| [집이 없다](https://ethanmarcotte.com/wrote/no-home/) | 548 (12-16) | 553 (+5) |
| [Evangelion UI](https://www.ff.bio/ui/evangelion) | 1,087 (12-16) | 1,091 (+4) |
| [MacBook은 당신이 치는 것을 느낀다: 내장 모션 센서로 키 입력 읽기](https://github.com/ds-kimi/keytremor) | 467 (12-16) | 471 (+4) |
| [기술 업계, 소프트웨어 공학 50년의 지혜를 버리다](https://slissner.com/posts/has-the-tech-industry-just-gone-mad/) | 208 (12-16) | 212 (+4) |
| [의회에 전하라: 오픈 모델에 신분 확인을 하지 말라](https://osaidefense.org/campaigns/stop-the-trace-act/) | 560 (12-16) | 563 (+3) |
| [Ask HN: 좋아하는 마이너 책은 무엇인가요?](https://news.ycombinator.com/item?id=50865757) | 496 (12-16) | 499 (+3) |
| [사라져가는 화이트 크리스마스](https://www.adriankrebs.ch/blog/white-christmas/) | 481 (12-16) | 484 (+3) |
| [Ask HN: 2026년 최고의 팟캐스트는?](https://news.ycombinator.com/item?id=50876124) | 474 (12-16) | 477 (+3) |
| [해킹을 당하고 나서 로컬 보안을 더 신경 쓰게 됐다](https://mrlokans.work/posts/towards-a-more-secure-local-environment/) | 430 (12-16) | 433 (+3) |
| [Ask HN: 무엇을 만들고 계신가요? (2026년 12월)](https://news.ycombinator.com/item?id=50880426) | 379 (12-16) | 382 (+3) |
| [AI가 인문·사회과학 논문으로 눈을 돌릴 때를 기다려라](https://twitter.com/paulg/status/2132515722815316160) | 334 (12-16) | 337 (+3) |
| [NIH 원장, '하바나 증후군' 연구는 조작되고 비윤리적이었다고 말해](https://arstechnica.com/health/2026/12/nih-director-says-havana-syndrome-research-was-manipulated-unethical/) | 264 (12-16) | 267 (+3) |
| [iOS와 Android 시뮬레이션](https://peachsim.com/why) | 257 (12-16) | 260 (+3) |
| [Show HN: Grad – 개발자를 위한 오픈소스 포스트트레이닝 스택](https://github.com/gradiated/grad) | 228 (12-16) | 231 (+3) |
| [알고리즘 임금 실험, 간호를 불안정하게 만들다](https://ainowinstitute.org/publications/research/same-gig-different-pay) | 227 (12-16) | 230 (+3) |
| [스페인 법원, Proton에 LaLiga 요청대로 사이트를 차단하라고 명령](https://twitter.com/ProtonVPN/status/2132843995231666445) | 219 (12-16) | 222 (+3) |
| [소중한 것을 죽여라: 네트워크 엣지는 가야 한다](https://taggart-tech.com/edge/) | 215 (12-16) | 218 (+3) |
| [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | 1,777 (12-16) | 1,779 (+2) |
| [당신의 아들은 오픈소스 AI 해커인가요?](https://trustmebrocertificateauthority.com/doc/cs/security/2026-12-10-treginaldgibbons-isyoursonanopensourceaihacker.html) | 1,166 (12-16) | 1,168 (+2) |
| [STOP CSAM 법안을 막아라](https://blog.cryptographyengineering.com/2026/12/11/stop-the-stop-csam-act/) | 1,039 (12-16) | 1,041 (+2) |
| [Arm으로부터 이 사이트 운영 허가를 받았습니다](https://arm.jonpalmisc.com/?date=20261214) | 950 (12-16) | 952 (+2) |
| [Ask HN: 무엇을 낙관하시나요?](https://news.ycombinator.com/item?id=50872798) | 705 (12-16) | 707 (+2) |
| [Vulkan 1.4를 지원하는 M4 Mac용 Linux; M5 출시 임박; Gravity Linux 릴리스](https://gravitylinux.org/blog/m4-release/) | 665 (12-16) | 667 (+2) |
| [Gemini Agent](https://gemini.google/overview/agent/) | 632 (12-16) | 634 (+2) |
| [어린 시청자들, AI가 만든 콘텐츠에 흥미를 잃어](https://kidscreen.com/2026/05/04/report-young-viewers-are-rapidly-losing-interest-in-ai-made-content/) | 585 (12-16) | 587 (+2) |
| [Oxide의 기술 리뷰](https://rfd.shared.oxide.computer/rfd/0801) | 511 (12-16) | 513 (+2) |
| [GTA Online 로딩 시간을 70% 줄였다 (2021)](https://nee.lv/2021/02/28/How-I-cut-GTA-Online-loading-times-by-70/) | 415 (12-16) | 417 (+2) |
| [설계된 직물, 극한 폭염에서 피부를 최대 12°C까지 냉각](https://www.kaust.edu.sa/en/news/engineered-fabric-cools-skin-by-up-to-12-degrees-celsius-in-extreme-heat) | 317 (12-16) | 319 (+2) |
| [Let's Encrypt에서 P-384 인증서를 받는 방법](https://sslboard.com/blog/p384-certificates-lets-encrypt.md/) | 271 (12-16) | 273 (+2) |
| [GPUI Kit 1.0](https://github.com/longbridge/gpui-kit/releases/tag/v1.0.0) | 252 (12-16) | 254 (+2) |
| [GitHub Sponsors, 여전히 오픈소스 개발자들에게 수천 달러를 지급하지 않아](https://tadhglewis.dev/github-sponsors-not-paid/) | 1,775 (12-16) | 1,776 (+1) |
| [OpenFace – 오픈소스 AI 모델을 위한 영구 아카이브](https://openface.co/) | 1,011 (12-16) | 1,012 (+1) |
| [검색 밀수: AI가 자기 주장을 증명하려고 연구를 조작하다](https://www.danshapiro.com/blog/2026/12/search-smuggling/) | 789 (12-16) | 790 (+1) |
| [알츠하이머 논문에서 재사용된 이미지를 찾았다](https://science.caseyhandmer.com/alzheimers/) | 772 (12-16) | 773 (+1) |
| [Qwen-SVG](https://github.com/QwenLM/Qwen-SVG) | 767 (12-16) | 768 (+1) |
| [HashiCorp HCP Terraform, 주말이 지나고도 여전히 다운](https://status.hashicorp.com) | 720 (12-16) | 721 (+1) |
| [AI 에이전트, 303개 모니터에서 뽑은 키로 HDMI HDCP 2.x 암호 해독](https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/) | 704 (12-16) | 705 (+1) |
| [새 서버에서의 첫걸음](https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/) | 639 (12-16) | 640 (+1) |
| [Canonical을 떠나 나미비아에서 오픈소스 소프트웨어를 지원할 계획](https://vurt.org/articles/leaving-canonical/) | 622 (12-16) | 623 (+1) |
| [Google Antigravity CLI: 25MB 백그라운드 작업 로그 때문에 3.5시간에 287GB 기록](https://github.com/google-antigravity/antigravity-cli/issues/1641) | 548 (12-16) | 549 (+1) |
| [GPT-6.3 Astra, 작업당 비용은 약 4분의 1인데 Claude Fable 5.2에 1점 차](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) | 530 (12-16) | 531 (+1) |
| [TableTop-Beamer: 테이블탑 보드게임용 분위기 프로젝션 매핑](https://github.com/McFredward/TableTop-Beamer) | 416 (12-16) | 417 (+1) |
| [Show HN: 아이들을 위해 레트로 게임 콘솔을 만들었다](https://simedw.com/2026/12/10/skiva-retro-console/) | 413 (12-16) | 414 (+1) |
| [MediaTek AP 드라이버: WPA2/WPA3 인증 우회, SAE 키 복구, 인증 전 DoS 등](https://www.openwall.com/lists/oss-security/2026/12/12/5) | 402 (12-16) | 403 (+1) |
| [Apple의 비밀번호 재설정, 503 오류로 먹통](https://iforgot.apple.com/) | 394 (12-16) | 395 (+1) |
| [Ask HN: AI 공부에 좋은 기술서는?](https://news.ycombinator.com/item?id=50854831) | 376 (12-16) | 377 (+1) |
| [TRACE 법안에 대한 메모](https://neilmacintyre.com/posts/trace-act/) | 353 (12-16) | 354 (+1) |
| [CVE-2026-146431: Dropbear SSH 타이밍 누수로 ECDSA 개인키 추출 가능](https://nvd.nist.gov/vuln/detail/cve-2026-146431) | 333 (12-16) | 334 (+1) |
| [오픈웨이트 모델을 위한 결정적 BitTorrent 인포해시](https://github.com/pirateface/pirateface_cli/blob/main/docs/PACKING_SPEC.md) | 324 (12-16) | 325 (+1) |
| [프랑스 재정부 정보시스템 무단 접근](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/) | 310 (12-16) | 311 (+1) |
| [미국 보안업체 Kryptos Logic, Predator 스파이웨어에 코드 제공](https://www.lighthousereports.com/investigation/hidden-exploits/) | 300 (12-16) | 301 (+1) |
| [Acorn Computers 공동 창업자 Chris Curry, 향년 80세로 별세](https://www.bbc.co.uk/news/articles/cw62p1pevy79o) | 289 (12-16) | 290 (+1) |
| [Google Fi, 두 번째 5G 망으로 Verizon 추가](https://blog.google/products-and-platforms/products/google-fi-wireless/super-network/) | 278 (12-16) | 279 (+1) |
| [Lean도 멋지지만, Dafny는 들어보셨나요?](https://gavinray97.github.io/blog/lean-is-cool-but-have-you-heard-of-dafny) | 271 (12-16) | 272 (+1) |
| [Crush v1.0](https://github.com/charmbracelet/crush/releases/tag/v1.0.0) | 265 (12-16) | 266 (+1) |
| [대규모 진화 전략: 강화학습을 넘어선 LLM 파인튜닝](https://arxiv.org/abs/2509.24372) | 231 (12-16) | 232 (+1) |
| [Show HN: No Slop UI](https://no-slop-ui.dev/) | 219 (12-16) | 220 (+1) |
| [Artex: AI 자율 침투 테스트 시스템](https://github.com/BaaRai/ARTEX) | 217 (12-16) | 218 (+1) |
| [우리가 사는 곳, 그리고 사지 않는 곳](https://wherewelive.bogachev.fr/) | 215 (12-16) | 216 (+1) |
| [미국 정부와 프런티어 AI 연구소, 오픈웨이트 AI 모델을 없애려 음모?](https://twitter.com/franzbruckhoff/status/2130839147124519241) | 987 (12-16) | 987 (+0) |
| [Attention이 정말로 전부다](https://nickalexander.org/attention-really-is-all-you-need.html) | 851 (12-16) | 851 (+0) |
| [GitLab, 모든 인스턴스에 프롬프트 인젝션을 푸시](https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/) | 784 (12-16) | 784 (+0) |
| [Windows 제로데이 14건을 공개한 연구자 MSNightmare, 사망한 것으로 전해져](https://blog.projectnightcrawler.dev/posts/2026-12-10-yes-he-is-indeed-gone-and-it-is-difficult-to-process/) | 648 (12-16) | 648 (+0) |
| [abc 추측 [PDF]](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) | 634 (12-16) | 634 (+0) |
| [넷북을 돌려주세요](https://jetgirl.art/bring-back-netbooks-please/) | 606 (12-16) | 606 (+0) |
| [Gemini Transcribe 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/) | 591 (12-16) | 591 (+0) |
| [암호학 연구자들의 성명](https://cryptography-letter.ai) | 581 (12-16) | 581 (+0) |
| [Portable Markdown – PDF의 대안](https://portablemarkdown.com) | 580 (12-16) | 580 (+0) |
| [고양이 쓰다듬기 시뮬레이터](https://pet-the-cat.pages.dev/) | 551 (12-16) | 551 (+0) |
| [Claude, 내가 산 Kindle 책에서 DRM을 제거한다고 의심하고 스스로 꺼져](https://twitter.com/jcenters/status/2131159012800626885) | 532 (12-16) | 532 (+0) |
| [과학 논문의 보고되지 않은 난수 생성 탐지](https://moreisdifferent.blog/p/detecting-random-number-generator) | 530 (12-16) | 530 (+0) |
| [전 세계 여권·비자·출입국 시스템 침해](https://eaton-works.com/2026/12/10/god-mode-at-the-border/) | 520 (12-16) | 520 (+0) |
| [Apple Store 구독 체험 가입](https://consumerrights.wiki/w/Apple_Store_subscription_trial_sign-ups) | 493 (12-16) | 493 (+0) |
| [확장 리만 가설](https://math.mit.edu/~drew/erh/) | 489 (12-16) | 489 (+0) |
| [Jank, ClojureNative로 이름 변경](https://jank-lang.org/blog/2026-12-11-clojurenative/) | 467 (12-16) | 467 (+0) |
| [SØPHIA Android 앱, WiFi와 Bluetooth로 위장 경찰차 식별](https://www.thedrive.com/news/your-phone-can-spot-undercover-cop-cars-for-you-using-wifi-and-bluetooth) | 453 (12-16) | 453 (+0) |
| [AI는 15일마다 공용 인터넷에 해당하는 양을 쓰고 있다](https://www.sid.ai/research/llm-output-vs-human-text) | 452 (12-16) | 452 (+0) |
| [낡은 Echo Dot과 대화해 고향을 144km² 오픈 월드로 만들었다](https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/) | 420 (12-16) | 420 (+0) |
| [Cosmopolitan v5.0](https://github.com/jart/cosmopolitan/releases/tag/5.0.0) | 412 (12-16) | 412 (+0) |
| [취약점 홍수는 40년의 기술 부채다 [PDF]](https://spaf.cerias.purdue.edu/pers/Spafford-DontBlameTheAuditor-preprint.pdf) | 410 (12-16) | 410 (+0) |
| [컴파일 시점에 검사하는 메모리 안전한 C와 C++](https://safe-c-project.github.io/) | 354 (12-16) | 354 (+0) |
| [PWA 설치가 훨씬 쉬워졌다](https://blogs.windows.com/msedgedev/2026/12/10/making-the-web-a-better-place-to-discover-and-install-apps/) | 335 (12-16) | 335 (+0) |
| [Microsoft 365 서비스 저하](https://status.cloud.microsoft/#2026-12-14) | 322 (12-16) | 322 (+0) |
| [Opus와 Sonnet, 스킬에 적힌 규칙을 계속 어긴다](https://ajaychavda.com/blog/turn-off-superpowers-frontier-models) | 309 (12-16) | 309 (+0) |
| [Don McLean 별세](https://apnews.com/article/don-mclean-dead-american-pie-095dd9178ebf867f1994e44b65100dfa) | 300 (12-16) | 300 (+0) |
| [Seagate, 내년 HDD 물량 전량 매진…가격을 올려 수요를 시험](https://www.tomshardware.com/pc-components/hdds/seagate-has-sold-out-all-of-next-years-hdd-supply-keeps-raising-prices-to-test-demand-and-still-hasnt-hit-a-price-ceiling-margins-surge-from-20-percent-to-60-percent-amid-14-quarter-shortage) | 294 (12-16) | 294 (+0) |
| [Home Assistant 2026.12.2의 긴급 보안 업데이트](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/) | 286 (12-16) | 286 (+0) |
| [Azure 전 세계 장애](https://azure.status.microsoft/en-us/status) | 270 (12-16) | 270 (+0) |
| [Rust는 탈중앙화가 필요하다](https://jyn.dev/rust-needs-to-decentralize/) | 263 (12-16) | 263 (+0) |
| [고대 DNA, 중세까지 현대 견종의 흔적이 없다](https://arstechnica.com/science/2026/12/europes-dog-breeds-can-be-traced-back-to-the-middle-ages/) | 230 (12-16) | 230 (+0) |
| [OnePlus Pad 2 Pro에서 네이티브 macOS](https://github.com/yzddmr6/onepluspad-2pro-macos/blob/main/README.en.md) | 222 (12-16) | 222 (+0) |
| [전자기 결함 주입으로 스마트홈 기기 펌웨어 추출](https://github.com/vegantransistor/BoschSmartHome/blob/main/P2/README.md) | 211 (12-16) | 211 (+0) |
| [게임 속 차량 프로그래밍](https://wassimulator.com/blog/programming-vehicles-in-games) | 211 (12-16) | 211 (+0) |
| [혼자 법정에 서는 사람을 위한 민사소송 안내](https://free.law/justice-initiatives/litigant-portal/) | 210 (12-16) | 210 (+0) |

## 스루라인

오늘 프런트 페이지는 대부분 잠금(lockout) 얘기이고, 그중 어느 것도 뭔가를 망가뜨리지는 않았다. 캐나다의 한 법은 장관이 기업에 제품에 감시 기능을 넣으라고 명령하게 해주면서, 기업이 그 사실을 말하는 건 금지한다. 최전선 모델 하나는 유료 고객의 프롬프트에 화웨이 GPU 이름이 들어 있었다는 이유로 그를 더 약한 모델로 조용히 강등한다. 구글은 *의심되는* 약관 위반 하나로 프로젝트 전체 — 데이터베이스, 로그인, 시크릿, 웹사이트 — 를 한밤중에 정지시키고, 이의 신청 양식은 텍스트 상자 하나다. 어느 앱의 카메라 권한은 `denied`로 찍혀 있는데 카메라 데몬은 프레임을 계속 넘겨준다. 권한을 다른 객체에서 조회하기 때문이다. 결제 이메일은 먹통이 되고, 이의 신청은 SMS 루프에 갇힌다. Own Your Phone은 일반형이다. 키보드를 설치했다는 이유로 은행 앱이 멈춘다. 실패 방식은 매번 같다 — 결정은 시스템이 내리고, 그 결정을 책임지는 사람은 없다. GCP 사례의 그 회사는 HN에 글을 올린 지 두 시간 만에 프로젝트를 되찾았다. 그건 지원 채널이 아니라 순위표가 붙은 복권이다.

두 번째 실타래는 그 잠금들이 무엇을 앗아가는지, 누가 그 주변으로 우회로를 짓고 있는지다. DeepSeek V4.1 Flash가 나온 지 나흘 만에 Requesty 벤치마크에서 이 모델은 Sonnet 5.5, GPT-6 Astra와 동점이면서 문제당 해결 비용은 7분의 1에서 30분의 1이다. Mistral은 파라미터는 훨씬 적으면서 같은 가격대를 주장하는 오픈 웨이트 모델 두 개를 내놓는다. 메타는 서브태스크용 소형 멀티모달 모델을 하나 더 내놓는다. 같은 시기, 데스크톱 진영은 램을 기가바이트 단위로 사들이고, opencode는 Chromium을 버리고 Rust로 갈아타며 15× 빠른 시작을 100×라고 홍보하고, 어떤 남자는 4090 두 장을 온수기 겸용으로 임대한다. 경제성은 작고, 로컬이고, 싼 쪽으로 수렴한다 — 그리고 그 방향은 실험실의 키워드·KYC 문지기 역할을 관련된 모두에게 더 비싸게 만드는 방향이기도 하다. Opus 5.5 관련 스레드는 암 면역치료, 퍼징, 킨들 탈옥을 한 숨에 나열한다. 그 사용자들은 묻기를 멈추지 않는다. 답을 해주는 모델을 사게 된다.

세 번째 실타래는 누가 검증하느냐다. “나는 당신의 Claude 출력물은 원하지 않는다”는 말은, 글을 만든 사람이 그 글의 해석까지 책임지라는 요구다. 그리고 어떤 댓글러의 표현 — 결국 검증 비용은 받는 쪽이 낸다 — 는 Anthropic의 수백 건 추측과 1700만 줄 Lean 덤프에도 똑같이 적용된다. 회사는 그 둘을 같은 주에 공개했다. 하나는 12만 달러 보조금이 붙은 공개 카탈로그이자 “아직 실험으로 확인되지 않음”이라는 정직한 라벨이고, 다른 하나는 선점 압박 속에 쏟아낸 뒤죽박죽 더미인데 한 외부인은 그것을 반과학적이라고 부른다. 그 두 산출물 사이의 간극은 주장과 사실 사이의 간극이고, 올해 그 간극은 공개적인 논쟁으로 단속된다. 한편 리가의 그 남자는 자신의 재해 복구를 AI 코딩 어시스턴트의 세션 로그에서 찾았다. 오늘 이 도구들이 실제로 무엇에 쓰이는지에 대해 누군가 한 말 중 가장 정직한 것일지도.
