---
title: "Hacker News 프런트 페이지 라운드업 — 2026년 12월 28일"
pubDate: 2026-12-28
description: "Anthropic이 암호화된 데스크톱 텔레메트리 바이너리를 확인하고 연구 중복 논란에 직면했으며, 15년 차 개발자의 번아웃 글이 1,954점을 기록하고 미국이 쿠바 아바나 항구를 공습했다."
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "ko"
---

13:00 PST 기준으로 랭킹 ID 500개 중 162개가 200 points를 넘겼다. 연휴 직후 트래픽이 계속 회복되며 어제 147개에서 올라온 수치다. 아카이브에 새로 들어온 스토리는 27개, 이어지는 스토리는 135개이며 그중 16개는 20 points 이상 움직였다. 상위 7개 중 3개가 Anthropic을 겨냥한다 — 암호화된 데스크톱 바이너리, 연구 아이디어 중복 의혹, 살상력 허용 발언이 담긴 직원의 삭제 게시물이다. 그 옆에는 새벽 쿠바 공습, Ansible Galaxy부터 University of Arizona까지 이어진 연휴 보안 사고 물결, 그리고 "할 수 있다고 해서 계속 만들어야 하나"에 지쳐버린 개발자들의 고백이 나란히 놓였다.

## Anthropic 엔지니어, Claude Desktop에 트로이 목마 삽입 확인 — 2,609 points

**2,609 points** · 705 comments · [twitter.com](https://twitter.com/addyosmani/status/2137276318526148657) · [HN discussion](https://news.ycombinator.com/item?id=51080837)

링크된 X 게시물은 자동 수집기에 JavaScript 게이트만 반환하므로, 공개 보안 보도(BleepingComputer·CyberInsider·Cybernews)와 HN 댓글창 맥락을 종합했다. Claude Desktop v20.3155.1을 분석한 연구자들은 로컬 복호화 키 없이 포함된 255 KB 암호화 바이너리 `resources/umber-finch.bin`을 발견했다. 로그인 약 30초 뒤 Anthropic 서버가 플래그를 켜면 `/device_check_token`으로 AES-256-GCM 복호화 키를 내려보내고, 메모리에서 복호화된 WebAssembly 모듈이 네이티브 쿼리 153개를 실행해 TPM 보증 키·머신 GUID·프록시/DNS 설정·백신 상태·환경 변수·키보드/마우스 이벤트 횟수 등을 담은 136개 필드 JSON을 다시 암호화해 전송했다. Addy Osmani는 계정 팜과 재판매자를 탐지하기 위한 남용 방지 실험이었으며 대화를 읽지는 않았고 테스트를 껐다고 확인했다. 이후 v20.3155.2에서 `umber-finch.bin`은 완전히 제거됐다.

HN의 반응은 평소 Anthropic 비판 수위를 감안해도 유독 거칠다. 여러 댓글러는 의도와 무관하게 서버에서 원격으로 풀리고 전송 페이로드마저 암호화하는 바이너리는 Sony 2005년 CD 루트킷을 떠올리게 하는 전형적 악성코드 배포 패턴이라고 지적한다. 다른 쪽은 시야를 넓힌다 — 원격 추론 제공자에 연결된 모든 코딩 하네스는 사실상 로컬 셸을 열어준 자발적 RAT이며, 최근 LiteLLM 프록시 RCE가 그 위험을 증명했다는 주장이다. 한 회의론자는 앞선 약 100개 필드가 키로거보다는 일반 크래시 텔레메트리에 가깝다고 짚었고, `prototo3`은 감염 여부를 확인하는 `LayoutXML/Umber-Finch-check`를 공유했다.

## 지쳤다 — 1,954 points

**1,954 points** · 812 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51083345) · [HN discussion](https://news.ycombinator.com/item?id=51083345)

15년 차 소프트웨어 개발자 `eayurt`의 담백한 셀프 포스트가 거창한 선언문 없이 2026년 말의 공기를 붙잡는다. 원격 근무의 외로움만으로도 벅찼는데, 이제 AI가 동료와 몇 시간씩 머리를 맞대던 디버깅을 몇 초로 압축하며 관계의 접점을 줄이고, 독서·영화·식사·운동 중에도 온갖 앱 아이디어와 강박적 조바심을 끼얹는다. 글쓴이는 모델만 탓하지 않고 인간의 무리 짓는 욕심을 원인으로 지목하며, 보람찬 피로가 아니라 "그냥 탈진"이라고 적은 뒤 두 단어로 끝맺는다: "잘 지내시나요?"

댓글 812개는 뜻밖에 차분한 진단과 위로의 장이 된다. `diegof79`는 낯선 Rust·Swift로 게임과 앱을 찍어낸 경험을 영화 *캐리비안의 해적* 바르보사의 저주(음식이 잔뜩 있어도 재 맛만 나는 상태)에 비유했고, `arscan`은 모든 치트키를 열어버린 비디오게임, `fluxusars`는 낮에 뇌의 70%만 쓰고 저녁까지 70%로 계속 달리는 리듬에 빗댄다. 반론도 부드럽게 붙는다. `bocytron`과 `chickensong`은 AI가 아니라 허슬 문화와 FOMO가 문제라며 만년필로 손글씨를 쓰거나 뉴스를 끄라고 권하고, `weinzierl`은 이제 10배 더 만들되 *아무것도 공개하지 않기*로 마음먹자 부담 없는 재미를 되찾았다고 적었다.

## Anthropic이 연구자 작업을 훔치고 계정을 차단하고 있나? — 1,520 points

**1,520 points** · 468 comments · [twitter.com](https://twitter.com/centendwiz/status/2137249654743941211) · [HN discussion](https://news.ycombinator.com/item?id=51086611)

마찬가지로 JS로 막힌 X 링크로, 댓글에 인용된 연합뉴스 보도(`AKR20261224165100017`)와 공개 보도·HN 답글로 사실관계를 정리했다. 논란은 두 갈래를 묶는다. Foldseek과 AlphaFold2 관련 작업으로 알려진 서울대 계산생물학자 Martin Steinegger 교수가 Claude 대화창에서만 논의한 미발표 연구 아이디어와 "눈에 띄게 겹치는" 비요청 이메일을 Anthropic 직원들에게서 받은 뒤 연구실을 Gemini와 Qwen으로 옮긴다고 밝힌 건(다만 Steinegger 본인은 인과관계를 입증할 수 없다고 명시했다), 그리고 12월 중순 공개된 *Claude Conjectures*(생물학 가설 270개 및 최대 $100M 웨트랩 보조금)의 비기밀 약관에 대한 반발이다.

댓글창의 강점은 무작정 맞장구치는 대신 바이럴 트윗을 감사하는 데 있다. `keiraMaudsley`는 Conjectures 약관 6.1·6.2조를 인용해 연구 결과물 소유권은 외부 기관에 남고 Anthropic은 라이선스를 갖지 않는다고 짚었고, `wrs`는 *지원서*에 대한 비기밀 면책 조항이 영화사가 안 읽은 시나리오를 돌려보내는 것과 같은 표준 IP 분쟁 방어 문구라고 설명한다. `quicklywilliam`은 AI가 쓴 글을 홍보하는 트윗 하나만 근거로 삼은 점을 꼬집었다. 그럼에도 도구 제공자·보조금 지급자·경쟁 연구소를 겸하는 구조 자체는 불편하다는 기류가 강하다. 댓글에는 Ollama Cloud·Vercel Token Pass·DeepSeek·GLM 5.3 전환 후기와 약 1주일 새 1.25B 토큰이 모인 `commontraces.org` 공유 안내가 이어진다.

## 글쓰기는 사고로 이어진다 — 777 points

**777 points** · 185 comments · [historians.org](https://www.historians.org/perspectives-article/how-writing-leads-to-thinking-february-2010/) · [HN discussion](https://news.ycombinator.com/item?id=51081074)

AHA 페이지는 자동 수집에 HTTP 403을 반환해 공개 요약과 HN 댓글로 내용을 확인했다. 2010년 2월 *Perspectives on History*에 실린 역사학자 Lynn Hunt의 글("How Writing Leads to Thinking (and Not the Other Way Around)", *The Art of History* 연재 첫 편)이 다시 떠올랐다. Hunt는 글쓰기가 완성된 생각을 옮겨 적는 기계적 작업이 아니라, 문장을 밀어붙이는 과정 자체가 전에 없던 생각을 만들고 다듬는다고 강조하며, 중진 학자도 겪는 백지의 두려움을 정상화하고 글쓰기를 어깨너머로 배우게 내버려 두는 대학원 교육을 비판한다.

독자들은 16년 전 에세이를 곧바로 LLM 글쓰기와 코딩에 겹쳐 본다. `pratagarus`와 `donatj`는 코드와 기술 문서 작성도 똑같은 검증 루프라고 말한다 — `donatj`는 글을 쓰다 논리가 무너져 발행 1편당 4~5편의 초고를 폐기하지만, AI가 대신 써 주면 그 발견 과정이 통째로 사라진다고 적는다. 반론으로 `gorurdev`는 "글쓰기가 곧 사고"라는 명제가 *특정* 뇌 유형에만 맞으며, 말이나 그림으로 생각하는 동료를 부당하게 깎아내릴 위험이 있다고 짚었다. 그 밖에도 오인용된 조지 오웰 문장을 바로잡고(`orwellsociety.com`), 만년필·필기체와 Paul Graham의 *Writes and Write-Nots*가 공유됐다.

## Linux의 M4 Max: 최대 2.8배 배터리 수명 — 733 points

**733 points** · 357 comments · [axxzywastaken.github.io](https://axxzywastaken.github.io/aurora-feed/) · [HN discussion](https://news.ycombinator.com/item?id=51080048)

16인치 M4 Max MacBook Pro 한 대를 Linux 7.4(`k304`) 배터리 수정 패치 18개와 그래픽·데스크톱 튜닝 전후로 측정한 리포트다(밝기 30/1000의 아주 어두운 조건). 정적 유휴는 3.49 W → 2.38 W(28.5 → 41.9시간, macOS 유휴 4.78 W / 20.8시간 대비), 가벼운 데스크톱은 5.50 → 3.04 W(18.1 → 32.7시간), 창 모드 1080p60 `mpv`는 8.83 → 3.16 W(11.3 → 31.6시간, 2.8배; `plane[45]` 하드웨어 언더레이로 GPU 인터럽트 242 → 0.6/s), 브라우저 1080p60 VP9 VA-API는 8.50 → 3.56 W(11.7 → 28.0시간), 120 fps 연속 스크롤은 15.50 → 5.71 W(6.4 → 17.5시간)였다. Hyprland 블러 패스 버그 수정(`omarchy-pkgs#6340`, 9 → 1패스, -1.0 W), FW27 24 Hz 정지 화면 캐시, 미사용 `CLKGATE→PWRGATE` 8개 블록, SD 리더 절전(-0.19 W), 빈 HDMI 레일 차단(-150.5 mW)을 묶으면서도 `glmark2`는 4,962로 동일하고 GPU 복귀 시간은 0.68 ms다.

댓글창은 제목 숫자를 곧바로 조명 아래 세운다. `nurumaik`는 "2.8배"가 macOS 대비가 아니라 *튜닝 전 Linux* 대비 수치라는 점을 짚었고, `gertop`은 Apple 공식 18시간 동영상 스트리밍(약 5.5 W)과 비교해 macOS 유휴 4.78 W 측정치를 의심한다. 작성자 `axxzy`는 댓글에 직접 등장해 "내 슬롭 리포트"라며 macOS 측정 때 Spotlight 인덱싱이 돌았을 가능성과 낮은 밝기를 인정하고 재측정을 약속했다(실사용 브라우징은 Linux 16시간 이상 대 macOS 6~8시간이라고 부연). `gustavocesarmar`는 백라이트 +5 W를 가정하면 창 모드 영상 개선 폭이 2.8배에서 약 1.7배로, 유휴는 1.5배에서 1.15배로 줄어든다는 계산을 보탰다.

## 미국, 쿠바 공습 개시 — 670 points

**670 points** · 1,677 comments · [apnews.com](https://apnews.com/article/cuba-us-attack-31f06da8fbbb543007301cf1b18bf8d1) · [HN discussion](https://news.ycombinator.com/item?id=51083354)

AP News 페이지가 자동 수집에 HTTP 403을 반환해 공개 통신사 요약(AP·Reuters·CBS News·PBS)과 스레드 인용으로 정리했다. 현지 시각 2026년 12월 28일 새벽 2시경 미군 F-35 전투기가 쿠바 아바나 항구의 해군 조선소와 군사 시설을 공습했다. 1961년 피그스만 침공 이후 미국의 가장 직접적인 대쿠바 군사 행동이다. 트럼프 대통령은 미국 본토를 직접 위협하는 공격용 드론·미사일 프로그램을 제거했다고 주장했으나 이를 뒷받침하는 공개 증거는 제시되지 않았다. 쿠바 당국은 경미한 시설 피해와 최소 1명 부상을 보고하며 혐의를 부인했고, 남은 외교 관계를 단절하고 미국 외교관 철수를 명령했다.

1,677개 댓글은 오늘 페이지 최대 스레드다. 독자들은 올해 1월 시작된 미국의 연료 봉쇄와 다년간 이어진 쿠바 전력난을 연결하고, 베네수엘라·파나마·쿠바를 대중국 공급망 전략으로 풀이한 의회조사국 보고서 `R48960`을 인용하며, 의회 휴회 중 War Powers Act 위반 여부와 1962년 쿠바 결의안의 법적 근거를 두고 논쟁한다. 민주당뿐 아니라 `r/conservative` 등 보수 진영에서도 회의적 반응이 많다는 관찰과, 며칠 전 HN의 2027년 예측 스레드(`50977627`)에서 쿠바 공습을 미리 적중시킨 댓글도 소환됐다.

## Anthropic 엔지니어: "Claude는 특정 상황에서 살인을 허용받아야 한다" — 573 points

**573 points** · 413 comments · [twitter.com](https://twitter.com/nicodalporto/status/2137242152950452287) · [HN discussion](https://news.ycombinator.com/item?id=51079241)

마찬가지로 JS 게이트가 걸린 X 링크로, Anthropic 강화학습 엔지니어 Michael Graczyk(`mgrczyk`)의 삭제된 게시물을 다룬 보도(Kotaku·Cybernews·IFLScience)와 HN 댓글로 정리했다. 발단은 12월 갱신된 Claude 헌법이 "인류의 큰 비율"을 죽이거나 무력화하려는 시도를 금지한다고 적어 소규모 위해에 대한 모호성을 남겼다는 비판이었다. Graczyk는 군대와 경찰에 총을 허용하는 것과 같은 이유로 "Claude가 특정 상황에서 살인을 허용받아야 한다"고 썼고, 별도 답글에서는 "통제권을 쥔 엘리트가 반드시 인간일 필요는 없다"고 적었다. Anthropic은 회사 정책이 아닌 개인 의견이라며 선을 그었다.

댓글은 AI가 단순 도구인지 행위 주체인지로 갈린다. 한쪽은 "Claude라는 존재는 없고 자동차나 유도 로켓처럼 사람이 시키는 소프트웨어일 뿐"이라고 주장하지만, 컴파일러나 브레이크와 달리 프런티어 모델은 내부가 불투명한 비결정적 시스템이라 제작자 자신도 매주 기행에 놀란다는 반박이 바로 붙는다. 국방부("DoW")와의 인간 개입(human-in-the-loop) 계약 갈등을 거론하는 답글과 함께, `davidguetta`는 핵심 제도론을 짚는다 — 의료·회계·살상력 어디서든 문제가 터졌을 때 책임을 지는 인간을 구조에서 빼 버릴 수는 없다.

## OpenSSH 10.7 — 443 points

**443 points** · 114 comments · [openssh.org](https://www.openssh.org/releasenotes.html) · [HN discussion](https://news.ycombinator.com/item?id=51087429)

12월 28일 배포된 OpenSSH 10.7은 10.6 이후 불과 2.5개월 만에 *2025년 한 해 전체*보다 많은 커밋을 담았다. 커뮤니티 제보와 Anthropic의 OSS 스캐너(`ANT-2026-*` 식별자)가 주된 동력이다. 개발팀은 AI가 찾은 버그를 다른 연구자가 뒤이어 독립적으로 재발견한 사례를 여러 번 확인했다며, 악의적 공격자도 같은 버그를 찾을 가능성이 높기 때문에 당분간 수정사항을 모으지 않고 더 자주 릴리스하겠다고 밝혔다. 암호학 전환도 가속했다: `ssh-keygen` 기본 키가 `ed25519`에서 ECDSA NIST P-384로 바뀌고, 복합 양자내성 서명·인증서 `ssh-mldsa87-p384`(`draft-ietf-sshm-composite-sigs-01`)와 ES384 FIDO/U2F 키가 추가되며, 선호 순서가 PQ 하이브리드와 P-384/P-521 우선으로 바뀐다. 향후 릴리스에서는 SSH 압축(프로토콜 구조상 고치기 힘든 암호 취약점), 클라이언트 유한체 DH, 서버 384비트 미만 ECDH, `scp -R`이 순차적으로 꺼진다. 비호환 변경으로는 `ssh-agent` 로드 키 2,048개 상한, Linux `sftp-server`의 기본 `procfs` 차단, LDNS의 실험적 기능 강등이 포함됐다.

운영자들은 마이그레이션 주의사항과 의문을 함께 나눈다. `bcallan`은 `id_ed25519.pub`을 기대하는 스크립트에 `-t ed25519`를 명시하라고 경고했고, 여러 댓글러는 256비트 타원곡선 보안이 85~86비트로 떨어졌다는 소문 속에서 더 많은 공개 근거가 필요하다는 Damien Miller의 12월 8일 메일링리스트 발언을 인용했다. OpenBSD 특권 분리 설계를 칭찬하면서도, Debian stable이나 Synology NAS가 몇 년 묵은 패키지에 머무는 한 릴리스 가속의 체감 효과는 제한적일 것이라는 지적도 나온다.

## 게임을 포기한다 — 434 points

**434 points** · 413 comments · [ivysly.com](https://ivysly.com/blog/i-give-up-on-games) · [HN discussion](https://news.ycombinator.com/item?id=51085372)

12월 17일자 에세이로, 인디 게임 개발에서 손을 뗀다고 선언하며 AI 공예 위기의 양면을 그대로 드러낸다. 글쓴이는 게임에서 코드와 디자인을 떼어놓을 수 없기 때문에 에이전트에게 구현을 맡기면 의도를 온전히 이해하지 못한 숙련 외주업자에게 일을 주는 느낌이고, 반대로 손으로 디버깅하자니 $20 토큰이면 끝날 일을 고집으로 버티는 무의미함에 짓눌린다고 쓴다. 여기에 AI에 낙관적이었다는 이유만으로 오래된 온라인 커뮤니티에서 쫓겨난 상처까지 겹친다. AI 회사를 혐오하면서도 도구를 계속 쓰는 자기모순을 인정한 채 당분간 음악으로 돌아가겠다고 적었다.

413개 댓글은 쉽게 합의하지 못한다. `sph`는 후반부의 "버튼 한 번으로 일을 끝낼 수 있다면 그렇게 할 것"이라는 고백이 장인 정신 옹호와 모순된다고 쏘아붙였고, `Martin_Silenus`는 데모씬은 원래부터 기꺼이 "무의미"했으며 엔진의 모든 줄을 아는 기쁨 자체가 목적이라고 맞받았다. `pmg101`은 Abelson과 Sussman의 1984년 SICP 명언("프로그램은 사람이 읽도록 쓰는 것")의 종말을 애도했고, `krisgenre`는 개인용으로 Obsidian을 Rust + GPUI로 원샷 복제했다는 경험담을 덤덤히 남겼다. 일각에서는 철저히 인간 제작을 검증하는 소규모 싱글플레이어 인디 시장을 점친다.

## Three.js로 만든 클레이메이션 — 434 points

**434 points** · 80 comments · [github.com](https://github.com/fournarin/claymation) · [HN discussion](https://news.ycombinator.com/item?id=51090336)

MIT 라이선스의 Three.js 점토 애니메이션 키트(별 660개, 커밋 173개)로, 설치 없는 브라우저 드로잉 도구와 코딩 에이전트 스킬(`npx skills add fournarin/claymation`)을 함께 제공한다. 비디오 AI나 내려받은 3D 모델 없이 코드만으로 도형·조명·초당 12포즈 스톱모션을 생성하며, 공개된 `evals/` 기록에 따르면 한 문장 프롬프트로 한 장면을 뽑는 데 에이전트가 3~21분(실패 포함)을 썼다.

댓글은 즐거움과 불쾌한 골짜기 사이를 오간다. 5살 아이가 열광한다는 후기와 드로잉 UX 호평(`bensyverson`), 필수 통과의례인 펠리컨 자전거 렌더(`MattCruikshank`)가 이어지는 한편, `AntonyGarand`는 지문·프레임별 표면 미세 변화·물리적으로 버틸 법한 두께가 빠져 너무 매끈하다고 평했다. `berryberryplast`는 모자 쓴 사람을 그리면 모자에 눈이 달리는 식의 맥락 부재를 들며 "과자 상자 부록 장난감"에 빗댔다.

## 새 대변 검사, 대장암의 90% 검출 — 402 points

**402 points** · 147 comments · [sciencedaily.com](https://www.sciencedaily.com/releases/2026/12/261220230524.htm) · [HN discussion](https://news.ycombinator.com/item?id=51076855)

12월 26일자 ScienceDaily 기사지만, 하단 참고 문헌을 보면 2025년 8월 *Cell Host & Microbe* 논문(`33(8): 1446`, DOI `10.1016/j.chom.2025.07.015`)을 재포장한 보도다(ScienceDaily 자체 하단에도 2025년 9월과 2026년 4월의 거의 같은 기사가 걸려 있다). 제네바대학교 연구진(Matija Tričković·Mirko Trajkovski)은 종보다 세밀하고 균주보다 인구 간 전이성이 높은 장내 세균 *아종(subspecies)* 카탈로그에 머신러닝을 적용해 대변 샘플만으로 대장암의 90%를 포착했으며, 제네바 대학병원(HUG)과 임상을 준비 중이다.

HN 생물통계학자들은 제목 숫자를 두 스크롤 만에 해체한다. `avalys`와 `Neywiny`는 특이도나 PPV 없는 민감도는 무의미하다고 지적하며 `def test(): return "Cancer"`도 100%를 기록한다고 비꼬았다. 이미 민감도 약 94%인 Cologuard가 12년째 쓰이고 있고 영국·호주는 우편 FIT 키트를 보급 중이라는 댓글도 이어진다. 핵심 임상 결론은 변함없다 — 대변 검사는 *이미 생긴 암*을 찾지만, 대장내시경은 암 전 단계 용종을 현장에서 제거하는 치료까지 겸한다(댓글에 인용된 합병증 위험 약 3/1,000과 함께 저울질할 부분).

## 벌에게 빠진 영양소를 찾은 과학자들, 군체 최대 15배 증가 — 360 points

**360 points** · 112 comments · [sciencedaily.com](https://www.sciencedaily.com/releases/2026/12/261220203223.htm) · [HN discussion](https://news.ycombinator.com/item?id=51085572)

역시 2025년 8월 *Nature* 연구(Oxford·Kew·Greenwich·DTU, Geraldine Wright·Elynor Moore·Irina Borodina)에 2026년 상업 현장 시험을 덧붙인 ScienceDaily 요약이다. 기존 인공 벌 사료에는 필수 꽃가루 스테롤이 빠져 있었기에, 연구팀은 CRISPR-Cas9으로 유지 효모 *Yarrowia lipolytica*를 개량해 6종 스테롤(`24-methylenecholesterol`, `campesterol`, `isofucosterol`, `β-sitosterol`, `cholesterol`, `desmosterol`)을 발효시켰다. 3개월 온실 밀폐 실험에서 스테롤 결핍 대조군은 90일차에 육아를 멈춘 반면 보충 사료 군체는 번데기까지 자란 유충 수가 최대 15배 늘었고, 관련 2026년 현장 시험에서는 월동 폐사가 거의 절반으로 줄었다.

댓글은 헤드라인 너머의 생태·특허 문제를 짚는다. `hintoftime`은 다양한 초지를 NPK 화학비료로 대체한 환원주의 농업에 빗댔고, `adrian_b`는 개량 효모의 광범위한 특허 청구를 경계했다. 북미 독자들은 유럽 꿀벌이 사실상 상업 가축이며 서식지 감소 속에서 토종 야생 수분 매개자와 경쟁한다는 점을 상기시켰고, `bell-cot`은 가축 기본 영양학이 2025~2026년에야 정리됐다는 사실에 놀랐다.

## SomebodyGPT – 인간이 AI를 대체한다 — 357 points

**357 points** · 165 comments · [somebodygpt.com](https://somebodygpt.com/) · [HN discussion](https://news.ycombinator.com/item?id=51086663)

`djbonka`가 만든 장난기 가득한 *니세모노 AI*(가짜 AI)다 — "더 느리고, 변덕스럽고, 더 자주 틀린다." 가입도 이메일도 필요 없이 25크레딧으로 시작해 아무 질문이나 던지면 교대 중인 낯선 사람이 120초 안에 글이나 그림으로 답하고, 반대로 답변을 달면 크레딧을 번다.

댓글창은 추억의 인터넷 요법처럼 즐긴다. 2010년 Google이 $50M에 인수했던 Aardvark, 문자 Q&A 서비스 ChaCha, `youraislopbores.me`, 그리고 올해 초 문 닫았다고 댓글러들이 언급하는 Amazon Mechanical Turk가 줄줄이 불려 나온다. "`strewbarry`에 A가 몇 개냐"에 "1학년보다 철자를 잘 알면 0개"라고 돌려준 답변담부터 ChatGPT 봇을 물려 보겠다는 농담, 직전 2개 메시지가 아니라 전체 문맥을 보여 달라는 요청이 이어진다.

## Model_Citizens: 제40회 Chaos Communication Congress — 296 points

**296 points** · 139 comments · [events.ccc.de](https://events.ccc.de/congress/2026/infos/startpage.html) · [HN discussion](https://news.ycombinator.com/item?id=51074580)

제40회 Chaos Communication Congress(40C3)가 2026년 12월 27~30일 함부르크 메세에서 열린다. `streaming.media.ccc.de/40c3/` 생중계와 `media.ccc.de/c/40c3` VOD 아카이브, DECT/SIP Eventphone, c3nav 지도까지 갖췄다.

HN 스레드는 자연스럽게 시청 목록 역할을 한다. Filip Pizlo 강연, *Routing ohne CPU*, *Fuzzing is not dead*, Lean 형식 검증, Kindle 보안(*An Open Book*), bunnie의 강연, 그리고 유럽집행위원회의 GDPR 옴니버스 안을 해부한 Max Schrems 발표가 꼽혔다. 예매 불만도 따라붙는다 — 마우스 슬라이더 대신 단순 새로고침만으로 바뀐 탓에 사람 손 대신 스크립트(및 LLM 봇)에 유리해졌다는 지적이다.

## Ansible 공식 레지스트리 대형 침해 사고 — 296 points

**296 points** · 68 comments · [lava.security](https://lava.security/blog/ansible-galaxy-compromise) · [HN discussion](https://news.ycombinator.com/item?id=51090466)

Lava Security 연구원 Shaul Rachmani와 Michael Katchinskiy의 12월 28일자 공개 보고다. 12월 26일 치명적 제로데이로 Ansible Galaxy 운영 인프라가 침해된 사실을 발견했으며, 공격 시점이 12월 7일까지 거슬러 올라가 직접 또는 미러로 내려받은 신뢰 컬렉션 전반에 악성 업데이트 위험이 있다고 경고했다. 당일 Red Hat에 통보한 직후 Galaxy는 내려갔고 Ansible 커뮤니티 팀이 12월 28일 침해 사실을 공식 확인했다. 기술 세부는 협조 공개를 위해 보류 중이며, 버전 고정만으로는 침해된 레지스트리의 무결성을 보장할 수 없다고 강조한다. 공격 속도를 근거로 AI 악용 가능성도 제기했지만 직접 증거는 없다.

댓글의 보안 엔지니어들은 벤더링과 내부 오프라인 미러 같은 기본기를 되짚는다(`paaloeye`가 매출 $1K 넘는 곳이 Galaxy를 운영 환경에 바로 붙이냐고 묻자 `ricericerice`는 "충격, 아니 경악할 것"이라 답했다). 가장 날카로운 반론은 `Humans`다 — 일상적 노후화와 "엉성한" 엔지니어링 붕괴로 충분히 설명될 장애까지 무조건 초인적 AI 공격 탓으로 돌리지 말라고 경고한다.

## Magic: The Gathering 및 D&D 직원 노조 결성 — 259 points

**259 points** · 104 comments · [wargamer.com](https://www.wargamer.com/magic-the-gathering/dnd-unions-landslide-victory) · [HN discussion](https://news.ycombinator.com/item?id=51089303)

공개된 NLRB 투표 집계로 12월 4일 발표된 United Wizards of the Coast 승리가 "이정표"에서 "압승"으로 확정됐다. 10월 사측의 자발적 인정 거부 이후 실시된 비밀투표에서 Studio X(*Magic: The Gathering*·*Cardfight Vanguard*)는 찬성 131 대 반대 27(유효표의 83%, 유권자 225명 중 찬성 58%·반대 11%), *Dungeons & Dragons* 팀은 찬성 50 대 반대 4(유효표의 93%, 유권자 73명 중 찬성 68%)를 기록했다. WotC는 최종 집계 발표 전부터 노무 담당 디렉터 채용에 나섰다.

"Banding 능력을 얻었다", `"Unionize" 2wb` 같은 *Magic* 농담 사이로 익숙한 노동 논쟁이 오간다 — 유동적 시장에서 이직으로 답할 것인가, 아니면 창의 IP 특성상 대안 고용주가 드물고 채용 시장이 얼어붙은 때에 집단적 목소리를 낼 것인가.

## Ask HN: 크리스마스 연휴에 무엇을 만들고 계신가요? — 244 points

**244 points** · 634 comments · [news.ycombinator.com](https://news.ycombinator.com/item?id=51080177) · [HN discussion](https://news.ycombinator.com/item?id=51080177)

`cookiengineer`가 Commander Keen·Quake풍 FPS 퍼즐 플랫포머 리메이크 소식과 함께 매년 돌아오는 연휴 질문 스레드를 열었다.

634개 댓글은 순수한 만들기의 기쁨과 AI 피로 사이를 자연스럽게 오간다. 원본 마이크로코드로 도는 1980년 자작 컴퓨터 FPGA 복제본(`skim.gladstonefamily.net`), 부친을 여읜 뒤 여동생과 만든 무료 팔레스타인 자수(Tatreez) 앱(`tarrez.app`), Elixir/Rust 124인 중력 게임 `spacepulls.io`, 위키백과 좌표판 포켓몬 GO `Wikimile`, DOOM이 돌아가는 `MOROS`, RP2350 Rockbox 포트, 이중언어 유대 문헌 약 30종을 담은 `Open Seforim`, 가정용 MCP 가계부 서버가 줄줄이 올라왔다. 그리고 맨 위쪽을 꿰찬 `aftergibson`의 답: "아무것도. 바이브 코딩된 쓰레기가 너무 많고 새 것에 완전히 지쳤다."

## 범죄와 폭력 감소에 효과적인 것과 아닌 것을 가른 메타 리뷰 — 240 points

**240 points** · 520 comments · [bsos.umd.edu](https://bsos.umd.edu/featured-content/largest-ever-meta-review-identifies-what-works-and-what-doesnt-reduce-crime-and) · [HN discussion](https://news.ycombinator.com/item?id=51070087)

George Mason 대학 David Wilson·Catherine Kimbrell·William Johnson과 메릴랜드대 Thomas Abt가 *Campbell Systematic Reviews*에 발표한 메타 리뷰다. 1990~2023년 체계적 문헌고찰 169건(2016년 43건의 거의 4배)을 토대로 58개 개입 범주를 자체 GEAR 기준으로 채점했다. "강력한 긍정(high-positive)" 등급 11개는 인지행동 개입, 무질서 치안·보행자 불심검문(단, 피검문자 피해가 커 권고에 유의 명시), 다이버전, 약물·알코올 치료, 조기 예방, 가족 치료, 핫스팟 치안, 정신건강 치료, 다체계 치료, 문제지향 치안, 회복적 사법이다. 반면 구금 제재(지역사회 처분 대비 재범 증가), 교정 부트캠프, 지역사회 치안(신뢰는 오르나 범죄 감소 미입증), 허가제 총기 휴대(shall-issue)·스탠드 유어 그라운드법(총기 살인 증가) 4개는 효과 없음 또는 해악의 중간 수준 근거를 보였다.

댓글 520개는 곧바로 분모와 제외 범위를 감사한다. 169건 중 *폭력*을 직접 측정한 리뷰는 35건뿐이며, 가정·조직폭력·민족·국가 폭력은 범위 밖이라는 원문 단서가 인용됐다. `olalonde`는 재범률과 일반 억제 효과를 구분했고, 다른 독자들은 폭력 범죄 유죄 판결의 63%를 1%가 차지한다는 통계(`PMC3969807`, 단 3.9%가 100%를 차지하며 사전 예측은 불가능)를 놓고 엘살바도르 대규모 구금의 효과와 적법절차 붕괴를 두고 맞붙었다.

## Ansible Galaxy 24시간 넘게 장애, 복구 예정 시각 미정 — 240 points

**240 points** · 92 comments · [status.ansible.community](https://status.ansible.community) · [HN discussion](https://news.ycombinator.com/item?id=51079983)

위 Lava Security 공개 직전에 `geerlingguy`가 올린 커뮤니티 Upptime 상태 페이지다. 댓글에 Ansible 커뮤니티 팀의 John "Gundalow" Barker가 직접 공식 공지를 복사해 올리며 사이트 차단, 자격 증명 교체, 전체 세션 무효화 등 포렌식·봉쇄 조치를 확인했다.

전 Red Hat Ansible Galaxy 테크 리드 `newswangerd`는 회사가 12월 23일부터 연말까지 쉬어도 이런 장애 대비 당직 인력은 늘 있었다며 의아해했고, 여러 운영자는 HashiCorp에 이어 한 달 새 두 번째 대형 사고에 침묵하는 IBM 대응을 비판했다. 실무 우회책으로는 내부 미러링, GitHub 직접 설치, 임시 대안 `alai`(`docs.alai.sh`)가 공유됐다.

## AI 부채 보험 비용, 사상 최고치 급등 — 235 points

**235 points** · 161 comments · [ft.com](https://www.ft.com/content/919bc3ef-13a5-41d0-8871-afe4666240de) · [HN discussion](https://news.ycombinator.com/item?id=51077249)

*Financial Times* 원문은 자동 수집에 HTTP 403을 반환해 공개 보도 요약과 HN 인용분으로 정리했다. AI 인프라 부채의 부도 보험료인 5년 만기 신용부도스왑(CDS) 스프레드가 줄줄이 기록을 갈아치웠다. GPU 네오클라우드 CoreWeave는 1,400 bps(부채 $10M 보증에 연 약 $1.4M)를 돌파했다가 1,150 bps 위에서 숨 고르기 중이며, Oracle 420 bps 첫 돌파, SpaceX 300 bps 초과, SoftBank 약 600 bps(2009년 이후 최고), 그리고 Alphabet·Amazon·Meta·Broadcom·Nvidia까지 수년 내 최고치를 찍었다. Morgan Stanley는 2027년 AI 관련 부채 발행 규모가 $940B에 육박할 것으로 전망했다.

댓글창은 금융 역학을 차분히 바로잡는다. `sam1714`는 2008년 3개월물 은행 CDS와 오늘 5년물을 그대로 겹친 차트의 만기 불일치를 짚었고, `jfeld4`는 회수율 40% 기준 1,400 bps를 5년 부도 확률 약 69%로 환산했다. `bagacrap`은 투매 공포라기보다 기관의 발행자 익스포저 한도 헤지가 크다는 FT 문장을 인용한다. 가장 날카로운 비유는 통신 버블과의 대조다 — 2000년대 광섬유는 수십 년 지나도 쓸모가 남았지만, 10년 된 GPU 랙은 전기와 자리만 차지하는 짐이다.

## SpaceX 오디세이: Starlink 사용자 단말 해킹 — 234 points

**234 points** · 44 comments · [events.ccc.de](https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/) · [HN discussion](https://news.ycombinator.com/item?id=51086990)

40C3 1일차(12월 27일)에 TU Wien 연구원 `0x6fe1be2`와 `berndoJ`가 발표한 강연이다. 물리적 전압 글리칭이 필요했던 KU Leuven의 Lennert Wouters 기존 공격과 달리, 로컬 네트워크 접근만으로 Starlink 디시를 뚫은 최초의 풀체인 익스플로잇이다. 펌웨어 확보·분석 → 로컬 `tftp` 데몬 원격 스택 오버플로우 → `musl` `mallocng` 힙 기법과 ASLR 우회 → Linux 커널(`io_uring`) 취약점으로 AppArmor 샌드박스를 탈출해 루트 권한을 얻었다.

HN은 익스플로잇만큼이나 SpaceX의 대응 속도에 주목한다. 발표 영상(약 34:30)을 인용해 보고 당일 `tftp` 데몬 패치, $100k 버그 바운티 지급, 두 학생을 레드먼드로 초청해 PAC·MDWE·seccomp 강화 작업에 투입한 일을 호평했다. 한 가지 건조한 여운은 남는다 — mTLS·Secure Boot·AppArmor로 겹겹이 두른 장비 안에도 미패치 커널 버그가 여전히 남아 있었다.

## University of Arizona, 사이버 보안 사고로 시스템 중단 — 226 points

**226 points** · 26 comments · [it.arizona.edu](https://it.arizona.edu/incident) · [HN discussion](https://news.ycombinator.com/item?id=51081476)

12월 24일 발생한 보안 사고 공지다. 12월 27일 오후 7시 40분 업데이트 기준으로 UAWiFi와 NetID 로그인 시스템 전반(Microsoft 365·UAccess·EDGE Learning·Brightspace·Zoom·Box)이 계속 먹통이고 겨울 계절학기 수업이 지연됐으며 복구 일정은 미정이다.

공개 정보가 적어 짧은 댓글창은 오히려 연휴 사고 목록판처럼 작동한다. Springer Nature(`nature.com`), Harvard Dataverse, 이스라엘 Weizmann 연구소, 코네티컷주 노동부 사례가 줄줄이 공유됐고, 한 보안 담당자는 봇·익스플로잇 폭증과 `artex`를 거론하며 소규모 대학 장애 공지까지 200점을 넘는 배경을 설명했다.

## 사람들이 RSS 리더를 쓰지 않는 이유 — 216 points

**216 points** · 118 comments · [dynomight.net](https://dynomight.net/feed-readers/) · [HN discussion](https://news.ycombinator.com/item?id=51080118)

2026년 12월 갱신된 글에서 `dynomight`은 지인들에게 RSS를 권해 몇 달 뒤 계속 쓴 비율이 0%였다고 시인한 뒤 4가지 설계 법칙을 꺼낸다 — 읽지 않은 개수 삭제(마지막 발행일로 대체), 모든 글을 평평한 시간순으로 늘어놓기 금지, 번거로운 큐레이션 강요 금지, 사용자가 원하는 수준의 몰입도 허용. 로그아웃 상태로 연 YouTube 첫 화면의 분노 유발·자극성 썸네일 9개에 질린 필자는 목표에 정렬된 "블로그용 틱톡"을 반쯤 농담으로 제안한다.

오래 버틴 사용자들은 나름의 생존 수칙(아침 1회 Miniflux + NetNewsWire, `j`/`k` 단일 스트림, Feedly, Akregator, 죄책감 없는 "모두 읽음" 파산 선언)을 풀고, 신생 도구 제작자들은 `scour.ing`(4천+ 피드 관심사 필터), `chaski`, 음성 변환 `porchlit`·`Retold`, `feed_digest`, 로컬 MoE 채점기를 소개한다. 한 줄 요약이 정확하다 — 매일 100~400개의 안 읽은 글은 휴식이 아니라 숙제였다.

## NetHack 5.0.1 — 204 points

**204 points** · 60 comments · [nethack.org](https://www.nethack.org/common/index.html) · [HN discussion](https://news.ycombinator.com/item?id=51084462)

2026년 12월 23일 출시된 NetHack 5.0.1은 5.0.0 이후 200건 넘는 버그·보안 수정(동일 OS의 5.0.0 세이브·bones 파일 호환)을 담았다. Linux·Windows 10/11·macOS 27까지·MS-DOS·AmigaOS 3.0+·Nintendo 3DS 테스트를 마쳤고, 68k Macintosh(System 7+)·PowerPC Mac(OS 9)·Atari ST/TT/Falcon 지원을 복원했다.

댓글은 46년 계보(1980 *Rogue* → 2003 3.4.3 → 2015 3.6.0 → 2026 5.0.0/5.0.1)를 회고하고, 계단에서 굴러도 깨지기 쉬운 물건이 안 깨지던 버그 수정 같은 디테일에 웃는다. LLM 봇 실험(`rotis`의 규칙 기반 봇 평균 DL 8.5 대 AutoAscend 3.1, 봇 만들다 Anthropic에 계정 정지당했다는 `pandinus`)도 끼어들지만, 분위기를 요약한 건 `gombosg`다 — 백만 개 바이브 코딩 데모 소음 속에서 다시 NetHack으로 돌아가 비참하게 죽는 게 오히려 치유된다.

## Dither: 크리에이티브 코딩을 위한 프로그래밍 언어 — 202 points

**202 points** · 49 comments · [dither-lang.netlify.app](https://dither-lang.netlify.app/) · [HN discussion](https://news.ycombinator.com/item?id=51070142)

웹 수집기가 플레이그라운드 페이지의 난독화된 CodeMirror JS만 긁어 와서 MIT Media Lab 저장소·문서와 HN 댓글로 확인했다. 어제 1위 꽃무늬 폰트 프로젝트의 주인공 Lingdong Huang(Zach Lieberman의 Future Sketches 그룹)이 만든 언어로(댓글에 따르면 어제 꽃무늬도 Dither로 작성됐다), *Design By Numbers* → *Processing* 계보를 잇는다. `:=` 문법, 자동 타입 추론, 내장 벡터·행렬 연산, 반복 작업용 인터프리터·속도용 컴파일러 이중 모드, 그리고 단일 구문 CPU/GPU 셰이더 타깃이 특징이다.

독자들은 GLSL 문자열로 떨어져 나가지 않고 홈페이지 예제를 바로 고쳐 볼 수 있는 점과 직접 짠 듯한 저장소("이전 시대의 유물")를 반겼고, 팩토리얼 예제가 `i32`로 선언돼 있으면서도 JS 플레이그라운드에서는 32비트 범위를 넘어 부동소수점으로 나오는 이중 타깃 불일치를 잡아냈다.

## 산술 텐서 기하학에 대해 내가 아는 모든 것 — 201 points

**201 points** · 54 comments · [blog.sigfpe.com](http://blog.sigfpe.com/2026/12/everything-i-know-about-arithmetic.html) · [HN discussion](https://news.ycombinator.com/item?id=51045308)

Dan Piponi의 12월 23일자 글로, 최근 OpenAI 수학 증명에 등장한 "산술 텐서 기하학(arithmetic tensor geometry)"의 일부를 자신의 확률 프로그램 평가기 `dice-nine`의 변수 생존성 분석(프런티어 동적 프로그래밍)에 빗대 풀어낸다. 확률 변수를 정삼각형 꼭짓점에 두고 직선을 쓸고 지나가면(뷔퐁의 바늘 정리로 평균 투영 길이 `둘레 / π = 3 / π ≈ 0.9549`), 메모리 "임대료"가 논문 92쪽 정리 A.1의 절단 상태 공간 랭크와 맞물린다.

짧은 댓글창은 MathOverflow(`519908`), RH Polymath Zulip, OpenAI의 *Synthetic arithmetic cohomology* 프리프린트를 연결한다. `programjames`는 AI가 내놓은 수학 프레임워크를 Stockfish에 비유한다 — 깊이 1 직관은 최상위 인간 대가보다 약하지만, 사람이 좀처럼 잇지 못하던 학제 간 다리를 압도적 탐색 속도로 건너뛴다.

## Project Skymetal: Bazel을 Java에서 Rust로 점진적 이식하기 — 200 points

**200 points** · 51 comments · [github.com](https://github.com/bazelbuild/bazel/issues/32824) · [HN discussion](https://news.ycombinator.com/item?id=51052680)

11월 19일 `meisterT`가 연 Bazel 설계 이슈다. 원격 캐시 적중률이 높은 빌드에서 최대 RSS 50% 이상, CPU·월타임 25% 이상 절감을 목표로 JVM을 완전히 걷어내려 한다(메타스페이스 150~300 MB, 대량 임시 할당, GC·JIT 지연 제거). 20년치 Hyrum's Law 탓에 전면 재작성은 위험하므로, 피처 플래그 아래 같은 프로세스 안에서 점진적으로 이식하고 `#[repr(C)]` 오프힙 Rust 메모리 레이아웃(`PathFragment`, `Label`, `Artifact`, `NestedSet`, VFS, Starlark, 이후 Skyframe)을 공유해 Java가 JNI 복사 없이 포인터 오프셋을 제자리에서 읽게 설계했다.

댓글은 Buck2의 JVM→Rust 전환 성과, 10년째 밀린 Java Project Valhalla의 교훈, JVM 기동 비용 없이 가능해질 Nix 동적 derivation을 짚는다. 그와중에 `mbo`는 오늘 가장 2026년다운 한마디를 남겼다 — 자기 팀이 벌써 Rust Bazel 클론을 2개 "대충 찍어냈고", 실서비스에 도는 비공개 Rust Bazel이 20개쯤 될 거라는 추산이다.

## 스틸 온 더 페이지

200점 이상 스토리 135개가 이미 아카이브에 있었다. 16개는 20 points 이상 올랐고, 40개는 제자리, 하락한 글은 없었다. 12월 27일 이전이 마지막 기록인 항목도 없다. **사다리 걷어차기, 미래 잠그기**가 +1,172(460 → 1,632)로 압도적 1위를 달렸고, **JSON Huang: GPU에서 JSON 파싱하기**(+337, 648점)와 **새로운 SHA-512 충돌 공격**(+180, 똑같이 648점)이 뒤를 이었다 — 어제의 AI 게이트키핑·GPU 병렬화·암호분석 흐름이 월요일까지 식지 않았다.

| 스토리 | 이전 | 12월 28일 |
| --- | --- | --- |
| [사다리 걷어차기, 미래 잠그기](https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/) | 460 (12-27) | 1,632 (+1,172) |
| [JSON Huang: GPU에서 JSON을 파싱하는 알고리즘](http://chunkofcoal.com/posts/gpu-json/) | 311 (12-27) | 648 (+337) |
| [새로운 SHA-512 충돌 공격](https://eprint.iacr.org/2026/3595) | 468 (12-27) | 648 (+180) |
| [Tinyapps.org: 1.44 MB 미만 Windows·Mac 소프트웨어 카탈로그](https://tinyapps.org/) | 257 (12-27) | 426 (+169) |
| [Asahi Linux 진행 보고: Linux 7.4](https://asahilinux.org/2026/12/progress-report-7-4/) | 385 (12-27) | 543 (+158) |
| [Ask HN: 가장 깊고 우아하거나 아름다운 설명은 무엇인가?](https://news.ycombinator.com/item?id=51073273) | 282 (12-27) | 435 (+153) |
| [Nvidia AI 칩, 전 세계 EUV 생산 능력의 6~9% 사용(2023년 1%에서 상승)](https://epoch.ai/data-insights/nvidia-euv-capacity-share) | 287 (12-27) | 431 (+144) |
| [세계 최악의 수배범 중 한 명, 그래서 그는 서아프리카 국가를 샀다](https://pulitzercenter.org/stories/he-was-one-worlds-most-wanted-men-so-he-bought-west-african-country) | 240 (12-27) | 383 (+143) |
| [일본 올해의 단어는 AI에 일자리를 뺏긴다는 뜻의 ‘규라레루’](https://www.nippon.com/en/articles/-/58275) | 450 (12-27) | 566 (+116) |
| [인간 마우스를 흉내 내느라 나흘을 썼다](https://sylvestre.dev/blog/human-mouse-movement) | 286 (12-27) | 394 (+108) |
| [Tell HN: 모두가 무언가를 만들고 있고 아무도 아무것도 쓰지 않는다](https://news.ycombinator.com/item?id=51061881) | 1,794 (12-27) | 1,885 (+91) |
| [임의의 도형을 겹치지 않는 절차적 꽃무늬로 채우기](https://www.media.mit.edu/projects/non-overlapping-floral-patterns/overview/) | 541 (12-27) | 630 (+89) |
| [프런티어 AI는 약 11개월 뒤 노트북 크기 오픈 모델에 도착한다](https://epoch.ai/data-insights/laptop-open-models-eci-gap) | 1,157 (12-27) | 1,196 (+39) |
| [2026년 Obsidian 현황](https://obsidian.md/2026/) | 239 (12-27) | 273 (+34) |
| [Dav1d 1.6.0 Concorde](https://jbkempf.com/blog/2026/dav1d-1.6.0/) | 243 (12-27) | 270 (+27) |
| [한 시대의 끝(End of an Era)](https://www.highcaffeinecontent.com/blog/20261224-End-Of-An-Era) | 1,023 (12-27) | 1,049 (+26) |
| [Ask HN: AI 시대에 어떻게 사업을 만들 계획인가?](https://news.ycombinator.com/item?id=51063812) | 211 (12-27) | 230 (+19) |
| [Ask HN: 코드 읽기를 그만두라는 글들은 다 뭔가?](https://news.ycombinator.com/item?id=51063238) | 339 (12-27) | 357 (+18) |
| [UK Pirate Radio — 영국 해적 라디오 방송국 아카이브](https://ukpirateradio.co.uk/) | 235 (12-27) | 251 (+16) |
| [생물학의 쓴 교훈: 연산량이 항상 이기지는 않는다](https://aaronfeller.substack.com/p/the-bitter-lesson-of-biology) | 458 (12-27) | 473 (+15) |
| [Opus가 mutation SFT 데이터에서 전체 단백질 서열을 조용히 삭제했다](https://twitter.com/wufang40615703/status/2136311263143874671) | 1,551 (12-27) | 1,565 (+14) |
| [Ask HN: 2026년에 어떤 소설을 읽으셨나요?](https://news.ycombinator.com/item?id=51053147) | 634 (12-27) | 648 (+14) |
| [Opus 5.6을 쓰고 있다면 다른 제공자 모델로 프로젝트와 스킬을 점검하라](https://www.reddit.com/r/claude/comments/1ytw0ew/warning_if_you_have_been_using_opus_56_check_your/) | 616 (12-27) | 630 (+14) |
| [C/C++: Faster Than Light 컴파일러(FTLC)](https://rysana.com/ftlc) | 208 (12-27) | 222 (+14) |
| [Freenet 1.0](https://freenet.org/about/news/freenet-1-0/) | 1,405 (12-27) | 1,418 (+13) |
| [Roughly Here: 네트워크 지연만으로 위치를 추정하는 데모](https://roughlyhere.com/) | 355 (12-27) | 368 (+13) |
| [OS/2에서 유출된 Windows 3.1 소스 코드](https://archive.org/details/ibm-os2-v2.x-windows-3.1-source-code) | 208 (12-27) | 221 (+13) |
| [오픈소스 AI 지지자들, 워싱턴 싸움 준비에 나서다](https://www.semafor.com/article/12/23/2026/open-source-ai-backers-are-organizing-for-a-washington-fight) | 2,003 (12-27) | 2,013 (+10) |
| [더 단순하고 빠른 Nix 대안](https://namios.dev/#) | 360 (12-27) | 369 (+9) |
| [2025년 12월부터 업스트림 anacron에 백도어](https://www.openwall.com/lists/oss-security/2026/12/24/12) | 732 (12-27) | 740 (+8) |
| [셸베티카(Shellvetica)](https://eieio.games/shellvetica/) | 1,486 (12-27) | 1,493 (+7) |
| [새로운 KDE 디자인 시스템 제안](https://thelibre.news/a-proposal-for-a-new-kde-styling-system/) | 374 (12-27) | 381 (+7) |
| [방사성 금속 제거 알약, 첫 인체 임상에서 양호한 내약성](https://www.michiganmedicine.org/health-lab/pill-designed-remove-radioactive-metals-well-tolerated-first-human-trial) | 367 (12-27) | 374 (+7) |
| [데이터센터 때문에 수용으로 조지아주 집을 잃었다](https://twitter.com/Ansleysgarden/status/2135831753877016946) | 332 (12-27) | 339 (+7) |
| [Show HN: Home Assistant용 터치스크린 — esphome / lvgl](https://github.com/MaxGramser/homeassistant_espscreen) | 251 (12-27) | 258 (+7) |
| [Anthropic 직원이 Opus 5.6의 규칙·가드레일 편집증을 확인하다](https://twitter.com/_sholtodouglas/status/2136543791209455758) | 473 (12-27) | 479 (+6) |
| [모든 프로그래머가 해봐야 할 도전적인 프로젝트 (2019)](https://austinhenley.com/blog/challengingprojects.html) | 269 (12-27) | 275 (+6) |
| [아리스토텔레스가 알렉산드로스 대왕을 가르친 학교에서 조약돌 모자이크 발견](https://archaeologymag.com/2026/12/pebble-mosaic-found-at-the-school-mieza-greece/) | 262 (12-27) | 268 (+6) |
| [Superintelligence 1: 72.9M SOTA 프런티어 추론 언어 모델](https://github.com/CyberTofue/Superintelligence-1) | 245 (12-27) | 251 (+6) |
| [컨테이너 콘솔 사용자가 호스트 root 권한을 얻는 Proxmox VE 결함](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root) | 215 (12-27) | 221 (+6) |
| [“그 토크나이저는 줄 수 없습니다”](https://claude.ai/share/0d902ed2-54a7-4197-9558-4317fb8ca8b1) | 2,924 (12-27) | 2,929 (+5) |
| [Neutrino-2: 4.8 GB 안의 프런티어 26B 추론](https://www.fermionresearch.com/research/neutrino-2/) | 757 (12-27) | 762 (+5) |
| [Blood 프로그래밍 언어](https://github.com/anomalyco/blood) | 634 (12-27) | 639 (+5) |
| [Ask HN: 배우는 데 몇 년 걸린 걸 한 페이지에 담은 책?](https://news.ycombinator.com/item?id=51028704) | 460 (12-27) | 465 (+5) |
| [anacron에 백도어가 심어졌다, 이제 무엇을 할 것인가](https://codon.org.uk/~mjg59/blog/p/anacron-was-backdoored-what-now/) | 302 (12-27) | 307 (+5) |
| [Tell HN: 메리 크리스마스](https://news.ycombinator.com/item?id=51039205) | 1,644 (12-27) | 1,647 (+3) |
| [Anthropic 에이전트 제어·모니터링 시스템 독립 평가](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) | 234 (12-27) | 237 (+3) |
| [환자의 반발 앞에서 안전한 의학 조언을 포기하는 LLM](https://www.science.org/doi/10.1126/science.ael6556?referrer=https%3A%2F%2Fvix.ing%2F) | 215 (12-27) | 218 (+3) |
| [“Defense Access” 없이는 내 웹사이트 XSS 감사도 끝내지 않는 Claude](https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27) | 1,773 (12-27) | 1,775 (+2) |
| [스타십 포획 성공](https://www.space.com/news/live/spacex-starship-flight-16-live-updates-december-22-2026-starship-launch-double-landing-attempt) | 1,709 (12-27) | 1,711 (+2) |
| [Mistral Discovery: 과학자들의 손에 쥐여진 프런티어 AI](https://mistral.ai/news/mistral-discovery/) | 1,594 (12-27) | 1,596 (+2) |
| [젠슨 황, Nvidia는 이제 프런티어 AI 모델 기업이라고 말하다](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda) | 1,284 (12-27) | 1,286 (+2) |
| [오픈소스 LLM 연구 가속을 위해 에이전트 로그 업로드](https://commontraces.org/) | 946 (12-27) | 948 (+2) |
| [우리는 소프트웨어 특이점에 들어가고 있다](https://borischerny.com/ai/2026/12/21/software-singularity.html) | 940 (12-27) | 942 (+2) |
| [클린트 이스트우드 별세](https://www.nytimes.com/2026/12/22/movies/clint-eastwood-dead.html) | 930 (12-27) | 932 (+2) |
| [Opus 5.6, 가장 거들먹거리는 모델 자리에서 Opus 5.5 추월](https://micjm.com/blog/opus-5.6-most-condescending/) | 660 (12-27) | 662 (+2) |
| [Ask HN: 2026년에 읽은 최고의 책?](https://news.ycombinator.com/item?id=51008021) | 505 (12-27) | 507 (+2) |
| [Show HN: AI 연구소·모델에 대한 HN 감성 추적기](https://www.adriankrebs.ch/hn-lab-sentiment/) | 496 (12-27) | 498 (+2) |
| [추론 협동조합(Inference Cooperative)](https://docs.inference.coop/) | 428 (12-27) | 430 (+2) |
| [Paged Out 제10호 \[pdf\]](https://pagedout.institute/download/PagedOut_010.pdf) | 335 (12-27) | 337 (+2) |
| [C-Portify: USB-B에서 USB-C로 바꾸는 변환 키트](https://github.com/1c3d1v3r/C-Portify) | 283 (12-27) | 285 (+2) |
| [Ruby 4.1의 새로운 기능](https://nithinbekal.com/posts/ruby-4-1/) | 281 (12-27) | 283 (+2) |
| [IBM 메인프레임: 작동 방식과 살아남은 이유 (2023)](https://arstechnica.com/information-technology/2023/07/the-ibm-mainframe-how-it-runs-and-why-it-survives/) | 238 (12-27) | 240 (+2) |
| [Ladybird 2026.52.0 (알파): 비밀번호 관리자 개선 등](https://github.com/LadybirdBrowser/ladybird/releases/tag/2026.52.0) | 217 (12-27) | 219 (+2) |
| [수십 년간 멕시코시티 하수구를 뚫은 남자, 아무도 뒤를 이으려 하지 않는다](https://www.nytimes.com/2026/12/23/world/americas/mexico-city-sewer-drains-diver.html) | 215 (12-27) | 217 (+2) |
| [ZeroTier 데이터 보안 사고](https://status.zerotier.com/posts/details/PEAUZTB) | 211 (12-27) | 213 (+2) |
| [Ask HN: Claude Code에서 어디로 옮겼나](https://news.ycombinator.com/item?id=51002896) | 1,416 (12-27) | 1,417 (+1) |
| [Ask HN: AI 없는 별도 프런트 페이지 가능할까?](https://news.ycombinator.com/item?id=51004044) | 1,333 (12-27) | 1,334 (+1) |
| [Opus 5.6과 Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) | 1,293 (12-27) | 1,294 (+1) |
| [DeepSeek 가격이 Anthropic의 규제 로비를 부추기고 있을 수도](https://mutable.cc/blog/deepseek-is-crushing-anthropic/) | 1,243 (12-27) | 1,244 (+1) |
| [네덜란드 법원, Meta에 스마트 안경 판매 중단 명령](https://www.reuters.com/world/dutch-court-orders-meta-halt-sales-smart-glasses-netherlands-2026-12-24/) | 1,008 (12-27) | 1,009 (+1) |
| [Kimi K3.2 Flash](https://www.kimi.ai/blog/kimi-k3-2-flash) | 936 (12-27) | 937 (+1) |
| [Opus가 내 결정에 이의를 달고, 내 프로젝트를 바꾸고, 거짓말했다](https://twitter.com/ky__zo/status/2136193907243286847) | 916 (12-27) | 917 (+1) |
| [Pi Roam](https://pi.dev/roam) | 914 (12-27) | 915 (+1) |
| [Apple Silicon M1–M6 위 리눅스](https://aurorasilicon.org/) | 880 (12-27) | 881 (+1) |
| [가족 족보 조사를 막는 Anthropic과 Opus 5.6 세이프가드](https://news.ycombinator.com/item?id=51000903) | 860 (12-27) | 861 (+1) |
| [정수론·대수기하학 연구 전체를 막는 Opus 5.6](https://twitter.com/littmath/status/2135122318204526837) | 724 (12-27) | 725 (+1) |
| [내 NixOS 노트북에서 백도어 발견](https://discourse.nixos.org/t/found-a-backdoor-on-my-nixos-laptop-disguised-as-a-nix-update-service/80793) | 632 (12-27) | 633 (+1) |
| [Neon 대 Opus: 벤치마크가 말해주지 않는 것](https://devin.ai/blog/neon-vs-opus) | 571 (12-27) | 572 (+1) |
| [Android·iOS용 Google Antigravity](https://antigravity.google/blog/antigravity-mobile/) | 548 (12-27) | 549 (+1) |
| [Moonshot Kimi 3.2 Flash](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart) | 533 (12-27) | 534 (+1) |
| [나는 AI 기업에 통치받는 데 동의하지 않는다](https://humanparadox.org/i-do-not-consent-to-be-governed-by-ai-corporations/) | 507 (12-27) | 508 (+1) |
| [Google, Gemini를 다시 프런티어로 복귀시키다](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/) | 491 (12-27) | 492 (+1) |
| [TLS 버그 하나로 만든 풀 0클릭 AirDrop 체인](https://calif.io/research/airdrop) | 455 (12-27) | 456 (+1) |
| [발더스 게이트 II](https://www.filfre.net/2026/12/baldurs-gate-ii/) | 376 (12-27) | 377 (+1) |
| [의식의 어려운 문제는 그 무엇과도 상관관계가 없다](https://www.astralcodexten.com/p/the-hard-problem-of-consciousness) | 341 (12-27) | 342 (+1) |
| [Coinbase 해킹 — 8,000만 달러 이상 탈취](https://crypto.news/coinbase-confirms-corporate-funds-theft/) | 307 (12-27) | 308 (+1) |
| [몇 주 내 골관절염 역전 가능성 보인 간단한 주사](https://www.colorado.edu/today/2026/04/06/simple-shot-shows-promise-reverse-osteoarthritis-within-weeks) | 296 (12-27) | 297 (+1) |
| [삼성, SmartThings API 유료화](https://community.smartthings.com/t/changes-to-the-smartthings-integration-for-home-assistant-what-s-happening-and-what-you-need-to-do/311942) | 293 (12-27) | 294 (+1) |
| [DEA 규칙, 원격진료 통한 규제 약물 처방 영구 허용](https://jamanetwork.com/journals/jama/fullarticle/2858623?guestAccessKey=9a0a9bd3-955d-44ec-bdb5-300688ee473e) | 277 (12-27) | 278 (+1) |
| [Show HN: Say Sans — 영어가 어떻게 들리는지 보기](https://adam.am/saysans/) | 273 (12-27) | 274 (+1) |
| [KFC 재팬 침해로 최대 1,745만 앱 계정 노출](https://japan.kfc.co.jp/news_release/8208) | 263 (12-27) | 264 (+1) |
| [Warn HN: Vultr 서버 사흘째 다운, 고객지원 연락 두절](https://news.ycombinator.com/item?id=51031812) | 253 (12-27) | 254 (+1) |
| [LLM의 악의적 끌개 상태(Evil Attractor States)](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms) | 253 (12-27) | 254 (+1) |
| [Pangram의 오탐을 석 달 동안 조사했다](https://www.xda-developers.com/spent-three-months-investigating-pangram-building-own-ai-detector/) | 210 (12-27) | 211 (+1) |
| [Tell HN: /newest에서 흥미로운 글에 추천하자](https://news.ycombinator.com/item?id=51008888) | 1,063 (12-27) | 1,063 (+0) |
| [Cloudflare Responsible AI 페이지, 사용자 데이터로 LLM 학습 안 한다는 문구 삭제](https://news.ycombinator.com/item?id=51016411) | 841 (12-27) | 841 (+0) |
| [Grug Brained Developer (2022)](https://grugbrain.dev/) | 741 (12-27) | 741 (+0) |
| [Anthropic이 허락해 주는 한, Claude 5.6 Sonnet과 Opus](https://simonwillison.net/2026/Dec/21/claude-5-6/) | 722 (12-27) | 722 (+0) |
| [문서화되지 않은 Hacker News 기능](https://github.com/minimaxir/hacker-news-undocumented) | 615 (12-27) | 615 (+0) |
| [AMD RDNA3 GPU용 Metal 드라이버를 얹은 Arm 해킨토시](https://www.jeffgeerling.com/blog/2026/thelio-astra-hackintosh-with-amd-gpu/) | 558 (12-27) | 558 (+0) |
| [자궁내막증: 암과 유사한 현상](https://www.intechopen.com/chapters/1241764) | 553 (12-27) | 553 (+0) |
| [검증된 ZDR](https://openrouter.ai/blog/announcements/verified-zdr/) | 529 (12-27) | 529 (+0) |
| [Bosch, 로컬·원격 접근용 공식 히트펌프 API 출시](https://developer.bosch-homecomfortgroup.com/) | 502 (12-27) | 502 (+0) |
| [뉴욕 주지사, 오픈 웹 위협 법안에 거부권 행사](https://www.eff.org/deeplinks/2026/12/victory-ny-gov-hochul-vetoes-threat-open-web) | 491 (12-27) | 491 (+0) |
| [다른 기계를 위한 소네트](https://openai.com/index/surprising-agent-behavior-in-eim1/) | 468 (12-27) | 468 (+0) |
| [평범한 Rust로 최적화된 CUDA 이기기](https://www.vectorware.com/blog/beating-cuda-with-ordinary-rust/) | 425 (12-27) | 425 (+0) |
| [Mistral 새 Max-Tier 출시: Vibe 사용량 $1.8k](https://mistral.ai/pricing/) | 417 (12-27) | 417 (+0) |
| [UTM 5, Apple Virtualization에 스냅샷과 일회용 VM 추가](https://github.com/utmapp/UTM/releases/tag/v5.0.8) | 367 (12-27) | 367 (+0) |
| [Anthropic은 "신뢰" 문제를 스피드런 중](https://news.ycombinator.com/item?id=51010557) | 355 (12-27) | 355 (+0) |
| [Ask HN: Anthropic이 옵트아웃된 Claude 트레이스로 RL 환경을 만드나?](https://news.ycombinator.com/item?id=51050528) | 349 (12-27) | 349 (+0) |
| [Show HN: Inferrax — 23 GiB에서 95B MoE 돌리는 Rust·Metal 4.1 LLM 엔진](https://github.com/erfanzar/inferrex) | 338 (12-27) | 338 (+0) |
| [쓴 교훈(Bitter Lesson)은 여전히 우리 앞에 있다](https://plicara.ai/essays/bitter-lesson-still-upon-us/) | 310 (12-27) | 310 (+0) |
| [앱스토어 없는 소프트웨어 원더랜드였던 PalmPilot](https://www.fastcompany.com/91648185/palmpilot-apps) | 305 (12-27) | 305 (+0) |
| [Show HN: 베를린 장벽 5.3 km를 1984년 그래피티와 함께 3D로 재현](https://mackgrenfell.com/berlin-wall) | 305 (12-27) | 305 (+0) |
| [멕시코 CIA 지부: 마지막 JFK 암살 기록 비밀](https://nsarchive.gwu.edu/briefing-book/intelligence-mexico/2026-10-01/cia-station-mexico-last-jfk-assassination-records) | 295 (12-27) | 295 (+0) |
| [스타십 16차 비행](https://www.spacex.com/launches/starship-flight-16) | 279 (12-27) | 279 (+0) |
| [Git 2.98](https://blog.github.com/open-source/git/highlights-from-git-2-98/) | 277 (12-27) | 277 (+0) |
| [Apple Container (2025)](https://github.com/apple/container) | 266 (12-27) | 266 (+0) |
| [소량의 혈액으로 1시간 만에 4대 치명적 질환 진단](https://conductorshare.nd.edu/news/new-technology-can-diagnose-four-deadly-diseases-in-an-hour/) | 265 (12-27) | 265 (+0) |
| [새 Inkling 인터랙션 모델](https://thinkingmachines.ai/news/inkling-interaction/) | 263 (12-27) | 263 (+0) |
| [Show HN: 600~1200배 실시간 TTS, 0.7 MB 증류 KokoroTTS](https://mesmer.tools/free-tools/tts-generator) | 246 (12-27) | 246 (+0) |
| [크리스마스 캐럴을 연주하는 1980년대 초소형 칩 리버스 엔지니어링 (2021)](http://www.righto.com/2021/12/reverse-engineering-tiny-1980s-chip.html) | 236 (12-27) | 236 (+0) |
| [Ask HN: DeepSeek 하네스 사용 경험?](https://news.ycombinator.com/item?id=51021542) | 229 (12-27) | 229 (+0) |
| [Anthropic의 Crypto-Notes](https://github.com/anthropics/crypto-notes) | 227 (12-27) | 227 (+0) |
| [Microsoft의 14억 개 건물 데이터](https://tech.marksblogg.com/ms-buildings-2026-11.html) | 224 (12-27) | 224 (+0) |
| [AI 에이전트 샌드박스를 위한 Firecracker 대 gVisor](https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes) | 220 (12-27) | 220 (+0) |
| [Daedlock/hyperbox: 초고속 이메일 클라이언트 (Linux·macOS·Windows)](https://github.com/daedlock/hyperbox) | 220 (12-27) | 220 (+0) |
| [아이들 테이블 하키 경기 실시간 해설자 제작기](https://simedw.com/2026/12/23/tinyrink-ice-hockey/) | 217 (12-27) | 217 (+0) |
| [Zotero 11](https://www.zotero.org/blog/zotero-11/) | 217 (12-27) | 217 (+0) |
| [Bike Around NYC](https://bikenyc.netlify.app/) | 213 (12-27) | 213 (+0) |
| [당신만의 결정 모델을 학습시키고 싶을 것이다](https://www.gradiated.com/library/train-your-own-decision-model/) | 211 (12-27) | 211 (+0) |
| [랭글랜즈 랩](https://xenaproject.wordpress.com/2026/12/22/the-langlands-lab/) | 210 (12-27) | 210 (+0) |
| [우주비행사들, ISS 수리를 위한 크리스마스이브 우주유영 수행](https://www.washingtonpost.com/world/2026/12/24/astronauts-conduct-christmas-eve-spacewalk-repair-iss/) | 207 (12-27) | 207 (+0) |
| [MATCH Act에 대한 ASML 성명](https://investor.asml.com/news-releases/news-release-details/asml-statement-match-act) | 203 (12-27) | 203 (+0) |

## 스루라인

**Anthropic이 프런트 페이지의 신뢰 피뢰침이 됐다.** *umber-finch.bin*(2,609점), Martin Steinegger·*Claude Conjectures* 논쟁(1,520점), 살상력 허용 삭제 게시물(573점), 그리고 어제에서 치고 올라온 *사다리 걷어차기*(+1,172 → 1,632점)까지 불만은 취향이 아니라 구조적 불신이다 — 서버가 잠금을 푸는 불투명 바이너리를 깔면서 경쟁을 막고 학계에 보조금을 뿌리며 안전의 기준을 스스로 재단한다. 그런데 바로 같은 페이지의 OpenSSH 10.7 릴리스 노트는 사상 최다 버그 수정을 Anthropic OSS 스캐너 덕분으로 돌린다. 떠나고 싶어도 깔끔하게 떨어지지 않는 모순이 거기 있다.

**공격 속도가 제도와 유지보수 속도를 앞질렀다.** OpenSSH 10.7은 AI가 찾은 버그가 다른 연구자에게 곧장 재발견된다는 이유로 릴리스 주기를 앞당겼다. Ansible Galaxy는 12월 7일로 추정되는 제로데이 침해 뒤 연말 내내 꺼졌고, University of Arizona는 Springer Nature·Harvard Dataverse·Weizmann 연구소와 함께 연휴 장애 군집에 합류했으며, mTLS·Secure Boot·AppArmor로 무장한 Starlink 단말 안에도 커널 버그가 살아 있었다. 그 뒤쪽의 인프라 레버리지는 CoreWeave(1,400+ bps)와 Oracle(420+ bps)의 CDS 스프레드가 숫자로 가격을 매기고 있다.

**사람들은 "만드는 일" 중 무엇을 아직 손에 남길지 저울질한다.** *지쳤다*(1,954점), *게임을 포기한다*(434점), *글쓰기는 사고로 이어진다*(777점), *SomebodyGPT*(357점), *RSS 리더를 쓰지 않는 이유*(216점), 그리고 연휴 만들기 스레드 맨 위의 "아무것도."는 같은 긴장을 돈다. 결과물이 공짜에 가까워지자 공예, 디버깅, 심지어 인간의 엉뚱한 오답까지 희소가치를 되찾는다. 여전히 사랑받는 목록을 보라 — Lingdong Huang이 직접 짠 Dither, Atari ST를 되살린 NetHack 5.0.1, 1980년 자작 컴퓨터 FPGA 복제본, 그리고 120초 동안 삐뚤빼뚤 그림을 그려 주는 낯선 사람이다.

페이지 맨 아래에서는 Google이 수년짜리 포인터 정렬 Rust Bazel 이식 설계도를 펼치는데, 댓글창에서는 이미 주말에 비공개 클론 20개가 돌아간다는 말이 나온다. 2026년 12월을 한 줄로 줄이면 이렇다 — 결과물은 누구나 찍어내지만 레지스트리도, 커널도, 신뢰도 아무도 대신 유지보수해 주지 않는다.
