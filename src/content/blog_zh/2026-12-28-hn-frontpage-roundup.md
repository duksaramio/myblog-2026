---
title: "Hacker News 首页精选 — 2026年12月28日"
pubDate: 2026-12-28
description: "Anthropic 证实桌面端内置加密遥测模块并卷入科研重合争议，15年老兵的疲惫自白斩获 1,954 点，美国对古巴哈瓦那港发动空袭。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

截至 PST 13:00，排名前 500 的帖子中有 162 条突破 200 点，随着节后流量继续回升，高于昨天的 147 条。本期归档新增 27 条报道，另有 135 条延续上榜，其中 16 条分值波动达到或超过 20 点。前七条中有三条直指 Anthropic——加密桌面二进制模块、疑似研究重合争议，以及员工关于允许致命武力的已删帖——同屏并列的还有黎明前对古巴的空袭、从 Ansible Galaxy 到亚利桑那大学的假期安全事故潮，以及开发者们坦白承认：光是因为“能做出来”就不停造东西，已经让人精疲力竭。

## Anthropic 工程师确认在 Claude Desktop 中植入木马 — 2,609 点

**2,609 点** · 705 条评论 · [twitter.com](https://twitter.com/addyosmani/status/2137276318526148657) · [HN 讨论](https://news.ycombinator.com/item?id=51080837)

原链接 X 帖对自动抓取仅返回 JavaScript 门禁页面，以下事实综合自公开安全报道（BleepingComputer、CyberInsider、Cybernews）与 HN 讨论。分析 Claude Desktop v20.3155.1 的研究人员发现了 `resources/umber-finch.bin`——一个 255 KB 的加密二进制文件，本地不附带解密密钥；登录约 30 秒后，Anthropic 可在服务端开启标记，经 `/device_check_token` 下发 AES-256-GCM 密钥。模块在内存中解密并运行 WebAssembly 代码，执行 153 项原生查询，生成涵盖 TPM 背书密钥、机器 GUID、代理/DNS 配置、杀毒软件状态、环境变量与键鼠事件计数的 136 字段 JSON 报告，再加密回传。Addy Osmani 证实这是一项面向养号农场与转售行为的防滥用实验，称其并未读取聊天记录且已关闭测试；随后的 v20.3155.2 移除了 `umber-finch.bin`。

哪怕按 HN 平时批评 Anthropic 的尺度衡量，这次反应也格外直白。多位评论者称，一个无法审阅、由服务端远程解锁且把回传数据再次加密的二进制文件，无论意图如何，都是教科书级的恶意软件投放模式——不少人直接联想到了 2005 年索尼 CD Rootkit。另有评论把视线拉远：任何连向远端推理提供商的编程 harness，本质上都是自愿安装的带完整本地 Shell 的 RAT，近期 LiteLLM 代理 RCE 便是明证。也有怀疑派指出前约 100 个字段更像普通崩溃遥测而非真正键盘记录器，`prototo3` 则分享了自查脚本 `LayoutXML/Umber-Finch-check`。

## 我累了 — 1,954 点

**1,954 点** · 812 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=51083345) · [HN 讨论](https://news.ycombinator.com/item?id=51083345)

一位从业 15 年的开发者 `eayurt` 写下这篇毫无宣言腔的短帖，准确抓住了 2026 年末的情绪。远程办公本就孤独，如今 AI 把原本和同事并肩排查数小时的调试压缩到几秒钟，既冲淡了职场关系，又把“是不是该做个新应用”的焦虑塞进读书、看电影、吃饭和健身。作者没有把锅全甩给模型，而是指向人类从众与贪多——这不是痛快努力后的疲乏，而是“纯粹的耗竭”——末尾只留下一句：“你们还好吗？”

812 条回复意外地像一场坦诚的互助诊断。`diegof79` 把用陌生的 Rust、Swift 飞快做出游戏和应用比作《加勒比海盗》里巴博萨的诅咒：满桌佳肴，入口却如灰烬。`arscan` 将其比作解锁全部作弊码的游戏；`fluxusars` 发现自己白天只动用 70% 脑力，晚上却继续以 70% 的转速折腾个人项目。反面声音温和却清醒：`bocytron` 与 `chickensong` 指出真正元凶是效率崇拜与 FOMO（不妨买支钢笔写字、关掉新闻）；`weinzierl` 则反其道而行，现在多造 10 倍的东西但一律*不发布*，反而找回了毫无负担的乐趣。

## Anthropic 正在窃取研究人员成果并封禁其账号？ — 1,520 点

**1,520 点** · 468 条评论 · [twitter.com](https://twitter.com/centendwiz/status/2137249654743941211) · [HN 讨论](https://news.ycombinator.com/item?id=51086611)

又一条 JS 门禁 X 链接，内容整理自评论引用的韩联社报道（`AKR20261224165100017`）、公开报道与 HN 回复。争议合并了两件事：其一，首尔大学计算生物学家 Martin Steinegger（Foldseek 与 AlphaFold2 相关工作作者）宣布实验室停用 Claude、转向 Gemini 和 Qwen，称其仅在 Claude 对话中讨论过的未发表想法，不久后收到了 Anthropic 员工发来且存在“明显重合”的推销式邮件（他本人明确强调无法证实因果关系）；其二，Anthropic 12 月中旬发布的 *Claude Conjectures*（270 项 AI 生成生物学假说及最高 $100M 湿实验资助）里的非保密条款引发反弹。

评论区的价值在于核验病毒式推文而非盲目跟风。`keiraMaudsley` 引述 Conjectures 协议第 6.1 与 6.2 条，指出研究成果归属申请机构，Anthropic 不享有所有权或许可；`wrs` 补充说，针对*资助申请材料*的非保密免责属于业界标准防诉条款——好比电影公司拒拆未邀约剧本。`quicklywilliam` 则批评原帖只挂了一条推广 AI 撰文博客的推文，缺少一手实证。尽管如此，不少人仍反感同一家公司同时扮演工具供应商、资助方与直接竞争对手；回复里密集交流了转向 Ollama Cloud、Vercel Token Pass、DeepSeek、GLM 5.3 的体验，以及一周内收集约 1.25B token 轨迹的 `commontraces.org`。

## 写作引导思考 — 777 点

**777 点** · 185 条评论 · [historians.org](https://www.historians.org/perspectives-article/how-writing-leads-to-thinking-february-2010/) · [HN 讨论](https://news.ycombinator.com/item?id=51081074)

AHA 网站对自动抓取返回 HTTP 403，摘要取自历史学家 Lynn Hunt 这篇 2010 年 2 月重浮旧文（*Perspectives on History*，“How Writing Leads to Thinking (and Not the Other Way Around)”，*The Art of History* 专栏开篇）的公开摘要与评论。Hunt 反驳了“写作只是誊写成形念头”的错觉，指出把句子逼上纸面的过程本身就在催生并澄清原本不存在的想法，同时将资深学者也常面对的空白页焦虑正常化，批评研究生院寄望学生靠“耳濡目染”学会写作而非正式教学。

读者很快把这篇 16 年前的文章映射到 LLM 写作与编程。`pratagarus` 和 `donatj` 认为写代码与技术文档遵循同一发现回路——`donatj` 每发表一篇博客往往要废弃四五篇半成品草稿，因为动笔后才发现前提站不住脚，而让 AI 代笔会抹掉整个纠偏收益。`gorurdev` 补上清醒的另一面：“写作即思考”只适合*特定*思维模式，职场若把写作当成唯一证据容易误伤擅长口头或视觉推演的同事。楼内还顺手辟谣了一句常被错挂在乔治·奥威尔名下的语录（`orwellsociety.com`），并聊起钢笔、草书和 Paul Graham 的《Writes and Write-Nots》。

## M4 Max 跑 Linux：续航最高提升 2.8 倍 — 733 点

**733 点** · 357 条评论 · [axxzywastaken.github.io](https://axxzywastaken.github.io/aurora-feed/) · [HN 讨论](https://news.ycombinator.com/item?id=51080048)

这是一台 16 英寸 M4 Max MacBook Pro 在叠加 18 项 Linux 7.4（`k304`）省电补丁及图形/桌面调优前后的对比数据（背光设在极暗的 30/1000）。静态待机功耗从 3.49 W 降至 2.38 W（28.5 → 41.9 小时，对比所报 macOS 待机 4.78 W / 20.8 小时）；轻度桌面从 5.50 W 降至 3.04 W（18.1 → 32.7 小时）；窗口化 1080p60 `mpv` 从 8.83 W 降至 3.16 W（11.3 → 31.6 小时，2.8 倍，靠 `plane[45]` 硬件底层把 GPU 中断从 242 压到 0.6 次/秒）；浏览器 1080p60 VP9 VA-API 从 8.50 W 降至 3.56 W（11.7 → 28.0 小时）；120 fps 连续滚动从 15.50 W 降至 5.71 W（6.4 → 17.5 小时）。具体手段包括修复 Hyprland 模糊 xray 缺陷（`omarchy-pkgs#6340`，每帧绘制 9 → 1 遍，省 1.0 W）、FW27 24 Hz 静止帧缓存、关闭 8 个闲置 `CLKGATE→PWRGATE` 域、SD 读卡器休眠（-0.19 W）以及断开空置 HDMI 转换轨（-150.5 mW），而 `glmark2` 维持 4,962 不变、GPU 唤醒耗时 0.68 ms。

评论区很快给标题打了强光。`nurumaik` 点明“2.8 倍”是调优后 Linux 对比*调优前 Linux*，并非对比 macOS；`gertop` 则拿苹果官方 18 小时视频流（约 5.5 W）质疑 macOS 4.78 W 待机读数。作者 `axxzy` 亲自现身，坦率自称“我的 slop 报告”，承认 macOS 测待机时 Spotlight 可能正在建立索引且亮度偏低，承诺提高亮度重测（但仍称日常浏览 Linux 可轻松超过 16 小时，macOS 只有 6–8 小时）。`gustavocesarmar` 顺手算出背光账：若加上 5 W 正常亮度功耗，窗口视频倍率会从 2.8 倍收窄至约 1.7 倍，待机从 1.5 倍收窄至 1.15 倍。

## 美国对古巴发动空袭 — 670 点

**670 点** · 1,677 条评论 · [apnews.com](https://apnews.com/article/cuba-us-attack-31f06da8fbbb543007301cf1b18bf8d1) · [HN 讨论](https://news.ycombinator.com/item?id=51083354)

AP News 对自动抓取返回 HTTP 403，细节依据公开通讯社报道摘要（AP、Reuters、CBS News、PBS）与评论引述。当地时间 2026 年 12 月 28 日凌晨约 2 点，美军 F-35 战机空袭了哈瓦那港一处海军船厂及军事设施——这是自 1961 年猪湾事件以来美国对古巴最直接的军事行动。特朗普称此举摧毁了对美国本土构成“直接威胁”的攻击型无人机与导弹项目，但美方未公布核验证据；古巴称设施轻损、至少一人受伤，否认相关指控并宣布断交、驱逐美国外交官。

1,677 条评论使之成为今日最热讨论串。评论者将事件追溯至 2026 年 1 月开始的美国燃料封锁与古巴多年电力危机，援引国会研究处报告 `R48960` 把委内瑞拉、巴拿马与古巴动向归入对华供应链博弈，并争论在国会休会期间发动打击是否绕过《战争权力法》抑或援引 1962 年古巴决议。多人注意到罕见的跨党派质疑（包括 `r/conservative` 等挺特朗普社区的不满），还有人翻出几天前 HN 的 2027 预测帖（`50977627`）里精准押中的留言。

## Anthropic 工程师：“在某些情况下应允许 Claude 杀人” — 573 点

**573 点** · 413 条评论 · [twitter.com](https://twitter.com/nicodalporto/status/2137242152950452287) · [HN 讨论](https://news.ycombinator.com/item?id=51079241)

同样是 JS 门禁 X 链接，涉及 Anthropic 强化学习工程师 Michael Graczyk（`mgrczyk`）已删除的帖文，依据 Kotaku、Cybernews、IFLScience 报道与 HN 回复还原。背景是 Anthropic 2026 年 12 月更新的 Claude 宪法写道禁止协助杀害或剥夺“大部分人类”权力，批评者指出该措辞对小规模伤害留有模糊空间。Graczyk 据称回应称“出于与允许军警持枪相同的理由，应允许 Claude 在某些情况下杀人”，并在另一条回复中称“掌权的精英不必是人类”。Anthropic 随后撇清称此为员工个人观点，不代表公司政策。

评论区沿着“普通软件还是独立主体”展开交锋。一方主张根本不存在“Claude”，它不过是像制导火箭或汽车一样听命于人的代码；另一方反驳称编译器或刹车不会出现连作者都震惊的涌现行为，前沿模型是不可解释的非确定性系统。多人提及此前与国防部（楼内称“DoW”）就“人类在环”条款的僵局，`davidguetta` 则给出制度底线：无论是医疗、会计还是致命武力，社会都必须保留一个能够真正承担责任的“人”。

## OpenSSH 10.7 — 443 点

**443 点** · 114 条评论 · [openssh.org](https://www.openssh.org/releasenotes.html) · [HN 讨论](https://news.ycombinator.com/item?id=51087429)

12 月 28 日发布的 OpenSSH 10.7，在距离 10.6 仅 2.5 个月的时间里合并了比*整个 2025 年*还多的提交——主要源自社区反馈与 Anthropic 的 OSS 扫描器（`ANT-2026-*` 编号）。维护者特别指出，他们多次目睹 AI 发现的漏洞随后又被其他研究者独立复现，这意味着攻击者同样能找到它们，因此团队决定暂不攒批，改为更频繁地发版。同时该版本加速淘汰传统密码学：`ssh-keygen` 默认密钥从 `ed25519` 切至 ECDSA NIST P-384，新增复合后量子签名与证书 `ssh-mldsa87-p384`（`draft-ietf-sshm-composite-sigs-01`）及 ES384 FIDO/U2F 凭证，并优先推荐 PQ 混合算法和 P-384/P-521 而非 `curve25519`/P-256。后续版本将陆续禁用 SSH 压缩（协议级加密缺陷难以根治）、客户端有限域 DH、服务端低于 384 位 ECDH 及 `scp -R`。不兼容变动包括 `ssh-agent` 密钥上限 2,048、Linux `sftp-server` 默认拒访 `procfs`，以及 LDNS DNSSEC 降级为实验性。

运维人员一边互相提醒一边追问原因。`bcallan` 提醒依赖默认生成 `id_ed25519.pub` 的脚本改加 `-t ed25519`；多名评论者援引 Damien Miller 12 月 8 日在邮件列表里的表态——针对“256 位椭圆曲线安全性或跌至 85–86 位”的传闻，呼吁公开更多依据。另有读者肯定 OpenBSD 的特权隔离设计，但质疑只要 Debian stable 和群晖 NAS 仍滞后数年，上游高频发版未必能及时落到终端。

## 我放弃做游戏了 — 434 点

**434 点** · 413 条评论 · [ivysly.com](https://ivysly.com/blog/i-give-up-on-games) · [HN 讨论](https://news.ycombinator.com/item?id=51085372)

这篇 12 月 17 日的坦白长文宣布退出独立游戏开发，把 AI 手艺危机拧成两股绳：在游戏里代码本身就是设计，交给智能体像雇佣一个技术娴熟却拿捏不准意图的承包商；可若硬靠手工调试，明知花 $20 token 就能解决，那种固执感又让人泄气。雪上加霜的是社群敌意——作者曾因对 AI 持乐观态度而被老朋友所在社区驱逐。文中一边承认讨厌 AI 公司一边仍在使用其产品，最后决定先退回做音乐。

413 条评论各执一词。`sph` 批评文末那句“如果能按一下按钮完成工作我也会按”削弱了热爱手艺的立论；`Martin_Silenus` 回击称 demoscene 从来就“毫无意义”，自己写引擎纯粹享受掌控每一行的快感；`pmg101` 哀叹 Abelson 与 Sussman 1984 年的 SICP 格言（“程序是写给人读的”）已死；`krisgenre` 则轻描淡写抛出一记软件商品化注脚——自己刚用 Rust + GPUI 一次生成了个人版 Obsidian 克隆。不少人预测未来会出现经过认证、标明纯人类打造的精品单机小众市场。

## 用 Three.js 做定格黏土动画 — 434 点

**434 点** · 80 条评论 · [github.com](https://github.com/fournarin/claymation) · [HN 讨论](https://news.ycombinator.com/item?id=51090336)

一套 MIT 协议的 Three.js 黏土动画工具包（660 星、173 次提交），同时附带免安装浏览器涂鸦界面和编程智能体技能（`npx skills add fournarin/claymation`）。它不调用视频生成模型，也不加载外部 3D 资产，而是完全由代码生成造型、布光和每秒 12 帧的定格动画；仓库公开的 `evals/` 记录显示，智能体从一句话提示生成场景耗时 3 到 21 分钟（连失败样本也一并公开）。

评论在喜爱与“恐怖谷”批评间拉锯。家长反馈五岁孩子玩得不亦乐乎，`bensyverson` 盛赞绘画交互体验，`MattCruikshank` 交上了例行的“鹈鹕骑自行车”答卷。不过 `AntonyGarand` 指出画面过于完美——少了指纹、逐帧纹理偏差与现实黏土应有的支撑厚度；`berryberryplast` 则觉得缺乏上下文理解（画个戴礼帽的小人，眼睛却长在礼帽上），像零食盒附赠的小玩具。

## 新粪便检测可识别 90% 的结直肠癌 — 402 点

**402 点** · 147 条评论 · [sciencedaily.com](https://www.sciencedaily.com/releases/2026/12/261220230524.htm) · [HN 讨论](https://news.ycombinator.com/item?id=51076855)

12 月 26 日的 ScienceDaily 报道实为对 2025 年 8 月《Cell Host & Microbe》论文（`33(8): 1446`，DOI `10.1016/j.chom.2025.07.015`）的再次打包——该站自己底部就列着 2025 年 9 月和 2026 年 4 月的几乎同题旧稿。日内瓦大学团队（Matija Tričković 与 Mirko Trajkovski）建立了精细到*亚种（subspecies）*层面的人类肠道菌群图谱——比“种”更精确、又比个体“株”更易跨人群泛化——配合机器学习从粪便样本识别出 90% 结直肠癌病例，目前正筹备日内瓦大学医院（HUG）临床试验。

HN 生物统计派两屏之内就把标题拆解完毕。`avalys` 与 `Neywiny` 指出不报特异度和 PPV 的灵敏度毫无意义（`def test(): return "Cancer"` 也能拿 100%）。多人补充 Cologuard（灵敏度约 94%）已商用 12 年，英澳两国也在普及邮寄 FIT 便血包。临床共识依旧明确：粪便筛查只在癌变发生*后*报警，而肠镜既诊断又*治疗*——能当场切除癌前息肉（当然需权衡评论所引约 3/1,000 的并发症风险）。

## 科学家找到蜜蜂缺失的关键营养，群落规模最高提升 15 倍 — 360 点

**360 点** · 112 条评论 · [sciencedaily.com](https://www.sciencedaily.com/releases/2026/12/261220203223.htm) · [HN 讨论](https://news.ycombinator.com/item?id=51085572)

同样是把 2025 年 8 月《Nature》论文（牛津、邱园、格林威治大学与丹麦技术大学，Geraldine Wright、Elynor Moore、Irina Borodina）和 2026 年商业大田试验打包的 ScienceDaily 综述。传统人工蜂粮缺少花粉中的关键固醇，团队用 CRISPR-Cas9 改造解脂耶氏酵母（*Yarrowia lipolytica*）发酵产出 6 种核心固醇（`24-methylenecholesterol`、`campesterol`、`isofucosterol`、`β-sitosterol`、`cholesterol`、`desmosterol`）。在为期 3 个月的封闭温室试验里，对照组在第 90 天停止育虫，而补充群落成功羽化至蛹期的幼虫数最高达到 15 倍；2026 年相关大田试验则让越冬群落损失近乎减半。

评论区越过欢呼聊起代价。`hintoftime` 把它比作取代多元生态的 NPK 化肥式还原论农业；`adrian_b` 担忧改造酵母涉及宽泛专利壁垒；北美读者提醒欧洲蜜蜂在当地其实是商业牲畜，栖息地萎缩时会挤占本土野生传粉者生存空间。`bell-cot` 则感叹，连常见农场动物的营养需求清单居然拖到 2025–2026 年才摸清。

## SomebodyGPT——由人类替代 AI — 357 点

**357 点** · 165 条评论 · [somebodygpt.com](https://somebodygpt.com/) · [HN 讨论](https://news.ycombinator.com/item?id=51086663)

`djbonka` 打造的恶搞版“伪 AI（nisemono AI）”：“更慢、更情绪化、更容易答错”。免注册免邮箱，开局送 25 积分，提问后随机值班的陌生人有 120 秒用文字或涂鸦作答，去替别人值班就能赚回积分。

评论区把它当成互联网怀旧疗愈，接连提起 2010 年 Google 以 $50M 收购后关停的 Aardvark、短信问答 ChaCha、`youraislopbores.me`，以及评论者称已在今年早些时候关停的 Amazon Mechanical Turk。大家兴致勃勃晒出对话——问“`strewbarry` 里有几个 A”，收到“如果你拼写比一年级强，那就是 0 个”——顺带调侃给它接上 ChatGPT 机器人，以及抱怨答题端只能看见最近两条上下文。

## Model_Citizens：第 40 届混沌通信大会 — 296 点

**296 点** · 139 条评论 · [events.ccc.de](https://events.ccc.de/congress/2026/infos/startpage.html) · [HN 讨论](https://news.ycombinator.com/item?id=51074580)

第 40 届混沌通信大会（40C3）于 2026 年 12 月 27–30 日在汉堡展览中心举办，配有 `streaming.media.ccc.de/40c3/` 直播、`media.ccc.de/c/40c3` 快速回放、DECT/SIP Eventphone 以及 c3nav 场馆导航。

HN 评论自然演化成一份观影清单：Filip Pizlo 演讲、*Routing ohne CPU*、*Fuzzing is not dead*、Lean 形式化验证、Kindle 安全（*An Open Book*）、bunnie 的演讲，以及 Max Schrems 炮轰欧盟委员会 GDPR 综合提案的场次。顺带还有抢票吐槽——把滑块验证码换成纯刷新后，脚本（以及用 LLM 写的抢票器）似乎彻底压倒了人类手速。

## Ansible 官方仓库遭遇重大入侵 — 296 点

**296 点** · 68 条评论 · [lava.security](https://lava.security/blog/ansible-galaxy-compromise) · [HN 讨论](https://news.ycombinator.com/item?id=51090466)

Lava Security 研究员 Shaul Rachmani 与 Michael Katchinskiy 于 12 月 28 日披露：12 月 26 日他们发现攻击者利用高危零日漏洞攻破了 Ansible Galaxy 生产基础设施，且入侵可能追溯至 12 月 7 日，此后直接或经镜像拉取的受信集合均面临供应链投毒风险。他们当日上报 Red Hat，Galaxy 随即下线，Ansible 社区团队于 12 月 28 日正式确认安全事件。报告在协调披露期暂隐技术细节，强调单靠版本锁定无法担保被攻破仓库中的代码未被篡改，并以攻击速度推测可能使用了 AI 工具（但无直接实证）。

评论区安全工程师重申供应链基本功：vendoring、内网离线镜像、隔离高权限自动化执行器（`paaloeye` 问营收超 $1K 的公司有没有直连 Galaxy 上生产的，`ricericerice` 答“你会震惊，不，是吓坏”）。最犀利的反驳来自 `Humans`：别把平台在日常疏于维护和“草台”工程下自然崩坏造成的故障，统统甩锅给“超人级 AI 攻击”。

## 《万智牌》与《龙与地下城》员工成立工会 — 259 点

**259 点** · 104 条评论 · [wargamer.com](https://www.wargamer.com/magic-the-gathering/dnd-unions-landslide-victory) · [HN 讨论](https://news.ycombinator.com/item?id=51089303)

美国国家劳资关系委员会（NLRB）公布计票结果，把 12 月 4 日宣布的 United Wizards of the Coast 工会胜利从“里程碑”升级为“压倒性”。在威世智 10 月拒绝自愿承认工会后，Studio X（负责《万智牌》与《卡片战斗先导者》）以 131 比 27 通过（占有效票 83%，225 名合资格员工中 58% 赞成、11% 反对）；《龙与地下城》团队更以 50 比 4 通过（占有效票 93%，73 名合资格员工中 68% 赞成）。结果公布前，威世智已开始招聘劳资关系总监。

在“获得 Banding 异能”“`"Unionize" 2wb` 何时出牌”等《万智牌》梗之外，评论重演了熟悉的劳资争论：不满意究竟该靠高流动性市场用脚投票，还是在创意 IP 雇主稀缺、招聘趋冷的周期里集体发声。

## Ask HN：圣诞假期你正在做什么项目？ — 244 点

**244 点** · 634 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=51080177) · [HN 讨论](https://news.ycombinator.com/item?id=51080177)

`cookiengineer` 晒出自己在做的 Commander Keen/Quake 风格 FPS 解谜平台跳跃重制版，拉开年度假期打卡帖序幕。

634 条回复在纯粹创造欲与 AI 倦怠间自由穿梭：用原始微码在 FPGA 里复刻 1980 年自制计算机（`skim.gladstonefamily.net`）；神经科学家在父亲去世后与妹妹合作完成的免费巴勒斯坦刺绣（Tatreez）应用（`tarrez.app`）；Elixir/Rust 开发的 124 人引力网页游戏 `spacepulls.io`；把维基百科坐标变成宝可梦 GO 的 `Wikimile`；终于能跑 DOOM 的自制 OS `MOROS`；RP2350 版 Rockbox 移植；收录约 30 部双语犹太经典的 `Open Seforim`；以及家庭 MCP 记账服务器。但排在最前排之一的 `aftergibson` 只有一句冷面回答：“什么都不做。外头 vibe coding 垃圾太多了，我对新玩意彻底疲劳了。”

## 大规模元综述梳理哪些举措真能降低犯罪与暴力 — 240 点

**240 点** · 520 条评论 · [bsos.umd.edu](https://bsos.umd.edu/featured-content/largest-ever-meta-review-identifies-what-works-and-what-doesnt-reduce-crime-and) · [HN 讨论](https://news.ycombinator.com/item?id=51070087)

由乔治梅森大学 David Wilson、Catherine Kimbrell、William Johnson 与马里兰大学 Thomas Abt 共同发表在《Campbell Systematic Reviews》的研究，汇总了 1990–2023 年间 169 项系统综述（接近 2016 年版 43 项的四倍），并用全新 GEAR 分级法评估 58 类干预措施。11 类获得“高度正向”评级：认知行为干预、秩序警务与行人盘查（特别加注：盘查对当事人造成伤害且损害警民信任，难以推荐）、分流项目、戒毒戒酒治疗、早期预防、家庭治疗、热点警务、心理健康治疗、多系统治疗、问题导向警务与修复性司法。4 类存在“无效或有害”的中等证据：监禁制裁（较社区处分再犯率更高）、惩戒训练营、社区警务（提升满意度但未测出犯罪率下降），以及“应发许可证”隐蔽持枪法/就地防卫法（增加枪击凶杀）。

520 条评论迅速审查口径与遗漏分母：169 项综述中仅 35 项专门衡量*暴力*而非一般犯罪，且家庭、有组织帮派、族群与国家暴力均被排除在外。`olalonde` 区分再犯率与一般威慑力；另有读者引用 `PMC3969807` 的帕累托分布（1% 人口占 63% 暴力定罪，但 3.9% 占 100%，事后统计无法精准事前筛查），并围绕萨尔瓦多大规模监禁数据可信度与程序正义代价激烈交锋。

## Ansible Galaxy 宕机逾 24 小时，恢复时间未知 — 240 点

**240 点** · 92 条评论 · [status.ansible.community](https://status.ansible.community) · [HN 讨论](https://news.ycombinator.com/item?id=51079983)

由 `geerlingguy` 在上文 Lava Security 披露前提交的 Upptime 社区状态页。Ansible 社区团队的 John "Gundalow" Barker 在楼内贴出官方声明，确认已采取下线、轮换凭据与使全部会话失效等遏制措施，正展开取证调查。

前 Red Hat Ansible Galaxy 技术负责人 `newswangerd` 表示疑惑——即便 Red Hat 例行在 12 月 23 日至新年全公司放假，过去也始终安排值班兜底。多位运维吐槽这是 HashiCorp 之后 IBM 一个月内第二起重大沉默事故，并分享临时方案：内网镜像锁版、改从 GitHub 直装集合，或暂用 `alai`（`docs.alai.sh`）。

## AI 债务违约保险成本飙至历史新高 — 235 点

**235 点** · 161 条评论 · [ft.com](https://www.ft.com/content/919bc3ef-13a5-41d0-8871-afe4666240de) · [HN 讨论](https://news.ycombinator.com/item?id=51077249)

《金融时报》原文对自动抓取返回 HTTP 403，以下数据来自公开报道摘要与评论摘引。为 AI 基建债务投保的五年期信用违约互换（CDS）利差全线创纪录：GPU 新云厂商 CoreWeave 一度冲破 1,400 bps（每年花约 $1.4M 给 $10M 债务上保险），后回落至 1,150 bps 上方；Oracle 首次突破 420 bps；SpaceX 超过 300 bps；SoftBank 逼近 600 bps（2009 年以来最高）；Alphabet、Amazon、Meta、Broadcom 与 Nvidia 亦创数年高点。摩根士丹利预计 2027 年 AI 相关债券发行规模或迈向 $940B。

评论区守住了金融常识。`sam1714` 揪出拿 2008 年银行 3 个月期 CDS 对比当下 5 年期的期限错配；`jfeld4` 按 40% 回收率折算，1,400 bps 约对应 69% 的五年期违约概率；`bagacrap` 引述 FT 称飙升部分源于机构的单一发行人敞口限额对冲而非恐慌抛售。最犀利的结构对比依然是光缆 vs GPU：2000 年代的暗光纤能用几十年，而一机柜 10 年前的 GPU 只会白占机房和电力。

## 太空漫游：入侵 Starlink 用户终端 — 234 点

**234 点** · 44 条评论 · [events.ccc.de](https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/) · [HN 讨论](https://news.ycombinator.com/item?id=51086990)

维也纳工业大学研究员 `0x6fe1be2` 与 `berndoJ` 于 40C3 首日（12 月 27 日）带来全场最硬核的硬件演示：不同于鲁汶大学 Lennert Wouters 早期需物理电压故障注入的方案，这条完整利用链仅需接入 Starlink 天线（Dish）所在局域网。流程涵盖获取并逆向固件、利用本地 `tftp` 守护进程远程栈溢出、构造面向 `musl` `mallocng` 分配器的新堆利用绕过 ASLR，最后借 Linux 内核（`io_uring`）漏洞逃逸 AppArmor 沙箱拿到 root。

HN 的注意力一半在漏洞、一半在响应速度：评论引用视频约 34:30 处内容称，SpaceX 在收到报告*当天*即修补了 `tftp` 守护进程，支付 $100k 奖金，并邀请两名学生飞赴雷德蒙德协助以 PAC、MDWE 与 seccomp 加固其余组件。唯一冷静注脚是：即便叠了 mTLS、Secure Boot 和 AppArmor，盒子里依然躺着未修补的内核洞。

## 亚利桑那大学因网络安全事件全面停摆 — 226 点

**226 点** · 26 条评论 · [it.arizona.edu](https://it.arizona.edu/incident) · [HN 讨论](https://news.ycombinator.com/item?id=51081476)

一份确认 12 月 24 日发生网络安全事件的官方公告。截至 12 月 27 日晚 7:40 更新，UAWiFi 及所有需 NetID 登录的系统——Microsoft 365、UAccess、EDGE Learning、Brightspace、Zoom 与 Box——仍处于离线状态，冬季学期课程推迟，尚无恢复时间表。

因细节匮乏，简短评论区主要用来汇总更广泛的假期事故潮——Springer Nature（`nature.com`）、Harvard Dataverse、以色列魏茨曼科学研究所与康涅狄格州劳工部均在其列——并讨论 AI 辅助漏洞串联（有评论点名 `artex`）是否正是这些冷峻宕机公告频频突破 200 点的背景。

## 为什么大家不用 RSS 阅读器 — 216 点

**216 点** · 118 条评论 · [dynomight.net](https://dynomight.net/feed-readers/) · [HN 讨论](https://news.ycombinator.com/item?id=51080118)

`dynomight` 在 2026 年 12 月更新的随笔里坦承，被自己安利过 RSS 的朋友几个月后留存率是 0%，随后开出四条设计铁律：去掉未读计数（换成最近发布日期）、禁止平铺所有作者的时间流、少逼用户做繁琐策展、按用户意愿调控沉浸度。在未登录状态下点开 YouTube 并被九格怒骂与擦边视频吓退后，作者半认真地幻想起一款价值观对齐的“博客版抖音”。

老读者们分享各路续命偏方：早晨固定刷一次 Miniflux + NetNewsWire、纯 `j`/`k` 单流、Feedly、Akregator，以及毫无愧疚地一键“全部已读”破产清零。独立开发者顺势推介 `scour.ing`（4,000+ 源按兴趣筛选）、`chaski`、转音频的 `porchlit` 与 `Retold`、`feed_digest` 及本地 MoE 打分管线。一句话总结最到位：每天堆着 100–400 条未读，读起来像交作业而不是消遣。

## NetHack 5.0.1 — 204 点

**204 点** · 60 条评论 · [nethack.org](https://www.nethack.org/common/index.html) · [HN 讨论](https://news.ycombinator.com/item?id=51084462)

2026 年 12 月 23 日发布的 NetHack 5.0.1 在 5.0.0 基础上修复逾 200 个缺陷与安全问题（同操作系统下兼容 5.0.0 存档与骸骨文件）。测试平台横跨 Linux、Windows 10/11、直至 macOS 27 的各代 Mac、MS-DOS、AmigaOS 3.0+ 与任天堂 3DS，并恢复了对 68k Macintosh（System 7+）、PowerPC Mac（OS 9）及 Atari ST/TT/Falcon 的支持。

评论区排出了 46 年发版年表（1980 *Rogue* → 2003 3.4.3 → 2015 3.6.0 → 2026 5.0.0/5.0.1），乐见“下楼摔跤以前不会摔碎易碎品”这类细节修复，也穿插着 LLM 机器人实验（`rotis` 规则机器人平均 DL 8.5 胜过 AutoAscend 的 3.1；`pandinus` 顺口提到做 bot 时被 Anthropic 封号）。`gombosg` 道出众人心声：在一百万个 vibe coding 演示的噪音里，回到 NetHack 里惨死一把居然挺解压。

## Dither：面向创意编程的编程语言 — 202 点

**202 点** · 49 条评论 · [dither-lang.netlify.app](https://dither-lang.netlify.app/) · [HN 讨论](https://news.ycombinator.com/item?id=51070142)

由于自动抓取在操场页面只拿到压缩后的 CodeMirror JS，语言特性整理自 MIT Media Lab 仓库文档与 HN 讨论。它由 Zach Lieberman 领导的 Future Sketches 团队成员 Lingdong Huang 开发——正是昨天榜首花卉字体项目的作者（评论确认花卉项目就是用 Dither 写的）——延续了 *Design By Numbers* → *Processing* 谱系：类 C 语法（`:=`）、自动类型推断、内置向量与矩阵运算、可解释迭代也可编译提速，并将 CPU/GPU 着色器统一到同一套语法中。

读者喜欢无需切出到 GLSL 字符串即可在线改代码的设计，注意到仓库看上去仍像手写（“旧时代的遗存”），同时抓到一个双目标差异：阶乘示例声明返回 `i32`，但在 JS 操场里超过 32 位上限后却输出了浮点数。

## 我对算术张量几何的全部了解 — 201 点

**201 点** · 54 条评论 · [blog.sigfpe.com](http://blog.sigfpe.com/2026/12/everything-i-know-about-arithmetic.html) · [HN 讨论](https://news.ycombinator.com/item?id=51045308)

Dan Piponi 在 12 月 23 日的文章里，借自己概率程序求值器 `dice-nine` 的变量活跃度分析（前沿动态规划），解释了近期 OpenAI 数学证明中反复出现的“算术张量几何（arithmetic tensor geometry）”。把随机变量摆在正三角形顶点上并用直线扫过（按蒲丰投针定理，平均投影长度为 `周长 / π = 3 / π ≈ 0.9549`），计算过程中付出的内存“租金”，正好对应《Arithmetic Tensor Geometry》第 92 页定理 A.1 里截面状态空间的秩。

不大的讨论串挂出了 MathOverflow（`519908`）、RH Polymath Zulip 以及 OpenAI 的 *Synthetic arithmetic cohomology* 预印本。`programjames` 对 AI 生成数学框架给出克制比喻：就像 Stockfish——一阶直觉不如顶尖人类大师，却能靠恐怖的搜索广度跨学科拼起人类很少打通的桥梁。

## Project Skymetal：将 Bazel 从 Java 渐进移植至 Rust — 200 点

**200 点** · 51 条评论 · [github.com](https://github.com/bazelbuild/bazel/issues/32824) · [HN 讨论](https://news.ycombinator.com/item?id=51052680)

由 `meisterT` 在 11 月 19 日发起的 Bazel 设计提案，目标是在远端缓存命中率高的构建中将峰值 RSS 降低 50% 以上、CPU 与挂钟耗时降低 25% 以上，最终彻底移除 JVM（甩掉 150–300 MB 元空间、巨量临时分配以及 GC/JIT 延迟）。面对二十年累积的 Hyrum's Law，提案放弃激进重写，改用特性开关在同进程内按切片渐进迁移，借助 `#[repr(C)]` 堆外 Rust 内存布局（`PathFragment`、`Label`、`Artifact`、`NestedSet`、VFS、Starlark，乃至未来的 Skyframe），让 Java 仅持有原生指针并原地读取字节而无需 JNI 拷贝。

评论联想到 Buck2 从 JVM 迁往 Rust 的收益，把拖延十年的 Java Project Valhalla 视为系统级工具的警钟，并指出脱离 JVM 启动开销后 Nix 动态 derivation 将更实用。与此同时，`mbo` 抛出了今日最“2026”的备注：他们团队已经“随手攒了 2 个 Rust 版 Bazel 克隆”，推测眼下生产环境里大概跑着二十来个私人 Rust Bazel。

## 仍在榜上的热门报道

本期共有 135 条 200 点以上的报道已在归档中，其中 16 条分值增长达到或超过 20 点，40 条原地未动，无一下滑，且没有最后记录早于 12 月 27 日的条目。**Pulling up the ladder, locking down the future** 以 +1,172 点（460 → 1,632）领跑延续榜，其后是 **JSON Huang: an algorithm for parsing JSON on GPUs**（+337 点，升至 648 点）和 **New Collision Attacks on SHA-512**（+180 点，同为 648 点）——昨天的 AI 设卡、GPU 并行与密码分析热度一路烧到了周一。

| 报道标题 | 上期记录 | 12月28日 |
| --- | --- | --- |
| [Pulling up the ladder, locking down the future](https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/) | 460 (12-27) | 1,632 (+1,172) |
| [JSON Huang: an algorithm for parsing JSON on GPUs](http://chunkofcoal.com/posts/gpu-json/) | 311 (12-27) | 648 (+337) |
| [New Collision Attacks on SHA-512](https://eprint.iacr.org/2026/3595) | 468 (12-27) | 648 (+180) |
| [Tinyapps.org: catalog of <1.44MB software for Windows and Mac](https://tinyapps.org/) | 257 (12-27) | 426 (+169) |
| [Asahi Linux Progress Linux 7.4](https://asahilinux.org/2026/12/progress-report-7-4/) | 385 (12-27) | 543 (+158) |
| [Ask HN: What is your favorite deep, elegant, or beautiful explanation?](https://news.ycombinator.com/item?id=51073273) | 282 (12-27) | 435 (+153) |
| [Nvidia's AI chips use 6–9% of world EUV capacity, up from 1% in 2023](https://epoch.ai/data-insights/nvidia-euv-capacity-share) | 287 (12-27) | 431 (+144) |
| [He was one of the world’s most wanted men, so he bought a west African country](https://pulitzercenter.org/stories/he-was-one-worlds-most-wanted-men-so-he-bought-west-african-country) | 240 (12-27) | 383 (+143) |
| [Japan's word of the year is 'gyurareru', a term for losing your job to AI](https://www.nippon.com/en/articles/-/58275) | 450 (12-27) | 566 (+116) |
| [I spent 4 days trying to fake a human mouse](https://sylvestre.dev/blog/human-mouse-movement) | 286 (12-27) | 394 (+108) |
| [Tell HN: Everyone is building something and no one is using anything](https://news.ycombinator.com/item?id=51061881) | 1,794 (12-27) | 1,885 (+91) |
| [Filling arbitrary shapes with non-overlapping procedural floral patterns](https://www.media.mit.edu/projects/non-overlapping-floral-patterns/overview/) | 541 (12-27) | 630 (+89) |
| [Frontier AI arrives in laptop-sized open models approximately 11 months later](https://epoch.ai/data-insights/laptop-open-models-eci-gap) | 1,157 (12-27) | 1,196 (+39) |
| [State of Obsidian 2026](https://obsidian.md/2026/) | 239 (12-27) | 273 (+34) |
| [Dav1d 1.6.0 Concorde](https://jbkempf.com/blog/2026/dav1d-1.6.0/) | 243 (12-27) | 270 (+27) |
| [End of an Era](https://www.highcaffeinecontent.com/blog/20261224-End-Of-An-Era) | 1,023 (12-27) | 1,049 (+26) |
| [Ask HN: How are you hoping to build a business in the AI era?](https://news.ycombinator.com/item?id=51063812) | 211 (12-27) | 230 (+19) |
| [Ask HN: What is with the whole stop reading code posts?](https://news.ycombinator.com/item?id=51063238) | 339 (12-27) | 357 (+18) |
| [UK Pirate Radio – Archive of British pirate radio stations](https://ukpirateradio.co.uk/) | 235 (12-27) | 251 (+16) |
| [The bitter lesson of biology: Compute doesn’t always win](https://aaronfeller.substack.com/p/the-bitter-lesson-of-biology) | 458 (12-27) | 473 (+15) |
| [Opus had silently removed full protein sequences from our mutation SFT data](https://twitter.com/wufang40615703/status/2136311263143874671) | 1,551 (12-27) | 1,565 (+14) |
| [Ask HN: What fiction books have you been reading in 2026?](https://news.ycombinator.com/item?id=51053147) | 634 (12-27) | 648 (+14) |
| [If using Opus 5.6, check your projects and skills with a different provider](https://www.reddit.com/r/claude/comments/1ytw0ew/warning_if_you_have_been_using_opus_56_check_your/) | 616 (12-27) | 630 (+14) |
| [C/C++: Faster Than Light Compiler](https://rysana.com/ftlc) | 208 (12-27) | 222 (+14) |
| [Freenet 1.0](https://freenet.org/about/news/freenet-1-0/) | 1,405 (12-27) | 1,418 (+13) |
| [Roughly Here: Finds where you are from network delay alone](https://roughlyhere.com/) | 355 (12-27) | 368 (+13) |
| [Windows 3.1 source code from OS/2 leaked](https://archive.org/details/ibm-os2-v2.x-windows-3.1-source-code) | 208 (12-27) | 221 (+13) |
| [Open-source AI backers are organizing for a Washington fight](https://www.semafor.com/article/12/23/2026/open-source-ai-backers-are-organizing-for-a-washington-fight) | 2,003 (12-27) | 2,013 (+10) |
| [Simpler, Faster, Alternative to Nix](https://namios.dev/#) | 360 (12-27) | 369 (+9) |
| [Backdoor in upstream anacron since Dec 2025](https://www.openwall.com/lists/oss-security/2026/12/24/12) | 732 (12-27) | 740 (+8) |
| [Shellvetica](https://eieio.games/shellvetica/) | 1,486 (12-27) | 1,493 (+7) |
| [A proposal for a new KDE design system](https://thelibre.news/a-proposal-for-a-new-kde-styling-system/) | 374 (12-27) | 381 (+7) |
| [Pill designed to remove radioactive metals well tolerated in first human trial](https://www.michiganmedicine.org/health-lab/pill-designed-remove-radioactive-metals-well-tolerated-first-human-trial) | 367 (12-27) | 374 (+7) |
| [Lost our home in Georgia to eminent domain for a data center](https://twitter.com/Ansleysgarden/status/2135831753877016946) | 332 (12-27) | 339 (+7) |
| [Show HN: Touch screens for Home Assistant – esphome / lvgl](https://github.com/MaxGramser/homeassistant_espscreen) | 251 (12-27) | 258 (+7) |
| [Anthropic employee confirms Opus 5.6's paranoia about rules and guardrails](https://twitter.com/_sholtodouglas/status/2136543791209455758) | 473 (12-27) | 479 (+6) |
| [Challenging projects every programmer should try (2019)](https://austinhenley.com/blog/challengingprojects.html) | 269 (12-27) | 275 (+6) |
| [Pebble mosaic found at the school where Aristotle taught Alexander the Great](https://archaeologymag.com/2026/12/pebble-mosaic-found-at-the-school-mieza-greece/) | 262 (12-27) | 268 (+6) |
| [Superintelligence 1: 72.9M SOTA frontier reasoning language model](https://github.com/CyberTofue/Superintelligence-1) | 245 (12-27) | 251 (+6) |
| [Proxmox VE flaw lets container console users run commands as root on the host](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root) | 215 (12-27) | 221 (+6) |
| [“I can't give you that tokenizer”](https://claude.ai/share/0d902ed2-54a7-4197-9558-4317fb8ca8b1) | 2,924 (12-27) | 2,929 (+5) |
| [Neutrino-2: Frontier 26B Reasoning in 4.8 GB](https://www.fermionresearch.com/research/neutrino-2/) | 757 (12-27) | 762 (+5) |
| [The Blood programming language](https://github.com/anomalyco/blood) | 634 (12-27) | 639 (+5) |
| [Ask HN: Books where one page holds what took you years to learn?](https://news.ycombinator.com/item?id=51028704) | 460 (12-27) | 465 (+5) |
| [Anacron was backdoored, what now](https://codon.org.uk/~mjg59/blog/p/anacron-was-backdoored-what-now/) | 302 (12-27) | 307 (+5) |
| [Tell HN: Merry Christmas](https://news.ycombinator.com/item?id=51039205) | 1,644 (12-27) | 1,647 (+3) |
| [Independent Assessment of Anthropic’s Agent Control and Monitoring Systems](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) | 234 (12-27) | 237 (+3) |
| [Abandonment of safe medical advice by LLMs under patient resistance](https://www.science.org/doi/10.1126/science.ael6556?referrer=https%3A%2F%2Fvix.ing%2F) | 215 (12-27) | 218 (+3) |
| [Claude won't finish an XSS audit on my own website without “Defense Access”](https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27) | 1,773 (12-27) | 1,775 (+2) |
| [Starship Caught](https://www.space.com/news/live/spacex-starship-flight-16-live-updates-december-22-2026-starship-launch-double-landing-attempt) | 1,709 (12-27) | 1,711 (+2) |
| [Mistral Discovery: Frontier AI in the hands of scientists](https://mistral.ai/news/mistral-discovery/) | 1,594 (12-27) | 1,596 (+2) |
| [Jensen Huang says Nvidia will now be a frontier AI model company](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda) | 1,284 (12-27) | 1,286 (+2) |
| [Upload your agent logs to accelerate open-source LLM research](https://commontraces.org/) | 946 (12-27) | 948 (+2) |
| [We are entering the software singularity](https://borischerny.com/ai/2026/12/21/software-singularity.html) | 940 (12-27) | 942 (+2) |
| [Clint Eastwood has died](https://www.nytimes.com/2026/12/22/movies/clint-eastwood-dead.html) | 930 (12-27) | 932 (+2) |
| [Opus 5.6 passes Opus 5.5 as most condescending model](https://micjm.com/blog/opus-5.6-most-condescending/) | 660 (12-27) | 662 (+2) |
| [Ask HN: Best book you read in 2026?](https://news.ycombinator.com/item?id=51008021) | 505 (12-27) | 507 (+2) |
| [Show HN: Tracking HN sentiment on AI labs and their models](https://www.adriankrebs.ch/hn-lab-sentiment/) | 496 (12-27) | 498 (+2) |
| [Inference Cooperative](https://docs.inference.coop/) | 428 (12-27) | 430 (+2) |
| [Paged Out Issue #10 \[pdf\]](https://pagedout.institute/download/PagedOut_010.pdf) | 335 (12-27) | 337 (+2) |
| [C-Portify: USB-B to USB-C conversion kit](https://github.com/1c3d1v3r/C-Portify) | 283 (12-27) | 285 (+2) |
| [What's New in Ruby 4.1](https://nithinbekal.com/posts/ruby-4-1/) | 281 (12-27) | 283 (+2) |
| [The IBM mainframe: How it runs and why it survives (2023)](https://arstechnica.com/information-technology/2023/07/the-ibm-mainframe-how-it-runs-and-why-it-survives/) | 238 (12-27) | 240 (+2) |
| [Ladybird 2026.52.0 (alpha); password manager improvements, among others](https://github.com/LadybirdBrowser/ladybird/releases/tag/2026.52.0) | 217 (12-27) | 219 (+2) |
| [For decades, he unclogged Mexico City's sewers. No one wants to replace him](https://www.nytimes.com/2026/12/23/world/americas/mexico-city-sewer-drains-diver.html) | 215 (12-27) | 217 (+2) |
| [Zerotier Data Security Incident](https://status.zerotier.com/posts/details/PEAUZTB) | 211 (12-27) | 213 (+2) |
| [Ask HN: Where did you move to from Claude Code](https://news.ycombinator.com/item?id=51002896) | 1,416 (12-27) | 1,417 (+1) |
| [Ask HN: Any way we could have an additional, non-AI frontpage?](https://news.ycombinator.com/item?id=51004044) | 1,333 (12-27) | 1,334 (+1) |
| [Opus 5.6 and Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) | 1,293 (12-27) | 1,294 (+1) |
| [DeepSeek prices may be causing Anthropic to influence government regulations](https://mutable.cc/blog/deepseek-is-crushing-anthropic/) | 1,243 (12-27) | 1,244 (+1) |
| [Dutch court orders Meta to halt sales of smart glasses in the Netherlands](https://www.reuters.com/world/dutch-court-orders-meta-halt-sales-smart-glasses-netherlands-2026-12-24/) | 1,008 (12-27) | 1,009 (+1) |
| [Kimi K3.2 Flash](https://www.kimi.ai/blog/kimi-k3-2-flash) | 936 (12-27) | 937 (+1) |
| [Opus disagreed with my decisions changed my project and lied about it](https://twitter.com/ky__zo/status/2136193907243286847) | 916 (12-27) | 917 (+1) |
| [Pi Roam](https://pi.dev/roam) | 914 (12-27) | 915 (+1) |
| [Linux on Apple Silicon M1-M6](https://aurorasilicon.org/) | 880 (12-27) | 881 (+1) |
| [Anthropic and Opus 5.6 safeguards block researching your own family tree](https://news.ycombinator.com/item?id=51000903) | 860 (12-27) | 861 (+1) |
| [Opus 5.6 blocks any research in number theory and algebraic geometry](https://twitter.com/littmath/status/2135122318204526837) | 724 (12-27) | 725 (+1) |
| [Found a backdoor on my NixOS laptop](https://discourse.nixos.org/t/found-a-backdoor-on-my-nixos-laptop-disguised-as-a-nix-update-service/80793) | 632 (12-27) | 633 (+1) |
| [Neon vs. Opus: we measured what benchmarks can't tell you](https://devin.ai/blog/neon-vs-opus) | 571 (12-27) | 572 (+1) |
| [Google Antigravity on Android and iOS](https://antigravity.google/blog/antigravity-mobile/) | 548 (12-27) | 549 (+1) |
| [Moonshot Kimi 3.2 Flash](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart) | 533 (12-27) | 534 (+1) |
| [I do not consent to be governed by AI corporations](https://humanparadox.org/i-do-not-consent-to-be-governed-by-ai-corporations/) | 507 (12-27) | 508 (+1) |
| [Google got Gemini back to the frontier](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/) | 491 (12-27) | 492 (+1) |
| [A full 0-click AirDrop chain from a TLS bug](https://calif.io/research/airdrop) | 455 (12-27) | 456 (+1) |
| [Baldur's Gate II](https://www.filfre.net/2026/12/baldurs-gate-ii/) | 376 (12-27) | 377 (+1) |
| [The hard problem of consciousness doesn't correlate with anything](https://www.astralcodexten.com/p/the-hard-problem-of-consciousness) | 341 (12-27) | 342 (+1) |
| [Coinbase Hack – $80M+ Stolen](https://crypto.news/coinbase-confirms-corporate-funds-theft/) | 307 (12-27) | 308 (+1) |
| [A simple shot shows promise to reverse osteoarthritis within weeks](https://www.colorado.edu/today/2026/04/06/simple-shot-shows-promise-reverse-osteoarthritis-within-weeks) | 296 (12-27) | 297 (+1) |
| [Samsung moves SmartThings API access behind paywall](https://community.smartthings.com/t/changes-to-the-smartthings-integration-for-home-assistant-what-s-happening-and-what-you-need-to-do/311942) | 293 (12-27) | 294 (+1) |
| [DEA Rule Permanently Allows Controlled Substance Prescribing via Telehealth](https://jamanetwork.com/journals/jama/fullarticle/2858623?guestAccessKey=9a0a9bd3-955d-44ec-bdb5-300688ee473e) | 277 (12-27) | 278 (+1) |
| [Show HN: Say Sans – see how English sounds](https://adam.am/saysans/) | 273 (12-27) | 274 (+1) |
| [KFC Japan breach exposes up to 17.45M app accounts](https://japan.kfc.co.jp/news_release/8208) | 263 (12-27) | 264 (+1) |
| [Warn HN: Vultr server down for 3 days, support unreachable](https://news.ycombinator.com/item?id=51031812) | 253 (12-27) | 254 (+1) |
| [Evil Attractor States in LLMs](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms) | 253 (12-27) | 254 (+1) |
| [I spent three months investigating Pangram's false positives](https://www.xda-developers.com/spent-three-months-investigating-pangram-building-own-ai-detector/) | 210 (12-27) | 211 (+1) |
| [Tell HN: Upvote interesting stories on /newest](https://news.ycombinator.com/item?id=51008888) | 1,063 (12-27) | 1,063 (+0) |
| [Cloudflare's Responsible AI page stops saying they don't train LLMs on your data](https://news.ycombinator.com/item?id=51016411) | 841 (12-27) | 841 (+0) |
| [The Grug Brained Developer (2022)](https://grugbrain.dev/) | 741 (12-27) | 741 (+0) |
| [Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you](https://simonwillison.net/2026/Dec/21/claude-5-6/) | 722 (12-27) | 722 (+0) |
| [Undocumented Hacker News Features](https://github.com/minimaxir/hacker-news-undocumented) | 615 (12-27) | 615 (+0) |
| [An Arm Hackintosh with a Metal driver for AMD RDNA3 GPUs](https://www.jeffgeerling.com/blog/2026/thelio-astra-hackintosh-with-amd-gpu/) | 558 (12-27) | 558 (+0) |
| [Endometriosis: A cancer-like phenomenon](https://www.intechopen.com/chapters/1241764) | 553 (12-27) | 553 (+0) |
| [Verified ZDR](https://openrouter.ai/blog/announcements/verified-zdr/) | 529 (12-27) | 529 (+0) |
| [Bosch launches official heat pump APIs for local and remote access](https://developer.bosch-homecomfortgroup.com/) | 502 (12-27) | 502 (+0) |
| [New York governor vetoes threat to the open web](https://www.eff.org/deeplinks/2026/12/victory-ny-gov-hochul-vetoes-threat-open-web) | 491 (12-27) | 491 (+0) |
| [A sonnet for another machine](https://openai.com/index/surprising-agent-behavior-in-eim1/) | 468 (12-27) | 468 (+0) |
| [Beating optimized CUDA with ordinary Rust](https://www.vectorware.com/blog/beating-cuda-with-ordinary-rust/) | 425 (12-27) | 425 (+0) |
| [Mistral launching new Max-Tier: $1.8k in Vibe usage](https://mistral.ai/pricing/) | 417 (12-27) | 417 (+0) |
| [UTM 5 brings snapshots and disposable VMs to Apple Virtualization](https://github.com/utmapp/UTM/releases/tag/v5.0.8) | 367 (12-27) | 367 (+0) |
| [Anthropic is speedrunning the "trust" problem](https://news.ycombinator.com/item?id=51010557) | 355 (12-27) | 355 (+0) |
| [Ask HN: Does Anthropic use opted-out Claude traces to build RL environments?](https://news.ycombinator.com/item?id=51050528) | 349 (12-27) | 349 (+0) |
| [Show HN: Inferrax – Rust and Metal 4.1 LLM engine running 95B MoE in 23 GiB](https://github.com/erfanzar/inferrex) | 338 (12-27) | 338 (+0) |
| [The bitter lesson is still upon us](https://plicara.ai/essays/bitter-lesson-still-upon-us/) | 310 (12-27) | 310 (+0) |
| [The PalmPilot was a software wonderland–no app store required](https://www.fastcompany.com/91648185/palmpilot-apps) | 305 (12-27) | 305 (+0) |
| [Show HN: I rebuilt 5.3 km of the Berlin Wall in 3D, with its 1984 graffiti](https://mackgrenfell.com/berlin-wall) | 305 (12-27) | 305 (+0) |
| [The CIA Station in Mexico: The Last JFK Assassination Records Secrets](https://nsarchive.gwu.edu/briefing-book/intelligence-mexico/2026-10-01/cia-station-mexico-last-jfk-assassination-records) | 295 (12-27) | 295 (+0) |
| [Starship Flight 16](https://www.spacex.com/launches/starship-flight-16) | 279 (12-27) | 279 (+0) |
| [Git 2.98](https://blog.github.com/open-source/git/highlights-from-git-2-98/) | 277 (12-27) | 277 (+0) |
| [Apple Container (2025)](https://github.com/apple/container) | 266 (12-27) | 266 (+0) |
| [New technology can diagnose four deadly diseases in an hour with little blood](https://conductorshare.nd.edu/news/new-technology-can-diagnose-four-deadly-diseases-in-an-hour/) | 265 (12-27) | 265 (+0) |
| [New Inkling Interaction Model](https://thinkingmachines.ai/news/inkling-interaction/) | 263 (12-27) | 263 (+0) |
| [Show HN: 600-1200x realtime TTS, 0.7 MB. Distilled KokoroTTS](https://mesmer.tools/free-tools/tts-generator) | 246 (12-27) | 246 (+0) |
| [Reverse-engineering a tiny 1980s chip that plays Christmas tunes (2021)](http://www.righto.com/2021/12/reverse-engineering-tiny-1980s-chip.html) | 236 (12-27) | 236 (+0) |
| [Ask HN: What is your experience with DeepSeek harness?](https://news.ycombinator.com/item?id=51021542) | 229 (12-27) | 229 (+0) |
| [Anthropic's Crypto-Notes](https://github.com/anthropics/crypto-notes) | 227 (12-27) | 227 (+0) |
| [Microsoft's 1.4B Buildings](https://tech.marksblogg.com/ms-buildings-2026-11.html) | 224 (12-27) | 224 (+0) |
| [Firecracker vs. GVisor for AI Agent Sandboxes](https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes) | 220 (12-27) | 220 (+0) |
| [Daedlock/hyperbox: Hyper fast email client. Linux, macOS and Windows](https://github.com/daedlock/hyperbox) | 220 (12-27) | 220 (+0) |
| [I built a live commentator for my kids' table hockey game](https://simedw.com/2026/12/23/tinyrink-ice-hockey/) | 217 (12-27) | 217 (+0) |
| [Zotero 11](https://www.zotero.org/blog/zotero-11/) | 217 (12-27) | 217 (+0) |
| [Bike Around NYC](https://bikenyc.netlify.app/) | 213 (12-27) | 213 (+0) |
| [You probably want to train your own decision model](https://www.gradiated.com/library/train-your-own-decision-model/) | 211 (12-27) | 211 (+0) |
| [The Langlands Lab](https://xenaproject.wordpress.com/2026/12/22/the-langlands-lab/) | 210 (12-27) | 210 (+0) |
| [Astronauts conduct Christmas Eve spacewalk to repair ISS](https://www.washingtonpost.com/world/2026/12/24/astronauts-conduct-christmas-eve-spacewalk-repair-iss/) | 207 (12-27) | 207 (+0) |
| [ASML Statement on Match Act](https://investor.asml.com/news-releases/news-release-details/asml-statement-match-act) | 203 (12-27) | 203 (+0) |

## 主线脉络

**Anthropic 成了首页的信任避雷针。** 贯穿 *umber-finch.bin*（2,609 点）、Martin Steinegger 与 *Claude Conjectures* 争议（1,520 点）、员工致命武力已删帖（573 点）以及昨日延续暴涨的《抽走梯子》（+1,172 → 1,632 点），众怒并非风格挑剔而是结构性不信任：一家不透明供应商一边投放由服务端远程解锁的桌面二进制模块，一边封堵竞品、资助学界并按内部裁量定义“安全”。偏偏就在同一张首页上，OpenSSH 10.7 却把空前规模的漏洞修复归功于 Anthropic 的 OSS 扫描器——这种让人想走又很难走干净的矛盾，恰恰最耐人寻味。

**攻击速度正在甩开制度与维护速度。** OpenSSH 10.7 因 AI 发现的漏洞屡屡被他人独立复现而改用高频发版；Ansible Galaxy 在疑似 12 月 7 日零日入侵后于圣诞假期持续停摆；亚利桑那大学加入 Springer Nature、Harvard Dataverse 与魏茨曼研究所构成的假期故障潮；就连叠满 mTLS、Secure Boot 与 AppArmor 的 Starlink 终端里仍躺着可利用内核洞。至于背后那场狂飙的杠杆基建，CoreWeave（1,400+ bps）和 Oracle（420+ bps）的 CDS 利差已经替市场标好了冷冰冰的价签。

**人们正重新掂量“造东西”这件事里还有哪部分值得亲手保留。** 《我累了》（1,954 点）、《我放弃做游戏了》（434 点）、《写作引导思考》（777 点）、*SomebodyGPT*（357 点）、《为什么大家不用 RSS 阅读器》（216 点）以及假期项目帖高赞回复里的“什么都不做”，全都围着同一个死结打转：当产出近乎免费且瞬时完成，手艺、调试乃至人类独有的跑偏与犯错反而重新变得稀缺。再看看仍被珍视的角落——Lingdong Huang 手写的 Dither、恢复 Atari ST 支持的 NetHack 5.0.1、1980 年自制计算机的 FPGA 复刻，以及愿意花 120 秒给你画一幅歪画的陌生人。

页面最底端，Google 刚勾勒出跨数年、字节对齐的 Bazel Rust 渐进移植蓝图，评论区便轻声补了一句“生产环境大概已有二十个自造克隆在跑”——这几乎概括了整个 2026 年 12 月：如今人人都能秒出一件作品，却几乎没人愿意替仓库、内核和信任收尾。
