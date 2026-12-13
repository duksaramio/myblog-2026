---
title: "해커 뉴스 프런트 페이지 라운드업 — 2026년 12월 13일"
pubDate: 2026-12-13
description: "제3자가 OpenAI의 리만 가설 증명을 Lean으로 검증했고, 100달러짜리 감사가 알츠하이머 논문의 이미지 재사용을 찾아냈으며, 시게이트는 내년 HDD 물량을 전부 매진시켰다."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "ko"
---

PST 13시 기준, 순위에 오른 500개 id 가운데 200점을 넘긴 것은 173개다. 어제보다 아홉 개 줄었다. 그중 150개는 이미 이 아카이브 어딘가에 있다. 나머지 23개 중 하나는 12월 5일에 이 아카이브가 다룬 매출 목표 기사를 월스트리트저널이 다시 올린 것이니, 실제로 새로운 이야기는 22개다.

새로 올라온 것들은 두 무더기로 나뉜다. 첫째는 기계가 검증할 수 있는 주장이다. 리만 가설 증명을 제3자의 Lean 검증대에 올린 것, 알츠하이머 논문의 이미지 중복을 토큰 100달러어치도 안 되는 비용으로 감사한 것, 안전성이 컴파일 시점에 결정되는 C++ 부분집합이 그렇다. 둘째는 실제로 청구서가 날아오는 것들이다. 시게이트는 내년 하드드라이브를 다 팔았고, 의료계 CEO 350명은 합쳐서 43억 달러를 챙겼다. 그동안 페이지 상단은 거의 움직이지 않았다. 이월된 150개 중 54개가 5점 이상 올랐고, 점수가 빠진 것은 정확히 하나, 그것도 2점이다.

## 확장 리만 가설, OpenAI가 아닌 사람이 Lean으로 검증하다 — 458 points

**458 points** · 273 comments · [math.mit.edu](https://math.mit.edu/~drew/erh/) · [HN discussion](https://news.ycombinator.com/item?id=50870672)

MIT 정수론 연구자 앤드루 서덜랜드가 OpenAI의 `openai/math` 계열 384에 대한 검증 페이지를 공개했다. 데데킨트 제타 함수에 대한 확장 리만 가설, 그리고 RH와 원시 디리클레 지표에 대한 GRH, 헤케·아르틴 L-함수가 대상이다. 증명 모듈은 Mathlib 위에만 얹은 Lean 파일 1,081개, 199,784줄이다. 빌드는 네트워크 없이 샌드박스에서 돌고, 210초에 오류 0으로 끝나며, 바이트 단위로 똑같이 재현된다. 모든 모듈 2,008개를 `lean4lean`으로 다시 돌린 결과 — 같은 디렉터리에서 빌드한 별도의 abc 증명 927개 포함 — 410초에 2,008개 전부 통과했다. 192코어 EPYC 머신에서 돌렸다.

중요한 건 이 부분이고, 정리는 아니다. 서덜랜드는 페이지에서 확인되는 어떤 의미로도 OpenAI에서 돈을 받지 않고, Claude Code로 직접 검증을 돌렸고, 페이지에는 해시와 로그가 그대로 공개돼 있다. 확장 RH가 성립하면 고전적 RH와 GRH가 따라 나오고, 그건 이번 10년 최대의 수학적 성과다. 챗봇으로 더 유명한 연구소가 낸 결과라는 점이 붙는다. 이 아카이브는 11월의 알포게 GRH 증명 주장을 두 편에 걸쳐 다뤘는데, 한 댓글러는 이 ERH 증명이 그것과 별개이며 mrubinst.github.io/openai-erh-lean-check/ 에 두 번째 독립 검증이 있다고 지적한다.

단서는 페이지에 서덜랜드 본인의 말로 적혀 있다. "검증된 명제는 OpenAI의 챌린지 파일에 있는 것들이다. 그 명제가 논문이 주장하는 바를 말하는지는 별개의 문제이고, 이 검증으로 해결되지 않는다." 여기서 판이 갈린다. Lean 명제가 증명 가능하다는 Lean 증명은 형식적 산출물이 자기 자신과 일관된다는 뜻이지, 영어 논문이 Lean이 말하는 바를 말한다는 뜻이 아니다. 의심을 날카롭게 만드는 게 두 가지다. 첫째, 챌린지 파일 — 서덜랜드의 것이 아니라 OpenAI의 형식 진술 — 은 오류는 0이지만 `sorry` 경고 다섯 개를 남기고 컴파일된다. 대충 넘길 일이 아니라 따져볼 일이다. 둘째, 반응을 얻은 최상위 댓글은 정확히 이 질문을 던지는 수학자이고, 돌아오는 답은 저자 본인의 면책 문구뿐이다.

그래도 남는 건 이거다. 증명을 검증하는 비용이 증명을 믿는 비용보다 싸졌다. MIT 교수 한 명이 에이전트를 써서 증명 두 개에 걸친 모듈 2,000개를 11분이 안 되는 연산으로 다시 돌렸다. 새로운 종류의 심사 보고서이고, 아무도 요청하지 않았는데 도착했다.

## 알츠하이머 논문에서 재사용된 이미지를 찾았다 — 686 points

**686 points** · 311 comments · [science.caseyhandmer.com](https://science.caseyhandmer.com/alzheimers/) · [HN discussion](https://news.ycombinator.com/item?id=50870018)

케이시 핸드머는 자신의 오류 탐지 파이프라인을 알츠하이머 연구에 돌렸다. 토큰 100달러어치도 안 되는 비용, 데스크톱 GPU 한 장으로 며칠. 결과는 피인용 상위 200개 연구 그룹 중 17곳에서 노골적인 이미지 재사용이다. 방법이 흥미로운 부분이다. 피인용 기준 상위 200명 연구자를 마지막 저자나 교신저자로 잡고, 1995년부터 2025년까지 공동 저자로 낸 논문을 전부 끌어와 PubMed Central에 매핑했다. 논문 약 28,000편, 그림 파일이 있는 14,700편, 이미지 86,000장이다. 그리고 GPU로 같은 연구자의 모든 이미지 영역을 서로 비교하게 했다. 자르기, 크기 조정, 회전, 반전, 색 변환, 대비 반전까지 허용하면서. 후보 쌍 1,616개가 나왔고, 각각을 눈으로 확인하고 픽셀 상관을 쟀다.

여섯 그룹은 다른 실험에 같은 이미지를 다시 썼고, 그게 자기 주장에 영향을 준다. 세 그룹은 영향이 덜하다. 기록된 사례는 이렇다. 이시드로 페레르 그룹은 2020년 1월 *Acta Neuropathologica* 에 MAPT P301T 환자의 타우를 주입한 생쥐 뇌량을 보여주는 공초점 이미지를 실었다. 그리고 2020년 6월 *Frontiers in Molecular Neuroscience* 에 같은 두 시야를 다른 질환 모델의 희소돌기아교세포로 다시 실었다. 핵도 같고 얼룩도 같고, 정렬 후 상관계수는 최대 0.88이다. 녹색 채널은 한 논문에서는 히스톤 표지, 다른 논문에서는 희소돌기아교세포 표지다.

논쟁이 붙는 건 프레이밍이고, 이 스레드는 분노보다 반박을 읽을 만하다. 한 댓글러는 숫자를 깎아 내린다. 상위 200개 그룹 중 17곳이면 문헌의 0.1%이고, 확실히 과소집계지만 "재앙"은 아니라고. 현역 알츠하이머 연구자는 아밀로이드 가설이 가짜 논문 한두 편 때문에 무너진 게 아니라고 주장한다. 유전학과 바이오마커 증거는 수천 건의 연구에서 재현된다, 그림 조립 단계에서 무슨 일이 있었든. 저자는 이 일부를 미리 방어한다. 의도를 주장하는 게 아니라고, 그리고 이유도 댄다. 중복 패널은 공유 대조군, 잘못 붙은 파일명, 대조군 하나를 쓴 두 연구에서 나올 수 있다. 덜 방어되는 건 핸드머의 이 문장이다. "노인을 돌보는 일이 문자 그대로 젊은이의 미래를 흐리게 하고 있다." 한 명은 간병인인 여러 댓글러가 이게 옆에 놓인 사기보다 나쁘다고 말한다. 맞는 말이다. 나머지는 증거로 논하는 글에서 스스로 만든 불필요한 자책골이다.

내가 계속 돌아가게 되는 숫자는 감사 자체의 비용이다. NIH는 알츠하이머 연구에 초당 약 124달러를 쓴다. 이 감사는 그 1초보다 쌌고, 어떤 저널도 투고 시점에 이런 검사를 돌리지 않는다. 알아 둘 것도 있다. 철회된 논문은 PMC에서 그림 파일이 빠지기 때문에, 문제가 알려진 논문 42편으로 한 재현 테스트는 저자에게 아무것도 알려주지 못했다. 그리고 이 논문들 중 그림이 붙어 있는 건 절반 정도뿐이다. 깨끗한 결과가 뜻하는 건 "우리가 얻을 수 있었던 것 중에 노골적인 건 없었다"이지 "깨끗하다"가 아니다.

## 미디어텍 액세스포인트 드라이버: 인증 우회, 키 복원, 32비트 PRNG — 390 points

**390 points** · 120 comments · [openwall.com](https://www.openwall.com/lists/oss-security/2026/12/12/5) · [HN discussion](https://news.ycombinator.com/item?id=50867581)

oss-security에 미디어텍의 AP용 Wi-Fi 드라이버에서 여덟 부류의 결함을 정리한 글이 올라왔다. GL.iNet 4.11.x 펌웨어에서 살펴본 것이다. 가장 추한 건 WPS 쪽이다. WPS 벤더 요소(`dd 04 00 50 f2 04`)를 실은 association 요청이, SSID가 보이는 네트워크라면 RSN 요소 검증 없이 그대로 받아들여진다. WPS가 켜져 있을 필요도 없다. 거부된 association을 그 경로로 두 번째 것에 이어 붙이면 4-way 핸드셰이크가 PMK 32바이트 전부 0, 양쪽 MAC 주소도 0인 상태로 진행된다. ANonce는 `GenRandom()`에서 나오는데, 이건 MAC 주소와 jiffies를 키로 쓰는 PRF-SHA1이고, 틱 값은 평범한 message 1에서 복원된다. 32~40번 추측 만에 핸드셰이크가 끝났고 DHCP 리스가 따라왔다. WPA3 전용, PMF 필수 환경에서도 된다.

키 복원 항목은 더 조용한 방식으로 더 나쁘다. `RandomByte()`는 jiffies로 한 번 시드되는 32비트 LFSR이다. AP의 SAE rand와 mask는 연속된 출력 64바이트이고, 그 합이 commit 스칼라로 평문 전송된다. 그래서 2^32 탐색, 약 10초면 캡처한 WPA3 로그인의 PMK를 비밀번호 없이 복원한다. 이 생성기는 WPS에서 이미 알려진 것이다(CVE-2023-32831, pixiewps). 이걸 SAE에 쓴 건 새로운 것으로 보인다. 그 밖에도, 교환 없이 PMK 0으로 낡은 SAE 로그인이 수락되는 문제, association과 4-way 핸드셰이크 종료 사이의 미인증 평문 프레임 주입(CVE-2025-20674, DEVCORE), 그룹 마스터 키가 그룹 nonce와 같아지는 문제 — 둘 다 같은 틱에서 `GenRandom`으로 나오기 때문이다 —, 연결 해제와 액션 프레임에 대한 PMF 우회, 그리고 프레임 두세 개로 공유기를 재부팅시키는 인증 전 NULL 역참조 두 개가 있다. 퍼징과 바이너리 분석으로 추가 문제 47개가 더 나왔고, 그중 17개는 메모리 안전성이다.

중요한 문장은 이거다. "내가 살펴본 펌웨어 이미지 중 어느 것도 1, 2, 4, 7, 8번을 고치지 않았다." DEVCORE CVE의 수정은 미디어텍 7.6.7.3 소스에는 있고, 그가 본 7.6.x 펌웨어 이미지에는 하나도 없다. 미디어텍 실리콘은 세계 소비자용 AP의 엄청난 비중에 들어가 있고, OpenWrt가 지원하는 하드웨어 상당수도 포함된다. 스레드는 자기 공유기를 확인해 보니 2023년 이후 업데이트가 없다는 사람들로 채워진다. 한 댓글러는 같은 장르의 예전 브로드컴 파서 버그를 떠올린다. 브로드컴은 CVE가 필요 없다는 이유로 거절했다.

## 애플 비밀번호 재설정이 503 오류로 죽어 있다 — 345 points

**345 points** · 193 comments · [iforgot.apple.com](https://iforgot.apple.com/) · [HN discussion](https://news.ycombinator.com/item?id=50875702)

제출된 링크는 일곱 글자짜리 오류를 돌려주는 페이지라, 이야기는 스레드에 있고, 그 스레드는 계정 복구가 디지털 삶의 유일한 열쇠일 때 무슨 일이 벌어지는지에 대한 조사다. 여러 사람이 9월부터 `idmsa.apple.com`이 503을 내고, 패스키 로그인이 실패하고, 봇이 돌리는 비밀번호 시도 때문에 계정이 반복적으로 잠기고, App Store 웹 검색이 401 "An error occurred."를 돌려준다고 보고한다. 한 사람은 함정을 그대로 설명한다. 서비스 장애가 비밀번호가 틀렸다고 알려왔고, 다시 시도했더니 망가진 로그인 화면에 요청을 너무 많이 보냈다며 잠겼고, 재설정 페이지도 열리지 않았다.

가장 좋은 댓글은 이걸 애플 문제로 다루기를 멈추는 댓글이다. 신원과 권한 부여는 필수 인프라가 됐는데, "내 Apple ID가 잠겼다"고 들어가서 말할 수 있는 정부 창구 같은 게 없다. 여권에는 그게 있다. 이메일과 전화번호에는 없다. 연방법은 신용카드 사기 책임은 배분하지만, 당신의 퇴직 계좌에 닿는 인증을 누가 통제하는지에는 침묵한다. 그리고 정부가 신원 확인용으로 요구하는 민간 서비스, 즉 지갑 속 운전면허는 모두의 데이터를 유출했고 효과적인 공적 통제 아래에 있지 않다.

피싱 이야기가 상황을 낫게 하기는커녕 더 나쁘게 만든다. 최다 추천 이야기는 애플 카드 지원이라고 자처한 전화에 비밀번호 재설정 코드를 넘겨준 가족이다. 그 뒤 공격자는 iCloud로 모든 기기를 잠그고 초기화했다. 애플 메일에는 그런 코드를 절대 요구하지 않는다고 적혀 있다. 비기술자인 친척은 그래도 넘긴다. 그리고 iCloud가 곧 복구 경로인 사람에게 주어진 복구 경로는, 정확히 503을 뱉고 있던 그 흐름이다.

## 의료비가 미국인을 짓누르는 사이, 의료계 CEO들은 43억 달러를 챙겼다 — 444 points

**444 points** · 605 comments · [arstechnica.com](https://arstechnica.com/health/2026/12/report-healthcare-ceos-made-17m-on-average-last-year-a-19-increase/) · [HN discussion](https://news.ycombinator.com/item?id=50875995)

Ars의 베스 몰을 거쳐 전한 Stat 분석이다. 미국 의료계 CEO 350여 명이 지난해 합쳐서 43억 달러를 가져갔다. 평균 1,700만 달러, 19% 증가다. 리제네론의 조지 얀코풀로스가 5억 1,400만 달러로 1위이고, 거의 전부가 베스팅된 주식과 옵션이다. 일라이 릴리의 데이비드 릭스는 1억 400만 달러를 받았고 보유 주식은 12억 달러다. 릴리 기업가치가 1조 달러를 넘긴 해였고, 그 배경은 고용주 보험들이 가격 때문에 이미 제한하기 시작한 GLP-1 매출이다. 그 약들의 복제 오프브랜드 버전을 파는 Hims & Hers의 앤드루 두둠은 9,600만 달러를 챙겼다.

따져야 할 건 방법론이고, Stat도 이유를 밝힌다. 요약 보상 표 대신 "실현된 실제 이득"을 썼다. 2025년에 베스팅된 주식을 행사해 경영진이 실제로 받은 돈이고, 몇 년 전에 부여된 주식도 포함된다. 과세 소득을 재는 데는 더 정직한 지표이고, 이사회가 올해 지급하기로 결정한 금액을 재는 데는 더 나쁜 지표다. 주식이 한 해 잘 나가면 그 숫자를 지배할 수 있다는 뜻이기도 하고, 리제네론의 5억 1,400만 달러가 정확히 그렇다.

스레드는 방법론 싸움을 대체로 건너뛰고 예상대로 간다. 보험사들이 비용 때문에 GLP-1 보장을 끊은 바로 그해에, 그 약을 파는 경영진과 그 약을 조제하는 중간상들이 각각 9자리를 챙겼다. 기사에 나오는 누구도 혐의를 받지 않는다. 그게 이 글의 요점이고 댓글창의 요점이다. 사기 문제가 아니라 분배 문제이고, 분배는 한 방향으로 가고 있다.

## 컴파일 타임에 검사하는 메모리 안전한 C와 C++ — 320 points

**320 points** · 223 comments · [safe-c-project.github.io](https://safe-c-project.github.io/) · [HN discussion](https://news.ycombinator.com/item?id=50873078)

Safe C와 Safe C++는 ISO C와 C++ 가운데 검사 가능한 부분집합만 받아들인다. `new`/`delete`, 포인터 연산, 댕글링 참조를 거부하고, 거부할 때마다 안전한 대체물을 짚어준다. 도입 방식이 영리한 부분이다. 기존 빌드에서 기존 컴파일러로 `safec++ -fsyntax-only`로 돌리면 된다. 에러만 내고 파일은 하나도 만들지 않으니, 팀은 아무것도 바꾸기 전에 자기 문제의 크기부터 잴 수 있다. 컴파일러로 돌리면 인덱싱이 안전하다고 증명되지 않는 곳에 런타임 경계 검사를 넣는다. 프로젝트가 직접 포팅한 것들에서 오버헤드는 0%에서 9%였고, 핫 루프에는 `__unsafe`로 빠져나갈 수 있다.

요구하는 재작성은 대개 작다. `int sum(const int *a, int n)`가 `int sum(std::span<const int> a)`가 된다. 포팅 작업 전체에서 가장 흔한 에러 두 개는 객체의 주소를 취하는 것과 빌림(borrow)을 들고 있는 클래스의 임시 객체를 만드는 것이었고, 둘 다 대체가 뻔하다. 이번 10년 안에 Rust로 다시 쓰이지 않을 방대한 C++ 코드에 현실적인 경로다.

스레드의 반론들은 옳은 반론이다. 여러 사람이 Filip Pizlo의 메모리 안전 C 런타임인 Fil-C를 가리키며, 왜 거기에 기여하지 않느냐고 묻는다. 한 댓글러는 더 날카로운 기술적 구분을 한다. 이 규칙들 상당수는 동적(dynamic)인데, SPARK는 모든 경로에 대해 범위 초과 접근과 오버플로가 없다는 걸 정적으로 증명한다. 보증의 종류가 다르다. 누군가는 마케팅 말투도 잡아낸다. "파일을 생성하지 않음"이 아니라 "파일을 쓰지 않음"이라고 쓴 것. 랜딩 페이지를 모델이 썼다는 티다. 그중 어느 것도 도구 자체를 반박하지는 않는다. 다만 여기서 문제는 "버그를 잡느냐"가 아니라 "C++의 두 번째 방언을 계속 관리해 줄 사람이 있느냐"이고, 스레드는 그 답을 주지 않는다.

## Home Assistant 2026.12.2의 긴급 보안 업데이트 — 272 points

**272 points** · 175 comments · [home-assistant.io](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/) · [HN discussion](https://news.ycombinator.com/item?id=50867211)

Trail of Bits가 12월 10일 `orjson`의 치명적 취약점을 공개했다. Home Assistant는 JSON 처리를 이걸로 하기 때문에 다음 날 2026.12.2를 내놨다. Nabu Casa는 예방 차원에서 2026.12.1 및 그 이전 버전의 Home Assistant Link 원격 접속을 막고 Link 사용자 전원에게 메일을 보냈다. 순서는 맞다. 다만 집을 비운 사람들은 업데이트할 때까지 집의 원격 제어를 잃었다는 뜻이기도 하다. orjson 공개 자체는 이미 이 아카이브에 281 points로 올라와 있고 숫자는 오르는 중이다.

댓글에는 유용한 정정이 두 개 있다. 첫째, 이건 의존성 버그이지 Home Assistant 버그가 아니다. "치명적 Home Assistant 취약점"이라는 프레이밍 때문에 orjson을 내장한 수많은 프로젝트가 이걸 건너뛸 것이다. 둘째, 제목의 버전 표기는 문제가 되는 방식으로 틀렸다. 취약한 버전은 2026.12.1 및 그 이전이고 2026.12.2가 수정판이다. 페이지 본문에 그렇게 적혀 있고, 대충 훑는 시스템 관리자는 이걸 거꾸로 이해한다.

약간의 아이러니라면, 사람들이 칭찬하는 부분이 업데이트 경로라는 것이다. 버튼 하나, 자동 백업, 그다음 업그레이드. 기업용 소프트웨어를 직업으로 관리하는 사람들이 모인 스레드에서 그런 칭찬이 나온다. 스레드에는 2026.9에서 올렸다가 기기 이름을 전부 잃었다는 사람도 있다. 홈 오토메이션 세금의 나머지 절반이다.

## 시게이트, 내년 HDD 공급 물량 전부 매진 — 263 points

**263 points** · 204 comments · [tomshardware.com](https://www.tomshardware.com/pc-components/hdds/seagate-has-sold-out-all-of-next-years-hdd-supply-keeps-raising-prices-to-test-demand-and-still-hasnt-hit-a-price-ceiling-margins-surge-from-20-percent-to-60-percent-amid-14-quarter-shortage) · [HN discussion](https://news.ycombinator.com/item?id=50871734)

기사 본문은 나한테 로드되지 않았다. Tom's Hardware가 뉴스레터 껍데기만 내주고 텍스트는 안 줬다. 그래서 여기 숫자들은 헤드라인과 스레드에서 가져온다. 시게이트가 내년 HDD 공급 물량을 전부 팔았고, 가격 상한을 찾으려고 계속 올리는데 아직 못 찾았고, 14분기째 이어지는 공급 부족 한복판에서 마진이 20%에서 60%로 뛰었다. 이 숫자가 맞다면, 이달의 AI 붐 이야기 중 가장 모호하지 않은 사례다. 오르는 가격에 1년치 생산능력을 다 팔고 마진이 세 배가 된 것, 그게 수요가 비탄력적이고 자기도 그걸 안다는 공급자의 행동이다.

스레드에서 가장 좋은 회의론은 누가 사는지에 관한 것이다. 한 댓글러는 매진된 물량 중 얼마가 데이터센터의 소비가 아니라 예상 재고를 쌓는 유통사와 리셀러 몫이냐고 묻는다. 둘은 다른 이야기다. 하나는 수요, 다른 하나는 수요에 대한 베팅이고, 그 베팅은 세게 되감길 수 있다. 다른 사람은 통합 각도를 짚는다. 시게이트와 도시바가 둘 다 TDK의 자기헤드 사업에 입찰 중이다. 업계 유일의 독립 헤드 공급사이고 도시바의 유일한 공급처다. "이게 왜 합법이냐"에 좋은 답을 하는 사람은 없다.

소비자 쪽은 이미 좋지 않고 일화는 끊이지 않는다. SSD 업그레이드에 기기 값보다 많은 돈을 내는 사람들, 그리고 시게이트를 손절했다가 공급 부족 때 자기 규칙을 깨고 다시 산 사람들의 시게이트 특유의 고장담이 놀랄 만큼 많다. 사람들이 실제로 쓰는 우회로는 테라바이트당 5년 전 가격으로 나오는 기업용 SAS 리퍼 드라이브다.

## 사라지는 화이트 크리스마스 — 332 points

**332 points** · 179 comments · [adriankrebs.ch](https://www.adriankrebs.ch/blog/white-christmas/) · [HN discussion](https://news.ycombinator.com/item?id=50874752)

가능한 한 가장 작은 주장만 담은 데이터 기사다. 미국 대도시권 28곳, 독일·오스트리아·스위스 22개 도시, 폴란드·체코 14개 도시를 대상으로, 기록을 1951년까지 거슬러 올라가 묻는다. 크리스마스 아침에 땅에 눈이 쌓여 있던 날이 얼마나 자주 있었나? 2025년의 답은 미국 16%, 독일어권 5%, 폴란드·체코 10%였다. 미국의 5년 평균은 1960년대 초 54%로 정점을 찍었다.

가치는 방법에 있다. NOAA 기준은 며칠 전에 내린 눈이라도 크리스마스 아침에 땅 위에 1인치가 있으면 인정하고, 유럽 관측소들은 센티미터 단위로 보고하니 기준선이 3cm다. 도시당 관측소 하나, 동일 가중치, 그리고 1951–1980년과 1996–2025년 두 기간 모두에서 크리스마스 관측값이 최소 20개인 도시만 넣었다. 그래서 인구 100만 이상 미국 대도시권 52곳 중 19곳이 빠졌다. 두 기간 모두 화이트 크리스마스가 없었으니 그릴 것이 없다. 영국 기록은 등록 장벽 뒤에 있고 스웨덴·핀란드 관측소는 결측이 너무 많다. 지도가 부분적이라는 걸 스스로 인정한다.

2010년의 급등은 반례가 아니라 교훈적인 이상치다. 그해 독일·오스트리아·스위스 22개 도시 중 18곳이 화이트 크리스마스를 맞았다. 1969년 이후 독일에서 가장 추웠던 12월이 이어진 결과였다. 1년 뒤엔 딱 한 곳이었다. 5년 이동평균이 그걸 매끄럽게 넘기고, 2015년에 2010년이 창에서 빠져나가면 선은 다시 떨어진다. 이게 기후변화냐 날씨냐로 싸우고 싶다면, 이 기사가 도구를 준다. 개별 연도는 아무것도 말해주지 않고, 이동평균선이 신호다.

## 남극해, 껍질을 녹이는 임계점에 다가서다 — 211 points

**211 points** · 227 comments · [science.org](https://www.science.org/content/article/southern-ocean-nears-ominous-shell-dissolving-threshold) · [HN discussion](https://news.ycombinator.com/item?id=50866496)

2,000미터까지 내려갔다 올라오는 생지화학 Argo 부이들이 이제 남극해를 수만 번 프로파일링했다. MBARI의 Ken Johnson은 이번 주 AGU에서 남극 근처 겨울철 표층수가 아라고나이트 불포화까지 약 4년 남았다고 말했다. 탄산칼슘이 침전을 멈추고 녹기 시작하는 지점이다. "우리는 4년 안에 거기 도달한다." 모델 예측이 아니라 물속 추세를 잰 값이다. 불포화가 되면 익족류 껍질과 아라고나이트를 만드는 모든 생물의 유생이 물질을 잃기 시작한다.

메커니즘은 구체적이고 알아둘 만하다. 남극해는 그 위에서 죽어 분해된 모든 것에서 탄소를 축적한 심층수를 용승시킨다. 강한 극주변 바람이 그걸 표층으로 끌어올리고, 겨울은 두 가지 일을 한다. 더 차가운 물을 더해 CO2를 더 흡수하게 하고, 효과를 농축시킨다. McNeil과 Matear는 2008년 PNAS에서 이걸 예측했고, 2030년대 불포화를 점쳤다며 과장이라고 비난받았다. 이제 부이들은 2030년대 초도 낙관적이라고 말한다.

댓글은 둘로 갈린다. 해양 산성화는 왜 이렇게 주목을 못 받냐고 묻는 사람들과, 오르도비스기엔 대기 CO2가 더 높았으니 괜찮을 거라고 주장하는 사람들. 두 번째 논리가 익숙한 범주 오류다. 문제는 적응의 시간축 대비 변화 속도이지, 생물권이 전혀 다른 생물권이던 지질 시대와 견준 절대 수치가 아니다. 모든 논문이 산도와 pH를 구분해야 한다고 말하는 댓글러는 기술적으로 맞지만, 기사가 그 둘을 혼동한 적이 없다는 점을 놓친다.

## 극한 폭염에서 피부를 최대 12°C 식히는 공학 섬유 — 207 points

**207 points** · 98 comments · [kaust.edu.sa](https://www.kaust.edu.sa/en/news/engineered-fabric-cools-skin-by-up-to-12-degrees-celsius-in-extreme-heat) · [HN discussion](https://news.ycombinator.com/item?id=50875205)

"Anti-B"라는 별명이 붙은 직물에 대한 KAUST 보도자료. *Microsystems & Nanoengineering*에 실렸다. 새우와 게 껍질에서 뽑은 키토산을 폴리옥시메틸렌에 수소결합시키고, 전고분자 광자 섬유로 뽑아내 햇빛을 반사하고 체열은 내보내며, 땀에 젖은 옷에서 냄새를 만드는 박테리아를 억제한다. 기존 냉각 직물보다 나은 점은 항균 기능이 섬유에 내장됐다는 것이다. 금속산화물 나노입자나 금속-유기 골격체로 덧입히면 땀에 분해되거나 건강 문제가 따라붙는다. 롤투롤로 미터 단위 시트를 만든다는 것, 그 문장이 이걸 흔한 나노소재 데모와 갈라놓는다.

12°C는 극한 폭염에서 면 대비 측정한 피부 온도 차이고, 이건 보도자료다. 여느 보도자료처럼 다뤄야 한다. 숫자는 최상의 경우이고, 비교 대상은 직물 하나이며, 세탁 50회 후 어떻게 되는지, 미터당 얼마인지, 촉감이 어떤지는 자료에 없다. 키토산은 수산 폐기물이라 싸고 폴리옥시메틸렌은 범용 플라스틱이니, 원가 논리는 그럴듯하지만 입증된 건 아니다.

스레드는 대체로 이게 존재하길 바라는 사람들과, 개인 냉방이 에어컨 옆에서 저평가됐다는 정확한 지적이다. 방 하나를 킬로와트로 식히는 대신 사람 하나를 수백 그램의 직물로 식힌다. 그게 이 기술의 진짜 명분이고, 12°C보다 강하다.

## TableTop-Beamer: 보드게임을 위한 분위기 연출 프로젝션 매핑 — 401 points

**401 points** · 84 comments · [github.com](https://github.com/McFredward/TableTop-Beamer) · [HN discussion](https://news.ycombinator.com/item?id=50867196)

천장에 단초점 프로젝터, 라즈베리 파이에 USB 카메라, Node 서버. 보드 위에 방이라고 다각형을 그려 넣고 애니메이션을 지정한 다음, 게임이 돌아가는 동안 폰에서 경보, 화재, 스캐너, 침입자를 터뜨린다. Nemesis와 Nemesis: Lockdown에서는 카메라가 투사를 정렬하고 보드의 물리적 상태로 효과를 발동시킬 수 있으며, 외계인용 AI 플레이어도 옵션으로 있다. GPLv3, 커밋 2,496개, 태그 61개, 버전 2.2.1. README는 AI를 많이 썼고 버그가 있다고 인정한다. 보드 인식 학습 데이터가 전부 저자 자기 테이블, 카메라 각도, 조명에서 나왔다고 README가 대놓고 말한다. 그러니 당신의 세팅에서는 기물을 못 알아볼 거라고 봐야 한다.

흥미로운 건 댓글이다. 대부분 코드 얘기가 아니다. 가장 강한 반론은 이게 상품으로 팔리는 두뇌 속 극장이라는 것. 게임마스터가 에셋을 사고 효과를 설계하며 쓰는 한 시간은 게임을 진행하지 않는 한 시간이고, 바로 이런 연출을 위한 전문 게임마스터 시장까지 생겼다. 복잡한 보드게임을 배우기 어려워하는 사람의 반론도 공정하다. 힌트와 추천 수가 보드에 투사된 첫 라운드가, 하느냐 마느냐를 가를 수 있다.

스레드의 기술사도 남겨둘 만하다. 이건 Dynamicland의 형태다. 프로젝터에 카메라, 테이블을 해석하는 컴퓨터. 하드웨어가 더 싸고 밝아졌을 뿐이다. Tilt Five는 고글 버전을 시도했다가 뜨지 못했고, 평면 테이블톱 스크린은 영화 밖에서 자리잡지 못했다. 되풀이되는 제안은 반투명 매트 아래 대형 평면 패널이다. 폐색과 조명 문제를 없애는 대신, 이걸 마법처럼 느끼게 하는 트릭을 포기한다.

## Show HN: 탈중앙 "인터넷" 만들기 — 229 points

**229 points** · 146 comments · [github.com](https://github.com/plainprince/pwb) · [HN discussion](https://news.ycombinator.com/item?id=50864434)

PlainWeb은 서버리스 웹의 Rust 구현이다. 풀도 없고 중복 작업도 없다. 색인, 랭킹, 검증, 도메인 할당은 노드들에 샤딩되고, `search.plain`, `register.plain`, `gossip.plain` 같은 것들이 프로토콜 수준의 서비스로 돌아간다. `.plain`은 브라우저가 전달하는 페이지의 공식 네임스페이스이고, `.pwb`, `.non`, `.yep` 등등은 참여자가 "희소 크레딧"으로 선점할 수 있다. 커밋 75개.

설계에서 가장 많은 걸 알려주는 부분은 부트스트랩이다. 시드 노드는 정확히 하나뿐이고, 서명된 `deploy/join.json` 디스크립터로 접속한다. 두 번째 시드를 추가하려면 메인테이너의 릴리스 키가 필요하다. 클라이언트가 서명자를 고정하기 때문에, 자체 서명한 디스크립터는 설계상 거부된다. 중앙 서버가 없다는 게 전체 세일즈 포인트인 네트워크에서 시드 하나는 단일 장애점이다. README는 이 점을 솔직하게 인정한다(시드 하나가 죽으면 "추가 시드가 도움이 된다"). 숨기는 것보다 낫다. 하지만 메인테이너가 쥔 서명 키와 부트스트랩 주소 하나짜리 탈중앙 웹은, 그게 바뀌기 전까지는 한 명짜리 연합이다.

이게 이 장르 전체에 대한 정직한 진단이다. P2P 웹에서 어려운 부분은 애초에 DHT가 아니었다. 발견, 스팸, 모더레이션, 그리고 누군가는 첫 노드를 돌려야 한다는 사실이다. 이 프로젝트는 네이밍과 검색에는 진짜 답이 있고, 나머지 셋에는 아직 답이 없다.

## 낡은 Echo Dot에게 말 걸어 고향을 144 km² 오픈 월드로 만들다 — 244 points

**244 points** · 114 comments · [quesma.com](https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/) · [HN discussion](https://news.ycombinator.com/item?id=50876644)

Kudowa-Zdrój는 체코 국경에 붙은 폴란드의 온천 마을이다. 글쓴이는 Codex에 약 100달러를 쓰고 3주를 썼다. 대부분 Echo Dot을 통해 대화하면서. 결과물은 144 km²의 운전되고 날고 걸어지는 마을이다. 패러글라이딩을 할 수 있는 온천 공원부터 활공기를 탈 수 있는 체코 마을 비행장까지. 딸들이 조부모 집까지 걸어갈 수 있냐고 물었고, 이제 정말 걸어갈 수 있다. "메타는 메타버스에 800억 달러를 썼고 사람들은 그걸 싫어한다"가 오프닝이고, 이 한 줄이 참 많은 일을 해낸다.

실제 주제는 음성 기반 빌드다. 되묻는 질문을 던지고 일이 끝나면 보고하는 양방향 어시스턴트를, 데모가 아니라 게임에 대고 검증했다. 댓글은 비용과 품질 양쪽에서 반박한다. Claude로 비슷한 걸 만드는 사람은 건물 하나당 좋은 사진 기준 0.50달러, 더 좋은 모델이면 최대 10달러라고 한다. 파이프라인이 보기보다 똑똑하지 않다면 도시 전체 계산은 100달러보다 훨씬 나빠진다. 또 다른 사람은 아직 분위기로 코딩한 좋은 게임을 못 봤다고 한다. 둘 다 사실일 수 있다. 마을은 알아볼 만하고 마을 사람 절반이 해봤다. 그건 "좋은 게임"과는 다른 성공 기준이다.

## PWA 설치가 훨씬 쉬워졌다 — 304 points

**304 points** · 162 comments · [blogs.windows.com](https://blogs.windows.com/msedgedev/2026/12/10/making-the-web-a-better-place-to-discover-and-install-apps/) · [HN discussion](https://news.ycombinator.com/item?id=50871407)

Web Install API가 Edge와 다른 Chromium 기반 브라우저에 들어왔다. 이제 사이트가 자기 UI 안에 자기 설치 버튼을 놓고, 브라우저의 설치 다이얼로그로 넘길 수 있다. 그게 전부다. 흥미로운 건 이 뻔한 문제, 그러니까 설치는 브라우저가 아이콘을 보여주기로 결정할 때만 발견된다는 문제가, 사이트가 통제하는 인터페이스를 갖기까지 이렇게 오래 걸렸다는 점이다.

중요한 이유는 배포다. 사용자가 원하는 바로 그 순간에 설치를 요청할 수 있는 웹 앱은, 메뉴 항목이나 주소창 글리프에 기대지 않는다. 그건 한 부류의 소프트웨어 전체에서 "북마크"와 "앱" 사이의 실질적 간극을 대부분 메운다. 회의적으로 볼 이유는, 같은 발표가 3년 전이었다면 Chrome 기능이었을 거라는 점이다. 지금은 Edge 이름을 달고 블로그에 올라왔고, 그 브라우저 시장의 플랫폼 소유자는 대안을 직접 판다.

스레드는 예상대로 PWA가 앱이냐 아니냐로 싸운다. 더 나은 버전의 논쟁은 설치세에 관한 것이다. 설치를 게이트하는 모든 플랫폼은 수수료나 권한을 떼간다. 웹의 장점은 더 나은 게 아니라 게이트가 없다는 것이었다. 설치를 쉽게 만드는 API는 사용자에게 이득이고, 그 세금을 걷던 쪽에게는 작은 손실이다.

## 새 서버에서의 첫 단계들 — 281 points

**281 points** · 144 comments · [david.alvarezrosa.com](https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/) · [HN discussion](https://news.ycombinator.com/item?id=50876802)

개인 참고용으로 쓴 체크리스트인데, 그래서 더 유용하다. 큰 루트 파티션 하나에 큰 스왑, 서버에는 지원 기간 때문에 Arch보다 Debian, 무엇보다 먼저 `dig`로 A/AAAA 레코드 확인, 비밀번호 바꾸고 `apt full-upgrade` 하려고 root 로그인, 비루트 sudo 사용자, 낯선 셸을 디버깅하는 건 그 자체로 별도의 고통이라 닷파일은 일찍 클론. 새로운 건 하나도 없다. 그게 핵심이다. 이 글은 여러 프로바이더에서 이걸 수십 번 해본 사람의 산출물이다.

이견은 댓글에 있고, 그게 재미있는 부분이다. 최신 디스크에서의 스왑 크기, 절대 리사이즈할 생각이 없다면 루트 파티션 하나가 맞느냐, 그리고 영원한 Debian 대 나머지 논쟁. 서버에서는 그게 보통 취향이 아니라 커널 지원 기간에서 결판난다.

## Acorn Computers 공동 창업자 Chris Curry, 80세로 별세 — 275 points

**275 points** · 74 comments · [bbc.co.uk](https://www.bbc.co.uk/news/articles/cw62p1pevy79o) · [HN discussion](https://news.ycombinator.com/item?id=50861722)

Curry는 Sinclair Radionics에서 Clive Sinclair와 함께 일했고, 1978년 12월 케임브리지에서 Hermann Hauser, Andy Hopper와 함께 Acorn을 공동 창업했다. Acorn은 영국 교실 한 세대에 컴퓨터를 심은 BBC Micro를 만들었고, Archimedes도 만들었다. Arm의 성명은 그가 "최초의 Arm 프로세서를 낳은 회사와 엔지니어링 문화"를 짓는 데 기여했다고 적는다. 그게 정확한 표현이다.

BBC 기사 자체보다는 낫다. BBC 기사는 Acorn이 "최초의 Arm 프로세서를 개발했고, BBC Micro에서 처음 상업적으로 쓰였다"고 말한다. BBC Micro는 6502를 달고 나왔고, ARM이 상업적으로 처음 쓰인 건 1987년 Archimedes다. 실수는 작지만, 바로 그 실수가 실제 간극을 지운다. 영국에 프로그래밍을 가르친 기계, 그리고 5년 뒤의 완전히 다른 기계. 역사상 가장 많이 라이선스된 CPU 아키텍처가 된. 첫 번째에서의 Curry의 역할이 두 번째를 가능하게 했다.

댓글은 전부 BBC Micro 추억이다. 이런 스레드에서 원하는 바로 그거다. 카세트로 Elite 로딩하기, break 키를 비활성화해서 IT 수업 오후를 날려버린 프로그램, 그리고 아버지가 방학 때 학교 BBC Micro를 집으로 가져온 사람.

## 그 밖의 새 글

- **[Ask HN: 무엇에 낙관적인가?](https://news.ycombinator.com/item?id=50872798)** · 540 points — edge.org의 연례 질문 포맷을 HN에서 돌려보려는 시도. 댓글 1,055개는 오늘 페이지에서 최고 참여도이고, 이 포맷에 대한 수요가 어느 정도인지 말해준다.
- **[고양이 쓰다듬기 시뮬레이터](https://pet-the-cat.pages.dev/)** · 490 points — 브라우저에서 쓰다듬을 수 있는 고양이. 볼륨과 통통함 조절도 있다. 스레드의 불만이 유용한 부분이다. 여러 명이 잘못 쓰다듬어도 반응이 없다고 지적하고, 한 명은 코딩 에이전트가 지금 할 수 있는 걸 생각하면 실망스럽다고 한다. 최고의 댓글: 반쯤 아문 긁힌 자국이 있어야 한다.
- **[Ask HN: 좋아하는 마이너 책은?](https://news.ycombinator.com/item?id=50865757)** · 452 points — 아시모프의 *Short History of Chemistry*, 레싱의 *Ernst and Falk*, 함순의 *Pan*. 기준은 오직 '덜 알려졌고 흥미로울 것' 하나뿐이고, 그래서 늘 나오는 추천 스레드보다 나은 목록이 나온다.
- **[방문한 링크는 보라색이다](https://dbushell.com/2026/11/16/visited-links/)** · 209 points — `:visited` 스타일을 다시 켜는 것에 관한 블로그 글. Kev Quirk가 왜 다들 그만뒀냐고 물은 게 계기였다. Wikipedia, MDN, GOV.UK 디자인 시스템은 아직도 그렇게 한다. 프라이버시 제약 때문에 브라우저가 스타일링 가능한 범위를 제한한다. 웹 배관 중 얼마나 많은 게 하중을 받치는지 알려주는 유용한 알림이다.
- **[사는 곳과 사는 곳이 아닌 곳](https://wherewelive.bogachev.fr/)** · 203 points — 국가를 가리키면, 수도 면적만 한 땅에 그만큼의 인구를 담으려면 얼마나 넓은 땅이 필요한지 보여주는 지구본. 흥미로운 데이터는 밀도 지도가 아니라, 왜 아무도 안 사는지에 따른 토지 비중 분해다. 너무 건조, 너무 추움, 숲, 물, 너무 가파름, 농지.
- **[OpenAI, 매출 성장 크게 둔화된 것으로 보도돼](https://www.wsj.com/tech/ai/openai-financials-show-just-how-much-it-has-riding-on-new-model-launches-e6b6ac98)** · 203 points — 12월 5일 이 아카이브가 Guardian 보도로 다룬 이야기의 원본 WSJ 기사. 9일 뒤 다른 URL과 헤드라인으로 다시 올라왔다. 새 토론, 같은 사실: 약한 모델 출시 이후 거의 모든 부문에서 4분기 매출 목표를 놓쳤다. 스레드 자체의 논쟁은 해법이 제품 집중이냐 모델이냐인데, 재무제표가 결판내는 질문은 아니다.

## 아직 페이지에 남은 글

200편이 넘는 글 중 150편은 이미 아카이브에 있었다. 54편은 마지막으로 집계된 뒤 5점 이상 움직였고, 한 편은 점수가 내렸다(시스코 Secure Email Gateway RCE, 230 → 228 — 재게시가 아니라 페널티다):

| 스토리 | 이전 | 12-13 |
| --- | --- | --- |
| [외교관들은 세상을 어떻게 보는가](https://asteriskmag.com/issues/15/how-diplomats-see-the-world) | 562 (12-12) | 873 (+311) |
| [abc 추측 [pdf]](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) | 338 (12-12) | 610 (+272) |
| [STOP CSAM 법안을 멈춰라](https://blog.cryptographyengineering.com/2026/12/11/stop-the-stop-csam-act/) | 803 (12-12) | 1,016 (+213) |
| [검색 밀수: AI는 자기 주장을 입증하려 연구를 조작한다](https://www.danshapiro.com/blog/2026/12/search-smuggling/) | 629 (12-12) | 756 (+127) |
| [네트워킹 스위치 ASIC 칩 만들기](https://essenceia.github.io/projects/expresso/) | 208 (12-09) | 257 (+49) |
| [orjson의 패치되지 않은 치명적 취약점들](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/) | 243 (12-12) | 281 (+38) |
| [애플 스토어 구독 체험 가입](https://consumerrights.wiki/w/Apple_Store_subscription_trial_sign-ups) | 452 (12-12) | 486 (+34) |
| [GPT-6.3 Astra, 작업당 비용 4분의 1로 Claude Fable 5.2에 1점 차](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) | 487 (12-12) | 520 (+33) |
| [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | 1,707 (12-12) | 1,739 (+32) |
| [TRACE 법안에 대한 메모](https://neilmacintyre.com/posts/trace-act/) | 319 (12-12) | 350 (+31) |
| [암호학 연구자들의 성명](https://cryptography-letter.ai) | 536 (12-12) | 566 (+30) |
| [논문에서 보고되지 않은 난수 생성을 탐지하기](https://moreisdifferent.blog/p/detecting-random-number-generator) | 483 (12-12) | 512 (+29) |
| [OpenFace – 오픈소스 AI 모델을 위한 영구 아카이브](https://openface.co/) | 976 (12-12) | 998 (+22) |
| [당신 아들이 오픈소스 AI 해커인가요?](https://trustmebrocertificateauthority.com/doc/cs/security/2026-12-10-treginaldgibbons-isyoursonanopensourceaihacker.html) | 1,136 (12-12) | 1,157 (+21) |
| [Claude는 내가 소유한 Kindle 책의 DRM을 제거한다고 의심하고 스스로 종료했다](https://twitter.com/jcenters/status/2131159012800626885) | 501 (12-12) | 522 (+21) |
| [Ask HN: AI를 배우기 위한 기술서적?](https://news.ycombinator.com/item?id=50854831) | 343 (12-12) | 364 (+21) |
| [다리오 아모데이, TRACE 법안으로 오픈 LLM을 없애려는 건가?](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants) | 2,069 (12-12) | 2,089 (+20) |
| [HDCP 2.x 깨기 – 1부: 펌웨어 속의 키](https://binary.ninja/2026/12/10/breaking-hdcp-2x-keys-in-the-firmware.html) | 272 (12-12) | 292 (+20) |
| [내 노트북에서 10억 동시 연결(C1B) 문제 해결하기](https://kyle.cascade.family/posts/solving-the-1-billion-concurrent-connections-c1b-problem-on-my-laptop/) | 208 (12-09) | 227 (+19) |
| [윈도우 제로데이 14개를 공개한 연구자 MSNightmare, 사망 보도](https://blog.projectnightcrawler.dev/posts/2026-12-10-yes-he-is-indeed-gone-and-it-is-difficult-to-process/) | 622 (12-12) | 639 (+17) |
| [Portable Markdown – PDF의 대안](https://portablemarkdown.com) | 552 (12-12) | 569 (+17) |
| [IBM, HashiCorp 사건 관련 언급 금지](https://twitter.com/GergelyOrosz/status/2131474363119800642) | 447 (12-12) | 462 (+15) |
| [Show HN: 아이들을 위해 레트로 게임기를 만들었다](https://simedw.com/2026/12/10/skiva-retro-console/) | 390 (12-12) | 404 (+14) |
| [미 정부와 프런티어 AI 연구소들, 오픈웨이트 모델 제거를 모의하나?](https://twitter.com/franzbruckhoff/status/2130839147124519241) | 966 (12-12) | 979 (+13) |
| [전 세계 여권·비자·출입국 시스템 장악하기](https://eaton-works.com/2026/12/10/god-mode-at-the-border/) | 504 (12-12) | 517 (+13) |
| [Jank, ClojureNative로 개명](https://jank-lang.org/blog/2026-12-11-clojurenative/) | 449 (12-12) | 462 (+13) |
| [내 자전거를 도둑맞았다. 추적해서 되찾았다](https://duggan.ie/posts/my-bike-was-stolen-i-tracked-it-down-and-got-it-back) | 315 (12-12) | 327 (+12) |
| [에반게리온 UI](https://www.ff.bio/ui/evangelion) | 1,069 (12-12) | 1,079 (+10) |
| [어텐션은 정말로 전부다](https://nickalexander.org/attention-really-is-all-you-need.html) | 825 (12-12) | 835 (+10) |
| [Cosmopolitan v5.0](https://github.com/jart/cosmopolitan/releases/tag/5.0.0) | 397 (12-12) | 407 (+10) |
| [Lean도 멋지지만, Dafny는 들어봤나?](https://gavinray97.github.io/blog/lean-is-cool-but-have-you-heard-of-dafny) | 252 (12-12) | 262 (+10) |
| [Radius](https://earendil.com/posts/radius/) | 312 (12-12) | 321 (+9) |
| [8Gb/s 인터넷을 위해 집 네트워크를 10Gb/s로 올렸다](https://louwrentius.com/i-upgraded-my-home-network-to-10-gbs-for-8-gbs-internet.html) | 235 (12-12) | 244 (+9) |
| [Claude가 사고를 지어낸 언어로 숨기려 했다. 언어학자가 해독하다](https://twitter.com/echinaceous/status/2130878499208724658) | 532 (12-12) | 540 (+8) |
| [GitHub Sponsors, 1천 달러 기부에 1천 달러 수수료를 떼다](https://hyperknot.com/blog/github-sponsors-fee-bug/) | 3,100 (12-12) | 3,107 (+7) |
| [HashiCorp, 44시간째 침해 관련 업데이트 없음](https://twitter.com/GergelyOrosz/status/2131369752366821563) | 398 (12-12) | 405 (+7) |
| [HN에 감사: 6년의 수학](https://news.ycombinator.com/item?id=50798828) | 1,285 (12-11) | 1,291 (+6) |
| [도널드 커누스의 강연 「Claude와 컴퓨터 프로그래밍의 예술」에 대하여](https://www.lesswrong.com/posts/g4fRpj6S9joAhSkWk/donald-knuth-near-the-end) | 1,110 (12-11) | 1,116 (+6) |
| [Qwen-SVG](https://github.com/QwenLM/Qwen-SVG) | 754 (12-12) | 760 (+6) |
| [사모펀드가 반려동물 진료를 망친다, 수의사와 보호자들 말](https://www.berkeleyside.org/2026/12/07/private-equity-veterinarian-pet-care) | 610 (12-12) | 616 (+6) |
| [Olo – BeOS 정신을 담은 리눅스용 통합 데스크톱](https://olo-desktop.com/) | 598 (12-11) | 604 (+6) |
| [코닥, 장기 기록 보존용 마이크로필름 부활](https://www.kodak.com/en/company/press-release/kodak-revives-microfilm-for-long-term-records-preservation/) | 502 (12-11) | 508 (+6) |
| [WebAssembly로 컴파일된 리눅스 브라우저 탭에서 도는 Android 17 (unkernel)](https://wasmdroid.dev/) | 345 (12-10) | 351 (+6) |
| [더 많은 사람이 해야 할 친절한 일](https://unturnedhovel.bearblog.dev/a-really-kind-thing-more-people-should-do/) | 250 (12-12) | 256 (+6) |
| [덴마크 신생 SNS Theta, 이틀 만에 8만 6천 사용자](https://cphpost.dk/2026-12-08/news/round-up/new-danish-social-network-theta-reaches-86000-users-in-two-days/) | 997 (12-12) | 1,002 (+5) |
| [Android에서 iOS 27을 앱으로 실행하기](https://github.com/tiann/iDroid) | 523 (12-11) | 528 (+5) |
| [로컬 LLM 개발 시대가 왔나?](https://blog.klabbet.com/2026/12/07/local-llm-development-is-here/) | 507 (12-10) | 512 (+5) |
| [Ask HN: AI "실력"은 무의미한가?](https://news.ycombinator.com/item?id=50796504) | 506 (12-11) | 511 (+5) |
| [HashiCorp, HCP Terraform 무단 접근 확인](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-9-2026/78844) | 502 (12-11) | 507 (+5) |
| [DeepSeek, 2,500억 달러 IPO 검토, 2월까지 신고서 제출](https://www.reuters.com/world/china/deepseek-weighs-250-billion-ipo-valuation-filing-by-early-february-people-say-2026-12-10/) | 476 (12-12) | 481 (+5) |
| [Grafana, 옵저버빌리티용 오픈웨이트 모델 공개](https://grafana.com/press/2026/12/10/grafana-labs-introduces-specialized-open-weight-and-decision-models/) | 348 (12-11) | 353 (+5) |
| [Vevo 운영 종료, 뮤직비디오는 남는다](https://www.rollingstone.com/music/music-news/vevo-ending-operations-music-videos-1235672327/) | 272 (12-11) | 277 (+5) |
| [애플, 기기 대금 미납 시 iPhone 앱 잠금 시험](https://geekspin.co/apple-tests-locking-iphone-apps-over-missed-device-payments/) | 271 (12-11) | 276 (+5) |
| [Crush v1.0](https://github.com/charmbracelet/crush/releases/tag/v1.0.0) | 259 (12-12) | 264 (+5) |

## 관통하는 흐름

새로 올라온 글들을 관통하는 세 가지가 있는데, 모두 검증에 관한 것이다.

리만 페이지, 알츠하이머 감사, Safe C++ 서브셋, orjson 패치는 서로 다른 각도에서 같은 수법이다. 기관에 대한 신뢰로 결판나던 주장을 떼어내고, 누구나 다시 돌려볼 수 있는 값싼 자동 검사로 바꿔놓는 것. 서덜랜드는 11분어치 연산으로 OpenAI의 증명을 검증했다. 핸드머는 100달러어치 토큰으로 8만 6,000개 수치를 감사했다. Safe C++은 사고 회고 단계가 아니라 컴파일 시점에 안전하지 않은 코드를 거부한다. 어느 것도 새로운 발상이 아니다. 새로운 건 올해 이 각각이 일상이 될 만큼 값싸졌다는 점이고, 그런데 아직 어느 것도 일상이 아니다. 원고가 들어올 때 이미지 검사를 돌리는 저널은 없고, 대부분의 리뷰어는 Lean을 다시 돌려보지 않으며, Home Assistant는 수백 개 프로젝트가 활짝 열어둔 의존성에 당일 패치를 내놨다.

두 번째 흐름은 희소성을 누가 챙기는가다. 시게이트가 마진 세 배로 1년치 드라이브를 완판한 것, 보험사들이 그 돈을 벌어준 약을 배급하는 동안 의료 경영진 350명이 43억 달러를 챙긴 것, 전 세계 라우터 절반에 들어간 MediaTek 칩의 수정이 배포된 이미지에는 없고 소스 트리에만 있는 것. 각 경우 모두 그 가치는 임대료를 걷는 쪽이 만든 적이 없고, 각 경우 모두 공급이 빡빡해져서 이제 그 임대료가 눈에 보인다.

세 번째는 더 조용하다. 측정 자체가 논거다. 크리스마스 적설 확률 16% 대 1960년대 정점 54%, 4년 안의 아라고나이트 불포화, 수도 면적을 국가 인구밀도로 나눈 값. TRACE 법안과 크립토 대재앙, 모델 발표가 여전히 지배하는 페이지에서 2월에도 여전히 참일 것은 데이터 글들이다.

프런트페이지 자체는 크게 움직이지 않았다. 200점을 넘은 글이 173편으로 어제보다 9편 줄었고, 5점 이상 오른 이월 글이 54편이며, 하룻밤 사이 가장 크게 움직인 것은 지난주와 같은 논쟁들이었다 — 「How Diplomats See the World」 311점 상승, abc 추측 프리프린트 272점 상승, STOP CSAM 법안 213점 상승, GPT-6.3 Astra 32점 상승. 페이지가 일주일째 이렇게 고정되어 있으면 뉴스는 새로 들어온 쪽에 있는 법이고, 오늘 그 자리를 대부분 차지한 건 남의 작업을 검증해보는 사람들이었다.
