---
title: "Hacker News 首页精选 — 2026年12月1日"
pubDate: 2026-12-01
description: "密码学审查小组公布评估结论，该攻击在算力上属于“银河级”；Best Buy 重新将 4K 蓝光光盘摆上货架；一家客服 AI 初创公司在业务最繁忙的一周因运行自家测试套件而遭停用。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

截至太平洋标准时间 13:00，对全部 500 个排位条目进行的完整扫描显示，共有 158 篇报道突破 200 点。其中 123 篇昨天已在榜上——排名前四的条目在一天内分别仅增加了 1、4、3 和 3 点，这正是首页榜单处于冻结状态的典型表现。新上榜的共 35 篇。

头条正是所有人都在等待的消息：Cryptography Incident Review Group 发布了周日承诺的评估报告，其结论用了一个新闻稿里罕见的词——*银河级（galactic）*。榜单其余部分则从十几个不同侧面印证着同一个主题。一家客服 AI 初创公司在全年最繁忙的一周被关停了生产模型，只因它的回归测试看起来像模型蒸馏。Amazon 发布了一款开放权重的编程模型。Netflix 声称能够从裁剪过的 8-bit 视频中重建 16-bit 场景参考 HDR。而打造出 Heretic 的开发者写下了一封当时无人察觉的告别信，等人们反应过来时为时已晚。

## 审查小组定论：攻击真实存在，且处于“银河级”算力门槛 — 793 点

**793 点** · 435 条评论 · [cirg.org](https://cirg.org/statements/1/) · [HN 讨论](https://news.ycombinator.com/item?id=50707834)

这份声明简短、偏重技术细节，而且在经历了一周的哈希承诺与 Twitter 考古之后，多少显得有些虎头蛇尾。Anthropic 于 11 月 16 日私下向该小组分享了研究成果。核心结果是一个针对特定模格（module-lattice）问题的**量子拟多项式时间（quasi-polynomial-time）**算法，覆盖部分版本的 Ring-LWE 与 Module-LWE——这正是 ML-KEM 和 ML-DSA 所依赖的数学假设。

接下来才是关键部分。CIRG 表示，将该算法应用于现行 NIST 标准时，“所需的计算量远超此前已知的最佳攻击手段”，而此前的攻击早已遥不可及。按他们的说法，新攻击的规模处于**银河级**。一条脚注给出了具体量级：即便是 2^1000 次量子运算，也远不足以攻破 ML-KEM-512 或 ML-DSA-44，“哪怕是在对攻击者极其有利的假设下”。他们还指出，Anthropic 未发现任何能改进针对主流方案的经典攻击的方法，也未在非结构化格上取得任何突破——事实上，这份报告反而强化了非结构化格的安全性论证。

真正微妙的地方在于渐近复杂度声明，而 CIRG 的第三条脚注不动声色地抽空了它对已部署标准的实际威胁。对于 2 的幂分圆环上的秩为 k（rank-k）的模格，该算法的加速表现为 n^poly(k)·log n，即在固定秩 k 时为 n^O(log n)。然而 ML-KEM 和 ML-DSA 是通过在保持 n=256 不变的前提下提高*秩*（rank）来提升安全等级的。换言之，该算法随一个标准本身并不缩放的参数而改善。在向任何人宣称 Kyber“在极限情况下已被攻破”之前，建议把这条脚注读上两遍。真正被打破的，是“针对结构化格的最快量子攻击在 n 上是指数级的”这一假设。现在它在 n 上变成了拟多项式级。这是一个针对真实假设的真实研究成果，但它对 2026 年的密钥交换没有任何实质影响。

该小组给出的建议暴露出在场人士无人认为此事迫在眉睫：继续向后量子密码学（PQC）迁移、选择应用所能承受的最高安全等级、在不同数学基础之间采用混合方案、为密码敏捷性（agility）做架构设计、标准化*更多*样化的方案，以及——针对各大实验室——公开你们尝试了什么、什么方案经受住了考验、消耗了多少算力。最后这一条是整起事件中唯一真正具有新意的政策诉求，而且提得很有价值。

关于泄露论文标题推文的另一条提交在[这里](https://news.ycombinator.com/item?id=50701252)（**555 点** · 768 条评论），论文代码仓库在[这里](https://github.com/anthropics/formal-math)（**311 点** · 162 条评论），Cloudflare 的解读在[这里](https://blog.cloudflare.com/pq-is-still-safe/)（**221 点** · 39 条评论）——目前流向 Cloudflare 的人类流量已有 73% 采用后量子加密，他们对硬件门槛的总结最为直白：朴素实现需要数十亿个逻辑量子比特，而如今的水平只有数千个。椭圆曲线和 RSA 仍会率先倒下。

不过，治理层面的质疑依然存在。该小组周日成立时，只是一个挂着占位主页的 21 人团体，成员名单恰恰就是它所审查的那场闭门研讨会的演讲者名单。如今同一批人又给这份成果打了分。定论读起来严谨且在技术上足够坦诚——受人操控的审查者写不出“银河级”这样的词——但“自己审查自己的会议”，依然会是外界记住这件事的方式。

## Best Buy 重新将 4K 光盘摆上货架 — 673 点

**673 点** · 549 条评论 · [mediaplaynews.com](https://www.mediaplaynews.com/the-odyssey-was-not-a-one-off-best-buy-putting-4k-uhd-discs-back-on-store-shelves/) · [HN 讨论](https://news.ycombinator.com/item?id=50707866)

下架电影光盘三年后，Best Buy 重新开始销售 4K Ultra HD 蓝光光盘。CEO Jason Bonfig 在 11 月 24 日的财报电话会议上表示：“收藏群体对实体媒介的兴趣不断增长，促使我们本月在 14 家门店开设了新的沉浸式音乐专区，并将 4K UHD 新片带回大多数门店。”这一动作始于 Christopher Nolan 的《*The Odyssey*》，该片于 11 月 17 日发行光盘，并在门店入口处的小型纸板展架上陈列。目前已有约 15 部影片标注为“Sold by Best Buy”，而非通过该连锁店于 2025 年 8 月开设的第三方市场渠道销售。

区区 15 部片子谈不上品类复兴，也没人该假装如此。大众走量的普通 DVD 依然没有重返卖场；回归的是收藏级产品——单价更高、印量有限、面向发烧友买家。文中用黑胶唱片作类比非常贴切，但也附带了同样的前提：一个利基市场可以很健康，但与该媒介昔日的体量相比仍只是零头。

评论区比报道本身更精彩。一位评论者描述，流媒体播放的 4K 版《*Matrix Reloaded*》高速公路追逐戏，恰好在卡车相撞的一瞬间糊成了压缩马赛克。另一位则在推动 PC 端 4K 播放的 DMCA 豁免，因为 Intel 关停了 SGX，直接破坏了用户自己买来的硬件上的 DRM 验证链。诚实的总结是：实体媒介本质上是所有权问题的一种变通方案，而非什么更先进的技术。光盘之所以胜出，是因为比特不是租来的——这是一项披着技术外衣的法律区隔。

## CrowdGPT 试图利用闲置 GPU 训练模型 — 576 点

**576 点** · 232 条评论 · [crowdgpt.net](https://crowdgpt.net/) · [HN 讨论](https://news.ycombinator.com/item?id=50705136)

该项目的卖点是：利用人们手头现有的硬件，打造一个零成本、无数据中心、100% 开源的模型。它提供支持 CUDA、ROCm、MPS、XPU 和 CPU 的桌面端应用或无头客户端，从公开的 Hugging Face 数据集中流式拉取 10MB 数据分片，仅上传模型更新量，服务器在检查大小、NaNs 和范数边界后，交由对等节点交叉验证。客户端是一个可审计的单一 Python 文件，权重发布在 Hugging Face 上。网站配有排行榜、活跃 GPU 计数器和留出集损失曲线图，但在无 JS 抓取下这些区域全显示为短横线。

“更环保”的宣称最先站不住脚，评论区最高赞回复直接将其拆解。游戏 PC 里的 GPU 与机柜里的 GPU 消耗同样的瓦数；数据中心真正带来的是利用率、散热效率，以及最关键的一点——显存。跨消费级显卡的分布式训练严重受限于带宽，而没有模型并行，你只能把一个小模型勉强训练得很差。一位评论者给出了坦率的评价：这项目本身值得做，但把环保口号撤掉吧，否则懂技术的人不会把其余部分当回事。

剥离这些之后，剩下的仍是一个颇具价值的协同计算课题。目前大约有两吉瓦的 RTX 级别算力处于闲置状态，而在公网之上开展低通信开销训练的研究直到最近才真正成为可能。评论区第二精彩的观察也最为泼冷水：这简直就是超级智能为了确保自身存续而会搭建的那种项目。行吧。任何人最先该问的问题其实是：这个项目由谁运营？网站对此只字未提。

## Philipp Emanuel Weidmann，1985–2026 — 569 点

**569 点** · 245 条评论 · [reddit.com](https://www.reddit.com/r/LocalLLaMA/comments/1y9gsrf/philip_emanuel_weidmann_developer_of_heretic/) · [HN 讨论](https://news.ycombinator.com/item?id=50704546)

Heretic 的开发者离世，年仅 41 岁。他于 11 月 28 日在自己现已归档为只读的代码仓库中提交的那篇名为 Farewell 的 issue，事后读来，已然清晰地显露出它的真实性质。

> “随着 AI 不断渗透你们的生活，你们会发现，控制自己所用的模型正逐渐从言论自由问题演变为思想自由问题。AI 将成为你们观察世界的透镜，而不只是办事的工具。争夺亲手塑造这枚透镜的权利，无异于捍卫你们体内的人性本身。再会了，朋友们。在这样的时代里，一个人理应以被称为异端（heretic）为荣。”

他在文中明确表示不会指定继任者，建议贡献者自行组织。周末时还把这篇 issue 当作项目隐退公告来读的 HN 评论者们，如今都将其视作一封遗书；而来自他生前居住地博帕尔（Bhopal）的一则新闻报道，也证实了一名 41 岁德国 IT 从业者的死讯。Weidmann 曾是这里的社区成员，账号为 `p-e-w`，在开发 Heretic 之前，他还写过 GNOME Shell 下对 BitBar 的重新实现——Argos。

Heretic 意义重大。在此之前，消融拒绝行为（abliteration——即计算有害提示词与无害提示词之间的均值差方向，并将其从权重中减去，从而消除模型的拒答机制）还属于一项研究课题，而 Heretic 把它变成了单条命令即可完成的操作。如今，这项技术已成为开源权重中所谓“无审查”的默认心智模型，而他对此的立论始终如一：既然你拥有这台机器，你就该拥有这枚透镜。过去三天得分最高的两篇帖子，分别属于他的代码和他的离世。如果你此刻正是评论区里那个在心里默默盘算自身处境的人：美国请拨打 988，英国撒玛利亚会（Samaritans）请拨打 116 123，在做出决定之前，这通电话值得一打。

## Hetzner 正式推出推理 API 服务 — 501 点

**501 点** · 168 条评论 · [hetzner.com](https://www.hetzner.com/ai/inference-api/) · [HN 讨论](https://news.ycombinator.com/item?id=50712416)

这家德国主机商上线了一项兼容 OpenAI 的推理 API，并附带兼容 Anthropic 的接口端点，提供纯欧盟境内托管、零数据留存、ISO 27001 认证，以及——最关键的细节——将缓存与未缓存的输入价格并列标明。Kolibri 1 的价格为每百万输入 token €0.07、输出 €0.28，缓存输入 €0.018。GLM 5.3 为输入 €0.63、输出 €2.52、缓存 €0.158。GLM 5.3 Flash 为 €0.10 / €0.40 / €0.025。BGE M3 向量嵌入为每百万 token €0.01，缓存免费。以上价格均不含增值税（ex-VAT）。

低价本身并不是看点。真正的看点在于，一家已经与客户建立计费关系、拥有现成欧洲数据中心且素以“非美国实验室”著称的基础设施托管商，如今可以为那些无法将提示词发往 OpenRouter 良莠不齐转售市场的企业充当推理供应商。评论区第一条回复说的正是这一点：OpenRouter 上有些供应商“名声不算干净”，对欧盟企业而言这几乎是无需犹豫的选择。大家想要却暂时没有的模型只有一个：DeepSeek 4.1。

评论区也给出了两条质疑，都来自实际用户。Hetzner 并非欧洲最便宜的选择——有人拿 Entrim 做对比，价格更低且模型目录更全。还有一位老客户表示，由于 S3 存储服务接连发生长达数天的宕机，期间客服回复含糊、恢复期限一再矛盾，他们正在迁离 Hetzner。把主权推理架设在能凭空消失三天的对象存储之上，倒也算一种颇具特色的主权。

## Bob 的公司 — 474 点

**474 点** · 273 条评论 · [lucumr.pocoo.org](https://lucumr.pocoo.org/2026/11/28/bob/) · [HN 讨论](https://news.ycombinator.com/item?id=50712373)

Armin Ronacher 写了一篇关于一家小型软件公司的短篇故事。Bob 在 1999 年时 21 岁，面向玩车人群销售一款小众工具，后来公司发展到 16 名工程师，薪水向来不算高，但也从未裁过人。直到他发现了 Claude 和 Codex，算了算人均营收，便裁掉了除最优秀的三人之外的所有工程师，只留下他们来审查他的智能体在周末生成的 PRs。他觉得自己自 2000 年代中期以来第一次找回了亲手写代码造东西的感觉。

真正的刀子藏在倒数第二段。Bob 的护城河从来不是代码——而是那个细分市场太小，大厂懒得介入，同时你还得具备领域知识并能接触到特定的车辆才能入局。如今模型已经掌握了其中大部分知识。Bob 用来取代手下工程师的工具，同样也让别人取代 Bob 成为了可能；而且剩下的那三名工程师心里门儿清，这正是他们干劲低落、随时可能离开的原因。

评论区都在争论 Bob 的决定是否失策，这完全抓错了重点。Bob 最终或许会变成一家更精简的公司，也可能沦落到光杆司令、客户归零。这个故事真正揭示的是：曾经的护城河是隐性知识（tacit knowledge），而隐性知识恰恰是整个行业过去定价为零、随后又将其自动化掉的东西。现实中有很多个 Bob。其中一些人此刻正在读着这个讨论串，从中认出了自家公司的损益表（P&L）。

## 智能体编排框架（Agent Harness）可视化指南 — 431 点

**431 点** · 70 条评论 · [newsletter.maartengrootendorst.com](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses) · [HN 讨论](https://news.ycombinator.com/item?id=50702171)

Maarten Grootendorst 锁定了四个智能体编排框架（harness）——Pi、OpenCode、Hermes 和 OpenClaw——在特定提交版本下的代码状态，用三十多张图表将其逐层拆解，并从他书中用于教学的极简框架 TinyAgent 一步步搭建起来。文章对当前技术栈给出了最凝练的一句话定义：模型本身是无状态的，而编排框架则是它外围的一切——负责构建提示词、执行工具、存储会话状态以及强制执行护栏规则。

最有价值的地方在于，同一个模型放进四个不同的编排框架里，会产生成四个截然不同的智能体。Pi 走极简路线，允许智能体修改框架自身；OpenCode 拆分为共享服务端与多个客户端；Hermes 会把技能（skills）循环写回记忆系统；OpenClaw 则挂载了 30 多个聊天通道。这些绝非表面差异——它们直接决定了模型能做什么，以及完成任务要烧掉多少上下文。

评论区给出了恰如其分的提醒：这只是快速演进代码库的一张快照，编排框架的具体行为高度依赖版本，没有哪张架构图能经受住代码迭代的冲刷。应当把它当作设计决策的地图来读，而不是使用文档。此外，正如一位评论者所说，这篇文章读起来像是人类写的——在 2026 年 12 月，这显然成了一句值得记录的赞美。

## Anthropic 在全年最繁忙的一周将其停用 — 388 点

**388 点** · 286 条评论 · [weli.dev](https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year/) · [HN 讨论](https://news.ycombinator.com/item?id=50716345)

一家为网店开发 AI 客服智能体的小型初创公司，今天下午被切断了生产环境模型，报错只有一行字：`model: "claude-opus-5-5" is suspended for this organization`。事前没有邮件通知，事后没有解释说明。他们每年在 Anthropic 上的消费大约为 $500K。

一周前，其推理服务商的信任与安全团队曾标记一批“似乎不符合 Anthropic 使用政策”的流量——说白了，就是涉嫌模型蒸馏——并给了他们 24 小时时间解释。触发警报的其实是他们的回归测试套件：每次发布前，他们都会针对智能体的当前版本和修改后版本，重复跑同一套脚本化的客服对话，并由另一个模型对回答打分。这正是合格工程团队的标准做法。但在外部看来，短时间内爆发大量几乎完全相同的提示词，跟有人批量采集输出去训练模型一模一样，问题也正出在这里：检测启发式规则无法区分评测套件与蒸馏攻击，而且服务政策里也没有“这是我在测试自家产品”的申诉通道。

他们在两小时内就回复了邮件，附上了 API 密钥、提示词，主动提出可以提供代码、日志以及随时配合任何想核实情况的人通话，并询问应当采取什么措施才能让这类流量不再被误标——比如使用白名单密钥、请求元数据，或者任何可行方式。结果石沉大海，一周后等来的就是静默封停。目前他们已故障转移至 OpenAI。

这是一个浓缩版的供应商集中度风险样本，评论区对此心知肚明。那种轻飘飘的“你们早就该做多供应商故障转移”的论调其实站不住脚——他们本来就做了。真正的教训在于：封停属于业务连续性事件，却没有申诉路径、没有 SLA、电话那头也没有活人；而且你的依赖度越高，反而越不可能事先收到邮件。顺带一提，每天花 $1,200 处理“我的订单到哪了”这类流量，确实是一笔不小的开销——直到你发现字符串匹配就能解决其中绝大多数问题。

## 19 款假冒“Meta Ads Manager”应用，其中两款登上苹果顶部广告位 — 387 点

**387 点** · 161 条评论 · [husseinsaleh.com](https://husseinsaleh.com/2026/12/01/fake-meta-ads-manager-apps-pass-app-store-review-apple-ads/) · [HN 讨论](https://news.ycombinator.com/item?id=50714812)

11 月 30 日，Hussein Saleh 在 App Store 搜索“ads manager”。排在第一位、标注为 *Ad* 的结果并非 Meta 的应用，而是一款上线仅两周、零评分、使用类 Meta 图标且由个人开发者账号发布的应用。Meta 正牌的 Ads Manager 反而排在它后面。第二天，另一款假冒应用又占据了同一个付费广告位。

11 月 18 日至 30 日期间，共有 19 款此类应用上线，分别来自 19 个不同的开发者账号。每次的手法如出一辙：先提交一个能正常运行的诱饵应用——报价工具、店铺账本、礼品卡看板——通过审核后，攻击者从服务端切换开关，将其变成“Meta Ads Manager”。随后应用在内置 webview 中加载真正的 facebook.com 登录页并读取会话 Cookie，这也正是双重认证（2FA）对此毫无作用的原因。他下载的三款应用中都包含对 `c_user`、`xs` 和 `datr` 的引用。早在 2025 年，一个测试账号的广告账户和商务资产组合在两到四小时内就被洗劫一空。

真正该终结“苹果能否做得更好”这一争论的事实是：他早在 2025 年 7 月就提交过完全相同的作案手法报告，附带了样本、哈希值、抓包数据和录屏，而苹果只是逐个下架了那批应用，并以“超出范围”为由关闭了报告。2026 年 10 月 16 日——就在这波攻击前六周——苹果才收紧了隐藏功能条款。但从结构上看，这种审核模式根本抓不住此类攻击，因为审核只发生一次，而审核员能看到什么全由攻击者决定。苹果在这里并不是监管商店不力，而是在把广告位卖给攻击者，并从赃款中抽成。

## Amazon 发布自研开放权重编程模型 — 377 点

**377 点** · 179 条评论 · [aboutamazon.com](https://www.aboutamazon.com/amazon-ergo) · [HN 讨论](https://news.ycombinator.com/item?id=50718402)

Ergo 是一款面向软件工程的智能体推理模型，采用定制的“Amazon Ergo Open-Weights License”以开放权重形式发布，并在 Bedrock 上提供托管服务：每百万输入 token 收费 $1、缓存输入 $0.03、输出 $3，在 Trainium3 上输出速度超过 400 tokens/s。Amazon 宣称该模型在其公布的所有七项编程基准测试中位列美国开放权重模型第一，且在所有对比模型中稳居前二。

先看表格，再看摘要。在 DeepSWE 上，Ergo 以 74.2 分排在第二，落后于 Kimi K3.1 Pro（77.9），领先于 Opus 5.5（71.3）和 GPT-6 Astra（71.2）。在 AutomationBench-AA 上它以 70.0 分再次位居 Kimi 之后列第二。而在 Terminal-Bench Science 0.1 上，它仅以 21.3 分排第四，远逊于 GPT-6 Astra 的 67.9 和 Opus 5.5 的 61.2。可见“美国开放权重模型第一”这个限定词在声明里扛了很大一部分担子，而在距离 Amazon 主场最远的那项基准测试上，Ergo 的差距并不小。

真正有意思的事实藏在评论区：它的架构平平无奇。8,192 隐藏维度、262k 词表、标准 MoE、常规注意力机制。堪称软件里的丰田卡罗拉。这意味着胜负手在于预训练数据、后训练强化学习（RL）以及推理服务栈——Trainium3 常态 400 tok/s，号称 Turbo 模式下可达 2,200 tok/s。这正是那种上不了头条的 AI 进步：同样的架构，训练得更好、速度快得多、价格只有三分之一。附带定制许可证的“开放权重”并非开源，如果你打算基于它做商业产品，许可证条款才是真正需要细看的地方。

## 写论文不再是能力信号 — 371 点

**371 点** · 294 条评论 · [lemire.me](https://lemire.me/blog/2026/11/30/writing-a-paper-is-no-longer-a-signal/) · [HN 讨论](https://news.ycombinator.com/item?id=50706635)

Daniel Lemire 担任一家期刊的编辑，他在文中公布了每周的投稿量统计，并提出了一个观察：如今他自己在攻克难题时，他的智能体就能顺手把一篇像模像样的论文——包括 PDF、图表、表格和讨论部分——写出来。“我完全可以每隔一天就产出一篇研究文章，甚至更快。”他的结论是，论文这种产物已经不再是能力的信号，学术声望迟早也会随之贬值，学者们应当回归解决实际问题本身。

评论区提供了比文章本身更有力的证据。一位担任两个顶级计算机科学会议程序委员会成员的审稿人表示，投稿中的拼写和语法错误几乎绝迹，但有大量论文实质上根本读不通——术语被堆砌上去，作者却并不理解其含义，论点一经细读便支离破碎。一位工业界读者对设计文档发出了同样的抱怨：现在任何人一下午就能生成一份版式整洁、数据详实的 design doc，但只要你追问一个问题，整份文档当场就会散架。

一位博士生的反驳则是 Lemire 未曾正面回应的：如果昨天的杰作如今烂大街，那么门槛就会上移，人们会去产出*更优秀*的工作。或许吧。评论区另一条观察指出，写作原本就是人们学习的方式——“在该领域著书立说（wrote the book on X）”之所以有分量，是因为写书的前提是真正理解。把这道前置要求撤掉，你并不会通过其他途径自动获得理解，只会让真正懂行的人变得更少。这就是代价，而目前还没有哪家机构为它定过价。

## usb2shell：插上 USB 接口即获取 root 权限 — 360 点

**360 点** · 168 条评论 · [usb2shell.com](https://usb2shell.com/) · [HN 讨论](https://news.ycombinator.com/item?id=50706614)

CVE-2026-98232 是 Linux SCSI 核心子系统 `scsi_cdl_enable()` 中的一个栈越界漏洞，当系统自动扫描新插入的 USB 存储设备时即可触发。恶意设备可以读取最多 64 字节的内核栈数据，并在其自选的偏移位置覆写 1 个字节。Drivesec 利用一台 Cynthion 设备，通过真实的物理 USB 接口，在启用 KASLR 的原版 Debian 6.12.22 内核上将该漏洞转化为了 root 命令执行。命令会在设备拔出时触发运行。

触发前提确实存在，但远比“所有 Linux 机器都沦陷了”要窄：需要未打补丁的 Linux 6.5 及以上内核、启用了 `usb-storage` 或 `uas`，以及短暂的物理接口接触。该漏洞已在 6.6.158、6.12.112、6.18.54、7.2.8 和 7.3 中修复，上游补丁提交为 `3d676e458fe0`。无需挂载、无需登录、无需点击——在用户态看到磁盘设备之前漏洞就已经触发。Android 内核同样受影响，但在他们测试的构建版本上写入操作并未越界，因此仅构成信息泄露。

陌生人能接触到 USB 接口的场景清单本身就说明了一切：车载信息娱乐系统、电动车充电桩、POS 终端、自助服务亭、机上娱乐系统、工业 HMI、智能家居网关。一个令人坐立不安的脚注是，AI 代码审查工具 Sashiko 最先在 linux-scsi 邮件列表报告了这个漏洞。Drivesec 则是独立发现并编写了漏洞利用程序——但“AI 发现内核漏洞”的时代如今产出的已经是实打实的 CVE，而不只是博客文章了。

## 密码学末日，或者说：大家都冷静点 — 345 点

**345 点** · 189 条评论 · [argmin.net](https://www.argmin.net/p/cryptopocalypse) · [HN 讨论](https://news.ycombinator.com/item?id=50716305)

Ben Recht 的这篇文章是一篇附带参考文献的吐槽长文。Shor 算法已经问世 32 年，RSA 依然在被广泛使用，因为真正意义上有用的量子计算机根本不存在——没有任何机器分解过比 15 更大的整数，云上的“量子”服务也干不了什么正经活。他并不反对相关研究，他反对的是 AI 实验室、加密货币推销者和理论计算机科学家趁着感恩节联手制造恐慌。

他点出了具体的传导链条：Scott Aaronson 在那篇关于 OpenAI 理论论文的“HOLY SHIT”博文里顺带提了一句密码学，消息来源标注为“多个可靠信源”，随后在推特上经过一周的发酵，一路滚雪球变成了“RSA 已被攻破”和“快停用 SSH”。正如 CIRG 声明如今所证实的，实际发表的结果只是一个针对格假设、且需要银河级算力成本的量子算法，而此前的传言连针对的密码原语都搞错了。

不过有一点我持保留意见：“量子计算机不存在”固然属实，却并未切中要害。这项成果讨论的本就不是谁能造出来的实体机器，而是某项安全假设在渐近意义上是否成立——而这个问题的答案确实改写了。两件事可以同时成立：恐慌确实是人为制造的，而关于 n 与 k 的那条脚注也确实颇具分量。Recht 描述的病灶并非公众对密码学反应过度，而是这样一种科研文化：一个哈希承诺加一个群聊截图就能跑赢预印本，而“根据多个可靠信源，我几乎可以肯定”会被当成客观数据来引用。

## OpenAI 提议限制超级智能的智力上限 — 306 点

**306 点** · 465 条评论 · [openai.com](https://openai.com/index/people-must-remain-in-control-of-the-future/) · [HN 讨论](https://news.ycombinator.com/item?id=50704063)

Sam Altman 与 Greg Brockman 联合发布了两条原则。第一，应当对“超级智能相对于人类的聪明程度设定动态演进的上限”，因为远远超出人类理解能力的事物同样可能超出人类的控制。第二，跨越连续的能力阈值时，应当要求证明已具备充分的安全护栏，并建立统一标准，以免态度谨慎的实验室在竞争中处于劣势。

紧接着那句话直接露了底：“我们目前认为，困惑度（perplexity）——即我们对模型智商（IQ）最接近的近似指标——配合其他评估手段，为基于能力阈值建立统一标准提供了最有前景的基础。”困惑度本质上是语言模型的损失函数值。它不是能力的度量指标，随着模型在某些分布上表现变好它会*下降*，对智能体执行能力更是毫无表征作用；拿它作为国际安全监管体系的触发条件，要么是犯了范畴错误，要么等于变相承认手里根本没有可用的真实指标。

把时间线摆出来，意图就一目了然了。两天前 Anthropic 刚刚发表了《We Must Pace the Frontier, Part 2》——那篇帖子目前已有 **543 点** · 1,150 条评论，单日暴涨 327 点，还登上了 CNN 报道。两家实验室在同一周先后抛出治理框架，而且不约而同地要求政府去放慢落后竞争对手的脚步，这分明就是游说姿态。评论区最犀利的发问一针见血：过去一年里到底是谁在疯狂带节奏、拉高速度，不正是这两家此刻大谈“控制节奏”的公司吗？

## Cloudflare 现在成了“neolab” — 285 点

**285 点** · 58 条评论 · [blog.cloudflare.com](https://blog.cloudflare.com/open-clairic/) · [HN 讨论](https://news.ycombinator.com/item?id=50710269)

Clairic 迎来了一次更新并带来了小型衍生版：9B 参数的信息抽取模型 Clairic-flash。两者均已在 Hugging Face 开放权重，并上线 Workers AI 服务。架构改动非常具体——不再使用单次前向传播，而是针对每个字段采用并行槽位自回归生成，并为估算值、预测值、时长、推算日期及算术运算设置了专用输出头——且类型化 API 每次请求仍会返回置信度分数、字符跨度及概率值。内部评测中，该模型在 336 个字段中答对 335 个，预览版为 295/336。

信息抽取是个选得很准的切入点。这个细分赛道边界清晰、结果可验证、对延迟和成本极度敏感，而现有的在位者却是在拿通用大模型按通用模型的价钱去干“从 PDF 里抠个日期”的活。一个专精单一任务且能直接返回字符跨度的 9B 模型，是正经产品，而非演示玩具。

滑稽之处在于品牌重塑的措辞：“Cloudflare 已经成为一家 neolab”，以及“我们很兴奋地以 Workers AI 超级智能团队的身份重新介绍自己”。一家手握 9B 抽取模型的 CDN 厂商并不是什么前沿实验室，嘴上喊出来终究比靠实力挣来要廉价得多。不过话说回来，这两个模型本身倒可能确实不错。

## C++ 必须迎头赶上 — 265 点

**265 点** · 277 条评论 · [vinniefalco.com](https://www.vinniefalco.com/p/c-needs-to-catch-up-and-fast) · [HN 讨论](https://news.ycombinator.com/item?id=50712143)

Vinnie Falco 身为 C++ Alliance 主席，手下雇着 GCC 和 Clang 工程师，写过 Boost.Beast，也是 Boost.JSON 和 Boost.URL 的共同作者——但他把自己的新项目写成了 Rust。原因并非内存安全，而是交付日历：50 天内完成了横跨三大操作系统安装包的 45 个 crate、210,000 行代码和 3,400 个测试，只因他需要的库在 Cargo 里现成就存在，而若放在 C++ 里，光是一个库的 CMake 改造手术就得折腾好几周。

他的核心论点是：C++ 社区一直在死磕内存安全之战，却输掉了生态之战。在 C++ 里打开一个 socket 的体验至今还停留在 1998 年，而 MCP SDK 文档页就是他的铁证：几乎所有其他语言都有官方 SDK，C++ 则只有运气好时才能碰到的社区绑定。这些痛点，哪一条都不是靠借用检查器能解决的。

反驳的声音不言自明，评论区也直接指了出来：50 天写出 210,000 行代码根本不是人类正常开发速度，而是智能体辅助下的速度；这组对比与其说是 C++ 对决 Rust，不如说是一个带着 LLM 的开发者对决一支没有 LLM 的团队。这话说得公允。但底层的论点依然成立——智能体让“现成可用库”成了真正的约束瓶颈，因为智能体很乐意顺手接上六个 Cargo crate，却绝不乐意去移植六个 C++ 库。如今评判一门编程语言的标准，已经变成了智能体能直接从货架上拽下来多少东西。

## AI 现在比我更聪明了 — 262 点

**262 点** · 272 条评论 · [geohot.github.io](https://geohot.github.io/blog/jekyll/update/2026/11/30/ai-is-smarter-than-me.html) · [HN 讨论](https://news.ycombinator.com/item?id=50699176)

George Hotz 表示，Astra 6.2 是他见过的第一个在微观编程层面击败自己的模型：它是唯一在第一周作业中通过全部隐藏测试的模型，而且给出的解法代码长度只有 Kimi、Opus 或 GLM 的三分之一。Gemini Neon 在编写 GPU 内核方面表现超过了他——“我在 tinygrad 里一直设想的强大内核搜索，原来就是一个 LLM。”他还让 Fable 5.2 编排了一整屋子的 Opus 实例来搭建一个服务器，成品质量优于他在任何合理时间预算下亲手写出的结果。

真正有意思的是他的自我修正。在 GPT-5.4 / Opus 4.8 时代，他曾认为这套技术路线的 S 形曲线已经快到顶了，因为训练数据从构造上就只是中等水平。现在他认为强化学习（RL）环境才是当时的瓶颈，而这个瓶颈终将被解决。“压缩即智能。”

他在安全问题上的立场比大多数人更自洽：他害怕递归自我改进和“单例（singleton）”出现，却不太担心网络战，因为互联网已经存在 50 年了，而且没人靠它吃饭。如果他能按下 AI 暂停键，他会这么做，但他认为暂停会把权力集中到少数人手里——与其把赌注押在精神病态者身上，他宁愿和大自然赌一把。这其实和各实验室在政策白皮书里摆出的论点如出一辙，只不过这次出自一个真正亲手发布过他们所担忧之物的人口中。

## ty 1.0 — 261 点

**261 点** · 62 条评论 · [astral.sh](https://astral.sh/blog/ty-1.0) · [HN 讨论](https://news.ycombinator.com/item?id=50717444)

Astral 用 Rust 编写的 Python 类型检查器迎来了 1.0 版本，现已成为 OpenAI 的默认及部署最广泛的类型检查器，据称迁移后中位提速达 24x，峰值内存降低 73%。它在 18 个生态项目中的 16 个上跑得最快，按几何平均数比 Pyrefly 快 1.46x、比 Zuban 快 3.56x，并在 17 个项目中占 14 个最快语言服务器席位。采用率方面：使用类型检查器的仓库中有 11.6% 使用 ty，过去一年新建仓库中这一比例为 22.6%。

对这些数字的平实解读是：既然用 Rust 写，跑得快本就是入场券，而比另一个 Rust 工具快 1.46x，比起比 mypy 快 24x 来说，含金量要收敛得多。真正撑起体验的是增量计算能力——编辑后更新诊断信息的平均耗时决定了编辑器体验的生死，而 ty 在这一项上领先 7.7x。

文章更实质性的主张在于类型系统模型：采用渐进式且基于集合论的类型体系，将其定位为*更好*的类型检查器而非仅仅更快的检查器。在一致性测试套件上，它的成绩是 14 个假阳性和 13 个假阴性——这是全文唯一能说明它在正确性上相对 Pyright 处于什么位置的数字。1.0 公告里写着“推荐用于生产环境”只是厂商自卖自夸，OpenAI 的迁移声明才是真正的证据。

## Behringer 在成立 37 年后关闭德国研发中心 — 261 点

**261 点** · 165 条评论 · [synthanatomy.com](https://synthanatomy.com/2026/11/behringer-shuts-down-its-german-development-center-after-37-years.html) · [HN 讨论](https://news.ycombinator.com/item?id=50705876)

位于杜塞尔多夫附近的 Willich 基地，是 Uli Behringer 于 1989 年创立公司的地方。员工表示那里的所有人均已收到裁员通知，并在最早可行日期生效，其中包括开发了 Wing 调音台的团队。今年早些时候，丹麦的 TC Electronic 与 TC Helicon 研发中心也已关闭并迁往英国，当地员工被解雇。

背后的脉络并不难看穿：生产早于 1990 年迁往中国，公司于 1997 年迁至香港，2018 年在中山建起了 Music Tribe City，如今高成本国家的研发职能也随之步步跟进。留在欧洲的，只剩下一个品牌和部分市场营销部门。

真正值得留意的还有时间点。过去几个月里，Behringer 一直高调宣布开源项目和新品计划，这恰恰是一家公司最想显得自己在大力投入工程研发的时候。报道里的那句话说得很到位：记住产品背后的人是谁，而今天的新闻讲的就是他们。一家以三分之一价格销售他人乐器复刻品的合成器公司，其成本结构一目了然，里面容不下德国工程师。

## Claude 的 5 分钟缓存对比 GPT 的 30 分钟缓存 — 259 点

**259 点** · 112 条评论 · [requesty.ai](https://www.requesty.ai/blog/claude-5-minute-prompt-cache) · [HN 讨论](https://news.ycombinator.com/item?id=50717029)

Requesty 统计了 10 月 24 日至 11 月 22 日这 30 天内横跨 Claude Code、OpenCode、Codex、Pi 和 Kilo 的编程智能体流量。结果发现，Claude 总账单中有 23.1% 花在了重建提示词缓存上——仅仅因为开发者中途离开时缓存过期了。同期 GPT 模型上的这一比例为 9.3%。两家实验室的倍率完全一致——读取 0.05x、写入 1.25x，且每次读取都会刷新计时器——因此全部差距都来自默认的 TTL：Claude 是 5 分钟，GPT 是 30 分钟。

具体算例值得记住。在一个 210,000 token 的 Opus 5.5 会话中，中途停顿 8 分钟，就会把一次 $0.04 的缓存读取变成一次 $1.05 的缓存写入；而在该统计窗口内，Opus 5.5 的停顿中有 81% 都落在这个区间。超过 30 分钟的停顿在两家模型上的开销差不多（两边缓存都失效了），但 5 到 30 分钟之间的停顿占掉了 Claude 账单的 15.2%，而在 GPT 上仅为 0.8%。这就是全部发现——它纯粹是定价策略造成的产物，而非能力差异。

解决途径其实存在——采用 2.0x 写入费率的 1 小时 TTL——但几乎没人启用：OpenCode 对 Claude 的大额写入中有 0% 使用 1 小时档，Claude Code 也只有 2% 到 10%。这意味着实验室设置了一个让客户多花钱的默认值，而客户自己却浑然不觉。如果你在运行智能体，这大概是你能找到的最容易省下 20% 账单的方法。

## 一个无需看到你的问题就能作答的 8B 模型 — 253 点

**253 点** · 95 条评论 · [bel.belfortlabs.com](https://bel.belfortlabs.com/) · [HN 讨论](https://news.ycombinator.com/item?id=50707490)

Bel-0 实现了将 Llama 3.1 8B 完全运行在全同态加密（FHE）之下，生成速度为每秒 1.7 个 token。你的问题在本地设备上加密，模型直接在密文上计算，只有你能解密最终答案。演示页面是一个浏览器聊天客户端——加密过程在网页内完成——内置了按“你绝不会发给云端的内容”分类的示例提示词：投资组合、化验报告、事故详情、工艺配方。

切忌过度包装它的现状。每秒 1.7 个 token 意味着哪怕一个简短回答也要耗费大半分钟；全同态加密把你限制在 2024 年的 8B 模型上；而且页面自己也标明了这是研究预览版，请勿提交真实敏感数据。它的威胁模型也比宣传话术暗示的要窄：它保护提问和回答不被运营商窥探，但并不保护元数据、不保护你的设备，也掩盖不了你发起过查询这一事实。

即便如此，它依然是今天榜上最有意思的基础设施演示。同态推理在消费级硬件上以接近可交互的延迟变得*可行*，这本身就会改写围绕受监管数据的讨论——如果医院能在密文上跑模型，“把数据发给供应商 API”就不再是唯一选项。不过在每秒 1.7 个 token 的速度下，诚实的定位应当是批处理，而不是聊天。

## 微死亡率（Micromorts） — 242 点

**242 点** · 133 条评论 · [hugo0.com](https://hugo0.com/micromorts) · [HN 讨论](https://news.ycombinator.com/item?id=50715275)

1 个 micromort 代表百万分之一的死亡概率。这个页面收录了 177 项日常与特殊活动的数值，用圆点标出最佳估计值，用线段标出 90% 置信区间，并支持在对数-线性坐标轴间切换。它的方法论很扎实：micromorts = 10⁶ × deaths ÷ exposures，分子分母必须取自同一人群与同一时期，每一行都原字引用出处，而 90% 区间则基于致死事件的泊松（Poisson）区间，并在 logit 尺度上叠加模型不确定性因子 *k*，以确保概率永远不会突破确定性边界。

页面采用的基准尺是“在美国度过 30 岁的一天”——根据 2024 年生命表计算为 3.48 micromorts——这使得大多数条目都可以直观理解为“相当于几天的寿命”。对于分母不匹配的数据行，作者保留在数据集中，但排除在横向对比之外。

这类作品常见的通病是制造虚假精确，而这个页面通过坦承未知之处基本避开了陷阱：例如“游客在巴厘岛骑摩托的一天”和“士兵在乌克兰的一天”都被明确标记为低置信度估计，并列明了各自的前提假设。这种知识诚实比绝大多数风险沟通都要体面得多；而它出自一个个人业余项目而非某个机构，本身就很说明机构的问题。

## Netflix 的 GlowNet 将 8-bit SDR 转换为场景参考 HDR — 222 点

**222 点** · 178 条评论 · [netflixtechblog.com](https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da) · [HN 讨论](https://news.ycombinator.com/item?id=50704184)

GlowNet 接收经过压缩、面向显示端（display-referred）的 SDR 媒体，并重建出适用于 ACES 工作流的 16-bit 广色域、场景参考（scene-referred）画面——同时在同一遍处理中清除压缩伪影并超分至 4K。Netflix 表示首个可用版本已于 2024 年底落地，且据其所知，这是首个能够产出制片级场景参考 HDR 的视频模型。

背后的动机合情合理，却常被低估：经过调色的 8-bit 画面没有任何宽容度余量。高光已被裁剪，阴影被压死，调色师刚一拉动参数就会出现色阶断层（banding）。生成式图像与视频模型更是雪上加霜，它们直接吐出表面光鲜、实则毫无底层宽容度的 8-bit sRGB 画面。Netflix 希望让历史资料片和素材库画面能够扛住二次调色。

这里值得斟酌的词是“重建”。拍摄阶段已经被裁剪掉的亮度信息根本无法找回，你只能生成看似合理的细节。这对纪录片插播镜头来说是划算的权衡，但对色彩要求严苛的成片交付则不然；好在文章本身足够坦诚，将其定位为通往色彩管理工作空间的桥梁，而非真正意义上的原片修复。“让底层数据对创作者更有用”这句话才点出了本质——这是一款碰巧长着模型外表的影视数据管线产品。

## Squashfs、AI 补丁与一位疲惫不堪的维护者 — 213 点

**213 点** · 179 条评论 · [lkml.iu.edu](https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html) · [HN 讨论](https://news.ycombinator.com/item?id=50713966)

Phillip Lougher 提交了一组包含 23 个补丁的系列，题为《Squashfs: fix a lot of AI issues and AI style issues》——这是被大量 AI 生成的漏洞报告逼出来的清理工作。向来务实的 Andrew Morton 把这组补丁喂给了 Claude Fable，结果还真让它抓到一个真 bug：第 08/23 号补丁把一处 `pr_debug` 改成了引用 `inode`，而外围函数里只有 `dir`，导致在 `fs/squashfs/namei.c` 启用动态调试时，`squashfs_lookup` 会触发缺页异常。Morton 随即把修复补丁排进了队列。

Lougher 的回信是今天首页上最具人味的内容。他痛快承认了自己搞砸了，随后申辩自 2002 年以来保留填充检查就是刻意为之（“任何 Squashfs 文件系统都不应能通过在元数据表之间插入填充来隐藏信息”），接着说出了每位维护者的心声：“AI 辅助下对一切吹毛求疵的能力令人精疲力竭。AI 会放大问题，因为它缺乏上下文和洞察力。”

两边其实都没错，这也是为什么 179 条评论里大家各说各话、鸡同鸭讲。那组补丁本质上是包装成安全加固的清理工作，而 AI 审查工具也确实抓出了一个真实的回归错误，算是证明了自己的用处。但一个能以零成本无限生成看似合理异议、却无法让人分清真问题与噪音的审查者，本质上就是针对维护者注意力的拒绝服务攻击。解法不是停用工具，而是承认“分诊筛选（triage）”如今成了真正的瓶颈——而承担这份筛选工作的，是一名志愿者。

## 其余上榜新报道

- **Advent of Puzzles**（[362 点](https://adventofpuzzles.io/)，92 条评论）—— 25 道交互式逻辑谜题，每天解锁一道直至圣诞节。第 1 天是连点成线，目前已开放。
- **Goals don't work. Rely on your values**（[341 点](https://adam.ci/train/goals-do-not-work/)，139 条评论）—— 文章认为设定目标隐含着要用新习惯取代旧习惯，而这恰恰是没人真正规划的部分；因此不如从“你希望自己的每一天被什么填满”出发倒推。
- **Redheads and anesthesia**（[309 点](https://health.clevelandclinic.org/why-do-redheads-need-more-anesthesia)，183 条评论）—— 2024 年 Cleveland Clinic 的一篇科普，并非新闻。2004 年《*Anesthesiology*》研究发现携带 MC1R 基因的红发人群最多需要多用 20% 的麻醉剂；但 2012 年一篇论文未发现关联，2020 年一项研究则指出疼痛敏感度与发色来自不同突变。文章很诚实地说明相关研究结论并不一致，目前更多依赖临床经验。效应量小、文献单薄，仅涉及 2% 的人口。
- **iOS on an iPod nano**（[209 点](https://github.com/nfzerox/iOSOniPodNano)，75 条评论）—— 机身仅 31 克，在第 7 代 nano 上可启动 iPhone OS 1 至 iOS 10，支持 GPU 加速、多点触控和音频。推荐刷入 iPhone OS 3；iOS 7–10 挤在 64MB 内存中运行，仅供爱好者折腾。
- **AlexNot**（[201 点](https://ncase.me/alexnot-paper/AlexNot2026.pdf)，28 条评论）—— 出自 Nicky Case 之手的纯符号化 ARC-AGI 求解器，不使用任何学习到的权重。
- **DoorDash cut LLM search costs 98%**（[259 点](https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/)，209 条评论）—— 原文对我尝试的所有抓取方式（包括伪装 Safari UA）一律返回 403，因此我不对未能读到的数字做总结。评论区 209 条回复都在争论它的对比基线是不是稻草人。
- **Michael Caine has died**（[216 点](https://deadline.com/2026/12/michael-caine-dead-2-1237237066/)，109 条评论）—— 享年 93 岁，逝于伦敦，一生参演 160 部电影、两获奥斯卡。评论区里整理的《*Alfie*》和《*Hannah and Her Sisters*》片段集锦是本页最动人的部分。

## 仍在榜上的热门报道

今日 158 篇达标报道中，有 123 篇在昨天的汇总中已经覆盖过。首页几乎纹丝不动：榜首一天仅涨 1 点，Ladybird 涨 4 点，Aaronson 涨 3 点。以下是确实有明显票数变动的条目，以昨日数值为基准。

| 报道标题 | 上期记录 | 12月1日 |
| --- | --- | --- |
| [We Must Pace the Frontier, Part 2](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) | 216 | 543 (+327) |
| [Nvdriver is a clean-room, open-source Rust Linux kernel…](https://github.com/QuixiAI/nvdriver) | 679 | 919 (+240) |
| [A 5090 has more transistors than existed on the planet…](https://piyh.github.io/transistor-history-vs-flagship-devices/) | 207 | 389 (+182) |
| [Uncovering Hidden TCP Throttling in the Linux Kernel](https://www.cdn77.com/blog/debugging-nginx-linux-contribution) | 250 | 400 (+150) |
| [People report Claude sabotages any ML-related projects/…](https://www.reddit.com/r/ClaudeCode/comments/1y73h5x/claude_isnt_just_refusing_ml_work_anymore_people/) | 994 | 1,094 (+100) |
| [I built an LLM where Gemini 4 wrote the initial weights…](https://weights-as-code.pages.dev/) | 428 | 528 (+100) |
| [Roc version 0.1.0, eight years in the making](https://rtfeldman.com/roc-0.1.0) | 390 | 477 (+87) |
| [Georgia Waffle House cuts cooling energy use 40%](https://techxplore.com/news/2026-11-georgia-waffle-house-cooling-energy.html) | 203 | 292 (+89) |
| [Banned from Google?](https://bannedfromgoogle.com/) | 927 | 979 (+52) |
| [Sudoku's Hidden Rule](https://cyrusjavan.com/posts/solving-with-uniqueness/) | 438 | 478 (+40) |
| [Why I can't sell you a €1 email inbox](https://www.jannis.io/why-i-cant-sell-you-a-eur1-email-inbox/) | 950 | 989 (+39) |
| [Ask HN: Apple suspended my dev account 69 days ago…](https://news.ycombinator.com/item?id=50697631) | 670 | 698 (+28) |
| [Claude and I found a dwarf planet candidate](https://www.joshuawolk.com/writing/claude-and-i-found-a-dwarf-planet-candidate) | 512 | 529 (+17) |
| [Anthropic has made a major breakthrough in theoretical…](https://twitter.com/AndrewCurran_/status/2127127873802911864) | 629 | 645 (+16) |
| [If you want failover to work well, use it often](https://bencane.com/posts/2026-11-25-failover-often/) | 527 | 543 (+16) |
| [Ozempic indirectly boosts fertility…](https://health.clevelandclinic.org/ozempic-babies) | 389 | 404 (+15) |
| [Four federal cases trace $974M in Nvidia chips…](https://ailately.com/articles/chip-smuggling-route-to-china) | 320 | 335 (+15) |
| [Farewell](https://github.com/p-e-w/heretic/issues/601) | 1,159 | 1,173 (+14) |
| [Your family should have a shared two-factor auth code](https://shkspr.mobi/blog/2026/11/your-family-should-have-a-shared-two-factor-authentication-code/) | 405 | 419 (+14) |
| [Self-hosted software development factory](https://kudmitry.com/articles/self-hosted-software-development-factory/) | 314 | 327 (+13) |
| [Audible removes download option for purchased audiobooks](https://consumerrights.wiki/w/Audible_removes_download_option_for_purchased_audiobooks) | 1,515 | 1,527 (+12) |
| [Nvidia seeded pirated books, authors allege](https://torrentfreak.com/nvidia-seeded-pirated-books-and-shared-them-with-adobe-authors-allege/) | 362 | 374 (+12) |
| [Post-quantum encryption adoption](https://radar.cloudflare.com/post-quantum) | 417 | 428 (+11) |
| [Google Antigravity ACP consumes 4x quota](https://github.com/google-antigravity/antigravity-cli/issues/1890) | 655 | 664 (+9) |
| [Show HN: I made a tiny live replica of SFO](https://tinysfo.com/) | 615 | 623 (+8) |
| [AI made self-hosting fun again](https://janlukas.blog/posts/ai-self-hosting) | 1,168 | 1,175 (+7) |
| [The Math Behind Counter-Strike Surfing](https://healeycodes.com/the-math-behind-counter-strike-surfing) | 421 | 428 (+7) |
| [Silently degrading the model's capabilities is sabotage](https://twitter.com/TimSweeneyEpic/status/2126682647862862063) | 1,048 | 1,053 (+5) |
| [Unkernel: Real Linux kernel, compiled to WebAssembly](https://unkernel.dev) | 614 | 619 (+5) |
| [Gmail "Send as" ends January 2027](https://emailfa.st/blog/gmail-send-as-ending-cloudflare-email-routing) | 579 | 584 (+5) |
| [Ladybird is now in alpha](https://ladybird.org/posts/alpha/) | 2,480 | 2,484 (+4) |
| [Button Sounds](https://buttons.joshwcomeau.com/) | 909 | 913 (+4) |
| [Holy shit holy shit holy shit…](https://scottaaronson.blog/?p=10379) | 2,052 | 2,055 (+3) |
| [1Password Security Incident](https://1password.com/blog/update-on-nov-2026-security-incident) | 1,721 | 1,724 (+3) |
| [Does Task Framing Change How Claude Code Works?](https://xinyadu.github.io/blog/claude-code-sabotage.html) | 995 | 998 (+3) |

其余条目大多只移动了一两点甚至纹丝不动——Nvidia CEO 复职停留在 2,869 点（+1），矩阵乘法指数 1,076 点（0），Knuth 呼吁暂停研究 623 点（+2），Kmart 磁带 525 点（+4）。首页一整天几乎不挪窝，并不代表今天新闻清淡；它只说明榜单前 30 名已经被所有想看的人看完了，而排序算法也再无处可去。

## 主线脉络

三条线索，比平时咬合得更紧。

**机构装上了自动门，而人被关在门外。** 苹果把顶部广告位卖给了一款早在 16 个月前就被举报过的假冒应用；Anthropic 用一行报错文本关停了年消费 $500K 的客户，且对三封邮件置之不理；Behringer 用直接关停大楼的方式回报了共事 37 年的工程师；一个由研讨会演讲者本人组成的审查小组给该研讨会讨论的成果打了分。每一件事背后的决策者都是流程，而非活生生的人，而且每一件都无处申诉。Anthropic 那条报道的评论区里，大家都在说“你们早就该做故障转移”——这在工程上固然正确，但也变相承认了 2026 年 B2B 软件的默认常态：你的供应商可以在周五直接把你断网，而且电话那头不会有任何人接听。

**恐慌的声量大于结果本身，而实际结果又好于恐慌所渲染的程度。** 折腾了一周的哈希承诺、暴力破解论文标题和“快停用 SSH”推文，最终落定在一份核心定语为*银河级*的声明上——一场耗费超过 2^1000 次量子运算的攻击，而且针对的还是标准并不会随其缩放的参数组。真正值得玩味的不是互联网反应过度，而是这种过度反应是如何被生产出来的：一个承诺方案、一个群聊，再加上一篇标题里写着“HOLY SHIT”的博文，全都抢在了预印本前面。Ben Recht 感到恼火是有道理的，但他轻率否定则是错的，而这两者可以同时成立——因为真正的学术发现（针对结构化格的拟多项式量子攻击）恰恰就是那种只应该改写标准文档里一条脚注、此外什么都不该改变的成果。

**产出物不再是能力的证明。** 一篇论文不能证明你会思考（Lemire）。一份设计文档不能证明你懂工程。50 天写出 210,000 行 Rust 代码不能证明这门语言更优越，它只证明了智能体帮你把现成的 crate 接在了一起。附带定制许可证的开放权重模型并不算开源。而一封挂在 GitHub issue 里的告别信，在一群以精读文本为生的人眼皮底下公开躺了整整两天，才有人看懂它到底是什么。最后这件事尤其值得停下来想一想。今年的工具已经变得极其擅长批量制造“胜任力的表象”，而代价是我们再也分不清表象与实质——甚至当一个人用他所能写出的最清澈的文字告诉我们他即将离开时，亦是如此。
