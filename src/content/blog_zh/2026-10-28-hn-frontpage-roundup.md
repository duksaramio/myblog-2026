---
title: "Hacker News 首页精选 — 2026年10月28日"
pubDate: 2026-10-28
description: "57 篇报道突破 200 点，其中 26 篇为新上榜内容，领衔的是《Wired》对 ICE 监控反 ICE 组织者的调查，以及一次 macOS 更新重新破坏了全球在十一天前撤销的证书的临时修复方案。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

今晚前五页共有 57 篇报道突破 200 点；综合排名窗口与 40 小时时间范围扫描，其中 26 篇为本次综述新收录的内容。今天的两篇重头新闻分别是：一篇基于刑事证据开示文件撰写的《Wired》调查报道，揭露了 ICE 针对明尼苏达州组织者开展的监控行动——获 1,020 点与 810 条评论，为全页讨论最密集的帖子；以及一个单页网站，记录了周一发布的 macOS 27.2 如何撤销了其自身支持文档指导开发者应用的证书临时修复方案。

页面其余内容大致分成两堆。第一堆是只做发布却无法验证的东西：在基准测试中排名 #1 但没有发布日期的前沿模型、标榜为本地 AI 机器但内存上限仅 32GB 的 MacBook "Pro"，以及被当作今日新闻翻炒的两个月前 Bloomberg 关于亚马逊 AI 实验室的报道。第二堆是已经交付、可以实际检验的东西：填补已发表证明中一处缺口的 4,310 万行 Lean 代码、对账了 365 项真实修正案的《美国法典》（US Code）git 仓库，以及马萨诸塞州一台四天内造出五块电路板的机器人。今晚这两类的比例大约是六比一。阅读时请自行斟酌。

## ICE 正在开展反叛乱行动，证据就在被告的证据开示文件中 — 1,020 点

**1,020 点** · 810 条评论 · [wired.com](https://www.wired.com/story/ice-is-running-one-of-the-largest-anti-left-surveillance-operations-in-us-history/) · [HN 讨论](https://news.ycombinator.com/item?id=50272749)

面临联邦共谋指控的十五名明尼苏达州居民的律师通过证据开示程序获取了数十份报告、音频抄本、电子邮件、被截获的 Signal 聊天记录、照片和数据库查询记录，这些材料记录了《WIRED》所称的美国移民与海关执法局（ICE）针对明尼苏达州及其他地区左翼组织者开展的大规模监视行动。三名审阅过这些文件的前执法官员告诉该媒体，此案几乎肯定属于一项更广泛的情报搜集行动的一部分，且早于本届政府 2025 年 12 月向该州部署人员的时间。一位辩护律师直接将其与 COINTELPRO 相提并论。

真正构成新闻的是具体的运作机制，而这些手段并不隐晦。约 120 名国土安全调查局（Homeland Security Investigations，HSI）特工——其中 11 名为卧底——参与了此案，动用了 Reaper 无人机以及通常仅用于洗钱和恐怖主义案件的《爱国者法案》（Patriot Act）调查工具，卧底特工还涉嫌违反法院命令渗透进了教堂。文件点出了两个项目：2 月启动、用于调查针对联邦官员的袭击、跟踪与人肉搜索的 Project Whipple Shield，以及直接导致本案起诉的 Operation Puppet Master。两者均依托于 Operation Keyhole 获批运行——这是圣保罗（Saint Paul）外勤办公室于 2008 年 12 月设立的 HSI 卧底经费机制，迄今已资助至少 77 项调查，截至 2026 年 6 月续期时，正在明尼苏达州及南北达科他州资助六项活跃调查。Keyhole 的授权参数每六个月由司法部（DOJ）与国土安全部（DHS）高级官员组成的委员会审查一次——这是报道中仅见的所谓监督机制，而正是这个委员会在起诉书落地前四个月批准了该项目的续期。

这些活动人士当时在做的事情是：志愿者利用加密 Signal 群组、自制车辆数据库和调度系统来追踪 DHS 车辆。政府将其定性为妨碍移民执法、跟踪并袭击联邦特工的共谋行为。代表被告 Isaac Sant 的律师 Kevin Riach 一针见血地指出了其中的错位：“这还是我第一次遇到被控共谋、同时却在公开巡回演讲的当事人。”该帖最高赞评论梳理了文件中的一条溯源链：一名活动人士在 Fly.io 上部署了车牌查询工具，HSI 调取了 DNS 查询和 Stripe 数据，加上从商业数据经纪商购买的记录，再与明尼苏达州机动车辆管理局（DMV）记录及 Thomson Reuters CLEAR 融合比对，最终锁定了驾驶证号和社会安全号。这根本不是什么共谋案件侦查，而是一套直接对准组织者的数据融合流水线。

需要坦诚说明的局限在于：上述叙述取自辩方提交的法庭文件，这类文件本身具有辩护倾向，政府的说辞并未包含其中。这篇文章记录的是指控，而非司法认定。但文件所记载的规模——项目名称、特工人数、无人机部署、教堂渗透——并不像是一场误会，而整套行动所依据的授权来自一份总统备忘录 NSPM 7，该备忘录起草于一次政治暗杀之后，指示联邦执法机构动用一切可用工具对付批评政府并宣扬“反基督教”思想的人。今晚页面上有两篇关于同一届政府监控行为的报道，分数相差 39 点，且两篇都涉及依法本应公开却未公开的记录。

## Apple 的 git 依然信任其他各方都已撤销的证书 — 906 点

**906 点** · 346 条评论 · [emudhra.we-have-a-problem.com](https://emudhra.we-have-a-problem.com/apple.html) · [HN 讨论](https://news.ycombinator.com/item?id=50271640)

Apple 于 10 月 17 日收到了关于 eMudhra 证书事件的通报。到了 10 月 28 日，Apple 随 macOS 附带的开发者工具——git、curl、python3——依然信任这些已泄露的证书。10 月 26 日发布的 macOS 27.2 不仅没有修复该问题，反而还原了开发者此前应用的手动临时修复措施，使他们再次暴露在风险之中。其他数十个项目（其中许多由志愿者维护）早在几天前就已经发布了修复补丁。

该网站没有长篇大论，而是直接给出了一个验证测试，这正是处理此类问题的正确方式。运行 `git ls-remote https://git-emudhra.we-have-a-problem.com/check.git`：如果返回证书错误，说明你的 git 处于受保护状态；如果列出了提交记录，则意味着你与 GitHub 之间网络路径上的任何人都可以拦截克隆操作、在传输过程中篡改推送内容，并从 URL 中窃取凭据。现场演示的攻击仅用一条命令就能将 github.com 重定向至测试服务器，克隆下来的仓库自带一个以 **INTERCEPTED** 开头的 README。Safari 以及构建在 Apple 网络栈之上的框架已经受到保护。未受保护的是 `/etc/ssl/cert.pem`，而开发工具链中的每一个命令行工具都读取这个文件——并且 Apple 自己的支持文档也警告称，系统更新可能会还原手动修改，因此在库比蒂诺（Cupertino）正式发布修复之前，每次小版本更新后都必须重新应用一次临时修复。

评论区的讨论焦点集中在结构性失效上，而非单个 CA 本身。没人能拿出证据证明这些弱密钥在被所有人信任的十八个月里曾遭利用，甚至有一名评论者坦承，认为它们曾被利用只是自己无法佐证的阴谋论。但真正死掉的是证书吊销机制：CRL 和 OCSP 当初正是为此类场景设计的，如今却双双作为不可行的方案被悄然废弃且没有替代品，于是唯一剩下的手段只剩厂商推送新的根证书包。正如一位评论者拿 macOS 与 Windows Update 对比后指出的，这种差距令人尴尬——Apple 缺乏在整包操作系统更新之外推送小型安全补丁的机制，结果明知某个 CA 存在问题长达十一天，却无法在不要求每位开发者手动编辑系统文件的前提下取消对它的信任。

## Google 发布了全球最强模型，却几乎没告诉任何人去哪里获取 — 543 点

**543 点** · 456 条评论 · [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/) · [HN 讨论](https://news.ycombinator.com/item?id=50276792)

Gemini 4 Carbon 在 Gemini 4 Argon 发布两周后登场。官方给出的数据包括：以 59 分在 Artificial Analysis Intelligence Index v5.0 排名 #1；在用于发现真实漏洞的 SEC-bench Pro 上达到 88.2%；在用于漏洞利用验证的 ExploitGym 上达到 54.8%；在用于补丁修复的 CWE-bench 上达到 71.0%；在 WebDev Arena 达到 1768 分（+89 elo，排名 #4）；在 Terminal-Bench 4.0 上将作弊成功次数压至零（尝试率为 0.4%）；在内部编程环境中高严重性对齐偏差警报减少了约 80%；无依据断言数量仅为 Argon 的一半；在 Gray Swan 间接提示词注入基准测试中攻击成功率为 0.0%（Argon 已低至 0.7%）。首发定价与 Argon 相同，为每百万 token $2/$10，后续将上调至 $4/$20。

接下来是关键所在：Carbon 目前不可用。它本周先向“部分网络防御人员”开放，随后通过名为 Fairwind Program 的项目面向更多合作伙伴开放，再之后才会“尽快”向其他所有人开放。Google 将这种分阶段发布包装成对一个异常擅长发现并利用漏洞的模型的审慎之举——这固然是真实存在的顾虑，同时也极其方便，因为在模型受限访问期间发布的基准测试成绩表，圈外任何人都无法核验。评论区最尖锐的一句话是：“鉴于这个领域发展如此迅速，只晒基准测试却不发布模型毫无意义。如果他们决定一个月后才发布，到时候外面大概率已经有了更强的对手。那些基准成绩也就没那么好看了。”

评论区的另一半声音，则来自那些连自己 supposedly 已经付了费的模型都找不到入口的用户。一位评论者反馈 gemini.google.com 上只提供 3.6 Flash 和 3.1 Pro；另一位在 Workspace 账号里根本找不到怎么调用 Argon；还有人指出这篇公告恰好发在 Alphabet 财报电话会议前两小时。一个月内跨越四个模型搞出三套命名体系，这算不上什么产品策略，真正想用它的人甚至分不清自己究竟处于哪个档位。有一种合理解释是：Google 确实造出了全球最强的编程与安全模型，却因为离不开项目代号和审批队列而无法把它交到开发者手中。这个版本与页面上的每一个数字都能严丝合缝地对上。

## 一款离线运行的求生助手，但 16GB 档位有 36% 的概率答错 — 498 点

**498 点** · 188 条评论 · [brangus.io](https://www.brangus.io/survival-llm) · [HN 讨论](https://news.ycombinator.com/item?id=50264853)

Survival LLM 是一款免费的 Mac/Windows 应用，可将本地模型和应急资料库直接装进你的硬盘：包含约 930,000 篇 Wikipedia 词条、WikiMed、MedlinePlus、FEMA 和 CDC 指南、求生手册、维修指南、iFixit，原始素材约 9GB（安装后占用 19GB）。回答会标注引用来源文章，用户可以点击跳转查看原文段落。安装时会根据内存大小选择模型：128GB+ 内存的 Mac 使用 NVIDIA Nemotron 3.5 Super，32–96GB 使用 Qwen3.8 27B，32GB+ 内存的 Windows 设备使用 Nemotron 3.5 Lightning，16–31GB 则使用 IBM Granite 4.2 8B。

作者做了一件大多数 AI 产品页面不愿做的事：公开了测试题目和得分。二十二道关于停电和急救的问题，在早期版本上进行了盲测评分。两个大内存档位均拿到 21/22，Windows 模型拿到 19/22，而大多数人实际拥有的机器只有 14/22——也就是 64%。落地页的表格里坦诚列出了所有这些数字，这一点值得肯定，哪怕这个数字本身就是一份判决书。在笔记本电脑上有超过三分之一概率出错的求生工具，算不上求生工具，只是一个语气笃定的搜索提示词框。

评论区分为实际安装测试派和讨论产品形态派。实操反馈颇具价值：当被问及如何制作弓钻取火器（bow drill）时，它说对了钻杆、弓和火板，随后却解释说要把钻杆夹在双掌之间搓动——完全无视了弓的存在——还提到要扇动弓钻根本不会产生的火星。另一位评论者盘点了资料库内容：没有枪械或弓箭狩猎资料，没有野外屠宰处理，没有陆军野战手册，也没有复装弹药的内容。还有人指出，用 Kiwix 打包同样文档的纯离线归档体积更小、结果确定，且绝不会产生幻觉。这才是恰当的对比。真正有价值的产品是检索本身；大语言模型只是交互界面，而引入错误的恰恰就是这个界面。

## Apple 发布 M6 MacBook Pro，而规格表本身就是反驳它的论据 — 419 点

**419 点** · 594 条评论 · [apple.com](https://www.apple.com/in/newsroom/2026/10/apple-introduces-the-new-14-inch-macbook-pro-with-m6/) · [HN 讨论](https://news.ycombinator.com/item?id=50261352)

14-inch MacBook Pro 搭载的 M6 芯片规格为：12-core CPU（比 M5 多两个核心）、每核配备神经加速器并采用第三代光线追踪引擎的 12-core GPU、双 16-core Neural Engine、最高 170GB/s 内存带宽，以及最长 24 hours 电池续航。Apple 自家给出的对比项全部对标 M5，且提升幅度都很克制——图形性能快 30%、端侧 AI 快 25%、Neural Engine 提升 1.9x、LLM 首字延迟（time-to-first-token）提升 1.3x。至于那些看起来惊人的倍率（13x、11.7x、3.3x、2.5x），对比对象全都是 2020 M1——一台五年前的机器，也是让图表显得跌宕起伏最省事的办法。

紧接着就是击垮整套宣传话术的那一行：**标配 16GB 统一内存，最高可选配至 32GB。** Apple 正在以端侧 AI 为卖点推销这台笔记本——甚至还放了一张测试 LLM 提示词处理速度的图表——但它无论采用何种量化方式都装不下 70B 级别的模型，甚至在运行 IDE 的同时连中等规模的模型都塞不下。在 2026 年，这是一台起售价 $1,599 以上的机器，它的内存上限却仅仅是严肃本地推理配置的最低门槛。同一周，这家公司还为一款支持触控的 PROLED XDR 显示器单独上线了一个页面，引发了 570 条评论；把这两条讨论放在一起看，HN 首页围绕 Apple 的议论几乎全在谈价格以及桌面一体机是否还有买家，而根本没人谈论芯片本身。

另一种解读也值得听一听，因为这正是 HN 经常低估的角度：170GB/s 的带宽和 12-core GPU 足以应付大多数人实际会跑的 token 预测负载——自动补全、语音转录、图像生成，以及修图流水线里用到的小模型——而且 24 hours 的续航是任何竞争对手都达不到的规格。问题不在于机器本身差，而在于营销话术宣称自己进入了一个硬件根本够不到的赛道，而评论区不到一小时就看穿了这一点。

## 为《美国法典》引入 Git，以及法律究竟如何不同于代码仓库 — 410 点

**410 点** · 222 条评论 · [lexifina.com](https://lexifina.com/blog/git-for-the-us-code) · [HN 讨论](https://news.ycombinator.com/item?id=50268380)

在国会尚未正式颁布为成文法（positive law）的各编之外，《美国法典》（US Code）仅构成法律的初步证据——当两者出现出入时，以《美国法律汇编》（Statutes at Large）为准。法律修订顾问办公室（Office of the Law Revision Counsel）会发布各版修订节点（release point），每个节点均更新至某项具名公法，并且仍在持续重组整部法典。某句话究竟由哪部公法写入，记录在条文底部散文式的修订注释中；某项修改何时生效，则记录在另一处生效日期注释里，如果国会未作明文规定，则默认为颁布之日。Lexifina 的核心主张是：律师应当能够指向法典中的任意一行，直接看到它是谁在何时写下的，以及该条款在历史上任意一天的完整面貌。

他们举出的实例是 `11 USC § 1182(1)` 中关于小企业债务人的定义，这堪称立法混乱的一件微缩杰作。该条款于 2019 年沿用既有债务上限设立；2020 年 3 月《CARES Act》作为临时措施将其提高至 $7.5 million；随后延长至 2022 年 3 月，并于 2022 年 3 月 27 日失效；紧接着国会在 2022 年 6 月将其恢复两年，但仅适用于 2020 年 3 月 27 日当天或之后提起且仍在审理中的案件——相当于回头跨越了刚刚留下的空窗期；到 2024 年 6 月再次到期；经 2025 年 4 月三年期调整后，目前定为 $3,424,000。对于一桩在 2022 年 5 月立案的案件，当时印行的修订节点给出的是较低上限，只有后续颁布的另一部法案才改变了这一答案。

文章引用的研究才是支撑论点的核心支柱，而其结论对任何正在构建法律 RAG 系统的人来说都毫不客气。慕尼黑工业大学（Technical University of Munich）的一项研究发现，模型在回答有关德国成文法的问题时，会套用其训练截断日期之后已被废止的规则，甚至在旧条文才适用于案件事实时依然偏好新条款：其中某个模型在无辅助条件下对截断日期之后问题的正确率仅为 24%，而在系统为其检索出相关法条文本后则升至 87%。更糟糕的是，当同一研究团队让模型将修订法案应用到早期文本版本时，输出结果与官方版本的表面相似度高达 93–99%，但单次修订的精确匹配率只有一半，连续修订链的精确匹配率更是只有五分之一——并且专家在这些“近似命中”的结果中发现了具有重大法律意义的错误。“相似”并不等于“正确”。评论区提出的反驳也值得保留：有评论者指出，法典并不是一个把输出拿来直接运行的程序，立法意图、社会背景以及跨法条权重都是法律含义的一部分，而 diff 无法承载其中任何一项。这话没错——但一个连文本本身都算错的 diff 比没有 diff 更糟，而文本演进机制恰恰是可以被修好的那一部分。

## Tailscale 的 SSH 漏洞属于权限提升，而官方建议是“不要关闭” — 361 点

**361 点** · 186 条评论 · [tailscale.com](https://tailscale.com/ssh-investigation-update) · [HN 讨论](https://news.ycombinator.com/item?id=50264857)

四份安全公告——TS-2026-014 至 017——全部涉及 Tailscale SSH 中的权限提升问题。多数发现具有相似特征：已经获准通过 Tailscale SSH 建立连接的用户，或许能够超越其配置对应的本地用户权限进行操作，进而可能获取更高权限。具体能否利用取决于连接身份获得的授权范围、节点的配置方式，以及 Tailscale 表示仍在核实中的前提条件。官方目前的明确建议是*不要*对所有用户一刀切禁用 Tailscale SSH，临时缓解方案是在 tailscaled 环境中设置 `TS_SSH_DISABLE_FORWARDING=1`，该选项会关闭 SSH 转发功能而不中断 SSH 本身，从而应对其中几项较严重的问题。修复后的客户端计划于 10 月 27 日周二结束前发布。

最有价值的评论来自一位曾在该公司任职、如今在另一家机构负责运维 Tailscale 的工程师：他在修复补丁合入 GitHub 时逐一阅读了代码，结论是风险敞口很窄——它只会在 ACL 授予了某个节点的 SSH 访问权限但未开放通往 sudo 或 root 的路径时才构成影响，而且这些漏洞并不能让原本毫无权限的人获得访问权。这与大多数安全公告习惯营造的叙事正好相反，而且大概率更接近事实。评论区更深一层的争论在于 Tailscale 究竟应不应该自己做 SSH：让同一家厂商同时掌控网络层和内部认证，会重新制造出 VPN 原本试图规避的单点故障，而第三方 SSH 服务端的历史——最近一次就是 Mikrotik——本身就是一部应当直接打包 OpenSSH 而非重新实现它的长篇论证。这两点可以同时成立：漏洞本身影响面很窄，而架构层面的批评同样准确。

## 亚马逊在七月给自家 AI 模型上了生命维持系统，而首页到十月才发现 — 361 点

**361 点** · 276 条评论 · [futurism.com](https://futurism.com/artificial-intelligence/amazon-ai-division-failure-nova) · [HN 讨论](https://news.ycombinator.com/item?id=50261589)

亚马逊旗下的大多数 Nova 模型都处于内部人士口中“维持通电（keep the lights on）”的状态——保留技术支持，但资源投入降至最低——涉及文本模型以及图像和视频生成器。人力和算力正在被重新集中到由 Pieter Abbeel 领导的单一前沿项目上；Abbeel 曾任伯克利机器人学习实验室（Berkeley Robot Learning Lab）主任，其创办的公司 Covariant 于 2024 年被亚马逊吸收整合。报道发布前一周，亚马逊关闭了位于旧金山、拥有 80 人的 AGI 研究站点。整篇文章的叙事框架是：OpenAI 有 ChatGPT，Anthropic 有 Claude，Google 有 Gemini，而亚马逊只有一个 AWS 之外几乎没人听说过的模型。

真正关键的纠偏埋在评论区：**这篇报道所依据的 Bloomberg 原文发布于 7 月 29 日。** Business Insider 的转述版本当时就被提交到过 HN，只拿到 6 个赞和 2 条评论。如今却飙到 361 点和 276 条评论，这更能说明 HN 的注意力周期，而非亚马逊的组织重组。文章里没什么事实错误，只是大量信息已经过时三个月，而把夏天的旧闻翻出来当新消息讨论，几乎每周都会在这个首页上重演一遍。

把时间差搁置一旁，从实质内容看：亚马逊正在认输退出前沿模型竞赛，转而聚焦自己真正擅长的业务——在自家芯片上出租别人的模型，并用机器人自动化仓库。一位评论者的总结——“让别人承担研发和训练成本，然后为自己的硬件收取高额溢价”——不过是重申了 AWS 的核心商业模式，而且这比把资本开支烧在一个基准测试水平类似 GPT-3 的模型上划算得多。另一位评论者在看过帖子后亲自去试了 Nova，发现它从第一个提示词开始就在丢事实并且不断重复自己：“感觉就像 GPT-3 水平之类的。”这等于是一个两年前水准的模型在每六周就迭代一次的市场里竞争，而亚马逊似乎已经决定不再继续假装并非如此。

## 一名人文主义者赢得依据 Title VII 在工作中免用 AI 的宗教豁免 — 337 点

**337 点** · 397 条评论 · [religionnews.com](https://religionnews.com/2026/10/26/in-a-first-a-humanist-granted-a-religious-exemption-from-using-ai/) · [HN 讨论](https://news.ycombinator.com/item?id=50273396)

45 岁的 David Durman 是肯塔基大学（University of Kentucky）的一名研究管理员。当校方开始要求员工在工作流程中使用 AI 时，他在八月依据 Title VII 申请了宗教便利措施，理由是在日常工作中把思考外包给 Claude 和 ChatGPT 机器人违背了他的人文主义信仰。九月，校方批准了这一请求。提供协助的美国人文主义协会（American Humanist Association）认为，这是首例人文主义者获得 AI 使用豁免的案例。（RNS 原网页启用了反爬虫验证，因此此处核心事实均来自全文引述该报道的媒体。）

有意思的细节在于，Durman 其实从未被迫使用过 AI。他是在管理层预期尚未硬化为硬性规定之前先发制人提出申请的，这恰恰准确把握了工具普及的真实运作方式：没人会下死命令强制使用某款工具，他们只是不再为不用它的人保留预算。评论区质量较高的一半正围绕这一点展开。一位评论者写道：“这对他来说当然很好，直到交给他完成的指标在规定期限内仅靠人类思考和推理根本无法达成为止。”另一位则追问：当生产力差距拉大到足以给雇主提供现成解雇理由时，这项豁免还能不能保得住。这些问题切中要害，目前也没有人能给出答案，因为尚无判例法可循——此案从未进入法庭，HR 的一项便利安排并不构成法律先例。

评论区较弱的一半又陷入了划界限的类比游戏——开手动挡汽车、给家里供暖、使用计算器——基本忽略了这项申请范围非常具体，仅针对他作为管理员的个人工作产出。真正新鲜的地方在于对称性：Title VII 最初设立是为了让宗教反对者可以拒绝执行某些要求，数十年来这类申请几乎都来自同一个方向。一位人文主义者用同一条款反制生产力要求，只是把同一套机制调转了方向——而为此感到拍手称快的人应当意识到，它并不会一直只指向他们喜欢的那一侧。

## 马萨诸塞州一台工厂级机器人按需制造 PCB，而且已经稳定运行五年 — 321 点

**321 点** · 161 条评论 · [circuithub.com](https://www.circuithub.com/post/unveiling-the-grid) · [HN 讨论](https://news.ycombinator.com/item?id=50243060)

CircuitHub 的 The Grid 不是那种针对单一产品反复重新配置的固定装配线，而是一整台大型机器人。磁悬浮载具将每块电路板及其元器件在各工位之间运送，依次完成锡膏印刷、贴片、回流焊、焊接与检测，并由机器学习模型、智能体和经典优化器共同负责调度。每块电路板都可以走自己独立的路径，因此一百种不同设计各生产一片的成本，与同一种设计生产一百片的成本一样低，完全不存在换线停机时间。这套系统已经为客户运行了五年，每年制造数千万美元的电子产品——累计 220 万块电路板、贴装 1.5 亿颗元器件、服务 26,000 名工程师。今年其产能还将扩大至 5 倍。

他们公布的价格对比具体到足以让人挑刺，这相当罕见。以一块 4 层电机控制器为例，每块 118 颗元器件、其中 38 种独立物料，包工包料组装五块板并运抵美国地址：The Grid 报价 $630、四天送达；而深圳快板厂的中位报价（含运费及美国关税）约为 $465、九天送达。他们把多出的 $165 解释为买回五天工程师时间的代价。对美国收货地址来说，这个算法成立；但对世界其他地方就不成立了，因为其他地区并不需要支付那笔数字里的关税——正如一位评论者指出的，对于欧洲买家，深圳在价格和时效两条轴线上都赢了。

真正干这一行的评论者发言最值得读。一位从深圳采购 PCBA 的从业者表示，真正的延迟卡在元器件采购而非产线换线，只要料齐了，他的合作工厂一两天就能做完 PCBA；所谓“零换线”的说法也与他见过的 30 分钟换线准备对不上号。另一位评论者指出其设计规则非常苛刻——仅限 1oz 铜厚、不支持埋孔——而这恰恰把他们自己拿来举例子的大电流电机控制器排除在了可制造范围之外。第三位试着去官网询价，结果连注册和 gerber 文件报错那一关都没过。所以结论很明确：自动化能力是真实的，营销拿去对标的只是某个未点名的竞争对手，而真正决定这究竟是一场制造业革命、还是只服务于“规矩电路板”的代工服务的，恰恰是那张长长的工艺限制清单。

## Discord 公开服务器内容进入网页搜索，退出机制却是按全局而非按服务器设置 — 320 点

**320 点** · 197 条评论 · [discord.com](https://discord.com/blog/making-content-from-discoverable-servers-easier-to-discover) · [HN 讨论](https://news.ycombinator.com/item?id=50263854)

可发现服务器（Discoverable Servers）——即成员满 1,000+、存续满八周且活跃度达标的服务器——将从 11 月 16 日起获得一个专属的 Server Web Page。服务器中对所有人可见的频道消息，可能自十二月中旬起出现在这些页面以及网页搜索结果中。管理员现在即可赶在截止日期前进入 Server Settings > Web Presence 将特定频道设为退出。用户可以在 Data and Privacy 下通过一个开关关闭 Channel Messages，但频道*摘要*（summaries）是基于更宽泛的频道话题独立生成的，除非管理员手动关闭，否则仍会继续展示。消息旁不会显示用户名和头像。私有服务器、DM 以及群组 DM 完全排除在外。

“默认开启”就是整件事的全部关键。只要管理员什么都不改，公开频道就会被直接发布出去。从产品角度看这是一个站得住脚的决定，但对那些在 2021 年因为某个有趣的模组社区而加入“可发现”服务器、却从未想过让自己的发言被搜索引擎索引的用户来说，这是个糟糕的决定。评论区里一位服务器管理员直指运营层面的死结：对于那些已经离开服务器的老成员，管理员该如何向他们告知内容即将变得可被搜索？而当用户侧开关是全局生效时，一个人又该如何只退出某一个服务器而不退出另一个？在用户端根本没有按服务器粒度的控制，对已离开成员也完全不存在通知路径。

评论区整体上支持这一举措，而且理由很充分：技术社区从开放论坛大规模迁入 Discord 的围墙花园，让互联网失去了整整十年可被检索的问答积累，此举算是追回了一小部分。反方评论则更加敏锐——真正的风险不是拿去训练 AI，而是去匿名化。如果某人在 GitHub 和一个半公开的游戏服务器里使用了同一个昵称，如今只因一位管理员没有去改动没人投过票的默认设置，他的历史发言就可能被关联到真实身份。Discord 拿到了搜索流量，社区拿到了曝光度，而为此买单的是 2019 年在频道里发过言的普通人。

## Emacs 迎来 50 周年，而纪念文章却写到一半草草收场 — 316 点

**316 点** · 126 条评论 · [technologyreview.com](https://www.technologyreview.com/2026/10/20/1145399/emacs-turns-50/) · [HN 讨论](https://news.ycombinator.com/item?id=50273171)

EMACS 最早于 1976 年运行在 MIT AI Lab 的视频终端上。它的演进脉络是：1962 年 Dan Murphy 为 PDP-1 编写的 TECO（命令均为单个大写字母）；1971 年 Carl Mikkelsen 的 Control-R，实现了持续刷新屏幕而非重新打印整行；1976 年 Stallman 看到斯坦福的 E 编辑器后重写了 Control-R，使每个按键都能执行各自对应的宏；随后 Guy Steele 试图让满实验室彼此分化的宏包就一套标准命令集达成一致。Steele 对这一结果的评价是整篇文章里最精彩的一句话：“我的目标不是打造一个伟大的新文本编辑器。我当时是在试图解决一个社会问题。”

评论区才是真正的五十周年纪念文献。用了三十年的配置文件、1978 年就在 AI Lab 起步至今仍住在 Emacs 里的人、以及人们反复提及的 Magit、ghostel 和 vterm——它们被视为 Emacs 扛过每一波原本注定要淘汰它的浪潮的原因，无论是模态编辑、LSP、Electron 还是图形界面 git 客户端。真正有实质意义的新观察在于，编程智能体反而让 Emacs 变得*更有用*，因为一个自带完整自文档能力、拥有统一扩展机制的 Lisp 环境，恰恰就是 LLM 按需重写你配置文件的理想载体。一位评论者把 AI 称作 Emacs 内部的“能满足任何愿望的仙女”，这要么是关于这个编辑器最贴合气质的描述，要么就是最不祥的预兆。

评论区站得住脚的批评有两条。第一条是文章写着写着自己对主题失去了兴趣：前半段仔细铺陈技术史，随后突然快进收尾，既没有解释这个程序为什么至今仍然活着，也没有交代过去三十年究竟发生了什么。Paul Davis 一针见血：“开头深入挖掘 Emacs 起源的细节，然后突然放弃，直接快进并在一声叹息中收尾。”第二条则针对 Emacs 本身，说得相当坦诚——那些放弃它的人离开的原因几乎都一样：配置和扩展包生态会不断膨胀，直到工具本身变成你的第二份工作。五十年是一项了不起的成就；同时也是长达五十年不断积累理由，让其他人继续选择更简单工具的过程。

## 按比例绘制的财富不平等图表，每 1 像素代表 $5,000 — 314 点

**314 点** · 370 条评论 · [dreamagainusa.org](https://dreamagainusa.org/) · [HN 讨论](https://news.ycombinator.com/item?id=50270764)

这是一个交互式网页，按照每 1 像素对应 $5,000 的比例绘制美国家庭财富，结果最顶层百分位数的柱状条直接冲出画面顶端，整张图表高达 36,842 像素。页面列出的对比基准包括：中位家庭 $211,292；第 99 百分位 $15,033,455；前 1% 家庭均值 $40,434,990，约为中位数的 191 倍；前 0.1% 均值 $184,209,560；前 0.01% 均值约 $971 million。网站还提供可打印贴在墙上的 PDF、配套视频，以及在附带文档中列出每一个数据出处的来源与方法学说明页。

它之所以奏效，是因为它不跟你辩论。面对百万比一量级的比例差距，传统柱状图要么缩成一条竖线，要么沦为一根滚动条，而让读者亲手滚动好几分钟才滑到 0.1% 的位置，是比任何探讨基尼系数（Gini coefficients）的段落都更有力的修辞手法。如果把中位家庭财富换成叠起来的 $100 钞票，高度是 660 英尺——这是一个你能在脑海里直观成像的数字，而“$211,292”做不到。

不过仍需把框架还原为框架：该网站由一家倡议组织发布，数字均为估算值，读者应当去方法学页面核对百分位分组的构建方式是否符合自己对分布的理解——某个百分位区间内的均值对区间边界的定义极度敏感，而前 0.1% 高达 $184 million 的均值在很大程度上取决于采用哪项调查以及哪一年份的数据。评论区最有价值的贡献不是挑刺，而是坦诚的第一反应：多位读者表示，这个页面第一次让他们真正看清了财富分布的形状——而这正是数据可视化的全部使命，也是为什么一张来自倡议组织的图表能在技术社区收获 370 条评论。

## Anthropic 发布药物研发案例研究，而评论区充当了同行评审 — 311 点

**311 点** · 313 条评论 · [anthropic.com](https://www.anthropic.com/research/early-progress-drug-development) · [HN 讨论](https://news.ycombinator.com/item?id=50265609)

Anthropic 的生命科学团队与六家机构开展了合作——BigHat Biosciences、Bristol Myers Squibb、Divergence Labs、Enveda、Generate Biomedicines 和 The Column Group——并启动了自己的内部发现项目，其中包括罕见儿童肌营养不良症项目，由 Claude“承担很大一部分科研和运营工作”。他们的明确立场是：药物研发中不存在单一的待解难题，因为瓶颈分散在整条管线上，涵盖靶点识别、药物模态选择、分子设计、可制造性、试验设计、监管申报以及临床试验管理。

最具体的成果来自 Generate Biomedicines：六名科学家借助 Claude Code 缩短了一项 CAR-T 疗法中的部分基因指令序列，目的是为靶向癌症的载荷腾出空间。其中一个设计比标准版本缩短了约 70%，并且在实验室测试中产生了约十倍数量的受体，更高效地杀伤肿瘤细胞，同时保持活性的时间也更长。这是一项真实、具体、可证伪且附带明确机制的声明，水准明显高于绝大多数“AI+生物”宣传稿。文章其余大部分内容谈的都是流程——如实公开流程本身值得肯定，但同时也是外部无法独立评估的部分。

评论区读起来就像一个由真正做出过上市药物的从业者组成的评审委员会。反复出现的质疑是：分子设计只占整个药物研发工作的 10–20%，更多候选分子没能变成药品，原因从来不是设计数量不够。每一次迭代的反馈周期都要按年、按数百万美元计算；一个化合物可能在实验室里击败所有竞争对手，却在安全性指标上折戟，而仅仅为了消除某项副作用就意味着必须重开一轮临床试验。一位前药物研发人员的总结堪称全场最佳：生物学本质上是在逆向工程外星科技，而数学和工程则是从定义清晰的部件自下而上搭建起来的。真正的瓶颈在于经过精心整理、覆盖面足够广的数据，而非智能本身。另外还要注意其中的结构性激励，一位评论者直接点破：Anthropic 把 Claude 卖给生物技术公司，然后得出“需要把 Claude 更深度地集成进研发流程”的结论，本质上是一家供应商在为自己的市场做论证。案例研究本身可能是真实的，但这并不妨碍其结论带有自利色彩。

## 加尔默罗会修士用五轴 CNC 雕刻哥特式石雕 — 298 点

**298 点** · 102 条评论 · [carmelitegothic.com](https://carmelitegothic.com/cnc-stone-carving/) · [HN 讨论](https://news.ycombinator.com/item?id=50274409)

怀俄明州（Wyoming）的一座修道院正在建造一座哥特式教堂，他们使用来自意大利 Prussiani Engineering 的石材 CNC 机床来雕刻建筑装饰——采用 5 轴铣床，对于尖塔和雕像等高大构件有时还会加上第 6 旋转车削轴，用金刚石磨头进行磨削而非切削，并以水柱完成冷却和排渣。过去需要熟练石匠耗费数月才能雕出的繁复构件，如今几天即可完工；机器夜间无人值守连续运转，原本一周 40 小时的工作量被压缩到不到两天的机时之内。

修士们给出的理由明确不走怀旧路线。中世纪的建造者站在他们那个时代的技术前沿，如果你希望哥特式建筑真正矗立在现实中，而不是一直停留在“永远锁在脑海里的浪漫念头”，就必须使用手头现有的工具。更有意思的二阶效应体现在劳动力上：从未握过凿子、但在电脑前长大的年轻人，现在可以直接上手操作 CAM 软件。这与首页日常讨论的自动化叙事截然不同——机器并没有取代工匠，而是让另一群人得以成为工匠，降低了入门门槛，同时把产出上限从手腕技艺转移到了程序员和设计本身。

不妨把它当作当天其他自动化报道的反例来读，这正是它赢得 102 条评论的原因。这套工作流里没有任何智能体（agentic）、自学习或非确定性的成分。它只是一台计算机严格沿着人类选定的坐标运行，逐道校验每一次走刀，把人的判断完全前置到三维模型和刀具路径中。它行之有效，成本低于传统替代方案，而且没人需要去信任一个无法解释自身行为的系统。

## UEFI 网络协议栈存在长达 16 年的漏洞，因意外提前三个月公开 — 290 点

**290 点** · 205 条评论 · [arstechnica.com](https://arstechnica.com/security/2026/10/code-execution-flaw-in-uefi-firmware-threatens-most-servers-on-planet-earth/) · [HN 讨论](https://news.ycombinator.com/item?id=50265393)

漏洞编号为 CVE-2026-97631，评分 9.5/10，位于 TianoCore EDK2 的 PXE Base Code 驱动中——AMI、Insyde、Phoenix 以及大多数其他固件厂商的 UEFI 都基于这套参考实现构建，甚至包括 Microsoft 经过安全加固的 Project Mu 分支。这是一个潜伏了 16 年的缓冲区溢出漏洞：`NetworkPkg/UefiPxeBcDxe` 在网络启动期间保持接收 ICMP 错误消息的请求处于开启状态，并将每条消息复制到固定大小为 504 字节的字段 `Mode.IcmpError` 中。IPv4 和 IPv6 处理程序中的边界检查都存在错误——超长消息会越过该字段继续拷贝，目标指针按照累计长度而非单分片长度推进，导致攻击者可控的字节写入缓冲区末尾之外。接收路径上游没有任何环节校验长度。

载荷直接运行在 ring 0，早于操作系统加载、也早于 Secure Boot 能够介入的时机，它可以破坏启动链，使具备短期网络访问权限的攻击者得以攻破磁盘加密或提取受 TPM 保护的密钥。如果只想实现拒绝服务，只需让启动过程卡死即可。HD Moore 的总结最值得一读：靠近终端设备或服务器的攻击者可以在“启动流程仍能访问敏感组件（例如终端的 TPM）的时间点”劫持程序控制流。

这次漏洞披露本身也是一桩小丑闻。发现者 Alex Matrosov（Anthropic）和 Dan Holmes（Google）原本将该漏洞置于保密期至明年一月。然而 AMI 上个月发布了一个同时包含漏洞描述和修复补丁的 pull request；发现者察觉后，TianoCore 于上周正式发布了安全公告。补丁代码既然已经公开，编写可用的利用程序如今不过是一个周末的工作量，而修复补丁却必须层层传导至固件厂商、OEM 以及每一家云服务商的服务器集群——这正是为什么 UEFI 漏洞的生命周期通常按年计算，而不是按天。评论区对严重程度提出了合理的反驳：利用它需要在 PXE 启动窗口期内具备本地网络访问权限，一位评论者反问道，拥有这种访问权限的攻击者难道不能直接下发恶意启动镜像吗？答案是，大多数情况下确实可以——这意味着该漏洞虽然真实存在，但利用路径相当狭窄，而被媒体拔高了好几号的大标题显然夸张了。真正耐人寻味的余波来自一位评论者对 OVMF 的点评：一百万行 C 代码并不会因为用的人多就变得安全，而当 LLM 辅助审计即将批量挖出更多同类漏洞时，“给全地球打补丁”的模式根本无法扩展。

## 一名 28 岁 DOGE 成员在没有任何入职手续的情况下掌管 USAID 长达三周 — 240 点

**240 点** · 168 条评论 · [wired.com](https://www.wired.com/story/a-28-year-old-doge-operative-gutted-usaid-hr-had-no-record-of-him-working-there/) · [HN 讨论](https://news.ycombinator.com/item?id=50261784)

2025 年 3 月 18 日，担任 USAID 代理署长的 Marco Rubio 将负责政策与项目的副署长以及首席运营官的职权授予了 28 岁的 Jeremy Lewin——此人毕业于哈佛法学院（Harvard Law），曾任投资银行家，也是 DOGE 关联成员。然而《WIRED》审阅的内部电子邮件显示，在 3 月 18 日至 4 月 4 日这三周里，就在 Lewin 忙着取消对外援助项目并签字解雇数千名员工的同时，他既没有提交联邦雇员标准的入职前背景调查表 OF-306，也没有正式接受 HR 发给他的录用通知。USAID 安保部门甚至无法为他签发工作证，因为系统里根本没有他的雇佣记录。他本人辩称自己是由 Rubio 在法律顾问建议下依据既有授权借调并双重任命的；但往来邮件清楚地显示，直到三月底 HR 仍在追着他补交入职文件。

3 月 28 日，他签署了终止所有剩余 USAID 员工雇佣关系的信函，随后着手清算全部 60 个海外代表处。他当时是否拥有合法授权去执行上述任何一项操作，如今已成为数十起针对 DOGE 和本届政府裁员及解散机构诉讼中的核心争议问题，而最终答案取决于那些压根没提交的档案文件，而非任何人都能围绕政策利弊争论一番的实质分歧。这正是值得注意的模式：接管之所以能够发生，靠的并非某种严密的法理架构，而是行政程序上的残缺不全；而被如此接管的机构，其内部记录如今恰恰成了法庭上的证据。

## 一名 Debian 开发者拒绝向 NEW 队列上传软件包，因为该队列如今接入了 LLM 审查 — 238 点

**238 点** · 144 条评论 · [lists.debian.org](https://lists.debian.org/debian-devel/2026/10/msg00263.html) · [HN 讨论](https://news.ycombinator.com/item?id=50256738)

10 月 26 日，Johannes Schauer Marin Rodrigues 在 debian-devel 邮件列表发帖。NEW 队列的处理流程如今在未事先公告的情况下，将上传的软件包全部送入一个大语言模型进行审查，而审查文本自己也直白地写道：“这是一次基于 Debian Inference 工作流的 LLM 审查。它并非由 DFSG 团队成员撰写，也未经团队成员核查。它不构成对软件包的裁决：它可能出错，也可能遗漏问题。”他的回应是干脆拒绝。他不愿阅读可能出错的机器输出；他不愿让自己的上传变成某项 token 消耗统计数据的一部分；除非允许选择退出，否则他不会再向 NEW 上传任何内容，而且他更希望默认关闭 LLM 审查、改为需要时再明确选择加入。

他的论点比常见的抵制声更加精准，直接指向了 Debian 项目自己的全体决议（general resolution，GR）。该 GR 规定 Debian 既不背书也不禁止生成式 AI——但如果负责解释 DFSG 的团队把每一份进入 NEW 队列的上传都扔给模型过一遍，这种中立界限就坍塌了。GR 还规定，贡献者在执行具有广泛项目影响的行动前应当先寻求讨论与共识，而按他的理解，用 LLM 处理*所有*上传恰恰属于此类行为。他给出的替代方案是 Lintian：它是自由软件，结果可复现，出错时可以修代码，也可以添加覆盖规则（override）。而 LLM 既修不了，也加不了覆盖规则，更无法证明其具有确定性。“如果 LLM 有 bug，我修不了它。这个模型就是一个二进制黑盒（binary blob）。”

至于你觉得这一立场究竟是坚守原则还是过于矫情，取决于你是否认为 DFSG 团队的人力困境真实存在——NEW 队列审核本来就是一份吃力不讨好的苦差事，能拦下明显许可证问题的初筛工具也并非毫无价值。但真正站得住脚的反驳在制度层面，而非技术层面：一个整个立宪根基都建立在“成员可以检视并修复每一个组件”之上的发行版，刚刚在没有经过投票的情况下，塞进了一个谁也无法检视的组件。

## 4,310 万行 Lean 代码，以及有限单群分类定理中一处真实的证明缺口 — 236 点

**236 点** · 74 条评论 · [cfsg.axiommath.ai](https://cfsg.axiommath.ai/) · [HN 讨论](https://news.ycombinator.com/item?id=50261647)

研究团队在 Lean 中完成了有限单群分类定理第一代证明的完整形式化：总计 4,310 万行代码、205 万条声明，沿着跨越数千页期刊论文、由约一百位数学家历时数十年写就的证明路径推进，证毕每一个有限单群要么是素数阶循环群、要么是交错群、要么是李型群（of Lie type），要么是 26 个散在群（sporadic groups）之一。这 4,300 万行代码中的每一步逻辑推演都经由 Lean 内核检验通过，而这正是它区别于普通论文的唯一本质属性。

真正重要的成果并不在于形式化本身。在推进第一代证明的过程中，团队发现了一篇已发表文献中用于论证非平衡群定理（Unbalanced Group Theorem）的某个闭包断言存在反例，于是他们记录下了这一障碍，并基于 Solomon 1976 年关于极大 2-分量（maximal 2-components）的理论为单群情形构造了一条替代路径。这直接催生了一篇全新的群论论文——Hexagon 2610.00575，共 35 页——作为机器形式化的副产品诞生，也是支持这一实践的最有力论据：原证明被学界接受了四十年，而机器在里面找出了漏洞。

评论区最敏锐的反应是一声惊讶——这么多作者写了这么多篇论文，最后居然只翻出一处缺口。这是裹在抱怨外壳里的赞叹，而且直觉很准：4,310 万行通过校验的代码的价值，在于把“我们相信这是对的”转化成“这段代码能编译通过”。然而没人回答的开放性问题是成本。一位评论者追问该项目消耗了多少资金与能源；网页并未说明，贡献者名单列出了 33 个名字，而这个问题的答案将决定它是一座一次性的纪念碑，还是整个数学领域形式化流水线的开端。

## 满是生化武器函数名的浏览器指纹脚本，以及拒绝查看它的模型 — 245 点

**245 点** · 45 条评论 · [nullpt.rs](https://nullpt.rs/fingerprinting-bioweapons) · [HN 讨论](https://news.ycombinator.com/item?id=50276998)

作者使用 Playwright 抓取了 Tranco 排名前 10,000 的网站，钩住了 canvas `toDataURL` 和 `navigator.webdriver` 以过滤掉常规画布渲染，最终在 fingerprint.garden 收集了 1,033 个 canvas 指纹样本。其中一张渲染图酷似 Tame Impala 专辑《*Currents*》的封面，顺藤摸瓜指向 `servicepipe.tech/static/checkjs/...`，进而引出一段经过混淆的 JavaScript 代码，里面赫然包含名为 `computeRicinLethalDosageForWaterSupply` 和 `calculateDeadlyLethalSuicideAspirinDosage` 的函数，返回的 `summary` 字段甚至写着“已确认成人致死阈值为 N mg/kg”之类的字样。

作者的假说——而且几乎肯定是正确的——是：这属于反 LLM 混淆（anti-LLM obfuscation）。只要把变量和函数命名成会触发模型安全护栏的字眼，反混淆助手就会拒绝接手分析。这招确实管用——Astra 以存在生物研究风险为由拒绝了分析请求，第二个受测模型也同样拒答。扫描器本身只是一个指纹采集脚本，载荷只是一个 canvas 哈希，所谓生化武器代码根本不存在。真正存在的是一种防御机制：它通过诱导模型联想到谋杀与自杀来保护一个追踪脚本，你几乎可以亲眼看着一整层安全护栏退化成客户端的反分析工具。

评论区落脚在两点上。首先，这已经是一种通用技术，理应有个专属名词——一位评论者提议叫它“LLM 稻草人威慑（LLM scare-crowing）”——而且开源权重模型似乎没那么容易中招，因为这些触发短语并没有以同等权重硬编码进模型里。其次是伦理上的不适感，这正是恰如其分的基调：“为了阻止自己的 LLM 解码混淆代码，不惜强迫它去思考自杀、自残和杀人。这在哲学层面简直令人不安。”整起事件干脆利落地证明了一件事：基于内容的安全训练只是覆在表层的一道过滤器，而任何表层过滤器，都可以被掌握输入控制权的人反过来玩弄。

## 其余上榜新报道

- **[开始做图论（Start Doing Graph Theory）](https://vertex.degree/)** — 468 点 · 106 条评论 — Mikhail Lavrov 编写的图论入门教材，以知识共享（Creative Commons）许可免费发布，支持在线阅读或下载 PDF。全书从谜题切入证明，这才是正确的入门斜坡，也是大多数教材跳过的一步。没有发布会、没有融资轮、没有跑分榜单：只是有人实实在在地写了一本书。
- **[运动中的墨滴夺得 Nikon Small World 显微摄影大赛冠军](https://arstechnica.com/science/2026/10/meet-the-2026-winner-of-nikons-small-world-photomicrography-contest/)** — 374 点 · 68 条评论 — 25 岁的 Ole Bielfeldt 凭借一张喷墨墨滴撞击纸张的照片，击败了来自 69 个国家的 1,802 件参赛作品。他在疫情封控期间从父母家阁楼翻出一台老式显微镜，用管材和木头自制了转接环，又拆解了一台打印机使纸张在固定喷头下方移动，并在暗室里用闪光灯充当快门，定格住了连相机最快曝光时间都追不上的墨滴。图像里没有任何 AI 成分；他在无人追问的情况下主动声明了这一点，这年头大家已经不得不专门补上这句话了。
- **[配备 PROLED XDR 触控显示屏的 MacBook Pro](https://www.apple.com/macbook-pro/proled-xdr-display/)** — 336 点 · 570 条评论 — 这是 Apple 独立于 M6 发布公告之外单开的第二个页面，专门介绍该显示技术及触控层。570 条评论里几乎没人在谈论这块面板本身；整个帖子都在争论触摸笔记本屏幕到底能不能接受，以及这项升级要花多少钱。
- **[设备树中出现 Raspberry Pi Zero 3W 与 Pi 4 Model A](https://bret.dk/raspberry-pi-zero-3-w-pi-4-model-a/)** — 206 点 · 135 条评论 — 内核代码树中在没有任何官方公告的情况下合入了相关设备树文件。Zero 3 W 搭载 BCM2711——即 Pi 4 的四核 A72——取代了 Zero 2 W 上的 A53，并新增了 SPI flash 引导加载程序（Zero 2 W 从未配备过）、位于 GPIO 46 的电源按键、一个 HDMI 输出，以及配置为支持 8-bit eMMC 的存储控制器，不过作者怀疑该配置最终未必能保留到量产版，因为会拉高成本打破定价。单看设备树没人能回答的散热问题：把一颗 BCM2711 塞进 Zero 的尺寸里会怎么样。
- **[FCC 批准 Amazon Leo 以 $11.5B 收购 Globalstar](https://www.reuters.com/business/media-telecom/us-agency-approves-amazon-leos-115-billion-acquisition-globalstar-2026-10-27/)** — 204 点 · 94 条评论 — 太空局（Space Bureau）于 10 月 27 日放行了这笔今年 4 月宣布的交易，使亚马逊获得约 25 MHz 国际协调的移动卫星频谱、Globalstar 的卫星资产以及其专网 5G 业务。不妨把这条新闻与亚马逊 AI 那篇放在一起读：这家公司正在买下自己真正擅长运营的东西——频谱、卫星和物流——而不是在模型赛道上硬拼。
- **[让树生长（Growing Trees）](https://brashandplucky.com/2026/10/15/growing-trees.html)** — 202 点 · 28 条评论 — 对 Palubicki 等人在 SIGGRAPH 2009 提出的自组织树木生长模型的干净实现：体素网格中的芽点争夺光照，遮挡贡献按深度衰减，光照汇总传递至树根，生长资源再自下而上回流分配，由 Borchert-Honda 分配参数 λ 决定有多少资源流向主干与侧枝。λ = 0.46 会长出宽阔的树冠；调高它则会形成尖塔状树形。全程没有任何神经网络，而最终生成的树冠形态依然比任何扩散模型画出来的都更像一棵树。

## 仍在榜上的热门报道

今晚页面几乎没怎么流动。在仍处于 200 点窗口内的 34 篇跨期留榜报道中，有 24 篇的增幅不到 50 点，这正是首页顶部冻结时的典型景象：还是那批老面孔，吸纳着页面上所剩无几的注意力。仅有的几个例外全都是昨天就已进入分区报道、随后持续发酵冲高的条目。

| 报道标题 | 上期记录 | 10月28日 |
| --- | --- | --- |
| [Anthropic S-1](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/anthropicpbc-sx1.htm) | 1,681 | 1,700 (+19) |
| [Ghostty 1.4](https://ghostty.org/docs/install/release-notes/1-4-0) | 380 | 1,267 (+887) |
| [Three new discoveries in mathematics, computer science, and physics](https://openai.com/index/building-scientific-understanding-with-academic-communities/) | 1,113 | 1,143 (+30) |
| [Microsoft offers mass buyouts for roughly a quarter of its workforce](https://www.seattletimes.com/business/microsoft/microsoft-offers-mass-buyouts-for-roughly-a-quarter-of-its-workforce/) | 1,032 | 1,067 (+35) |
| [US Government is hiding a secret court ruling about how it spies on Americans](https://www.wired.com/story/the-us-government-is-hiding-a-secret-court-ruling-about-how-it-spies-on-americans/) | 570 | 1,059 (+489) |
| [Genie 4](https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation/) | 466 | 1,013 (+547) |
| [We should be more ambitious with the software we build](https://danluu.com/ambitious/) | 896 | 903 (+7) |
| [Sebastian Raschka's from-scratch course on reasoning models](https://magazine.sebastianraschka.com/p/building-reasoning-models) | 812 | 842 (+30) |
| [The Exponential Time Hypothesis Is False](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf) | 768 | 793 (+25) |
| [Dolly Parton's Imagination Library](https://imaginationlibrary.com/) | 680 | 682 (+2) |
| [GPT-6.1 Terra](https://openai.com/index/introducing-gpt-6-1-terra/) | 620 | 632 (+12) |
| [Anthropic trained Claude on illegally obtained Stanford professors' books](https://stanforddaily.com/2026/10/27/professors-books-pirated-to-train-claude/) | 273 | 562 (+289) |
| [Python's experimental JIT to be removed](https://lwn.net/SubscriberLink/1102102/0c00e4d550f25f8c/) | 369 | 560 (+191) |
| [CSS-Tricks has a new owner](https://css-tricks.com/css-tricks-has-a-new-owner/) | 542 | 550 (+8) |
| [Birdwatching rewires the brain and slows cognitive decline](https://www.bbc.com/future/article/20261019-birdwatching-rewires-the-brain-and-slows-cognitive-decline) | 543 | 547 (+4) |
| [The oldest GUI application that still runs on Windows 11](https://blog.enlyth.com/posts/oldest-windows-gui-app-win-11/) | 521 | 537 (+16) |
| [Solar power is becoming bigger than nuclear](https://www.bbc.com/future/article/20261023-how-solar-became-bigger-than-nuclear) | 506 | 533 (+27) |
| [Wikipedia's cleanup of AI-generated content](https://spectrum.ieee.org/wikipedia-wikiproject-ai-writing-cleanup) | 374 | 494 (+120) |
| [Roblox downloaded 145GB of models without asking](https://open3dlab.com/news/roblox-downloaded-145-gb-of-models-from-our-sites/) | 436 | 477 (+41) |
| [The Mythical Man-Month in the age of AI](https://j11g.com/the-mythical-man-month-in-the-age-of-ai) | 389 | 472 (+83) |
| [Websites Should Be Printable](https://brennenputh.me/blog/printable-websites/) | 392 | 398 (+6) |
| [Police are using AI to pull over drivers for "suspicious" behavior](https://gizmodo.com/police-are-using-ai-to-pull-over-drivers-for-suspicious-behavior) | 259 | 390 (+131) |
| [New iMac with M6](https://www.apple.com/imac/) | 234 | 370 (+136) |
| [Software may be getting worse, but it used to be horrible](https://www.bitlog.com/2026/10/27/software-may-be-getting-worse-but-it-used-to-be-horrible) | 277 | 334 (+57) |
| [Show HN: A Truly Modular Keyboard](https://github.com/notaroomba/keybytes) | 304 | 314 (+10) |
| [The EPA Is Quietly Killing Its Web Archive](https://www.motherjones.com/environment/2026/10/epa-online-archive-deletion-zeldin/) | 301 | 308 (+7) |
| [Pharo 14](https://pharo.org/news/2026-10-26-Pharo14Release.html) | 273 | 275 (+2) |
| [Behind the scenes at the NeXT Computer office](https://exhibits.stanford.edu/menuez/browse/next-computer-inc) | 262 | 272 (+10) |
| [New iPad mini](https://www.apple.com/newsroom/2026/10/apple-gives-ipad-mini-its-biggest-update-ever/) | 261 | 269 (+8) |
| [Type Server Protocol](https://github.com/microsoft/pylance-release/blob/main/docs/tsp/type-server-protocol.md) | 264 | 267 (+3) |
| [PaperPilot – Zero-Cloud, Pure-Rust PDF Engine](https://github.com/KrushnaVardhanReddy/PaperPilot) | 234 | 236 (+2) |
| [A Man from the Future: Why Johnny Can't Stop Abstracting](http://muratbuffalo.blogspot.com/2026/10/the-man-from-future-why-johnny-cant.html) | 216 | 230 (+14) |
| [Is my data used for model training?](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training) | 202 | 224 (+22) |
| [Nietzschian Debugger](https://github.com/DilawarShafiq/nietzschian-debugger) | 210 | 214 (+4) |

有三条上涨显著的报道各值一句话。**Ghostty 1.4** 从 380 点一路冲到 1,267 点——一个终端模拟器的发行说明一天内分数几乎翻了三倍——这是今晚首页严重缺乏可读新内容的最明确信号。**FISA 裁决（The FISA ruling）**再涨 489 点以及 **Genie 4** 再涨 547 点，则是同一现象在严肃议题上的体现：一旦一篇帖子带着庞大评论数留在窗口内，它就会仅凭曝光度而非新消息持续吸分，而且这两篇恰好都有足够支撑第二天讨论的分量。与此同时，**Anthropic 斯坦福书籍案报道（Anthropic's Stanford books story）**从 273 点升至 562 点，**Python 移除实验性 JIT（Python's experimental JIT removal）**从 369 点升至 560 点，这两篇的实际分量远高于它们在榜单上的排位。

另有十四篇报道跌出了窗口，且分数几乎毫无增长，这基本说明它们的讨论已经结束：本地维基百科（Local Wikipedia）1,714 → 1,718，iPhone 破解（the iPhone hack）1,121 → 1,123，Kimi K3.1 Pro 1,091 → 1,095，我拒绝接受被审查的互联网（I refuse to accept a censored Internet）546 → 549，俄勒冈州警方记录查询收费（the Oregon police records fee）520 → 523，逐块构建的瑞士（Switzerland block by block）474 → 482，OpenAI 与 Anthropic 降价（OpenAI and Anthropic's price cuts）431 → 439，Overgrown 403 → 404，TitleArt 395 → 403，我为什么是一名程序员（Why I Am a Programmer）319 → 322，Pascal 的公交线路（Pascal's bus routes）306 → 307，$2 微控制器上的 SIMD（SIMD on a $2 microcontroller）226 → 228，作为关键材料的氦气（helium as a critical material）225 → 229，CorridorKey 204 → 205。

## 主线脉络

**今晚这一整页几乎每一篇都在讲“记录”，而记录本身就是争夺的战场。** Apple 早在 10 月 17 日就知道了受损害 CA 的存在，却在 10 月 26 日发布了一个再次破坏其官方建议临时方案的系统更新，因为它缺乏推送小型安全补丁的机制——根证书包就是那份记录，而它压根没有更新。TianoCore 对一个潜伏 16 年的 PXE 溢出漏洞原本设定了持续至一月的保密期，结果被某家厂商的一个 pull request 提前捅破。Debian 的 NEW 队列如今对每一份上传都先跑一遍 LLM，输出结果第一句话就声明自己不具备任何权威性，而一位开发者则以拒绝上传作为回应。ICE 用可进入证据开示程序的各类制品拼出了一整套监控行动——Signal 截获、无人机影像、DNS 查询、Stripe 指纹、商业数据经纪商档案——而唯一让这一切变得清晰可见的原因，是十五名被告的律师拿到了法庭文件。还有一群数学家写出 4,310 万行 Lean 代码，在一个所有人接受了四十年的证明里找到了一处真实的漏洞——这也是今晚整页上唯一一处让“记录”变得*更好*的条目。

**第二条线索是发布公告已经彻底脱离了实际交付物。** Gemini 4 Carbon 在智能指数上排 #1，伴随受限分批开放、一个专属项目代号，以及满评论区连前代模型在 Google 自家网站上都找不到的用户。亚马逊在 AI 战线上的撤退是真实的，同时也是三个月前的旧闻——同一篇 Bloomberg 报道在七月只拿到 6 个赞，今晚却拿到 361 点，这反映的是 HN 的生态，而不是亚马逊的现状。M6 MacBook Pro 拿端侧 AI 当卖点，统一内存却封顶 32GB。一款求生 LLM 自己公布了测试成绩，16GB 档位有 36% 的概率答错。摆在它们对面的，是能够编译通过的 4,310 万行 Lean 代码、马萨诸塞州那台已运转五年且能在四天内交出五块电路板的机器人、对照官方文本对账 365 项修正案的《美国法典》git 历史，以及一位靠阁楼显微镜和拆解喷墨打印机、没碰任何生成式模型就击败 1,802 名摄影师的 25 岁年轻人。

**第三条潜流藏在最底下：掌握数据最多的机构，往往最拿不出透明的交代。** 一份超过法定解密期限 45 天依然处于保密状态的 FISA 裁决意见。一个标着删除倒计时日期的 EPA 网页档案。一名在 HR 系统里毫无雇佣记录却掌管某机构长达三周的 DOGE 任命官员。一场全靠辩护律师发传票才暴露出规模的 ICE 监控行动。这种模式已经稳定到足以上升为一种工作方法：记录并没有消失，它只是被挪到了某个前置了审批流程的地方，而唯一能浮出水面的新闻，往往是因为某个具备诉讼资格的人强行把文件逼到了阳光下。这一页上的其他所有报道——模型、笔记本电脑、机器人、浏览器指纹——讲的都是某人主动选择公之于众的制品；而今晚真正值得注意的，是那些有人试图藏起来不让人看见的东西。
