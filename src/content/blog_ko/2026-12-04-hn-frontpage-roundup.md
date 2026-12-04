---
title: "Hacker News 프런트 페이지 모음 — 2026년 12월 4일"
pubDate: 2026-12-04
description: "양자내성암호 전환에 출시일이 붙었다. OpenAI 투자 라운드는 막혔고, 인증기관의 개인키는 숫자 4였다."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "ko"
---

랭킹에 오른 500개 id 중 126개가 PST 13:00 기준 200점을 넘겼다. 그중 96개는 지난 다섯 번의 모음에서 이미 다뤘고, 페이지 상단은 얼어붙어 있다. NSA 권고문은 어제 1,518점을 얻은 데 이어 오늘 62점을 더 얻었다. 새 이야기는 30개다.

숫자가 어제의 171보다 낮은 이유는 지루하다. 그리고 소리 내어 말해둘 만하다. `topstories.json`은 500개까지만 담고, 하루치 제출이 꼬리를 밀어낸다. 어제 표에 있던 여섯 줄 — 990점의 "Banned from Google", 999점의 €1 이메일 받은편지함, 633점의 SFO 모형 — 은 이제 목록에 아예 없다. 그래서 그 점수는 더 이상 이 창에서 잴 수 없다. 점수가 깎인 게 아니다. 창이 움직인 것이다.

오늘의 이야기는 양자내성 공포가 출시 일정표로 바뀌었다는 것이다. Chrome은 P-256 인증기관을 버리는 데 확실한 날짜를 못 박았다. Tailscale은 하이브리드 키 교환을 내놨다. HAProxy는 검사기를 내놨다. 그런데 모두가 근거로 삼는 이론은 여전히 "놀라지 않을 것 같다"는 LinkedIn 댓글 하나다.

## Qwen4-35B-A3B — 950 points

**950 points** · 228 comments · [huggingface.co](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [HN discussion](https://news.ycombinator.com/item?id=50755448)

헤드라인 숫자부터. 총 파라미터 35B, 활성 3B, 전문가 256개에 라우팅 8개 더하기 공유 1개, 네이티브 컨텍스트 1,048,576 토큰, 비전 인코더, 그리고 Apache 2.0. 구조는 하이브리드다. Gated DeltaNet(선형 어텐션) 블록 세 개 뒤에 Qwen Sparse Attention 블록 하나를 붙이는 패턴을 열 번 반복하고, 2번 레이어에 20B짜리 n-gram 임베딩, 그리고 1층 MTP 헤드를 얹는다. 추론 비용을 정면으로 겨냥한 설계다. 컨텍스트의 긴 꼬리는 선형 어텐션으로, 정밀도가 실제로 중요한 곳은 희소 어텐션으로 처리한다.

그 다음이 그 무엇보다 중요한 숫자다. Artificial Analysis의 Intelligence Index에서 25점이다. Mistral Large 4는 26점. Qwen의 직전 flash 모델인 Qwen3.8-Flash-Next는 28점. 즉 새 오픈 모델은 자기가 대체하는 모델보다 나쁘다. 누구나 공개하는 유일한 연구소 간 지표로는 그렇다. 스캔들은 아니다. 활성 3B는 다른 제품군이다. 다만 950점이 성능 때문에 나온 게 아니라는 뜻이다.

그 점수는 댓글들이 실제로 싸운 지점에서 나왔다. 이게 돌아간다는 것. 한 사용자는 RTX 6000 MaxQ 한 장에서 NVFP4로 비디오까지 돌리며 438 tokens/second를 뽑는다. Unsloth는 공개 당일 양자화 가중치를 올렸다. 또 다른 사용자는 문장은 나아졌는데 프롬프트 준수는 나빠졌다고 한다. 파일을 실제로 업로드시키려면 세 번을 시도해야 했다. 업로드 구조를 설명만 하니까. 작은 MoE에 대한 정직한 후기다. 빠르고, 싸고, 순하고, 다단계 의도에는 못 미덥다.

구조적인 요점은 라이선스다. 매출 상한이 붙은 Apache 2.0 덕에 Qwen이 인터넷 모든 파인튜닝 프로젝트의 기본 베이스이고, 사람들이 이미 가진 하드웨어에서 도는 35B/3B 모델이라 이 구도가 유지된다. 대안이 API 청구서라면 자기 이전 모델에 3점 뒤지는 건 문제가 안 된다.

## 은행은 제출 버튼을 누르기도 전에 당신의 Social Security 번호를 X로 보냈다 — 566 points

**566 points** · 220 comments · [melurna.com](https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/) · [HN discussion](https://news.ycombinator.com/item?id=50759957)

Melurna는 두 달 동안 미국 은행과 신용협동조합의 온라인 계좌 신청서를 시험했다. 그중 여덟 곳이 입력되는 즉시, 제출 전에 폼 필드 내용을 광고 플랫폼으로 흘려보내고 있었다. 한 은행은 연구자가 작성만 하고 제출하지 않은 신청서에서 이름, 성, 이메일, Social Security 번호의 해시를 `analytics.twitter.com`으로 보냈다. 나머지 일곱 곳은 `alb.reddit.com`으로 보냈고, 그 필드 목록에는 이메일, 전화번호, SSN, 운전면허번호, 여권번호, 군인 신분증이 들어 있었다.

변명이 있다면 값이 해시됐다는 것일 텐데, 그 변명은 두 번 무의미하다. 첫째, SSN 공간은 10억 개 남짓이다. 전부 해시하는 데 요즘 CPU로 몇 분이면 된다. SSN의 해시는 절차만 한 단계 더 거친 SSN이다. 둘째, 그리고 더 나쁜데, 해시는 결정적이다. X는 이미 당신의 이메일 주소를 갖고 있으니, 가진 주소를 해시해서 은행이 보낸 다이제스트와 맞추고, 아무것도 역산하지 않은 채 방문 기록을 당신 계정에 붙인다. 해시는 받는 쪽이 이미 갖고 있지 않은 데이터만 익명화한다.

이 글에서 눈에 띄는 게 두 가지다. 연구자는 메커니즘은 정확히 설명하면서 조직 이름은 전혀 밝히지 않았다. 댓글들이 2차 보도를 뒤져 CIT Bank와 Northwest Bank를 찾아내야 했다. 과실 있는 쪽을 감싸는 폭로는 절반만 한 일이다. 그리고 스레드에서 아무도 비즈니스 논리를 설명하지 못했다. 왜 일반 분석 업체가 아니라 광고 플랫폼인지, 누가 누구에게 돈을 주는지. 그럴듯한 답은 은행 마케팅 부서가 "전환 추적" 픽셀을 샀고, 그 사슬의 누구도 은행 신청서가 적절한 입력인지 물어본 적이 없다는 것이다.

## AI가 2015년 NSA 공격을 다시 발견한 걸까? — 555 points

**555 points** · 363 comments · [an.dywa.ng](https://an.dywa.ng/ecc.html) · [HN discussion](https://news.ycombinator.com/item?id=50762585)

이번 주 가장 많이 읽힌 추측이고, 추측이다. 논지는 이렇다. NSA 권고문은 격자 기반 양자내성 기법이 아니라 타원곡선암호의 붕괴를 암시한다. NSA는 2015년 Suite B를 CNSA 1.0으로 바꾸면서 자체 승인 목록에서 P-256을 뺐다. 그러니 NSA는 P-256의 약점을 10년 전부터 알고 있었고, 숨겨왔고, 이제 LLM이 그 공격을 재현했기 때문에 인정할 수밖에 없는 것이다.

버티는 조각은 시점, 그리고 권고문이 눈에 띌 만큼 RSA를 건드리지 않는다는 사실이다. 버티지 못하는 조각은 출처다. "NSA는 2015년부터 알고 있었다"에 붙은 인용은 Alfred Menezes가 놀라지 않을 것 같다고 쓴 LinkedIn 글 하나뿐이다. 댓글들이 기사가 안 한 일을 했다. 한 사람은 CNSA 1.0에서 P-256이 빠진 건 NSA가 두 등급을 하나로 합친 것으로 설명된다고 지적했다. 전부 TOP SECRET 하한(AES-256, P-384, SHA-384)으로 표준화하고, 같은 수에 AES-128과 SHA-256을 떨어뜨린 것이다. 그건 정책 결정이지 고백이 아니다.

스레드에서 가장 날카로운 반론은 이론이 답하지 못하는 것이다. NSA가 ECC는 깨졌고 RSA는 멀쩡하다고 믿었다면, 몇 년씩 PQC만 고집하는 대신 PQC 더하기 RSA를 제안할 수 있었다. 그러지 않았고, 그 논쟁은 어차피 졌다.

Menezes가 그린 메커니즘은 환상이 아니라 진짜 수학이다. 256비트 곡선에 대한 `(2^N)^(1/3)` 공격은 384비트 곡선은 건드리지 않으면서 256비트를 국가급 공격자의 사정권에 넣는다. Bernstein과 Lange는 그 복잡도의 기법을 몇 년 전에 발표했는데, 사전 계산 때문에 실용적이지 않았을 뿐이다. 그래서 이론은 정합적이다. 다만 증거는 아니다. 정합성 논증에 555점은 너무 큰 무게다.

## 0.01% 차트, 그리고 그게 뭘 재는가를 둘러싼 논쟁 — 527 points

**527 points** · 362 comments · [bsky.app](https://bsky.app/profile/steverattner.bsky.social/post/3n3txzafd7s2j) · [HN discussion](https://news.ycombinator.com/item?id=50761388)

링크된 건 블루스카이 포스트다. Morning Joe에 나온 스티브 래트너의 차트로, 미국 가구 중 가장 부유한 0.01%—약 26,000명—이 기록상 최대치인 미국 전체 부의 약 12.1%를 쥐고 있다는 내용이다.

방법론 없는 차트는 데이터가 아니라 주장이고, 스레드도 그렇게 다뤘다. 가장 유용한 정정: "1929년보다 많다"는 말은 기술적으로 맞고 수사적으로는 엉성하다. 시계열이 1910년 무렵 시작해서 도금시대를 통째로 건너뛰기 때문이다. 가장 실질적인 반론: 바탕이 된 분배 계정은 비공식 경제를 무시하고, 메디케어와 SNAP 같은 현물 이전을 무시하며, 누진세를 차감하지 않는다. 셋 다 상위를 띄워주고 하위를 눌러놓는다. 그리고 늘 나오는 측정 싸움—시계열이 1986년 세제개혁법을 어떻게 처리하느냐—은 사소한 게 아니다. 그 지점이 시계열 한가운데에 딱 걸린다.

그렇다고 차트가 틀린 건 아니다. 가장 주목을 못 받은 반론이 제일 지루한 쪽이다. 상위 1%가 가구 부의 약 32.5%를 들고 있고, 같은 연준 시계열에서 이게 최고치다. 불평등 논쟁이 회의론자와 부딪혀도 살아남길 바란다면, 방법론이 공개된 시계열을 쓰고 케이블 뉴스 그래픽은 건너뛰어라.

## 구글의 C$76K 청구서, 그리고 열 시간 늦게 온 경고 — 508 points

**508 points** · 299 comments · [reddit.com](https://www.reddit.com/r/googlecloud/comments/1yazk1p/google_sent_me_to_collections_20min_vertex_ai/) · [HN discussion](https://news.ycombinator.com/item?id=50760520)

r/googlecloud의 레딧 글인데, 숫자는 전부 글 안에 있다. 작성자는 9월 28일 Vertex AI에서 Gemini 2.5 Flash 작업을 밤새 돌렸다. 구글 자체 비용 이상 문서는 지출이 오르기 시작한 뒤 20~40분 안에 조기 경보를 준다고 약속한다. 작성자에게 온 경보는 9시간 42분 늦었고, 그때는 이미 C$49,000이 나간 뒤였다. C$286짜리 예산 경보는 50, 80, 100퍼센트 어디서도 울리지 않았다. 알게 된 건 카드가 거절됐기 때문이다. 콘솔에는 청구액이 C$0으로 떠 있었다. 선의로 C$8,600을 냈고, 모든 작업이 이미 멈춘 상태에서 요금이 계속 붙는 걸 지켜봤으며, 지금은 C$63,896을 빚지고 있다. 계정은 정지됐고 구글 컬렉션즈가 끼어들었다.

중요한 댓글은 분노가 아닌 쪽이다. GCP는 2026년 10월 30일 Vertex를 포함한 하드 지출 상한을 정식 출시했다. 그러니까 이 사고를 막았을 제품은 이미 있었고, 사고 한 달 뒤에 나왔으며, 구글 문서는 이미 일반 예산이 몇 시간씩 늦는다는 걸 인정하고 있었다. 교훈은 "예산 경보를 설정하라"가 아니다. 경보는 모니터링이고 상한은 통제라는 것이다. 그리고 모든 클라우드 사업자는 10년 내내 전자를 팔면서 후자라고 불러왔다.

스레드 자체의 회의론도 기록해둘 만하다. 여러 댓글러가 이 글이 LLM이 쓴 것처럼 읽힌다고 짚었다. LLM 청구서에 관한 이야기치고 이상한 형식이다. 한 사람은 업계를 실제로 설명하는 비대칭을 지적했다. 자기 GPU에 쓴 설비투자는 도망갈 수 없다. 모두가 갑자기 하드웨어를 사들이는 이유의 일부다.

## Tailscale, 포스트-퀀텀 키 교환 출시 — 498 points

**498 points** · 95 comments · [tailscale.com](https://tailscale.com/blog/pqc-key-exchange) · [HN discussion](https://news.ycombinator.com/item?id=50750276)

v1.106은 WireGuard에서 파생된 핸드셰이크에 하이브리드 포스트-퀀텀 키 교환을 추가했다. 이 독자층 대부분이 실제로 돌리는 제품에 이게 들어간 건 처음이다. 이 글은 벤더 글이 좀처럼 하지 않는 방식으로 범위를 솔직하게 밝힌다. 임시 키 교환은 양자 저항성을 얻지만, Noise 핸드셰이크 나머지의 보안 속성은 그대로다.

스레드에서 토머스 프타첵의 요약이 남길 만하다. 양자 저항성 임시 교환을 얻는다, 그 교환은 이론상 여전히 MITM이 가능하다, 그리고 MITM은 이런 마이그레이션이 겨냥하는 위협 모델 밖이다—그 위협은 지금 긁어모으고 나중에 복호화하기다. 정확하고 좁은 주장이고, 바로 그게 맞는 주장이다.

스레드에서 두 가지. Tailscale 블로그 자체가 방문자를 분석과 광고에 자동 옵트인시킨다. 쿠키 배너에는 버튼이 없다. 프라이버시 도구에서 그 꼴을 보고 여러 명이 웃었다. 그리고 최신 버전이라고 가정한다면 확인해봐라. 어떤 윈도우 설치본은 아직 v1.104였다.

## NixOS 26.11 "Zokor" — 485 points

**485 points** · 230 comments · [nixos.org](https://nixos.org/blog/announcements/2026/nixos-2611/) · [HN discussion](https://news.ycombinator.com/item?id=50751083)

릴리스 공지이고, 체인지로그 밖에서 짚을 만한 건 지원 기간뿐이다. 26.11은 7개월 동안 버그 수정과 보안 업데이트를 받는다. 2027-06-30까지다. 26.05 "Yarara"는 이제 폐기됐고 2026-12-31에 보안 업데이트가 끊긴다.

사람들이 서버에서 돌리는 배포판치고 7개월은 짧다. Nix 모델은 업그레이드를 대부분보다 다루기 쉽게 만든다. 설정은 텍스트고 롤백은 세대다. 하지만 26.05에 기계를 붙들고 있는 사람은 4주 안에 옮겨야 한다는 뜻이기도 하다. 그 기계를 책임진 사람이라면, 이번 12월이 당신의 12월이다.

## Chrome, 2027년 3월 15일부터 P-256 인증기관 신뢰 중단 — 476 points

**476 points** · 264 comments · [blog.google](https://blog.google/security/keeping-https-connections-safe-in-chrome/) · [HN discussion](https://news.ycombinator.com/item?id=50756729)

오늘 가장 중대한 글의 제목은 "Keeping HTTPS Connections Safe in Chrome"이다. 그래서 그냥 지나치게 된다. 세 번째 문단에 묻혀 있다. 2027년 3월 15일부터 Chrome은 ECDSA P-256을 쓰는 CA 키를 신뢰하지 않겠다는 것이다. 인증서 체인에 P-256 CA 키가 들어 있는 사이트는 그런 키를 쓰지 않는 CA에서 인증서를 재발급받아야 한다. 이상적으로는 CNSA 1.0을 준수하는 CA다. 그날 이후에도 P-256 CA에 연결되는 사이트는 전체 화면 경고 페이지를 받는다.

이건 키 교환 계층이 아니라 신뢰 앵커 계층이고, 스레드 절반이 헷갈린 게 바로 그 구분이다. KEX 알고리즘인 ML-KEM 때문에 왜 인증서를 재발급해야 하냐고 사람들이 물었다. 아니다. 없어지는 건 신뢰 체인에서 서명 알고리즘으로서의 P-256이고, 그건 인증서 문제이며 해법은 새 인증서다. Chrome의 별도 요구—하이브리드 X25519MLKEM768 도입—는 KEX 쪽이고 인증서가 전혀 필요 없다.

브루스 슈나이어가 같은 날 남긴 메모—"신뢰할 만한 출처에서 ECC P-256이 깨졌다는 얘기를 방금 들었다"—와 나란히 읽으면, 업계가 논문을 기다리기를 그만둔 순간이다. 브라우저 벤더가 지구상 모든 CA에 100일 시계를 걸고 재발급하라고 말하고 있다. 어떤 알고리즘도 지목하지 않는 권고문과 뜬소문에 기대서. 그게 옳은 판단일 수도 있다. 하지만 누구도 그 결정의 근거를 공개하지 않았다.

내부 모순도 짚을 만하다. 권장 하이브리드인 X25519MLKEM768은 고전적 절반에 여전히 타원곡선인 X25519를 쓴다. 왜 브라우저 합의가 어떤 브라우저도 지원하지 않는 SecP384r1MLKEM1024 같은 게 아니라 거기에 닿았는지, 스레드의 누구도 설명하지 못했다. P-256만 깨진 거라면 일관된 입장이다. "ECC"가 깨진 거라면 아니다.

## 창피를 면하는 것도 이제 비싸졌다 — 399 points

**399 points** · 236 comments · [tornikeo.com](https://tornikeo.com/avoiding-embarrassment/) · [HN discussion](https://news.ycombinator.com/item?id=50757548)

글은 @aporia9n이 X에 올린 포스트에서 시작한다. 똑똑한 것의 역사적 특권 중 하나는 아무것도 팔지 않고, 자기 자본을 걸지 않고, 남들 앞에서 바보처럼 보이지 않고도 돈을 잘 버는 것이었다는 주장이다. 저자는 여기서 한 걸음 더 간다. 대학에서 책상으로 이어지는 파이프라인의 목적은 편안함만이 아니었다. 거절로부터 격리되는 것이었다.

이 논지의 정직한 버전은 위험 감수성에 관한 것이고, 스레드도 그렇게 말했다. 여러 댓글러가 짚었다. "창피"라는 말은 부제가 주장하는 만큼의 일을 하지 못한다. 석고보드 다는 일은 창피하지 않다. 실제로 값이 다시 매겨지는 변수는 재정적 불확실성과 정면 충돌을 견디려는 의지다. 한 사람은 이 프레임 전체가 설익었다고 했고, 실제로 그렇다.

하지만 근본 관찰은 비판을 견딘다. AI가 가장 잘하는 일은 작업이 읽히고, 결과물이 텍스트이며, 실패 방식이 나쁜 분기가 아니라 나쁜 문서인 일이다. 바로 그런 일을 사람들이 골랐다. 노출을 요구하지 않기 때문이다. 특권은 지능이 아니었다. 누군가 너에게 직접 돈을 낼지 끝까지 알아보지 않아도 되는 선택지였다.

## RTX 4090 한 장에 748B 모델 — 393 points

**393 points** · 101 comments · [axel-labs.com](https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090) · [HN discussion](https://news.ycombinator.com/item?id=50751970)

Axel Labs는 DeepSeek-V4.1-Flash를, 748B 파라미터 전부를, 출시 정밀도(FP8 + MXFP4) 그대로 수정 없이, RTX 4090 한 장과 EPYC 9534 소켓 하나가 달린 머신에서 돌렸다. 510.3 GB 배포본이 스왑 없이 호스트 RAM 468.1 GiB에 올라갔다. 4090은 VRAM 24 GB 중 22.7 GB를 쓰고 있었고, 박스 안의 나머지 GPU 세 장은 각각 1 MiB로 놀고 있었다. 출력: 애니메이션 SVG 6,862 토큰을 91.6초에, 디코드 중 초당 78.76 토큰, 첫 토큰까지 4.5초.

시연은 진짜다. 문제는 프레이밍이다. 핵심을 찌른 댓글: "RTX 4090 한 장에 RAM 2만 달러어치." 초당 78 토큰이면 이건 소비자용 추론 이야기가 아니다. GPU를 빠른 스크래치패드로 쓴 메모리 계층 이야기다. 스레드의 다른 사람은 제대로 된 멀티 GPU 장비에서 초당 300 토큰을 냈다고 보고한다. 예상대로다.

그래도 포인트 값을 한다. 재미있는 건 엔지니어링이니까. 748B를 출시 정밀도로, 재양자화 없이, 매니페스트 대조 SHA-256 검증까지 하고, 살 수 있는 박스 한 대에 담았다. 가는 방향은 분명하다. 병목이 실리콘에서 RAM 대역폭, 그리고 그걸 관리하는 소프트웨어로 옮겨가고 있다. 그건 훨씬 많은 사람이 공략할 여유가 있는 병목이다.

## 생성형 AI 이후의 지적 부채 — 364 points

**364 points** · 287 comments · [noemamag.com](https://www.noemamag.com/intellectual-debt-after-generative-ai/) · [HN discussion](https://news.ycombinator.com/item?id=50757517)

James O'Sullivan은 Ward Cunningham이 1992년에 꺼낸 부채 은유를 코드 너머로 확장한다. 습관적으로 잘못 기억되는데, Cunningham의 실제 주장은 갚아야 할 것이 이해라는 것이었다. 처음 짠 코드를 내보내고, 이해를 빌리고, 그 학습을 코드베이스에 다시 접어 넣어 갚는다. O'Sullivan의 질문은 이렇다. 조직이 전문성 기르기를 아예 그만두면 누가 갚는가.

이 페이지에서 AI를 도입할 역량이 아니라 상각할 부채로 다루는 유일한 글이다. 증거는 댓글창에 있다. 한 엔지니어는 처음 받은 AI 작성 PR을 거절했다고 한다. 도구 때문이 아니라, 작성자가 그게 뭘 했는지 요약하지 못해서다. 규칙은 이렇다. 변경을 설명하지 못하면 유지보수도 못 하고, 머지할 자격도 없다. 또 다른 사람: "에이전틱 코딩을 하면 내 뇌가 실시간으로 위축되는 게 느껴진다." 또 한 사람: 안목이 가장 먼저 무너진다. 모델이 답하기 전에 원하는 것의 대략적 형태를 더는 만들지 않게 되니까.

스레드에서 가장 강한 반론이 가장 불편하기도 하다. 에이전트가 코드를 유지보수한다면, 어쩌면 에이전트가 부채를 갚을지도 모른다. 딱 에이전트가 사라지거나, 벤더가 모델을 바꾸거나, 지금 모델이 진단 못 하는 방식으로 뭔가 깨질 때까지는 맞는 말이다. 영원히 차환할 수 있는 부채는 대주가 사라지기 전까지는 부채가 아니다.

## macOS 27.3은 시스템 보호를 무시하라고 요구한다 — 354 points

**354 points** · 255 comments · [wojciechkulik.pl](https://wojciechkulik.pl/blog/macos-27-3-new-accessibility-permission-warning-is-beyond-ridiculous/) · [HN discussion](https://news.ycombinator.com/item?id=50752861)

예전에 Accessibility라 불리던 권한은 두 번 이름이 바뀌었다. 27.0에서는 "Device Control and Data Access", 이제 27.3에서는 "System & App Protection Override"다. 정확하긴 한데 악성코드 경고처럼 들린다. Wojciech Kulik의 불만은 플로우다. Alfred, Raycast, Rectangle, Magnet, Bartender, 그리고 파워 유저 스택 대부분이 이거 없이는 작동하지 못하는 그 단일 권한에, 여러 단계에 여러 화면짜리 확인을 요구한다.

스레드는 이례적으로 균형 잡혀 있고, 그 균형 자체가 발견이다. 다이얼로그를 옹호하는 쪽이 맞다. 그게 권한이 뭘 주는지 정확히 설명하고, 한 번도 생각해본 적 없는 사용자에게는 전체 디스크 접근이 로그인된 웹사이트에서 앱이 행동할 수 있게 한다는 걸 알려줘야 한다. 공격하는 쪽도 맞다. Apple이 더 세밀한 API를 끝내 내놓지 않아서 이 상황을 만들었고, 창문 하나 옮기고 싶은 앱이 이론상 모든 것에 대한 통제를 요구해야 한다. 한 댓글러는 이 다이얼로그가 존재하는 이유 중 하나가 AI 에이전트들이 사람들 메시지를 읽기 시작해서 알려주기 시작했기 때문이라고 짚었다.

둘 다 사실이다. Apple은 자기 API 설계 부채에 대한 UX 세금을 사용자에게 물리고 있다. 그리고 하필 앱에 광범위한 통제를 주는 능력이 권한이 설계되던 때보다 더 위험해진 바로 그 시점에 그러고 있다. 짜증은 이 모델의 값이고, 바꿔야 하는 건 모델 쪽이다.

## OpenAI의 투자 유치, 그리고 매도세 — 349 and 227 points

**349 points** · 315 comments · [futurism.com](https://futurism.com/artificial-intelligence/openai-financial-trouble) · [HN discussion](https://news.ycombinator.com/item?id=50756365)

**227 points** · 133 comments · [theguardian.com](https://www.theguardian.com/technology/2026/dec/04/openai-missing-revenue-targets-tech-sell-off) · [HN discussion](https://news.ycombinator.com/item?id=50760716)

두 개의 기사, 한 회사, 같은 날. Financial Times는 OpenAI가 목표를 3,000억 달러에서 깎아 200억 달러 라운드를 마무리하지 못하고 있다고 보도한다. 밸류에이션은 1.4조 달러를 넘길 예정이었다. 투자자들은 재무제표의 불투명함과 번레이트에 실망했다고 한다. 기사 안의 비교는 잔인하다. Anthropic은 IPO에서 1.5조 달러 밸류에이션으로 810억 달러를 조달했다. 원하던 것보다 낮게. 양쪽에 투자한 한 투자자는 FT에 말한다. "Anthropic IPO의 최대 패자는 OpenAI다."

그다음 Guardian, WSJ 보도를 근거로: OpenAI가 내부 매출 목표를 밑돌고 있고 9월 이후 매출 성장에 애를 먹었으며, 주로 GPT-6.2의 데뷔가 약했기 때문이다. 그리고 기술주가 매도됐다.

"매도세" 프레이밍은 받은 만큼의 회의론을 받을 자격이 있다. 같은 날 아침, 예상 밖으로 나쁜 11월 고용 보고서 때문에 시장은 1.3%가량 빠져 있었다. 지수 움직임을 비상장 회사 하나의 소문난 매출 탓으로 돌리려면, 같은 날 발표된 매크로 지표를 무시해야 한다. 펀딩 기사는 시장 없이도 할 말을 한다.

이번 주에 실제로 달라진 건, 선두 두 랩의 가격 발견 방식이 이제 비교 자체가 안 된다는 것이다. 하나는 공개 주가가 있다. 다른 하나는 소문난 사적 밸류에이션과, 마무리되지 않는 라운드가 있다. 한 투자자가 분위기를 "거품에서 바람이 빠졌다"고 표현할 때 중요한 단어는 "거품"이 아니라 "바람"이다. 아무것도 깨지지 않았다. 한계 매수자가 그냥 나타나기를 멈췄을 뿐이다.

## eMudhra 키는 숫자 4였다 — 322 points

**322 points** · 62 comments · [blog.hboeck.de](https://blog.hboeck.de/archives/910-How-I-almost-found-the-eMudhra-d4-Private-Key.html) · [HN discussion](https://news.ycombinator.com/item?id=50758376)

양자론을 걷어내면, 오늘 페이지에는 실제로 문서화된 인증기관 침해 사고가 있다. 원인은 수학적 돌파구보다 훨씬 멍청한 것이다. eMudhra의 발급 인증서 여러 개가 아주 작은 정수를 ECDSA 개인키로 갖고 있었다. 하나는 문자 그대로 `d = 4`였다. 나머지는 1바이트에 들어갔다.

하위 CA 8개가 영향을 받았고, Chrome Root Program은 이미 대응을 발표했다. ECDSA 개인키는 스칼라다. 스칼라가 추측 가능할 만큼 작으면 곡선의 강도는 무의미하다. 공격이 필요한 게 아니라 반복문이 필요하다.

이 글은 약한 키를 찾는 데 특화된 도구 `badkeys`의 작성자가 썼고, 일종의 고백이다. 그의 도구는 이번 건을 못 찾았다. 아주 가까웠는데도. 그는 그 아차리를 짚어 내려간다. 아차리가 교훈이니까. 이런 부류의 실패를 스캔하는 인프라는 이미 있고 돌리는 값도 싸다. 실패한 건 개념이 아니라 커버리지다.

이게 이번 주 전체에 맞는 프레임이다. 암호분석 이야기는 검증되지 않았고 어마어마할 수도 있다. 키 생성 이야기는 검증됐고, 이미 고쳐졌고, 인증기관이 검증할 생각도 없이 키를 만든 데서 비롯됐다. 신뢰가 실제로 어디서 깨지는지 알고 싶다면 d=4 쪽부터 보라.

## 왜 우리는 덜 일하지 않는가? — 321 points

**321 points** · 454 comments · [teodordermendzhiev.com](https://teodordermendzhiev.com/writing/why-arent-we-working-less/) · [HN discussion](https://news.ycombinator.com/item?id=50760374)

차트: 1979년 이후 미국 생산성은 88% 올랐고, 평균 보상은 57%, 실질 중위 주간 소득은 13% 올랐다. 모두 100 기준 지수다. 더 긴 시계열: 연간 노동시간은 1870년 대략 3,000시간에서 1970년 1,931시간으로 줄었다. 그다음 미국은 이득을 시간으로 받기를 멈췄고, 영국, 프랑스, 독일, 네덜란드는 계속 갔다.

글의 논지는 약속이 한 세기 동안 지켜졌고, 그다음 한 나라가 빠졌다는 것이다. 스레드의 최고 답변은 모두 도덕이 아니라 메커니즘에 관한 것이다. 경쟁이 여가를 먹는다. 주 10시간 일하는 회사는 주 40시간 일하는 회사에 밀린다. 제도가 전환율을 정한다. 덴마크는 높은 세금과 함께 주 37시간을 일하고, 그 거래를 받아들인다. 그리고 평균선과 중위선 사이의 격차가 진짜 이야기다. 여러 댓글러가 저자보다 먼저 알아챘다. 이득이 멈춘 게 아니라, 중위 노동자에게 도착하기를 멈춘 것이다.

454개 댓글에서 가장 저평가된 지적은, 여기에 정책적 원인만큼 경영대학원적 원인도 있다는 것이다. MBA를 가진 상사들이 노동자에게 더 적게 준다는 연구다. 메커니즘이 무엇이든, 차트를 정직하게 읽으면 분배 문제다. 생산성은 멈추지 않았다. 생산성에서 임금으로 가는 전환율이 멈췄고, 특정한 곳에서 특정한 시점에 멈췄다.

## Jensen Huang의 상원 출석 — 291 points

**291 points** · 916 comments · [politico.com](https://www.politico.com/news/2026/12/03/jensen-huang-senate-testimony-01192031) · [HN discussion](https://news.ycombinator.com/item?id=50753804)

Politico 자체 헤드라인은 "Jensen Huang, 상원에서 폭망하다"다. Jasper Goodman의 보도에 붙은 제목으로, Nvidia CEO가 Senate Banking Committee에 출석해 거의 전방위적인 초당파적 분노를 일으켰고, 정책입안자들이 핵심 인프라로 취급하는 회사를 계속 이끌 수 있는 능력에 의문이 제기됐다는 내용이다. HN 제출 제목은 "Jensen Huang의 반항적 접근"이었고, 916개 댓글 스레드의 상당 부분이 그 단어를 두고 싸우는 사람들이다.

청문회를 처음부터 끝까지 본 댓글러 두 명 모두 "반항적"을 거부했다. 한 명은 그가 완전히 준비가 안 됐다고 했고, 이사회가 나서야 한다고 말했다. 다른 한 명은 계산된 버티기로 읽었다. 조롱과 칭찬을 같은 표정으로 받고, 그냥 지나가기를 기다리는 것. 세 번째 사람은 그냥 왜 제출 제목이 기사 제목을 안 썼는지 물었다. 상위 댓글 셋이 프레이밍 이야기라면, 프레이밍이 그 이야기다. 실체가 양쪽 다 자기 형용사를 고를 수 있을 만큼 논쟁적인 청문회.

스레드에서 뽑아낼 수 있는 한의 실체는 Nvidia의 중국 사업, 그리고 제한 대상 구매자에게 하드웨어가 도달한 것에 관해 무엇이 알려졌는가다. 이건 현재 진행 중인 법적 문제이고, 스레드는 그걸 해결할 자리가 아니다. 여러 댓글이 보도인 척한 추측이다. 칩 밀수를 주장하는 Mastodon 스레드를 링크한 것도 그중 하나인데, 그건 주장이고, 주장으로 인용됐고, 그 이상으로 읽혀서는 안 된다.

## 그 밖의 새 글

- **Man hooks up his 1994 Jeep Cherokee to ChatGPT** ([271 points](https://news.ycombinator.com/item?id=50736151), 149 comments) — 전선 44개를 따서 ESP32에 릴레이 보드를 붙였다. 그 전에 LLM한테 348페이지짜리 공장 배선 매뉴얼을 요약시킨 게 시작이다. 창문, 사이드미러, 조명, 시동, HVAC, 크루즈 컨트롤에 블루투스 근접 자동화까지. 이 사람은 전에 같은 지프로 캘리포니아 배기가스 검사를 클로드 도움으로 통과하기도 했다.
- **Got PQC?** ([266 points](https://news.ycombinator.com/item?id=50759568), 142 comments) — 네 엔드포인트가 포스트퀀텀 키 교환을 협상하는지 확인해주는 HAProxy의 도메인 체커. 도메인당 30분에 한 번으로 레이트리밋이 걸려 있다. 이번 주 가장 쓸모 있는 산출물 — 추상적인 권고문을 예/아니오로 바꿔준다.
- **Show HN: ArchLang** ([264 points](https://news.ycombinator.com/item?id=50706368), 68 comments) — 평면도를 소스 코드로 쓰면 치수가 들어간 SVG, DXF, PDF로 컴파일된다. 모델한테 뭐가 기하학적으로 틀렸는지 알려주는 린터까지 붙었다. 데모는 64줄을 45.05 m²짜리 방 세 개로 뽑아낸다. 재밌는 설계 선택은 intent-JSON 게이트다: 요구사항을 먼저 데이터로 쓰고, 그다음 평면도를 그 데이터에 맞춰 검증한다.
- **An OS with no threads: the Actor Model** ([258 points](https://news.ycombinator.com/item?id=50758542), 138 comments) — 러스트로 만든 취미 OS DbgOS인데, 스레드 대신 1973년 휴이트의 액터 모델을 쓴다. 댓글들은 휴이트/호어/암스트롱 패널 영상을 필수 시청으로 추천하면서 당연한 반론을 던진다: 단방향 메시지는 논블로킹인 대신 표현력이 모자라고, 그래서 현실의 모든 액터 시스템이 요청/응답을 재발명한다는 것.
- **Redmond police quietly built an AI surveillance network** ([257 points](https://news.ycombinator.com/item?id=50752383), 236 comments) — Axon의 Fusus 플랫폼에 카메라 115대, ALPR에 AI 검색까지. 2025년 10월 전에 가동된 실시간 정보 센터(Real Time Information Center)는 경찰서장이 공청회에서 언급조차 안 했다. 스레드에서 나온 정책 질문이 정답이다: 이게 즉각적인 공공 안전을 위한 거라면, 영장 없이 운영자가 얼마나 과거까지 뒤질 수 있는지에 시간 제한이 왜 없나?
- **CleanYourTV** ([256 points](https://news.ycombinator.com/item?id=50762368), 106 comments) — 6주 만에 스타 62,800개. 루팅 없고, 지워지는 것도 없고, 되돌리는 명령은 하나. 스레드에서 나온 유용한 정정 두 개: 사람들은 2021년부터 ADB와 FLauncher로 이걸 해왔으니 새로움은 기술이 아니라 포장이라는 것, 그리고 코딩 에이전트한테 세팅을 시키면 순수 ADB 명령과 달리 에이전트 자체 안전장치에 걸릴 수 있다는 것.
- **Launching S3 Wormhole** ([250 points](https://news.ycombinator.com/item?id=50736311), 67 comments) — 리전 안에서 S3→EC2 트래픽은 공짜라는 점을 이용해, S3를 경유시켜 크로스 AZ 전송 비용을 깎는 콜린 퍼시벌의 꼼수. 댓글들은 Warpstream이 카프카용으로 같은 아이디어를 이미 냈고, AWS의 크로스 AZ 과금은 수년간 내부 압력에도 살아남았다고 지적한다. 마진이 얼마나 두꺼운지 알려주는 대목.
- **HN Jobs Trends** ([235 points](https://news.ycombinator.com/item?id=50762554), 146 comments) — Who's Hiring 활동량을 시간축으로 그린 차트인데 2022년 말에 꺾인다. 12월은 좀 걸러서 보자: 스레드가 올라온 지 2.5일이고, 한 댓글러 분석에 따르면 10월 스레드 댓글 660개 중 449개만 첫 사흘에 달렸다. 더 방어 가능한 해석은 이게 AI만큼이나 ZIRP의 종말을 따라간다는 것.
- **Transferring human thoughts into Qwen** ([233 points](https://news.ycombinator.com/item?id=50745210), 127 comments) — 공개된 뇌 기록을 Qwen의 18번째 레이어에 매핑하는 작은 어댑터. 그러면 피험자가 속으로만 생각한 문장이 튀어나온다. 이식 전극과 협조하는 피실험자가 필요하니 비자발적으로 되는 건 없다. 최고의 회의적 댓글: 그 어댑터는 원하는 출력을 만들어내는 잠재벡터를 뽑도록 훈련된 것이라, "생각 읽기"라기보다 "훈련된 서명 해독"에 가깝다.
- **Ask HN: Who is hiring? (December 2026)** ([231 points](https://news.ycombinator.com/item?id=50716606), 268 comments) — 매달 올라오는 그 스레드. 여전히 인터넷에서 신호가 가장 센 구인판.
- **All software sucks (2007)** ([213 points](https://news.ycombinator.com/item?id=50745164), 261 comments) — cat-v 인용 페이지가 다시 떴다. 정서는 맞고 분류는 의심스럽다: "덜 해로운 대안" 칼럼이 JSON 옆에 `ndb(6)`을 놓고 진지하게 받아들이길 기대한다.
- **Personal Finance in Claude** ([201 points](https://news.ycombinator.com/item?id=50754549), 198 comments) — 읽기 전용 은행·카드 연결이고, 미국의 Pro/Max/Ultra에 베타로 풀린다. 광고 없고, 협찬 추천 없고, 앤트로픽 브랜드 신용카드도 없다. 스레드가 내놓은 대안이 제품보다 낫다: Beancount로 하는 평문 회계 — 모델은 파서와 쿼리만 쓰고, 가리지 않은 장부는 절대 못 본다.

## 아직 페이지에 남아 있는 글

| Story | Last | Dec 4 |
| --- | --- | --- |
| [NSA, 포스트퀀텀 암호로 즉시 전환하라고 권고](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation) | 2,690 (12-03) | 2,752 (+62) |
| [워런 버핏 별세](https://www.cnbc.com/2026/12/01/warren-buffett-dies-at-age-96.html) | 2,102 (12-03) | 2,110 (+8) |
| [아마존 Ergo: 빠르고 값싼 오픈 웨이트 모델](https://www.aboutamazon.com/amazon-ergo) | 1,812 (12-03) | 1,824 (+12) |
| [암 치료법 얘기 좀 그만했으면 좋겠다](https://www.science.org/content/blog-post/stop-it-just-stop-it) | 1,185 (12-03) | 1,285 (+100) |
| [NSA 권고문, 어떻게 봐야 하나](https://words.filippo.io/nsa-advisory) | 1,107 (12-03) | 1,146 (+39) |
| [클로드가 ML 관련 프로젝트/작업을 방해한다는 제보들](https://www.reddit.com/r/ClaudeCode/comments/1y73h5x/claude_isnt_just_refusing_ml_work_anymore_people) | 1,112 (12-02) | 1,121 (+9) |
| [이렇게 말하는 사람은 믿지 마라](https://www.honest-broker.com/p/dont-trust-people-who-talk-like-this) | 1,049 (12-03) | 1,080 (+31) |
| [Rex, 이제 누구나 쓸 수 있다](https://www.superlogical.com/updates/rex-available-to-everyone) | 392 (12-03) | 1,052 (+660) |
| [포스트퀀텀 WireGuard, WireGuard v2, 진행 중인 AI 발견들](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html) | 977 (12-03) | 992 (+15) |
| [Prelude 9B, 유럽 오픈 모델](https://openeurollm.eu/blog/prelude-announcement) | 484 (12-03) | 957 (+473) |
| [Nvdriver: 엔비디아 GPU용 클린룸 오픈소스 러스트 리눅스 커널 드라이버](https://github.com/QuixiAI/nvdriver) | 945 (12-02) | 951 (+6) |
| [클라우드플레어, 2027년에 완전 포스트퀀텀 전환](https://blog.cloudflare.com/project-quantum-leap) | 661 (12-03) | 907 (+246) |
| [앤트로픽과 OpenAI는 비밀 내부 모델을 공개해야 한다](https://www.dwarkesh.com/p/no-internal-external-gap) | 839 (12-03) | 874 (+35) |
| [앤트로픽의 격자 암호 연구 결과에 대한 초기 평가](https://cirg.org/statements/1) | 807 (12-02) | 813 (+6) |
| [오픈 웨이트 모델은 얼마나 뒤처져 있나?](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) | 352 (12-03) | 793 (+441) |
| [크립토포컬립스](https://www.argmin.net/p/cryptopocalypse) | 774 (12-03) | 779 (+5) |
| [마이클 케인 별세](https://deadline.com/2026/12/michael-caine-dead-2-1237237066) | 754 (12-03) | 757 (+3) |
| [Advent of Code 2026](https://adventofcode.com) | 729 (12-03) | 735 (+6) |
| [Ty 1.0: 빠른 파이썬 타입 체커이자 언어 서버](https://astral.sh/blog/ty-1.0) | 722 (12-03) | 729 (+7) |
| [베스트바이, 4K UHD 디스크를 매장 진열대에 다시 올린다](https://www.mediaplaynews.com/the-odyssey-was-not-a-one-off-best-buy-putting-4k-uhd-discs-back-on-store-shelves) | 705 (12-02) | 714 (+9) |
| [프리랜스 웹 개발의 종말](https://marcarea.com/weblog/2026/11/04/ai-and-me) | 609 (12-03) | 624 (+15) |
| [필립 에마누엘 바이트만 별세](https://www.reddit.com/r/LocalLLaMA/comments/1y9gsrf/philip_emanuel_weidmann_developer_of_heretic) | 604 (12-02) | 611 (+7) |
| [CrowdGPT – 협업으로 훈련한 AI](https://www.crowdgpt.net) | 595 (12-02) | 598 (+3) |
| [CellGemma – 새 암 치료제 발견을 앞당기려 만든 모델](https://deepmind.google/models/gemma/cellgemma) | 574 (12-03) | 580 (+6) |
| [엔비디아, 스페이스X와 손잡고 데이터센터를 우주로](https://www.nextplatform.com/compute/2026/12/02/nvidia-partners-with-spacex-to-launch-datacenters-into-space/5313880) | 551 (12-03) | 565 (+14) |
| [앤트로픽의 암호분석 결과: 논문 제목 유출](https://scottaaronson.blog/?p=10405) | 559 (12-02) | 564 (+5) |
| [Hetzner 추론 API](https://www.hetzner.com/ai/inference-api) | 556 (12-02) | 563 (+7) |
| [MiniMax-M4, 오픈 웨이트 네이티브 멀티모달 MoE 모델](https://github.com/MiniMax-AI/MiniMax-M4) | 325 (12-03) | 558 (+233) |
| [우리는 프런티어의 속도를 조절해야 한다, 2부](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) | 543 (12-01) | 553 (+10) |
| [AI를 활용한 공격에 관한, 가상의 그리고 단순화된 기록](https://ai-killchain.airwars.org) | 524 (12-03) | 546 (+22) |
| [목표는 안 통한다. 가치에 기대라](https://adam.ci/train/goals-do-not-work) | 545 (12-03) | 546 (+1) |
| [바이어의 'Feed a Bee' 캠페인, 꿀벌 보호 규제를 막는 데 동원됐다](https://www.grilled.media/feed-a-bee) | 445 (12-03) | 537 (+92) |
| [Gemini 4가 초기 가중치를 코드로 써준 LLM을 만들었다](https://weights-as-code.pages.dev) | 528 (12-01) | 534 (+6) |
| [밥의 회사](https://lucumr.pocoo.org/2026/11/28/bob) | 509 (12-02) | 516 (+7) |
| [앤트로픽이 한 해 가장 바쁜 주에 우리를 정지시켰다](https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year) | 506 (12-03) | 510 (+4) |
| ["AI"에 대한 반론](https://eugenrochko.com/robots) | 489 (12-03) | 497 (+8) |
| [Roc 0.1.0, 8년 만에](https://rtfeldman.com/roc-0.1.0) | 477 (12-01) | 485 (+8) |
| [코드로 만든 AI 일러스트가 이미지 모델 결과물보다 쓸모 있다](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations) | 460 (12-03) | 470 (+10) |
| [COBOL을 위한 Laravel](https://github.com/pihedy/laravel-cobol) | 301 (12-03) | 469 (+168) |
| [포스트퀀텀 암호 전환에 관한 공동 성명](https://openai.com/index/joint-statement-post-quantum-cryptography) | 455 (12-03) | 469 (+14) |
| [클로드 5분 프롬프트 캐시 vs GPT 30분 캐시](https://www.requesty.ai/blog/claude-5-minute-prompt-cache) | 453 (12-02) | 462 (+9) |
| [에이전트 하네스 시각 가이드](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses) | 448 (12-02) | 456 (+8) |
| [씁쓸한 교훈이 네 AI 공장을 먹어치웠다](https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory) | 412 (12-03) | 441 (+29) |

이름 붙일 만한 급등주: Rex는 대기 명단을 전부 열고 392에서 1,052로 갔다 — 서버로 만든 터미널이라는 아키텍처 결정은 본전을 뽑는 데 1년이 걸리고 당연해지는 데 하루가 걸리는 종류다. Prelude 9B는 484에서 957로 두 배. 모델이 받을 만한 값보다 크고, 체크포인트와 훈련 로그까지 공개한 진짜 오픈 유럽 릴리스에 딱 기대할 만한 값이기도 하다. Raschka의 오픈 웨이트 격차 글은 352에서 793. MiniMax M4는 "곧 가중치를 공개하겠다"는 README 하나로 233점을 벌었다. 클라우드플레어의 양자 계획은 비교 대상이 될 날짜가 생겼다는 이유로 하루에 246점을 얻었다.

## 스루라인

이번 주에 세 가지 일이 있었는데, 서로 말이 안 맞는다.

**암호 얘기는 분석에서 조달로 넘어갔다. 아무도 공개하지 않은 증거 위에서.** 크롬은 날짜를 못 박았고, Tailscale은 내놨고, 클라우드플레어는 약속했고, HAProxy는 체커를 배포했다. 반면 인과 주장은 알고리즘 이름 하나 없는 권고문, "놀랍지도 않네"라는 링크드인 글 하나, 그리고 브루스 슈나이어가 "세부는 모른다"고 명시하면서 퍼 나른 블루스카이발 루머 체인에 얹혀 있다. 보안은 원래 이렇게 굴러간다 — 논문이 나오기 전에 움직인다. 기다리는 비용은 탈취되는 트래픽으로 청구되니까. 그러면서 동시에 독자가 검증할 수 없는 2,752점짜리 기사가 나오는 방식이기도 하다. 이번 주에 문서로 확인된 ECC 실패는 하나, 개인키가 `4`였던 CA다. 둘 다 사실이다: 마이그레이션은 아마 맞고, 근거는 지금 분위기다.

**AI 자금 이야기는 신용 이야기로 바뀌었고, 닫힌 건 신용 창구다.** OpenAI는 라운드를 줄였는데도 여전히 클로징을 못 한다. 앤트로픽은 원하지 않던 밸류에이션으로 상장했다. 엔비디아 CEO는 상원 위원회에서 한나절 얻어맞았다. 취업 공고를 모은 팬사이트 지수는 값싼 돈이 멈춘 2022년 말과 똑같은 변곡점을 보여준다. 이번 주의 흥미로운 문장은 "버블이 터진다"가 아니다. 토큰 수요는 늘면서 매출은 목표를 밑돌 수 있고, 그 두 사실이 한동안 공존할 수 있다는 것 — 사는 쪽이 파는 쪽이기도 하니까.

**쓸모 있는 산출물은 전부 비용과 통제에 관한 것이었다.** Qwen4-35B-A3B는 전작보다 나쁜 모델인데도 백만 번은 다운로드될 거다. 사람들이 가진 하드웨어에서 돌아가니까. GPU 한 장에 748B를 올린 DeepSeek-V4.1-Flash는 램 대역폭 자랑이고, 중요한 숫자는 초당 78 토큰이 아니라 468 GiB다. 열 시간 늦게 울리는 예산 알림은 모니터링과 상한선의 차이를 알려주는 76,000달러짜리 교훈이다. 네 SSN을 추적 픽셀로 흘려보내는 은행 양식도 같은 교훈을 다른 음역으로 들려준다.

AI가 과대평가인지 과소평가인지 따지던 글들은, 이번만큼은 프런트페이지에서 가장 재미없는 물건이었다. 1년 뒤에도 중요할 모든 것은 청구서, 한도, 날짜에 관한 것이었다.
