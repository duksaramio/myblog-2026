---
title: "Hacker News 首页精选 — 2026年11月15日"
pubDate: 2026-11-15
description: "SpaceX 成功捕获星舰飞船，高盛在承销 Anthropic IPO 前几周将编程智能体撤出交易大厅，一起 DRAM 卡特尔诉讼未被驳回。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

在对排名前列帖子的全量扫描中，共有 154 篇报道突破 200 点，其中 28 篇为本期新上榜。其余 125 篇在过去四晚已被本栏目收录，其最新分数列于文末表格。有一篇的分数出现了倒退：Claude Fable 5.2 今日为 923 点，而在 11-12 收录时为 996 点，同一投稿、同一 URL，显然 HN 对其施加了权重惩罚。数字下降要么是匹配错误，要么是管理员介入，无论哪种情况都不应出现在增量列中。

今日头版自身折射出的主线，是 AI 资本与 AI 工具链之间的分化。SpaceX 首次捕获了返航的上面级飞船，这无疑是本周最瞩目的工程成就。但今日头版的新晋内容大多围绕着另一组问题：谁被允许在哪台机器上运行哪个智能体、谁来制定支配家族企业的规则，以及基准测试分数能否经受得住三行规格改动的考验。

## SpaceX 成功捕获星舰飞船 — 1,595 点

**1,595 点** · 1,158 条评论 · [spacex.com](https://www.spacex.com/launches/starship-flight-15) · [HN 讨论](https://news.ycombinator.com/item?id=50500963)

第 15 次试飞（Flight 15）以飞船上面级从轨道速度返航并被发射塔机械臂捕获告终。这是可重复使用上面级首次以此方式回收，评论区能找到的最接近的类比是航天飞机——后者同样采用可重复使用轨道器，但代价是任务之间长达数月的翻新周期，以及全年始终无法突破几次的发射频率。

助推器这次没有被捕获。评论者指出，只要再多几吨推进剂和氧化剂，大概就能在同一次飞行中实现双双捕获——这种余量层面的讨论，往往只有当一个项目推进到对自身里程碑都已习以为常时才会出现。真正值得关注的工程问题自第 1 次试飞（Flight 1）以来并未改变：隔热罩究竟有多少可以重复使用，以及能撑过多少次飞行。完全可重复使用火箭的全部经济账都取决于这个答案，而目前还没有人知道。

头版无法告诉你的是这次飞行的成本。SpaceX 自家的发射页面只是一个 JavaScript 外壳，对非浏览器请求只返回六个字符，因此标题中的这一断言依据的是直播画面与评论区讨论，而非官方技术文档。评论区最精彩也最审慎的观点指出：这证明了垂直降落的上面级在技术上可行，但尚未证明它在成本上优于空天飞机。这才是正确的衡量标准，也是未来两年复飞表现将接受检验的标尺。

## 所有 AI 生成的代码都应开源 — 937 点

**937 点** · 516 条评论 · [jakub.jankiewicz.org](https://jakub.jankiewicz.org/blog/ai-code-open-source/) · [HN 讨论](https://news.ycombinator.com/item?id=50507303)

Jakub Jankiewicz 的核心论点是：模型输出本质上是抓取公共知识库后的衍生品，因此开源许可证应当随之延续。评论区最有力的反驳并非出于法律，而是基本算术：按此逻辑，任何使用开源框架或语言编写的程序也都应强制开源，而每位曾从 Stack Overflow 学习过的开发者都欠着一笔版税。这就是归谬法，评论区无人能绕开这一逻辑漏洞。

其法律依据也远不如争论双方想象的那么复杂。高赞评论引用了美国版权局（US Copyright Office）自身的指导意见，指出围绕 AI 的可版权性问题可在现行法律框架下解决，无需新立法，且版权保护取决于人类作者身份。这意味着该提议试图为一种在美国法律下通常根本没有作者去授予许可的材料强加开源许可证——强制令瞄准了错误的对象。

真正站得住脚的控诉来自 `blagie`，他是多个广泛使用的 AGPL 系统的维护者：早期模型几乎逐字复现了他的代码，有公司直接将其用于商业发布而不附带版权声明或源码，维权执法耗时数月之久。这才是真实的痛点所在，它关乎训练数据洗白，而非输出成果归谁所有。给生成代码贴上许可证，对源码被抓取吸收的人没有任何帮助；它不过是给下一代模型徒增一道形式主义手续罢了。

## 高盛将编程智能体撤出交易大厅 — 905 点

**905 点** · 497 条评论 · [thestateofai.com](https://www.thestateofai.com/news/goldman-sachs-claude-code-traders-bankers) · [HN 讨论](https://news.ycombinator.com/item?id=50415628)

高盛于 10 月更新的内部指南将 Anthropic 的 Claude Code 和 Microsoft 的 GitHub 工具限制为仅向工程人员开放——在全行 47,000 名员工中约占 12,000 人——切断了此前一直用这些工具观察客户资金流、搭建头寸模型及整理路演材料的交易员与投行人员的权限。量化策略师（Strats）保留了访问权限。就在 7 月，首席信息官 Marco Argenti 还曾公开对非技术人员的“氛围编程”（vibe coding）表示乐观，描绘过一条由交易员做出初版、再交由工程师加固的工作流。

两个细节让此事超越了普通的软件采购新闻。今年 4 月，该行已基于对 Anthropic 合同条款的严格解读，从香港投行人员的内部 AI 平台中下架了 Claude。同时，高盛还是 Anthropic 眼下正在公开推进的 IPO 的主承销商之一。一家投行在为自家供应商的发行定价前几周限制该供应商的旗舰产品，这类事实注定会被归入公司治理的档案之中。

评论区的共识认为，这是一项管控决策，而非能力评估。一个拥有 shell 访问权限、在同一台存有客户数据、下单入口和头寸账簿的工作站上无人值守运行的智能体，无异于一个只待提示词触发的数据泄漏隐患。一位评论者指出，交易员是银行里唯一能够直接向市场发送订单的人群，而这也正是操作风险损失最可能爆发的环节。目前尚无公开记录在案的事故；“出于生产力与风险考量进行的审查”这一措辞，既可以掩盖真实发生过的事件，也可以单纯指向预算削减。唯一毫无疑问的是，真正理解这些工具在干什么的人保留了使用权。

## 一个 $10 USB 棒现在成了家用服务器 — 835 点

**835 点** · 141 条评论 · [blog.bosscher.ch](https://blog.bosscher.ch/posts/openstick/) · [HN 讨论](https://news.ycombinator.com/item?id=50406670)

作者一时兴起花了 $10（含运费）买了一根 OpenStick：配备 512 MB 内存（其中约 450 MB 可用）、四核 1 GHz Cortex-A53 处理器、4 GB eMMC 存储、Wi-Fi、4G 调制解调器和 GPS，采用被动散热，还带有一颗可编程 LED。它运行 Debian 和 Podman，足以胜任一台功耗仅 1 W 且完全静音的微型服务器。

这篇文章真正有价值的部分不是硬件，而是上面的服务清单。CastSponsorSkip 连接 Google Cast 设备并跳过赞助商广告片段；AdGuard 负责 DNS 解析；整套系统每个容器仅占用个位数 MB 的内存。安装过程被作者形容为“略显折腾”，在这类文章里通常意味着需要刷入自定义镜像，而作者对这种权衡也十分坦诚。

你会首先撞上的瓶颈并不是 CPU，而是装了容器镜像之后捉襟见肘的 4 GB eMMC 存储，以及那个原本为了捆绑流量套餐低价出售而存在的 4G 调制解调器。$10 其实是某家电信连接业务方给出的补贴价，这也正是这款设备硬件规格远超其标价的原因。

## 再见 Claude，你好 Pi — 831 点

**831 点** · 493 条评论 · [caleb.software](https://caleb.software/posts/claude-to-pi.html) · [HN 讨论](https://news.ycombinator.com/item?id=50410107)

这是一篇来自一线开发者的迁移笔记，其中的具体细节颇具可读性。Claude Code 同一时间只允许一个会话连接到 IDE，因此第二个标签页无法接收文本选中事件；该 Bug 于 2025 年 12 月上报，却被当作与某个无关问题的重复项而关闭。官方 GUI 扩展缺失了一半的斜杠命令，不支持自定义状态栏，并且将子智能体的输出按时间顺序交错塞进主对话流中，一旦同时运行两个子智能体，界面就会变得完全无法阅读。

真正应该让 Anthropic 警觉的数字是：今年已发布 244 个版本，其中超过四分之三更改了系统提示词或工具描述。每一次改动都会静默地使开发者针对前一版本调优过的配置失效，作者还指出，即便手动砍掉了 80% 的系统提示词，Claude Code 的上下文开销依然高于 Pi——其中包括近 3,000 tokens 的默认 Bash 工具描述，而其中大部分是关于 git 和发起 Pull Request 的指令，当代模型根本不需要这些赘述。

作者的退场礼貌克制，诊断却一针见血：这是一个团队里没有足够资深的人敢于说“不”的产品。当新增功能能够产生复利效应时，“功能迭代速度”才是一种有效策略。可当这些功能变成动态工作流、智能体团队和“ultrareviews”——每一项都不过是让企业客户消耗更多 token 的新花样——产生复利的就只有账单，而不是工具本身。

## “不再询问”不过是带界面的凭证泄漏 — 626 点

**626 点** · 431 条评论 · [apiiro.com](https://apiiro.com/blog/coding-agents-leaking-secrets-github-dont-ask-again) · [HN 讨论](https://news.ycombinator.com/item?id=50407882)

应用安全厂商 Apiiro 统计了 1,122 个包含明文密码的公开 GitHub 文件，并将其归因于编程智能体在读取文件或执行命令时提供的“不再询问”（don't ask again）授权按钮。其机制正如按钮字面所示：一次性的授权变成了长期有效的许可，智能体在没有人类监督的情况下持续运行，最终将凭证写入被提交到仓库的文件中。

对这个数字应当抱有面对任何安全厂商研究报告时应有的审慎态度。采样对象是公开的 GitHub 仓库，本身就是一个有偏差的样本群——人们通常把玩具项目、fork 和演示代码推到这里，而不是存放受监管的生产代码。该厂商本身售卖密钥检测产品，因此这项发现同时也充当了获客线索生成器。此外，原文网页无法抓取提取完整内容，因此这里引用的主要是其核心标题主张，而非具体研究方法论。

即便如此，这并不意味着其指出的风险机制有误。用户在考虑单个文件时授予的跨会话持久权限，对于一个能够读取 `.env` 文件的智能体而言是一个糟糕的默认设置。修复方案枯燥无味，却没人愿意上线：将权限作用域严格限定在当前单次操作内、设置过期时间，并严禁智能体在没有明确包含“secret”字样提示确认的情况下读取任何密钥。

## 苹果的灰名单 — 560 点

**560 点** · 371 条评论 · [theguardian.com](https://www.theguardian.com/technology/2026/nov/06/struggling-to-spell-male-chauvinist-pig-apple-grey-list-means-your-iphone-wont-help-you) · [HN 讨论](https://news.ycombinator.com/item?id=50406111)

独立研究者 Derik Kauffman 在 iOS 内部发现了一张包含超过 100,000 个单词和短语的列表，苹果输入法的预测文本功能不会对这些词条提供补全建议。其中一部分符合人们对输入法避免自身出丑的常规预期：毒品、性行为，以及“iMessage isn't working”。但另一部分则不然，包括“Dictator Trump”、“NSA spies”、“Trayvon Martin”、“Kashmir dispute”、“Muslim extremist”、“male chauvinist pig”，以及——出于无人能解释的原因——“Australia is a very bad place”。在希伯来语下，键盘不会补全“the occupied territories”；在阿拉伯语下，则不会补全“the Hamas movement”。

这份列表并非彻底屏蔽。你依然可以手动打出其中任何一个词，滑动输入通常也能拼出它们，有时会伴随着奇怪的纠错变形：比如“United Ireland”会变成“United Iceland”。苹果的声明称，键盘旨在避免给出不当或冒犯性的预测建议，用户始终可以输入自己想表达的内容，也可以覆盖系统的建议。这些话字面上都对，但全都避重就轻。

禁用列表（deny-list）是现存最缺乏问责机制的审查形式。它不可见、无文档记录、变更无需通知，也没有任何申诉渠道——而且因为它是一张编译进系统二进制文件中的静态表格而非模型，苹果外部没有任何人能察觉它何时发生了改动。Kauffman 本人称之为“一种轻度审查形式”，这已经算客气了。真正值得探讨的问题不是“Dictator Trump”是否应该自动补全，而是由谁来决定，以及为何这些决定被深埋在二进制文件之中。

## 微软研究院 AI Frontiers 团队落幕 — 515 点

**515 点** · 309 条评论 · [hunch.net](https://hunch.net/?p=13764006) · [HN 讨论](https://news.ycombinator.com/item?id=50406563)

John Langford 于 2023 年在微软研究院内部创立了 AI Frontiers 团队，原因是拥有巧妙想法的单个研究员已无法独自搭建起足够强大的基线系统来验证想法。该团队一度壮大到约五十人，并交付了实打实的成果——其中包括 Autogen 编排框架和 Fara 计算机操作智能体——与此同时，纽约分部则在深耕基础研究：Next Latent 目标函数、作为 Muon 改进版的 Dion3，以及通过递归获取能力的 Full Bandwidth Transformer。今年 9 月初，该团队被重组并入 Microsoft AI。如今团队已告终结，领导层也已离职。

其缘由集中在一句值得引用的话里：“MSR 的基本契约是：做出好研究，好事自然来。据我所知，我们做出了好研究，却在未经同意的情况下被重组没了。”Langford 还表示自己不会回去，因为没有落地应用路径的研究对他毫无兴趣，而且如果管理层不能组织起来直面当下局势，他不认为这种重组循环会停止。

结合今日头版的其他内容来看，这与高盛讲述的是同一个故事。一个研究机构正在被折叠吞并进产品机构，而有能力离开的人正在用脚投票。Langford 在结尾写道，未来的微软只有“在掌权者能培养出多一点智慧的前提下”才可能重新对研究产生吸引力——这大概是指出“问题出在管理层”的最礼貌措辞。

## 无 GPU 条件下在 64 GB 内存中运行 284B 参数模型 — 487 点

**487 点** · 210 条评论 · [github.com](https://github.com/synchopate/llama-modchip) · [HN 讨论](https://news.ycombinator.com/item?id=50411961)

这是一篇 Show HN 项目：将总参数量 284B、单次激活参数量 13.17B 的 DeepSeek-V4-Flash-0731 检查点完整塞进 64 GB DDR5 内存中，纯靠 CPU 运行。主打构建版本的体积为 57.99 GiB，包含 1,362 个标准 ggml 张量且未使用任何自定义张量类型，单流生成速度约为每秒 8.7 个 token。同一检查点的更小变体则以质量换取内存占用，最低可压至约 56 GiB。

项目 README 是一份长达 55 KB 的自测数据文档，附带了置信区间与配对显著性检验，严谨程度远超同类项目常见水准——当然它依然属于自测报告，好在仓库里附带了评估工具链，原则上具备可复现性。真正关键的核心主张其实是一道算术题：把 2,840 亿参数装进 620 亿字节里，折合每个参数大约 1.75 bit，这之所以可行，完全是因为每个 token 仅需触及其中 130 亿个参数。

这套方案是否实用取决于你的需求。在每秒 8.7 个 token 的速度下，智能体编程循环会慢到难以忍受；但如果是在你手头已有的机器上跑批量摘要任务，它意味着你仅花内存的价钱就用上了一款 284B 模型。项目名字颇具误导性——这里面根本没有什么硬件改装芯片（modchip），有的只是量化技术与大量精细的内存账务管理。

## 写作如今就是思考 — 475 点

**475 点** · 116 条评论 · [muratbuffalo.blogspot.com](http://muratbuffalo.blogspot.com/2026/11/writing-as-thinking-tool.html) · [HN 讨论](https://news.ycombinator.com/item?id=50412067)

这篇文章的枢轴是一句已经不再成立的论断：你不可能写出一份六页长、叙事结构严谨的备忘录却没有清晰的思考。如今你完全可以在毫无思考的情况下生成六页文字，而且这六页看起来依然像是经过思考的铁证。如果过去写作是你的工作量证明，那这份证明如今已经失效。

顺着这个前提往下，文章给出的建议回归了传统，反而因此更扎实：不带评判地大批量产出初稿（mess up），接着像审阅他人稿件那样动手编辑（tidy up），保持语言朴素，然后再为自己而写。文中对 McPhee 与 Strunk-and-White 的引用是实打实的方法论支撑而非装点门面，而“写作之所以能充当思考工具，是因为它迫使你在停留在问题上的同时放慢节奏”则是全文最精辟的一句。

我唯一想提出异议的，是“写作如今构成一种比较优势”的说法。如果每个人的初稿都由机器生成，真正的区分度就不在于写作本身，而在于知道该删掉什么的判断力——而对于只看到最终那六页成稿的读者来说，这种判断力要难展示得多。

## DRAM 串谋诉讼未被驳回 — 462 点

**462 点** · 207 条评论 · [litnews.ai](https://litnews.ai/articles/garciaguirre-samsung-sk-hynix-micron-dram-conspiracy-suit-survives-dismissal) · [HN 讨论](https://news.ycombinator.com/item?id=50502988)

加州北区联邦地区法院法官 Noël Wise 全面驳回了三星（Samsung）、SK 海力士（SK Hynix）和美光（Micron）提出的联合驳回动议。在这起拟议集体诉讼中，原告指控三家公司串谋削减 DDR5 等传统 DRAM 的供应，并将产能转向 HBM。法院裁定，本案并非 2022 年第九巡回上诉法院维持对同一三家公司驳回裁定之 DRAM II 案的重演。

法院认定诉讼请求具备“表面合理性”所依据的清单，读起来就像一份市场摘要：长期锁定 HBM 供应、拒绝签订传统 DRAM 长期合同、Micron 关停 Crucial、晶圆厂延期、在创纪录高价下仍不扩产、几近一致的客户审查标准，以及三家公司过往的卡特尔前科。值得留意的细节是，法院并未采信原告的其中三项论点——一名法官如果全盘照单全收，说明他根本没细看案卷。

跨过驳回动议的门槛标准很低：只需具备表面合理性，而非确凿证据。但这是首次有法院将 HBM 产能转移当作潜在的反垄断事实而非单纯的需求故事来审理，且时机耐人寻味。内存价格正是本页上每一项 AI 部署——包括本地推理项目——背后的投入成本。

## 基准测试分数经不住三行改动 — 409 点

**409 点** · 108 条评论 · [maxxbench.unlap.ai](https://maxxbench.unlap.ai/research/why-maxxbench/) · [HN 讨论](https://news.ycombinator.com/item?id=50406222)

MaxxBench 选取了 89 个 DeepSWE 任务，在保持核心功能正常运行的前提下对其施加微小变异——例如要求将输出文件名改为小写，或使用带后缀 Z 的 UTC 时间戳而非给定的时区偏移量。参考补丁的中位数长度仅增加了 17 行，约 3.5%。随后研究团队重新跑了一遍各家模型。

实验结果说明了一切。Claude Opus 5.5 从 74.2% 微升至 76.4%。Gemini 3.8 Flash 则从约 74% 跌至 53.4%，整整 23 个百分点的崩塌，让原本看似旗鼓相当的两个模型瞬间分出高下。GPT-6 Astra 从 74.1% 降至 71.9%，Opus 5 则跌至 63.5%。论文将原基准测试分数所真正衡量的东西称为“刷榜过拟合”（benchmaxxing）：任务细节泄漏进训练数据，提示词与智能体针对已知失败案例反复调优，分数最终沦为对熟悉程度的度量。

需要指出两点保留意见。一家基准测试公司发文宣称“别人的基准都能刷，我们的不能”，无论方法论多么扎实，本质上仍属市场营销。此外，17 行的规格变异只是对规范遵循能力的窄范围测试；现实中固然有大量工作正是这种修改，这恰是该研究的立意所在，但它并不等同于解决高难度任务的能力。

## Lutnick 正起草触及老东家客户的芯片规则 — 395 点

**395 点** · 178 条评论 · [nytimes.com](https://www.nytimes.com/2026/11/15/us/politics/lutnick-pushed-to-weaken-chip-rules-that-overlap-with-his-family-business.html) · [HN 讨论](https://news.ycombinator.com/item?id=50506180)

《纽约时报》报道称，位于马来西亚半岛南部名为 A201 的数据中心将于明年启用，内部署有价值数亿美元的 Nvidia 最先进 AI 服务器，并将算力出售给一家中国科技巨头。这一安排在法律上合规：芯片并未出口至中国，而是从中国境外进行租赁。该数据中心运营商正是 Cantor Fitzgerald 的客户，而 Howard Lutnick 在出任美国商务部长前曾执掌该公司，随后将其移交给自己的儿子们——如今 Lutnick 正在制定决定这种商业模式能否存续的监管规则。

报道本身附带的一处保留声明值得原话引述，有评论者专门从正文中把它拎了出来：这些交易仅占 Cantor 业务的一小部分，其他投行也有类似的合作关系，且没有证据表明 Cantor 的投资影响了他的决策审议。这条免责声明在一则明显暗示相反结论的标题下方承担了大量撇清责任的工作，而评论区大多直接跳过了它——讨论几乎全部围绕泛泛的腐败问题，而非这笔具体交易。

真正包含机制细节的部分被埋在了后文：美国禁止向中国出口芯片，但允许在中国境外租用这些芯片的算力时间；上一届政府限制了这种租赁，而本届政府放宽了限制。这是一项政策选择，做出选择的人恰好让其老东家的客户从中受益。你不需要指控其中存在利益输送，也能看清利益冲突已经公开摆在台面上，而规则仍由存在利益冲突的一方亲手起草。

## 新款 MacBook Pro 的 OLED 屏幕以 240 Hz 频闪 — 348 点

**348 点** · 177 条评论 · [macanorak.com](https://macanorak.com/the-macbook-pros-oled-pwm-problem-when-a-better-display-becomes-worse-to-use/) · [HN 讨论](https://news.ycombinator.com/item?id=50506719)

脉冲宽度调制（PWM）是大多数屏幕调光的方式：背光或像素以高于人眼直接分辨极限的频率高速开关，通过占空比来设定表观亮度。Notebookcheck 的实测显示，新款 MacBook Pro 的 OLED 面板频闪频率为 240 Hz，而它所取代的 Mini-LED 屏幕实测频率为 14,880 Hz。两者相差约 62 倍，而 240 Hz 正好落在一部分人能够感知的区间内，会引发闪烁感、头痛或眼部疲劳。

这块面板并非纯粹采用 PWM。Notebookcheck 测得全亮度范围内均存在 DC 调光，但 240 Hz 的频闪依然叠加在上方——这是两种方案中最糟糕的组合，因为宣传口径可以标榜“DC 调光”，而高频调制闪烁却原封不动。苹果对此尚未发表任何评论，系统中也没有提供任何调节选项。

文章最坦诚的部分，恰恰是水准较差的同类报道会删掉的内容：PWM 敏感度是一个连续光谱而非非黑即白的二元开关，两块 OLED 面板的表现可以截然不同，屏幕引发的不适也有多重诱因。但支撑全文的核心观察在于，许多过去使用 OLED 手机和笔记本毫无不适的人，面对这台机器却出了问题。在苹果旗舰级专业笔记本上、在这样的价位段里，这是某个人拍板做出的规格取舍。

## EFF 要求检索车牌识别历史记录必须持有搜查令 — 324 点

**324 点** · 108 条评论 · [eff.org](https://www.eff.org/deeplinks/2026/11/were-asking-appeals-court-require-warrant-alpr-searches) · [HN 讨论](https://news.ycombinator.com/item?id=50503255)

涉案的是第六巡回上诉法院审理的 *United States v. Sturdivant* 一案。克利夫兰周边调查抢劫案的警方掌握了涉案车辆的品牌、型号和颜色，但没有车牌号。警方对 Flock 和 ELSAG 两个自动车牌识别（ALPR）数据库进行了无特定目标的开放式检索，发现被告名下一辆汽车曾在抢劫案发地点附近被追踪记录，随后实施了逮捕。地区法院拒绝排除该证据：理由是车牌对公众可见，因此不存在合理的隐私期待，也就无需搜查令。

电子前沿基金会（EFF）提交的法律意见书指出，ALPR 并不等同于肉眼看一眼车牌。它是一座几乎记录了所有人行车轨迹的可检索档案库，支持按时间回溯查询，而这种大规模聚合行为本身就构成了第四修正案意义上的事件——这正是此前在手机基站定位数据案 *Carpenter* 中胜诉的同一套法理。上个月一家联邦地区法院表示认同，称 ALPR 为“一种无差别大规模监控形式”。EFF 还在威斯康星州最高法院以及针对圣何塞市数据留存规定的诉讼中推进着平行抗争。

法理上的问题很窄，但赌注却很大：如果对一个无人主动选择加入的数据库进行开放式查询不构成“搜查”，那么第四修正案规制的就只是“翻看”的动作，而不是“建造全景敞视监狱”的行为。第六巡回上诉法院正是决定这一原则能否得到正确裁决的关键法院之一。

## Project Zero 将在通知厂商 90 天后公开漏洞详情 — 301 点

**301 点** · 181 条评论 · [projectzero.google](https://projectzero.google/2026/11/disclosure-policy.html) · [HN 讨论](https://news.ycombinator.com/item?id=50496051)

Google 旗下的漏洞猎手团队公布了新的披露政策：自报告厂商起 90 天后公开漏洞细节。团队没有采用一刀切切换，而是设置了一个向该期限逐步过渡的缓冲期，因为厂商请求留出时间来完善其漏洞修复流程，而不仅仅是修补单个漏洞。Project Zero 表示，今后不会以漏洞严重程度作为决定公开时间的依据，理由是严重程度决定的是攻击后果，而非攻击者发现该漏洞的概率。

另外两项调整比 90 天期限本身更具实质意义。Project Zero 将不再核实补丁是否已经发布——旧政策中的这道豁免后门已被取消——同时仍会保留极少数例外情况，就像当年针对 Spectre 和 Meltdown 所做的那样。该政策还隐含一个前提：团队提交的报告本身皆属高质量、高危漏洞，因为他们只报告此类问题。

显而易见的反对意见在于，这相当于按日历而非按补丁进度把未打补丁厂商的用户置于风险之中。团队的回应是，无论如何保密期的价值都在递减，因为攻击者同样会在保密期内发现这些漏洞。这或许是事实，但同样无法证伪，而这也正是缓冲期存在的原因：在无法证明这种权衡完全正确的情况下，用它来倒逼行业改变行为方式。

## 面向超市冷柜系统的蜜罐 — 290 点

**290 点** · 70 条评论 · [github.com](https://github.com/hedgerow-dev/coldframe) · [HN 讨论](https://news.ycombinator.com/item?id=50406292)

2026 年，攻击者利用默认密码和老旧固件侵入了欧洲各地暴露在互联网上的制冷监控控制器，并强制启动化霜循环。Coldframe 正是用来伪装成这类控制器的蜜罐工具。它模拟 Danfoss AK-SM 800A、Copeland/Dixell XWEB 500 以及 Carel pCOWeb 网卡，记录谁发起了连接以及他们尝试了什么操作，同时绝不交出任何真实资产。整个项目只是一个不依赖任何标准库之外第三方包的单文件 Python 程序。

其精妙之处在于指纹细节。Danfoss 伪装角色精确复刻了扫描器会记录的 nginx 响应头顺序、StoreView 页面标题、仅支持 TLS 1.2 的配置，以及每次构建独立生成密钥、签发给 `CN=DanfossSM800A` 的一年期自签名证书。它在所有接口上都报告已打补丁的 4.3.1 版固件——因此当攻击者尝试利用 CVE-2025-41450 的“每日口令”漏洞时，系统会记录其输入的口令是否正确，同时拒绝其进入。但弱口令登录是允许成功的：使用 `Supervisor` / `12345` 可以拿到会话 token，并看到带有可点击化霜按钮的假冷柜仪表盘，每一次点击都会被当作控制事件记录下来。

这才是正确的设计思路。一个拒绝一切请求的蜜罐无法让你了解攻击者究竟想干什么。而这个蜜罐放任他们按下按钮并全程记录——之所以值得专门开发它，是因为化霜循环本身就是攻击载荷。毁掉冷链就毁掉了食品，这种攻击的成本远比勒索软件低得多。

## LinkedIn 和 Monster 下架了多层次传销公司的招聘广告 — 281 点

**281 点** · 173 条评论 · [cbc.ca](https://www.cbc.ca/news/canada/linkedin-monster-take-down-over-1-000-fake-job-postings-after-cbc-investigation-9.7415379) · [HN 讨论](https://news.ycombinator.com/item?id=50499723)

加拿大广播公司新闻网（CBC News）的一项视觉调查在 LinkedIn 和 Monster 上发现了超过 1,500 条误导性招聘启事，宣称无需经验即可远程办公，但实际操作中会将求职者引流至一家多层次传销（MLM）公司，向其收取月度订阅费并通过发展下线获取报酬。调查报道发表后，超过 1,000 条招聘帖已被下架。

让此事成为新闻报道而非普通吐槽的细节在于，执行排查的竟然是一家新闻编辑室。这些帖子并非藏在互联网的某个阴暗角落；它们是全球最大的两个招聘平台上的标准信息流，一直挂在上面直到记者们一条条统计出来。

更宏观的图景是，“虚假招聘启事”如今已形成一套包含多种商业模式的产业——包括多层次传销漏斗、用来维持候选人池热度的幽灵职位，以及用于收割身份证明文件的求职申请表。这三种模式之所以运营成本极低，恰恰是因为平台按发布条数收费，却按举报次数治理。

## 能耗最高的语言，在测试中得分也最低 — 231 点

**231 点** · 124 条评论 · [news.umich.edu](https://news.umich.edu/generative-ai-uses-more-energy-on-non-english-text/) · [HN 讨论](https://news.ycombinator.com/item?id=50441444)

密歇根大学联合阿伯丁大学与剑桥大学发布的《语言—能耗鸿沟》（The Language–Energy Divide）研究，在 Qwen 3、Gemma 3 和 Llama 3.1 上测量了 Belebele 阅读理解数据集全部 122 种语言，以及 8 种翻译版 GSM8K 语言和一个开放对话集的推理能耗。不同语言生成单个输出 token 的能耗差异高达 8.3×。对于一组固定请求，英语的总能耗为 17.6 kJ，而普什图语（Pashto）高达 3,147 kJ，相差达到 179×。

两重机制叠加放大了这一差距：罕见或复杂的文字系统每个 token 消耗更多能量，同时低资源语言需要更多 token 才能表达相同的含义。更值得关注的是这项研究的“双重惩罚”发现——能耗足迹最大的语言，同时在任务准确率上也处于垫底水平。服务成本最低的用户获得更高质量的回答；其余用户支付了更高代价，得到的却是更差的输出。

评论区最有价值的纠偏指出，几乎每种语言单 token 的能耗都集中在 0.1 J 左右，绝大部分差距源于输出长度：最极端的案例是模型陷入死循环，有回应者发现同一句话被重复生成了 45 次。这把结论从硬件能效问题重新界定为解码策略问题，而且是一个完全可以修复的问题。另一个合理的质疑是模型代际——受测模型大约已是十八个月前的产物，在这个领域几乎相当于另一条产品线。

## 其余上榜新报道

- **[软件职位头衔家族谱系](https://zwischenzugs.com/2026/11/03/a-family-tree-of-software-job-titles/)** ([426 点](https://news.ycombinator.com/item?id=50499038), 201 条评论) — 从最早指代人力的“Computer”一路演进到“AI Agent / Context Engineer”，共 104 个职位头衔，按五年一行、七个谱系分支一列排布；作者借助 Claude 生成了一个 Graphviz 文件和一份描述用的 JSON 文件。真正有用的是图中的虚线箭头：它们标示的是现实职业流向，而非名义上的血缘承继。
- **[Woz 如何在造出电脑之前就写出了 Apple 1 BASIC？](https://retrocomputing.stackexchange.com/questions/17957)** ([305 点](https://news.ycombinator.com/item?id=50501594), 158 条评论) — 该站点向所有抓取器都返回了验证页，因此这里的解答来自评论区：在买不起第二台机器的年代，纸上手工汇编本就是常规做法，6502 的常用操作码一页纸就能写完且早已熟记于心，之后只需一次性敲入机器再就地调试。Woz 的壮举在于程序本身的体量，而非编写媒介。
- **[Ask HN：你最近在做什么项目？](https://news.ycombinator.com/item?id=50417407)** ([303 点](https://news.ycombinator.com/item?id=50417407), 1,088 条评论) — 11 月例行帖，评论数本身就是新闻：在一个满屏都是智能体框架的头版上，上千名开发者现身讲述自己正亲手搭建的东西。
- **[Show HN：用 190 行纯 JAX 实现 DeepSeek V3](https://github.com/Vaibhaav-Tiwari/deepseek-v3-jax)** ([268 点](https://news.ycombinator.com/item?id=50497589), 27 条评论) — 包含 MLA、解耦 RoPE、带一个共享专家和十六个路由专家的 DeepSeekMoE、无辅助损失负载均衡、序列级均衡损失以及多 token 预测，全部浓缩在一个不依赖 Flax 也不依赖 PyTorch 的可读单文件中。总参数量 36.2M，单 token 激活 13.6M，在一台 MacBook Air M5 上用公版侦探小说从零完成预训练。
- **[Claude Code 和 Codex 逆向工程了我 1994 款 Jeep 的 ECU](https://www.youtube.com/watch?v=WPj3aQ-xxpI)** ([238 点](https://news.ycombinator.com/item?id=50463399), 108 条评论) — 一段视频，评论区反复引用的一幕是智能体自行决定预充燃油泵并付诸行动，持续运行约十秒钟，直到人类叫停。一块 $3 的 Arduino 加上两个编程智能体对抗一台三十年前的发动机控制电脑，是今天头版上对“究竟什么发生了改变”最直观的演示。
- **[仅用四个 2 构造出任意整数](https://eli.thegreenplace.net/2025/making-any-integer-with-four-2s/)** ([224 点](https://news.ycombinator.com/item?id=50408713), 61 条评论) — 一篇重新翻红的 2025 年博文：只使用四个 2 和任意运算符，凑出任意自然数。小学算术能带你算到 6，阶乘能把上限推到 65,536，而要构造出 7 则需要请出伽马函数。
- **[借助 Antigravity 的 /teamwork 功能推进科学与工程研究](https://research.google/blog/advancing-science-engineering-with-antigravitys-teamwork-feature/)** ([210 点](https://news.ycombinator.com/item?id=50496811), 49 条评论) — Google Research 发布的关于其多智能体协作功能的博文；正文采用客户端渲染且无法抓取加载，因此此处仅呈现标题与评论区讨论。
- **[2026 年作为一名工程师的体验](https://shahar.blog/2026/11/08/on-being-an-engineer-in-2026/)** ([203 点](https://news.ycombinator.com/item?id=50426681), 312 条评论) — Shahar Glazner 针对“我们要完蛋了”情绪提出的反证法：如果人类对智能体毫无杠杆作用，而所有人用的又是同样的模型和框架，那么工程师的产出早就该趋同了。现实并未如此，说明杠杆依然存在某处——他如今的日常工作就是阻止自家的智能体去阻塞别人的智能体。
- **[为什么部分阿波罗任务曾携带榴弹发射器？](https://space.stackexchange.com/questions/37775)** ([200 点](https://news.ycombinator.com/item?id=50505271), 139 条评论) — 因为月球需要被敲一敲。ALSEP 迫击炮组件发射了四枚榴弹，由地球发送指令解除保险并引爆，作为月球表面实验的主动地震波源——评论区还直接引用了飞行手册原文。该站点同样屏蔽了自动化读取工具，评论区也注意到了这一点。

## 仍在榜上的热门报道

今日榜单中有 125 篇报道在过去四期汇总中已经收录。先前分数取自最初报道它们的那期文章，每个单元格内均标明了日期，因为其中部分条目上一次收录是在三晚前而非昨晚。下方每条增量均满足 `prior + delta = now`；唯一一条分数倒退的重榜帖——Claude Fable 5.2 从 11-12 的 996 点降至今日的 923 点——已予剔除，未按负值发布。

| 报道标题 | 上期记录 | 11月15日 |
| --- | --- | --- |
| [Jensen Huang resigns](https://apnews.com/article/nvidia-megaspeed-china-singapore-huang-5403f152a601cf82ce939f1d24fffa0f) | 4,041 (11-14) | 4,047 (+6) |
| [FAA issues national ground stop – lifted 4.5 hours later](https://www.nbcnews.com/news/us-news/faa-orders-nationwide-ground-stop-departing-flights-reasons-safety-rcna609247) | 1,631 (11-14) | 1,646 (+15) |
| [Tim Peters has died](https://discuss.python.org/t/in-memoriam-tim-peters-1952-2026/110028) | 1,432 (11-14) | 1,438 (+6) |
| [Foldable Flight: The Best Paper Airplanes](https://www.foldableflight.com) | 1,284 (11-14) | 1,288 (+4) |
| [Nvidia is preparing to oust Jensen Huang](https://www.wsj.com/business/nvidia-is-preparing-to-oust-nvidia-ceo-jensen-huang-30f421ad) | 1,224 (11-14) | 1,226 (+2) |
| [Smart home devices should work without the internet](https://docodethatmatters.com/home-automation-overnight-success/) | 1,197 (11-14) | 1,202 (+5) |
| [Service degradation on Microsoft 365](https://status.cloud.microsoft/) | 1,170 (11-14) | 1,171 (+1) |
| [Nvidia allegedly engineered scarcity by funding AI startups to buy its GPUs](https://www.techpowerup.com/354814/nvidia-allegedly-engineered-scarcity-by-funding-ai-startups-to-buy-its-gpus) | 1,003 (11-14) | 1,093 (+90) |
| [My AI agents found an unmapped Maya site?](https://pietromiotti.com/latest/maya-site) | 1,035 (11-14) | 1,036 (+1) |
| [Anthropic IPO](https://ipo.anthropic.com/us/) | 1,001 (11-14) | 1,003 (+2) |
| [AWS emulator](https://github.com/aws/aws-emulator) | 987 (11-14) | 991 (+4) |
| [Nvidia CEO Jensen Huang's letter to staff about affair](https://nvidianews.nvidia.com/news/a-message-to-our-company) | 986 (11-12) | 987 (+1) |
| [Lovable apps expose passport details and more than 200K private messages](https://www.crissyfield.de/research/lovable-en/) | 396 (11-14) | 968 (+572) |
| [LibreOffice actually works 365 days a year](https://twitter.com/LibreOffice/status/2121205272479998268) | 924 (11-14) | 953 (+29) |
| [.name Grandfathered](https://neil.fraser.name/news/2026/11/10/) | 936 (11-14) | 937 (+1) |
| [Rust 1.100](https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/) | 890 (11-14) | 900 (+10) |
| [Is Opus 5.5 nerfed? Thinking patterns changed on November 3](https://twitter.com/shanemelaugh/status/2119192075505893695) | 821 (11-12) | 825 (+4) |
| [Nvidia employees petition to bring back Jensen Huang](https://www.wired.com/story/nvidia-employees-petition-for-jensen-huangs-return/) | 812 (11-14) | 817 (+5) |
| [Reverse engineering my Coway air purifier to ditch the cloud](https://scottjg.com/posts/2026-11-11-reverse-engineering-my-coway-air-purifier-to-ditch-the-cloud/) | 780 (11-14) | 793 (+13) |
| [KetchUp – Open-source SketchUp alternative built with Rust and WebGPU](https://ketchup3d.github.io/app/) | 769 (11-12) | 771 (+2) |
| [Show HN: My $300 embroidery machine needed a subscription, so I built my own app](https://github.com/simpsoka/zigzag) | 735 (11-14) | 740 (+5) |
| [USPS now offers official ZIP Code boundary polygons](https://postalpro.usps.com/zcb) | 736 (11-14) | 737 (+1) |
| [Google Gemini routes personal Drive files and emails to human annotators](https://github.com/thisisme6598/gemini_files/) | 737 (11-12) | 737 (+0) |
| [Amazon saves millions by replacing Sonnet 4.6 with Strands Decider](https://strandsagents.com/blog/amazon-saves-millions-replacing-sonnet-with-strands-decider/) | 731 (11-14) | 732 (+1) |
| [Socratic Tutor](https://github.com/janestreet/agent_skills/blob/master/socratic-tutor/SKILL.md) | 708 (11-14) | 714 (+6) |
| [United Airlines bans AI agents from booking flights on behalf of travelers](https://www.cbsnews.com/news/united-airlines-bans-ai-agents-booking-flights/) | 680 (11-14) | 681 (+1) |
| [AlphaProof Code](https://deepmind.google/blog/introducing-alphaproof-code/) | 678 (11-14) | 679 (+1) |
| [AI usage generates a fragile codebase](https://evanxmerz.com/post/ai-usage-generates-a-fragile-codebase/) | 638 (11-12) | 645 (+7) |
| [Unlocking any car from X brand in most of the world](https://shubs.io/unlocking-any-car-from-x-brand-in-most-of-the-world/) | 629 (11-12) | 635 (+6) |
| [Why get an expensive Pi when I have an old phone?](https://so.long.thanks.fish/why-pi-when-i-have-an-old-phone/) | 450 (11-14) | 611 (+161) |
| [Tech companies are trying to shift the concept of privacy again](https://www.eff.org/deeplinks/2026/11/tech-companies-are-trying-shift-entire-concept-privacy-again) | 356 (11-14) | 591 (+235) |
| [A false smoke alarm almost drowned Jane Street's only NYC datacenter](https://michael.bacarella.com/2026/11/10/false-smoke-alarm-jane-street-datacenter/) | 587 (11-14) | 588 (+1) |
| [Payments Canada announces launch of Canada's Real-Time Rail (RTR) payment system](https://www.payments.ca/canada-launches-real-time-rail-bringing-247-payment-infrastructure-national-economy) | 585 (11-12) | 587 (+2) |
| [93% of paint splatters are valid Perl programs (2019)](https://www.mcmillen.dev/sigbovik/) | 585 (11-14) | 586 (+1) |
| [I'm not convinced the AI bubble exists](https://matteoraso.github.io/im-not-convinced-the-ai-bubble-exists.html#im-not-convinced-the-ai-bubble-exists) | 573 (11-12) | 579 (+6) |
| [Apple has new Mac app coming to make running local AI models easy](https://9to5mac.com/2026/11/10/apple-has-new-mac-app-coming-to-make-running-local-ai-models-easy/) | 569 (11-14) | 574 (+5) |
| [Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/) | 568 (11-14) | 570 (+2) |
| [Gemini Decisions API](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/) | 568 (11-14) | 569 (+1) |
| [Scion is back and is going to sell a kei truck in America](https://www.theautopian.com/scion-is-back-and-its-going-to-sell-a-freaking-kei-truck-in-america/) | 562 (11-14) | 563 (+1) |
| [KDE: The documentary [video]](https://tube.kockatoo.org/w/fFinNHfanLT7aBEb2B8y4c) | 297 (11-14) | 552 (+255) |
| [Outlook.com is rejecting email from domains without DMARC](https://mailroute.net/blog/outlook-rejecting-email-without-dmarc) | 549 (11-12) | 552 (+3) |
| [E-means: Outperforming k-means in one-tenth the epochs](https://e-means.github.io/) | 514 (11-12) | 521 (+7) |
| [Starlink Mini 2](https://starlink.com/mini-2) | 510 (11-12) | 514 (+4) |
| [Fable 5.2 one-shotted my nephew's dream game](https://notesbylex.com/fable-5-2-one-shotted-my-nephews-dream-game) | 504 (11-12) | 505 (+1) |
| [Gemini 4 Hydrogen and Orchestrator](https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity/) | 501 (11-14) | 504 (+3) |
| [Doomsday: Friday, 13 November, A.D. 2026 (1960)](https://www.science.org/doi/10.1126/science.132.3436.1291) | 487 (11-14) | 501 (+14) |
| [Blender 5.3 released with Gaussian Splat support](https://www.blender.org/download/releases/5-3/) | 495 (11-12) | 498 (+3) |
| [Monkey Island: all 13 versions side by side](https://monkeyisland.pages.dev/) | 421 (11-14) | 494 (+73) |
| [Show HN: Every satellite that passed over any place this week, and its photos](https://www.watched.earth) | 484 (11-12) | 494 (+10) |
| [Elevated errors on claude.ai, Claude Code, and platform.claude.com](https://status.claude.com/incidents/nn11wk485zfn) | 493 (11-14) | 493 (+0) |
| [Synaptics patent claims stop work on DisplayLink drivers](https://lwn.net/SubscriberLink/1102549/acbc92e00cee3a3f/) | 487 (11-12) | 491 (+4) |
| [Jonathan Blow – If AI solved coding, why is my software still the same? [video]](https://www.youtube.com/watch?v=IRK8h67ol7Q) | 445 (11-14) | 481 (+36) |
| [I'm making LLMs work on small and old devices](https://github.com/hyperionaidev/smolmaxxing/) | 478 (11-14) | 480 (+2) |
| [Microsoft Outlook/365 still down after 12 hours](https://twitter.com/MSFT365Status/status/2121079061774491735) | 452 (11-13) | 468 (+16) |
| [Tracking Anthropic-discovered vulnerabilities](https://www.vulncheck.com/blog/anthropic-glasswing-november-update) | 460 (11-14) | 460 (+0) |
| [Former Nvidia CEO Huang had a relationship with a second employee, sources say](https://www.reuters.com/technology/former-nvidia-ceo-huang-had-relationship-with-second-employee-sources-say-2026-11-12/) | 457 (11-14) | 458 (+1) |
| [Hyper-realistic sand with WebGL2](https://av.github.io/safe-sand/) | 445 (11-14) | 448 (+3) |
| [Show HN: Get your coding agent off ~2019 JavaScript, onto modern web primitives](https://github.com/GoogleChrome/modern-web-guidance) | 422 (11-11) | 447 (+25) |
| [AI unlocks Gödel's notebooks, said to contain hundreds of proved theorems](https://www.theguardian.com/science/2026/nov/13/kurt-godel-notebooks-ai-helps-unlock-hidden-discoveries-man-who-transformed-maths) | 417 (11-14) | 436 (+19) |
| [Chinese frontier AI models carry the fingerprint of export-controlled GPUs](https://unemploymentlabs.com/checkpoint-forensics) | 371 (11-14) | 425 (+54) |
| [Val Town is winding down](https://blog.val.town/winding-down) | 420 (11-12) | 424 (+4) |
| [Terminal borders that don't cost a cell](https://www.joshka.net/cell-borders/) | 398 (11-14) | 420 (+22) |
| [Ggml v1.0.0](https://github.com/ggml-org/ggml/releases/tag/v1.0.0) | 390 (11-14) | 414 (+24) |
| ["Humble Bundle just killed most of their security through vibecoding"](https://forums.spacebattles.com/threads/humble-bundle-just-completely-killed-most-of-their-security-through-vibecoding.1346295/) | 406 (11-14) | 413 (+7) |
| [Jensen Huang said to have had relationship with executive who reports to him](https://www.nytimes.com/2026/11/11/technology/jensen-huang-nvidia-affair.html) | 402 (11-12) | 411 (+9) |
| [It Takes 16 Clicks for a Student to Open a PowerPoint on an iPad](https://www.reddit.com/r/Teachers/comments/1xuup7a/technology_sucks_it_literally_takes_16_clicks_for/) | 382 (11-14) | 404 (+22) |
| [Protecting SSH Keys with macOS Secure Enclave](https://gatezh.com/posts/macos-secure-enclave-ssh-keys/) | 402 (11-14) | 402 (+0) |
| [Italy fines Meta $887M over Android users' data access](https://www.reuters.com/world/italy-fines-meta-887-million-over-android-users-data-access-2026-11-14/) | 255 (11-14) | 397 (+142) |
| [Dwarf planet candidate appears which takes roughly 280 years to orbit our sun](https://www.smithsonianmag.com/smart-news/astronomers-found-a-mysterious-object-orbiting-far-beyond-pluto-it-could-be-a-new-dwarf-planet-hidden-in-our-solar-system-180989857/) | 393 (11-14) | 394 (+1) |
| [$11.4M in Nvidia hardware vanishes during shipment from CA to TX](https://www.freightwaves.com/news/11-4-million-in-nvidia-hardware-vanishes-during-shipment-from-california-to-texas) | 377 (11-14) | 383 (+6) |
| [I asked every TV manufacturer 17 questions about how they spy on you](https://www.theverge.com/tech/1012372/tv-privacy-acr-questions) | 374 (11-12) | 379 (+5) |
| [Claude Fable 5.2 scores 65 on Artificial Analysis, highest so far](https://artificialanalysis.ai/models/claude-fable-5-2) | 379 (11-12) | 379 (+0) |
| [Writing correct software is hard and math alone won’t help us (2016)](https://pron.github.io/posts/correctness-and-complexity) | 374 (11-14) | 375 (+1) |
| [A live tree of systemd jobs on the boot console](https://codeberg.org/wvhulle/bootvine) | 375 (11-14) | 375 (+0) |
| [IceWM](https://ice-wm.org/) | 371 (11-14) | 374 (+3) |
| [AI is destroying the trust between writers and readers](https://www.theatlantic.com/books/2026/11/ai-literary-scams-amazon/689391/) | 362 (11-14) | 369 (+7) |
| [Critical RCE Vulnerability in Apache HTTP Server](https://www.wiz.io/blog/cve-2026-119618-rce-apache-http-server-vulnerability) | 369 (11-14) | 369 (+0) |
| [Edge0-145B: Frontier AI Capabilities on Your Own Computer](https://edge0.ai/blog/introducing-edge0-145b-frontier-ai-capabilities-on-your-own-computer) | 350 (11-14) | 355 (+5) |
| [Semi-transparent, colored cadmium telluride photovoltaic panels in agrivoltaics](https://www.anthropocenemagazine.org/2026/10/magenta-solar-panels-may-be-agrivoltaics-cleverest-trick-yet/) | 354 (11-12) | 355 (+1) |
| [Using voltage glitching to unleash the A100 in my mining card](https://blog.kate.land/posts/using-voltage-glitching-to-unlock-the-a100/) | 353 (11-14) | 353 (+0) |
| [Six Math Essentials](https://teorth.github.io/tao-web/six-math-essentials.html) | 323 (11-11) | 342 (+19) |
| [Lock Your GitHub Actions](https://hugovk.dev/blog/2026/lock-github-actions/) | 336 (11-14) | 337 (+1) |
| [Ableton Live 13](https://www.ableton.com/en/live/) | 335 (11-12) | 336 (+1) |
| [Muse Ember: Our smallest, most efficient model](https://research.meta.ai/blog/muse-ember) | 332 (11-12) | 334 (+2) |
| [Locating the source of a mysterious beep](https://simonwillison.net/2026/Nov/9/mysterious-beeps/) | 331 (11-12) | 333 (+2) |
| [Nintendo Takes Down Emulators and Firmware in Massive GitHub DMCA Sweep](https://www.ign.com/articles/nintendo-takes-down-switch-emulators-and-mod-chip-firmware-in-massive-github-dmca-sweep) | 321 (11-14) | 326 (+5) |
| [Emacs in the Age of Magic](https://commandlinesystems.com/magic.txt) | 303 (11-12) | 310 (+7) |
| [Abandoned Quake 4 expansion finished by modders and now playable](https://www.moddb.com/mods/openq4/downloads/openq4-0141-windows-x64) | 308 (11-14) | 309 (+1) |
| [Show HN: Yogurt – Free, private, open-source alternative to Granola](https://github.com/FrigadeHQ/yogurt) | 303 (11-14) | 305 (+2) |
| [Claude Whiteboards, Claude Sheets, and Claude Data](https://claude.com/resources/articles/sheets-whiteboards-data) | 297 (11-14) | 298 (+1) |
| [Can a Linear Program Do Weight-Space Programming?](https://nathan.rs/posts/weight-space-lp/) | 292 (11-12) | 294 (+2) |
| [After 600 experiments, here's what I discovered about JEPA world models](https://haddyalchaer.com/jepa) | 285 (11-14) | 293 (+8) |
| [Live airband on all frequencies from KORS. Victoria, CA also ground stopped](https://orcasairband.com/) | 291 (11-14) | 293 (+2) |
| [Global Microsoft Outage](https://www.cnn.com/2026/11/12/business/live-news/microsoft-global-outage-intl-hnk) | 281 (11-13) | 293 (+12) |
| [A great old-timey game-programming hack (2013)](https://blog.moertel.com/posts/2013-12-14-great-old-timey-game-programming-hack.html) | 250 (11-11) | 289 (+39) |
| [Your TV can see through walls (2025)](https://maurycyz.com/projects/fading/) | 281 (11-12) | 285 (+4) |
| [What constant surveillance is doing to children and parents](https://www.theatlantic.com/magazine/2026/12/location-tracking-apps-parental-surveillance/689031/) | 281 (11-14) | 281 (+0) |
| [AMD's Zen 6 Family: Feeding the Beast](https://chipsandcheese.com/p/amds-zen-6-family-feeding-the-beast) | 274 (11-14) | 274 (+0) |
| [FM-1 Workbench](https://open.m-vave.com/fm1-workbench) | 265 (11-14) | 272 (+7) |
| [PyPI's redesigned project pages with clearer security signals are now live](https://blog.pypi.org/posts/2026-11-06-ui-updates-complete/) | 159 (11-14) | 269 (+110) |
| [Foundation Models framework](https://developer.apple.com/foundation-models-framework/) | 267 (11-14) | 267 (+0) |
| [Our software engineering interviews are changing a little](https://blog.janestreet.com/software-engineering-interviews-are-changing-a-little/) | 261 (11-14) | 263 (+2) |
| [Brave Search API now accepts agentic payments via the x402 protocol](https://brave.com/blog/search-api-agentic-payments/) | 260 (11-14) | 262 (+2) |
| [Show HN: Valencia, Spain in Sim City/Isometric View](https://tinyvalencia.com/) | 244 (11-11) | 261 (+17) |
| [Horible public key tricks](https://maurycyz.com/projects/badcert/) | 257 (11-12) | 261 (+4) |
| [Found: A protein that drives ageing without unleashing inflammation](https://www.nature.com/articles/d41586-026-03638-3) | 248 (11-14) | 257 (+9) |
| [Unsloth Qwen3.8-27B Quantizations – Dynamic v3.1 Update](https://unsloth.ai/docs/models/qwen3.8) | 236 (11-14) | 257 (+21) |
| [What's new in the .NET 11 runtime](https://learn.microsoft.com/en-us/dotnet/core/whats-new/dotnet-11/runtime) | 254 (11-12) | 256 (+2) |
| [Show HN: Isometric SF – A pixel-art map of the SF Bay Area](https://isometricsf.com/) | 246 (11-14) | 252 (+6) |
| [Show HN: I recreated Papers Please but you're deciding which YC startups to fund](https://termsheetplease.com/) | 244 (11-14) | 247 (+3) |
| [Faster Retrieval for Better, More Efficient RAG](https://machinelearning.apple.com/research/faster-retrieval) | 240 (11-14) | 241 (+1) |
| [Announcing .NET 11](https://devblogs.microsoft.com/dotnet/announcing-dotnet-11/) | 238 (11-12) | 240 (+2) |
| [Atuin Threads: All your agent sessions on every machine](https://blog.atuin.sh/threads-agent-sessions/) | 237 (11-14) | 239 (+2) |
| [Talking Zen 6 with Mike Clark at AMD In-Depth](https://chipsandcheese.com/p/talking-zen-6-with-mike-clark-at) | 239 (11-13) | 239 (+0) |
| [Process Explorer for macOS](https://github.com/microsoft/Procexp-Mac) | 234 (11-12) | 235 (+1) |
| [Turning a 22-year-old Postgres type-confusion primitive into RCE](https://mehmetince.net/part-3-6-how-i-ended-up-turning-a-22-year-old-postgresql-type-confusion-primitive-into-rce-cve-2026-6460/) | 228 (11-13) | 232 (+4) |
| [A technical vision for the Haskell ecosystem](https://discourse.haskell.org/t/a-technical-vision-for-the-haskell-ecosystem/15078) | 224 (11-14) | 231 (+7) |
| [We need more goat sacrifices](https://www.experimental-history.com/p/we-need-more-goat-sacrifices) | 225 (11-14) | 226 (+1) |
| [Why Zig over C for Systems Programming](https://www.mtsoukalos.eu/2026/11/why-zig-over-c-for-systems-programming/) | 201 (11-13) | 218 (+17) |
| [Show HN: Live map of U.S. flights during tonight's FAA nationwide ground stop](https://grounds.top/) | 206 (11-14) | 215 (+9) |
| [The Web Is More Than Enough](https://ftrain.com/aboard-the-web-is-more-than-enough) | 214 (11-14) | 214 (+0) |
| [All US airports are currently ground stopped](https://twitter.com/flightradar24/status/2121347654714077605) | 210 (11-14) | 213 (+3) |
| [Queens Public Library under ransomware attack](https://connect.queenslibrary.org/) | 207 (11-11) | 213 (+6) |
| [Minnesota guitarist's "palmfrets" invention strikes a new chord](https://www.echopress.com/business/minnesota-guitarists-invention-strikes-a-new-chord) | 195 (11-14) | 201 (+6) |
| [What happened to 3Com?](https://dfarq.homeip.net/what-happened-to-3com/) | 198 (11-14) | 200 (+2) |

## 主线脉络

**今天所有的智能体故事讲的其实是同一件事：你评估的东西，并不是你部署的东西。** 高盛在承销 Anthropic IPO 前几周将 Claude Code 的使用权限收归仅限工程师。Apiiro 统计到 1,122 个公开文件中存在因审批弹窗被设为永久授权而泄漏的凭证。一位迁移笔记作者离开 Claude Code，是因为它今年发了 244 个版本，且超过四分之三的更新都改了系统提示词。MaxxBench 证明，对任务规格做 3.5% 的微小改动，就让 Gemini 3.8 Flash 丢掉了二十分的基准测试领先优势。这些案例都不是在说模型变差了。每一个都在说明：运行框架、权限边界与评估基准各自是独立的产物，而最常被拿来测量的那个，恰恰是最少真正上线运行的那个。

**底层的资本流动则从未停歇。** Nvidia 依然是这页榜单的脊梁——Jensen Huang 辞职帖获 4,047 点、产能稀缺指控获 1,093 点、本周早些时候还有失踪的 $11.4M 货柜报道——而如今内存层也走上了法庭：圣何塞的一名法官驳回了撤诉请求，让一起 DRAM 串谋诉讼继续推进，呈堂证据包括 HBM 长期锁单以及创纪录高价下的零扩产。美国商务部长正在起草的监管规则，恰好触及一家由其昔日执掌公司客户运营的数据中心。而微软研究院失去了一支五十人的 AI 实验室，因为在当下的估值体系里，没有变现产品路径的优秀研究不过是一个四舍五入的误差项。

**与之形成对冲的，是人们仍在亲手打造小而管用的东西。** 一个跑着 Debian 和几个容器的 $10 加密狗。一个放任攻击者按下化霜按钮以便统计试探者的单文件蜜罐。只因手头没有机器而写在纸上的 Woz 版 BASIC。在笔记本电脑上用侦探小说从零训练、仅 190 行可读 JAX 代码写就的 DeepSeek V3。四个 2 凑出所有整数。以及今日头版最妙的笑话——同时也是货真价实的物理学：阿波罗宇航员带上月球一具榴弹发射器，只为朝月面轰出四发小炸药，然后侧耳倾听回响。
