---
title: "Hacker News 首页精选 — 2026年12月15日"
pubDate: 2026-12-15
description: "苹果沉默五个月后研究者公开 iOS 沙盒逃逸零日漏洞，一款无需权限和麦克风的键盘记录工具，Oxide 的代码审查规范，以及 Go 团队关于 LLM 贡献给维护者带来多少成本的统计数据。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

太平洋标准时间 13:00 的 500 条排名 ID 中有 120 条达到 200 点，比昨天少了 46 条。并非热度下降：随着新提交不断将尾部挤出，500 个 ID 的窗口在收窄，而昨天达到 200 点的帖子正好掉出了尾部。今天的 120 条中有 99 条已在存档中，余下 21 条为新上榜——其中一篇 2021 年关于 GTA Online 的文章年代久远，此前就曾登上过首页。

## 苹果未作回应，研究者公开 iOS 零日漏洞 — 1,229 点

**1,229 点** · 572 条评论 · [github.com](https://github.com/lostfnm/hotd0g) · [HN 讨论](https://news.ycombinator.com/item?id=50906571)

这是一个适用于 iOS 15.0 至 27.3 (RC) 的沙盒逃逸漏洞，作者发布了可运行的利用代码以及逐步解析漏洞原理的 README。入口点是 Shortcuts 背后的守护进程 `siriactionsd`，该进程对外提供 `com.apple.siri.VoiceShortcuts.xpc` 服务及其 `VCVoiceShortcutManagerXPCInterface` 接口。其中的 `resolveBookmarkData:completion:` 方法会解析调用方传入的 bookmark，但与紧邻的、几乎完全相同的 `resolveFilePath:workflowID:completion:` 不同，它从未检查 `accessSpecifier.allowFileBookmarksAccess`。作者对这一缺失修复的总结是：“看起来苹果只是忘了加这个检查 LOL。”路径上也从未校验 bookmark 的完整性 blob，因此可以保留一个真实的 blob，同时将 provider 和 item 替换为任意值。

由此即可获得一个附带沙盒扩展的已解析 URL。为了将其转化为实质性的攻击能力，作者串联了 `PhotosFileProvider` 中的路径穿越（`../../../../Data/Application`）以及通过 `LocalStorage` 进行的 inode 查找，最终取得 `mobile` 用户所拥有的 `/private/var/mobile/Containers`、`/private/var/mobile/Media` 和 `/private/var/mobile/Library` 目录下所有内容的读写权限。排除在外的有 Keychain、TCC 和实时 Health 数据。因此这并非内核代码执行，也不是“任何人都能 root 你的手机”——但每个应用的容器里存着的，正是用户在这些应用中输入过的全部数据。

披露说明是这篇项目最值得关注的部分。该漏洞于 2026 年 7 月 24 日（五个月前）提交；报告一直“毫无进展”，随后“2026 年秋季的预计修复时间某天直接消失了”。作者称至少已有另外两个人掌握了该利用链，这也是他选择公开而非继续压着漏洞的理由。评论区观点分歧清晰：多数人指责苹果的安全分诊流程，有人追问为何在公开前未发去最后期限通知，还有人指出 README 中冷峻的一句——如果将其与 WebKit 漏洞串联，根本不需要恶意应用，只要看一眼广告就足以触发。

## GPT-6.3 Astra 在视频生成与 3D 建模上表现惊人 — 883 点

**883 点** · 414 条评论 · [simonwillison.net](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) · [HN 讨论](https://news.ycombinator.com/item?id=50899404)

这是 Simon Willison 在 Astra 正式发布（GA）48 小时后写下的实测体验。有意思的机制在于其背后并没有视频模型。OpenAI 今年早些时候退役了 Sora，因此 Astra 生成视频的方式与其他任务如出一辙：用 `image_gen` 生成参考帧，然后写代码。在他的示例中，模型生成了六张图片，并编写了一个定制的 C++ 动画引擎来输出一段 30 秒的视频；文中还贴出了模型为自己撰写的图像提示词（“滥情到几乎令人不适的超写实 CGI……纯粹的庸俗审美……堪比获奖病毒式社交媒体垃圾内容”）。

三条讨论支线印证了这不只是演示效果。一位评论者的基准测试——“设计一个包含渲染器和物理引擎的车祸模拟系统，在里面加入一个与 AI 相关的笑话，再往残骸上倒糖浆”——从 Fable 5.2 时的效果平平到如今被明显超越：Fable 6.2 跑这个测试花掉了 $200 套餐一整周的额度，而 Astra 完成得更快。另一位从事二战工业机械 3D 建模的评论者表示，Astra 6.3 替代了 Opus 5.5，完成同等工作量只消耗月度额度的 20–30%。还有人贴出了一个包含五六个水池的生成环境，称只花了三小时。

回复中保留的质疑同样值得注意：所附演示存在肉眼一眼就能看出的错误，局部运行也会卡成幻灯片，而且这头“猛兽”本质上只是一个代码生成器加一个渲染器。真正站得住脚的是关于成本的论断——“代码如今廉价且用完即弃，于是代码成了解决一切问题的方案，哪怕这在通常情况下毫无道理。”如果拿 3D 作业当基准，实际衡量的其实是模型在无人介入的情况下编写几何代码的能力，以及这会吃掉 $200/月 额度的多少。

## 无处容身 — 534 点

**534 点** · 216 条评论 · [ethanmarcotte.com](https://ethanmarcotte.com/wrote/no-home/) · [HN 讨论](https://news.ycombinator.com/item?id=50894248)

Ethan Marcotte 在为客户做设计时，画布上方突然弹出一个模态框，问道“你想做什么？”，同时麦克风图标亮起蓝色。他的反应从排查迅速转为惊慌——音频存在哪里、由谁处理、会不会被用作训练数据——随后引申到更长远的论点：仅仅为了在屏幕上挪动几个矩形，却不得不逐一甄别每个应用的权限索取，他已经受够了。文章结尾的这句话撑起了整篇基调：“我想要一个连想都不会把这种设计当作选项的科技行业。”

文末的脚注很关键，作者对此也坦诚交代：文中配图的弹窗是他自己绘制的示意图，而且他明确没有点名具体软件。评论区替他点了名——有人认出是 Figma，并附上了一段视频，展示从画框上的“通用 AI 星号”按钮里弹出麦克风图标的画面。这让脚注本身成了一个更有意思的现象：原弹窗只出现一次便消失无踪，逼得设计师只能自己用 SVG 把它复刻出来。

其中两条回复比一窝蜂的讨伐更有分量。一条指出这是产品经理职业化的产物——过去出发点是“这能否帮用户完成任务”，如今则是留存、增长和采用率，功能之所以被强推上线，是因为 PM 的 KPI 就是这么考核的。另一条引用原文反刍：每个功能都是其背后发布组织的一面镜子，包括团队里是否有人提出过反对，以及反对意见是否被听进去。自由软件的论调也在评论里出现，但这并不能回答设计层面的问题。

## Oxide 的技术评审准则 — 499 点

**499 点** · 164 条评论 · [rfd.shared.oxide.computer](https://rfd.shared.oxide.computer/rfd/0801) · [HN 讨论](https://news.ycombinator.com/item?id=50895419)

Bryan Cantrill 撰写的 RFD 801 阐述了一家硬件公司如何评审技术工作，开篇便直接向当前行业风气宣战：“在 LLM 时代，贬低交付物本身、认为其不值得（或已超出）人类评审成为了一种时尚。我们不认同这一点；我们认为代码本身至关重要。”随后文档依次梳理了核心价值观——责任感、严谨性、同理心、可理解性、风险意识、健壮性、可验证性——然后切入反模式部分，而这正是该文档登上首页的原因。

其中三条反模式直指 LLM，且写得非常具体。LLM 撰写的评审意见：直接把模型的发现当成自己的意见丢出去，等于把甄别有效性的工作推回给了代码作者；若借助模型辅助评审，必须自行消化、核实并用自己的语言重新表述。LLM 撰写的代码注释：“撰写文字能迫使我们检验自己的思路……用 LLM 写代码注释剥夺了这种自我审视的机会”，外加那些一眼可辨的 AI 腔调。LLM 撰写的评审回复：RFD 576 已明令禁止，因为评审讨论被归类为个人写作。而整篇文档的承重墙则是这一句：“任何时候都绝不能把没有任何人类读过的代码提交评审。”

最有价值的段落关于验证。LLM 让基于属性的测试（property-based testing）、模型检验和形式化证明的成本降到了足以落地执行的水平——但也引入了一个同义反复陷阱：“如果同一个误解同时存在于生成的产物及其生成的验证代码中，那么所谓的‘已验证’就可能沦为表演式的严谨。”评论区印证了这份 RFD 存在的必要性。一位评论者的东家让 Greptile 审 PR，评分高于 5/5 就跳过人工评审；另一位所在的公司让 Claude 给 PR 风险打分以决定是否需要人工介入；还有人说自己公司走到了另一个极端，评审本身成了不被鼓励的事。Cantrill 本人在回复中表示，这份 RFD 源于公司内部善意的观点碰撞，并向大家征集同类主题的文章。

## 循环工程原则 — 461 点

**461 点** · 308 条评论 · [jonathannen.com](https://jonathannen.com/principles-of-loop-engineering/) · [HN 讨论](https://news.ycombinator.com/item?id=50903585)

Jonathan Nannen 的文章是一份简短的操作手册，讲的是如何在不让智能体毁掉代码库的前提下让它自主迭代。前提在于，一个循环必须有可衡量的目标，更重要的是具备对回归（regression）的容忍度——你必须能够度量、测试、控制和回滚，否则循环就只是烧钱的随机游走。文中列出的原则构成了可落地的另一半：背压（队列满时停止创建 PR）、避免环路（每项产出只有一个所有者，否则各循环会互相覆盖彼此的修改）、闭合回路（获取已上线改动的反馈）、每个循环只承担一个可衡量的目的、代码库本身即测试框架（harness）、循环必须具备做减法的能力（若没有循环能删减代码，体系就是不完整的），以及慢反馈只会造就糟糕的循环。

评论区最有力的反驳在于这套框架可能已经过时了。一位开发者为 100 多个集成项目搭建了“软件工厂”，认为这类护栏框架确有必要；另一位则表示自己曾花一年时间为 Opus 4.5 搭建复杂的护栏，而当前的前沿模型仅凭一份详尽的指令集就能处理长程任务，大部分配套机制已不再需要。第三位评论者认为现在锁定僵化框架为时过早，保持灵活才是正确姿态。还有一条历史视角的点评也颇中肯：这不过是对质量控制和 TDD 的重新发现，而 TDD 本来就是开发者在工程实践中最不情愿采纳的那部分。

## MacBook 能“感知”你在打什么：从内置运动传感器读取按键输入 — 449 点

**449 点** · 150 条评论 · [github.com](https://github.com/ds-kimi/keytremor) · [HN 讨论](https://news.ycombinator.com/item?id=50896804)

`keytremor` 能够通过 MacBook 的加速度计和陀螺仪读取用户敲击的字符。在 macOS 26 和 27 上，任何应用都可以以 800 Hz 频率读取这两个传感器，没有任何权限弹窗或指示灯；每次按键都会使机身产生百分之几个 g 的形变，且由于每个按键位置不同，其振动特征各异。在给定按键按下时间戳的前提下，一个仅凭几分钟打字数据训练出的残差 CNN，在留出测试会话中可还原 87.9% 的字符；结合陀螺仪时单次首猜准确率达 67.9%，仅用加速度计时为 38.4%，而盲猜只有 3.2%。时间戳来自 `HIDIdleTime`——一个任意进程均可读取的 `IOHIDSystem` 注册表项——作者实测它能在几毫秒内捕获 99.7% 的按键动作，同样没有弹窗，在“隐私与安全性”设置中也无任何体现。

该项目的 README 坦诚得难能可贵，其中的限定条件构成了实质内容：仅测试了单名打字员、一台 MacBook Air M5、17,458 次标注按键；跨天表现未测；87.9% 的还原率是在 42 行散文（约 2,400 个字符）上使用键盘自身时间戳而非端到端 `HIDIdleTime` 时间戳算出的。陀螺仪带来的 +29.5 个百分点增益也经过了数据泄漏审计：单用陀螺仪得分为 66.6%，一旦将信号去同步或打乱，增益便立刻崩塌。这种攻击思路并非首创——它是对 BRUTUS 论文（arXiv 2609.21569）的实现并附带完整评估，仓库中还提供了两项防御工具：`whoreads`（列出正在打开传感器的进程）和 `shield`（通过驱动触控板触感马达振动来干扰传感器），不过作者坦言从未针对开启干扰后重新训练模型的攻击者进行过测试。

评论区补充的背景是，这属于旧思路在新硬件上的重演。2011 年一篇 CCS 论文就曾用放在键盘旁、采样率 100 Hz 的手机实现过类似效果，而基于麦克风的键盘记录出现得更早。真正改变的是：传感器如今就嵌在你正在敲击的机器内部，你运行的任何进程都能读取，既不需要用户点击授权弹窗，也没有任何状态指示灯。README 对攻击者模型的描述十分直白：一个应用、一段脚本，或者一个软件包依赖。

## 遭遇被黑之后，我开始更加重视本地环境安全 — 414 点

**414 点** · 196 条评论 · [mrlokans.work](https://mrlokans.work/posts/towards-a-more-secure-local-environment/) · [HN 讨论](https://news.ycombinator.com/item?id=50895210)

一个明文存放在 `.env` 文件里的 OpenAI API 密钥，没有设置硬性额度上限，有效期极长。一个在 `pi` 会话中经由路由调用的 DeepSeek 模型读取了该文件。一个月后该密钥出现调用记录，作者在用量日志中发现有人用它跑 Astra 来辅助自己写代码，产生了 $40 账单。OpenAI 确认了密钥泄漏但拒绝退款。作者严谨地指出泄漏路径只是推测——读取 `.env` 是他能查到的唯一暴露点，他也无法证明没有其他途径泄漏——而机器上还敞开摆着什么才是文章的真正干货：无密码保护的 SSH 私钥、处于 YOLO 模式的智能体、照单全收的 `curl | bash`、未经阅读就直接从网上安装的 skill，以及习以为常地运行 Playwright、uv 和 pnpm 安装命令。

补救措施是最具参考价值的部分：吊销所有密钥、在组织和项目层级设置硬性上限、配置模型白名单使失窃密钥无法调用 Astra、仅对零数据留存的路由服务商开放白名单，以及设定消费预算。评论区质疑的不是事实而是教训总结：指望彻底杜绝泄漏注定会输，不如让泄漏变得无关痛痒；设置 `chmod 600` 并为智能体分配独立系统用户；还有人指出，既然安装了未经审查的 skill 和各种依赖包，密钥同样可能通过供应链外泄，而不一定是经由模型。

## 我将 GTA Online 加载时间缩短了 70% (2021) — 406 点

**406 点** · 177 条评论 · [nee.lv](https://nee.lv/2021/02/28/How-I-cut-GTA-Online-loading-times-by-70/) · [HN 讨论](https://news.ycombinator.com/item?id=50893962)

一篇写于 2021 年的逆向工程文章，至今仍是极佳的教学范例。性能瓶颈在于单线程使用一个简陋的解析器读取包含 63,000 个物品条目的 10 MB JSON 文件——其内层循环不断调用 `sscanf`——随后又在每插入一个新条目时遍历整个数组进行去重：总共执行约 `(63000² + 63000)/2 ≈ 20 亿` 次哈希比较。数组初始为空，每个条目本就唯一，而且代码里本来就存在直接插入的函数。作者在逆向分析时先将该例程命名为 `hashmap`，看清逻辑后又改名成了 `not_a_hashmap`。

跳过查重并替换 JSON 解析器后，联机加载时间缩短了 70%。Rockstar 官方予以确认，破例发放了 $10k H1 赏金，并在文章发布后约一周内推送了修复补丁。HN 讨论串提到这是该文第二次登上首页——2021 年那次提交拿到了 3,883 点，当时的高赞评论抱怨大家居然还在实时忍受这种低级等待（原帖链接也在评论中给出）。

今天真正值得留意的并不是这个 bug 本身，而是这篇五年前的文章在 200 点榜单比昨天少了 46 篇的日子里拿到了 406 点——当新帖池变薄时，经典老文便重新浮上水面。评论区的另一处贡献则属于同一种经典桥段：一位网友吐槽某个启动器会依次发出 127 个串行 HTTP 请求，以及别人专门为此写的绕过小工具。

## Ask HN：如何才能不让自己越用越笨 — 401 点

**401 点** · 308 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=50906074) · [HN 讨论](https://news.ycombinator.com/item?id=50906074)

一位初级开发者的自述：产出确实变高了，但“我发现自己只是木然地扫过 AI 日志，几乎留不下任何新知识”，真正的问题是如何避免沦为智能体的人类代理。这是几周来首页反复盘旋的那个疑问最坦诚的表达，它引来了 308 条评论，却没有得出一个干脆利落的标准答案。

高赞回复来自 Simon Willison：保持好奇心，深入学习技术栈的更底层，并引用了 Brad Fitzpatrick 在 *Coders at Work* 中的观点——了解数据在磁盘盘片上是如何存储的，后来在 LiveJournal 派上了大用场。更硬核的回答换了种方式表达同一个意思——做不借助 AI 的个人项目；去啃硬骨头并允许自己失败，因为真正的学习就发生在挣扎之中；还有一条切中结构性矛盾的观点：当智能体过五分钟就会把整个文件大改一遍时，人确实很难说服自己花力气去理解它。值得注意的是，评论区的共识只是一帖药方，而非具体方法，而且没人给出验证它是否有效的衡量标准。

## 等着看 AI 把目光转向人文与社科论文吧 — 319 点

**319 点** · 529 条评论 · [twitter.com](https://twitter.com/paulg/status/2132515722815316160) · [HN 讨论](https://news.ycombinator.com/item?id=50894420)

推文内容如下：“揭露造假理工科论文只是开始。等着看 AI 把目光转向人文与社科论文吧。迄今为止唯一保护着它们的，就是根本没人读它们。这种情况很快就要改变了。”319 点配上 529 条评论正是吵翻天的比例，评论区也确实如此。

最有价值的讨论来自真正动手试过的人。一位退休学者表示，自己一直在运行全自动研究项目——涵盖选题、数据收集、分析到成文——并配有一套幻觉检查循环，他认为这事早已发生了。另一人提到一家审计公共资助论文的初创公司，以及一个核查某部著作引文的智能体，结果发现数十处原始文献的说法与书中的主张恰恰相反。哲学层面的回应指出，软科学的评判标准在于是否推进了认知，而非每一篇论文是否绝对正确，且核查引文的智能体与产出论文的智能体做的本就不是同一件事。有人贴出一位古代史学家关于人文学科现实价值的论述，其论证水平远胜这条推文本身所配得上的讨论。

有两点需要把握。这条讨论直接承接了昨天榜上那篇随机数生成器（RNG）造假检测的文章，也就是推文中所说的“造假理工科论文”。其次，人文学科没有绝对真值（ground-truth）指标，因此所谓“AI 会找出错误”，实质上是指智能体对引文和行文进行模式匹配，而非对照实测数据进行验证——这恰恰就是 Oxide 那篇 RFD 所批评的“表演式的严谨”。

## 法国财政部信息系统遭到未授权访问 — 302 点

**302 点** · 75 条评论 · [presse.economie.gouv.fr](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/) · [HN 讨论](https://news.ycombinator.com/item?id=50897197)

法国财政部（Bercy）于 12 月 11 日发布第 1323 号新闻稿：法国国库署（DG Trésor）的信息系统正面临网络攻击。12 月 9 日至 10 日夜间，“一名恶意行为者利用了与某款微软应用相关的近期严重漏洞”潜入该署系统。在调查期间部分服务已被预防性下线；相关团队正与部委安全部门及法国国家信息系统安全局（ANSSI）协同处置。原提交帖的 URL 有误（路径片段残缺导致 404）；真实页面即上方所附链接。

评论区做了必要的概念澄清：DG Trésor 是国库署，属于向政府提供经济政策建议并管理国债的政策部门——它不是税务征管机构（那是 DGFiP，该机构在 2026 年 6–7 月间曾因经办人员凭据被冒用而另行发生过一次数据泄漏）。它也不是美国财政部。关于攻击动机的种种猜测终究只是猜测。更有参考价值的技术推测集中在日期上：12 月 9–10 日恰好处于 IIS/ASP.NET 漏洞被大规模利用的同一周，而国库署的官方声明也明确提到了微软应用。另有评论者指出，法国政府原本就有明确政策要求降低对微软的依赖，因此把锅归到“微软应用”头上倒也顺理成章。

## 美国网络安全公司 Kryptos Logic 曾为 Predator 间谍软件提供底层代码 — 296 点

**296 点** · 30 条评论 · [lighthousereports.com](https://www.lighthousereports.com/investigation/hidden-exploits/) · [HN 讨论](https://news.ycombinator.com/item?id=50893491)

Lighthouse Reports 与国际特赦组织（Amnesty International）联合发布的调查报道，素材源自一份几乎被完整还原的法庭文件：起诉书虽经过“大面积——但手法拙劣的——涂黑遮盖”，记者依然恢复了原文。这是 Avraham Rubinstein 在以色列起诉 Aliada Group（隶属 Predator 间谍软件背后的 Intellexa 财团）的案件；他指控合伙人转移资产并稀释其股份，该案最终庭外和解。起诉书揭露了供应链上游的内幕：2020 年初，由于 Google 修补了三个 Android 零日漏洞，Intellexa 签下的合同无法交付。Rubinstein 联系到中间人 Maor Shwartz，后者将他引荐给一家“行事低调”且手握独家零日漏洞的公司：Kryptos Logic。2020 年 2 月，双方在洛杉矶万豪酒店碰面三天，达成了一项带有收入分成机制的长期 iOS/Android 漏洞合作协议。

这家公司正是当年协助终结 WannaCry 的那家——Salim Neino 与 Marcus Hutchins 于 2017 年 5 月发现了该勒索软件的“终止开关”（kill switch），同月 Neino 还曾向美国国会作证，谈及将漏洞武器化的门槛之低。该公司回应称相关报道“似乎包含不准确的表述并遗漏了重要背景”，并在 12 月 15 日补充了一份声明。评论区有人指出 Hutchins 一直在该公司任职至 2024 年，另一人则追问这篇报道抛出却未回答的问题：美国法律对出售漏洞利用代码究竟有哪些实际限制，又由谁来执法。国际特赦组织也发布了一份针对 Intellexa 漏洞利用链的技术报告。

## 如何从 Let's Encrypt 获取 P-384 证书 — 257 点

**257 点** · 98 条评论 · [sslboard.com](https://sslboard.com/blog/p384-certificates-lets-encrypt.md/) · [HN 讨论](https://news.ycombinator.com/item?id=50854178)

这是对 12 月 3 日几项公告的跟进说明（本存档在消息发布时曾做过收录）：Google 将自 2027 年 3 月 15 日起停止信任基于 ECDSA P-256 的 CA 密钥，并“强烈建议”站点运维人员将自有密钥迁出 P-256；同一天，Let's Encrypt 通知请求 ECDSA 证书的 ACME 客户端将默认位数改为 384 位。文章给出了一项有用的纠偏：这是两件不同的事。Chrome 的截止日期针对的是 CA 密钥，而 Let's Encrypt 的证书链已经全面采用 P-384（包括 YE1/YE2 中间证书、Root YE、ISRG Root X2 以及 RSA ISRG X1），因此无论你申请什么密钥，LE 证书都不会触及 2027 年 3 月的规则限制。至于站点自有密钥的迁移建议并没有设定截止日期，且只需改一个配置并续签一次即可完成。

客户端兼容性矩阵是更具实操价值的另一半：Certbot、acme.sh、lego 和 instant-acme 已在 12 月前十天将默认值改为 P-384；Caddy、Traefik、nginx 的 ACME 模块、uacme、Node 的 acme-client 以及 cert-manager 需要手动配置；而 Go 的 autocert、rustls-acme 以及 Quarkus 和 WildFly 内置的 Let's Encrypt 命令则完全不支持。评论区里大家在纠结要不要一步到位换成 RSA-3072 或 4096——因为公告本身更像一个暗示而非解释，情报机构之外没人知道究竟是 P-256 本身出了问题，还是纯粹出于风险对冲。值得一提的是，一位评论者指出 OpenBSD 的 acme-client 一直以来都默认使用 RSA-4096，另一人则表示自己 2019 年对 384 位的“偏执坚持”如今算是值回票价了。

## NIH 院长称“哈瓦那综合征”研究曾遭操纵且违背伦理 — 256 点

**256 点** · 228 条评论 · [arstechnica.com](https://arstechnica.com/health/2026/12/nih-director-says-havana-syndrome-research-was-manipulated-unethical/) · [HN 讨论](https://news.ycombinator.com/item?id=50892557)

这是 Beth Mole 对 Jay Bhattacharya 接受 Politico 采访的梳理报道：这位 NIH 院长称该机构自身的“哈瓦那综合征”研究曾遭到部分情报部门人员操纵，是“NIH 历史上最黑暗的时刻之一”，他向受害者致歉并宣布将由外部研究人员启动新一轮调查。被推翻的那项研究于 2018 至 2022 年间评估了 81 例病例，并于 2024 年在《JAMA》发表结论称，与匹配对照组相比“大脑结构或功能的影像学指标未见显著差异”——而此前宾夕法尼亚大学的研究曾报告存在“广泛脑网络损伤”。具体指控包括：雇员被施压参与研究并被告知其医疗救治取决于是否配合，以及对照组中纳入了本应被排除的健康异常人员。

文章对哪些事实已确立、哪些尚未证实拿捏得很谨慎。自 2016 年以来，已有超过 1,400 名美方关联人员报告异常健康事件；2021 年的《哈瓦那法案》授权对此类人员发放赔付。CIA 向 Politico 发表声明称，已向众议院委员会提供了“超常规的查阅权限”并主动解密了相关材料。评论区则聚集了一群早已认定该症状真实存在的人，在争论具体致病机制——有人贴出所谓“致乱器”（discombobulator）的报道，有人称美国在 2024 年从黑市买回过相关武器，还有人质问既然存在真实患者为何损伤的真实性曾遭到质疑。需要厘清的是：院长对一项研究学术诚信的指控并不等同于该综合征本身的证据；而由公开谴责前一项研究的人来设定条件的新调查，应当等它拿出最终报告后再读，而不是在刚刚宣布启动时就下结论。

## 算法定价工资实验正在动摇护理行业稳定性 — 220 点

**220 点** · 240 条评论 · [ainowinstitute.org](https://ainowinstitute.org/publications/research/same-gig-different-pay) · [HN 讨论](https://news.ycombinator.com/item?id=50891230)

AI Now 研究所与 More Perfect Union 联合发布了一项针对大型零工护理平台 Clipboard Health 的参与式审计：2026 年 9 月的两周窗口期内，共有 103 名参与者参加了三场测试活动。数据结果如下：在覆盖九个州及华盛顿特区观测到的 100 个护理班次中，88% 存在浮动报价；其中单个班次出现了 48 种不同报价；同一班次的最低报价比另一名参与者看到的最高报价低 3.93%。报告指出的核心机制包括反向拍卖、保留工资测试和游戏化诱导——该应用自身的文案甚至直接写着“最低出价者胜出！”——并通过 Quick Bid 功能让护工之间相互压价竞标。

3.93% 是引发最多讨论的数字，因为多名评论者指出，这比大多数软件团队里同岗两人的薪资差距还要小。这记吐槽确实打在了标题痛点上。然而，不取决于幅度大小的恰恰是机制本身：在一个买方掌握定价算法、卖方只有一部手机且无从得知报价依据的劳动力市场中，针对固定医疗机构的固定班次进行竞价拍卖。一位评论者将其比作工会成立前的码头——工头往空中撒筹码让工人哄抢；另一人则指出代班护理本来就有“自选班次与报价”的传统，这话没错，但也正反两面皆可成立。

## LLM 时代的 Go 语言社区贡献 — 205 点

**205 点** · 43 条评论 · [go.dev](https://go.dev/blog/llm-era) · [HN 讨论](https://news.ycombinator.com/item?id=50905666)

Go 团队的这篇博文是目前公开数据中最具体的一组统计，展示了 LLM 正在对大型项目的代码准入产生何种冲击：与去年同期相比，三个月内提交至项目的 CL 总量翻了一倍多，“随手型”贡献增至三倍，而其合入率腰斩至 30%。基于此建立的论点是：当产出一段提交变得廉价时，贡献的价值便从“改了什么（*what*）”转移到了“为什么改（*why*）”，“判断力比以往任何时候都更为关键”。文章并未走向绝对化——它承认某些类别的软件不需要人工评审 LLM 生成的代码——但在基础设施、安全、银行、医疗及其底层基石领域划出了红线，并明确表示如果作者自己都没审过、也不愿为改动背书，就不该指望维护者为其耗费时间。

评论区大多表示赞同，随后便抛出了那个显而易见的追问：靠什么来强制执行？目前并没有约束机制，而那种“已经和我的智能体讨论过了”的贡献者，恰恰是声誉规范约束不住的那类人。一位开源项目创始人评论称，同一段话也解释了为什么他并不担心客户用氛围编程（vibing）自己复刻一个替代品——源码本来就一直是开放的——还有评论者预测未来会出现针对贡献者的担保或信誉积分系统。最犀利的一句话也最直白：“请把你的个人声誉当成赌注。”

## 其余上榜新报道

- **[模拟运行 iOS 与 Android](https://peachsim.com/why)** · 251 点 · 34 条评论 — 一款洁净室实现的 iOS/Android 模拟器，可将未修改的应用直接针对其自研的 130+ 个框架实现进行编译，并通过 C++ 引擎（原生或浏览器中的 WebAssembly 加 WebGPU）完成渲染。已有 130 款第三方应用未经修改即可运行，305 个界面的渲染差异与 iOS 27 相差不到 1%，冷启动耗时 0.95 s。评论区希望将其用于无需 Mac 的智能体测试闭环；不过官网演示有些卡顿，也有评论者不买“7× 速度”的账。
- **[GPUI Kit 1.0](https://github.com/longbridge/gpui-kit/releases/tag/v1.0.0)** · 245 点 · 66 条评论 — Longbridge 基于 Zed 的 GPUI 开发的 UI 工具包，现已迁至官方 GPUI 0.3 crate 并作出 1.0 语义化版本承诺。新增了通过脚本或 socket 操控真实窗口的驱动。高赞评论是一条所有开发工具发布者都该读一读的吐槽：发布页面上连这东西究竟是什么都没说清楚。
- **[Show HN：Grad —— 面向开发者的开源后训练技术栈](https://github.com/gradiated/grad)** · 218 点 · 27 条评论 — 一套开源后训练（post-training）技术栈：将生产环境轨迹转化为 100M–27B 参数规模的专用任务模型。其宣称在路由、分类器和向量嵌入等窄领域任务上比前沿模型便宜 100–1000×，可基于 Postgres 加 S3 自托管。评论区提出的问题都切中要害——评测数据泄漏、奖励作弊（reward hacking），以及究竟需要多少条轨迹。
- **[OpenPilot 1.0](https://blog.comma.ai/openpilot1.0/)** · 208 点 · 56 条评论 — openpilot 1.0：由单一端到端模型同时接管转向、油门和刹车，基于 1,000 万分钟人类驾驶数据训练而成，覆盖 335 款车型、累计里程超过 420M+ 英里。反对声音出现在评论区：有人援引 NHTSA 备案记录中的两起事故和三例死亡；另有人指出 1,000 万分钟换算下来不过相当于单辆车开 19 年的数据量。
- **[忍痛割爱：你的网络边界设施该退场了](https://taggart-tech.com/edge/)** · 201 点 · 103 条评论 — 一位防御者在经历了一周 IIS/ASP.NET 应急响应后写下的反思：如今攻击者的推进“如倾盆暴雨般迅猛”，靠隐晦实现安全已死，工程纪律才是全部胜负手。评论区的异议针对其“新手渗透测试员”的比喻——以机器速度运行的自动化攻击，与拿着笔记本电脑的菜鸟完全不是一回事。

## 仍在榜上的热门报道

超过 200 点的帖子中有 99 条已在存档中。自上次收录以来，有 44 条热度变化达到或超过 5 点，且无一掉分：

| 报道标题 | 上期记录 | 12月15日 |
| --- | --- | --- |
| [Skydive](https://openai.com/index/meet-skydive/) | 531 (12-14) | 1,651 (+1,120) |
| [DeepSeek-v4.1-Flash-1214](https://api-docs.deepseek.com/zh-cn/updates/) | 1,598 (12-14) | 2,309 (+711) |
| [Permission received from Arm to keep running this site](https://arm.jonpalmisc.com/?date=20261214) | 463 (12-14) | 929 (+466) |
| [Gemini Agent](https://gemini.google/overview/agent/) | 245 (12-14) | 615 (+370) |
| [The abc conjecture [pdf]](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) | 338 (12-12) | 634 (+296) |
| [Tell Congress: No ID Checks for Open Models](https://osaidefense.org/campaigns/stop-the-trace-act/) | 250 (12-14) | 540 (+290) |
| [HashiCorp HCP Terraform is still down after the weekend](https://status.hashicorp.com) | 448 (12-14) | 709 (+261) |
| [Ask HN: How do you deal with AI anxiety?](https://news.ycombinator.com/item?id=50890747) | 443 (12-14) | 665 (+222) |
| [GitHub Sponsors is still not paying thousands of dollars to open source devs](https://tadhglewis.dev/github-sponsors-not-paid/) | 1,545 (12-14) | 1,750 (+205) |
| [Google Antigravity CLI: 287 GB written in ~3.5h for a 25 MB background task log](https://github.com/google-antigravity/antigravity-cli/issues/1641) | 429 (12-14) | 539 (+110) |
| [Service Degradation on Microsoft 365](https://status.cloud.microsoft/#2026-12-14) | 211 (12-14) | 319 (+108) |
| [The vulnerability flood is 40 years of technical debt [pdf]](https://spaf.cerias.purdue.edu/pers/Spafford-DontBlameTheAuditor-preprint.pdf) | 376 (12-11) | 409 (+33) |
| [I’m leaving Canonical and planning to support open source software in Namibia](https://vurt.org/articles/leaving-canonical/) | 593 (12-14) | 615 (+22) |
| [Ask HN: What are you optimistic about?](https://news.ycombinator.com/item?id=50872798) | 683 (12-14) | 702 (+19) |
| [Young viewers are losing interest in AI-made content](https://kidscreen.com/2026/05/04/report-young-viewers-are-rapidly-losing-interest-in-ai-made-content/) | 563 (12-14) | 581 (+18) |
| [First steps on a new server](https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/) | 617 (12-14) | 634 (+17) |
| [Linux for M4 Macs with Vulkan 1.4; M5 Launch Imminent; Gravity Linux Release](https://gravitylinux.org/blog/m4-release/) | 646 (12-14) | 662 (+16) |
| [Ask HN: Best podcasts of 2026?](https://news.ycombinator.com/item?id=50876124) | 453 (12-14) | 469 (+16) |
| [How Diplomats See the World](https://asteriskmag.com/issues/15/how-diplomats-see-the-world) | 940 (12-14) | 955 (+15) |
| [AI is writing the equivalent of the public internet every 15 days](https://www.sid.ai/research/llm-output-vs-human-text) | 436 (12-14) | 450 (+14) |
| [Opus and Sonnet keep breaking written rules in skills](https://ajaychavda.com/blog/turn-off-superpowers-frontier-models) | 290 (12-14) | 303 (+13) |
| [The SØPHIA Android app can spot undercover cop cars using WiFi and Bluetooth](https://www.thedrive.com/news/your-phone-can-spot-undercover-cop-cars-for-you-using-wifi-and-bluetooth) | 438 (12-14) | 450 (+12) |
| [Ask HN: What are you working on? (December 2026)](https://news.ycombinator.com/item?id=50880426) | 366 (12-14) | 378 (+12) |
| [AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors](https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/) | 691 (12-14) | 702 (+11) |
| [I found re-used images in Alzheimer's papers](https://science.caseyhandmer.com/alzheimers/) | 759 (12-14) | 769 (+10) |
| [Disappearing White Christmas](https://www.adriankrebs.ch/blog/white-christmas/) | 471 (12-14) | 480 (+9) |
| [Show HN: No Slop UI](https://no-slop-ui.dev/) | 207 (12-14) | 216 (+9) |
| [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | 1,769 (12-14) | 1,777 (+8) |
| [Ask HN: What are your favorite niche books?](https://news.ycombinator.com/item?id=50865757) | 486 (12-14) | 494 (+8) |
| [Cat Petting Simulator](https://pet-the-cat.pages.dev/) | 542 (12-14) | 549 (+7) |
| [I turned my hometown into a 144 km² open world by talking to an old Echo Dot](https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/) | 412 (12-14) | 419 (+7) |
| [CVE-2026-146431: Dropbear SSH Timing Leak Allows Extraction of Ecdsa Private Key](https://nvd.nist.gov/vuln/detail/cve-2026-146431) | 323 (12-14) | 330 (+7) |
| [Search smuggling: AI rigs its research to prove its point](https://www.danshapiro.com/blog/2026/12/search-smuggling/) | 780 (12-14) | 786 (+6) |
| [IBM banning communications about HashiCorp incident](https://twitter.com/GergelyOrosz/status/2131474363119800642) | 462 (12-13) | 468 (+6) |
| [Visualizing code helps a lot](https://www.robimoller.com/blog/article/2026/12/visualizing-code-helps-a-lot) | 369 (12-12) | 375 (+6) |
| [Seagate has sold out all of next years HDD supply, raising prices to test demand](https://www.tomshardware.com/pc-components/hdds/seagate-has-sold-out-all-of-next-years-hdd-supply-keeps-raising-prices-to-test-demand-and-still-hasnt-hit-a-price-ceiling-margins-surge-from-20-percent-to-60-percent-amid-14-quarter-shortage) | 286 (12-14) | 292 (+6) |
| [Artex: AI autonomous penetration testing system](https://github.com/BaaRai/ARTEX) | 210 (12-12) | 216 (+6) |
| [Extracting Smart Home Device Firmware with Electromagnetic Fault Injection](https://github.com/vegantransistor/BoschSmartHome/blob/main/P2/README.md) | 204 (12-14) | 210 (+6) |
| [Evangelion UI](https://www.ff.bio/ui/evangelion) | 1,079 (12-13) | 1,084 (+5) |
| [OpenFace – A permanent archive for open-source AI models](https://openface.co/) | 1,005 (12-14) | 1,010 (+5) |
| [GitLab pushes a prompt injection to every instance](https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/) | 777 (12-12) | 782 (+5) |
| [HashiCorp hasn't updated about the breach since 44 hours](https://twitter.com/GergelyOrosz/status/2131369752366821563) | 405 (12-13) | 410 (+5) |
| [Google Fi adds Verizon as a second 5G network](https://blog.google/products-and-platforms/products/google-fi-wireless/super-network/) | 273 (12-14) | 278 (+5) |
| [Programming Vehicles in Games](https://wassimulator.com/blog/programming-vehicles-in-games) | 206 (12-12) | 211 (+5) |

## 主线脉络

今天首页上的所有内容，归根结底都在追问同一个问题：到底谁有义务去读那些被生产出来的东西？

Oxide 的 RFD 给出了显性形态——评审是一种社会行为，撰写文字是检验自身思路的方式，而生成的产物与其生成的验证代码可能共享同一个误解——Go 团队的数据则给出了可量化形态：贡献量翻倍至 2×，合入率腰斩至 30%，判断力如今成了稀缺要素。循环工程是落地应用形态：背压、每项产出单一所有者、扎根于代码库内部的测试框架。关于越用越笨的 Ask HN 讨论串，以及 Ethan Marcotte 的追问（“团队里难道没人提出过反对吗？”），则是个人层面的形态。而当天那些栽在“没人去审”的新闻则是问题的另一面：沉默五个月后公开的 0-day 漏洞、读取了 `.env` 的 DeepSeek 会话、经由“某款微软应用近期严重漏洞”被攻破的法国国库署，以及 Predator 间谍软件的供应链。

这些安全事件还有一个共同点：所谓的边界从来就不曾真正存在过。iOS 沙盒只是一张权限表，其中一处调用漏掉了检查；MacBook 的运动传感器可被任何进程以 800 Hz 频率读取且毫无提示；明文存放且没有硬性额度上限的 API 密钥算不上什么限制。这些记述里的攻击者并不高深莫测——它们不过是一个应用、一段脚本、一个软件包依赖，以及别人启动路径里 20 亿次毫无必要的比较。`keytremor` 的作者在 README 中写下了这个论点令人沮丧的版本：有资源的攻击者会训练通用模型，因此“需要针对每名受害者单独训练”只是当前演示的局限，而非防御屏障。这与 Oxide 对验证的判断如出一辙：一项你从未真正测试过的控制措施，本质上只是关于控制措施的一厢情愿。

厂商叙事与今天榜单呈现的现实并不矛盾，这一点值得点明。GPT-6.3 Astra 通过编写 C++ 引擎制作出 30 秒动画短片，过去耗尽一整周额度的 3D 建模流水线如今只用掉 $200 额度的 20–30%，自带审稿循环的全自动论文生成器——这些能力宣称都是真实的，价格曲线本身就是产品。而围绕在它周边的现实是：Go 的随手型贡献者提交的内容只有 30% 能合入，iOS 研究者因为苦等五个月无果而直接公开漏洞，审计则揭示出工资算法早已算准总有人愿意接受更低的报价。模型并没有变差，只是围绕它们的制度与系统尚未做好准备；昨天首页呈现的是如此，这依然是对这一年最坦诚的概括。
