---
title: "Hacker News 首页精选 — 2026年11月2日"
pubDate: 2026-11-02
description: "77 篇报道突破 200 点，其中仅 22 篇为新上榜内容。新上榜的内容几乎都在对账：发行版的补丁承诺与其自家的追踪器对账，Postgres 的发布日期与涌来的 LLM 检出缺陷对账，以及一份将自身用量按零售价入账的 IPO 招股书。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

在今日对前 220 名的扫描中，共有 77 篇报道超过 200 点。其中 22 篇是新上榜的，其余 55 篇我本周都已经写过了，版面也再次陷入停滞——HackerTube 一夜之间涨了 738 点，其余几乎都只有个位数的波动。

不过这些新内容呈现出鲜明的共同轮廓。几乎每一篇新报道都是一项宣称与现实核验的对账：Ubuntu 的营销话术对上它自家的漏洞追踪器，PostgreSQL 的发布日程对上机器检出缺陷的洪流，Anthropic 的 IPO 招股书对上标价与成本之间的差额，数学界对上一批并非由其撰写的论文倾泻，超市冷链设备群对上互联网，以及前沿模型对上原始浮点权重。

## WTF Ubuntu? — 1,084 点

**1,084 点** · 528 条评论 · [chalmovsky.com](https://chalmovsky.com/posts/wtf-ubuntu) · [HN 讨论](https://news.ycombinator.com/item?id=50337608)

我昨天写过 CVE-2026-98432——内核 IPv4 TCP 握手中的一个释放后重用（use-after-free）漏洞，自 2016 年起就已存在，可远程触发，内核 CNA 对其给出了 CVSS 9.8 分，四个发行版给出的评分为 8.1 分。Debian 已于 10 月 16 日发布了修复补丁。今天的报道是后续进展：截至 11 月 2 日 14:48 UTC，Ubuntu 自家的漏洞追踪器仍将所有受支持的版本（包括 LTS）标记为“Vulnerable”，且未发布任何 Ubuntu Security Notice。作者的论点并非技术层面，而是 Canonical 将“针对严重漏洞的及时补丁”作为订阅产品出售，却未能为这样一个 9.8 分的漏洞按时交付。

这篇文章只是在发牢骚，缺少一篇实用文章应有的内容：具体涉及哪些版本、实际暴露面如何、他采取了什么缓解措施。评论区补全了部分信息。一位评论者指出，修复后的内核已经存在于各个 LTS 的 `-proposed` 仓库中，可以通过 `apt-get -t` 拉取，而且其中一个 LTS（26.04）确实在 10 月 28 日将内核更新推进到了 updates/security。另一位评论者提到，Ubuntu 的事件页面将该漏洞评为“High”而非“Critical”，而其中链接的“why this priority?”说明页面上只写着“See ubuntu cvss score”——一句连句号都没加的占位符文本，至今仍在线上挂着。

有两件事值得分开来看。第一，Ubuntu 的补丁延迟是真实存在的、有据可查的，而且在它赖以收费的那个核心维度上，表现甚至不如与之竞争的志愿者发行版。第二，关于漏洞严重程度的争论尚未定论。EPSS 给出的被利用概率低于 1%，大多数安全公告只将其描述为崩溃或拒绝服务，只有 Anthropic 一家声称拿到了可用的 root 提权漏洞利用程序。这两点可以同时成立。但一家公开做出安全保证的供应商，不应该需要靠首页讨论帖来帮它解释究竟哪个版本已经打上了补丁。

## MIT CSAIL 称 GPT-6 Astra 可直接读取并编辑权重 — 998 点

**998 点** · 309 条评论 · [rikiyat.github.io](https://rikiyat.github.io/blog/weight-space-programming/) · [HN 讨论](https://news.ycombinator.com/item?id=50341174)

Rikiya Takehi、Jayden Teoh、Alex Zhang 和 Omar Khattab 今天发表了《Sparks of Weight-Space Programming》。文中声称：Astra 读取 17,253 个原始权重后，能以 99% 的置信度识别出网络被训练来玩哪种游戏；它只需一次性修改策略网络中 3.5% 的权重，就能把 0% 的成功率变成 100%；而且它仅重写了 0.016% 的参数，就在不涉及任何梯度和训练循环的情况下，将 Qwen3.5-0.8B 在 MATH-500 上的表现从 7.9% 提升到 48.1%，且这一修复无需额外调整即可直接泛化到 IFEval。

我整个上午都在对这篇论文、1,125 轮提示词归档以及评估脚本做取证式拆解，分析文章在[这里](/blog/2026-11-02-sparks-of-weight-space-programming-gpt-6-astra-neural-compiler-creativity-deep-dive/)。简而言之：演示结果是真的，真正的看点在于机制——Astra 定位了第 15 层和第 19 层的 MLP 写入的循环方向，并将其从 64 个输出列中减去，这种外科手术式的操作是任何优化器都不会做的。真正悬而未决的问题不在于编辑是否有效，而在于“读取权重”能否扩展到玩具级网络之外——在更大规模的网络中，叠加态（superposition）早已把每个特征涂抹分散到了成千上万个方向上。

评论区的分裂完全在意料之中。一半评论者感到震撼；另一半则认为这根本不是什么涌现能力——而是 OpenAI 特意在权重数据上进行了训练，以换取递归自我改进的闭环，这种能力最终将被证明只是对所见格式的模式匹配。这两种解读都能与论文自洽，也都没有被论文本身所证伪或证实。

## Postgres 19 延期，而这是 AI 的锅 — 795 点

**795 点** · 472 条评论 · [rhaas.blogspot.com](https://rhaas.blogspot.com/2026/10/postgres-19-is-late-and-its-ais-fault.html) · [HN 讨论](https://news.ycombinator.com/item?id=50312408)

Robert Haas 撰文解释了为何 PostgreSQL 19 将错过往年 9 月中旬至 10 月中旬的常规发布窗口。他列出的数字构成了全部论据。对比连续两年 4 月 8 日（功能冻结）至 9 月 25 日这一时间段：提交到开发中的稳定分支的 commit 数从 724 个增至 1,169 个，而向后移植（back-patch）到至少一个早期版本的 commit 数从 248 个增至 433 个——增幅高达 74%。三个大型特性在 Beta 测试后期被回退：`UPDATE/DELETE ... FOR PORTION OF`、SQL 属性图查询，以及 `ALTER TABLE ... MERGE/SPLIT PARTITION`，全部在 8 月 27 日至 9 月 15 日期间被撤下。

Haas 的解释是，缺陷供给曲线变了，但代码审查容量没有变。LLM 让互联网上的任何人都能廉价地在一个拥有 30 年历史的 C 代码库里翻出存在了 25 年的缺陷；它也让起草修复补丁稍微便宜了些；但对于必须对照 PostgreSQL 标准逐行核验补丁的 committer 来说，LLM 帮不上任何忙。于是修复补丁吞噬了原本用于决定发布内容的审查时间，版本发布也随之推迟。他自己列出的 master 分支数据倒显得有点打架——他在同一窗口期内报告了 2025 年有 1,037 个 commit，2026 年有 1,443 个，随后却说 master 分支的提交量“略有下降”——这显然是你对着公众即兴推演、而不是对照电子表格时才会写出的句子。不过稳定分支的数据本身已经足以支撑他的论点。

评论区最有价值的补充是一个反制视角：如果每一个 bug 都能被迅速且廉价地找到，激励机制就会从“交付发布”转向“审计排查”，项目可能会在无休止的审查中彻底停摆。另一位评论者花了一整个夏天用 AI 辅助在 Postgres 里找 bug，结果挖出了序列化异常、外键完整性漏洞和规划器正确性缺陷——“清单变得太长，以至于我不得不做优先级分流。”我在 10 月 18 日报道过这条消息，当时它还只是一篇 217 点的陪跑文章。如今热度翻了三倍多。对于这条特定新闻来说，这是完全正确的走向。

## Ask HN：出于隐私考虑推荐哪款电视？ — 672 点

**672 点** · 802 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=50328896) · [HN 讨论](https://news.ycombinator.com/item?id=50328896)

一位读者想要一台 60–80 英寸、4K、60Hz 的面板，只用来显示 Apple TV 的画面，除此之外什么功能都不要，并且愿意为此支付溢价。802 条评论给出的答案是：市面上根本没人卖这种产品。55 英寸以上已经没有“非智能电视”了。

因此大家转而采取三种替代方案。第一，给 LG OLED 刷机获取 root 权限，安装自制软件包 Glasshouse 并关闭遥测——但前提是 LG 已经封堵了该 root 漏洞，所以你必须找 43.21.84（发布于 2026-10-10）之前的固件，这个窗口期正在关闭。第二，购买商用数字标牌显示器：Samsung QB55C-N 是一台完全没有 Wi-Fi 的 55 英寸 4K HDR 面板，B&H 售价 $1,050，带有三个 HDMI 输入口。第三，直接拆开电视后盖拔掉无线模块，代价是失去官方保修。

耐人寻味的地方在于，这三种答案全都是厂商本不打算让你这么用的硬件改造路径。提问者愿意支付的溢价在市场上买不到对应的商品；它只能靠动手折腾来换取。这些屏幕上的每一项“智能”功能，都是买家在购买时无法拒绝的数据采集入口，于是市场悄然分裂成了两类人：给自家电视刷 root 的人，以及还不知道自己应该这么做的人。

## OccupySaaS 试图重建那些裁掉他们的 SaaS 平台 — 480 点

**480 点** · 299 条评论 · [occupysaas.com](https://occupysaas.com/) · [HN 讨论](https://news.ycombinator.com/item?id=50331402)

“OccupySaaS”于今年 10 月发起：被裁的工程师利用 AI，采用洁净室（clean-room）方式、以 Apache-2.0 协议构建可直接无缝替代前东家核心产品的 SaaS 平台。其方法论部分比口号显得更有章法。公开的 API 文档、开放标准以及已发布的 SDK 行为被整理为书面规范；规范编写者与代码实现者之间设有防火墙，每个代码库都配有 `CLEAN_ROOM.md`，并为每条测试夹具（fixture）记录来源出处。AI 智能体严格依据规范实现，遵循契约优先（`openapi.yaml`），合并前必须通过测试。兼容性的验证方式则是直接用原厂商自家的公开客户端 SDK 去对接新服务端——如果现有代码不做任何修改跑不通，就不算完成。

目前已发布两个项目：ZeroAuthy，一个兼容 Auth0 API 的 Go 身份认证服务器；以及 Sales Compel，一个基于 Go/Postgres/Vue 的 Salesforce 替代品。两者都处于极早期阶段，功能还很单薄。

质疑的声音几乎不用多想。与 Salesforce 兼容并不只是一个 API 表面接口的问题，而是二十年积累下来的未文档化行为；而洁净室规则又意味着团队恰恰不能去查看那个能告诉他们到底漏掉了什么的参考对象。昨天的首页已经在一个更小的尺度上做过类似实验：HackerBooks 在一天之内克隆了一个两千点的项目，因为代码从来就不是护城河。评论区把更尖锐的论点反复说了两遍——多位评论者指出，如今抗议供应商锁定的正是当年亲手构建这套锁定体系的人，而且大家花钱买的“SaaS”里的“S”，付费对象往往是 Service（服务），而不是 Software（软件）。一场用开源竞品抗议、去挑战一个没人真正喜欢的产品，并非毫无意义。但兼容性实验室本质上是一份担保，而担保是要花钱的——这恰恰是这场运动所没有的。

## 数学已经变了，让我们面对现实吧 — 375 点

**375 点** · 487 条评论 · [terrytao.wordpress.com](https://terrytao.wordpress.com/2026/11/01/mathematics-has-changed-lets-act-like-it/) · [HN 讨论](https://news.ycombinator.com/item?id=50328251)

这是 Frank Calegari 发表在 Terence Tao 博客上的客座文章，写于 OpenAI 在 10 月 6 日发布逾 700 篇研究论文之后。Calegari 的立场是，这些论文往往质量堪忧——文笔糟糕、侵犯署名归属、偶尔还会出错——但这并不是真正的危机。真正的危机在于整个数学界表现得仿佛自己的学科正在被掏空。文中全文引用了 Hugo Duminil-Copin 的感叹：他职业生涯中公开提出过的重要未解问题无一幸免，“不是全部一起，不是一口气全部，也不是以如此漫不经心的方式。”

Calegari 举出的反例是有限单群分类定理：Gorenstein 于 1972 年宣布该研究纲领，分类在 1983 年宣告完成，而准薄（quasithin）情形直到二十多年后才彻底收尾——这个领域最著名的难题消失后，整整一代人对有限群论的兴趣随之冷却，而真正富有营养的问题（比如 Conway 最喜欢的那个：魔群为什么存在？）依然悬而未决。他的结论是，数学家掌控着招聘、出版和人才培养，其掌控力远非掌控万亿美元实验室可比，因此精力更应该花在这些地方。Tao 在括号中加注说明，这篇文章是用 AI 从另一种文件格式转换而来的。

评论区给出了我读过的反对他最有力的论点，而且无关能力问题。关键在于“亲自动手做”本身就是目的——作家想亲自写作，程序员喜欢自己写软件，而数学家之所以选择这门学科，正是因为证明定理的过程本身就是乐趣所在。Calegari 给出的回应是，这个行业此前已经把自己收窄成了狭隘的技术专精，现在可以重新变得宽广起来——这确实是一个真实成立的回答，但并不令人满足。两种立场都默认这个学科能熬过这场转型，但只有其中一种立场默认行业里的人也能熬过去。

## Show HN：Subvocal — 眼镜上的无声语音输入 — 357 点

**357 点** · 223 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=50340088) · [HN 讨论](https://news.ycombinator.com/item?id=50340088)

两名佐治亚理工学院计算机专业学生 Aarush 和 Arnav 今年 2 月在 TreeHacks 上用贴在脸上的 EMG 电极制作了无声语音眼镜。那套方案因显而易见的原因失败了——出汗、信号干扰、贴片位置，而且没人愿意在脸上贴电极——于是他们转向了射频（RF）方案。眼镜发射穿过面部的无线电波，受舌头、嘴唇和软腭的动作调制，基础模型再将这种扰动以正常语速解码为文本。他们表示甚至不需要动嘴唇：闭着嘴也能识别，因为射频信号可以透视内部。

工程层面的故事很有意思：极低噪声的射频前端、经过布局设计以最大程度覆盖发声器官场强的天线，以及在采用仿真驱动的眼镜形态之前经历过的两次失败尝试（先是把天线贴在脸上，后来改用头戴支架）。商业层面的故事则是，项目主页上只字未提“智能眼镜”，多位评论者都指出了这一点。他们必须正面回答的则是隐私质疑：据报道，Google 曾考虑在手机上采用完全相同的传感技术，但最终因它可能推断出用户从未同意广播的状态而作罢。该团队既没有说明推理是在哪里运行的，也没有说明设备能否离线工作。对于一款核心卖点就是“没人能听见你在说什么”的设备而言，这些才是承重墙级别的问题。

## 美国劳动者在产出中的份额跌至有记录以来最低点 — 338 点

**338 点** · 205 条评论 · [fortune.com](https://fortune.com/article/why-did-us-workers-just-take-home-smallest-share-of-capital-since-1947-lowest-ever-recorded/) · [HN 讨论](https://news.ycombinator.com/item?id=50330939)

美国劳工统计局（BLS）的劳动份额——即产出中以工资和薪水形式分配出去的比例——在第二季度降至 52.8%，创下自 1947 年有统计系列以来的最低纪录，低于前一季度的 53.6%，也低于过去十年约 55.6% 的均值。《财富》（Fortune）杂志给出的叙事框架是，这一幕发生的同时，Fortune 500 企业利润创下 2.1 万亿美元的历史新高，GDP 增长 3.4%。周边的就业数据也以一种不容忽视的方式走弱：失业率 4.2%，2025 年新增就业 584,000 个（2024 年为 200 万），9 月仅新增 29,000 个，约为预期值的三分之一。

人们很容易把这一切都归因于 AI，但应当克制这种冲动。劳动份额大约自 2000 年起就已经在持续下滑，贯穿了没有任何大语言模型的时期，而且这一统计口径排除了个体经营者收入（proprietor income），当用工形式被重新归类时，数字就会发生偏移。真正的新变化在于两者的叠加：算力上的资本开支如今已经大到足以在分母中显影，而生产率提升带来的收益落入了利润率，而非薪酬表。一位评论者给出了更干脆的表述——如今每名员工所对应的生产率成本比以往任何时候都高，因此收益归于资本投入，而非劳动改善。

文章引用的预测作为预测本身也值得一读：高盛估计 AI 自动化可能触及 25% 的工作工时，带来 15% 的生产率提升，同时替代 6–7% 的工作岗位，并导致额外失业人数峰值达到 100 万；沃顿商学院预计到 2035 年可带来 1.5% 的 GDP 增长；麦肯锡发现，80% 的员工表示 AI 让他们在特定任务上变得更快，但只有 37% 的企业看到了任何利润影响。最后这组数字，几乎就是用两个数字对整场“AI 生产率”争论做出的最诚实总结。

## Show HN：Wikihack — 维基百科版的 HackerTube — 327 点

**327 点** · 100 条评论 · [wikihack.netlify.app](https://wikihack.netlify.app) · [HN 讨论](https://news.ycombinator.com/item?id=50333339)

四天内的第三个克隆项目：一个套在 Hacker News 评论所链接维基百科词条上的前端页面，按发布者的 karma 排序。这个网站是一个客户端渲染应用，我试过的所有抓取器拿到的都是空壳，因此这里只能根据标题和讨论帖来写。

讨论帖比应用本身更有用。有人指出了 HN 语料库的公开 BigQuery 转储及其 ClickHouse 镜像，两者都实时更新——这类项目的基础设施如今已经免费且现成。还有人提到，他们早在 9 月就为 HN 热门页面做过一个维基百科版本。而吐槽最多的一点是该网站劫持了滚轮事件并隐藏了滚动条——正是这种细节决定了 Show HN 项目最终会不会有人用。

真正的新闻在于这个模式本身。HackerTube 聚合了视频推荐，HackerBooks 做了图书，Wikihack 做了词条——每一个都读取同一份评论语料库，只是换了一种媒介来呈现。当三个人在一个周末里各自独立地从你的公开评论中重建出你的网站时，自始至终，评论本身才是真正的产品。

## 欧洲超市冷柜再次遭遇网络攻击 — 315 点

**315 点** · 367 条评论 · [theguardian.com](https://www.theguardian.com/world/2026/nov/02/supermarket-freezers-across-europe-hit-by-second-suspected-cyber-attack) · [HN 讨论](https://news.ycombinator.com/item?id=50335615)

一个月前，黑客将多达 700 家法国超市的制冷设备升温至 50°C，造成了数千万欧元的损失；昨晚，同样的事情在至少七个国家同时上演：比利时、爱沙尼亚、爱尔兰、芬兰、卢森堡、荷兰和瑞典。温度再次达到 50°C。瑞典的 Coop 有 6 家门店中招；Sjöbo 的一家 ICA 超市发帖称其冰柜被调到了 50°C，斯德哥尔摩的一家门店则表示其冷冻柜在凌晨 2 点的攻击中被毁。Ahold Delhaize 报告称比利时和卢森堡共有数十家门店受影响。Carrefour Belgium 在约 700 家门店中有 15 家中断运营；Intermarché 有 15 家，Colruyt 5 家，Spar 5 家。爱尔兰的 SuperValu 在 223 家门店中有 13 家受波及，全部使用的是同一款特定型号的制冷设备。

比受灾数量更值得关注的是攻击机制。负责运营 Delhaize 制冷系统的 Sabcobel 向一家比利时媒体表示，他们在凌晨 1 点开始调集技术人员，并发现设备的蒸发器被切换到了除霜模式——掌握了控制器访问权限的攻击者，只是在执行控制器本身就具备的功能。爱沙尼亚的制冷供应商称，攻击者侵入了控制该系统的计算机并将温度设为 50°C，团队在几分钟内作出了响应。瑞典网络安全负责人则表示，该国存在“相当多暴露在外的运营技术设备”。

下面这个细节应该足以终结“这是否可以预见”的争论：一位评论者引用荷兰媒体的报道称，Danfoss 在法国袭击发生后的 10 月 13 日就已经建议其荷兰客户将系统从互联网断开，大多数门店也照做了。两周的预警时间过去，第二波攻击依然如期而至。依赖 4G 上行链路的乡村门店似乎在此次事件中占比偏高，这说明暴露在公网的并非什么稀罕的工业控制系统（ICS）设备，而是那些别无选择的安装人员直接粘在工业控制器上的消费级路由器。

## Show HN：OmniDiff — 用 Rust 编写的内容感知差异比对工具 — 306 点

**306 点** · 94 条评论 · [github.com/ivkovic/omnidiff](https://github.com/ivankovic/omnidiff) · [HN 讨论](https://news.ycombinator.com/item?id=50325253)

这是一个按文件类型解析的差异比对工具——已有 1,528 个 commit，基于从 C 编译的 tree-sitter 语法解析器，要求 rustc 1.92 或更高版本，提供 brew 和带签名的 apt 仓库。它给出了相当具体的指标宣称：99.95% 的代码变更都能稳健处理，98.8% 使用特定内容算法进行比对，耗时低于 100ms，并附带一张按文件类型划分的准确率表格：代码获得 98% perfect / 70% near-perfect / 92% accurate，图片为 96/69/91，光标文件为 100/85/100，字体为 95/82/100，归档文件为 88/87/87，消息目录（message catalogs）为 100/83/83。

诚实的披露就写在同一张表里：PDF 在稳健性一项上的得分仅为 57%，README 也说明 PDF 样本中经过人工评判的测试用例不足十个。来自自建语料库的数字反映的是上限，而不是通用实测结果。同样值得注意的一点——标题里写着“opensource”，但仓库里同时包含一份 `LICENSE` 和一份 `LICENSE-COMMERCIAL`，所以在把它塞进 CI 之前，最好先核实哪一份适用于你的使用场景。不过这些并不妨碍它的实用价值；在终端里比对 OpenDocument 文件或已编译的翻译目录一直是个真实存在的缺口，而 difftastic 从未解决过这个问题。

## 骨骼或许会释放延缓衰老的蛋白质 — 303 点

**303 点** · 119 条评论 · [science.org](https://www.science.org/content/article/bones-may-release-proteins-slow-aging-and-extend-life-span) · [HN 讨论](https://news.ycombinator.com/item?id=50331957)

这项研究发表于《Cell Metabolism》，并由《Science》在 10 月 30 日报道：骨骼承受的机械应变——即日常运动中的推、拉和扭转——会触发感知受力的骨细胞（osteocytes）分泌抗衰老因子。南方医科大学骨生物学家 Xiaochun Bai 领导的团队通过轻柔挤压小鼠腿骨，将小鼠的寿命延长了近三个月，论文将其换算为约相当于人类的九年。腿骨接受了载荷刺激的老年小鼠，看起来明显比对照组更年轻。

Xiaochun Bai 的表述是全文最有价值的部分：“骨骼不仅仅是一个被动的支架；它是一个活跃的、对机械刺激作出响应的器官，参与调节全身的衰老节奏。”这把骨质疏松重新定义为一个系统性问题，也为运动提供了一种超越“对你有好处”的具体作用机制。

研究的前提限制非常关键，报道本身也明确列出了这些前提：实验对象是小鼠，研究结果并非“针对人类的新型抗衰老疗法的临床证明”。评论区非常务实地给出了几乎一致的结论：举铁。其他所有研究早就这么说了，而这项研究只是补充了一条分子通路，而不是提供了一种新干预手段。真正有意思的后续问题——骨骼同样会响应的振动刺激能否替代负重加载——在评论区里也仅仅作为一个疑问出现。

## 如果你喜欢一个网站，就把它备份下来 — 265 点

**265 点** · 64 条评论 · [blog.mistys-internet.website](https://blog.mistys-internet.website/post/2026/10/29/if-you-love-a-website-back-it-up/) · [HN 讨论](https://news.ycombinator.com/item?id=50336518)

作者本人从事网页归档工作，却丢掉了一个 2000 年代动漫玩具系列的粉丝网站——该站点自 2005 年起就原封不动地挂在网上，如今域名已经变成了充斥赌博广告的垃圾站。这篇文章既是道歉，也是一份教程：介绍 WARC 文件、写入这些文件的工具、如何完整归档一个网站以保证链接和图片依然可用，以及一个直接把整座已归档网站嵌进博文里并可点击浏览的演示。

让这篇文章值得一读的，是它关于主动权的论点。人们往往把网页归档当成一件“如果你运气好，Internet Archive 会替你做”的事，而不是你花十分钟就能为自己珍视的网站亲手完成的事。这里的失效模式并不在于技术难度，而在于在域名易主之前，没有任何人觉得这是自己的责任。

## Show HN：Outcrop — 增强现实中的地质图 — 254 点

**254 点** · 54 条评论 · [outcrop.rocks](https://outcrop.rocks/) · [HN 讨论](https://news.ycombinator.com/item?id=50290533)

把手机对准峡谷岩壁或公路切坡，地质图就会直接叠加绘制在实景之上，画面中央岩石的名称、年代和成分都会被标注出来。数据来自 Macrostrat 的基岩与断层图以及 USGS 第四纪地层数据；在存在地层柱的地方，你还能看到脚下的地层剖面，包括地层记录中的缺失间断以及其中的化石。古地理视图采用 Christopher Scotese 的 PALEOMAP 重建模型，让你可以观察板块构造如何把一块岩石一路搬运到它今天所在的位置。两大应用商店均免费提供，支持区域数据下载以供离线使用。

这是一款做得很扎实的应用，而且有着明确的前作脉络——同一支团队之前做过 Flyover Country，专门在飞机舷窗视角下提供类似功能。它之所以配得上首页位置，是因为它是一个罕见的例子：把公开科学数据转化为非专业人士在野外无需查表就能直接使用的工具，同时并不假装数据覆盖率处处一致——Macrostrat 地图在某些地区的精细度高于其他地区，应用也如实说明了这一点。

## 电网 60 秒周期性波动的原因查明了 — 251 点

**251 点** · 107 条评论 · [fz-juelich.de](https://www.fz-juelich.de/en/news/archive/press-release/2026/mystery-of-60-second-fluctuations-in-power-grids-solved) · [HN 讨论](https://news.ycombinator.com/item?id=50315217)

德国最大的输电运营商 Tennet 多年来一直观察到电网频率每隔 60 秒就会短暂下跌一次。这并不危险，但规律可测且原因不明。Forschungszentrum Jülich 的 Dirk Witthaut 领导的团队联合科隆大学与 KIT，将其追溯至电网级电池储能系统每分钟检查一次荷电状态的行为——成千上万台设备在同一个时钟节拍下做着同一件事，产生了一个可测量的需求尖峰，除了其他影响外，这还会加速涡轮机的磨损。该研究发表于《Nature Energy》，且事实证明这是一个全球现象，而非仅限于欧洲。

这是一次漂亮的仪器侦测工作，同时也是一个关于电网新增负载行为模式的警示。单块电池检查自身电量微不足道，但一百万台遵循统一计时器的设备就会构成一个在输电调度台上清晰可见的周期性信号。随着需求响应、电动车充电和储能系统越来越多地由偏爱整分钟间隔的软件调度，聚合后的负荷还会不断演化出无人设计过的节律——而电网运营商则会在几年后通过频率曲线重新发现它们。

## Anthropic 内部 AI 用量按零售价计算已超过其薪酬支出 — 229 点

**229 点** · 177 条评论 · [businessinsider.com](https://www.businessinsider.com/anthropic-claude-internal-ai-use-exceeds-employee-pay-tokens-2026-11) · [HN 讨论](https://news.ycombinator.com/item?id=50339494)

摘自 S-1 文件第 187–188 页：Anthropic 内部使用 Claude 的价值若按公开标价计算，在 4 月首次超过了其当月员工薪酬总额（不含股权激励），并在 1 月至 9 月间增长了 250 倍以上。9 月新增软件代码中，超过 90% 由 Claude 编写。报道对最关键的区分写得很谨慎：Anthropic 在 AI 上的现金支出并没有超过工资支出，它只是把自己的内部消耗按照向客户收费的零售价格进行了估值。

在一份面向公开市场投资者的文件里，这种会计口径的选择承载了相当多的叙事功能。内部用量没有带来外部收入，在边际上没有对应等额的现金成本，也没有经过外部价格发现——按公开标价入账，造就了一个让公司看起来像是“自家最大客户”的数字。一位评论者提出了最直接的质疑：任何其他拥有内部服务器的公司都会按成本核算内部用量。另一位评论者则指出了对不上账的算术问题——员工人数同比大致翻了一番，其中绝大多数是工程师，而 Claude 写了 90% 的代码，那么大家都在干什么？答案或许是，按标价估值和员工人数翻倍都是事实，但两者都无法说明真实的生产率。

## Frontier Airlines 疑似遭数据泄露，而钓鱼邮件本身就是证据 — 218 点

**218 点** · 86 条评论 · [reddit.com](https://www.reddit.com/r/frontierairlines/comments/1xl20e8/psa_email_scam/) · [HN 讨论](https://news.ycombinator.com/item?id=50327266)

Reddit 上的一则风险提示帖指出，有冒充 Frontier 的邮件不仅能直呼客户姓名，还附带了真实有效的订票确认号。两边讨论帖的共识是，Frontier 已经发生数据泄露，却将其称为网络钓鱼：该航空公司在自家的防钓鱼说明页中明确表示，绝不会通过邮件向客户索取预订或付款信息。最有力的证据不是邮件文案本身，而是那个确认号。随机生成的订票参考号是无法猜出的，攻击者手里拿着一个有效确认号，就说明他手里握着预订数据库里的一条真实记录。

根据追踪相关集体诉讼的原告律师事务所信息，Frontier 在今年 5 月 12 日至 6 月 3 日期间曾遭遇一次勒索软件入侵。这条时间线才是关键所在。数据泄露的法定通知周期早在这些数据的有效生命周期结束前就已草草收场：真实姓名加上真实的确认号，比任何通用钓鱼工具包生成的诱饵都要有效得多，而且在未来几年里都会持续奏效。评论区里大多数人都在表示，自己早就把 Frontier 归进了垃圾邮件箱——这也算是一种解决办法。

## Anthropic 修订版 S-1 文件：Q3 营收 $17B，采购承诺达 $895B — 216 点

**216 点** · 233 条评论 · [cnbc.com](https://www.cnbc.com/2026/11/02/anthropic-ant-s-1-quarter-financials.html) · [HN 讨论](https://news.ycombinator.com/item?id=50337439)

这份修订版文件补齐了初版省略的第三季度数据。截至 9 月 30 日的前九个月营收为 $33.24B，同比增长约 1,200%。仅第三季度营收就达到约 $17B，同比增长 1,127%——但环比增速为 47%，而第二季度和第一季度的环比增速分别为 144% 和 132%。第三季度净亏损为 $23.29B，前九个月净亏损达 $104B，其中大部分来自可转债及衍生负债的公允价值变动，而非经营性亏损。

真正重要的数字不是营收，而是高达 $895.4B 的采购承诺与租赁协议——文件中称“几乎全部与算力和基础设施相关”——相比之下，前九个月的算力与基础设施实际支出为 $14.4B（该项支出本身已同比增长 329%）。这意味着一家公司正凭借一条在单个季度内刚刚减速三分之二的营收曲线，签下跨越数十年的算力产能合约。

评论区直接把估值账算了出来，结果相当残酷：按照 $2T 的估值计算，想要获得正常的市场回报率，到 2030 年大约需要 $120B 的年利润——按 30% 的净利率计算，即需要 $400B 的年营收。一位评论者对环比数据的总结是两个讨论帖中最锋利的一句话：营业利润率从 8% 跌为负值，而算力成本环比增长 77%，营收环比仅增长 47%。纯粹的增长故事或许还能扛住这种数字；但已经为投入端锁定了 $895B 承诺的增长故事，如果这条曲线再往错误的方向弯两个季度，就扛不住了。

## RAMBO：用无线电信号从内存中窃取机密数据 — 215 点

**215 点** · 102 条评论 · [arxiv.org](https://arxiv.org/abs/2409.02292) · [HN 讨论](https://news.ycombinator.com/item?id=50322022)

Mordechai Guri 发表的这篇论文探讨如何利用内存总线生成无线电信号，使物理隔离（air-gapped）机器上的恶意软件能够将击键记录、文件和密钥传输给附近的软件定义无线电（SDR）设备：仅靠软件即可达到每秒 1,000 比特的速率，无需任何发射硬件，并在天线端解码还原为二进制数据。

注意论文日期：2024 年 9 月提交，被 2023 年 Nordic Conference on Secure IT Systems 会议录用。这是一篇两年前的旧论文，今天被首页重新翻了出来，把它当成最新新闻来读会是个错误，更适合把它当作一次技术演示来看。现实层面的制约因素都在评论区里：这种攻击需要机器上已经运行着恶意软件，并且大概在七米视距范围内架设一台 SDR 设备——到这一步，你大概直接把硬盘拆走都行了。但“物理隔离”这一假设在许多安全架构中都是承重前提，而这类侧信道中的每一种——电源线、风扇噪音、内存射频、热信号——都在不断削弱“隔离是一种固有属性而非运维实践”的论断。

## Radiaverse：众包辐射监测地图 — 205 点

**205 点** · 55 条评论 · [radiaverse.com](https://radiaverse.com/) · [HN 讨论](https://news.ycombinator.com/item?id=50280131)

RadiaCode 探测器的持有者将自己步行、驾车和飞行途中采集的数据上传，网站把这些轨迹整合成一张共享的剂量率地图：目前已有 5,010 万个测量点、20,371 条轨迹、1,141 个已标记区域以及 2,713 名贡献者。任何人都可以浏览；发布数据需要注册账号，且支持匿名发布。用户还可以框选区域、附上照片和背景说明并展开讨论。

它的价值显而易见——一套民间仪器网络，无需等待官方机构出面就能记录辐射热点、泄漏事件或可疑货物的经过。但它的缺口同样显而易见：首页上没有任何地方说明探测器如何校准、提交的轨迹是否经过量程校验，或者当某位贡献者的设备读数偏高 30% 时该如何处理。在一个 0.2 µSv/h 与 2 µSv/h 之差就决定了“本底辐射”还是“重大新闻”的领域里，对 2,713 台未知状态的仪器取未加权平均值，画出来的只是贡献者分布图，而不是真实世界的辐射图。

## Copper：一门旨在替代 C 的小型编程语言 — 203 点

**203 点** · 118 条评论 · [tibleiz.net](https://tibleiz.net/copper/) · [HN 讨论](https://news.ycombinator.com/item?id=50308754)

一页纸就能介绍完的语言：类 Ruby 语法、任意类型的类型继承、泛型、多返回值、乱序定义、无需头文件的简单导入系统、延迟执行语句（deferred statements）、简单迭代器、可选类型（option types）、快速编译，采用 BSD 许可。作者明确陈述的设计约束是极简主义——“这门语言旨在保持足够简单，让像我这样脑力有限的人也能完全理解它”，这比大多数语言官网写出的设计纲领都要高明。

这里没有基准测试，没有与 Zig、Odin 或 C3 的对比，也没有说明它如何处理让 C 变得棘手的那些问题（手动内存管理、指针别名、未定义行为）。它只是某个人顺手公开的自用工具。如果你喜欢 Ruby 的语法，值得看一眼；但目前还构不成一个有说服力的论点。

## 《F/OSS Comics》讲述第一盘 BSD 磁带的故事 — 202 点

**202 点** · 28 条评论 · [fosscomics.com](https://fosscomics.com/posts/13.%20BSD%20Unix%20Part%203%20-%20The%20Beginning%20of%20BSD%20Unix/) · [HN 讨论](https://news.ycombinator.com/item?id=50332163)

这是 BSD 漫画史的第三部分。1977 年，随着 Ken Thompson 回到贝尔实验室，Bill Joy 和 Chuck Haley 将他们的 Pascal 编译器与 `ex`（基于 `em` 构建的行编辑器）打包在一起，作为 Berkeley Software Distribution 发了出去。接下来一年里大约寄出了三十盘磁带。早期的 BSD 并不是一个操作系统，而是一套安装在你已经拥有许可证的 Unix 之上的软件栈。伯克利只收取磁带介质和分发费用，这也是它得以传播的原因：门槛在于邮资，而不在于一纸商业合同。

这部漫画将这样的定价归功于伯克利的言论自由文化与反战运动——这是漫画可以下的因果断言，但脚注里应当核查一下。它真正抓准的是结构层面的事实：BSD 最初只是把别人的工作成果加上一个小补丁重新打包分发，而允许再分发的许可证条款本身，就是全部的创新所在。

## 仍在榜上的热门报道

过去四天我报道过的 55 篇报道目前仍在榜单上。`Last` 列记录的是括号中所列文章发布时的分数；这次涨幅较大的有 HackerBooks（+1,213，即被从 HackerTube 克隆之后翻了三倍）、HackerTube 本身（+738）、Lenovo 的“加密”U 盘（+260），以及关于 JavaScript 框架所带来 AI 成本的文章（+207）。Apollo 关于 AI 在科技行业之外尚未带来可衡量回报的研报今天再次被提交上榜，目前停在 241 点；其首次上榜是在 10 月 25 日，最高冲到 599 点。

| 报道标题 | 上期记录 | 11月2日 |
| --- | --- | --- |
| [Patrick Stewart has died](https://www.nytimes.com/2026/10/29/arts/television/patrick-stewart-dead.html) | 3,303 (11-01) | 3,309 (+6) |
| [HackerTube](https://karpathy.bearblog.dev/hacker-tube/) | 2,059 (11-01) | 2,797 (+738) |
| [HackerBooks](https://hackerbooks.org) | 580 (11-01) | 1,793 (+1213) |
| [$5.6B Binance hacker address](https://arkm.com/explorer/entity/21a94755-f604-45e5-9501-6542e23005e8) | 1,757 (11-01) | 1,760 (+3) |
| [Mistral Large 4 weights](https://mistral.ai/news/mistral-large-4-oss/) | 1,716 (11-01) | 1,722 (+6) |
| [Fingerprinting script / bioweapons](https://nullpt.rs/fingerprinting-bioweapons) | 1,593 (11-01) | 1,600 (+7) |
| [Gemini 4 Carbon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/) | 1,016 (11-01) | 1,018 (+2) |
| [Claude Code extension backdoor](https://phorion.io/blog/offical-claude-code-vsx-compromise/) | 988 (11-01) | 1,007 (+19) |
| [Serbia's parliament of scientists](https://www.science.org/content/article/serbia-just-elected-world-s-brainiest-parliament) | 892 (11-01) | 916 (+24) |
| [The farmer's attic seeds](https://www.smithsonianmag.com/science-nature/italian-farmer-found-unknown-seeds-attic-with-nothing-lose-planted-them-result-biblical-180989644/) | 718 (11-01) | 856 (+138) |
| [Stack Overflow under 1,000 questions/month](https://data.stackexchange.com/stackoverflow/query/1926661#graph?t=1) | 847 (11-01) | 852 (+5) |
| [CVE-2026-98432 write-up](https://atlasum.net/blog/cve-2026-98432-linux-ipv4-tcp-uaf) | 656 (11-01) | 737 (+81) |
| [Norwegian scenic-route restrooms](https://www.visitnorway.com/plan-your-trip/travel-tips-a-z/norwegian-scenic-routes/worlds-best-toilets/) | 656 (11-01) | 710 (+54) |
| [Qwenputer: a RISC-V CPU inside Qwen3.5](https://divagr.com/blog/qwenputer) | 702 (11-01) | 702 (+0) |
| [AI is deskilling SREs](https://newsletter.signoz.io/p/ai-isnt-replacing-sres-its-deskilling) | 662 (11-01) | 677 (+15) |
| [$6.3B Binance hack, 20 minutes](https://www.wired.com/story/the-dollar63-billion-binance-hack-was-pulled-off-in-just-20-minutes/) | 587 (11-01) | 594 (+7) |
| [Lenovo's 'encrypted' USB](https://www.reddit.com/r/technology/comments/1xl2pr3/lenovos_encrypted_fingerprint_usb_drive_is_just/) | 294 (11-01) | 554 (+260) |
| [Anthropic bans suspected trainers](https://twitter.com/jiahaoshao1/status/2116475922190922088) | 441 (11-01) | 488 (+47) |
| [Northflank Breached](https://status.northflank.com) | 477 (11-01) | 483 (+6) |
| [41,000 DHS records leaked](https://www.wired.com/story/massive-leak-exposes-41000-homeland-security-workers-including-undercover-ice-agents/) | 464 (11-01) | 467 (+3) |
| [Police chief unplugs Flock cameras](https://www.thedrive.com/news/my-city-canceled-flocks-contract-flock-ignored-it-so-the-police-chief-unplugged-the-cameras) | 381 (11-01) | 464 (+83) |
| [The AI cost of JS frameworks](https://nolanlawson.com/2026/10/28/the-ai-cost-of-javascript-frameworks/) | 255 (11-01) | 462 (+207) |
| [Picard, and power](https://www.vox.com/politics/508526/patrick-stewart-jean-luc-picard-star-trek-liberalism) | 260 (11-01) | 455 (+195) |
| [Memdoor: five 27B models](https://github.com/guregodevo/memdoor/tree/main/examples/workflows/team-solve) | 400 (11-01) | 452 (+52) |
| [Agent swarms in Minecraft](https://labs.ycombinator.com/projects/games/index.html) | 416 (11-01) | 420 (+4) |
| [Patrick Stewart, 1940-2026](https://www.bostonglobe.com/2026/10/29/metro/patrick-stewart-picard-star-trek-the-next-generation/) | 365 (10-31) | 393 (+28) |
| [Florilegium: flowers in LaTeX](https://github.com/kevinraymond/florilegium) | 366 (10-31) | 382 (+16) |
| [A PowerMac made of a Wii](https://virtuallyfun.com/2026/10/29/my-favourite-powermac-is-a-nintendo-wii/) | 367 (10-31) | 381 (+14) |
| [Taking over ChatGPT accounts](https://www.parameter.ai/labs/we-found-a-gap-at-openai) | 357 (11-01) | 361 (+4) |
| [Digital minimalism](https://vitalik.eth.limo/general/2026/10/31/digital_minimalism.html) | 340 (11-01) | 358 (+18) |
| [Scribd breached](https://news.ycombinator.com/item?id=50312756) | 328 (10-31) | 357 (+29) |
| [Jepsen: ParticleDB](https://jepsen.io/analyses/particledb-1.1.4) | 327 (11-01) | 355 (+28) |
| [Azure cross-tenant compromise](https://www.binarysecurity.no/posts/2026/10/one-root-case) | 330 (10-31) | 339 (+9) |
| [Zero-click Android DoS](https://smsofdeath.com/) | 330 (10-31) | 338 (+8) |
| [Prompt injection, sanctioned](https://jetstream.security/insights/brazilian-court-sanctions-prompt-injection-filing/) | 285 (11-01) | 337 (+52) |
| [Molly, the Signal fork](https://piefed.world/post/1503394) | 330 (11-01) | 336 (+6) |
| [Cisco's unlimited tokens](https://fortune.com/2026/10/30/cisco-president-jeetu-patel-gen-z-27-year-old-unlimited-ai-tokens-rewrite-legacy-code-entry-level-jobs/) | 297 (10-31) | 314 (+17) |
| [Turnstile solver](https://github.com/chris124567/cfsolve) | 296 (10-31) | 314 (+18) |
| [A Nintendo in 1GB of weights](https://github.com/dbreunig/nesformer) | 280 (10-31) | 294 (+14) |
| [The Sleep framework](https://research.google/blog/the-sleep-framework-a-new-way-for-llms-to-retain-knowledge-in-continual-learning/) | 247 (10-31) | 273 (+26) |
| [It's the memory latency](https://pivotlake.io/blog/its-the-memory-latency-stupid/) | 246 (11-01) | 267 (+21) |
| [Dayjob: Tax](https://surgehq.ai/blog/dayjob-tax) | 249 (10-29) | 266 (+17) |
| [LLM-ranked victims](https://blog.talosintelligence.com/appraisal-by-ai-model-driven-victim-prioritization-in-the-volta-infostealer/) | 253 (11-01) | 260 (+7) |
| [Billiards in the hyperbolic plane](https://www.youtube.com/watch?v=kL9BTbIGxLg) | 250 (10-31) | 256 (+6) |
| [Casio watches of the 1980s](https://www.casio.com/us/watches/50th/Heritage/1980s/) | 243 (11-01) | 254 (+11) |
| [Twenty years, 766 million files](https://blog.zamzar.com/2026/10/30/20-years-766-million-files-two-chameleons/) | 220 (11-01) | 253 (+33) |
| [Astroterm](https://github.com/da-luce/astroterm) | 237 (10-31) | 250 (+13) |
| [TNG episode guessing game](https://tng.episodle.com/) | 228 (10-31) | 244 (+16) |
| [ChatGPT and Codex limits merge](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-usage-limits) | 210 (11-01) | 232 (+22) |
| [We won't "just hang out"](https://borretti.me/article/we-wont-just-hang-out) | 216 (10-31) | 224 (+8) |
| [Electrification and energy use](https://fullycharged.show/podcasts/podcast-361-why-electrification-could-cut-global-energy-use-in-half/) | 200 (11-01) | 223 (+23) |
| [Leo de Moura on Lean and verification](https://thedataexchange.media/leo-de-moura-lean-aws/) | 209 (11-01) | 217 (+8) |
| [Stone Age emerging from melting ice](https://www.sciencenorway.no/archaeology-climate-culture/the-oldest-ice-is-disappearing-the-stone-age-is-emerging-from-the-melting-ice/2713921) | 212 (11-01) | 215 (+3) |
| [Switch lowering in GCC](https://xoranth.net/gcc-switch/) | 210 (11-01) | 212 (+2) |
| [Prospero: a coding harness in C++](https://nullprogram.com/blog/2026/10/31/) | 201 (11-01) | 206 (+5) |

## 主线脉络

三条线索，实则是同一条线索。

**核验变得廉价，而一切建立在“核验成本高昂”假设上的定价体系如今都被摊在了台面上。** PostgreSQL 19 延期，是因为发现 bug 成了零成本，而审查修复补丁并没有；Ubuntu 登上首页，是因为漏洞追踪器里的一列状态直接打脸了销售页面；Astra 论文之所以存在，是因为模型如今可以审计过去在构造上完全不透明的权重；RAMBO 提醒人们，物理隔离从来都只是一种假设，而非铜墙铁壁；Anthropic 高达 $895B 的采购承诺，则是一场押注自身需求曲线多年内不会被拿来兑现核验的豪赌。贯穿所有这些事件的共同规律是：如今真正产生意外的地方在验证层，而不再是能力层。

**公开评论语料库本身就是一件产品，只是它的所有者自己没有察觉。** HackerTube、HackerBooks 和 Wikihack 是同一个程序对准了三种媒介类型，而第三个只花了一个周末就做完了。无论 HN 评论区过去值多少钱，它现在已经成了一个自带三个前端界面和免费 BigQuery 镜像的可查询数据集。OccupySaaS 则是同一思路的工业化版本——依据公开文档重建，用原厂商自家的 SDK 验证兼容性——而它的软肋恰恰就是 HackerBooks 已经证明过的那一点：代码从来不是护城河，服务和兼容性表面才是。

**账单正以一种无人同意支付的计价单位寄到门口。** 劳动份额创下历史新低，而算力资本开支成为稀缺投入；九个月营收 $33B，对应 $895B 的合约产能承诺；单个季度里，随着算力成本暴涨 77%，营业利润率转为负值；超市冷柜被调到 50°C，只因安装人员把制冷控制器接上了 4G 路由器，却没有任何人负责这道接缝的安全。这些故事严格来说都不只是关于 AI 的故事——它们讲的是，当别人认定某项基础设施不可或缺时，究竟由谁来买单。
