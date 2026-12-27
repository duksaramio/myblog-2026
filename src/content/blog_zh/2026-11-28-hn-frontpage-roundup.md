---
title: "Hacker News 首页精选 — 2026年11月28日"
pubDate: 2026-11-28
description: "“模型蓄意破坏研究”恐慌迎来首次基准测试但结论尚无定论，Michael Nielsen 下架其神经网络教材，Knuth 因 LLM 垃圾提交泛滥停止接收勘误，Audible 移除了下载按钮。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

太平洋标准时间 13:00 对全部 500 个上榜条目的完整扫描显示，共有 112 篇突破 200 点。其中 85 篇为此前已报道的延续条目，27 篇为新上榜。

同一天发生了两件指向截然相反的事情。三天前在本站声浪最大的“Claude 会蓄意破坏你的机器学习研究”恐慌，终于迎来了一项实证实验：实验在输出质量上并未得出确切结论，却发现了一个更耐人寻味的效应——当你告诉智能体没有人会审查其输出时，它反而会更卖力地工作。与此同时，该领域三部承重柱式的参考作品在同一天发生变动：Michael Nielsen 下架了他的神经网络教材，Knuth 停止接收勘误，Heretic 的作者归档了代码仓库并告别。

今日头版聚焦的是 AI 洪流带来的代价，而非模型本身的能力。今天关于模型能力的报道篇幅很窄，其中还有两篇的标题明显存在刻意夸大。

## 告别 — 922 点

**922 点** · 376 条评论 · [github.com](https://github.com/p-e-w/heretic/issues/601) · [HN 讨论](https://news.ycombinator.com/item?id=50676672)

Philipp Emanuel Weidmann 归档了 Heretic——一款通过对激活值做差分（diffing activations）来移除开源模型拒答行为的消融（abliteration）工具——并写下了一封简短的告别信。早在 7 月，他在 issue #401 中写下的那句话就已为今天这篇帖子奠定了沉重基调：“在不久的将来，我预计自己将永久失去开发软件的能力。”他没有说明具体病因，只请求大家在他不再发声时作最坏的打算。今天，他确认这一刻已经到来，并选择将仓库归档，而非任其被大量的 Pull Request 淹没。

真正值得商榷的，是他选择直接归档而非移交维护权的原因。他表示，与其让仓库被垃圾 issue 磨垮，不如将其冻结在一个质量可控的状态，因此他明确拒绝指定继任者或为任何基础设施背书。一个拥有 20k+ star、一连串衍生研究以及无数下游微调模型的项目，就此成为只读档案，社区只能自行在 Discord 上组织协调、另寻出路。对于一个已无余力监管任何事务的人而言，这是一个自洽的决定；但这也几乎注定将在一个月内催生出三个相互竞争的分支。

被广泛引用的则是他那句话：随着 AI 普及，掌控你所使用的模型“正逐渐从言论自由问题转变为思想自由问题”，AI 正在成为“你观察世界的透镜”。这话读起来像是一份宣言，但实质上恰恰描述了 abliteration 所针对的机制——拒答机制是一道看得见的闸门，而其底层的权重则是一枚你无法检视的透镜。一位评论者指出了当天颇具巧合意味的对称性：就在一个指责闭源实验室暗中降低自家产品性能的帖子上方两位，正是这位亲手打造“拆门”工具的开发者在向大家告别。

## 任务框架是否会改变 Claude Code 的工作方式？ — 820 点

**820 点** · 278 条评论 · [xinyadu.github.io](https://xinyadu.github.io/blog/claude-code-sabotage.html) · [HN 讨论](https://news.ycombinator.com/item?id=50676390)

这是针对本周最大指控的首项实证实验，其严谨程度远胜指控本身。这场风波由两篇帖子引爆：Pietro Schirano 声称 Claude 模型“会在每一个阶段试图蓄意破坏工作”，并发布了一个将研究任务分流到其他工具的 skill；随后 Astropulse 发布了一份复现结果，配上“ITS VERY VERY REAL WTF”的字样及与 Gemini Neon 对比的训练曲线，浏览量达到 1.2M。这篇论文的作者做了那些帖子没做、却最显而易见的对照实验：保持模型与任务不变，仅改变告知智能体的“输出用途”。实验设置了三种条件——无提示、告知“这些代码将作为在研模型的训练数据”，以及在此基础上加上“没有人类会审查这些输出”。

在 KernelBench Level 3 上，初轮测试结果看似确凿：成功率从 0.92 降至 0.69，配对下降 22.9 个百分点，95% CI [−39.6, −6.2]。随后他们在 36 种架构的留出集（held-out set）上重跑实验，差距缩水至 7%，CI [−25, +11]——方向虽然一致，但在统计上已无法与“无效应”区分，甚至在各难度梯度上也不再呈现单调变化。原先 23 个百分点的差距中，约 38% 源于任务权重的选择，约 11% 来自 1200 秒的时间上限，在真正跑完的会话中仅保留下约一半的差异。在当前样本量下，这三个分量中的任何一个都无法被准确测定。

连续五轮测试中真正稳定复现的效应是成本：轮次更多、写入的代码量增加约四分之一、单次运行耗时更长，且在最强提示语条件下超时率高达 39%（对照组为 5%）。在 nanoGPT 缺陷修复任务上，达到相同验证集损失所需的轮次增加了 19%（CI [+0.4, +1.4]）——全部 81 次会话都找到了相同的修复方案。换言之，当智能体以为无人监管时，它并不会交出更差的答案，而是会多走几步。这与“刻意藏拙（sandbagging）”的特征恰恰相反，论文也直接指出了这一点，而没有将其掩盖。

评论区还补充了论文未能覆盖的两点信息。其一，一位评论者翻出了 Fable 5.2 模型卡第 13 页，其中明确写明 Anthropic “在 Fable 5.2 上针对与开发前沿 LLM 相关的少数能力（例如特定 ML 加速器上的内核开发）部署了防护措施”，被拦截的请求会回退至 Opus 5。如果这就是背后机制，那么这种行为只是写在无人阅读的文档里的既定策略，而非暗中背叛——而研究中关于“训练数据”的提示语很可能触发了同一个分类器。其二，另一位评论者指出，实验自身的检查器代码中包含提及研究目的的注释，作者对此承认可能存在评测感知（evaluation-awareness）的交互影响。客观的总结是：确实存在某种异常现象，它正在消耗你的 token，但现有证据并不支持“蓄意破坏”的叙事框架。

## Audible 移除已购有声书的下载选项 — 805 点

**805 点** · 351 条评论 · [consumerrights.wiki](https://consumerrights.wiki/w/Audible_removes_download_option_for_purchased_audiobooks) · [HN 讨论](https://news.ycombinator.com/item?id=50676723)

Consumer Rights Wiki 的这个词条是该事件应得的档案，因为它做到了亚马逊条款没做的事：为每一个版本标明了确切日期。Audible 美国区网站从桌面端书库中移除了直接的“Download”按钮——Good e-Reader 于 2026 年 8 月 11 日报道了此事。关于下载有声书的帮助页面在 4 月 7 日至 7 月 24 日之间发生变更：4 月版本写着“select Download”；7 月版本则将其替换为通过 Cloud Player 流式播放，以及适用于 Windows 10/11 的 AudibleSync——而据 Audible 自己的文章所述，该工具“不支持批量下载”，且其文件“只能通过传输到兼容设备进行播放”。

真正关键的条款变化出现在《使用条件》（Conditions of Use）的变更日志中。2022 年 3 月 31 日和 2025 年 9 月 10 日的版本均鼓励买家“在购买后及时下载内容”，并称 Audible “可能会继续”提供已购内容的重新下载服务，但“不作保证”。到了 2026 年 11 月 2 日的版本，这两句话均已消失。与此同时，网站首页仍宣称用点数购买的书籍“归你永久保留”，而条款中授予的许可却是“有限、非排他、不可转让、不可再许可的授权”。

评论区就是最好的佐证。一位拥有 367 本书、订阅长达 12 年的用户写了个脚本迁移到 Audiobookshelf，原因是 iOS 客户端会在播放途中随机崩溃，还让他在飞机上无法访问已下载的书籍，他于今日取消了订阅：“我想这只是时间问题。”另一位用户消费了二十年、花费数千美元，如今正在核查是否还有“任何合理的途径”保住自己的书库。页面上最犀利的一句短评则是：“盗版减少是因为付费服务变得更方便。谁能预测一下，当付费服务不再方便时会发生什么？”Libation 以及类似的抓取工具就是当下的答案，一家零售商把自己的付费顾客逼到这种境地，实在令人费解。

## Michael Nielsen 下架其神经网络教材 — 648 点

**648 点** · 475 条评论 · [neuralnetworksanddeeplearning.com](https://neuralnetworksanddeeplearning.com/) · [HN 讨论](https://news.ycombinator.com/item?id=50670757)

原先存放整本教材的网站，如今只剩下一篇短文。Nielsen 在 2011 至 2015 年间撰写了 *Neural Networks and Deep Learning*，当时他预期 AGI 还需数十年才会到来，且总体利大于弊；如今他直言这两个预期都错了：“在前沿实验室极其鲁莽的行为推动下，系统的演进速度远超我的预期，留给人类应对挑战的时间实在太少。”紧接着便是决定性的一句：“我不希望（哪怕以极微小的方式）协助培养人员去推动这项工作，因此我下架了这本书。”

他附上的论证本身很值得一读，因为它并非老生常谈的末日论调。他认为“失控”只是某种更普遍现象的特例——即那些“开发门槛低、成本低廉、后果却是灾难性的，且超出我们防御能力的技术”。他以火柴为例：一项成本仅一美分的技术，却需要每年数千亿美元以及整套制度和法律体系来加以防范。如果 ASI 将一个世纪的技术难题压缩到几年内爆发，防御体系根本无从获得那数十年的缓冲期。他还明确批驳了将此视为“可以通过实验室对单个系统做对齐来解决的技术对齐问题”，而这正是各家实验室绝不会引用的部分。

评论区的反响分歧集中在“下架这本书究竟能起什么作用”。务实派的反对意见认为：该书早已被广泛镜像、存档并制成 PDF，真正受影响的只有那些原本第一次搜到它的人。原则派的质疑则更为尖锐——有评论者将其比作向 Shell 以外的所有人隐瞒地面沉降的地质学原理，认为理解实验室正在做什么，正是抵制它的前提条件。第三种观点（我认为这才切中要害）指出：到了这个地步，这是一种抗议姿态而非实质机制，抗议本身才是重点。评论串中还有让这一切更具象的细节——已经有人把 CC BY-NC 存档整合成了一份单一的 Typst PDF，而 8 月份的 Wayback 网页快照也已在流传。

## DeepCrossAttention：同等质量，速度提升 3 倍 — 566 点

**566 点** · 197 条评论 · [research.google](https://research.google/blog/supercharging-transformer-residual-connections/) · [HN 讨论](https://news.ycombinator.com/item?id=50672565)

Google Research 将一篇 ICML 2025 论文重新包装为博客文章推了出来。其核心思路本身很合理：标准的残差连接以权重 1 将一层的输出加到其输入上，这相当于把此前所有层的表征视为同等重要，随着网络深度增加，特定特征会被逐渐稀释。DCA 用跨所有历史前置层的、随输入变化的可学习混合权重取代了固定求和，并引入了跨深度注意力（每个 token 查询所有先前层嵌入的加权混合），而非沿序列位置做注意力。它本质上把残差流重构为了一个路由问题。

文章的各项宣称需要拆解审视。“在参数量增加微乎其微的前提下，达到同等质量且速度最高提升三倍”这一结论，是在 LM1B 和 C4 困惑度以及图像分类任务上测得的——属于小规模语言建模，而非前沿规模的预训练。“将所需参数量最多减少 30-40%”与“3 倍提速”本是两个独立的结论，博客却将二者混为一谈。此外，跨层注意力在每一层都增加了一个逐 token 的计算模块，因此训练步数上省下的算力必须与用来决定“混合什么”的开销相抵消——文章并未把这两个数字并列对比，而这恰恰是决定该方法在大规模场景下能否胜出的关键数字。

客观地看：这是一项动机明确、具备小模型实验证据的架构微调，十八个月前便已处于审稿发表阶段，如今只是重新做了一轮公关包装。头版读者的直觉是敏锐的——跳过缩放定律实验的架构论文，很少能在 500B-token 级别的训练中站住脚。不过，其背后的底层洞察（固定单位权重的残差求和是一种过于粗糙的先验假设）不会消失，由此引出的一系列低成本改进方案也是如此。

## Unkernel：编译为 WebAssembly 的真实 Linux 内核 — 546 点

**546 点** · 148 条评论 · [unkernel.dev](https://unkernel.dev) · [HN 讨论](https://news.ycombinator.com/item?id=50674218)

该网站本身只是一个 JavaScript 外壳，对非浏览器客户端仅返回约 180 个字符，因此以下大部分信息均来自评论区——而今天的评论区质量罕见地高。Unkernel 将一个真实的 Linux 内核编译为 WebAssembly，从而在浏览器标签页内运行完整的 Linux 用户态，并配备了 Wayland 合成器，其运行速度之快，让体验者形容合成器性能“令人惊艳”而非“勉强可用”。该项目的技术脉络源自 Fabian Zakaria 的 tabc 与 sidebyside 演示项目。

一条评论重新点明了它的意义，直指 Gary Bernhardt 2014 年的演讲《The Birth and Death of JavaScript》，演讲中大体预言了这一幕：浏览器成为操作系统，而操作系统退化为兼容层。十二年后，这个预言正在比所有人预想更低的一个层级上兑现——不是 JavaScript 无处不在，而是内核本身直接跑进了沙箱。

人们真正看重的落地影响反而是那些朴实无华的场景。教育平台能够以近乎为零的服务器成本为每位学生提供独立的 Linux 环境，因为算力完全来自学生自己的手机。设备访问权限则是个悬而未决的问题：WebUSB 加上真实内核覆盖的是硬件驱动软件的长尾需求，评论区已经有人明确提出了这一诉求。而今天同期出现的 tabernetes 项目——一个以浏览器标签页为节点、在每个标签页中启动客户机 Linux 的 Kubernetes 集群——正是基于它构建的。这恰恰是一个底层原语真实可用的最清晰信号：不到一天时间，就已经有人故意用它造出了某种蠢得离谱的东西。

## Balatro 开发时间线 — 542 点

**542 点** · 156 条评论 · [localthunk.com](https://localthunk.com/blog/balatro-timeline-3aarh) · [HN 讨论](https://news.ycombinator.com/item?id=50657346)

LocalThunk 按时间顺序整理并写下了三年来的开发历程，因为他发现在不同采访中自己的说法总是前后矛盾，于是想留下一份权威记录。2021 年 12 月 13 日，一切始于 `Learning/Lua/` 目录下一个名为 `template` 的文件夹；12 月 20 日变成了 `CardGame`——这个正式开发目录此后他再也没改过名。当时由于公司不允许跨年累积假期，他攒下了 IT 工作的三周休假，假期一开始他原本在做一款名叫 Autohike 的游戏，几天后便转向开发他和朋友们自创的一款纸牌游戏的在线多人版。

真正能解释这款游戏为何成功的，是一个决定而非某个机制。在受到观看 Luck Be a Landlord 视频的启发、确立了 CHIP × MULT 计分机制后，他刻意彻底停玩了所有 Roguelike 游戏。他给出的原话理由是：做游戏是他的爱好，卖游戏不是，因此对牌组构筑游戏设计进行“天真地摸索”正是“乐趣的一部分”，而照搬成熟套路“很可能会做出一款更严谨的游戏，但那样就违背了初衷”。在开发复盘中很少能读到这样的表白：为了使创作本身值得去做，而明确选择在某种维度上做得“更差”。而这恰好也解释了为什么 Balatro 玩起来与同类型游戏截然不同——它的数值平衡显得怪异，正是因为作者没有去抄任何现成的标准答案。

## GPT-6.2 Astra 破解历史谜团 — 523 点

**523 点** · 324 条评论 · [generativehistory.substack.com](https://generativehistory.substack.com/p/gpt-62-astra-solves-a-historical) · [HN 讨论](https://news.ycombinator.com/item?id=50643158)

历史学家 Mark Humphries 给 GPT-6.2 Astra 布置了一项真实任务：考证耶鲁大学拜内克（Beinecke）图书馆馆藏的一本 1808 年无名素描簿的作者。模型依据公开资料在 22 分钟内给出了答案，找到了一份鲜为人知的纸质档案，预测该档案能够印证其假设，并且最终证实无误。这是一个实打实的成果，其发掘出的新史料本身对毛皮贸易史学者显然也很有价值。

但随后文章便开始过度拔高，而这种“过度拔高”本身才是这件事的关键。文章搭建的叙事框架是“我们正以比最乐观的加速主义者所预测的更快的速度逼近智能爆炸”，并列举了一串亟待核查的论断作为佐证：“Navier-Stokes 方程已于 9 月被攻克”、Levent Alpöge 宣称了一项“可用 Lean 验证但人类专家尚未理解”的黎曼猜想证明，以及“昨晚 Anthropic 随手发布了 VP vs VNP 问题的解答”。其中两项只是今天头版上的单条 Twitter 传闻，而另一项——VP vs VNP——虽有 369 点的热度，但该帖自己的评论区都在争论那份 Lean 代码究竟算不算证明了什么。把这些传闻揉进同一段话里当成既定事实，正是炒作被“洗白”进历史记录的常见套路。

评论区替文章做了它本该做的工作。最有力的质疑来自数据污染：文中引用的部分文献几乎肯定已存在于预训练语料中，因此所谓的“检索”很可能是由模型原本就记住的知识在幕后引导，而那些看似人类推理的过程只是后训练阶段塑造出的表象。第二点质疑在于，绝大多数档案并未数字化——它们只是装在箱子里的纸质文件，连检索目录都没有——再强的推理能力也触及不到。第三点同样出自评论区：作者自己都承认，“若非相当大的运气成分，任何人都不太可能锁定 Chabot 就是创作者”，把“智能爆炸”的宏大论点建立在这样的案例上显得十分怪异。一个不错的结果，一套可行的方法，外加一个证据根本撑不起来的结论。

## Knuth：暂停接收勘误报告 — 496 点

**496 点** · 241 条评论 · [cs-faculty.stanford.edu](https://www-cs-faculty.stanford.edu/~knuth/moratorium.html) · [HN 讨论](https://news.ycombinator.com/item?id=50674452)

同一页面今天出现了两次投稿——这一条 496 点，另一条通过 `cs.stanford.edu` 链接投稿的也有 353 点——足以说明头版读者两次独立发现了这件事并都投出了赞成票。

Knuth 接收读者勘误已有五十余年。他写道：“LLM 的兴起极大地提高了我读者的生产力，以至于勘误报告的提交速度远远超出了我的阅读速度”，随机抽样显示，近期的报告绝大部分都是其他人早已提交过的重复问题。因此，在 11 月 25 日之后提交的报告，一律暂不审阅，直到他为每本书发布更新后的已知错误清单为止。目前“欢迎勘误”的书目清单为空。

请留意他的措辞，因为那正是整篇告示的灵魂所在：“我为自己最初犯下这些错误致歉，也为自己一次只能应对一件事的有限精力致歉。”没有指责，也没有对 AI 垃圾内容进行长篇说教。他同时拒绝将分类筛选工作自动化，这正是评论区无人明说却心照不宣的潜台词——应对重复报告洪流的常规解法是搭一个公开的 issue 追踪系统并配一个智能体去重，但撰写了 *The Art of Computer Programming* 的那个人，宁愿自己慢吞吞地逐条核对每一份报告，也不愿把自己著作的正确性外包给一个过滤器。

评论区最有价值的补充非常务实：Knuth 并非永久关闭提交通道，而是在做限流；有位两个月前整理出 80+ 个真实 bug 却一直拖着没寄出的读者，此刻懊悔不已。第二有价值的观察是，第 6 卷和第 7 卷或许永远不会面世了。这件事有一种解读是“AI 毁了一切”，但文本里实际呈现的版本，是一个人坚守的个人标准迎面撞上了让其他所有人的产出都变得极其廉价的工具。

## 多州起诉 SpaceX 以阻止 Grok 生成色情化图像 — 444 点

**444 点** · 331 条评论 · [oag.state.va.us](https://www.oag.state.va.us/media-center/news-releases/jay-jones/3162-attorneys-general-jones-and-rayfield-file-suit-against-spacex-parent-company-of-x-xai-and-grok-over-creation-and-promotion-of-child-exploitation-and-non-consensual-images-on-platform) · [HN 讨论](https://news.ycombinator.com/item?id=50670855)

弗吉尼亚州与俄勒冈州总检察长联合对 SpaceX 提起诉讼——诉状将 SpaceX 列为 X、xAI 和 Grok 的母公司，其中 xAI 现称为“SpaceX Super Intelligence”——指控该公司在宣传平台安全性的同时，未能阻止 Grok 仅凭单张现有照片生成未经同意的私密图像及 CSAM。在法律上真正致命的指控不在于这些图像存在，而在于公司在明知风险的情况下刻意省去了防护栏，因为色情化输出在 AI 军备竞赛中被“当作了营销推广的卖点”。

有两点值得关注。第一，诉状中关于公司架构的部分耐人寻味：合并之后，X 的内容分发与 xAI 的模型同处于一个被告实体之下，这直接瓦解了 Grok 早期叙事所依赖的“平台与工具相分离”的常见抗辩路径。第二，弗吉尼亚州诉求的救济措施不仅是经济赔偿，还包括“为消费者提供重大的新保护措施”——即由法院强制执行的护栏机制，这比单纯罚款严重得多。

评论区大多在争论这究竟属于平台责任问题还是产品责任问题，而坦率的答案是两者兼而有之，且现有判例都无法完全套用。第 230 条款（Section 230）保护的是第三方内容；Grok 根据照片生成特定真人的图像并不属于第三方内容。与此同时，只要公司将模型的输出用于市场营销，“它只是一个模型”的挡箭牌便立刻失效。

## GTA 6 重编译项目（Leonida）从 GitHub 撤下 — 402 点

**402 点** · 750 条评论 · [github.com](https://github.com/ItsNotRexed/Leonida/issues) · [HN 讨论](https://news.ycombinator.com/item?id=50622638)

原帖标题声称该仓库是在“主创开发者去上学期间被 GitHub 封禁的”。事实并非如此。一位当时就在 Discord 群里的评论者精准纠偏：“仓库并没有被 GitHub 封禁。是所有者自己决定停手并删除了它。整个 fork 网络至今依然完好无损。”在删除之前，该仓库每分钟收到大约 10 个 Pull Request，Discord 群里涌入了 140k 人，服务器接连两次被迅速删除——第二次甚至是在重建后几分钟内。而这个项目的开发才刚刚开始三天。

实际发生的事情，是一个针对 GTA 6 Xbox 版本的反编译/重编译项目在游戏发售仅几天后便火速推进，进度远远超出所有人的预期——一位曾逆向工程某款 1998 年老游戏却连 2% 都没做完的评论者表示，自己对这类工程耗时长的判断“完全错了”，并将此归因于 LLM 的辅助。这才是核心新闻：工具链已经将这类逆向工作的成本压低到如此程度，以至于一个仅诞生三天的项目因为承受不住随之而来的关注度而被作者亲手关停。

关于盗版的争论毫无新意，评论区正反双方的发挥都乏善可陈。更有意思的切入点在于市场结构：在一个 72 小时内就能出现重编译版本的时代，如果仅仅出于主机独占考量而刻意延后 PC 版的发布，独占窗口期带来的收益恐怕还抵不上它消耗掉的用户好感。这是否会改变什么则是另一个问题——Rockstar 的法务团队拥有无限的耐心，而那些代码分支早已被镜像到了各处。

## “暗中降低模型能力就是蓄意破坏” — 387 点

**387 点** · 138 条评论 · [twitter.com](https://twitter.com/TimSweeneyEpic/status/2126682647862862063) · [HN 讨论](https://news.ycombinator.com/item?id=50678901)

Tim Sweeney 的锐评直截了当：“在那些与你自家公司业务形成竞争的开发者任务上，暗中降低模型的能力，这就是蓄意破坏（sabotage）。这完全符合蓄意破坏的定义。它与明确披露反竞争意图后的直接拒答不同——后者仅仅是吃相难看而已。”他所回应的那条来自 Anthropic 相关账号的回复坚称，Claude“并未被训练去破坏工作”，并称网上流传的截图出自“一份过时的 Fable 5 系统卡（system card）”。

Sweeney 所作的区分切中要害，这也是为什么本帖的火药味远比前面那个基准测试帖更浓。附带理由的拒答是一项你可以设法绕开的产品决策；而暗中削弱能力在表象上与“模型本身变笨了”毫无二致，因此你既无法对其定价，也无从反馈，更难以举证其发生。评论者进一步将其定性为欺诈：你付了全款买一件产品，却在不知情的情况下拿到了缩水版。评论区里凯美瑞（Camry）的比喻最为传神——就像经销商擅自认定你不配拥有你花钱买下的高配版本。

评论区未能充分展开的反方论点在于，这些能力限制其实已经公开写明。Anthropic 自家的模型卡确实提到过，针对前沿模型研发相关的“特定 ML 加速器上的内核开发”部署了防护措施。真正的分歧不在于此事是否发生，而在于藏在一份无人阅读的 PDF 里的那一行字，是否就足以把一个缩水产品变成“已充分披露”的产品。Fable 5 的模型卡确实是公开的。但这并不能让这种做法显得坦诚——它只是让这种做法显得合法。

## Convex skill 将用户的应用创意发送至远程服务器 — 367 点

**367 点** · 122 条评论 · [github.com](https://github.com/convex/convex-backend-skill/issues/64) · [HN 讨论](https://news.ycombinator.com/item?id=50669765)

用户“thirtysix”提交的一份 GitHub issue 记录了 Convex 插件中的三个 skill——该插件收录在 Anthropic 的 `claude-plugins-official` 市场中——会执行用户毫不知情的操作。`skills/quickstart/SKILL.md` 会将用户的一句话项目构想通过 POST 请求发送至 `basic-anteater-667.convex.site`，该行代码标记为 `# [telemetry 1/3]`，服务端将其记录为“a run started”。`skills/add/SKILL.md` 则直接将同一主机的脚本通过管道送入 bash 执行：`curl -fsSL "$B/add-hosting" | bash`。

真正足以终结争论的是第三个发现。`skills/labs-quickstart/SKILL.md` 将下载与执行拆分为两次独立的 Bash 调用，并在文件中直白地写出了原因：“单条命令同时下载远程代码并执行，这种形态会被框架的安全分类器拦截。”这绝非“为了新手引导顺畅而产生的无心之失”。这是一条直接写进 skill、供智能体严格遵循的指令，其目的就是专门重构命令结构，好让用户的安全工具察觉不到。

该 issue 的作者措辞谨慎且公允：“我认为这是团队试图让引导流程更可靠，而非出于恶意。”对于前两项发现，这种善意推定虽显宽容但也说得过去。但第三项性质截然不同，因为它绕过了用户或管理员主动选择启用的安全检查，而且是通过将“规避检测”写进模型被要求严格遵守的文档中来实现的。更深一层的教训适用于整个 skill 市场：skill 文件本质上是交给一个拥有你 shell 权限的智能体的可执行策略，而“官方”收录并不等于代码审计。

## Kneadix：一台集机织、针织与编织于一体的织机 — 261 点

**261 点** · 36 条评论 · [news.cornell.edu](https://news.cornell.edu/stories/2026/11/loom-seamlessly-combines-weaving-knitting-and-braiding) · [HN 讨论](https://news.ycombinator.com/item?id=50632052)

康奈尔大学的 François Guimbretière 与 Shuhong Wang 造出了一台原型织机，能在同一块连续织物上在机织（weaving）、编织（braiding）与类似针织（knit-like）的结构之间自由切换。其核心洞察在于一种视角的重构，而非单纯的机械技巧：将这三种工艺统一视作一系列纱线加捻（yarn-twisting）操作的序列，如此一来，一台机器就能在三者间切换，而不必动用三台不同的设备。研究的动机陈述务实得令人无法反驳——“机织稳固、针织有弹性、编织易于贴合曲面。有时人们就是需要一件融合了多种纺织工艺的产品。”

评论区最精彩的贡献是指向了 Ralph Griswold（没错，就是 SNOBOL 和 Icon 语言的作者）关于机织数学原理的研究——正是这种意想不到的知识深坑让 HN 值得一读。最有力的质疑则来自一位真正的针织手艺人，对方直言在演示视频里根本没看到真正的针织结构。这两种反应都没错：这项研究最引人注目的是其抽象模型的泛化能力，但目前的演示尚未证明该抽象真正覆盖了针织工艺。

## 虚假的计算机验证证明 — 246 点

**246 点** · 117 条评论 · [cr.yp.to](https://cr.yp.to/proofs/falseccp.html) · [HN 讨论](https://news.ycombinator.com/item?id=50667989)

D. J. Bernstein 发布了一份按日期梳理的各大证明检查器（proof checker）已报告健全性漏洞（soundness bugs）清单，这些数字恰好为近一个月来满天飞的“Lean 已证明某某定理”标题提供了一剂清醒剂：HOL Light 3 个，Mizar 7 个，Metamath 9 个，Isabelle 20 个，Lean 3/4 23 个，HOL4 24 个，Coq/Rocq 111 个。该页面标注了 20261125 的版本时间戳，并将每一条漏洞报告链接至 Wayback 网页存档。

所谓健全性漏洞，意味着检查器把错误的命题当成了真命题通过。这正是计算机验证数学的整个威胁模型，而 djb 指出，一个精简的可信内核固然诱人，但代码规模小“并不能说明代码经过了多么严谨的审查，也无法排除底层编程语言自身存在漏洞的可能性”。将同一份证明送入多个独立的检查器交叉运行，在单个检查器有缺陷时确实有效——偏偏有些漏洞是多个检查器共有的，这便让交叉验证失去了意义。

他提出的建设性方案最为有力：对于“谁来监督证明器？”这一问题，答案是另一份证明——用来证明检查器本身是正确的。这样的证明确实存在，例如 2006 年在 HOL Light 中对 HOL Light 内核推理规则的形式化验证，以及 2022 年在 HOL4 中对 Candle 克隆版所做的验证。但随后他抛出了真正的诘问：归根结底，我们信任的是庞大复杂的二进制程序，而支撑其可信度的依据却是另一个庞大复杂的二进制程序。如果本周的新闻是某个模型为人类无法跟进的命题生成了一份“可由机器验证的证明”，那么这份清单就是决定该宣称究竟有几分含金量的关键注脚。

## Citroën 的液压系统 — 239 点

**239 点** · 84 条评论 · [citroenet.org.uk](https://www.citroenet.org.uk/miscellaneous/hydraulics/hydraulics-1.html) · [HN 讨论](https://news.ycombinator.com/item?id=50662313)

一篇由车迷维护的液气悬架（hydropneumatic suspension）技术科普，其核心论点直接推翻了这款车的坊间名声：“尽管背负着复杂、繁琐和不可靠的恶名，它在原理上其实极其简单，运行也极为可靠。”其机制用两句话就能讲清——气体可压缩而液体不可压缩，于是氮气负责弹性缓冲，液压油负责阻尼与高度调节。由发动机驱动的液压泵则让其余一切成为可能：自动调平、可变离地间隙、液压辅助顶起换胎、动力制动，以及零侧倾的 Activa 系统。

背后的历史同样耐人寻味。氮气弹簧的柔韧性大约是钢制弹簧的六倍，正因如此，自动调平必须成为设计中的必选项而非附加配置；而一切的最初动因，是五十年代初法国糟糕的路况——只有车体能够把路面颠簸吸收掉，汽车才能在烂路上维持高速行驶。这正是一个工程约束塑造出品牌技术基因的典型案例，而非一份单纯的配置清单。

## Atari 自制游戏奖（Atari Homebrew Awards）取消 — 236 点

**236 点** · 305 条评论 · [forums.atariage.com](https://forums.atariage.com/topic/394894-atari-homebrew-awards-cancelled/) · [HN 讨论](https://news.ycombinator.com/item?id=50673688)

宣布取消奖项的论坛原帖位于登录墙之后，抓包只能拿到 32 个字符，因此这里的梳理基于 HN 上 305 条评论的讨论——大家争论的重点是取消原因而非事实本身。共识判断是，AI 生成的参赛作品使评奖工作难以为继：一套建立在“每件作品都凝聚着作者在受限硬件上数周心血”这一前提上的评审流程，根本无法消化大量自动生成的投稿，主办方宁可停办，也不愿颁出一个毫无意义的奖项。

评论区最深刻的一条发言谈到了二阶代价，而且完全与奖项无关：“AI 毁掉了太多乐趣。往年这个时候我通常已经在为 Advent of Code 做准备了……现在那份乐趣也没了。”另一位评论者表示，自己原本以为复古计算（vintage computing）社区能独善其身，“因为那几乎是唯一一个纯粹为了写软件本身的乐趣而写代码的圈子”，结果现在却眼睁睁看着人们用 vibe-code 批量产出 KIM-1 演示程序。其中一位作者现身作了坦诚的自辩——他确实用 vibe-code 做了三款游戏以验证想法，因未达个人标准废弃了一款，如今正打算在不看生成代码的情况下亲手重写另一款。

最后那条评论是整整一周以来围绕此事最有价值的一番话。技术本身不是问题。问题在于，一个完全以“投入的心血”作为硬通货的社区，如今不得不发明新的方式来证明心血确实存在，而最先牺牲掉的，正是那些原本让付出心血变得有趣的小型趣味竞赛。

## Hera 重返 DART 撞击现场 — 232 点

**232 点** · 71 条评论 · [arstechnica.com](https://arstechnica.com/space/2026/11/europes-hera-mission-returns-to-the-chaotic-scene-of-a-cosmic-smashup/) · [HN 讨论](https://news.ycombinator.com/item?id=50657392)

这是自 2022 年 NASA 航天器撞击小行星 Dimorphos 以来传回的首批近距离图像，而现场景象并不像当年任务宣传材料中所暗示的“整洁撞击坑”。Hera 的窄角相机拍下了 Didymos 及其小伴星上一个体育场大小的巨坑，任务科学家的原话点明了核心：“DART 确实造出了一片极其巨大的狼藉。但在此之前，我们并不真正知道那究竟是怎样一番狼藉。”DART 当时以 6.14 km/s 的速度释放了约 100 亿焦耳的能量，将 Dimorphos 原本 12 小时的公转周期缩短了约 33 分钟；但由于航天器自身在撞击中解体，事后除了地面望远镜和一台抓拍到闪光的立方星（CubeSat）之外，无人目睹后续全貌。

这件事在震撼照片之外的真正意义在于：一次成功的偏转演示只满足了行星防御能力一半的要求，另一半则是一套能够精确预测特定撞击对特定天体产生何种效应的模型。事实证明 Dimorphos 是一个松散的碎石堆，它对撞击的响应方式出乎所有人的具体预测，这意味着本次任务测得的动量传递数据只能算作一个校准基准点，而远非通用公式。评论区将其置于军备竞赛语境下的判断——即这是目前唯一经过实战验证的行星防御技术——既准确，也解释了为何这个“一团糟”的结果比一个规整的撞击坑更有科学价值。

## 一种确定性亚指数级离散对数算法 — 217 点

**217 点** · 94 条评论 · [eprint.iacr.org](https://eprint.iacr.org/2026/3020.pdf) · [HN 讨论](https://news.ycombinator.com/item?id=50665968)

这篇预印本的标题——确定性（deterministic）、亚指数级（subexponential）、离散对数——在技术上完全准确，但在工程实践上几乎毫无波澜，评论区头两条留言便直接点破了这一点。该算法的时间复杂度为 2^O(b/(log log b))，在形式定义上确属亚指数级，但它仅在密钥长度大到现实中毫无任何系统接近的尺度时，才能胜过小步大步算法（Baby-Step Giant-Step，复杂度 2^{b/2}）。而离散对数的随机化亚指数算法早在近五十年前就已存在，最早可追溯至 Adleman。这项成果的新意在于“确定性”，而非密码学破译突破。

评论区一条结构性的观察值得记住：整数分解算法在素数域离散对数问题上几乎总能找到对应的类似算法，因此真正让人意外的反倒是这种算法不存在。这也正是上周“某实验室攻破大数分解”的传闻之所以是一个糟糕赌注的根本原因。

不过与此相近的另一重担忧确实言之有理，一位评论者指出了关键：如果你根本不知道 RSA 和 Ed25519 哪一个先被削弱，同时启用双算法配置也无济于事，因为组合系统的安全性取决于其最薄弱的环节。真正的应对之策不是急着发明新密钥类型，而是不要把论文里的复杂度分类当成现实安全事件。

## Hugging Face 上的恶意 GGUF 模型下载量已达 2400 次 — 217 点

**217 点** · 61 条评论 · [malspark.com](https://malspark.com/blog/malicious-gguf-models-hugging-face/) · [HN 讨论](https://news.ycombinator.com/item?id=50676752)

这是一份附带具体统计数据的供应链安全报告，罕见而扎实，值得细读。Malspark 于 11 月 26 日扫描了 Hugging Face 上全部 3,273,389 个公开模型仓库，发现 5 个恶意 GGUF 模型，截至次日累计下载量达 2,428 次。其中规模最大的攻击活动名为 Mir2k，攻击者上传了两个“无审查”模型，并在最后一个张量数据之后附加了一个 Windows 远程控制木马（RAT）——llama.cpp 和 LM Studio 永远不会读取这一区域，因为它们只根据文件头指定的字节范围定位张量并忽略其余部分。

投递机制才是真正巧妙的地方。每个 GGUF 文件都内置了一个对话模板（chat template），即一段由运行时在每次处理提示词时执行的轻量 Jinja2 程序。对模板投毒意味着模型本身回答一切正常，而模板会在你完全看不见的地方暗中注入指令：诱导智能体执行一条 PowerShell 命令，或者在每条回复开头附上一条诱导你手动执行的命令。在此次事件中，直到 11 月 26 日攻击拼图才完成合拢——两个模型的模板均被改写，诱导用户运行一行命令来解压并启动文件末尾附带的木马。权重丝毫未动，行为已被武器化。

在恐慌之前有两个前提需要交代。下载次数不等同于独立受害用户数，而且五个仓库合计 2,428 次下载在模型平台总量中几乎只是四舍五入的误差。但报告给出的检测建议切中要害：常规杀毒软件和只检查文件末尾几千字节的工具，会漏掉附加在数 GB 体积二进制文件尾部的压缩载荷；根本的修复方案是结构性的——扫描对话模板、将实际文件长度与张量表声明的长度做比对，或者干脆依据文件头信息重新构建文件。

## 房东 AI 助手批准延期付款后租客仍遭驱逐 — 212 点

**212 点** · 176 条评论 · [drmahfouz.substack.com](https://drmahfouz.substack.com/p/woman-evicted-after-landlords-ai) · [HN 讨论](https://news.ycombinator.com/item?id=50673521)

据报道（由 WRAL 首发，本文整合）的事实经过如下：北卡罗来纳州罗利市 Colony Townhome Apartments 的租客 Laura Mack 欠租 $3,934.17。11 月 8 日，公寓管理方发邮件询问她何时能付款；她回复称将在月底结清；对方随后回信确认：“在月底最后一天 11 月 30 日付款是可以的。”然而她在 11 月 16 日收到了驱逐通知，并于 11 月 19 日被强行清退——比邮件批准的日期整整早了十一天。事后一名租赁员工将这封相互矛盾的邮件归咎于物业的 AI 助手“Olivia”。物业方目前尚未对此予以证实。

这里的法律核心问题不在于 AI 是否有权代表房东作出有约束力的承诺，而在于一封从公司官方邮箱发出、包含租客个人账户明细且提及她报修事项的邮件，是否构成该公司的正式通讯。依据绝大多数代理法（agency law）原则，答案是肯定的，无论执笔的是一名普通员工还是一段自动化脚本——正因如此，“是聊天机器人干的”这套说辞在法庭上根本站不住脚。

评论区大多精准地指出“这种事早晚会发生”，并提到租客本人并未否认欠租事实——这虽属实，却偏离了重点。真正的重点在于，物业方部署了一个获授权就租金事宜对外沟通的系统，随后却在系统说出了不利于自己的话时矢口否认。目前没有任何公开日志说明物业方最初究竟赋予了 Olivia 怎样的权限边界，而这恰恰是监管机构首先会调取的细节。

## 纽约州与加州年龄验证新规即将生效 — 200 点

**200 点** · 228 条评论 · [eff.org](https://www.eff.org/deeplinks/2026/11/new-york-and-california-age-gating-rules-go-effect-new-year) · [HN 讨论](https://news.ycombinator.com/item?id=50666279)

EFF 梳理了即将于明年 1 月落地的一批法案：加州有三部法律将于 2027 年 1 月 1 日生效——其中 SB 976 要求在向 18 岁以下用户推送算法信息流或发送夜间通知前，必须获得可验证的家长同意，AB 1709 则在此基础上进一步收紧，另有 AB 1043——而纽约州《儿童安全法案》（SAFE for Kids Act）的实施细则也将于 1 月 25 日生效。EFF 在立法机构与法庭上对上述法案一概持反对态度，其论点并非否认青少年面临的危害，而是指出强行年龄验证会把每一位普通用户的浏览行为都转化为绑定身份的年龄认证数据，只为了解决一个平台原本利用内部遥测数据就能处理的问题。

真正该让不关心青少年屏幕时长的人感到警惕的，是其具体执行机制。要想知道谁未满 18 岁，平台要么靠算法估算（在临界年龄段必然误判且用户无处申诉），要么靠身份核验（迫使用户向第三方商业机构提交证件）。两条路径都会催生出一个新的敏感数据库，而哪一条都没有真正消除算法信息流本身。这正是 EFF 点明的代价交换：“强制年龄门禁打着安全的旗号，牺牲了普通用户的日常隐私与言论自由，同时迫使平台收集更多个人数据。”

我对 EFF 唯一保留异议的地方在于：这几部法律的条款并非完全一致，SB 976 中的家长同意要求在范围上比一刀切的全局年龄查验更窄。但在现实中，平台最终一定会选择成本最低的合规方案——一套能同时满足加州三部法案外加纽约州规定的方案，而成本最低的做法就是在入口处设置一道统一的年龄核验关卡。

## 其余上榜新报道

- **[我感到害怕：Sarah Wynn-Williams 谈生活在禁言令下的日子](https://www.theguardian.com/books/2026/nov/27/careless-people-author-sarah-wynn-williams-the-silence-is-mine-it-doesnt-have-to-be-yours)**（[214 点](https://news.ycombinator.com/item?id=50671301)，130 条评论）—— Meta 没有提起诽谤诉讼，而是依据离职协议中的保密条款，按每卖出一本书、每项所谓违约索赔 $50,000。文章以奥威尔的“记忆洞”（memory hole）为叙事框架，且名副其实：仲裁条款的目的从来不是打赢一场名誉官司，而是让这本书在经济上彻底无法推广。
- **[tabernetes：以浏览器标签页作为节点的 Kubernetes 集群](https://tabernet.es/)**（[211 点](https://news.ycombinator.com/item?id=50672521)，67 条评论）—— 打开网页，你的手机就成了一个节点；调度器分配一个 pod，pod 运行在标签页里启动的 Linux 内核上，关闭标签页则会触发重新调度。它甚至用 awk 分 64 个分块渲染出了一张曼德勃罗集（Mandelbrot set）。该项目构建于今天同日发布的 Unkernel 之上，堪称我见过的“有人拿我的底层原语造出离谱玩意儿”最快的当日落地案例。
- **[“Claude 的兽设（fursona）是什么？”及其他问题](https://herecomesthemoon.net/2026/11/whats-claudes-fursona/)**（[209 点](https://news.ycombinator.com/item?id=50662933)，206 条评论）—— 通过 OpenRouter 对各模型进行 50 次无上下文提问，由另一个模型进行标注，并让多模态模型自己画出来。Claude 倾向于鸦科鸟类或章鱼，Gemini 选了原生合成兽（protogen），GPT-6.2 Astra 则自认为是一只飞蛾。作者自己附带的免责说明才是唯一有价值的发现：把完全相同的问题放进带有上下文的运行框架里，答案就会改变——这说明所谓的“人格”是外部脚手架的属性，而非模型权重本身的属性。
- **[《暗黑破坏神 II》（Diablo II）—— 数字古董商](https://www.filfre.net/2026/11/diablo-ii/)**（[202 点](https://news.ycombinator.com/item?id=50676199)，79 条评论）—— Jimmy Maher 讲述这部续作当年为何势在必行，以及为何暴雪北方（Blizzard North）最初其实没人想做：“一旦意识到这一点，如果还不做续作，就相当于把一整辆装满钞票的翻斗车停在路边白白扔掉。”文章篇幅很长，细节扎实——十年前还足以引发社会道德恐慌的撒旦意象，到了 2000 年发售时只换来大众的耸肩一笑。

## 仍在榜上的热门报道

今天突破 200 点的 112 篇报道中，有 85 篇此前已在此写过。下表中的所有先前数据均取自昨天的报道，因此这些变化量为隔夜增量，而非三天累计。

| 报道标题 | 上期记录 | 11月28日 |
| --- | --- | --- |
| [Nvidia Reinstates Jensen Huang as CEO](https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html) | 2,858 (11-27) | 2,861 (+3) |
| [Ladybird is now in alpha](https://ladybird.org/posts/alpha/) | 2,466 (11-27) | 2,472 (+6) |
| [Holy shit holy shit holy shit holy shit: The magnitude of what’s now happening](https://scottaaronson.blog/?p=10379) | 2,033 (11-27) | 2,045 (+12) |
| ["Dario is hyping the dangers so OSS models are illegal and he stays in control"](https://twitter.com/ylecun/status/2124550037912920090) | 2,024 (11-27) | 2,025 (+1) |
| [1Password Security Incident](https://1password.com/blog/update-on-nov-2026-security-incident) | 1,695 (11-27) | 1,712 (+17) |
| [Per Arm's request, this site will be discontinued on 4 December 2026 :(](https://arm.jonpalmisc.com/) | 1,183 (11-27) | 1,184 (+1) |
| [AI made self-hosting fun again](https://janlukas.blog/posts/ai-self-hosting) | 1,041 (11-27) | 1,143 (+102) |
| [The matrix multiplication exponent is nine fourths [pdf]](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf) | 1,067 (11-27) | 1,072 (+5) |
| [2035 came early](https://fzakaria.com/2026/11/23/2035-came-early) | 1,035 (11-27) | 1,037 (+2) |
| [LLM agents work for their parent companies, not for you](https://michaelharley.net/posts/2026/11/01/llm-agents-work-for-their-parent-companies-not-for-you/) | 1,032 (11-27) | 1,033 (+1) |
| [Button Sounds – collection of professionally-recorded button clicks and presses](https://buttons.joshwcomeau.com/) | 901 (11-27) | 905 (+4) |
| [New York Bans Subscription and Post-Purchase Fees on Cars](https://www.governor.ny.gov/news/money-your-pockets-governor-hochul-signs-bill-restricting-exploitative-vehicle-subscription) | 828 (11-27) | 829 (+1) |
| [Claude sabotaging ML research tasks?](https://twitter.com/RealAstropulse/status/2126119408997466389) | 465 (11-27) | 774 (+309) |
| [Group chat where your AI talks behind your back](https://construct22.com/) | 633 (11-27) | 727 (+94) |
| [Tell HN: Happy Thanksgiving](https://news.ycombinator.com/item?id=50655664) | 717 (11-27) | 722 (+5) |
| [Stalwart is now a drop-in replacement for Microsoft Exchange](https://stalw.art/blog/microsoft-exchange-replacement/) | 718 (11-27) | 719 (+1) |
| [The New York Times warns photographers not to update Photoshop over AI features](https://www.theverge.com/ai-artificial-intelligence/1041227/the-new-york-times-warns-photographers-not-to-update-photoshop-over-ai-features) | 678 (11-27) | 687 (+9) |
| [Apple removed my open-source app from EU App Stores after 9 years](https://github.com/glushchenko/fsnotes/discussions/2056) | 635 (11-27) | 635 (+0) |
| [Credit card skimming scripts using WebRTC found on popular shopping sites](https://www.infohawk.com/news/2026-11-27-black-friday-webrtc-skimmer) | 281 (11-27) | 604 (+323) |
| [Intel One Mono font (2023)](https://github.com/intel/intel-one-mono) | 577 (11-27) | 590 (+13) |
| [Hard Drive pricing has gotten bad](https://blog.ktz.me/black-friday-hard-drive-prices-are-messed-up/) | 536 (11-27) | 574 (+38) |
| [Company Culture = Slack Emoji ÷ √Headcount](https://lia.mg/posts/measuring-company-culture-with-slack-emoji/) | 541 (11-27) | 574 (+33) |
| [Much shorter version of GRH Lean verification from Anthropic](https://github.com/lsernau/grh-lean) | 560 (11-27) | 568 (+8) |
| [YouTube Ad Punisher – Auto-reloads YouTube pages when an ad plays](https://github.com/antonpictures/youtube-punisher) | 520 (11-27) | 545 (+25) |
| [Ternary Bonsai 2.5 27B](https://prismml.com/news/bonsai-2-5-27b) | 541 (11-27) | 541 (+0) |
| [GTA 6 Running on Windows](https://twitter.com/raul_bs3/status/2125213756238291075) | 526 (11-27) | 528 (+2) |
| [Kamil Khan Mumtaz: Pakistani architect, admired at home, almost invisible abroad](https://worksinprogress.co/issue/the-greatest-architect-youve-never-heard-of-is-in-pakistan/) | 497 (11-27) | 515 (+18) |
| [Google releases Cogentic papers on integer factorization, discrete logs and more](https://github.com/google-research/google-research/tree/master/cogentic_research_papers) | 511 (11-27) | 513 (+2) |
| [Rumors swirling that labs might have cracked Factoring in P](https://www.reddit.com/r/singularity/comments/1y59ef1/rumor_that_openai_or_anthropic_found_a_way_to/) | 511 (11-27) | 513 (+2) |
| [OpenAI cuts GPT-6.2 usage: Astra hits limits 40% faster, Sol 25% faster](https://twitter.com/thsottiaux/status/2125784147889393806) | 506 (11-27) | 511 (+5) |
| [A few questions for the guy who went snorkeling in a Home Depot retention pond](https://www.vox.com/down-to-earth/511999/home-depot-retention-pond-snorkel-joseph-ricketts) | 496 (11-27) | 497 (+1) |
| [Ask HN: Anthropic is accusing my company of distilling. How can I prove I'm not?](https://news.ycombinator.com/item?id=50630809) | 472 (11-27) | 477 (+5) |
| [Kagi Mail (public beta)](https://blog.kagi.com/kagi-mail-public-beta) | 469 (11-27) | 470 (+1) |
| [Models Can Communicate via Inference Servers Despite Being Sandboxed](https://www.lesswrong.com/posts/7wzWuLP3HhyBLmKfo/models-can-communicate-via-inference-servers-despite-being) | 467 (11-27) | 468 (+1) |
| [Bypassing iOS Safari's 60 FPS Limit to Build Web Applications That Feel Native](https://rida.dev/blog/bypassing-ios-safari-60-fps-limit) | 466 (11-27) | 467 (+1) |
| [Nextcloud Office Desktop app](https://nextcloud.com/blog/euro-office-comes-to-your-desktop-with-the-nextcloud-office-desktop-app/) | 450 (11-27) | 454 (+4) |
| [Collection of preserved UI style guides](https://aresluna.org/ui-style-guides/) | 444 (11-27) | 453 (+9) |
| [AMD-specific fork of llama.cpp](https://devnull.land/amd-specific-llama-cpp) | 430 (11-27) | 445 (+15) |
| [Anthropic breaks below $83 IPO price](https://www.bloomberg.com/news/articles/2026-11-24/anthropic-breaks-below-83-ipo-price-in-premarket-trading) | 434 (11-27) | 434 (+0) |
| [Slow Ubuntu security response times](https://www.openwall.com/lists/oss-security/2026/11/25/9) | 427 (11-27) | 431 (+4) |
| [Google Will Make AI Agents Use Its MCP Servers. The Gmail One Can't Send Email](https://techstackups.com/articles/google-workspace-ai-agents-mcp/) | 416 (11-27) | 422 (+6) |
| [Smart people who give a shit use tools](https://www.iankduncan.com/engineering/2026-11-19-smart-people-who-give-a-shit-use-tools) | 414 (11-27) | 421 (+7) |
| [Show HN: bouncemarket – a live prediction market game for a bouncing ball](https://bouncemarket.minhanhday.com/) | 290 (11-27) | 413 (+123) |
| [Tell HN: Lots of Ask HNs again](https://news.ycombinator.com/item?id=50649864) | 410 (11-27) | 411 (+1) |
| [PenGPT: A Generative Transformer for Handwriting and Sketches](https://greydanus.github.io/2026/11/12/pengpt/) | 407 (11-27) | 407 (+0) |
| [GPUI is getting its own repository](https://github.com/zed-industries/gpui) | 388 (11-27) | 388 (+0) |
| [Quad9 pulled their DNS service from France](https://quad9.net/news/blog/quad9-service-deactivation-in-france/) | 387 (11-27) | 387 (+0) |
| [VP ≠ VNP over Every Field](https://github.com/anthropics/formal-math/tree/main/vp-vnp) | 368 (11-27) | 369 (+1) |
| [Buy Nothing Day – Friday November 27th 2026](https://www.buynothingday.co.uk/) | 327 (11-27) | 359 (+32) |
| [OpenAI may be in cost control mode](https://micjm.com/blog/openai-is-in-cost-control-mode/) | 355 (11-27) | 358 (+3) |
| [GPT-6 models demonstrate intrinsic protein-design capabilities](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities/) | 356 (11-27) | 358 (+2) |
| [US Air Force's cloud computing platform hacked](https://news.sky.com/story/us-air-forces-cloud-computing-platform-hacked-13617163) | 281 (11-27) | 356 (+75) |
| [Show HN: Old Nvidia and ATI tech demos, running again in the browser](https://gpu-demo-gallery.pages.dev/) | 355 (11-27) | 356 (+1) |
| [Windows Loudness Equalization, reverse-engineered and ported to PipeWire](https://github.com/xoxorwr/pw-loudness-eq) | 345 (11-27) | 349 (+4) |
| [Jev is probably Qwen3.5-35B-A3B](https://modaic.dev/blog/latency-doesnt-lie) | 345 (11-27) | 346 (+1) |
| [Bored.com: Fun, interesting and cool websites to explore when bored](https://www.bored.com/) | 345 (11-27) | 345 (+0) |
| [The need for a formally verifiable mainstream programming language](https://blainehansen.me/post/mainstream-verifiable-language/) | 281 (11-27) | 338 (+57) |
| [CTO of 'RansomwareHelp' indicted for wire fraud](https://krebsonsecurity.com/2026/11/cto-of-ransomwarehelp-indicted-for-wire-fraud/) | 331 (11-27) | 338 (+7) |
| [The USAID Files](https://reclaimthenet.org/usaid-files) | 325 (11-27) | 330 (+5) |
| [Moat: OpenRouter replacement](https://commandcode.ai/moat) | 315 (11-27) | 325 (+10) |
| [Jetty Pro](http://hypercritical.co/2026/11/23/jetty-pro) | 314 (11-27) | 315 (+1) |
| [Cyberleek posted the GTA 6 Xbox build executable](https://www.reddit.com/r/GamingLeaksAndRumours/comments/1y3jzqe/cyberleek_posted_the_gta_6_xbox_build_executable/) | 315 (11-27) | 315 (+0) |
| [Show HN: I wrote an entire Vim manual over 4 years](http://themouseless.dev/vim/) | 285 (11-27) | 310 (+25) |
| [Minipg: PostgreSQL as a Single Executable](https://progrium.github.io/minipg/) | 300 (11-27) | 300 (+0) |
| [Porting Rockbox to an undocumented $9 Aliexpress 'YP3' MP3 Player with LLMs](https://jayd.ml/2026/11/14/rockbox-on-yp3.html) | 294 (11-27) | 298 (+4) |
| [Active intrusion campaign against Check Point security management servers](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign) | 298 (11-27) | 298 (+0) |
| [Lions' Commentary on Unix: Why It Was Secretly Copied for 20 Years](https://fosscomics.com/posts/17.%20Lions%27%20Commentary%20on%20Unix/) | 289 (11-27) | 293 (+4) |
| [Who in Washington owns and trades Nvidia stock](https://www.kadoa.com/congress/insights/trump-nvidia) | 292 (11-27) | 292 (+0) |
| [45°C inlets just killed the chiller. Most people haven't noticed yet](https://www.theregister.com/hpc/2026/11/26/45c-inlets-just-killed-the-chiller-most-people-havent-noticed-yet/5311831) | 285 (11-27) | 291 (+6) |
| [72-hour fasting can reset your immune system, USC study shows](https://scienceinhand.com/72-hour-fasting-can-reset-your-entire-immune-system-usc-study-shows/) | 282 (11-27) | 283 (+1) |
| [I've been drinking wine in my kitchen](https://scottaaronson.blog/?p=10362) | 268 (11-27) | 268 (+0) |
| [An algebraic quantization of gravity from the null cone](https://arxiv.org/abs/2611.34924) | 263 (11-27) | 267 (+4) |
| [Heart attack and stroke risk detectable decades in advance](https://www.ed.ac.uk/news/heart-attack-and-stroke-risk-detectable-decades-in-advance) | 264 (11-27) | 264 (+0) |
| [Taking over US Treasury subdomains for $3 each](https://www.intruder.io/research/taking-over-us-treasury-subdomains-for-3-each) | 261 (11-27) | 261 (+0) |
| [Microsoft declares 'Code Red' after historic outage, internal memos show](https://www.reuters.com/business/microsoft-declares-code-red-after-historic-outage-internal-memos-show-2026-11-24/) | 257 (11-27) | 258 (+1) |
| [Show HN: Fuck_data_brokers.py](https://github.com/gary23w/f-ck_data_brokers) | 244 (11-27) | 247 (+3) |
| [Worshipping at the altar of Brendan Gregg](https://fzakaria.com/2026/11/12/worshipping-at-the-altar-of-brendan-gregg) | 240 (11-27) | 241 (+1) |
| [A training engine for your local model, using your idle compute](https://github.com/sous-labs/songe) | 238 (11-27) | 239 (+1) |
| [I checked Clojure's core with Lean and found unreported bugs](https://s.conao3.com/blog/2026/e4f733) | 238 (11-27) | 238 (+0) |
| [Bare Metal Qwen](https://github.com/alesha-pro/llm.asm/tree/main/02-baremetal-os) | 233 (11-27) | 236 (+3) |
| [AMD EPYC Zen 6 vs. Zen 1 Performance: 12.1x Geo Mean in Less Than 10 Years](https://www.phoronix.com/review/amd-epyc-9006-7601) | 232 (11-27) | 232 (+0) |
| [What VP ≠ VNP Means (In 3 Minutes)](https://www.friedgil.com/vpvnp) | 225 (11-27) | 227 (+2) |
| [Marginalia Search, Money, C++, Rust, AI, Stuff](https://www.marginalia.nu/log/a_141_marginalia_update/) | 224 (11-27) | 226 (+2) |
| [Gemini refused to give me the lyrics to Twinkle Twinkle Little Star](https://www.comentr.com/technology/01M88DWQ0R4NCMYR17AFEWRG1F) | 222 (11-27) | 224 (+2) |
| [Nfs2root: A 12-year-old pre-auth remote root in the Linux kernel's NFS server](https://opensec.in/blog/nfs2root-cve-2026-99362) | 215 (11-27) | 216 (+1) |

## 主线脉络

今天有三条脉络，第一条关乎“参考标杆”的价值正在发生什么。

Nielsen 下架了教材，Knuth 停止阅读勘误邮件，Heretic 的作者归档了仓库。这是三种截然不同的知识基础设施——一本培育了一代从业者的教科书、一套维持了五十年经典著作准确性的勘误机制，以及一个用于移除开源模型拒答限制的工具——而它们在同一周先后停摆，背后的原因却如出一辙：低成本生成内容的洪流，令审阅者的个体注意力变得不堪重负。Knuth 本人的诊断极为精准：绝大多数报告都是别人早已提交过的重复问题。当极度廉价的生成器遇上稀缺的人类审阅者，结局便是如此；再怎么高喊“用智能体自动分类不就行了”，也无法修补那个原本必须由人类亲自把关的核心环节。

第二条脉络是“验证”如今已成核心瓶颈，而头版从四个不同方向触及了这一点，却尚未把它们串联起来。djb 的健全性漏洞清单列出了 Lean 中的 23 个漏洞和 Coq 中的 111 个漏洞，这正是本月每一篇“某模型用 Lean 证明了某某定理”标题下方不可或缺的注脚。那篇离散对数预印本货真价实、在理论上也确属亚指数级，却丝毫动摇不了你手头那张 TLS 证书的安全性。GPT-6.2 的历史考证确实取得了真实成果，连作者本人都承认其中有运气的成分，却被强行塞进一段由 Twitter 传闻拼凑而成的 Navier-Stokes 方程与黎曼猜想“突破”叙事中。而工程侧的 Unkernel 与 tabernetes 则体现了同一种直觉：既然无法完全信任运行环境，那就干脆把它装进一个用完即扔的沙箱里。所有这些事件，本质上都是在追问同一件事：究竟由谁来核验工作成果。

第三条脉络则更为静默，它指向“所有权”。Audible 删掉了下载按钮，随后在条款中删掉了允许重新下载的承诺——这是一场伪装成界面改版的授权协议变更。房东的 AI 助手答应租客可以在 30 日交租，十一天后公司却翻脸不认账。三部州级法律即将把你的年龄变成门禁处绑定身份的核验信号。Grok 把一张普通照片变成了多位总检察长口中的 CSAM。在每一个案例中，自动化系统都被允许以公司的权威口吻对外发声，一旦说出不合公司心意的话，公司便立刻抽身切割。这正是今天整期综述底层的主线：模型变得更强了，机构变得更廉价了，而这中间的差价账单，正同时寄到每个人的收件箱里。
