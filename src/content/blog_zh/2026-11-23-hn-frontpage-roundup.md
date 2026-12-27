---
title: "Hacker News 首页精选 — 2026年11月23日"
pubDate: 2026-11-23
description: "Nvidia 在参考政府意见后恢复其 CEO 职务，Ladybird 发布 Alpha 版浏览器引擎，智谱推出循环 Transformer，Tim O'Reilly 论经济租，以及 Nespresso 关于减少咖啡用量的内部备忘录。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

在今天对全部 500 个排名 ID 的完整扫描中，共有 124 篇报道突破 200 点，其中 30 篇为今日新上榜。其余 94 篇在过去四个晚间已被收录，其中 92 篇列在文末表格中——缺失的两篇是同一事件的二次投稿，已计入统计，因此不再重复列出。榜单顶部纹丝不动：黎曼猜想证明帖在增加 21 点后仍以 2,920 点居首，与之针锋相对的另一份声明增加 5 点后以 2,450 点位列第二，这两篇帖子如今已累计引发逾 3,000 条评论的争论，却各自几乎没有实质性进展。当涉事各方都无法一锤定音时，话题就会僵成这副模样。

今天真正的大事件，是全球最大的芯片公司在 11 天后让其 CEO 官复原职，且新闻稿明确将美国政府的意见列为该决定的考量依据。榜单上的其余内容，要么是 AI 建设热潮的产物，要么是对这股热潮的反弹。下文共有 20 个完整章节——其中一节合并涵盖了同一事件的两篇投稿——随后是 9 篇要点简讯，以及一篇由 Web 门户网站发明者撰写的长文，论证整套体系从设计之初就出了错。

## Nvidia 恢复黄仁勋职务，股价走了一个来回 — 1,561 点

**1,561 点** · 2,683 条评论 · [cnbc.com](https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html) · [HN 讨论](https://news.ycombinator.com/item?id=50611576)

在被曝出多起婚外情后，黄仁勋（Jensen Huang）于 11 月 13 日辞职；据《纽约时报》（New York Times）周日报道，其中一名女性曾与中国国家安全部官员有过接触。董事会经其所谓“一系列讨论与会议”后，全票投票决定恢复其职务，即刻生效。该公司自己的新闻稿——另一篇独立投稿，获 1,697 点却只有 4 条评论，这足以说明 HN 对新闻稿的态度——补充了最关键的一句：“在做出这一决定的过程中，董事会听取了美国政府高层的意见；基于这些意见，董事会确信黄先生的复职不会构成任何国家安全风险。”

来看时间线。从 11 月 8 日黄仁勋披露其中一段婚外情起，至 11 月 6 日收盘价 $186.64（CNBC 的表述颇为别扭，毕竟下跌是在该收盘之后开始的），股价累计下跌近 33%，而在复职公告发布后又反弹了 33%。美国政府高级官员于上周晚些时候向董事会通报称，并未发现任何违反国家安全法的行为。特朗普对 CNBC 表示，他一直“直接或间接地”与董事会保持沟通，称黄仁勋“没有做错任何事”，并发帖称美国“不掌握任何表明其从事违法行为的证据”。马斯克（Musk）、Gavin Baker 与 Brad Gerstner 也曾公开游说支持其回归。

但挥之不去的问题在于：由 Wachtell Lipton 律师事务所协助的董事会独立委员会仍在继续调查，董事会称该调查“将进行至得出结论”。SEC 针对潜在会计问题的调查也仍未结案（见下方表格，获 307 点）。也就是说，仅仅因为政府告知没有法律问题、且股价跌去三分之一，公司便让两项在查调查的当事人官复原职。担任了 11 天临时 CEO 的 Colette Kress 退回原职，继续担任 CFO。

评论区最敏锐的观察根本不是关于黄仁勋本人。而是无论在这起事件还是 2023 年的 OpenAI 董事会风波中，名义上的公司治理架构最终都证明并非真正的权力结构——董事会行使了它显然拥有的职权，却被公司章程之外的力量推翻。如果董事会可以解雇一名 CEO，又在 11 天后迫于政府意见和股东压力撤销解雇，那公司章程便形同虚设。同样值得注意的是，所有人都在引用的那篇《纽约时报》评论文章所描述的行为——对一名高管说他母亲当初就该把他堕掉、威胁要扯断下属的手臂——在任何拥有正常运转的 HR 部门的公司里都足以终结大多数 CEO 的职业生涯，在这里却换来了一波 33% 的股价大涨。

## Ladybird 发布 Alpha 版，已能渲染大多数网页 — 955 点

**955 点** · 254 条评论 · [ladybird.org](https://ladybird.org/posts/alpha/) · [HN 讨论](https://news.ycombinator.com/item?id=50614249)

一个从零编写而非基于现有分支的浏览器引擎，现已推出 macOS 和 Linux 版 Alpha 下载。官方博文只有三段话和一个承诺：部分网站会崩溃、程序本身也会崩溃、安全性尚不到位且欢迎大家来攻破它，以及它采用带自动更新的滚动发布通道——这才是真正的新闻，因为在此之前，想看到 Ladybird 的改进就必须自己从源码编译。

可量化的进展更多体现在评论区而非博文本身。10 月份的通讯报告称，该引擎在 Web Test Platform（WPT）上于 10 月 26 日超过了 Safari Technology Preview，月底通过的子测试总数达到 2,184,722 项，新增 75,650 项，其中大部分增长集中在短短 5 天内——通讯也道出了原因：“我们将 AI 编程智能体（AI coding agents）指向 WPT，让它们补齐缺失的功能。它们做了大量小修小补，最终积少成多。”

这就是过去两年浏览器讨论最坦诚的注脚。Ladybird 团队自己也会告诉你，引擎能走到今天，部分归功于用智能体硬生生刷过一致性测试；而那些多年来一直断言从零重写浏览器引擎绝无可能的评论者，如今正在用 YouTube、Google Maps 和 WebGL 演示去实测它，并反馈说大多能正常运行，只是滚动有些卡顿，部分 Canvas 性能还需优化。同样值得指出的是，Ladybird 用 SQLite 和 Skia 替换了多个自研库——这种决定会让当年喜欢 SerenityOS 的人感到失望，但也正是它如今能顺利跑起来的原因。

## GLM-5.4 与循环 Transformer：权重不变，单 token 算力提升 — 942 点

**942 点** · 317 条评论 · [z.ai](https://z.ai/blog/glm-5.4) · [HN 讨论](https://news.ycombinator.com/item?id=50609685)

智谱（Zhipu）的这篇博客在我这里无法正常渲染——它是一个客户端应用，正文和标题之外的元数据都在页面加载后异步获取——因此本节内容来自评论区讨论及智谱官方摘要。其核心宣称是：GLM-5.4 是该团队首个循环 Transformer（loop transformer），定位为“通用编程（generalized coding）”，文末还预告了下一代规模大得多的模型“即将就绪”。

正如一位评论者所解释的，其机制瞄准的是内存带宽而非浮点算力（FLOPs）。推理阶段的瓶颈在于，每计算一个 token，都要把每一层的权重从 HBM 搬运进芯片，算完再搬出去。而循环 Transformer 在进入下一层之前会对同一层重复计算多次，从而把昂贵的数据搬运开销分摊到更多计算上——更少的独立权重，在深度上反复复用。另一位评论者指出，原始 Transformer 本质上就已经是一个展开的 for 循环，只是在每个深度配对了不同的权重集；循环化只是把这一点显式化，并降低了成本。

真正值得怀疑的，是智谱没有高调明说的一点：这究竟是不是一种根本性的新架构。查看了本次发布的评论者指出，GLM-5.4 看起来更像是把一个预训练模型转换成了循环形式，而不是从零开始以循环结构训练出来的——果真如此，这就是任何手里有检查点（checkpoint）和训练脚本的团队都能轻松拿下的低成本红利。博文里没有任何基准测试（benchmark）表格。有人跑了标准的“骑自行车鹈鹕”SVG 测试，发现输出与 GLM-5.3 相近、与 5.2 差异很大，但这算不上基准测试。此外，日常使用中国模型的开发者提出的实际抱怨也很真实：这种“马拉松式思考”——在简单任务上反复自我怀疑——即便在输出质量相当的情况下，也会让完成时间大幅恶化。

如果只读一句，最值得玩味的是这句：有评论者认为，“通用编程”实际上意味着模型正在逃离其外围执行框架（harness）。当模型把推理过程外化为代码时，这些推理就能在上下文压缩后作为持久产物留存下来。这番话听上去像是在夸能力提升，实则是在吐槽如今的上下文窗口有多糟糕。

## Spelunkr：为 Internet Archive 被遗忘的视频打造的“有线电视” — 882 点

**882 点** · 152 条评论 · [spelunkr.tv](https://spelunkr.tv) · [HN 讨论](https://news.ycombinator.com/item?id=50606192)

这个网站是一个轻量 JavaScript 外壳，用一句话概括自己——“24/7 同步播放 Internet Archive 中被遗忘的视频频道。像有线电视，但更怪诞”——并且完全兑现了这句话。你选定一个频道，它便持续播放；所有看同一个频道的人都在同一时刻看着相同的画面，片源全部来自 archive.org。

真正构成新闻的是用户反应。有人看了 45 分钟 1987 年的《Headbangers Ball》，报告说在 Def Leppard 和 Mötley Crüe 之间还插播了一段 Spuds McKenzie 广告。还有人整理了一位 Internet Archive 用户的“凌晨两点剧场（2am theater）”双片连映清单——那位用户按汽车影院风格编排了完整节目时段，甚至保留了小卖部中场插播片——看完立刻想为它专门建一个频道。最能解释它为何击中人心的评论指出：点播流媒体带有一种“异步时间性（asynchronous temporality）”，会留下一丝隐约的孤独感——此刻没有任何人和你看着同一块画面。定时播出的电视节目曾是一种限制，但也恰恰让它成了一种共享体验。

这里有两个合理的质疑。它直接从 archive.org 拉流，这意味着一旦某个频道走红，就相当于在给这家非营利机构的带宽做压力测试，而没人问过 Internet Archive 愿不愿意当 CDN。显而易见的解法是采用类似 PeerTube 的分片共享机制，评论区也确实有人提出了这一点。此外，维护者尚未上线倍速播放控制，而这正是直播式流媒体最实际需要的功能之一。

## Tim O'Reilly：硅谷已从创造价值转向榨取价值 — 788 点

**788 点** · 438 条评论 · [oreilly.com](https://www.oreilly.com/radar/what-happened-to-silicon-valley/) · [HN 讨论](https://news.ycombinator.com/item?id=50602947)

这是一篇主题演讲实录，也是今天整张榜单上最有分量的一篇内容。O'Reilly 从自身经历讲起——40 年前仅凭 $500 起家、没有拿任何风投创立公司，1993 年推出首个 Web 门户兼首个广告支持网站 GNN——并回顾了塑造公司发展的两条原则：“通过传播创新者的知识来改变世界”，以及“创造多于索取的价值”。

随后是数据。Hal Varian 曾告诉他，Google 搜索结果页中只有约 6% 带有商业变现元素；其余 94% 都由自然搜索提供服务，这构成了所创造价值超出所攫取价值的盈余。而如今亚马逊的搜索页会塞入 16 条广告和 4 条自然结果。Google 在移动端把自然结果大幅推向页面下方，AI Mode 更是直接给出内容本身，而不再把用户导向创作内容的网站。他认为，这种榨取并非源于某个反派作祟——而是机器按既定设计运转的结果，他援引了弗里德曼（Friedman）1970 年那句“企业的社会责任就是增加利润”作为目标函数被设定的时刻，并借用 Charlie Stross 的“慢速 AI（slow AI）”来比喻公司法人本身。

他在分析上的核心贡献，是将经济租（economic rent）区分为两类。“水涨船高式租金（Rising-tide rents）”：因周边生态改善而获得的不劳而获的增值，他并不认为这有何可耻，且政府科研拨款与贷款担保也助力创造了这种收益。“强盗大亨式租金（Robber-baron rents）”：凭借权力不对称所攫取的高于竞争性水平的超额收益。他论证道，从前者滑向后者几乎是技术商业周期的一条铁律——一旦增长放缓，在位巨头便不再靠创新赚取超额利润，转而动用市场支配力来维持利润。Doctorow 给这一结果起的名字叫“垃圾化（enshittification）”。

这篇长文真正立得住的论点，在于他指出 AI 直接跳过了“好”的阶段。它从一开始就是垃圾化的：一方面是因为千亿美元级别的资本根本等不及一门生意自然长成，另一方面是因为训练数据本身就是对公共知识公地的圈占——用 Michael Barbaro 的话说，这是“AI 的原罪”。而且 AI 打破旧契约的方式是以往的 Web 从未有过的：Google 在最好的年代里有 94% 的时候是把你导流到别处去；AI 则是用直接的答案取代了导流。

他开出的药方是机制设计（mechanism design）——Hurwicz 所说的“逆向博弈论”，即从期望结果倒推出能促成该结果的规则。他举了两个例子：Unix 是一个无人刻意按机制设计却天然生效的体系，而 MCP 则是意外改变了 AI 市场结构、做了 Windows 和 iOS 都没做到的事。市面上出现 6 种相互竞争的智能体支付协议，说明行业仍处于探索期。不过，文中最让各大模型实验室刺耳的一句话是：他把“诸如砸下数百万美元算力去攻克高知名度数学难题之类的公关噱头，或是大肆渲染自家产品的网络安全风险、同时宣称只有自己最新最强的模型才是唯一解药”列为旨在维系赢者通吃格局的机制。

## 这份本地 AI 入门指南，本质上成了二手硬件讨论帖 — 720 点

**720 点** · 290 条评论 · [gpupartner.com](https://www.gpupartner.com/blog/beginners-guide-local-ai-inkling-qwen-unsloth) · [HN 讨论](https://news.ycombinator.com/item?id=50603845)

这篇博文作为操作指南本身中规中矩：在 Windows 上安装 Unsloth Desktop，下载一个能塞进你显存的量化模型，设置上下文长度，打开局域网访问让全家人都能用——不算下载时间，10 到 15 分钟就能搞定。不过文章是在一张 32GB 的 RTX 5090 上写的，这暴露了问题所在。文章的前提立得住——对于日常任务来说，云服务商如今已沦为标准化水电煤式的公用事业，“latest”版本质量悄然缩水，成本也在不断膨胀。真正出问题的是其中的硬件建议。

评论区以最实用的方式把这套硬件建议拆了个底朝天。根本没人需要花 $5,000 买显卡：花 $600 买一台配 64GB 内存的 Dell T5820，再加一张 $250 的二手 16GB Tesla P100，总价不到一千美元就能以约 30 token/秒的速度跑起一个相当能打的 27B 级别模型。eBay 上卖 $300 的 P40 拥有 24GB GDDR5 显存，在 llama.cpp 下跑 Qwen 3.8 27B 能达到 14 token/秒——“绝不仅仅是个玩具”。一张 12GB 显存的 RX 6700 XT，把 MoE 层卸载到系统内存里，带着 128k 上下文和 Flash Attention 跑同一个模型能飙到 40 token/秒。

最精彩的一条评论直接纠正了一个范畴错误：指南声称你需要一台带 GPU 的 Windows PC，这完全不是事实——评论区好几个人都在用二手企业级设备跑模型，其中一位用的是 8GB T1000 搭配支持 AVX-512 的 CPU。另一句坦诚的评价点出了我们所处的阶段：“这正处于本地 AI 的等离子电视阶段。早期、笨重、溢价高昂。”那位评论者估计，再过五年，绝大多数实用 AI 都会跑在你自己的机器上，云端只留下少数超级大脑。评论区里没人对此表示异议。

## 奥杜邦协会的《GTA 6》鸟类图鉴是本周最佳游戏评论 — 627 点

**627 点** · 360 条评论 · [audubon.org](https://www.audubon.org/magazine/birds-of-gta-6-field-guide-vice-city-wildlife) · [HN 讨论](https://news.ycombinator.com/item?id=50602843)

美国国家奥杜邦协会（National Audubon Society）派人带着清单走了一趟 Leonida 并写下鸟类观察记录，这要么是今年最精致的借势品牌内容营销，要么是一次货真价实的鸟类学科普，且二者兼得。关键细节在于：游戏里收录了佛罗里达灌丛鸦（Florida scrub jay），这是该州唯一的特有鸟类，而一位在佛罗里达步道 Ocala 段见过这种鸟的评论者证实游戏里的行为还原得相当准确——“带有一点鸦科动物特有的机灵劲儿”。

真正的批评锋芒都在评论区里。一位已经通关主线的人认为，尽管游戏“在传统沙盒要素上倾注了近乎偏执的细节”，它骨子里依然是以剧情为核心而非以沙盒为核心，并猜测很可能是两支团队共同开发而叙事团队占了上风。另一位玩家则唯独对海鸥起飞的动作感到别扭——过于千篇一律、过于迅猛，“像开了开关一样”——并由此引出《侏罗纪公园》的典故：没人见过恐龙怎么动，所以只要有分量感和吼声就能糊弄过去；但每个人都见过海鸥，于是动画表现恰恰成了写实画质拉高而非拉低评判标准的唯一环节。

然后还有一条评论提到自己悬停在一片沼泽上空，眼睁睁看着一只大脚怪啃食一头鹿。这就是这款游戏。鸟是真的，其余全都很佛罗里达。

## XNU Linux：在原版 Linux 内核中运行 macOS 用户态 — 572 点

**572 点** · 237 条评论 · [github.com](https://github.com/AFK-surf/xnulinux) · [HN 讨论](https://news.ycombinator.com/item?id=50607261)

这个项目在技术上相当离谱，而它的 README 在解释实现方式时也少见地坦诚。`xnulinux` 直接用苹果公开的源码构建 XNU，并将其作为内核模块（`xnu.ko`）加载到未经修改的 arm64 Linux 内核中。没有虚拟化管理程序（hypervisor）。XNU 直接驱动 CPU 和 MMU，因此 macOS 进程与 Linux 进程原生共享同一组核心并行运转，而 Linux 则通过第二个模块 `fki.ko` 向 XNU 借出内存、定时器、文件、网络和 GPU 资源。

演示效果如下：在一套原版 Ubuntu 内核上，执行 `insmod xnu.ko` 即可把苹果官方安装器制作的 macOS 27 系统盘一路启动到桌面——包括 loginwindow、WindowServer、Dock、Finder、Safari 和 Chrome。截图左侧展示着运行 `sw_vers` 与 launchd 的 macOS，画面中还开着一个从该 macOS 内部 SSH 连回底层 Linux 的会话。它也能在配备 4 个 CPU、8GiB 内存、采用 CPU 渲染的裸金属 DGX Spark 上跑起来。

评论区更尖锐的问题是：为什么要走这条路，而不是直接虚拟化？其中一个答案就藏在架构设计里：与 Windows 和 Linux 不同，macOS 并没有稳定的系统调用（syscall）接口，因此二进制文件链接的是与内核同步发布的系统库——这意味着它的用户态具备一种系统调用 ABI 所不具备的可移植性。也有人指出了工程体面之外的怪异之处：每个被托管的 CPU 本质上都是一个绑定在核心上的 Linux 内核线程，从外部看很像一套多走了几步弯路的虚拟机。两种说法可以同时成立。这是一个刚好能启动出可用桌面的研究性产物，而达到这种野心量级的项目如今已成常态，这件事本身就足以说明问题。

## LeCun 指责 Amodei 企图将开源模型定为非法，以稳固自身控制权 — 521 点

**521 点** · 266 条评论 · [x.com](https://twitter.com/ylecun/status/2124550037912920090) · [HN 讨论](https://news.ycombinator.com/item?id=50615308)

这条帖文只有四句话：Dario 从 GPT-2 时代起的那套说辞向来都是大肆渲染危险，好让开源模型被列为非法、从而保住自己的控制权；他当年离开 OpenAI 就是因为自己拿不到控制权；这就好比奥斯曼帝国为维持教义垄断而禁止阿拉伯语印刷术；这是“一种新形式的中世纪蒙昧主义”。LeCun 并非中立旁观者——他执掌 AMI Labs，过去两年一直主张末日叙事本质上是一种营销话术——但他这番指控的实质内容是可以核查的，而评论区也完成得不错。

最有分量的评论来自一位在监管领域工作的人士，他表示目前正在形成的共识是：既然管不住“子弹”，那就管住“枪”——要求 AMD 和 Nvidia 推送微码更新以限制消费级 GPU 的 LLM 能力、对私人持有的算力实行登记制度，或对超过一定阈值的算力持有者实施许可审批。这并非假想场景，而是起草规则的人正在实际讨论的方案，这也解释了为什么围绕开放权重（open-weights）的博弈绝非口舌之争。

其余讨论则沿着熟悉且无益的路径分化，有一位评论者精准点破了分歧所在：AI 风险其实分两种——工具滥用，以及失控——开源模型会降低第一种风险，同时放大第二种风险。双方各说各话、鸡同鸭讲，其实各自回答的根本是两个不同的问题。几乎所有人都勉强承认的一点是，Hugging Face 事件已经证明：没有开源模型，就无从防御前沿闭源模型——这条支持开放权重的理由，根本不需要去揣测任何人的动机。

## Arm 律师关停一家文档镜像站，而该文档本身采用 BSD 许可 — 505 点

**505 点** · 100 条评论 · [arm.jonpalmisc.com](https://arm.jonpalmisc.com/) · [HN 讨论](https://news.ycombinator.com/item?id=50617499)

Jon Palmiscno 维护的 AArch64 参考站——一个支持搜索、响应飞快的 Arm 指令集与系统寄存器文档镜像——将于 2026 年 12 月 4 日关停。站顶横幅言辞直白：“Arm 的律师已通知我撤下该网站，否则将面临法律诉讼。”维护者在评论区补充了原因：Arm 称他托管这些文档构成了对其商标和知识产权的使用，而他坦言若要绕开这些又想保持网站实用性几乎难以做到。社区里有人提议提供镜像、律师援助以及剥离 Arm 知识产权的源码分支；他正在考虑这三种方案。Internet Archive 已经完成了存档抓取。

评论区的质疑切中要害。Arm 官方本就公开发布过机器可读的架构规范，手里存有多个版本的评论者指出，其开源打包版本采用的是类 BSD 许可——也就是说，Arm 事实上已经以宽松许可公开发布过的文档，如今却被以商标权（而非强得多的版权）为由强行下架。有人指出斯坦福大学托管的同类站点至今仍在提供完全相同的内容，但没人能解释为什么那边被容忍而这边却遭封杀。

一位观察了 Arm 五年的评论者给出了更宏观的解读：这家公司在架构和底层细节上正变得越来越封闭，很可能是为了拖慢 RISC-V 的步伐。但这完全找错了方向。看这个网站的人，正是那些为 Arm 硬件编写编译器、模拟器、JIT 和虚拟化管理程序的开发者——他们构成了 Arm 所依赖的价值链。为了保护一个商标而让他们的参考资料变得脆弱不堪，无异于向自己的生态征税。

## 老栋古拉沙海之下，“耶稣大教堂”重见天日 — 351 点

**351 点** · 131 条评论 · [apnews.com](https://apnews.com/article/sudan-antiquities-nubia-cathedral-1b16f67da881ee5592de4481ee55c527) · [HN 讨论](https://news.ycombinator.com/item?id=50547698)

美联社（AP）页面对所有自动化抓取均返回 403，因此本节内容取材自华沙大学自己的新闻稿——评论者指出美联社的报道正源自于此。由波兰地中海考古中心的 Artur Obłuski 领衔、与苏丹国家文物与博物馆管理局合作的苏丹–波兰联合考古队，在基督教王国马库里亚（Makuria）的都城老栋古拉（Old Dongola），发掘出了“耶稣大教堂（Great Church of Jesus）”的更多建筑遗存。该建筑最早于 2021 年被确认。本季发掘中，他们找到了入口阶梯、加固半圆形后殿的扶壁，并首次触及大教堂的原始地面。

它的体量本身就是新闻：宽 47 米，长约 57 米，估算高 21 米，阶梯周围的墙体留存高度仍达约 11 米。正如 Obłuski 所言，它比白宫还要大，而考古队目前仅在一处位置挖到了原始地面。奇特的制约因素恰恰在于它的保存完好程度——这座建筑实在太完整了，导致低成本发掘根本无从下手，因为要触及地面就必须穿过屹立不倒的砌体向下深挖 11 米。考古队还预计，此前一直被视为栋古拉主教座堂的那座城墙外教堂，其历史地位将被重新改写。

去评论区看看美联社电讯稿不会告诉你的背景：波兰考古学家在努比亚遗址已经耕耘了 60 年，法拉斯大教堂（Faras Cathedral）的壁画正是 1960 年代在阿斯旺大坝蓄水淹没前抢救出来的，如今藏于华沙；而眼下的发掘工作，正发生在地球上规模最大的难民危机风暴眼中的国家。一位妻子一家逃离苏丹的评论者感慨，考古工作竟然还能推进下去，这本身就令他震惊不已。同样令人警醒的是：评论区查阅苏丹基督教现状时发现，在 2025 年一份全球对基督徒最危险地区榜单中，该国高居第五。

## John Baez 解读 Masullo 的真正命题：核心是一条迹公式 — 302 点

**302 点** · 279 条评论 · [johncarlosbaez.wordpress.com](https://johncarlosbaez.wordpress.com/2026/11/22/masullo-on-the-riemann-hypothesis/) · [HN 讨论](https://news.ycombinator.com/item?id=50598441)

11 月 20 日出现了两份黎曼猜想证明尝试。一份出自 Levent Alpöge，主要以 1,700 万行 Lean 代码的形式存在。另一份则是 Alessandro Masullo 长达 940 页的手稿《素数的乐章》（The Music of the Primes），由 Ravi Vakil 代为发布。Baez 的贡献在于做了别人没做的事：向非数论专家解释清楚第二份手稿到底在讲什么——同时预先声明自己并非数论学者，可能会犯下严重错误。

核心思路如下：zeta 函数的对数导数在每一个零点处都有一个单极点，因此显式公式将对素数的求和与对零点的求和联系在一起——每一个零点都会为素数分布贡献一道振荡波，这便是“乐章”的由来。Masullo 的路径是为该对数导数构造了一条新的迹公式（trace formula），且该公式在临界线右侧明显不存在极点。迹公式正是 Selberg 的经典套路：让谱侧（特征值）等于几何侧（表现得像素数的闭测地线），Baez 一路从矩阵恒等式讲到 Weil 1952 年的正定性判别准则，再到 Connes。

而且这还不仅仅是黎曼猜想本身。Alpöge 和 Masullo 二人瞄准的都是广义黎曼猜想（GRH），Masullo 甚至走得更远，推广到了任意数域上一般 Hecke 特征的 L-函数——一旦成立，将直接推导出数论与计算复杂度领域的海量结论。

但 Baez 不会告诉你、而评论区会补上的事实是：Masullo 手稿的 Lean 形式化移植版本已经列出一份包含数百条目的公开勘误表；其中一位参与贡献的数学家提醒说这并非致命漏洞的证据——许多只是细枝末节且已修复——但也有评论者断言这份手稿恐怕已无可挽回。与此同时，当初贴出公告的 Vakil 如今表示自己其实尚未通读该文档，而唯一公开为其背书的资深数学家 Brian Conrad 也对《科学美国人》（Scientific American）表示，论文仍需“大幅修改”。进度仪表盘不等于证明。只要有一个漏洞，全盘皆休。

## 一款独立 Mac 应用从所有欧盟 App Store 下架，苹果拒不说明原因 — 298 点

**298 点** · 56 条评论 · [github.com](https://github.com/glushchenko/fsnotes/discussions/2056) · [HN 讨论](https://news.ycombinator.com/item?id=50616933)

Oleksandr Glushchenko 维护面向 macOS 和 iOS 的开源笔记应用 FSNotes 已有九年。几周前，他没有收到 10 月份的分成打款。随后，这款应用在没有任何解释的情况下从所有欧洲区 App Store 下架。他先后于 11 月 5 日（工单 23353628）和 11 月 17 日（工单 23573022）提交了支持工单，均未收到任何回复。他早已补全欧盟《数字服务法案》（DSA）合规信息，提交了乌克兰工商注册文件，本人是在乌克兰依法纳税的注册个体经营者。

他的公开信提出了一个克制而合理的要求：找个人审核一下文件、说明限制原因，并给他一次修正的机会。与此同时，应用的 App Store 榜单排名与搜索权重正在流失，而他指出，即便应用恢复上架，排名也不会回来——九年积累的可发现性就此一次性清零。这款应用在 GitHub 上依然免费且开源，但“没有收入来源，像这样的独立项目将极难维系”。

评论区一边倒地站在他这边，但更有价值的观察在结构层面：这恰恰就是《数字服务法案》原本旨在解决的失效模式。一名商户在没有任何理由说明的情况下被平台清退，且两份工单历经 18 天无人理睬，法案中的通知与申诉条款原本正是为此而设。要么这套流程本身有效但苹果那边有人在打瞌睡，要么文件已被驳回而苹果懒得敲出一句拒绝理由。以应用商店作为分发渠道，意味着一个客服队列就能抹掉一门生意，而店主唯一的求助渠道，竟是一篇能顶上 HN 首页的 GitHub 讨论帖。

## Google 自家员工呼吁公司不要切断学校对 Search 的访问权限 — 284 点

**284 点** · 229 条评论 · [motherjones.com](https://www.motherjones.com/politics/2026/11/google-alphabet-union-school-ai-protest-gemini-workers-petition/) · [HN 讨论](https://news.ycombinator.com/item?id=50577901)

Google 在美国大选日当天宣布——所有人都注意到了这个时间节点——自明年起，凡是关闭其 Gemini 课堂工具的学校，都将失去对 Google Search 的访问权限。目前已有数百名员工签署了由 Alphabet Workers Union 发起的请愿书（该工会代表着母公司超过 1,000 名员工），要求 Sundar Pichai、教育业务副总裁 Chris Phillips 及搜索业务副总裁 Elizabeth Reid 撤回这一决定。

请愿书的论点才真正值得 Google 警惕：“对不愿使用 AI 的学校切断 Search 访问权限，无助于说服我们的用户，反而更有可能迫使他们彻底弃用所有 Google 产品。”这不是道德抗议，而是客户流失预测。美国最大的三个学区——纽约、洛杉矶、芝加哥——已经在讨论替代搜索引擎。七座城市爆发了抗议活动，文章配图说明里写着孩子们举着“A.I. Gets an F”的标语牌。

有两个细节尤为关键。绝大多数 Google 员工在公告发布前根本不知道这项决定——一位教育部门的工程师直接证实了这一点。而管理层仅确认收到了请愿信，并未回应任何具体诉求。工程师们的反问是整篇报道中最锋利的一击：“如果这项技术真的如他们所想的那样有用且令人向往，那他们为什么不信任我们按自己的意愿去选择使用它？”一家必须靠捆绑 Search 才能强推 Gemini 普及率的公司，已经用行动说明了它自己认为自家的 AI 单卖值多少钱。

## Pete Warden：本地 AI 已经够好，但没人愿意推广它，因为没法按量收费 — 273 点

**273 点** · 253 条评论 · [thedataexchange.media](https://thedataexchange.media/pete-warden-moonshine/) · [HN 讨论](https://news.ycombinator.com/item?id=50561508)

这是 Ben Lorica 对 Moonshine Voice 联合创始人 Pete Warden 的访谈，其中最犀利的论断聚焦于激励机制而非技术能力。本地模型只落后商业前沿模型几个月，在易用性上也总是会稍微慢半拍——但真正的差距在于市场营销，因为“靠本地模型非常难赚钱”。如果在拥有订阅收入的 SaaS 服务和完全跑在别人笔记本电脑上、从不连接你服务器的软件之间二选一，每家公司都会选择订阅制。于是绝大多数人从未听说过好用的本地模型，整个肉眼可见的 AI 市场仿佛就只剩下网页上的一个输入框。

Warden 给出了一句颇具实操感的评价：Ollama 就像是 AI 领域的“Linux 桌面”——每年都号称是它的一年，而人们在真正用上之后，依然会惊喜于它的上手之直接以及模型效果之出色。他还指出了据称令 Anthropic 感到担忧的趋势：用户正转向规模更小、专用化的模型，而不再一味选用市面上最大、最昂贵的旗舰模型。

访谈的其余部分围绕语音与硬件展开：语音能否成为真正的主流交互界面（延迟决定一切——只要超过几百毫秒，人们就会停止对它说话）、专用语音模型与端到端语音模型之争、浏览器内推理，以及以高带宽闪存替代以 GPU 为中心的推理架构。Lorica 向他抛出的核心问题——“本地 AI 能在知识工作上取代云端模型吗？”——得到的回答正如标题所言：对于越来越多的任务来说，答案是肯定的；障碍在于分发渠道，而非模型能力。

## GL.iNet 的远程管理服务遭利用，被用于向路由器推送恶意软件 — 265 点

**265 点** · 124 条评论 · [gl-inet.com](https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20) · [HN 讨论](https://news.ycombinator.com/item?id=50604988)

这份公告篇幅不长，难得的是表述相当具体：GL.iNet 发现部分连接至其远程管理服务 GoodCloud 的路由器与 KVM 设备存在未授权访问；有未授权方利用该服务中的漏洞，在其中部分设备上安装了恶意软件。公司已于 11 月 20 日封堵了已识别的攻击路径，并发布了安全固件，用于禁用已知恶意软件并清除相关文件与痕迹。CVE 报告已提交，编号尚待分配。事发四天后，仍未公布 CVSS 评分向量，也没有 CVE 编号。

这家公司的措辞显得谨慎而坦诚，而非回避责任：收到通知、看到更新提示，或在下载列表中看到自己的型号，“并不意味着你的设备遭到了入侵”。此次事件波及的是连接至 GoodCloud 的设备，而仅仅存在连接本身并不构成遭袭证据。公告里还附有一张对照表，列明了各种情况及各自对应的含义。

有两点值得记住。第一，尽快更新固件——此次是远程管理基础设施本身沦为投递通道，这对路由器而言是最糟糕的事态形态。第二，架构层面的批评几乎不言自明：一家小厂商为了图方便而提供的功能，对每台受管设备保持一条持久化的出站通道，等于为一款用户买来专门用于掌控自身网络的产品埋下了一个集中式单点故障。这份公告作为危机公关还算体面，但它对当初导致此事发生的架构设计决策只字未提。

## Kagi Mail 开启公测，年费 $99 — 233 点

**233 点** · 180 条评论 · [blog.kagi.com](https://blog.kagi.com/kagi-mail-public-beta) · [HN 讨论](https://news.ycombinator.com/item?id=50615481)

Kagi 的卖点在于连续性：如果你已经用 Kagi 替代了 Google Search、用 Orion 替代了 Chrome，那么收件箱就是你手里最后一个还带着 Google 印记的东西。Kagi Mail 是一项托管邮件服务，支持 @kagimail.com 邮箱地址或绑定自有域名，底层基于 Stalwart 构建，支持 IMAP、JMAP 与 CalDAV，因此任何兼容客户端都能直接使用。提供 60 天试用，之后每年 $99，包含在 Kagi Ultimate 套餐内，其中的 AI 功能从你现有的配额中扣除。

评论区的反应比 Kagi 平时习惯看到的负面得多，而且批评非常具体，并非出于意识形态抵触。Fastmail 用户指出，Fastmail 不仅够用而且好用，年费仅 $60，拥有数十年的稳定运营记录和克制稳健的迭代节奏。好几个人提到，他们真正希望 Kagi 推进的两件事——更好的搜索产品和更好的浏览器——迟迟没有明显进步，公司却分心推出了一项重叠的新服务。而最一针见血的批评是：电子邮件是你整个线上身份的账号找回网关，因此小众服务商必须具备与之匹配的安全团队，而公告页面对加密只字未提。

最后这项遗漏才是实质性的批评所在。哪怕并不完美的端到端加密也能换来实实在在的保障——攻破服务商的攻击者不会顺手直接拿走你的全部邮件存档。Kagi 对“为什么还需要另一个邮箱服务”的回答是“技术应该做好分内之事，然后退居幕后”，这作为产品哲学固然不错，却根本不是对安全问题的回答。此外，它的定价是 $99 对标 Fastmail 的 $60，且把 AI 当作差异化卖点，而那些愿意为 Kagi 搜索付费的评论者明确表示，他们并不打算把自己的邮件交给云端模型处理。

## Gentoo 安全负责人：如今的漏洞报告永无止境 — 212 点

**212 点** · 119 条评论 · [blogs.gentoo.org](https://blogs.gentoo.org/mgorny/2026/10/27/the-next-circle-of-security-hell/) · [HN 讨论](https://news.ycombinator.com/item?id=50610334)

这是 Michał Górny 对他 2021 年那篇《现代打包者的安全噩梦》的续篇，而结论是情况变得更糟了。漏洞报告正以前所未有的速度涌来，但真正要命的不是报告本身，而是筛选与分诊（triage）。“如今是个人连同他的聊天机器人都能自称安全研究员。”由于 AI 垃圾报告（slop）泛滥，漏洞赏金项目大多已被关停，可大家依然在源源不断地提交报告。即便剔除掉彻头彻尾的无效报告，剩下的也必须逐一评估可利用性，提交的补丁还得验证其正确性以及是否引入回归问题。

他很坦诚地表示，自己无法判断软件本身是否真的变得更不安全了。他很想把锅甩给企业界、营销驱动的开发模式、Rust 把“安全”窄化为内存安全的叙事，或者 AI 垃圾内容——但他说实话是自己也不知道，而且这其实偏离了重点。真正的重点是处于依赖树最底端维护者的工作负荷：上游悬而未决的任何问题，到了你这里都会变成你所维护软件包里的薄弱环节。

最令人不安的细节是他亲口承认的做法：他一直在做毫无实际改动的空版本号递增（meaningless version bumps），只为了让自己的软件包不被标记为“过时”。这招确实管用——能安抚用户的焦虑——但它同时稀释了版本号的信号价值，因为一次版本号升级如今本该意味着“我们检查过这个包了”，可实际上可能什么都没动过。有评论者问这样做算不算坏事，而这个问题没有好答案：另一种选择，就是永远免费替所有人扛下这些摩擦成本。

评论区还纠正了一个值得注意的叙事倾向：有人指出漏洞数量本身未必增加了，增加的只是我们发现和报告漏洞的能力；并列举过去 30 天里关键基础设施——PHP、Brotli、nginx、Java、Ruby——接连爆出 6 起备受瞩目的内存安全漏洞，这足以有力反驳把“编译器强制的内存安全”当成终点线的论调。

## Nespresso 内部备忘录：每颗胶囊少放点咖啡粉 — 208 点

**208 点** · 248 条评论 · [alvinbunk.wordpress.com](https://alvinbunk.wordpress.com/2026/11/01/nespresso-project-olympus/) · [HN 讨论](https://news.ycombinator.com/item?id=50605479)

Alvin Bunk 公开了这份内部文件。“Project Olympus”是一项针对部分 Vertuo 系列咖啡的配方优化计划，于 2026 年第一至第三季度陆续推开；Nespresso 在文件中称，研磨与烘焙工艺的进步使其得以在“每颗胶囊使用略少一点的咖啡粉”的同时，保持相同的风味、杯量、咖啡因含量与品质标准。第一波涉及 6 个 SKU——Double Espresso Scuro、Chiaro 与 Dolce、Fortado、Orafio、Ristretto Intenso——第二波再涵盖 8 个 SKU，包括 Melozio、Stormio、Odacio 以及 Master Origin 哥斯达黎加和哥伦比亚款。

让它成为一则新闻而非普通新闻稿的，是随附的内部问答口径（Q&A）。文件指示员工，如果顾客察觉胶囊变轻了该如何回应：强调品质与满意度，强调风味和体验没有任何改变，并声明此次调整“体现的是工艺创新，而非价值缩水”。最后这半句，正是公司亲自教给自家员工的标准话术。在 Reddit 上出现帖文质疑 Nespresso 是否偷偷更改配方后，Bunk 于 9 月 5 日前后以吹哨人身份公开了这些材料。

从咖啡科学的角度应当公允看待：配方优化确实存在，萃取涉及诸多变量——烘焙度、研磨粗细、压力、时间、水量——因此用更少的咖啡粉实现更高的萃取率是一个正当的工程目标，而雀巢（Nestlé）拥有比任何对手都雄厚的资源去攻关这件事。但从经济学角度也同样一目了然：咖啡粉是一颗胶囊中压倒性的核心投入成本，据报道每颗胶囊装粉约 5 克（相比之下大多数人在家做意式浓缩要用 16 克），而在每天数百万颗胶囊的体量上，哪怕省下 1 克也是一个惊人的数字。这两件事同时成立，也正解释了为什么“而非价值缩水”这几个字在这份备忘录里承担了如此沉重的公关任务。

## Fast-Anything：别全用 Rust 重写，只重写那关键的 5% — 206 点

**206 点** · 170 条评论 · [github.com](https://github.com/EL4CTEO/fast-anything) · [HN 讨论](https://news.ycombinator.com/item?id=50596155)

这款工具会对运行中的应用进行性能剖析——支持 Python、Node、TypeScript、Ruby、Java、Kotlin、Go、PHP、C、C++、C#、R——按耗时乘以可移植性对函数排序，让你的编程智能体只把热点函数移植成单函数 Rust crate，记录多达 500 次真实调用，在移植版的 release 构建上逐一重放每一次记录的调用以证明输出结果完全一致，最后在一个可按字节完全回退的单一标记块后面完成替换。`fast-anything go --agent claude -- python app.py`。一条命令，可逆回滚，还附带交替运行原版与移植版的基准测试对比。

它的前提很合理：把整个应用用 Rust 重写往往耗时数月，带来动辄几分钟的编译时间和数 GB 的 `target/` 目录，而绝大多数运行耗时本来就集中在寥寥几个函数里。通过重放进行验证这一步，是其中最有意思的设计决策，因为正是它让智能体编写的代码变得真正“可审查”——你不用逐行去读移植后的代码，只需要确认它完全复现了录制下来的行为。

不过，评论区的怀疑态度也言之有理。一位评论者的经验是：能用这种方式隔离出来的瓶颈往往只是低垂的果实，很快就会优化完，而真正的性能开销“就像沙子一样撒满整个系统，每个角落都漏掉一点点”。另一位则指出，用 Rust 重写买来的不只是速度——Python 或 Ruby 应用里跑得快的部分本来就是 C 扩展，而这些地方恰恰也是最容易出漏洞的部分，语言级重写其实是把信任边界整个挪了位置。而对这一命题最有力度的反驳在于：重写带来的绝大多数提速，源于事后诸葛亮式的更优架构决策，而不是换了编程语言——这意味着带着性能意识用同一种语言重写，同样能拿到大部分收益。这话没错，只是这种做法可没法打包成一个 CLI 工具来推销。

## 其余上榜新报道

- **[实时显示公交、飞机和船只的微缩版旧金山](https://smallsf.com/)** ([367 点](https://news.ycombinator.com/item?id=50603589), 111 条评论) — 一幅手绘风格的旧金山等距地图，展示真实公交位置、模拟街道车流以及海湾上的船只。整个页面基于源自 OpenStreetMap 的城市数据构建在单个 `canvas` 绘制循环之上；令人印象深刻的是，它在手机上也能流畅加载并维持稳定帧率。
- **[在浏览器中用单张 A4 纸制作 8 页小志（Zine）](https://krthr.co/paper-folds-and-whats-new-in-fanzines-app/)** ([322 点](https://news.ycombinator.com/item?id=50559719), 71 条评论) — 把顶行需要倒置打印的折页排版自动化了。你只需按正立方向排版各页，导出时工具会自动将顶行旋转 180° 并生成 300 DPI 的 PDF，全程不离开浏览器。促成这篇博文的更新修复了页面配对逻辑：侧边栏如今会将缩略图按真实的跨页分组，因为原先工整的两栏网格并不符合折叠小册子的实际阅读顺序。
- **[假设别人对你的博客文章并不感兴趣](https://danielsada.tech/blog/assume-people-are-not-interested-in-your-blog-post/)** ([311 点](https://news.ycombinator.com/item?id=50603143), 149 条评论) — 一分钟，一个观点：开篇直接说明文章写给谁看，好让不相关的读者直接离开。Sada 举的例子是 Snowflake 的邮件礼仪——第一行往往写着：“如果你不开发这部分代码，现在就可以停止阅读了。”中肯的建议，而且篇幅恰好控制在其所倡导的长度内。
- **[Masullo 手稿 Lean 形式化进度图](https://claude.ai/artifact/CtQyX8qfYAF822bgHJHHE3)** ([255 点](https://news.ycombinator.com/item?id=50605045), 191 条评论) — 一个用于追踪移植进度的 Claude artifact；评论区最有价值的一条留言来自参与其中的一位数学家：不要把数百条勘误视为失败的证明，其中大多数只是小问题且很多已经修复，但进度条本身同样不能证明论证严谨无误。只要有一个漏洞就够了。
- **[开放社交网络联盟（Open Social Web Alliance）](https://osw-alliance.net/en/)** ([252 点](https://news.ycombinator.com/item?id=50600511), 240 条评论) — 一份政策文件及 2028 年愿景：届时超过 1 亿欧洲人将在 ActivityPub、AT Protocol 与 Matrix 之间使用可互操作的社交网络，就像电子邮件一样：一个账号、自有内容、任意客户端。评论区的批评指出，这份文件把终点描绘得美轮美奂，却对如何完成过渡只字未提。
- **[是的，1,700 万行 Lean 代码确实多得惊人](https://micjm.com/blog/yes-17m-lines-of-lean-is-a-lot/)** ([248 点](https://news.ycombinator.com/item?id=50607668), 315 条评论) — 终于有人不再空口争论，而是实际做了统计。在 mathlib 收录的著名定理中，有 259 条拥有 Lean 证明，没有一条接近 1,700 万行。Reservoir 的 938 个软件包则是另一番景象：一项进行中的有限单群分类定理（CFSG）AI 证明高达 8,800 万行，LeanBridge 为 3,600 万行（其中 98% 是自动生成的数据库检查），而 Anthropic 的费马大定理（FLT）证明达到 2,700 万行——大约是其所基于的 6 万行人类 FLT 项目的 450×。
- **[Nospeaker — 让你的触控板开口说话](https://github.com/os6/nospeaker)** ([235 点](https://news.ycombinator.com/item?id=50610318), 141 条评论) — MacBook 触控板没有扬声器，只有一颗轻敲玻璃的触觉马达。以高达每秒 4,000 次的频率驱动它，就能发出人耳可听见的声音。把 Mac 静音、放在桌面上、运行一行命令，它就能连续“说话”90 秒。在物理上毫无实际用处，却是今天首页上最精彩的演示。
- **[BepiColombo 抵达水星](https://www.theguardian.com/science/2026/nov/20/spacecraft-mercury-second-ever-mission-orbit-bepicolombo)** ([234 点](https://news.ycombinator.com/item?id=50587439), 74 条评论) — 历经八年飞行后，ESA/JAXA 联合任务的双轨道器成为人类历史上第二个进入水星轨道的探测器。一次异常阻止了完整的入轨点火，导致最终轨道比原计划更差；燃料耗尽前大约还能运行三年，正如一位科学家所说：“遗憾的是，它们回不来了。”最精彩的一条评论来自一位航天记者的自白：他此前完全不知道还有一项非 NASA 主导的水星任务已经飞了八年。
- **[DeFlock America 的 Facebook 群组遭封禁](https://www.facebook.com/shugvermonte/posts/the-deflock-america-group-with-over-840k-members-has-been-suspended-by-meta-what/10165140280736049/)** ([205 点](https://news.ycombinator.com/item?id=50607498), 74 条评论) — Meta 将这个拥有 840,000 名成员、用于标注车牌识别摄像头位置的群组判定为“危险组织”。评论区没人掌握触发封禁的确凿证据；最主流的猜测是某家声誉管理供应商发起了付费批量举报——这种手段成本低廉、操作标准，且从外部根本无法证伪。

## 仍在榜上的热门报道

在今天全部 124 篇报道中，有 92 篇在过去四个晚间已被收录。除非表格单元格另有注明，此前数据均取自 11 月 22 日的盘点；标注 11 月 21 日的条目，则是前一日盘点未能触及的报道。

| 报道标题 | 上期记录 | 11月23日 |
| --- | --- | --- |
| [Levent Alpöge claims proof of the Generalized Riemann Hypothesis](https://alpo.ge/remark.pdf) | 2,899 (11-22) | 2,920 (+21) |
| [Hurried Announcement: Alessandro Masullo GRH](https://math216.wordpress.com/2026/11/20/hurried-announcement-alessandro-masullo-grh/) | 2,445 (11-22) | 2,450 (+5) |
| [Unauthenticated remote code execution in Nginx](https://www.wiz.io/blog/nginx-http2-rce-vulnerabilities) | 1,516 (11-22) | 1,517 (+1) |
| [Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/) | 1,446 (11-22) | 1,473 (+27) |
| [Pill to treat pancreatic cancer hailed as 'biggest breakthrough in decades'](https://www.theguardian.com/society/2026/nov/20/pill-pancreatic-cancer-breakthrough-daraxonrasib) | 1,307 (11-22) | 1,379 (+72) |
| [Toyota, Nissan, and Honda to standardize parts to lower costs](https://www.caranddriver.com/news/a74490092/toyota-nissan-honda-standardize-parts-lower-costs/) | 1,095 (11-22) | 1,369 (+274) |
| [Lean verification of the Riemann Hypothesis](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) | 1,197 (11-22) | 1,237 (+40) |
| [Anthropic’s Nasdaq debut](https://www.reuters.com/business/finance/anthropics-historic-debut-put-ais-promise-peril-wall-st-test-2026-11-19/) | 1,140 (11-22) | 1,144 (+4) |
| [Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) | 1,066 (11-22) | 1,070 (+4) |
| [87% of the Anthropic power will come from gas and 11% from coal in 2028](https://betterdatacenterproject.com/2026/11/16/how-ai-is-powered-a-breakdown-of-byop-and-grid-power/) | 742 (11-22) | 1,021 (+279) |
| [Quad9's withdrawal from France: A canary in the coal mine](https://blog.cloudflare.com/quad9-withdrawal-from-france/) | 908 (11-22) | 909 (+1) |
| [Pancreatic cancer halted by virus injection in three patients](https://www.newscientist.com/article/2528235-pancreatic-cancer-halted-by-virus-injection-in-three-patients/) | 888 (11-22) | 889 (+1) |
| [We need smart people who give a shit](https://violetpixel.com/blog/2026-11-17-we-need-smart-people-who-give-a-shit/) | 833 (11-21) | 840 (+7) |
| [I'll never buy Framework hardware again](https://poolp.org/posts/2026-11-20/ill-never-buy-framework-hardware-again/) | 831 (11-22) | 834 (+3) |
| [AI is killing All About Berlin](https://nicolasbouliane.com/blog/death-by-ai) | 820 (11-22) | 821 (+1) |
| [Slopstrap – Make your site look hastily vibecoded](https://slopstrap.mikelacher.com/) | 761 (11-22) | 801 (+40) |
| [Inside Deutsche Bank](https://www.inside-db.com/) | 783 (11-21) | 786 (+3) |
| [Ask HN: I have been unemployed for 2y. 15 years of experience, US](https://news.ycombinator.com/item?id=50583761) | 718 (11-22) | 738 (+20) |
| [If you can't explain something in simple terms, you don't understand it (2017)](https://kottke.org/17/06/if-you-cant-explain-something-in-simple-terms-you-dont-understand-it) | 693 (11-21) | 717 (+24) |
| [How the European Commission rolled out Matrix to more than 40k staff](https://element.io/blog/how-the-european-commission-rolled-out-matrix-to-more-than-40-000-staff/) | 715 (11-21) | 717 (+2) |
| [Detonating a pile of lead azide](https://www.science.org/content/blog-post/detonating-huge-pile-lead-azide-really) | 691 (11-22) | 713 (+22) |
| [Google's AI answers reducing search traffic by 40%](https://revscope.co/blog/search-seo-geo-2026/) | 712 (11-21) | 713 (+1) |
| [UK government forced to admit it issued Apple a secret encryption order](https://macanorak.com/uk-government-forced-to-admit-it-issued-apple-a-secret-encryption-order/) | 691 (11-21) | 694 (+3) |
| [My monitor was cutting my download speed by 75%](https://blog.tymscar.com/posts/studiodisplayethernet/) | 676 (11-22) | 693 (+17) |
| [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/) | 344 (11-22) | 686 (+342) |
| [Frostbite: A new CPU architecture discovered, designed and verified by AI](https://architectlabs.com/blog/frostbite) | 675 (11-22) | 683 (+8) |
| [DNS resolvers are the wrong place to fight piracy](https://techstackups.com/articles/quad9-leaves-france-dns-blocking/) | 682 (11-21) | 683 (+1) |
| [We promoted developers into architects without informing them](https://manidoraisamy.com/developer-to-architect.html) | 609 (11-22) | 618 (+9) |
| [Fuck Your AI Safeguards](https://ounapuu.ee/posts/2026/11/19/unsafeguards/) | 616 (11-22) | 618 (+2) |
| [Sandwich Simulator](https://stulle.app/) | 527 (11-22) | 607 (+80) |
| [Seven new models at scalable price-performance](https://microsoft.ai/news/microsoft-ignite-2026/) | 603 (11-21) | 606 (+3) |
| [Inkling-2-Mini in 5.4 GB Memory](https://github.com/ShinMegamiBoson/lookatmyquant) | 560 (11-22) | 595 (+35) |
| [Why there are still no non-WebKit browsers on iOS](https://blog.mozilla.org/en/mozilla/internet-policy/apple-ios-browser-engine-rules/) | 580 (11-22) | 593 (+13) |
| [Restricting AI agents in mobile operating systems platforms from capturing data](https://signal.org/blog/protecting-your-privacy/) | 569 (11-21) | 581 (+12) |
| [Claude solves two open problems in the physics of black holes](https://www.anthropic.com/research/claude-black-hole-physics) | 566 (11-21) | 579 (+13) |
| [Carnival Cruises emits ten times more sulphur oxide than all of Europe's cars](https://ecohustler.com/article/one-corporation-to-pollute-them-all/) | 558 (11-22) | 561 (+3) |
| [Unforced Navier-Stokes Singularity and the Generalized Riemann Hypothesis](https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/) | 547 (11-22) | 550 (+3) |
| [Nasdaq erases all 2026 gains as AI sell-off dampens Anthropic's second day](https://www.theguardian.com/business/2026/nov/20/global-stock-markets-slump-anthropic-ipo-ai-sell-off) | 525 (11-22) | 530 (+5) |
| [ID.me terms required for IRS sign-in](https://consumerrights.wiki/w/ID.me_terms_required_for_IRS_sign-in) | 510 (11-21) | 510 (+0) |
| [Google is pushing OEMs against GrapheneOS and bootloader unlocking](https://grapheneos.social/@GrapheneOS/117645038299496084) | 508 (11-22) | 508 (+0) |
| [AI agents ask better questions than KPMG accountants in audit trial](https://europeanbusinessmagazine.com/ai-agents-better-questions-kpmg/) | 499 (11-21) | 502 (+3) |
| [Language Models Can Rewrite Their Own Weights](https://arxiv.org/abs/2611.21885) | 490 (11-22) | 493 (+3) |
| [Microsoft's ONNX Runtime has disappeared from GitHub](https://github.com/microsoft/onnxruntime) | 469 (11-22) | 469 (+0) |
| [Someone reported java4shell bug in September 2026](https://github.com/openjdk/jdk/pull/32781) | 461 (11-22) | 462 (+1) |
| ["I can tell you wrote this yourself"](https://em-online.bearblog.dev/i-can-tell-you-wrote-this-yourself/) | 425 (11-21) | 430 (+5) |
| [Everything you need to survive and rebuild society](https://lastbook.org/) | 426 (11-22) | 430 (+4) |
| [Anthropic prices initial public offering](https://www.anthropic.com/news/anthropic-prices-initial-public-offering) | 422 (11-22) | 423 (+1) |
| [15M web servers on one VM – smoltcp, DPDK, AF_XDP](https://kapteko.com/15-million-webservers/) | 405 (11-21) | 412 (+7) |
| [Getting the mind to steer the body to steer you](https://notnottalmud.substack.com/p/getting-the-mind-to-steer-the-body) | 390 (11-22) | 410 (+20) |
| [Ruby2ßhell: Pre-authentication RCE on stock Rails](https://verialabs.com/ruby2shell/) | 404 (11-21) | 408 (+4) |
| [If you stop writing code, you also get worse at reviewing it](https://cekrem.github.io/posts/if-you-stop-writing-code-you-also-get-worse-at-reviewing-it/) | 396 (11-22) | 402 (+6) |
| [PostgreSQL 19](https://www.postgresql.org/docs/release/19.0/) | 398 (11-22) | 399 (+1) |
| [NINLIVE: The Nine Inch Nails live archive](https://ninlive.com/) | 378 (11-22) | 382 (+4) |
| [OpenSSL: Buffer overflow in EVP_EncodeBlock()](https://github.com/openssl/openssl/pull/33652) | 367 (11-21) | 376 (+9) |
| [The stochastic parrots have apparently proved the Riemann Hypothesis](https://scottaaronson.blog/?p=10344) | 355 (11-22) | 359 (+4) |
| [Show HN: I built a game where you are an LLM's subagent](https://github.com/gulivan/worker755) | 223 (11-22) | 356 (+133) |
| [The 98% Slot Machine: How Paid Advertising Became an Extractive Machine](https://globalcommercegraph.com/writing/the-ninety-eight-percent-slot-machine) | 341 (11-21) | 343 (+2) |
| [Multiple vulnerabilities in Regexp and String case conversion](https://www.ruby-lang.org/en/news/2026/11/18/multiple-vulnerabilities-in-regexp-and-string/) | 342 (11-21) | 343 (+1) |
| [Do not buy RAM, compress](https://curiousbits.nl/blog/do-not-buy-ram-compress/) | 340 (11-22) | 342 (+2) |
| [Harvard researchers find AI coding agents shifted the bottleneck to code review](https://complexdiscovery.com/harvard-researchers-find-ai-coding-agents-shifted-the-bottleneck-to-code-review/) | 331 (11-22) | 331 (+0) |
| [Codeberg.org Not Reachable](https://social.anoxinon.de/@codebergstatus/117636437840688845) | 329 (11-21) | 330 (+1) |
| [SSD prices may begin to decline in the latter half of 2027](https://www.drivevault.io/blog/when-will-hard-drive-prices-come-down.html) | 324 (11-21) | 327 (+3) |
| [Finite-time blow-up for the Navier–Stokes equations](https://github.com/tristanbuckmaster/navier-stokes/) | 324 (11-22) | 325 (+1) |
| [Energy-Based Reasoners: 385x more efficient inference](https://energy-based-reasoners.github.io/) | 317 (11-21) | 317 (+0) |
| [LLMs can read and write executables byte by byte from a hex dump](https://sgiannopoulos.github.io/blog/machine-code-programming/) | 309 (11-22) | 316 (+7) |
| [LLM assisted reverse engineering](https://www.slowchronicle.com/posts/llm-assisted-reverse-engineering) | 315 (11-21) | 316 (+1) |
| [FFmpeg 9.1 'Gauss'](https://ffmpeg.org/download.html#release_9.1) | 313 (11-22) | 315 (+2) |
| [US SEC's Nvidia probe is examining potential accounting issues](https://www.marketscreener.com/news/us-sec-s-nvidia-probe-is-examining-potential-accounting-issues-sources-say-ce785ed3dd8ff627) | 306 (11-22) | 307 (+1) |
| [The Cambridge Dictionary has named 'human' as the Word of the Year](https://www.cam.ac.uk/news/cambridge-dictionary-reveals-word-of-the-year-2026) | 304 (11-21) | 305 (+1) |
| [Nintendo takes Picofly firmware down from GitHub](https://www.youtube.com/watch?v=-TLCGUpoD6c) | 304 (11-21) | 304 (+0) |
| [What's New in PHP 8.6](https://www.php.net/releases/8.6/en.php) | 294 (11-21) | 294 (+0) |
| [Genie 4 is now available](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/) | 293 (11-21) | 294 (+1) |
| [Data Processing Incidents on Inference Providers](https://openrouter.ai/blog/announcements/data-processing-incidents-on-inference-providers/) | 270 (11-22) | 293 (+23) |
| [Why is Gemini 4 Carbon taking so long?](https://kernel.dev/blog/why-is-gemini-4-carbon-taking-so-long/) | 285 (11-21) | 287 (+2) |
| [DreamCoder: coding harness and IDE from the author of Mastering Emacs](https://www.masteringemacs.org/article/announcing-dreamcoder) | 269 (11-21) | 286 (+17) |
| [Distributed, high-performance blob storage on SQLite](https://zerodha.tech/blog/high-performance-distributed-blob-storage/) | 286 (11-21) | 286 (+0) |
| [Archive Team is archiving the Apple Support Community](https://wiki.archiveteam.org/index.php/Apple_Discussions) | 268 (11-21) | 268 (+0) |
| [GnuPG Security Advisory for GPGME](https://lists.gnupg.org/pipermail/gnupg-announce/2026q4/000517.html) | 264 (11-22) | 265 (+1) |
| [Advice for the next 100 Rust GUIs](https://linebender.org/blog/next-100-guis/) | 247 (11-22) | 261 (+14) |
| [Backblaze Notice at Collection and Privacy Policy](https://www.backblaze.com/company/policy/privacy) | 251 (11-22) | 254 (+3) |
| [DaisyRose-27B](https://www.radixark.com/blog/daisyrose-27b) | 251 (11-21) | 252 (+1) |
| [Show HN: ExitPath – Open-source ways out of Slack, Notion and friends](https://exitpath-ruddy.vercel.app/) | 251 (11-21) | 251 (+0) |
| [Show HN: Take Voyager 1 apart, down to a single memory chip](https://rshekhar.com/voyager/) | 238 (11-22) | 240 (+2) |
| [Show HN: Cornhole News – A Hacker News inspired site for news](https://cornholenews.news) | 237 (11-22) | 237 (+0) |
| [Show HN: Tinnitus frequency finder and audio notch tool](https://trynotched.com/find) | 212 (11-21) | 235 (+23) |
| [Leonida – PC Recompilation of the Xbox Version of GTA 6](https://github.com/ItsNotRexed/Leonida) | 207 (11-22) | 233 (+26) |
| [The Making of Oxygene](https://jeanmicheljarre.com/aaa/the-making-of-oxygene) | 216 (11-21) | 231 (+15) |
| [Advancing chip design with OpenAI models](https://openai.com/index/advancing-chip-design-with-our-models/) | 224 (11-21) | 225 (+1) |
| [Re: Riemann](https://borretti.me/article/re-riemann) | 216 (11-22) | 219 (+3) |
| [Jujutsu Primer](https://ethanlowman.com/posts/jj-primer/) | 209 (11-22) | 210 (+1) |
| [Clojure will affect the way you think about programming (2017)](https://eli.thegreenplace.net/2017/clojure-the-perfect-language-to-expand-your-brain/) | 205 (11-22) | 209 (+4) |
| [F-22 Next-Generation micro–Data Transfer Cartridge](https://sam.gov/workspace/contract/opp/8948e8601e964c6aba9c801eee16b1be/view) | 205 (11-22) | 205 (+0) |

## 主线脉络

今天的主轴是制度失灵。Nvidia 董事会解雇了 CEO，又在 11 天后听取美国政府意见并盯着股价走势让其复职——与此同时，董事会自己的调查和 SEC 的调查仍在继续。Google 员工发起请愿，请求公司不要切断学校对 Search 的访问权限。Arm 的律师向一个个人维护的文档站点发出律师函。苹果将一款运营了九年的应用从整片大陆下架，并对两份支持工单不予理睬。在每一起事件中，正式程序都存在，但最终拍板的却是程序之外的东西：股价、政府、法务部门的风险偏好，以及一个从不回复的客服队列。O'Reilly 的演讲为这一切提供了理论注脚——当目标函数被设定为某种而非你真正想要的结果时，系统内部的每个人最终都会被激励着走向同一个结局，而这甚至无关个人善恶。

第二条主线，是“尝试”的成本已然坍塌，而产出的结果显得颇为奇特。Ladybird 靠把智能体指向失败的测试用例，在 Web Test Platform 上反超了 Safari Technology Preview。智谱发布了一款循环 Transformer，但据其自己评论区的技术分析，它更像是由预训练检查点转换而来，而非从零按该架构训练。`fast-anything` 之所以能存在，是因为如今智能体已经可以把单个热点函数移植成 Rust，并通过重放来证明行为等价性。有人直接在原版 Linux 内核里跑起了 macOS 用户态。还有一份黎曼猜想证明以 1,700 万行 Lean 代码的形式横空出世，而今天另一篇文章拿它与整个领域做了横向对比：人类证明的 259 条著名定理无一接近这个体量，而 Anthropic 的费马大定理（FLT）证明长度是人类原项目的 450 倍。瓶颈已经从“产出工作”转移到了“评估工作”——这恰恰正是 Gentoo 安全负责人面对排山倒海、根本无暇分诊的漏洞报告时发出的抱怨。

第三条主线，则从 O'Reilly 的长文笔直连向四篇关于“对同一件东西换套方式定价”的独立报道。Nespresso 的内部备忘录称减少咖啡粉用量是“工艺创新，而非价值缩水”，而且明确写出来要求员工当面说给顾客听。Kagi 在 Fastmail 只收 $60 的情况下，对自家尚未提及加密机制的邮件服务开出每年 $99 的价格。Google 准备不惜向学校断供 Search，以此强推 Gemini 的采用率。而 Nvidia 股价凭借一项公司治理决定先跌去三分之一，又在 11 天后原路涨回。价值创造与价值榨取，在同一天的首页上，跨四个不同行业，接连上演了四次。这种榨取既不隐晦，也毫不遮掩。它就明晃晃地写在新闻稿里。
