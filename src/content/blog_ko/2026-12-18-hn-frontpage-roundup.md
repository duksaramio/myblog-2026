---
title: "해커 뉴스 프런트 페이지 라운드업 — 2026년 12월 18일"
pubDate: 2026-12-18
description: "애나의 아카이브를 지키려는 사람들이 뭉치고, 파쇄된 엡스타인 문서를 90% 복원하고, 유럽에 무료 포스트-퀀텀 CA가 들어서고, 독일은 IP 로그 3개월 보관을 의무화하고, 앤트로픽은 유지하지 않겠다고 선언한 언어를 검증해 내놓는다."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "ko"
---

PST 13시 기준 랭킹 500개 중 200점을 넘긴 ID는 116개, 어제의 162개에서 줄었다 — 랭킹 목록은 500개에서 잘리고 하루치 새 제출이 꼬리를 밀어내니, 점수가 떨어진 게 아니라 창이 좁아진 것이다. 33개는 아카이브에 새로 들어왔고 나머지 83개는 이어져 온 글이다. 그중 21개는 20점 이상 움직였다. 오늘의 무게중심은 애나의 아카이브 후속전이다. 책임을 아무도 인정하지 않은 차단 조치가 "누가 책을 복제할 수 있고, 그 비용은 누가 내는가"라는 논쟁으로 번졌다.

## 애나의 아카이브 만세 — 1,032 points

**1,032 points** · 279 comments · [murugappan.com](https://murugappan.com/long-live-annas-archive/) · [HN discussion](https://news.ycombinator.com/item?id=50951237)

어제 차단 조치에 대한 반박 글이고, 기술적인 논쟁이 아니다. 한 작가가 "나는 열받았다"고 말하고, 이 차단을 둘러싼 프레이밍이 바로 문제라고 설명한다. 이 글을 먹여 살리는 비교는 이렇다. 애나의 아카이브는 책임을 아무도 주장하지 않는 저작권 단속 때문에 서버를 잃었는데, 앤트로픽의 프로젝트 파나마는 희귀도서 수백만 권을 사들여 스캔하고는, 물리적인 책이 다시 아카이브로 돌아갈 수 없도록 책등을 베어버렸다 — 작가는 이를 자기가 말하는 "앤트로픽의 2조 달러 IPO"와 엮는다. 엄밀히 말하면 검증 불가능한 주장이지만, 스레드가 계속 돌아온 지점은 그것이다. 자기 소설을 공짜로 읽어주길 바라는 사람들과, 그걸 학습 데이터로 긁어간 사람들은 다르다.

스레드에서 실용적인 쪽은 더 쓸모 있다. WeLib는 살아 있고 어느 댓글러는 전체 컬렉션을 그대로 갖고 있다고 한다. 섀도 라이브러리 업타임 모니터([open-slum.org](https://open-slum.org/))가 아직 살아 있는 것이 무엇인지 추적하고, 토렌트 스웜 정리 페이지([544 points](https://project-elyx.github.io/ATor/), 아래에)가 실질적인 복구 수단이다. 한 댓글러는 뻔한 구멍을 짚는다 — 토렌트는 있는데 어떤 토렌트에 어떤 책이 들었는지 아는 게 지금은 어렵고, 정리 페이지가 바로 그걸 고치려고 만들어진 것이라고. 그리고 라벨링은 쓸모없는 걸 넘어 해롭다. "dead"는 시더가 없다는 뜻인데, 99% 완성된 토렌트가 0%짜리와 똑같이 표시된다.

바로 옆에는 정면 반박 글이 올라와 있다([애나의 아카이브 차단 뒤의 아이러니](https://carette.xyz/posts/money_vs_justice/), 281 points). 아이러니가 아니라 위선이다. 2011년 MIT 네트워크로 JSTOR 논문 480만 건을 빼낸 혐의로 기소돼 징역 35년을 앞뒀던 에런 샤워츠는 재판도 받기 전인 2013년에 죽었다. 메타는 자사 엔지니어들 말로 "꽤 수상한 사이트"인 애나의 아카이브에서만 81TB를 토렌트로 받았고, 앤트로픽은 15억 달러를 내고 합의한 뒤 1조 5천억 달러 가치로 평가받았다. 이 글은 섀도 라이브러리를 향한 도덕적 비판 자체는 논쟁의 여지가 있다고 인정한 다음, 그 비판이 재무제표를 가진 쪽에는 전혀 적용되지 않는다고 짚는다. 법률 논변이 아니라 단속이 실제로 어떻게 굴러가는지에 대한 서술이고, 스레드에는 그걸 넘어설 방법이 없었다.

## 파쇄된 엡스타인 문서 되살리기 — 912 points

**912 points** · 349 comments · [thijs.net](https://thijs.net/posts/epstein-files-unshredded) · [HN discussion](https://news.ycombinator.com/item?id=50930817)

2019년 8월 12일, FBI는 리틀 세인트제임스에서 파쇄지 한 봉지를 찾았다. 2021년 2월 연구실은 뉴욕 사무소의 재구성 요청을 받고, 촬영된 파쇄지 109쪽에 Matchmaker라는 프로그램을 돌렸다. 보고서는 조각 2,735개, 그룹 286개를 주장한다. 법무부가 사진을 공개했고, Thijs는 GPT-6.3 Astra에 PDF를 넘기며 모든 파쇄지를 분리하고 앞면과 뒷면을 짝지으라고 시켰다. Astra는 잘라낸 조각 17,637개를 뽑아냈고, 재구성은 추정 9,772개 중 8,768개를 제자리에 놓았다 — 89.7%, FBI가 스스로 추정한 Matchmaker 점수 22.11%와 맞선다.

이걸 믿을 만하게 만드는 건 방법론의 디테일이다. 모델은 작업을 서브에이전트로 쪼개고, 자기 매칭을 공개된 FBI 재구성과 대조했다. 어느 직원 명부에서는 두 조각이 모두 "Carpenter"로 읽혔고 22행 떨어져 배치돼 있었다. 뒷면을 보니 줄이 어긋났고, 둘을 맞바꾸자 앞뒤가 436픽셀에서 약 3픽셀 오차로 맞아떨어졌다. 사람이 규모상 감당하지 못하고 LLM 한 번의 패스로는 스스로 알아채지 못하는 종류의 오류 검증 — 눈먼 추론이 아니라, 알려진 부분 정답을 상대로 한 멀티 에이전트 교차 검증이다.

사이트는 [JMail에 있다](https://jmail.world/jshred). 파쇄지 대부분은 법무부가 검열하지 않은 채로 나왔고, 프로젝트는 피해자 기밀을 위해 FBI의 검열 절차를 따라 이메일과 전화번호를 지웠다. 스레드에서 가장 좋은 회의론은 방법론이 아니라 앞으로의 마스킹에 대한 것이다. 한 댓글러는 텍스트 흐림 처리는 원래부터 나쁜 마스킹이었고 이제는 누구나 되돌릴 수 있으니 불투명한 박스를 쓰라고 말한다. 몇몇은 어떤 패널 캡션이 이미지 내용에 대해 부주의해 보인다고 짚는다. 프로젝트 스스로도 "Carpenter" 조각의 아래쪽 배치는 아직 잠정적이라고 밝힌다. 연구 산출물로 읽어야 하고, 결론으로 읽으면 안 된다.

## 당신 도시의 해커 뉴스 커뮤니티 — 792 points

**792 points** · 264 comments · [meet.hn](https://meet.hn) · [HN discussion](https://news.ycombinator.com/item?id=50947153)

참여하기로 한 HN 사용자들의 지도다. HN 프로필의 "about" 칸에 토큰을 붙여넣으면 인증된다. 2024년 9월 Show HN으로 나왔고(댓글 372개) 오늘 다시 떠올랐는데, 만든 사람이 마침 재작성 중이었다 — 그의 최상위 댓글은 버그를 사과하고 제보를 부탁한다. 정직한 부분은 방식이다. 계정도, 스크래핑도 없고, HN 아이디를 소유했다는 걸 프로필을 매개로 증명한 뒤 밝힌 관심사와 함께 지도에 올라간다.

스레드는 "인터넷 낯선 사람 만나기"가 늘 갈리는 그 선에서 갈린다. 한 댓글러는 한 시간 만에 고등학교·대학교 시절 인연 여러 명을 되찾았다고 한다. 다른 이는 HN으로 겨우 엮인 사람들과의 일회성 술자리에는 다음이 없다고 말한다 — 사이트에 정기 모임과 무슨 할 거리가 있어야 한다는 것, 예컨대 지난 모임 이후의 인기 글을 두고 싸우는 일 같은. 그건 진짜 비판이다. 디렉터리는 모임이 아니다. 누군가 NYC 페이지를 말 없이 올렸고, 만든 사람 본인의 두 번째 제출([Ask HN: HN에 자체 /meet 페이지가 있어야 할까?](https://news.ycombinator.com/item?id=50950472), 277 points)은 이게 HN 안의 일이어야 하는지 묻는다. 스레드에서 dang의 답은 이랬다. 몇 년째 하고 싶었고, "새 API 나오면 다시 물어보라". 공식 버전을 막고 있는 건 관심이 아니라 API 재작성이다.

프라이버시 반대는 그럴 만하다. 댓글 이력이 곧 정체성인 사이트이고, 거기에 도시 이름 하나만 붙어도 그 이력이 익명을 걷어내는 키트가 된다. 스레드가 제안한 해법 — 참여 의사가 있는 동네 사람에게만 보이는 지역 포럼 — 은 문제를 풀지 못하지만, 적어도 무엇을 맞바꾸는지는 말해준다.

## 이제 다 망가졌다 — 784 points

**784 points** · 457 comments · [enshittification.peng.ly](https://enshittification.peng.ly/) · [HN discussion](https://news.ycombinator.com/item?id=50950460)

2005년 이후 158개 서비스에서 벌어진 479건의 엔시티피케이션을 색인한 망신 리스트다. 카운터도 붙어 있다: 마지막 가격 인상 이후 14일, 마지막 신규 광고 이후 51일, 기능 하나가 사라진 뒤 78일, 그리고 5년 만의 최장 기록인 32일 — "WhatsApp이 망쳐놓기 전까지". 카테고리는 사라진 기능, 페이월, 가격 인상, 그리고 요청도 안 한 물건에 밀어 넣는 AI다. 항목마다 원문 문서로 링크가 걸려 있다. 현재 선두는 Goodreads의 RSS 피드 폐지, Reddit의 RSS 폐지와 공개 API 종료 예고, Sony가 산 영화를 PlayStation 라이브러리에서 빼간 일이다.

댓글들은 회계를 따진다. 한쪽은 물가 수준의 가격 인상은 세면 안 된다고 한다 — YouTube TV가 $82.99에서 $89.99로 오른 건 인출이 아니라 평범한 조정이다. 또 다른 이는 똑같은 $89.99 항목이 "난 어느 회사 물건을 안 사게 됐나" 리스트에도 올라갈 거라고, 그리고 어떤 서비스는(학령기 자녀, 직장 요구사항) 그만둘 선택지가 아예 없다고 지적한다. 세 번째 사람의 반박이 유일하게 살아남는 일반론이다: 떼어간 기능마다 전에 없던 뭔가가 출시됐다는 것 — 사실이고, 어느 특정 항목도 변호하지 못한다. 그게 바로 이 리스트의 용도다. 심각도 라벨 — Brutal, Shitty, Annoying — 은 편집자의 판단이고, 가격 이력 없이 붙은 가격 인상은 직접 확인해야 하는 주장이다.

## NoModem – 5달러 ESP32-S3로 LTE: 모뎀 칩도, SIM 카드도 없다 — 622 points

**622 points** · 164 comments · [github.com](https://github.com/jonathanmuller/NoModem) · [HN discussion](https://news.ycombinator.com/item?id=50947421)

S3의 Wi-Fi 라디오를 SDR로 쓴다(esp-sdr 위에 얹었다). 날 I/Q 샘플을 읽고 직접 송신한다. LTE 신호 처리와 프로토콜 스택은 srsRAN의 일부를 가져와 칩에서 돌도록 포팅했고, SIM은 SoftSIM 프로파일 파일을 onomondo-uicc로 돌린 것이다. 결과는 평범한 ESP-IDF 네트워크 인터페이스다. 보드가 실제 망에 등록되고 UDP·TCP 소켓이 생긴다. 10 MHz 대역폭에서 동작하고 20 MHz는 실험적이다. 수신 전용 셀 스캐너는 브라우저에서 원클릭 플래시, 10 MHz 채널 사운딩, 자체 테스트에서 셀 30개 디코드.

주의사항은 크고 README에 적혀 있다: 접속하면 허가된 주파수로 송신하므로 랩 전용이다. 댓글러가 집어드는 건 주파수 상한이다 — S3 라디오는 850/900 MHz 대역에 닿지 못하고, CPU도 겨우 빠르다. 반론은 저가 단말들이 수년 전부터 신호 처리를 펌웨어로 해왔다는 것이니, 놀라운 건 이 트릭이 5달러 부품에 얼마나 잘 포팅됐는가다. 댓글은 더 재미있는 용도도 꺼낸다: 수신 전용 스캐너면 값싼 수동식 기지국 매퍼가 되고, 한 댓글러는 GPS 모듈과 Wi-Fi/블루투스 측량을 붙여 대략적인 위치 데이터베이스를 만들고 싶어한다.

댓글의 보안 프레이밍이 훔쳐갈 만한 부분이다: 5달러 보드와 30달러 SoftSIM이 조용히 기지국에 붙을 수 있다면, 패러데이 백 없이는 "에어갭"이라는 말이 아무 의미가 없다. 법적 프레이밍은 반대다 — FCC가 좋아하지 않을 테고, 진짜 4G 시험실은 RU 하나에 2,000달러부터 시작한다고 한 댓글러는 말한다. 둘 다 맞다: 이건 공격 표면을 싸게 만드는 연구 도구이고, 프로덕션 망은 이걸 보면 안 된다.

## 1Password 자동완성이 이름·이메일·카드번호 일부를 유출했다 — 564 points

**564 points** · 275 comments · [terra.security](https://www.terra.security/blog/1leak-1password-autofill-leak) · [HN discussion](https://news.ycombinator.com/item?id=50939439)

확장 프로그램은 자동완성 드롭다운을 닫힌 섀도 루트에 그려서 페이지가 읽을 수 없다 — 그런데 페이지는 높이를 잴 수 있다. Terra의 페이지는 글자 하나를 추측해서 자기 숨은 필드에 입력하고, 메뉴가 아직 거기 있는지 본다: 거기 있으면 금고 안의 뭔가가 그 추측으로 시작한다는 뜻이니, 글자를 하나 더 붙여 반복한다. 한 프레임에 추측 하나. Terra의 금고에서 15초면 저장된 카드 3장의 앞뒤 4자리가 나왔고, 30초면 이메일 주소 전체가 나왔다. 이름도 같은 방식이었다. 이 숨기는 기법은 Marek Tóth의 DOM 기반 확장 클릭재킹 연구(DEF CON 33)에서 빌려왔다.

카드 숫자는 8.12.48.25에서, 이름은 8.12.50.20에서 고쳤다. 이메일 주소는 기본 설정에서 여전히 샌다. 사용자 쪽 수정은 "자동완성 제안에 이메일과 사용자 이름 표시"를 끄는 것. 1Password의 권고문은 자동완성 요소와 상호작용하지 않고는 어떤 페이지도 데이터에 접근할 수 없다고 하는데 — Terra의 페이지는 상호작용 없이 해냈다. 벤더가 실제로 존재하는 위협 모델이 아니라 자기가 가정한 위협 모델을 시험한다는 꽤 선명한 사례다.

스레드의 반응은 대개 "그래서 나는 KeePassXC를 쓴다", "그래서 나는 브라우저 확장을 안 쓴다"이고, 첫 번째는 불완전하지만 합리적인 독해다. 자동완성을 만져본 댓글러는 이걸 1Password의 버그가 아니라 브라우저 보안 모델의 실패라고 부른다: 확장의 UI는 페이지 렌더링 안에 살고, 높이는 플랫폼이 넘겨준 사이드 채널이다. 데모는 Chromium에서만 돈다 — 글은 Firefox의 동작을 규명하지 않았고, 댓글들은 그걸 알아챈다.

## 구글 검색, 이제 결과 30개 넘으면 로그인을 요구한다 — 554 points

**554 points** · 311 comments · [seroundtable.com](https://www.seroundtable.com/google-search-login-30-results-42783.html) · [HN discussion](https://news.ycombinator.com/item?id=50928360)

12월 16일부터 로그아웃 상태의 구글 검색은 1~3쪽까지 보여주고 4쪽에서 "본인임을 확인하고 더 많은 결과를 보려면 로그인" 벽을 세운다 — 30개, 그다음은 없다. 이걸 퍼뜨리는 건 SEO 도구들이다. 자기들이 망가지니까: Accuranker는 로그아웃 상태 fetch가 상위 30개만 보고 그 뒤는 못 본다고 하니, 31~100위는 마지막 전체 크롤에서 복사한 값이 날마다 낡아가고 있다. DataforSEO는 3쪽 이후에 의존하는 통합을 쓰는 고객에게 처리 방식을 검토하라고 권고한다.

사람 입장에서는 거의 아무 일도 아니다 — 한 댓글러는 평생 2쪽을 넘겨본 게 손에 꼽는다고 한다. 신경 쓸 사람은 랭크 트래커들이고, 더 흥미롭게는 웹을 찾아 헤매는 에이전트를 만드는 사람들이다. 검색 결과 9쪽을 읽는 방법이 로그인 하나뿐이어서는 안 되고, "인간 확인" 수단으로는 변명이 안 된다. 친절한 라벨을 붙인 데이터 수집 벽일 뿐이다. 스레드의 부차적 불만은 구글 검색이 어차피 눈에 띄게 망가지고 있다는 것이다: 페이지 URL은 리다이렉트 링크로 바뀌었고, 뻔한 위키백과 문서 위에 형편없는 Facebook 결과가 올라오고, 쿼리 연산자는 작동을 멈췄다.

## Magnolia, 유럽에서 운영하는 무료 포스트 양자 CA — 518 points

**518 points** · 75 comments · [blog.magnolia-ca.eu](https://blog.magnolia-ca.eu/hello/) · [HN discussion](https://news.ycombinator.com/item?id=50942178)

Geomys — Filippo Valsorda의 오픈소스 유지보수 조직으로 Go 암호 패키지, age, mkcert, x/crypto/ssh를 운영한다 — 가 공개 포스트 양자 인증 기관을 만든다. 유럽에서 운영하고, ACME로 무료 영구 Merkle Tree Certificate를 발급하며, 별도 가입이 없다. MTC를 쓰는 이유: CT를 붙인 ML-DSA-44 체인이 약 13.3kB인데, 비슷한 MTC는 2,300바이트까지 작아진다. 주요 브라우저 전부가 MTC가 Web PKI의 이전 경로라고 신호를 보냈고, CA 없는 브라우저 투표는 비행기 없는 계획이니, 이들이 CA가 되겠다는 것이다.

정직한 대목은 날짜를 안 잡는다는 것이다: "정식 출시 날짜는 아무도 안 믿을 테니 약속하지 않겠다". ACME와 TLS 구현자를 위한 실험 서비스가 있고, 인증서는 이미 Chrome Canary의 루트 저장소 테스트로 써볼 수 있다. 인증서는 영구 무료다. 자금 문제는 글에서 다뤄지지 않았고 한 댓글러가 직접 묻는다 — Let's Encrypt의 자원을 잡아먹는 건 아닌지, 생태계의 집중을 정확히 최악의 시점에 쪼개는 건 아닌지. 말해주지 않은 의존성이 또 하나 있다: MTC는 클라이언트, 서버, CA, 루트 저장소 지원이 필요한데, 기존 CA 도입은 어느 것도 모델이 요구하는 속도만큼 빠르지 않았다.

댓글은 유용할 만큼 기술적이다: 한쪽은 ACME 발급이 다음 tree head가 게시될 때까지 폴링하는 것인지 묻는다 — 배치 로그의 운영 형태가 정확히 그렇다. 다른 쪽은 S/MIME도 할 건지 묻는다. 무료 ACME 발급 S/MIME 인증서는 거의 없다시피 하니까. 글은 TLS만 다루고 그 질문은 답을 얻지 못했다.

## Gmail "Send as" 서드파티 계정 지원 유지 — 484 points

**484 points** · 190 comments · [support.google.com](https://support.google.com/mail/answer/17101213?hl=en) · [HN discussion](https://news.ycombinator.com/item?id=50931799)

구글은 고객 피드백을 받고 기능을 되돌렸다. 비-Gmail 주소용 "Send as"는 개인 계정과 Workspace 계정 모두 유지되고, 기존 설정은 손댈 게 없다. 다만 사라지는 건 남아 있다. Gmailify와 웹에서 POP로 서드파티 계정 메일을 가져오는 기능은 둘 다 2027년 1월 종료다. 모바일 클라이언트는 IMAP/POP 계정 지원을 유지하고(Gmailify의 스팸 필터링과 받은편지함 정리 기능은 빠진다), Gmail을 다른 메일 앱에 동기화하는 건 그대로다.

스레드는 이미 엎질러진 물이라는 분위기다. 여러 사람이 이미 이전했다(iCloud, Stalwart, smtp2go)고 담담하게 말한다 — 어떤 사람들에겐 이 기능이 Gmail 계정을 가진 이유 자체였으니까. 알아둘 기술적 포인트는 Send-as와 SPF/DKIM이 서로 다른 문제라는 점이다. 자기 도메인에서 Gmail을 통해 보내는데 DNS가 정렬돼 있지 않으면 기능은 작동하는데 메일은 여전히 스푸핑처럼 보이고, 이 온갖 혼란이 거기서 시작됐다.

## Keycloak 인증 우회 / 계정 탈취 — 461 points

**461 points** · 145 comments · [nvd.nist.gov](https://nvd.nist.gov/vuln/detail/cve-2026-127227) · [HN discussion](https://news.ycombinator.com/item?id=50942394)

Red Hat이 CNA로 등록한 CVE-2026-127227, CVSS 9.6. 아이덴티티 브로커링 로그인이 끝나면 Keycloak은 인증 세션에 플로우가 완료됐다고만 기록하고, 어떤 사용자가 완료했는지는 남기지 않는다. 유효한 브로커 계정 하나만 있으면 공격자가 세션의 활성 사용자를 임의의 로컬 계정 — 렐름 관리자까지 — 으로 바꿔 비밀번호도 MFA도 없이 로그인할 수 있다. 26.4.19와 26.6.10에서 수정됐다(Red Hat 빌드, 해당 스트림별 RHSA-2026:115616 등). Red Hat의 완화책 필드에는 기준을 만족하는 완화책이 없다고 명시돼 있으니 답은 업그레이드뿐이다.

선행 조건이 트리아지에 중요하다. identity brokering 기능이 켜져 있어야 하고, 그걸 통해 로그인할 수 있는 계정이 하나 있어야 한다 — 셀프서비스 가입 경로로 브로커 IdP에 닿을 수 있는 외부 공격자는 그런 경로가 없는 공격자보다 훨씬 나쁜 상황이다. Keycloak을 브로커 IdP에 노출한 셀프호스팅 배포가 워낙 많으니 주말에 패치할 플릿이 대단히 많다는 뜻이고, 이 점수는 계산 착오가 아니다.

## Gemini Helium — 453 points

**453 points** · 391 comments · [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) · [HN discussion](https://news.ycombinator.com/item?id=50953587)

새 중급 Gemini. 기본 thinking에서 Hydrogen의 최상위 지능과 맞먹으면서 출력 토큰은 40% 넘게 줄었고, medium thinking에서 추정 비용이 20–30% 낮고 xhigh에서 코딩 턴은 최대 2배 빠르다고 주장한다. 입력 100만 토큰당 $1.50, 출력 $7.50, 컨텍스트 창 1M, 오늘부터 API, AI Studio, Antigravity, Gemini 앱, Google AI Pro/Ultra의 AI Mode에서 라이브다. 벤더 수치: Zapier가 새로 개편한 AutomationBench에서 52.0%, Artificial Analysis의 v5.1 인덱스 xhigh에서 55(더 큰 프런티어 모델들만 위), 내부 라이브 코딩 테스트에서 개발자 중단·롤백 40% 감소.

서브텍스트는 이번 분기 구글 런칭 때마다 똑같다. 싸고 빠른 "충분히 좋은" 모델이 상품이고, 리더보드 왕관은 토큰 가격보다 값어치가 없다. 스레드의 진짜 기여는 이제 실질적인 불만이 된 이름 짓기 비판이다 — 최근 라운드업 세 번에서 Gemini 런칭 스토리가 여섯 개(Titanium, Agent, Decision 2, Live 1, Duplex 1, Transcribe 1)인데, 구매자는 이름만 보고 서열을 매길 수 없고, 댓글들은 출시 주기를 2010년대 중반 JavaScript 프레임워크 소동과 비교한다. 반론 둘: 한 벤치마크 운영자는 Minecraft 기반 장기 에이전트 테스트에서 Helium이 가장 성능 좋은 구글 모델이었다고 하고, 다른 댓글러는 10분의 1 가격인 DeepSeek Flash 4.1을 보며 중급 모델의 니치가 아예 없을지도 모른다고 말한다.

## Burnham의 10년 계획에 영국 상원 폐지 — 448 points

**448 points** · 522 comments · [bbc.co.uk](https://www.bbc.co.uk/news/live/c6n4e8gd77yrt) · [HN discussion](https://news.ycombinator.com/item?id=50934614)

총리의 10년 계획에는 상원을 "indirectly elected senate of nations and regions"로 대체하는 내용이 들어 있다. Burnham은 BBC에 더 "representative"하게 만들고 싶다고 했고, 왕실은 상원의 "existing strengths"가 어떻게 "safeguarded"될지 공개적으로 보증을 요구했는데, BBC 왕실 담당 기자가 기사로 쓸 만큼 이례적인 일이었다. 야당 반응: 보수당 부대표는 위험한 주의 분산, 자민당은 설익은 계획, Big Issue의 Lord Bird는 현 상원이 부패했다고 말하고, Baroness Grey-Thompson은 정부 견제 장치라며 옹호한다.

흥미로운 건 타이밍이다. 세습·임명 의원이 섞인 의회는 한 세기째 민망한 존재였는데, 이 계획은 "이 나라가 본 적 없는 최대 권력 재배분"과 함께 헌법 싸움을 시작한다 — 한 임기를 통째로 태워먹는 종류의 일이다. HN 스레드는 본질은 거의 안 건드렸다. 522개 댓글이 "그냥 없애라", "어차피 안 될 것"인데, 입법 변경 프로그램으로서 상원의 성공 확률을 보는 시각으로는 합리적이다. 상원은 차단하지 않고 지연시키며, 두 회기가 지나면 Parliament Acts가 적용된다.

## 독일, ISP의 IP 주소 보관 승인 — 426 points

**426 points** · 337 comments · [bundestag.de](https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328) · [HN discussion](https://news.ycombinator.com/item?id=50950000)

Bundestag가 오늘 12월 18일 CDU/CSU와 SPD 표로 AfD, 녹색당, 좌파당을 누르고 통과시켰다. ISP는 고객에게 할당한 IP 주소 — 따라서 가입자 이름까지 — 를 3개월간 보관해야 하고, 경찰과 검찰이 그걸 본다. 초안(21/6581)은 6월 1차 독회, 위원회·청문회를 거쳐 오늘 최종 독회까지 왔다. 페이지는 독일 의회 기록이라 요약은 차분한데 토론은 아니다. 이건 EU 수준에서 두 번이나 무효화된 그 수단이다(2014년 데이터 보존 지령 무효 판결 이후).

스레드가 유용한 부분인데, 법을 판례에 비춰 읽기 때문이다. 한 댓글러는 CJEU가 표적 없는 대량 보존은 중대 범죄에도 정당화되지 않는다고 한 말을 인용하며 무효 소송감이라고 하고, 다른 이는 같은 패키지가 수집의 법적 전제가 아직 충족되지 않은 사건에까지 연방 경찰의 트래픽 데이터 확보 명령을 확장한다고 지적한다. "3개월간 보관되는 일반적 혐의" 모델이고, 법원에서 계속 지는 이유는 필요성을 아무도 입증하지 못하기 때문이다. 스레드의 체념도 증거다. 2009년엔 같은 법안에 대규모 시위가 있었는데 2026년엔 보도가 거의 없었고, 한 댓글러가 약간의 원망을 담아 그 점을 짚는다.

## Anthropic의 Rattle 언어 — 422 points

**422 points** · 304 comments · [github.com](https://github.com/anthropics/rattle) · [HN discussion](https://news.ycombinator.com/item?id=50953345)

Anthropic이 내놓은 Rust 비슷한 dependent type 언어. README에 적힌 목표는 함수 계약에서 x86 실행 파일의 바이트까지 이어지는 종단간 검증, 빠른 컴파일(Rust보다 디버그 빌드 10배 빠른 게 목표), LLVM O3와 견줄 만하다고 주장하는 검증된 셀프호스팅 O3 백엔드를 통한 빠른 바이너리다. 계약용 dependent type theory 겸 증명 보조기인 AnTT, Lean과 AnTT로 작성된 형식적 x86/Linux 프로세스 모델도 포함한다. 컴파일러는 AnTT로 부트스트랩되고, 프런트엔드의 MIR 컴파일은 신뢰한다. 함께 명시된 것: 연구 프리뷰, 유지보수 안 함, 기여 받지 않음, 보안 감사 없음, 배포나 신뢰할 수 없는 코드에 쓰지 말 것.

스레드의 기술적 반박은 구체적이라 남길 만하다. 정제 정리가 공정성에 대해 어떤 가정을 하는지, 저장소의 "not supported" 목록이 전제 목록이 아니라 일회성 예시 더미라 적용 가능성을 평가하기 어렵다는 점, 10배 빌드 목표가 실제 프로그램의 증명 검사에서도 버티는지. 저자 중 한 명인 Ben Driscoll은 아이디어 공유와 채용을 위해 일찍 공개한다고 말한다. 한 댓글러는 그럼에도 왜 중요한지 명백한 논거를 댄다. 에이전트가 증명을 쓴다면 형식 검증은 파이프라인에서 가장 미완인 부분에서 유일하게 기계적으로 대량 생성 가능한 부분으로 바뀌고, 최종 프로그램의 모양은 정리보다 훨씬 덜 중요해진다.

## Lies, Damned Lies, and AI Benchmarks — 415 points

**415 points** · 162 comments · [hamel.dev](https://hamel.dev/blog/posts/benchmarks/) · [HN discussion](https://news.ycombinator.com/item?id=50948647)

Hamel Husain이 모델 선택을 좌우하는 벤치마크들의 구체적이고 재현 가능한 결함을 짚는다. Epoch AI의 감사 페이지는 검토한 공개 벤치마크 19개 중 12개를 결함 있다고 평가한다. Eugene Yan의 평가 ~20개에 대한 체계적 연구는 불가능한 과제, 채점기 오류, 검증 작업에 대한 페널티를 찾았고, Terminal-Bench 4에 명시되지 않은 요구사항을 보충하자 같은 모델이 63%에서 89%로 올랐다. LiveMCPBench를 같은 에이전트와 심사자로 23번 돌리자 점수가 58%에서 77%까지 흔들렸다. DeepSWE 개요는 프롬프트가 "short, and free of large interface-definition blocks"라고 하는데, 사이트의 첫 트레이스는 코드 명세 122개가 붙은 4,561자 프롬프트다. RTEB는 Borda 카운팅으로 299개 구성을 순위 매기는데, 모델 32개만 돌린 과제 하나를 빼면 Qwen3-Embedding-8B가 1위에서 15위로 떨어진다.

새로운 건 없다는 게 우울한 부분이다. 채점기 버그, 정답 오류, 소프트웨어 엔지니어링이 아니라 프롬프트 읽기를 측정하는 코드 과제는 몇 년째 문서화돼 왔고, 리더보드 스크린샷은 차트에 숫자가 있다는 이유로 펀딩 덱에 계속 쓰인다. 글의 실천 조언 — 자기 실패에서 자기 평가를 만들고, 공개 벤치마크는 순위가 아니라 능력의 증거로 취급하라 — 이 맞는 결론이다. 한 댓글러는 형식적 버전을 덧붙인다. 리더보드가 개별 실행 데이터를 공개하면 신호대잡음비를 직접 계산할 수 있고, 벤치마크 간 SNR 격차가 가장 값싼 품질 신호다.

## 풀 듀플렉스 영상이 붙은 GPT‑Live‑1.2 — 324 points

**324 points** · 148 comments · [openai.com](https://openai.com/index/introducing-gpt-live-1-2/) · [HN discussion](https://news.ycombinator.com/item?id=50953208)

GPT-Live-1의 풀 듀플렉스 오디오를 잇는 후속작은 이제 말하면서 본다. 음성 대화 중에 ChatGPT는 카메라나 공유된 휴대폰 화면에서 들어오는 음성과 영상 프레임을 계속 처리하고, 언제 말할지 스스로 정하며, 추론은 프런티어 모델에 넘긴다. 이번 릴리스는 API 음성 6종(터키어, 중국어, 스페인어, 한국어, 이집트 아랍어, 인도 영어)을 추가해 총 40종이 됐고, 시끄러운 방에서의 화자 분리와 더 일관된 억양을 내세운다. 평가는 영상 벤치마크 5개 중 4개에서 우위 또는 동률, 음성 벤치마크 5개 중 4개에서 우위 — 전부 자체 보고이고, 공개하지 않은 항목은 대시로 남겼다.

봐야 할 건 벤치마크 표가 아니라 지연 예산이다. 풀 듀플렉스란 모델이 늘 듣고 판단하고 때때로 다른 모델에 일을 넘긴다는 뜻이고, 그 위임 경로는 '항상 켜져 있는' 비서가 값싸지는 유일한 지점이다. 실시간 모델이 말 끊김과 방해를 처리하고 프런티어 모델이 사고를 맡는다면, 이 제품은 분류 계층이다. 흥미로운 질문은 넘기기 전에 무엇을 조용히 버리는가다. 스레드의 분위기는 시큰둥함에 질문 하나다. 영상 스트림을 얼마나, 얼마나 오래 보관하는가 — 페이지에는 그 말이 없다.

## Pangram 현상금, 주인 나오다 — 309 points

**309 points** · 244 comments · [pangram.com](https://www.pangram.com/blog/false-positive-bounty-update-2026) · [HN discussion](https://news.ycombinator.com/item?id=50944080)

Pangram은 2021년 이전에 발표된 750단어 이상의 사람이 쓴 글 가운데 자사 AI 탐지기가 AI 확률 75% 이상으로 판정한 첫 사례에 2,500달러를 걸었다. 그 상금은 청구됐다. 우승자의 첫 접근은 규모가 진짜 컸다. ModernBERT 모델을 포함한 소형 분류기 3개, 서브에이전트 43개, 온라인 소설 2억 1,400만 단어와 Common Crawl 페이지 3,460만 개를 걸러 9,793개 텍스트로 추리고 450만 단어를 로컬에서 채점했지만 — 통과한 오탐은 0건, 가장 근접한 게 52%였다. 정답은 전혀 다른 직관에서 나왔다. 2000년대 초 최면 에로 오디오의 AI 받아쓰기가 AI로 판정됐고, 그게 2020년 Google Drive 폴더의 대본 1,000편 이상으로 이어져 후보 3개, 그리고 1건의 적중으로 끝났다.

이 발견은 탐지기가 아니라 장르에 관한 것이다. 한 하위문화의, 성기고 반복적인 2인칭 지시문 — LLM이 학습한 텍스트이자 LLM이 가장 쉽게 쓰는 텍스트 — 이 사람과 기계의 분포가 겹치는 지점이다. 스레드의 가장 날카로운 반박은 두 가지다. 이 테스트는 사람의 글쓰기가 고정된 표적이라고 가정하는데, 작가들은 이제 Claude 출력에 절어 그쪽으로 흘러가고 있다는 것. 그리고 Pangram은 이 실험에서 자사 탐지기보다 마케팅으로 더 많이 얻었다는 것 — 공개적이고 검증 가능하며 조작하기 어려운 도전이라는 점에서. 둘 다 사실일 수 있다. 글 자체가 인정하는 단 하나는 그 대규모 훑기가 아무것도 못 찾았다는 것이고, 그게 2021년 이전 산문에 대한 탐지기의 오탐률이 낮다는 가장 강한 증거다.

## 선전에서 해본 첫 하드웨어 프로젝트 — 301 points

**301 points** · 123 comments · [livingmechanisms.com](https://livingmechanisms.com/blog/piaf-in-shenzhen/) · [HN discussion](https://news.ycombinator.com/item?id=50946561)

CAD도 PCB도 해본 적 없는 개발자가 선전에서 15일을 잡고 완성된 소비자 제품을 만든다. 전자잉크 공기질 측정기, 직접 설계한 PCB, CNC 가공 알루미늄 케이스. 그는 Gemini 4 Neon과 Antigravity로 설계를 '바이브 코딩'한다 — 중국에서 계정을 걸고 싶지 않아 일부러 Claude를 쓰지 않았다 — Nano Banana 콘셉트 이미지에서 시작해, 영어를 못 하는 공급업체 담당자와의 저녁 식사까지 포함해 작동하는 시제품을 끝낸다.

댓글은 유용한 경제 논리를 보탠다. 조립은 JLCPCB와 LCSC, 출력은 JLC3DP를 쓰면 어디서든 책상에서 같은 걸 할 수 있다는 것. 부품 가공으로 먹고사는 댓글러는 1회성 단가가 비싸며 같은 돈이면 미국에서도 그 시제품을 만들 수 있다고 말하는데, 그게 맞는 프레임이다 — 승리는 가격이 아니라 2주 주기다. 또 다른 이는 개발 보드, 작고 구체적인 제품, 짧은 반복 루프 같은 프로젝트가 지금 AI의 최적 지대라고 말하며, FCC 적합성과 지루한 인증 절차는 여전히 사람이 필요하다는 단서를 단다. 아무도 반박하지 않은 디테일은, 15일 만에 맞춤 PCB가 들어간 가공 알루미늄 인클로저를 해냈다는 건 모델에 관한 이야기가 아니라 모델을 언제 멈춰야 하는지 아는 데 관한 이야기라는 것이다.

## Contabo가 털렸다. 얼마나 심각한가? 그들도 알고 싶어 한다 — 292 points

**292 points** · 72 comments · [chalmovsky.com](https://chalmovsky.com/posts/contabo) · [HN discussion](https://news.ycombinator.com/item?id=50951711)

한 고객이 침해 통지서를 정리한다. 11월 14일 무단 접근이 탐지됐고, 11월 17일 메일은 이를 "잠재적 보안 사고"라고 부르더니 바로 다음 문장에서 무단 접근이 탐지됐다고 말하며, 12월 17일 메일은 서버 두 대가 "위험 등급이 높은 그룹에 속한다"고, 그 서버들에 대한 접근을 "배제할 수 없다"고 알려온다. "데이터가 변경·복사·삭제된 증거는 없다"는 문구를 그는 '아무것도 모른다'로 번역하고, 6주 간격을 계산하는 것 — 그게 이 글의 핵심이다.

스레드는 한 가지를 바로잡는다. 한 댓글러가 타임스탬프가 붙은 11월 17일 메일을 인용했으니, 33일 동안 아무도 통보받지 못했다는 주장은 거짓이다. 통지는 사흘째에 나갔다. 남는 건 아무도 반박하지 않는 부분이다. 12월 메일은 위험이 여전히 높고 조사가 끝나지 않았다고 말하며, 회사 자체 타임라인은 6주 뒤에 자격 증명을 교체하라고 요청한다. 여러 댓글러는 Contabo의 KYC 경험을 보탠다 — 이메일로 신분증을 요구했고, 첨부 파일이 암호화되지 않았다는 이도 있다 — 그리고 또 다른 고객은 통지를 읽고 웹 UI와 VNC 임시 비밀번호에만 해당한다고 판단해 무시했다고 한다. 이게 지금 호스팅 침해의 평범한 모습이다. 사고 대응은 비밀번호나 바꾸라는 메일의 연속이고, 그게 중요한지는 알려주지 않는다.

## 아직 섹션에 없는 새 글들

- **[Show HN: 저는 여든 살이고, AI로 지혜 놀이터를 만들었습니다](https://wisdomtable.ai/)** · 501 points · 151 comments · [wisdomtable.ai](https://wisdomtable.ai/) — 재단사 출신으로 The Farm과 Book Publishing Company를 공동 창업하고 스즈키 로시 선사의 선(禪) 계보에서 60년을 보낸 사람이, 아이패드로 몇 달에 걸쳐 Claude와 이야기하며 사이트를 만들었다. 79명의 현자 중 최대 10명의 목소리를 골라 들으면 그들이 당신 질문에 함께 답하고, 서로 정중하게 이견을 낸다. GitHub Pages에 올린 HTML 한 장과 Cloudflare Worker 하나가 전부다. 댓글은 "UI만 예쁜 LLM 정신병"이라는 쪽과 "물어봤더니 마음이 움직였다"는 쪽으로 갈린다. 스레드의 최고 질문은 사이트를 로컬에서 돌릴 수 있느냐다. 추론 비용은 그가 직접 내고 있으니까.
- **[난시를 위한 코딩 폰트 진화시키기](https://healeycodes.com/evolving-a-coding-font-for-astigmatism)** · 281 points · 76 comments · [healeycodes.com](https://healeycodes.com/evolving-a-coding-font-for-astigmatism) — Astigmo, 글리프 538개, 볼드와 이탤릭. 작성자 자신의 수직 난시를 방향성 있는 번짐으로 모델링하고 그걸 견디는 글리프를 진화시켜 만들었으며, `il1I`와 `0Oo`처럼 헷갈리는 쌍에 집중했다. 개인용 폰트지만 흥미로운 건 방법론이다. 일반적인 "가독성" 기준이 아니라 사용자별 왜곡 모델이다.
- **[그림 못 그리는 사람을 위한 픽셀 아트](https://www.jonashietala.se/blog/2026/12/14/pixel_art_for_an_incompetent_artist/)** · 271 points · 136 comments · [jonashietala.se](https://www.jonashietala.se/blog/2026/12/14/pixel_art_for_an_incompetent_artist/) — 몇 년 전 그림을 포기한 개발자가 화성 타이쿤 시제품을 어쨌든 픽셀 아트로 바꾼다. 건물을 복셀 지오메트리로 생성한 뒤 그림자, 외곽선, 6단계로 반올림한 색을 거쳐 16비트처럼 읽히는 스프라이트로 처리하고, 그 위에 절차적 연기와 드론 조명, 먼지 폭풍을 얹는다. 파이프라인은 Claude Opus 5.5가 짰다고 작성자는 밝히며, 자기 힘으로는 절대 못 떠올렸을 것이라고 말한다. 결과물은 가까이서 보면 들쭉날쭉하지만 게임이 돌아가는 배율에서는 괜찮다.
- **[OpenAI Skydive를 대신하는 오픈소스 ~30 MB Go 구현](https://github.com/web-casa/divemakeup)** · 262 points · 115 comments · [github.com](https://github.com/web-casa/divemakeup) — Dive Makeup. Go 1.27.5로 `CGO=0`으로 작성한 시각적 데스크톱 튜터 겸 컴퓨터 사용 도우미, Apache-2.0, macOS 14+/Windows 10+/Linux Wayland와 X11, 기본 모드는 읽기 전용.
- **[USB 라이다](https://github.com/RemiFM/USB-LiDAR-VL53L9)** · 233 points · 54 comments · [github.com](https://github.com/RemiFM/USB-LiDAR-VL53L9) — ST의 VL53L9 직접 ToF 매트릭스 라이다에 6축 IMU를 더해 STM32C55xx에 올렸다. USB-C, KiCad 10, 브라우저 앱으로 포인트 클라우드와 깊이 맵을 보여주며, 초소형 UAV와 SLAM 작업을 겨냥한다.
- **[NES용 BX3D 엔진](https://www.bxfoundry.com/bx3d/)** · 221 points · 41 comments · [bxfoundry.com](https://www.bxfoundry.com/bx3d/) — Benj Edwards의 실험적 3D 장면 코덱. 3D 가속 없는 오리지널 하드웨어의 8비트 NES용이다. 데모 영상만 있고, ROM은 작업이 더 진행된 뒤에 공개하겠다.
- **[Go 1.28 릴리스 후보 공개](https://go.dev/doc/go1.28)** · 218 points · 93 comments · [go.dev](https://go.dev/doc/go1.28) — RC 릴리스 노트.
- **[TikTok, '중독성 설계'로 유럽서 기록적인 20억 달러 벌금](https://www.nytimes.com/2026/12/17/business/tiktok-europe-fine-addictive-design.html)** · 215 points · 193 comments · [nytimes.com](https://www.nytimes.com/2026/12/17/business/tiktok-europe-fine-addictive-design.html) — 집행위원회는 목요일 DSA에 따라 TikTok에 19억 1,000만 유로(20억 4,000만 달러) 벌금을 부과하고 무한 스크롤과 기본 자동 재생을 끄라고 명령했으며, 미성년자의 15%가 하루 네 시간 이상을 이 플랫폼에서 보낸다고 밝혔다. TikTok은 "강력히 반대"하며 항소하겠다고 했다. 원문은 유료 장벽 뒤에 있고, 숫자는 집행위원회 보도자료와 통신사 보도에서 가져왔다. (NYT 페이지는 열리지 않았다.)
- **[Ask HN: 크리스마스에 사이버 공격이 폭증할까 봐 불안한 사람 있나?](https://news.ycombinator.com/item?id=50933620)** · 215 points · 269 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=50933620) — 질문은 명절 기간 최소 인력과 AI로 규모가 커진 공격에 관한 건데, 답변들이 데이터가 있는 곳이다. Azure, Alibaba, Oracle, GCP, Hetzner에 걸친 IP 풀을 쓴 에이전트 주도 공격, 병적으로 찔러보는 에이전트를 여전히 잡아내는 fail2ban. 노르웨이 개인정보보호감독기관은 월 70건이던 신고가 11월에 700건(그중 약 500건이 사이버 공격)이 됐고, 스웨덴은 이번 달 하루 16건의 침입 신고를 받는다.
- **[LLM으로 훨씬 빠른 무손실 압축](https://blog.voyageai.com/2026/12/15/way-faster-lossless-compression-with-llms/)** · 203 points · 105 comments · [blog.voyageai.com](https://blog.voyageai.com/2026/12/15/way-faster-lossless-compression-with-llms/) — Voyage AI의 `ilogs`다. Qwen3-0.6B-Base를 28층에서 13층으로 가지치기하고 에이전트 로그로 미세 조정한 뒤 산술 부호기와 투기적 압축 해제를 붙였다. 최고 베이스라인 대비 26배 속도, paq8px -8보다 1.4배 나은 압축률을 주장하며, 정수 연산이라 압축 파일이 플랫폼 간 동일하다. 그 숫자는 400MB 모델을 빼고 잰 것이고, 사전 학습에 들어갔을 법한 위키피디아 편중 평가셋을 쓰며, H100이 필요하다. 댓글러들이 셋 다 잡아냈다.
- **[Bill C-22는 오타와 자체 위협 평가가 경고하는 데이터 표적을 만든다](https://www.michaelgeist.ca/2026/12/lawful-access-vs-cyber-security-how-bill-c-22-creates-the-data-target-the-governments-own-threat-assessment-warns-about/)** · 200 points · 1 comment · [michaelgeist.ca](https://www.michaelgeist.ca/2026/12/lawful-access-vs-cyber-security-how-bill-c-22-creates-the-data-target-the-governments-own-threat-assessment-warns-about/) — Michael Geist가 C-22에 반대하는 보안 논거를 정리한다. 강제 보존과 접근 권한이, 오타와 자체 위협 평가가 표적으로 지목하는 데이터 집적을 만든다는 것. 이 글의 스레드는 운영진이 앞선 C-22 논의에 합쳤다.

## 아직 페이지에 남은 것들

200개가 넘는 스토리 중 83개는 이미 아카이브에 있었다. 21개는 20포인트 이상 움직였고, 포인트가 떨어진 스토리는 하나도 없었다. 다시 올라온 스토리 전부는 아래에, 변화량 순으로 실었다:

| 글 | 이전 | 12월 18일 |
| --- | --- | --- |
| [인터넷 친구들](https://xkcd.com/3338/) | 1,067 (12-17) | 3,212 (+2,145) |
| [Mistral 5 Nano와 Flash](https://mistral.ai/news/mistral-5/) | 457 (12-17) | 1,634 (+1,177) |
| [Bill C-22 통과는 세대를 망치는 실수](https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake) | 1,014 (12-17) | 1,614 (+600) |
| [Electron이여 안녕: Rune의 네이티브 데스크톱과 웹](https://opencode.ai/changelog/v2.6.0) | 676 (12-17) | 1,010 (+334) |
| [Claude 추측](https://www.anthropic.com/conjectures) | 335 (12-17) | 662 (+327) |
| [xkcd “Internet Friends”에 대한 단상](https://www.standingpad.org/posts/2026/12/reflections-on-xkcd-s-internet-friends/) | 297 (12-17) | 562 (+265) |
| [내 휴대폰은 내 것](https://www.ownyourphone.org/) | 1,690 (12-17) | 1,941 (+251) |
| [Ask HN: Google이 우리 회사 결제 메일을 예고 없이 차단했다](https://news.ycombinator.com/item?id=50936177) | 528 (12-17) | 755 (+227) |
| [Anna's Archive의 끝](https://annas-archive.gl/) | 3,827 (12-16) | 3,967 (+140) |
| [난 네 Claude 출력은 원하지 않는다](https://news.ycombinator.com/item?id=50927814) | 1,776 (12-17) | 1,882 (+106) |
| [Tell HN: Opus5.5는 Huawei GPU나 로컬 모델을 물으면 세이프가드가 발동한다](https://news.ycombinator.com/item?id=50933107) | 642 (12-17) | 746 (+104) |
| [Google, Gemini 약관 위반 혐의로 우리 GCP 프로젝트 전체를 정지시켰다](https://canarics.com/blog/google-suspended-our-gcp-project) | 354 (12-17) | 451 (+97) |
| [Tell HN: 캐나다가 프라이버시를 파괴하는 Bill C-22를 통과시켰고, 기업들이 떠나고 있다](https://news.ycombinator.com/item?id=50927980) | 2,407 (12-17) | 2,484 (+77) |
| [Windscribe가 캐나다를 떠난다](https://windscribe.com/blog/windscribe-is-leaving-canada/) | 836 (12-17) | 888 (+52) |
| [CVE-2026-128988: PHP 셸 이스케이프, 레거시 문자셋 우회 – 명령 주입](https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp) | 200 (12-17) | 252 (+52) |
| [v4.20 이후 모든 커널에서 리눅스 권한 상승](https://seclists.org/oss-sec/2026/q4/1214) | 625 (12-17) | 665 (+40) |
| [히브리어 위키백과에서 팔레스타인인 지우기](https://www.tandfonline.com/doi/full/10.1080/14623528.2026.2774869) | 408 (12-17) | 448 (+40) |
| [Spotify, 남이 음악을 유통하며 아티스트에게 돈 안 준다는 사실에 경악](https://bloatberg.com/2026/12/17/spotify-shocked-to-learn-someone-else-distributing-music-without-paying-artists) | 241 (12-17) | 277 (+36) |
| [Alpöge와 Anthropic의 반과학적 행태를 규탄한다](https://proofsandprompts.com/2026/12/16/condemn-alpoge-and-anthropics-anti-scientific-behavior/) | 296 (12-17) | 327 (+31) |
| [FreeBSD 15.2](https://www.freebsd.org/releases/15.2R/relnotes/) | 246 (12-17) | 273 (+27) |
| [AI, 수십 년간 쌓인 효과적 문제해결 연구를 무너뜨리다](https://www.fast.ai/posts/2026-12-09-problem-finding/) | 605 (12-16) | 627 (+22) |
| [의회에 오픈소스와 오픈웨이트 AI 보호를 촉구한다](https://openintelligence.foundation/protect-open-models/) | 1,217 (12-16) | 1,236 (+19) |
| [iOS에서 내 시스템 데이터를 다 뭐가 쓰고 있나?](https://sebastian.io/blog/tracking-ios-storage-system-data) | 292 (12-17) | 308 (+16) |
| [Opensky – OpenAI Skydive의 오픈소스 대안](https://github.com/saadkamal/opensky) | 588 (12-16) | 602 (+14) |
| [우리 교실에서 휴대폰을 어떻게 다뤄야 할지 답을 찾았다](https://jaywamsted.substack.com/p/i-dont-want-to-brag-but-i-solved) | 661 (12-16) | 674 (+13) |
| [연구자, Apple이 무응답하자 iOS 제로데이 공개](https://github.com/lostfnm/hotd0g) | 2,506 (12-16) | 2,518 (+12) |
| [L[1/2] 시간의 타원곡선 이산로그](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) | 290 (12-16) | 302 (+12) |
| [Ask HN: 멍청해지는 걸 어떻게 멈추나](https://news.ycombinator.com/item?id=50906074) | 668 (12-16) | 678 (+10) |
| ['허용 안 함'을 눌렀는데도 iOS에서 앱이 카메라에 접근했다](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) | 565 (12-17) | 573 (+8) |
| [PgBouncer 1.26.2, 'MD5' 비밀번호 로그인 포함 CVE 10개 수정](https://www.pgbouncer.org/changelog.html#pgbouncer-126x) | 286 (12-17) | 294 (+8) |
| [openpilot 1.0](https://blog.comma.ai/openpilot1.0/) | 1,121 (12-16) | 1,128 (+7) |
| [Google, FTC 합의로 10억 달러 지급·학교의 AI 모드 선택 해제 허용](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/) | 617 (12-16) | 624 (+7) |
| [LLM 시대의 Go 기여](https://go.dev/blog/llm-era) | 526 (12-16) | 533 (+7) |
| [Redis, 침해 확인: 고객 DB 26개의 백업 8.4MB 유출](https://redis.io/blog/security-incident-redis-development-systems-122026/) | 419 (12-17) | 426 (+7) |
| [AI는 없으면 일이 안 될 정도가 되기 전까지는 쌌다](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/) | 402 (12-16) | 409 (+7) |
| [Rtings, 테스트 조작에 쓰인 자사 이름 언급 TV 펌웨어 발견 [영상]](https://www.youtube.com/watch?v=1Lka-hNXP74) | 1,021 (12-16) | 1,027 (+6) |
| [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) | 735 (12-16) | 741 (+6) |
| [Allstate, AI 도구의 거의 연속적인 공격을 받아왔다](https://www.allstate.com/serviceupdate) | 548 (12-16) | 554 (+6) |
| [AI 공격 도구가 기술 부채에 마진콜을 날린다](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/) | 516 (12-16) | 522 (+6) |
| [Lutnick, 작년 미·한 정상회담 전 Samsung 지분 15%를 요구](https://www.ft.com/content/7113f4f7-7e41-493f-be6a-20a53878bc6b) | 424 (12-16) | 430 (+6) |
| [Gemini Live 1과 Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) | 356 (12-17) | 362 (+6) |
| [Ask HN: AI 불안은 어떻게 다루나](https://news.ycombinator.com/item?id=50890747) | 682 (12-16) | 687 (+5) |
| [Micron과 Apple, 미국산 메모리로 파트너십 확대](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) | 516 (12-16) | 521 (+5) |
| [예정된 PHP 중대 보안 릴리스](https://www.php.net/archive/2026.php) | 369 (12-17) | 374 (+5) |
| [보고서: 2026년 전 세계 가상자산 도난의 83%가 북한 소행](https://www.upi.com/Top_News/World-News/2026/12/16/North-Korea-crypto-theft-2026-83-percent-hacking-Binance/8841797409775/) | 336 (12-16) | 341 (+5) |
| [Unix 동적 링커를 C 라이브러리에서 분리하기](https://arxiv.org/abs/2612.23815) | 240 (12-17) | 245 (+5) |
| [새 DeepSeek Flash, 우리 코딩 벤치마크에서 Sonnet 5.5와 GPT-6 Astra를 이겨](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark) | 233 (12-17) | 238 (+5) |
| [WebGL 2로 만든 볼류메트릭 구름, 브라우저에서 실시간 렌더링](https://cloud-lab-lovis.vercel.app) | 484 (12-16) | 488 (+4) |
| [Ask HN: 동료가 바이브코딩으로 만든 도구를 쓰고 있나?](https://news.ycombinator.com/item?id=50908326) | 424 (12-16) | 428 (+4) |
| [Ubiquiti, UniFi Remote와 하드웨어 KVM 공개](https://blog.ui.com/article/introducing-unifi-remote) | 302 (12-16) | 306 (+4) |
| [Xorg-Server 26.1.0](https://lists.x.org/archives/xorg-announce/2026-December/003775.html) | 202 (12-17) | 206 (+4) |
| [Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) | 613 (12-16) | 616 (+3) |
| [루프 엔지니어링의 원칙](https://jonathannen.com/principles-of-loop-engineering/) | 585 (12-16) | 588 (+3) |
| [알고리즘 임금 실험이 간호 현장을 흔든다](https://ainowinstitute.org/publications/research/same-gig-different-pay) | 230 (12-16) | 233 (+3) |
| [월 799달러 온수기, RTX 4090 두 장으로 샤워물 데우고 AI 돌려](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html) | 218 (12-17) | 221 (+3) |
| [Skydive](https://openai.com/index/meet-skydive/) | 1,697 (12-16) | 1,699 (+2) |
| [GPT-6.3 Astra, 영상 생성과 3D 모델링에선 괴물](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) | 948 (12-16) | 950 (+2) |
| [Oxide의 기술 리뷰](https://rfd.shared.oxide.computer/rfd/0801) | 513 (12-16) | 515 (+2) |
| [MacBook이 타이핑을 느낀다: 내장 모션 센서로 키 입력 읽기](https://github.com/ds-kimi/keytremor) | 471 (12-16) | 473 (+2) |
| [ZRuby: Zig로 만든 Ruby 구현](https://github.com/tenderlove/zruby) | 300 (12-16) | 302 (+2) |
| [Anthropic·OpenAI SDK 때문에 Go 바이너리가 75MB나 커졌다](https://jo3-l.dev/posts/chonky-sdk/) | 249 (12-16) | 251 (+2) |
| [Muse Ember 1.1](https://dev.meta.ai/models/muse-ember) | 224 (12-17) | 226 (+2) |
| [Show HN: AMDA – ROCm 없이 AMD GPU에서 CUDA 바이너리 실행 (10MB, 순수 Rust)](https://github.com/cleett/amda) | 200 (12-17) | 202 (+2) |
| [Arm에서 이 사이트 운영 허가를 받았다](https://arm.jonpalmisc.com/?date=20261214) | 952 (12-16) | 953 (+1) |
| [Gemini Agent](https://gemini.google/overview/agent/) | 634 (12-16) | 635 (+1) |
| [의회에 말하자: 오픈 모델에 신원 확인을 붙이지 마라](https://osaidefense.org/campaigns/stop-the-trace-act/) | 563 (12-16) | 564 (+1) |
| [AI가 인문·사회과학 논문에 눈을 돌릴 때를 기다려라](https://twitter.com/paulg/status/2132515722815316160) | 337 (12-16) | 338 (+1) |
| [미국 보안업체 Kryptos Logic, Predator 스파이웨어에 쓰인 코드 제공](https://www.lighthousereports.com/investigation/hidden-exploits/) | 301 (12-16) | 302 (+1) |
| [Ask HN: Hacker News 느려지고 있나?](https://news.ycombinator.com/item?id=50910683) | 286 (12-16) | 287 (+1) |
| [NIH 원장, “아바나 증후군” 연구는 조작됐고 비윤리적이라고 말해](https://arstechnica.com/health/2026/12/nih-director-says-havana-syndrome-research-was-manipulated-unethical/) | 267 (12-16) | 268 (+1) |
| [스페인 법원, Proton에 LaLiga 요청대로 사이트 차단 명령](https://twitter.com/ProtonVPN/status/2132843995231666445) | 222 (12-16) | 223 (+1) |
| [병원 폐쇄가 사망률을 낮춘다 — 환자가 더 나은 병원으로 옮겨가서](https://www.aeaweb.org/articles?id=10.1257/aer.20231366) | 220 (12-16) | 221 (+1) |
| [기술 업계, 50년 쌓은 소프트웨어 공학 지혜를 버리고 있다](https://slissner.com/posts/has-the-tech-industry-just-gone-mad/) | 212 (12-16) | 213 (+1) |
| [집이 없다](https://ethanmarcotte.com/wrote/no-home/) | 553 (12-16) | 553 (+0) |
| [해킹당한 뒤로 로컬 보안을 더 신경 쓴다](https://mrlokans.work/posts/towards-a-more-secure-local-environment/) | 433 (12-16) | 433 (+0) |
| [GTA Online 로딩 시간을 70% 줄였다 (2021)](https://nee.lv/2021/02/28/How-I-cut-GTA-Online-loading-times-by-70/) | 417 (12-16) | 417 (+0) |
| [개인정보·보안 고지: Health100 개인 건강기록 프라이버시 정책](https://www.health100.com/phr_privacy_policy) | 410 (12-16) | 410 (+0) |
| [Microsoft 365 서비스 성능 저하](https://status.cloud.microsoft/#2026-12-14) | 322 (12-16) | 322 (+0) |
| [프랑스 재무부 정보시스템 무단 접근](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/) | 311 (12-16) | 311 (+0) |
| [iOS와 Android 시뮬레이션](https://peachsim.com/why) | 260 (12-16) | 260 (+0) |
| [GPUI Kit 1.0](https://github.com/longbridge/gpui-kit/releases/tag/v1.0.0) | 254 (12-16) | 254 (+0) |
| [Show HN: Grad – 개발자를 위한 오픈소스 포스트트레이닝 스택](https://github.com/gradiated/grad) | 231 (12-16) | 231 (+0) |
| [아끼는 것은 버려라: 네트워크 엣지는 이제 없애야 한다](https://taggart-tech.com/edge/) | 218 (12-16) | 218 (+0) |

## 스루라인

세 스토리는 결국 같은 이야기다. Anna's Archive가 내려갔고, 그에 대한 반응은 누가 책을 복제할 수 있고 누가 그 값을 치르는가를 두고 싸움으로 번지고 있다 — 2011년의 Swartz, Meta의 81TB 토렌트, Anthropic의 15억 달러 합의금과 1.5조 달러 밸류에이션, FBI가 찢어놓은 종이 조각을 89.7%까지 복원한 일, 같은 책들에 대해 법원이 앞서 내린 공정이용 판단. 제재는 대차대조표가 없는 사람에게만 적용된다. 오늘 프런트페이지는 그 사이트를 내려야 했는지보다, "저작권 있는 텍스트를 대규모로 악용하는 게 누구냐"는 질문의 답이 피고의 시가총액에 전적으로 달려 있다는 사실에 더 관심이 있었다.

두 번째 묶음은 '공개 웹'이라는 전제가 느리게 침식되는 이야기다. Google은 검색 결과 4페이지에 로그인 벽을 세우고 그걸 인간 확인이라고 부른다. Gmail은 이용자가 떠나자 두 기능 중 하나는 되돌리면서, 1월에 예정된 다른 하나의 축소는 그대로 둔다. Keycloak 9.6은 브로커 로그인 하나가 곧 realm 관리자 권한으로 가는 길이라고 말한다. Contabo는 침해 6주 뒤에도 여전히 아무것도 단정할 수 없다고 알려준다. “Everything Is Shit Now” 벽은 이제 479개 항목이고, 마지막 가격 인상 이후 며칠째인지 세는 카운터까지 붙었다. 개별 항목은 하나씩 다 방어할 만하다. 합치면, 뭘 물어보기 전에 너가 누군지부터 묻고 해마다 값을 더 받는 웹이 된다. 같은 피드에서 그에 맞서는 건 Magnolia다: 무료, 포스트퀀텀, ACME, 가격 페이지도 없는 메인테이너 협력체 — 개방형 인프라는 여전히 공짜로 주어지고 있다. 다만 돈이 있는 곳은 거기가 아니다.

세 번째는 나머지 두 개를 불편하게 만드는 이야기다. 기관들이 지키지 못한 걸 되살릴 만큼 도구가 좋아졌다 — 17,637조각을 89.7%까지 재조립, FBI는 22%였다 — 그러는 동안 그 작업을 설명하는 언어에는, 계산에 넣지 않는 400MB 모델, 13kB 포스트퀀텀 인증서, Anthropic이 유지해주지 않을 검증 컴파일러가 딸려온다. 능력은 진짜다. 회계는 아니다. 그것이 2026년 프런트페이지의 모양이다: 한때 표준 논쟁이던 것이 지금은 증거 문제가 되었고, 프런트페이지는 그 증거를 쓸 의지가 있는 기관보다 증거를 더 많이 가지고 있다.
