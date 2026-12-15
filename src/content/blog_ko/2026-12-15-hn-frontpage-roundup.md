---
title: "해커 뉴스 프런트 페이지 라운드업 — 2026년 12월 15일"
pubDate: 2026-12-15
description: "다섯 달 동안 Apple이 침묵하자 제로데이로 공개된 iOS 샌드박스 탈출, 권한도 마이크도 필요 없는 키보드 로거, Oxide의 리뷰 원칙, 그리고 LLM 기여가 메인테이너에게 어떤 비용인지에 대한 Go 팀의 숫자."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "ko"
---

랭크된 500개 id 중 120개가 13:00 PST 기준으로 200점을 넘었다. 어제보다 46개 적다. 점수가 빠진 게 아니라, 새 글이 밀어내면서 500개짜리 창이 줄어든 것이고, 어제의 200점짜리 글들은 그 창의 꼬리로 밀려났다. 오늘 120개 중 99개는 이미 아카이브에 있다. 남은 21개가 새 글인데, 그중 하나는 2021년 GTA Online 글이라 이 페이지에 예전에도 올라왔을 만큼 오래된 것이다.


## Apple이 응답하지 않자 연구자가 iOS 제로데이를 공개 — 1,229 points

**1,229 points** · 572 comments · [github.com](https://github.com/lostfnm/hotd0g) · [HN discussion](https://news.ycombinator.com/item?id=50906571)

iOS 15.0부터 27.3(RC)까지 뚫리는 샌드박스 탈출 exploit을 동작하는 코드로 공개했고, README에 버그를 끝까지 따라가며 설명해뒀다. 진입점은 Shortcuts 뒤에 있는 데몬 `siriactionsd`. 이 녀석이 `com.apple.siri.VoiceShortcuts.xpc` 서비스와 `VCVoiceShortcutManagerXPCInterface`를 내준다. 그 안의 `resolveBookmarkData:completion:` 메서드는 호출자가 넘긴 북마크를 해석하는데, 바로 옆에 붙어 있는 거의 똑같이 생긴 `resolveFilePath:workflowID:completion:`과 달리 `accessSpecifier.allowFileBookmarksAccess`를 전혀 확인하지 않는다. 있어야 했던 패치에 대한 저자의 한 줄 요약: "Apple이 그냥 체크 넣는 걸 깜빡한 것 같음 LOL." 이 경로에서는 북마크의 무결성 블롭도 검증되지 않으니, 진짜 블롭은 그대로 두고 provider와 item만 아무거나로 바꿔 끼울 수 있다.

그렇게 해서 손에 들어오는 건 샌드박스 확장이 붙은 URL 하나다. 이걸 쓸모 있는 걸로 바꾸려고 저자는 `PhotosFileProvider`의 경로 순회(`../../../../Data/Application`)와 `LocalStorage`를 통한 inode 조회를 엮는다. 그 결과 `mobile` 소유 파일에 대한 `/private/var/mobile/Containers`, `/private/var/mobile/Media`, `/private/var/mobile/Library` 읽기와 쓰기가 가능해진다. 빠지는 건 Keychain, TCC, 그리고 살아 있는 Health. 커널 코드 실행은 아니고 "누구나 니 폰 루팅할 수 있다"는 얘기도 아니다. 그래도 모든 앱의 컨테이너는 사용자가 그 앱들에 쳐 넣은 전부다.

읽어야 할 부분은 공개 경위다. 2026년 7월 24일, 다섯 달 전에 신고했고 리포트는 "움직이지 않았고", 그러다 "2026년 가을 수정 예상 시점이 어느 날 그냥 사라졌다". 최소한 두 명이 이미 이 exploit을 갖고 있다는 게 저자의 논리다. 쥐고 있는 대신 터뜨리는 이유. 스레드 반응은 깔끔하게 갈린다. 대부분은 Apple 보안 트리아지를 깐다. 한 명은 공개 전에 데드라인을 걸지 않은 이유를 묻는다. 또 한 명은 README에서 건조한 대목을 짚는다. 이게 WebKit 버그와 엮이면 악성 앱은 필요 없고, 광고 한 번 보는 것으로 충분하다는 것.

## GPT-6.3 Astra는 영상 생성과 3D 모델링에서 괴물 — 883 points

**883 points** · 414 comments · [simonwillison.net](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) · [HN discussion](https://news.ycombinator.com/item?id=50899404)

Astra가 GA된 지 48시간 뒤에 Simon Willison이 직접 써본 글. 흥미로운 건 비디오 모델이 없다는 점이다. OpenAI가 올해 초 Sora를 접었으니 Astra는 다른 모든 걸 만들 때와 같은 방식으로 영상을 만든다. 레퍼런스 프레임용 `image_gen`, 그다음은 코드. 그의 예시에서 모델은 이미지 여섯 장을 뽑고 30초짜리 클립용 커스텀 C++ 애니메이션 엔진을 짰다. 글에는 모델이 스스로 써낸 이미지 프롬프트도 그대로 실려 있다("거의 무례할 정도로 감상적인 하이퍼리얼 CGI… 순수 키치… 상 받은 바이럴 소셜 미디어 슬롭").

데모만 되는 게 아니라는 증거가 스레드 세 개 분량이다. 한 댓글러의 벤치마크 — "자동차 충돌 시뮬레이션 엔진, 렌더러, 물리를 설계하고, AI 관련 농담 하나 넣고, 잔해에 시럽을 부어라" — 는 Fable 5.2에서 포화 상태였는데 이제는 확실히 뚫린다. Fable 6.2가 $200 플랜으로 일주일을 쓴 작업을 Astra는 더 빨리 끝낸다. WW2 산업 기계 3D 모델을 만드는 댓글러는 Astra 6.3이 Opus 5.5를 대체했고 같은 작업에 월 한도의 20–30%를 쓴다고 한다. 또 다른 사람은 물웅덩이 다섯여섯 개 딸린 생성 환경을 링크하며 3시간 일감이라고 말한다.

간직할 만한 회의론은 답글들에 있다. 링크된 데모에는 사람이 바로 알아채는 오류가 있고, 곳곳에서 기어가는 속도로 느려진다. 그리고 "괴물"은 코드 생성기 + 렌더러다. 살아남는 주장은 비용 쪽이다. "코드는 이제 싸고 일회용이니, 평소라면 말도 안 될 상황에서도 코드가 모든 문제의 해법이 된다." 벤치마크가 3D 작업이라면 정작 측정되는 건, 사람을 루프에 넣지 않고 모델이 지오메트리 코드를 얼마나 잘 쓰는지와 그게 월 $200 한도를 얼마나 먹는지다.

## 집이 없다 — 534 points

**534 points** · 216 comments · [ethanmarcotte.com](https://ethanmarcotte.com/wrote/no-home/) · [HN discussion](https://news.ycombinator.com/item?id=50894248)

Ethan Marcotte는 클라이언트 디자인을 하던 중, 캔버스 위에 "무엇을 하려는 건가요?"라고 묻는 모달이 뜨는 걸 봤다. 마이크 아이콘은 파랗게 켜져 있었다. 그의 반응은 진단에서 공황으로 흘러간다. 오디오는 어디 저장되는지, 누가 처리하는지, 학습 데이터인지. 그러다 더 긴 논증으로 간다. 직사각형이나 옮기려고 모든 앱의 권한 요구를 하나하나 판단해야 하는 게 지겹다는 것. 글은 그걸 관통하는 문장으로 끝난다. "그걸 선택지로도 고려하지 않을 tech 업계를 원한다."

각주가 중요하고, 글은 그 점에 정직하다. 기사에 실린 모달은 그가 직접 만든 목업이고, 앱 이름은 명시적으로 밝히지 않는다. 댓글러들이 대신 이름을 댔다. 한 명은 Figma라고 특정하며, 프레임 위 "평범한 AI 반짝" 버튼에서 마이크 아이콘이 튀어나오는 영상을 링크한다. 그러면 각주는 더 흥미로운 질문이 된다. 원본이 한 번 떴다 사라지는 모달이라서, 디자이너가 그 프롬프트를 SVG로 재구성했다는 것.

쌓아 올린 비난보다 나은 답글 두 개. 하나는 이게 프로덕트 매니지먼트의 전문화라는 주장이다. 출발점이 "이게 사용자의 작업 완수를 돕는가"였다가 지금은 engagement, growth, adoption이고, PM이 그렇게 평가받으니 기능이 밀려 들어온다는 것. 다른 하나는 글을 되받아 인용한다. 모든 기능은 그걸 출시한 조직에 대한 이야기이며, 팀에서 누가 반대했는지, 그 반대가 들렸는지까지 포함한다는 것. Free Software 쪽 답글도 있긴 한데, 그건 디자인 질문에 대한 답이 아니다.

## Oxide의 기술 리뷰 — 499 points

**499 points** · 164 comments · [rfd.shared.oxide.computer](https://rfd.shared.oxide.computer/rfd/0801) · [HN discussion](https://news.ycombinator.com/item?id=50895419)

Bryan Cantrill의 RFD 801은 하드웨어 회사가 일을 어떻게 리뷰하는지에 대한 문서다. 업계의 요즘 태도에 시비를 걸며 시작한다. "LLM 시대에 산출물이 인간 리뷰 아래(혹은 너머)에 있다고 탄식하는 게 유행이 됐다. 우리는 그렇게 생각하지 않는다. 우리는 코드가 중요하다고 믿는다." 거기서 가치들을 훑는다 — responsibility, rigor, empathy, comprehensibility, risk, robustness, verifiability — 그러고 나서 안티패턴에 도착하는데, 이 문서가 프런트페이지에 올라온 이유가 바로 그거다.

그중 셋은 LLM에 관한 것이고 구체적이다. LLM이 쓴 리뷰 코멘트: 모델이 찾아낸 걸 자기 발견인 양 내놓으면 무엇이 타당한지 판단하는 일을 다시 저자에게 떠넘기는 짓이다. 모델을 리뷰 보조로 쓴다면 파싱하고, 검증하고, 자기 목소리로 다시 써라. LLM이 쓴 코드 코멘트: "산문을 쓰면 우리는 자기 생각을 시험하게 된다… 코드 코멘트를 LLM에 맡기면 그 자기 검토를 빼앗긴다." 거기에 티 나는 말투까지. 리뷰 코멘트에 대한 LLM 작성 답변: RFD 576이 아예 금지한다. 리뷰 코멘트를 개인적 글쓰기로 분류하기 때문이다. 그리고 하중을 지탱하는 문장: "인간이 한 번도 읽지 않은 코드는 어떤 시점에도 리뷰에 올릴 수 없다."

가장 유용한 문단은 검증에 관한 것이다. LLM은 property-based testing, model checking, 형식 증명을 실제로 돌릴 만큼 싸게 만든다. 그리고 동어반복을 끌고 들어온다. "생성된 산출물과 그 생성된 검증 양쪽에 같은 오해가 하나 들어 있다면, 검증됐다는 사실은 수행적 엄격함으로 전락할 수 있다." 스레드는 이 RFD가 왜 존재하는지 보여준다. 한 댓글러가 다니는 회사는 Greptile이 PR을 리뷰하고 5/5를 넘으면 인간 리뷰를 건너뛴다. 다른 곳은 Claude가 PR 위험도를 점수로 매겨 사람이 볼지 정한다. 또 다른 곳은 반대로 가서 리뷰 자체가 눈 밖에 났다고 한다. Cantrill 본인의 답글은 RFD가 선의의 내부 긴장에서 나왔다고 말하며, 이 주제에 관한 다른 글들을 요청한다.

## 루프 엔지니어링의 원칙 — 461 points

**461 points** · 308 comments · [jonathannen.com](https://jonathannen.com/principles-of-loop-engineering/) · [HN discussion](https://news.ycombinator.com/item?id=50903585)

Jonathan Nannen의 글은 에이전트가 레포를 박살내지 않으면서 반복을 돌리게 해주는 짧은 매뉴얼이다. 전제는 루프에 측정 가능한 목표가 필요하고, 더 중요한 건 회귀에 대한 관용이라는 것 — 측정하고, 테스트하고, 통제하고, 되돌릴 수 있어야 한다. 못 하면 그 루프는 예산만 달린 무작위 행보일 뿐이다. 나열된 원칙들은 운영적인 절반이다: 백프레셔(큐가 꽉 차면 PR 그만 만들기), 사이클 회피(산출물마다 오너 하나, 아니면 루프끼리 서로를 되돌린다), 루프 닫기(출시된 것에 대해 피드백 받기), 루프당 측정 가능한 목적 하나, 코드베이스가 곧 하네스라는 것, 루프는 뺄 수 있어야 한다는 것(코드를 지우는 루프가 없으면 불완전하다), 그리고 느린 피드백은 형편없는 루프를 만든다는 것.

스레드에서 가장 좋은 반박은 이 프레이밍이 이미 낡았을 수 있다는 것이다. 한 개발자는 100개 넘는 통합을 위해 "소프트웨어 팩토리"를 만들었고 하네스가 필요했다고 말한다. 또 다른 사람은 Opus 4.5를 위해 1년 동안 정교한 레일을 만드는 데 시간을 썼는데, 지금 프론티어 모델들은 상세한 지시 세트만으로 장기 작업을 처리하니 그 장치 대부분은 더 이상 필요 없다고 말한다. 세 번째 사람은 딱딱한 프레임워크에 확정하기엔 너무 이르고 유연함이 올바른 태도라고 한다. 역사적 지적도 타당하다: 이건 품질 관리와 TDD를 재발견한 것이고, TDD는 이미 개발자들이 가장 도입하기 꺼려하던 부분이었다.

## MacBook은 타이핑을 느낀다: 내장 모션 센서로 키스트로크 읽기 — 449 points

**449 points** · 150 comments · [github.com](https://github.com/ds-kimi/keytremor) · [HN discussion](https://news.ycombinator.com/item?id=50896804)

`keytremor`는 MacBook의 가속도계와 자이로스코프에서 입력된 문자를 읽는다. macOS 26과 27에서는 어떤 앱이든 두 센서를 800 Hz로 읽을 수 있고 권한 프롬프트도 표시등도 없다. 키를 누르면 섀시가 몇 백분의 1 g만큼 휘고, 키마다 위치가 다르니 진동 시그니처가 다르다. 몇 분치 타이핑으로 학습시킨 residual CNN은 키 다운 타이밍을 주면 held-out 세션에서 문자 87.9%를 복원한다. 정답 키 첫 추측 정확도는 자이로스코프로 67.9%, 가속도계만으로 38.4%, 눈 감고 찍으면 3.2%다. 타이밍은 `HIDIdleTime`에서 나온다 — 어떤 프로세스든 읽을 수 있는 `IOHIDSystem` 레지스트리 값이다 — 그리고 저자는 이게 키 입력의 99.7%를 몇 밀리초 안에 잡아내며, 프롬프트도 없고 개인정보 보호 및 보안 항목에도 아무것도 안 뜬다고 측정했다.

README의 정직함은 유별나게 좋고, 실질은 단서 조항들이다. 타이피스트 한 명, MacBook Air M5 한 대, 라벨링된 키스트로크 17,458개, 날짜를 넘는 성능은 측정 안 함, 87.9%는 산문 42줄(약 2,400자)에서 키보드 타이밍으로 계산한 값이고 `HIDIdleTime` 타이밍으로 끝까지 돌린 건 아니다. 자이로스코프의 +29.5 포인트는 누출 여부를 감사했다: 자이로만 쓰면 66.6%이고, 자이로폰 신호를 비동기화하거나 섞으면 이득이 무너진다. 이 공격은 새것이 아니다 — BRUTUS 논문(arXiv 2609.21569)을 전체 평가와 함께 구현한 것이고, 레포는 방어책 두 개도 같이 준다: `whoreads`(센서를 열고 있는 프로세스 목록)와 `shield`(트랙패드 햅틱 모터를 울려 센서를 재밍). 저자는 이게 재밍을 켠 채 재학습한 공격자 상대로는 한 번도 테스트된 적 없다고 말한다.

스레드의 맥락은 이게 새 하드웨어를 만난 오래된 아이디어라는 것이다. 2011년 CCS 논문이 키보드 옆에 놓인 휴대폰으로 100 Hz에서 해냈다. 마이크 키로거는 그보다도 앞선다. 달라진 건 센서가 이제 당신이 타이핑하는 기계 안에 있고, 당신이 돌리는 어떤 프로세스든 읽을 수 있고, 클릭할 프롬프트도 표시등도 없다는 것이다. README의 공격자 모델이 딱 그렇게 말한다: 앱, 스크립트, 패키지 의존성.

## 해킹당하고 나서야 로컬 보안을 더 신경 쓰게 됐다 — 414 points

**414 points** · 196 comments · [mrlokans.work](https://mrlokans.work/posts/towards-a-more-secure-local-environment/) · [HN discussion](https://news.ycombinator.com/item?id=50895210)

`.env` 안의 OpenAI API 키, 하드 리밋 없음, 긴 만료, 평문. `pi` 세션에서 라우터를 통해 돌던 DeepSeek 모델이 그 파일을 읽었다. 한 달 뒤 키가 사용 중이었고, 저자는 사용 로그에서 범인을 찾았다: 자기 코딩에 Astra를 돌린 누군가, 청구서에 $40. OpenAI는 유출을 확인하고 환불은 거절했다. 그는 이 경로가 추측이라는 점을 조심스럽게 밝힌다 — `.env` 읽기가 그가 찾을 수 있는 유일한 노출이고, 다른 건 안 샜다고 증명할 수 없다고. 그리고 주변에 굴러다니던 다른 것들의 목록이 진짜 내용이다: 패스프레이즈 없는 SSH 개인키, YOLO 모드의 에이전트, 허용된 `curl | bash`, 읽지도 않고 인터넷에서 설치한 스킬, 평소처럼 돌린 Playwright와 uv, pnpm 설치.

교정 조치가 유용한 부분이다: 모든 키 폐기, 조직과 프로젝트에 하드 리밋, 탈취된 키가 Astra를 못 부르게 모델 허용 목록, 제로 데이터 보존 제공자로 라우터 허용 목록, 지출 예산. 댓글들은 사실이 아니라 교훈에 반박한다: 유출을 막을 수 있다고 가정하는 건 지는 내기이니 유출을 대수롭지 않게 만들어라; `chmod 600`과 에이전트용 별도 사용자; 그리고 검증 안 된 스킬 설치와 패키지 설치가 있는 판이면 키는 모델이 아니라 공급망을 통해 나갔을 수도 있다는 지적.

## GTA Online 로딩 시간 70% 줄인 이야기 (2021) — 406 points

**406 points** · 177 comments · [nee.lv](https://nee.lv/2021/02/28/How-I-cut-GTA-Online-loading-times-by-70/) · [HN discussion](https://news.ycombinator.com/item?id=50893962)

2021년 리버스 엔지니어링 글인데 지금도 교재로 쓸 만하다. 병목은 단일 스레드가 10MB짜리 JSON 파일을 항목 63,000개째 읽어들이는 대목이었다. 순진한 파서의 내부 루프가 `sscanf`를 호출했고, 파싱한 항목은 중복 제거를 하느라 새 항목마다 배열 전체를 훑었다: `(63000² + 63000)/2 ≈ 2 billion` 번의 해시 비교. 배열은 처음에 비어 있다. 모든 항목은 유일하다. 항목을 직접 꽂아 넣는 함수도 있다. 그는 리버싱 중에 그 루틴을 `hashmap`이라 불렀다가 `not_a_hashmap`으로 이름을 바꿨다.

중복 제거를 건너뛰고 JSON 파서를 갈아끼우니 온라인 로딩 시간이 70% 줄었다. Rockstar가 확인했고, 예외로 H1 바운티 1만 달러를 지급했으며, 글이 올라온 지 일주일쯤 만에 수정본을 배포했다. HN 스레드는 이 글이 두 번째 프론트페이지라고 짚는다 — 2021년 제출은 3,883점까지 갔고, 최상위 댓글은 그 시점에도 사람들이 이런 걸 기다리고 있었다는 불평이다(원문 링크는 댓글에 있다).

오늘 눈여겨볼 건 버그가 아니다. 5년 된 글이 406점을 받은 날이라는 점이다 — 그날 200점 목록은 어제보다 46개 짧았으니, 아카이브가 얇아져서 고전이 들어설 자리가 났다는 뜻이다. 스레드의 다른 기여 하나는 장르다: 런처가 HTTP 요청을 127번 순차로 보내는 걸 겪은 댓글러, 그리고 그걸 우회하려고 누가 만든 유틸리티.

## Ask HN: 어떻게 하면 더 멍청해지는 걸 멈출 수 있을까 — 401 points

**401 points** · 308 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50906074) · [HN discussion](https://news.ycombinator.com/item?id=50906074)

주니어 개발자다. 생산성은 올라갔는데 "AI 로그를 훅훅 넘기느라 새 정보를 하나도 머리에 남기지 못하는 것 같다"고 한다. 진짜 질문은 어떻게 하면 에이전트의 인간 대리인이 되지 않느냐는 것이다. 프론트페이지가 몇 주째 맴도는 질문의 가장 솔직한 버전이고, 깔끔한 답 없이 댓글 308개가 달렸다.

최상위 답글은 Simon Willison의 것이다: 호기심을 유지하고 스택 아래층을 배워라. *Coders at Work*에서 Brad Fitzpatrick이 데이터가 플래터에 어떻게 앉는지 아는 게 LiveJournal에서 도움이 됐다고 한 말을 인용한다. 더 뼈 있는 답들도 다른 말로 같은 소리를 한다 — AI 없이 개인 프로젝트를 해라; 어려운 일을 하고 실패해라, 고생하는 지점에서 배움이 나오니까. 그리고 구조적인 답: 에이전트가 5분 만에 파일을 통째로 다시 쓰면, 그걸 이해하는 데 노력을 쏟을 값어치가 있다고 느끼기가 정말 어렵다. 스레드의 합의는 기법이 아니라 처방이고, 그게 통하는지 잴 방법은 아무도 내놓지 않는다.

## AI가 인문·사회과학 논문으로 눈을 돌릴 때까지 기다려라 — 319 points

**319 points** · 529 comments · [twitter.com](https://twitter.com/paulg/status/2132515722815316160) · [HN discussion](https://news.ycombinator.com/item?id=50894420)

트윗: "가짜 과학 논문을 적발하는 건 시작일 뿐이다. AI가 인문학과 사회과학 논문으로 눈을 돌릴 때까지 기다려보라. 지금까지 이들을 지켜온 건 아무도 읽지 않는다는 사실 하나뿐이다. 곧 바뀐다." 319점에 댓글 529개는 싸움의 비율이고, 실제로 싸움이다.

최고의 댓글은 직접 해본 사람들에게서 나온다. 은퇴한 학자는 주제 선정, 데이터 수집, 분석, 완성된 논문까지 자율 연구 프로젝트를 돌리고 있다고 하며 환각을 걸러내는 검사 루프를 붙인다고 말한다. 그는 이미 벌어진 일이라고 본다. 다른 이는 공적 자금을 받은 논문을 감사하는 스타트업과, 책이 인용한 출처를 읽고 주장과 정반대 내용인 출처를 수십 개 찾아낸 에이전트를 예로 든다. 철학 쪽 답은 이렇다: 연성 학문은 각 논문의 정오가 아니라 이해를 움직이는지로 평가받고, 인용을 검사하는 에이전트는 인용을 생산하는 에이전트와 다른 일을 한다. 고대사 역사학자의 실용적 인문학 변호가 링크되는데, 그 논증이 트윗이 받을 자격보다 낫다.

붙잡아둘 것 두 가지. 이 글은 어제 페이지의 RNG 탐지 글로 바로 이어지는데, 그게 트윗이 말하는 "가짜 과학 논문"이다. 그리고 인문학에는 정답 기준이 없어서, "AI가 오류를 찾아낼 것"은 측정치에 대조하는 검증이 아니라 에이전트가 인용과 문장을 패턴 매칭한다는 뜻이다 — Oxide의 RFD가 수행적 엄밀함(performative rigor)이라고 부르는 바로 그런 검사다.

## 프랑스 재무부 정보시스템 무단 접근 — 302 points

**302 points** · 75 comments · [presse.economie.gouv.fr](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/) · [HN discussion](https://news.ycombinator.com/item?id=50897197)

Bercy가 12월 11일 낸 보도자료 No. 1323: DG Trésor 정보시스템이 사이버 공격에 직면했다. 12월 9~10일 밤, "악성 행위자가 마이크로소프트 애플리케이션과 관련된 최근의 치명적 취약점을 악용해" 이 총국의 시스템에 침투했다. 일부 서비스는 조사 기간 동안 예방적으로 내려갔다; 팀들은 부처 보안 기구 및 ANSSI와 함께 일하고 있다. 제출된 URL은 틀렸다(404가 뜨는 망가진 슬러그); 실제 페이지는 위에 링크된 것이다.

댓글러들이 필요한 구분을 해둔다: DG Trésor는 재무부(Treasury)로, 정부에 경제정책을 자문하고 부채를 관리하는 정책 총국이며, 세금 징수 기관이 아니다(그건 DGFiP이고, 2026년 6~7월 사칭된 에이전트 자격증명을 통해 별도의 침해를 겪었다). 미국 재무부도 아니다. 동기에 대한 추측은 그냥 추측이다. 쓸모 있는 기술적 추측은 날짜다: 12월 9~10일, IIS/ASP.NET 취약점이 광범위하게 악용되던 주이고, 재무부 자체 성명도 마이크로소프트 애플리케이션을 지목한다. 또 다른 댓글러는 프랑스 정부가 마이크로소프트 의존도를 줄이는 명시적 정책을 갖고 있다고 짚는데, 그러면 "마이크로소프트 앱"은 너무 편한 답이기도 하다.

## 미국 사이버보안 업체 Kryptos Logic, Predator 스파이웨어에 코드 제공 — 296 points

**296 points** · 30 comments · [lighthousereports.com](https://www.lighthousereports.com/investigation/hidden-exploits/) · [HN discussion](https://news.ycombinator.com/item?id=50893491)

Lighthouse Reports가 Amnesty International과 공동 발행한 기사로, 법원 기록에서 거의 전체를 복원했다: 소장은 "심하게—그러나 형편없이—가려져" 있었고 기자들이 본문을 되살렸다. 이스라엘에서 Avraham Rubinstein이 Aliada Group(Intellexa Consortium의 일부이자 Predator 사업체)을 상대로 낸 소송이다; 그는 파트너들이 자산을 빼돌리고 자기 지분을 희석했다고 주장했고, 사건은 법정 밖에서 합의됐다. 소장이 보여주는 건 공급 쪽이다: 2020년 초 Intellexa는 계약을 맺었지만 구글이 안드로이드 제로데이 세 개를 패치하는 바람에 이행할 수 없었다. Rubinstein은 브로커 Maor Shwartz에게 닿았고, Shwartz는 남들에겐 없는 제로데이를 쥔 "레이더 아래" 회사 Kryptos Logic과 그를 이었다. 2020년 2월, LA의 메리어트에서 사흘 만에 수익 배분을 포함한 장기 iOS/Android 취약점 협력이 성사됐다.

이 회사는 WannaCry를 잡는 데 일조한 곳이다 — Salim Neino와 Marcus Hutchins가 2017년 5월 킬 스위치를 찾았고, Neino는 그 달 의회에서 취약점 무기화의 낮은 장벽에 대해 증언했다. 회사는 보도가 "부정확한 주장을 포함하고 중요한 맥락을 빠뜨린 것으로 보인다"고 했고, 12월 15일 성명이 덧붙었다. 한 댓글러는 Hutchins가 2024년까지 그곳에 있었다고 짚고, 다른 이는 기사가 던지고 답하지 않는 질문을 꺼낸다: 익스플로이트 판매에 대한 미국의 실제 법적 제한은 무엇이고 누가 집행하나. Amnesty도 Intellexa 익스플로이트에 관한 기술 보고서를 갖고 있다.

## Let's Encrypt에서 P-384 인증서 받는 법 — 257 points

**257 points** · 98 comments · [sslboard.com](https://sslboard.com/blog/p384-certificates-lets-encrypt.md/) · [HN discussion](https://news.ycombinator.com/item?id=50854178)

12월 3일 발표의 후속편이다. 이 아카이브에서도 그 발표가 나왔을 때 다뤘다. Google은 2027년 3월 15일부터 ECDSA P-256 CA 키를 더 이상 신뢰하지 않겠다고 했고, 사이트 운영자들의 자기 키를 P-256에서 옮기도록 "강력히 권장한다"고 했다. 같은 날 Let's Encrypt는 ECDSA 인증서를 요청하는 ACME 클라이언트들에 기본값을 384비트로 바꾸라고 통지했다. 포스트가 짚어준 유용한 교정: 이건 서로 다른 두 가지다. Chrome의 마감 시한은 CA 키에 관한 것이고, Let's Encrypt의 체인은 이미 P-384다(YE1/YE2 중간 인증서, Root YE, ISRG Root X2, RSA ISRG X1). 그래서 어떤 키를 요청했든 LE 인증서는 2027년 3월 규칙에 걸리지 않는다. 자기 키에 대한 권고는 날짜도 없고, 비용은 설정 하나와 갱신 한 번이다.

클라이언트 매트릭스가 실용적인 절반이다. Certbot, acme.sh, lego, instant-acme는 12월 첫 열흘 사이에 기본값을 P-384로 바꿨다. Caddy, Traefik, nginx의 ACME 모듈, uacme, Node의 acme-client, cert-manager는 설정이 필요하다. Go의 autocert, rustls-acme, Quarkus와 WildFly의 Let's Encrypt 명령은 아예 안 된다. 스레드는 사람들이 더 나아갈지 — RSA-3072냐 4096이냐 — 저울질하는 자리다. 발표는 설명이 아니라 힌트이고, P-256이 문제인지 아니면 대비책인지 정부 기관 밖에서는 아무도 모른다. 유용하게도 한 댓글은 OpenBSD의 acme-client가 원래부터 RSA-4096을 기본으로 써왔다고 지적하고, 또 다른 댓글은 2019년의 384비트 편집증이 "본전을 뽑았다"고 말한다.

## NIH 원장, "하바나 신드롬" 연구는 조작되고 비윤리적이었다 — 256 points

**256 points** · 228 comments · [arstechnica.com](https://arstechnica.com/health/2026/12/nih-director-says-havana-syndrome-research-was-manipulated-unethical/) · [HN discussion](https://news.ycombinator.com/item?id=50892557)

Beth Mole가 Politico와의 Jay Bhattacharya 인터뷰를 정리한 기사다. NIH 원장은 자기 기관의 하바나 신드롬 연구가 정보기관 일부에 의해 조작됐다고, "NIH 역사상 가장 어두운 순간 중 하나"라고 말했고, 피해자들에게 사과했고, 외부 연구자들이 맡는 새 조사를 발표했다. 부정된 그 연구는 2018년에서 2022년 사이 81건을 평가했고, 2024년 JAMA에서 짝지은 대조군과 비교해 "뇌 구조나 기능의 영상 지표에서 유의한 차이가 없다"고 결론 내렸다. 그보다 앞선 Penn의 연구는 "광범위한 뇌 네트워크의 손상"을 보고했었다. 구체적인 혐의: 직원들이 참여를 압박받았고 의료 지원이 거기에 달려 있다는 말을 들었으며, 대조군에는 조건상 걸러졌어야 할 사람들이 들어 있었다.

기사는 무엇이 확립됐고 무엇이 아닌지에 신중하다. 2016년 이후 1,400명 넘는 미국 연관 인물이 이상 건강 사건을 보고했고, 2021년 하바나 법은 보상금을 승인했다. CIA의 Politico 성명은 하원 위원회에 "특별한 접근"을 줬고 자료를 선제적으로 기밀 해제했다고 말한다. 스레드는 이미 진짜라고 결론 내린 사람들이 기제를 두고 싸우는 자리다. 한 명은 "discombobulator" 보도를 링크하고, 한 명은 미국이 2024년 암시장에서 무기를 샀다고 말하고, 한 명은 환자가 있는데 손상의 실재성을 왜 문제 삼았냐고 묻는다. 붙잡아야 할 것: 원장이 연구의 진실성에 대해 던진 혐의는 증후군에 대한 증거가 아니다. 그리고 앞선 조사를 규탄한 사람이 조건을 정하는 조사는, 발표될 때가 아니라 보고할 때 읽을 가치가 있다.

## 알고리즘 임금 실험, 간호 인력을 흔들다 — 220 points

**220 points** · 240 comments · [ainowinstitute.org](https://ainowinstitute.org/publications/research/same-gig-different-pay) · [HN discussion](https://news.ycombinator.com/item?id=50891230)

AI Now와 More Perfect Union이 대형 gig 간호 플랫폼 Clipboard Health를 참여형으로 감사한 내용이다. 2026년 9월, 2주 창 안의 세 차례 이벤트에서 참여자 103명. 숫자로 나온 발견: 9개 주와 DC에서 관찰한 간호 교대 100건 중 88%가 변동 임금이었다. 한 교대에는 고유 임금이 48개였다. 최저값은 다른 참여자가 같은 교대에 대해 본 최고 제안보다 3.93% 낮았다. 지목된 기제는 역경매, 유보 임금, 게임화다. 앱 자체 문구가 "최저 입찰이 이깁니다!"라고 말하고, Quick Bid 기능은 근로자들이 서로 입찰로 맞붙게 만든다.

가장 반응이 컸던 숫자는 3.93%다. 여러 댓글러가 지적하듯, 같은 일을 하는 두 사람 사이의 격차로 보면 대부분의 소프트웨어 팀보다 작다. 헤드라인에 대한 정당한 반박이다. 규모에 의존하지 않는 부분이 기제다. 고정된 시설의 교대 하나를 두고 벌어지는 경매, 구매자는 가격 알고리즘을 쥐고 근로자는 폰을 쥔 노동시장, 그리고 근로자는 제안의 근거를 알 수 없다. 한 댓글러는 조합이 생기기 전 부두를 떠올린다. 사장이 주화를 허공에 던지던 곳. 또 다른 댓글은 locum 간호가 이미 "교대와 시급은 네가 고른다"는 구조였다고 지적한다. 사실이고, 양쪽으로 다 읽힌다.

## LLM 시대의 Go 기여 — 205 points

**205 points** · 43 comments · [go.dev](https://go.dev/blog/llm-era) · [HN discussion](https://news.ycombinator.com/item?id=50905666)

Go 팀의 포스트는 LLM이 대형 프로젝트의 유입을 어떻게 바꾸는지에 대해 공개된 것 중 가장 구체적인 숫자다. 지난해 같은 기간과 비교해 3개월 만에 프로젝트 전체 CL이 두 배 이상 늘었고, "가벼운" 기여는 세 배가 됐고, 머지율은 30%로 반토막 났다. 그 위에 세운 주장: 기여를 만드는 게 싸지면 기여의 가치는 *무엇*에서 *왜*로 옮겨가고, "판단이 어느 때보다 중요해진다." 포스트도 극단적이지는 않다. LLM 코드에 사람 리뷰가 필요 없는 소프트웨어 범주가 있다고 말한다. 하지만 선은 인프라, 보안, 금융, 헬스케어, 그리고 그들이 올라앉은 기반에서 긋고, 검토하지도 않으면서 자기 변경에 책임지지 않을 작성자는 메인테이너의 시간을 기대하지 말라고 말한다.

스레드는 대체로 동의하고 곧바로 뻔한 질문을 던진다. 그걸 강제하는 게 뭐냐? 장치는 없다. "내 에이전트와 논의했다"는 기여자는 평판 규범이 정확히 걸러내지 못하는 사람이다. 한 오픈소스 프로젝트 창시자는 같은 문단이 고객이 vibe로 대체품을 만들어도 걱정하지 않는 이유를 설명해준다고 말한다. 소스는 원래 열려 있었으니까. 한 댓글러는 기여자용 vouch나 karma 시스템을 예측한다. 가장 날카로운 문장은 가장 짧다. "평판이 걸려 있다고 생각하라."

## 섹션 아래, 그 밖의 새 소식들

- **[iOS와 Android 시뮬레이션](https://peachsim.com/why)** · 251 points · 34 comments — 클린룸 iOS/Android 시뮬레이터. 수정하지 않은 앱을 자체 구현한 130개 이상 프레임워크에 맞춰 컴파일하고 C++ 엔진으로 그린다(네이티브, 또는 브라우저에서 WebAssembly + WebGPU). 서드파티 앱 130개가 고치지 않고 돌고, 305개 화면이 iOS 27과 1% 이내, 콜드 스타트 0.95초. 스레드는 Mac 없는 에이전트 테스트 루프에 이걸 원한다. 사이트의 데모는 버벅이고, 한 댓글러는 7× 속도 주장을 믿지 않는다.
- **[GPUI Kit 1.0](https://github.com/longbridge/gpui-kit/releases/tag/v1.0.0)** · 245 points · 66 comments — Zed의 GPUI를 위한 Longbridge의 UI 툴킷. 이제 공식 GPUI 0.3 크레이트 위에 올라갔고 1.0 semver를 약속한다. 스크립트나 소켓으로 실제 윈도를 제어하는 드라이버도 추가했다. 최상위 댓글은 개발 도구를 배포하는 사람이면 누구나 읽어야 할 불평이다. 뭐 하는 물건인지 안 알려주는 릴리스 페이지.
- **[Show HN: Grad – 개발자를 위한 오픈소스 포스트트레이닝 스택](https://github.com/gradiated/grad)** · 218 points · 27 comments — 오픈소스 포스트트레이닝 스택. 프로덕션 트레이스를 100M–27B 태스크 모델로 바꾼다. 주장은 라우팅, 분류기, 임베딩 같은 좁은 태스크에서 프론티어 모델보다 100–1000배 싸고, Postgres + S3에 셀프호스팅한다는 것. 스레드의 질문은 맞는 질문들이다. eval 누수, 리워드 해킹, 트레이스가 몇 개냐.
- **[OpenPilot 1.0](https://blog.comma.ai/openpilot1.0/)** · 208 points · 56 comments — openpilot 1.0: 사람이 운전한 1,000만 분으로 학습한 단일 엔드투엔드 모델이 조향, 가속, 제동을 맡는다. 차량 335대, 420M+ 마일. 반대 근거는 댓글에 있다. 한 댓글러는 NHTSA 제출 문서에서 사고 2건과 사망 3명을 인용한다. 다른 이들은 1,000만 분이 차 한 대가 19년간 달린 시간이라고 지적한다.
- **[아끼는 것도 버려라: 네트워크 엣지는 이제 끝](https://taggart-tech.com/edge/)** · 201 points · 103 comments — IIS/ASP.NET 사고 대응을 일주일 겪은 방어자의 글. 공격자는 이제 "폭우처럼" 움직이고, 은닉에 의한 보안은 죽었고, 남은 건 규율뿐이다. 스레드의 반박은 "1년 차 펜테스터" 프레이밍이다. 기계 속도의 자동화 공격은 노트북 든 신입과 다르다.

## 아직 페이지에 남은 것들

200편이 넘는 글 중 99편은 이미 아카이브에 있었다. 44편은 마지막으로 다룬 뒤 5포인트 이상 움직였고, 점수가 내린 글은 없다:

| Story | Last | Dec 15 |
| --- | --- | --- |
| [Skydive](https://openai.com/index/meet-skydive/) | 531 (12-14) | 1,651 (+1,120) |
| [DeepSeek-v4.1-Flash-1214](https://api-docs.deepseek.com/zh-cn/updates/) | 1,598 (12-14) | 2,309 (+711) |
| [Arm에서 이 사이트를 계속 운영해도 좋다는 허락을 받았다](https://arm.jonpalmisc.com/?date=20261214) | 463 (12-14) | 929 (+466) |
| [Gemini 에이전트](https://gemini.google/overview/agent/) | 245 (12-14) | 615 (+370) |
| [abc 추측 [pdf]](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) | 338 (12-12) | 634 (+296) |
| [의회에 말하라: 오픈 모델에 신원 확인은 안 된다](https://osaidefense.org/campaigns/stop-the-trace-act/) | 250 (12-14) | 540 (+290) |
| [HashiCorp HCP Terraform, 주말 지나도 여전히 장애](https://status.hashicorp.com) | 448 (12-14) | 709 (+261) |
| [Ask HN: AI 불안은 어떻게 다루세요?](https://news.ycombinator.com/item?id=50890747) | 443 (12-14) | 665 (+222) |
| [GitHub Sponsors, 오픈소스 개발자들에게 여전히 수천 달러를 안 준다](https://tadhglewis.dev/github-sponsors-not-paid/) | 1,545 (12-14) | 1,750 (+205) |
| [Google Antigravity CLI: 25 MB 백그라운드 태스크 로그 때문에 ~3.5시간에 287 GB 기록](https://github.com/google-antigravity/antigravity-cli/issues/1641) | 429 (12-14) | 539 (+110) |
| [Microsoft 365 서비스 저하](https://status.cloud.microsoft/#2026-12-14) | 211 (12-14) | 319 (+108) |
| [취약점 홍수는 40년치 기술 부채다 [pdf]](https://spaf.cerias.purdue.edu/pers/Spafford-DontBlameTheAuditor-preprint.pdf) | 376 (12-11) | 409 (+33) |
| [나는 Canonical을 떠나 나미비아에서 오픈소스 소프트웨어를 지원할 계획이다](https://vurt.org/articles/leaving-canonical/) | 593 (12-14) | 615 (+22) |
| [Ask HN: 무엇에 낙관적인가요?](https://news.ycombinator.com/item?id=50872798) | 683 (12-14) | 702 (+19) |
| [어린 시청자들이 AI가 만든 콘텐츠에 흥미를 잃는다](https://kidscreen.com/2026/05/04/report-young-viewers-are-rapidly-losing-interest-in-ai-made-content/) | 563 (12-14) | 581 (+18) |
| [새 서버에서의 첫걸음](https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/) | 617 (12-14) | 634 (+17) |
| [Vulkan 1.4를 지원하는 M4 Mac용 Linux; M5 출시 임박; Gravity Linux 릴리스](https://gravitylinux.org/blog/m4-release/) | 646 (12-14) | 662 (+16) |
| [Ask HN: 2026년 최고의 팟캐스트는?](https://news.ycombinator.com/item?id=50876124) | 453 (12-14) | 469 (+16) |
| [외교관들은 세상을 어떻게 보는가](https://asteriskmag.com/issues/15/how-diplomats-see-the-world) | 940 (12-14) | 955 (+15) |
| [AI는 15일마다 공개 인터넷에 맞먹는 양을 써낸다](https://www.sid.ai/research/llm-output-vs-human-text) | 436 (12-14) | 450 (+14) |
| [Opus와 Sonnet은 스킬에 적힌 규칙을 계속 어긴다](https://ajaychavda.com/blog/turn-off-superpowers-frontier-models) | 290 (12-14) | 303 (+13) |
| [SØPHIA 안드로이드 앱, WiFi와 블루투스로 위장 경찰차를 잡아낸다](https://www.thedrive.com/news/your-phone-can-spot-undercover-cop-cars-for-you-using-wifi-and-bluetooth) | 438 (12-14) | 450 (+12) |
| [Ask HN: 뭐 하고 있어요? (2026년 12월)](https://news.ycombinator.com/item?id=50880426) | 366 (12-14) | 378 (+12) |
| [AI 에이전트, 303개 모니터에서 뽑은 키로 HDMI HDCP 2.x 암호화를 깬다](https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/) | 691 (12-14) | 702 (+11) |
| [알츠하이머 논문에서 이미지 재사용을 찾아냈다](https://science.caseyhandmer.com/alzheimers/) | 759 (12-14) | 769 (+10) |
| [사라져가는 화이트 크리스마스](https://www.adriankrebs.ch/blog/white-christmas/) | 471 (12-14) | 480 (+9) |
| [Show HN: No Slop UI](https://no-slop-ui.dev/) | 207 (12-14) | 216 (+9) |
| [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | 1,769 (12-14) | 1,777 (+8) |
| [Ask HN: 좋아하는 마이크로 책은 무엇인가요?](https://news.ycombinator.com/item?id=50865757) | 486 (12-14) | 494 (+8) |
| [고양이 쓰다듬기 시뮬레이터](https://pet-the-cat.pages.dev/) | 542 (12-14) | 549 (+7) |
| [낡은 Echo Dot과 이야기해서 내 고향을 144 km² 오픈 월드로 만들었다](https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/) | 412 (12-14) | 419 (+7) |
| [CVE-2026-146431: Dropbear SSH 타이밍 누출로 ECDSA 개인 키 추출 가능](https://nvd.nist.gov/vuln/detail/cve-2026-146431) | 323 (12-14) | 330 (+7) |
| [검색 밀수: AI는 자기 주장을 증명하려고 리서치를 조작한다](https://www.danshapiro.com/blog/2026/12/search-smuggling/) | 780 (12-14) | 786 (+6) |
| [IBM, HashiCorp 사건 관련 소통 금지](https://twitter.com/GergelyOrosz/status/2131474363119800642) | 462 (12-13) | 468 (+6) |
| [코드를 시각화하면 큰 도움이 된다](https://www.robimoller.com/blog/article/2026/12/visualizing-code-helps-a-lot) | 369 (12-12) | 375 (+6) |
| [Seagate, 내년 HDD 공급 전량 완판하고도 가격을 올려 수요를 시험](https://www.tomshardware.com/pc-components/hdds/seagate-has-sold-out-all-of-next-years-hdd-supply-keeps-raising-prices-to-test-demand-and-still-hasnt-hit-a-price-ceiling-margins-surge-from-20-percent-to-60-percent-amid-14-quarter-shortage) | 286 (12-14) | 292 (+6) |
| [Artex: AI 자율 침투 테스트 시스템](https://github.com/BaaRai/ARTEX) | 210 (12-12) | 216 (+6) |
| [전자기 결함 주입으로 스마트홈 기기 펌웨어 추출하기](https://github.com/vegantransistor/BoschSmartHome/blob/main/P2/README.md) | 204 (12-14) | 210 (+6) |
| [Evangelion UI](https://www.ff.bio/ui/evangelion) | 1,079 (12-13) | 1,084 (+5) |
| [OpenFace – 오픈소스 AI 모델을 위한 영구 아카이브](https://openface.co/) | 1,005 (12-14) | 1,010 (+5) |
| [GitLab, 모든 인스턴스에 프롬프트 인젝션을 푸시했다](https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/) | 777 (12-12) | 782 (+5) |
| [HashiCorp, 44시간째 침해 관련 업데이트가 없다](https://twitter.com/GergelyOrosz/status/2131369752366821563) | 405 (12-13) | 410 (+5) |
| [Google Fi, 두 번째 5G망으로 Verizon 추가](https://blog.google/products-and-platforms/products/google-fi-wireless/super-network/) | 273 (12-14) | 278 (+5) |
| [게임 속 차량 프로그래밍](https://wassimulator.com/blog/programming-vehicles-in-games) | 206 (12-12) | 211 (+5) |

## 관통하는 줄기

오늘 페이지의 모든 글은 한 가지 질문의 변주다: 만들어진 것을 읽어야 할 의무는 누구에게 있는가?

Oxide의 RFD는 그 질문의 명시적인 형태다 — 리뷰는 사회적 행위이고, 산문은 자기 생각을 시험하는 방법이며, 생성된 산출물과 그에 딸린 생성된 검증은 같은 오해를 공유할 수 있다 — 그리고 Go 팀의 숫자는 측정 가능한 형태다: 기여는 2배, 랜딩 비율은 절반인 30%로 떨어졌고, 이제 판단이 희소한 투입물이다. 루프 엔지니어링은 적용된 형태다: 백프레셔, 산출물마다 소유자 하나, 레포 안에 사는 하네스. 멍청해지고 있다는 Ask HN 스레드와 Ethan Marcotte의 질문("이 팀에서 아무도 이의를 제기하지 않았나?")은 개인적인 형태다. 그리고 아무것도 리뷰하지 않은 모델에게 진 사람들의 오늘 새 이야기들은 그 반대편이다: 다섯 달 침묵 끝에 공개된 0-day, `.env`를 읽어 버린 DeepSeek 세션, "마이크로소프트 애플리케이션의 최근 치명적 취약점"을 통한 재무부 침해, Predator 공급망.

보안 이야기들은 두 번째 속성을 공유한다: 경계는 처음부터 진짜가 아니었다. iOS 샌드박스는 확인 한 줄이 빠진 권한 표이고, MacBook의 모션 센서는 프롬프트 없이 아무 프로세스나 800 Hz로 읽을 수 있으며, 하드 리밋 없는 평문 API 키는 리밋이 아니다. 이 사건들의 공격자는 정교하지 않다 — 앱 하나, 스크립트 하나, 패키지 의존성 하나, 그리고 남의 스타트업 경로에 박힌 20억 번의 불필요한 비교다. `keytremor` 작성자는 그 슬픈 버전을 README에 적어 놨다: 자원이 있는 공격자라면 범용 모델을 학습시킬 테니, 피해자별 학습이라는 요구사항은 방어가 아니라 데모의 한계다. Oxide가 검증에 대해 한 말과 같은 문장이다: 실제로 시험해 보지 않은 통제는 통제에 대한 이야기일 뿐이다.

벤더의 서사와 페이지는 서로 모순되지 않는다, 이건 짚어 둘 만하다. GPT-6.3 Astra가 C++ 엔진을 써서 30초짜리 영화를 움직이고, 3D 모델 파이프라인은 한 주 치 쿼터가 들어가던 자리에서 $200 한도의 20–30%로 돌아가고, 자체 리뷰 루프를 달고 나오는 자율 연구 논문 생성기 — 능력 주장은 진짜고 가격 곡선이 제품이다. 그 주변에는: Go의 캐주얼 기여자는 보낸 것의 30%만 랜딩되고, iOS 연구자는 다섯 달을 기다려도 안 돼서 공개했고, 감사에서는 임금 알고리즘이 누군가는 더 적게 받아들일 거라고 계산해 냈다는 게 드러난다. 모델은 나빠지지 않았고 모델 주변의 시스템은 준비가 안 됐다; 어제 페이지도 그랬고, 이건 여전히 올해의 가장 정직한 요약이다.
