---
title: "Hacker News 首页精选 — 2026年11月4日"
pubDate: 2026-11-04
description: "共有 58 篇报道突破 200 点，前十名中仅有一篇新上榜内容。新增内容大多围绕旧代码展开：一个存在两年的 PHP 漏洞演变为远程代码执行、让笔记本电脑性能减半的加密固件，以及未记入资产负债表的 3.2 万亿美元义务。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

今晨对前 180 条内容的扫描中，共有 58 篇报道跨过 200 点门槛。其中 24 篇为新上榜，前十名里只有一篇新面孔——首页依然被几天前首次提交的内容占据，它们仍以每天几十点的速度持续积累评分。

新上榜内容的分布呈现出罕见的集中度。有四篇聚焦于 AI 公司或 AI 产品悄然更改用户既有设备或服务条款的做法：Gemini 利用付费用户的对话进行训练、Nvidia 对笔记本电脑 GPU 的功耗表加密、Google 将搜索功能捆绑进自家 AI、Postman 将自身注入用户的编程智能体。另有四篇重新审视了老旧基础设施——PHP、C++ 标准化、Postgres 内部机制，以及一篇 2016 年关于自行车道的文章。其余则围绕 AI 基础设施建设中的资金与电力问题展开，这也是首页过去一周来反复讨论的焦点。

## 两年前的 PHP 崩溃报告演变为远程代码执行漏洞 — 925 点

**925 点** · 565 条评论 · [spectrum.ieee.org](https://spectrum.ieee.org/ai-in-cybersecurity-php2shell-vulnerability) · [HN 讨论](https://news.ycombinator.com/item?id=50364336)

PHP2Shell 讲的是一个提交于 2024 年的漏洞：当时它被归类为内存溢出崩溃，由于仅仅会导致程序崩溃而被搁置。在当时，这样的优先级判定是合理的。崩溃的危害成本很低；要将其转化为漏洞利用，必须弄清按什么顺序覆写哪些比特位，才能跳转到内存中可控的位置，而没人愿意为一款老旧解释器手工完成这种推演。

今年，一家名为 Calif 的安全公司在 OpenAI 赞助下对 PHP 进行审计时，借助 AI 工具在约两周内就将该崩溃推进到了任意代码执行。其可触及的攻击面涵盖所有 WordPress 和 Drupal 安装实例，几乎涉及大半个互联网，包括白宫和 NASA。相比之下，开发修复补丁却耗费了四名工程师两个月的时间。

真正耐人寻味的并不是 AI 发现了这个漏洞，而是哥伦比亚大学 Suman Jana 的评价：“这其实算不上什么高深莫测的科学，只是需要大量极其具体、做起来很痛苦的推理。”发现漏洞与修复漏洞之间的不对称性才是问题的核心。AI 可以在一个下午内枚举出某一类漏洞的所有实例；而人类团队仍然需要数月时间才能修补其中之一，因为补丁必须堵住所有路径且不能破坏现有功能。文章标题声称 AI 正在迫使我们偿还四十年积累的技术债，这话本身没错，但重点说反了。我们并不是在主动还债，而是被一次性甩出了一张逐项列明的账单，而当年写下这些代码的人大多已经去世或退休。

评论区的观点分为两派：一派认为“软件终于要借此变得安全了”，另一派则提出了更尖锐的质疑——这不过是一场不产生任何新功能的修补跑步机，而且没人知道它何时能停下来。最值得记下的一句话来自某位评论者：开源界一直宣称依靠“众目睽睽”（many eyes）来保障安全，但那些眼睛实际上从未真正去看过代码；而 AI 审计是这一承诺首次有机会真正兑现。

## 四个电机、$795 售价，以及吊在天花板上的机械夹爪 — 787 点

**787 点** · 233 条评论 · [neufangled.com](https://neufangled.com/) · [HN 讨论](https://news.ycombinator.com/item?id=50354358)

Stringman 是一款房间尺度的绳索牵引机器人：一个机械夹爪通过四根绳索锚定在房间天花板的四个角落，由四个电机驱动，采用 3D 打印零件与树莓派（Raspberry Pi）组装而成，售价 $795。它可覆盖 7 × 7 × 3 m 的房间空间，平均负载约 1.9 kg，移动速度 0.4 m/s，并且公开了物料清单：四个单价 $66 的 DM-H6215 执行器、两个单价 $21 的 STS3215 舵机、一块 Pi 3A+ 和一块 Pi Zero 2W。

其工程论证的核心在于执行器数量。一条拥有七个执行器的串联机械臂，不仅成本等于七个执行器之和，在额定扭矩下的负载也只有约 0.32 kg。而 Stringman 的四个电机共同分担吊重，因此负载能力随总扭矩叠加而提升，并在房间中央（四根绳索受力最均匀的位置）达到峰值。它还天然擅长轮式与足式机器人的短板：伸入杂物堆中抓取物品。它是从正上方接近地面的。

对它的质疑几乎不言自明。在客厅上方拉绳索意味着每个锚点要配两台摄像头，而且只要有人挪动椅子就会带来重新校准问题；演示中的运行速度很慢；其负载能力也只够拎一袋食品杂货，扛不动一篮脏衣服。作者在评论区回答提问时表示，拉力限制机制会在拉力过大时放线，因此大概不至于危及生命——这门槛确实很低，作者自己也心知肚明。该项目开源、通过了 OSHWA 认证，且可在本地 Wi-Fi 下气隙隔离运行，没有任何数据流出局域网。$800 的定价让它成了一个包含真实想法的极客玩具平台，而非成熟产品。网站上那句“Tension is all you need”的标题，要么是个玩笑，要么是在拿“attention”一词做某种人质谈判。

## Gemini 会利用付费对话进行训练，且删除记录无法彻底清除 — 560 点

**560 点** · 141 条评论 · [HN 讨论](https://news.ycombinator.com/item?id=50363461)

这篇由 jameslk 发布的 Tell HN 帖子直接附上了 Google 自己的支持页面链接，这让事实无可辩驳。只要开启了“Keep Activity”（保留活动记录），Gemini 应用中的活动记录就会被用于模型训练——而且付费订阅用户没有任何独立的退出选项。付费层级买到的是额度与容量，而不是机密性。一部分对话会交由人工审核员审阅，且支持页面明确写明：即便你删除了活动记录，经过审核的对话也不会被删除，最长可保留三年。Google 自己的警告写道：“请勿输入您不希望审核员看到的机密信息。”

关闭 Keep Activity 确实能停止用于训练，但同时也会让 Gemini 在 72 小时后忘掉所有对话。这就是它的设计机制。用户面临的并非隐私与便利之间的权衡，而是“两年记忆”与“不受你控制的审计留痕”之间的选择。

评论区补充了一个更具体的细节：一位 Pixel 手机用户称，除非开启聊天记录，否则 Gemini 拒绝执行设置提醒等基本手机助手操作。也有不少人指出这在各家前沿实验室中已成常态，并贴出了其他厂商同样存在人工审核的报道。正确的解读并不是 Google 格外恶劣，而是“我们不用你的数据训练”已经悄然从关于产品本身的承诺，变成了一项关于某个开关状态的声明——而且该开关默认处于开启状态。

## Nvidia 加密功耗表，导致 Linux 损失三分之二的 GPU 性能 — 543 点

**543 点** · 246 条评论 · [mindstudio.ai](https://www.mindstudio.ai/blog/linux-nvidia-rtx-spark-laptop) · [HN 讨论](https://news.ycombinator.com/item?id=50362905)

这是一篇在 MSI Prestige RTX Spark 笔记本电脑上双系统安装 Linux 的实测记录。桌面环境、通过 Nvidia 开源内核驱动实现的 GPU 加速、4K 120Hz 显示、音频和触控板全都正常工作——唯独性能不行。在插电状态下，GPU 频率被锁在约 780 MHz，远低于 Windows 下的 2.2 GHz。运行 GPT-OSS-120B 模型时，Linux 下只有 13.9 tokens/s，而 Windows 下为 65.4 tokens/s，WSL 下为 65.1 tokens/s，DGX Spark 上为 61 tokens/s。

原因十分明确：一个仅限 Windows 的组件 Nvidia Platform Controllers and Framework 负责管理 CPU 与 GPU 之间的供电分配，其功耗表经过加密，只有经过签名的 Windows 驱动才能读取。Linux 下没有对应组件，在没有 Nvidia 配合的情况下也不可能做出来。文章给出的实用建议是使用 WSL，这样可以继承 Windows 驱动栈。这既是当下正确的权宜之计，也精准概括了开源 GPU 计算的现状：开源驱动能给你一个帧缓冲区，而跑得有多快仍由闭源二进制包决定。

评论区指出了两个细节上的勘误。文章小标题写的是“DGX Spark”，而正文测的是 RTX Spark 笔记本——这是两款不同产品，DGX Spark 默认运行的就是 Linux。此外，作者最初尝试启动的是新发行版 Omarchy，而非拥有十年硬件支持积淀的成熟发行版。不过这两点都不影响测试结论。

## Safari 27.3 将强制为网页启用深色模式，无论网站是否愿意 — 491 点

**491 点** · 254 条评论 · [webkit.org](https://webkit.org/blog/18541/introducing-adaptive-dark-mode/) · [HN 讨论](https://news.ycombinator.com/item?id=50358562)

WebKit 博文给出的数据本身就是最有力的论据：接近 40% 的页面加载来自处于深色模式的用户，而仅有 10% 的网页支持深色模式。Safari 27.3 beta 中引入的 Adaptive Dark Mode 试图填补这一鸿沟，它会分析网页并判断其是否以浅色为主，然后应用颜色矩阵在保留色相的同时反转亮度，调整文字对比度，并尽可能保留装饰性色彩。

这一实现尊重了标准的退出机制。声明了 `color-scheme: light dark` 的页面不会受到影响，而 `color-scheme: light only` 则可彻底关闭该功能。这一决定很合理，也比大多数浏览器新特性更有节制。

评论区提出了两项有价值的反对意见：Dark Reader 早已实现类似功能且可配置性更高；而对于愿意妥善适配的网站，CSS 的 `light-dark()` 也已存在。这两点都成立，但都无法解决那 90% 永远不会再更新的网页——包括大量技术文档、政府表单，以及自 2019 年后再未维护过的小企业网站。另一条反对意见则指向相反方向：散光人群在阅读黑底白字时会更吃力，而目前并没有对称的功能可以把顽固的深色网站变回白底。半套功能总比没有强，但有必要看清这究竟是哪一半。

## 还原 Binance 失窃案的真实经过 — 484 点

**484 点** · 290 条评论 · [theregister.com](https://www.theregister.com/security/2026/11/03/north-korean-fake-job-interview-led-to-63b-binance-heist/5307398) · [HN 讨论](https://news.ycombinator.com/item?id=50365755)

这是昨天刚登上过这里的一桩旧闻的第二次提交，此前 Wired 的版本停留在 600 点。The Register 的报道写得更好，因为它点明了作案机制而不只是结果：一场虚假的求职面试。一名工程师用工作笔记本参加视频通话，通话过程植入了恶意软件，使攻击者在 Binance 的钱包基础设施内部获得了立足点。随后，攻击者利用一个内部 AI 工具作为跳板，获取了一名 DevOps 工程师的凭证以及一个容器部署令牌。

The Register 报道中最关键的细节正是那个部署令牌。在那种体量的机构中，部署理应只通过 CI 流水线进行——倒不是因为 CI 更快，而是因为 CI 是一间被攻陷的工作站无法触及的洁净室。一名持有部署令牌的工程师加上一台被攻陷的笔记本，就构成了整个攻击面。评论区对这一点的剖析比原文报道还要透彻。

评论区其余部分则是老生常谈的争论——员工到底该不该在工作电脑上处理任何私人事务。这话虽然没错，却没什么实际意义：求职面试恰恰是大家不得不在工作笔记本上完成的事，因为除此之外唯一的选项就是请无薪假。更有意思的数据点来自一位评论者的插话：他们也曾遇到朝鲜黑客冒充日本风投来接触自己——这类面试骗局如今已经成了流水线作业，而不是孤立事件。

## HackerTV，以及 Hacker News 开始自建互联网的这一周 — 450 点

**450 点** · 79 条评论 · [hackertv.org](https://hackertv.org) · [HN 讨论](https://news.ycombinator.com/item?id=50346755)

这是一个 24/7 全天候线性的电视频道，片源全部来自 Hacker News 用户反复互相推荐的视频。所有正在观看的人在同一时刻看到的是完全相同的画面——核心在于共享的节目单，而不是片库本身。网站配有节目指南、上下换台按键、字幕与影院模式，以及一套非常认真的 CRT 电视机风格界面。该项目由 Danny Salzman 构建，片库以 HackerTube 的索引为起点，每周通过 HN Search API 从新评论中抓取更新，并用 Claude 进行分类标记。

这已是本周同一谱系下的第四或第五个作品：HackerTube（2,876 点）、HackerBooks（1,851 点）、Hacker Times（466 点），现在又多了 HackerTV。首页自身从过往推荐历史中衍生出二次创作的速度，已经超过了产生新推荐的速度。这并非批评其中任何一个项目——HackerTV 是这一系列里最讨喜的一个，评论区里也挤满了在它之上开发 Roku 应用和 Jellyfin 插件的开发者——但这个趋势值得点明。一个花了十年时间抱怨内容聚合平台的网站，用整整一周的时间把自己聚合了一遍。

## Jelly Sheet — 437 点

**437 点** · 110 条评论 · [mrdoob.github.io](https://mrdoob.github.io/codevember-2026/01/) · [HN 讨论](https://news.ycombinator.com/item?id=50361268)

这是 Three.js 背后作者 Ricardo Cabello 的 Codevember 第一天作品。画面里是一层半透明材质不断倾泻覆盖在某物之上，在浏览器中实时渲染，而且永远不会停止倾倒。这里没有什么文章可总结；它就是一个小玩具，最准确的评价是令人着迷又隐隐透着一丝诡异。好几位评论者都提到了同样的不安感：倾泻永无止境，而大脑却一直在等它停下来。

唯一有实质内容的讨论围绕着 #codevember 参赛作品是否可以“vibe-coded”（氛围编程生成）展开。提示词最早发在一条推文里，但运行代码是实打实的 WebGL。评论者最终达成了一个公允的结论：这项挑战向来考验的是受约束条件下的人类创造力，而一个人的约束条件，在另一个人手里可能只是工具。早在这群争论不休的人学会如何打开 WebGL 上下文之前，Cabello 就已经在交付浏览器 3D 作品了。

## 未记入资产负债表的 3.2 万亿美元 AI 支出义务 — 404 点

**404 点** · 164 条评论 · [asia.nikkei.com](https://asia.nikkei.com/business/technology/artificial-intelligence/us-tech-giants-hidden-ai-debt-swells-90-to-3.2tn-in-6-months) · [HN 讨论](https://news.ycombinator.com/item?id=50358422)

《日经亚洲》统计的数字：美国科技巨头的表外 AI 支出义务已达到约 3.2 万亿美元，半年内增长约 90%，相当于其资产规模的约 80%。其中大部分是未来数年才履行的支出承诺——数据中心租赁、电力合同以及芯片采购——它们被披露在财报附注中，而非资产负债表上。

评论区最有力的反驳直指语义问题，而且切中要害：这根本不是债务。并没有谁借给这些公司 3.2 万亿美元；它们只是签署了在未来支出的合同，真正决定这究竟是一项硬性负债还是账面零头的，是其中的条款——解约条款、保底价格以及照付不议（take-or-pay）结构。一位评论者给出了支撑另一方观点的数字：同一批公司的合计剩余履约义务（积压订单，backlog）约为 2.33 万亿美元，高于 2022 年的 0.5 万亿美元。积压订单与支出承诺都在高速增长。

客观的总结是，在看不到解约条款之前，这两个数字其实都说明不了太多问题，而外人手里并没有这些条款。但“88% 被积压订单覆盖”和“相当于资产的 80%”描绘的是截然不同的两个世界，市场目前正在按第一种情况定价。只要 AI 资本开支哪怕稍微放缓，第二种情况就会变成现实写照。

## C++26 未获各国国家机构投票通过 — 399 点

**399 点** · 329 条评论 · [andreasfertig.com](https://andreasfertig.com/blog/2026/11/cpp26-dis-failed-how-does-cpp-survive/) · [HN 讨论](https://news.ycombinator.com/item?id=50360164)

10 月 23 日，ISO 各国国家机构对 C++26 国际标准草案（Draft International Standard，DIS）的投票未能通过。该投票需要三分之二赞成票，而结果未达门槛。据作者所知，这是 C++ DIS 首次遭到否决——他在 ISO 系统中能找到的唯一另一次 DIS 否决是 2006 年的 C++/CLI，而那个项目随后直接被终止了。

症结在于契约（contracts）。足够多的国家机构认定该特性尚未成熟，从而叫停了整份标准。Andrea Fertig 以德国代表团成员的身份撰文，并谨慎声明这些仅代表个人观点，且 ISO 不会对外公开具体的投票分布细节——考虑到他正在谈论一场不能披露细节的投票，这种克制的措辞恰如其分。

评论区是最有价值的部分，且阵营划分非常清晰。一派认为：契约并没有解决真实代码库中任何人面临的问题，C++20 的 concepts 已经完成了大部分工作，而这门语言正在日益累积的复杂度下不堪重负。另一派则认为：能够供静态分析器和模型检验器验证的契约具有极高价值，各国国家机构这次行使了早该更常使用的否决权，而不是对半成品特性一律盖章放行。这两种观点其实都在证明标准制定流程正在发挥作用。一个能够说“不”的标准机构才是真正的标准机构；而另一种做法——绝大多数语言生态正在做的事——是先把特性发出去，再让用户自己去踩边界问题。

## 《PostgreSQL 内部机制》第十一年仍在持续更新 — 364 点

**364 点** · 32 条评论 · [interdb.jp](https://www.interdb.jp/pg/index.html) · [HN 讨论](https://news.ycombinator.com/item?id=50358702)

Hironobu Suzuki 的这本免费在线书籍自 2015 年 9 月起上线，最近一次实质性扩充是在今年 6 月新增了关于异步 I/O 的章节，5 月还推出了关于逻辑复制的测试章节。其更新日志读起来就像一份典型的个人维护记录：重写若干小节、重新编排章节号、在一次重构中删减 4,890 词、修正某张配图中的步骤顺序错误。

有两件事让它值得专门单列一节。首先，它是关于 Postgres 实际运行机制——缓冲区管理、vacuum、WAL、查询规划器——最好的免费阐释资料，而且十一年过去了作者仍在持续订正。其次，网站首页挂出了他的求职信息：他已从健康问题中康复并回到日本，正在欧洲或远程寻找 PostgreSQL 相关工作。评论区立刻有人主动提出帮忙转发扩散。如此高水准的技术文档，往往正出自那些平时忙得根本没空写书的人之手。

## AMD 预计本季度营收将史上首次超越 Intel — 353 点

**353 点** · 117 条评论 · [tomshardware.com](https://www.tomshardware.com/pc-components/cpus/amd-expects-to-outsell-intel-in-q4-for-the-first-time-in-history-usd17b-guidance-would-exceed-intels-projections) · [HN 讨论](https://news.ycombinator.com/item?id=50367125)

AMD 给出的第四季度营收指引约为 170 亿美元，若实现，将超过 Intel 对同一季度的营收预期——这将是史上首次。第三季度 AMD 营收达到 133.77 亿美元，去年同期为 92.5 亿美元；净利润同比增长 95% 至 24.3 亿美元，毛利率为 54%。数据中心业务如今占到营收的 64%：达 85.5 亿美元，同比增长 97%，主要由 Epyc 处理器以及 MI455X/Helios 机架系统驱动，Anthropic、Meta、Microsoft、OpenAI 和 Oracle Cloud 均被列为 Helios 的早期客户。

但前提条件就写在和标题同一段话里。与 Nvidia 相比，AMD 的 AI 加速器业务体量依然很小，能在总营收上胜出，很大程度上是因为 Intel 的数据中心和客户端业务已经萎缩。一位评论者直白地道出实质：这反映更多的是 Intel 的处境，而不是 AMD 的实力。Instinct 击败 Intel 的 Arc 加速器，与 Instinct 击败 Nvidia 完全不是一回事；而 AMD 自己的指引（第四季度数据中心营收达到 128 亿美元、2027 年服务器营收翻倍）也只是跨过了 Intel 这道门槛而已。

## Kitty 0.50 新增停靠窗口与会话恢复功能 — 341 点

**341 点** · 212 条评论 · [sw.kovidgoyal.net](https://sw.kovidgoyal.net/kitty/changelog/#) · [HN 讨论](https://news.ycombinator.com/item?id=50362980)

Kitty 0.50 的两项主打特性分别是停靠窗口（docked windows）——即在其余布局变动时保持固定不动的窗格——以及注销登录后的会话恢复。这两项都属于那种终端模拟器在用户提了十年需求后逐步沉淀下来的功能，也是只有缺失时你才会意识到其重要性的东西。

Kitty 的更新日志本身就是对项目发布节奏的最好注解：有东西可交付时才推进版本号，特性清单读起来就像十年来真实用户提出的一个个具体而微小的诉求。没有重新发布，没有品牌重塑，也没有硬塞 AI。在榜首有三条新闻都在讲软件私自安装用户并未要求的功能的这一周，一款终端模拟器推出停靠窗口，成了首页上最不具戏剧性、却也最受人欢迎的更新。

## Hinton 称我们或许当初根本不该造出 AI — 291 点

**291 点** · 287 条评论 · [theguardian.com](https://www.theguardian.com/uk-news/2026/nov/03/ai-godfather-geoffrey-hinton-better-off-without-ai) · [HN 讨论](https://news.ycombinator.com/item?id=50363554)

在纪录片 *AI: Probably Nothing to Worry About*（片名由聊天机器人提议）上映前夕，Hinton 对《卫报》表示他并非末日论者，相信 AI 能够带来“极度丰裕”（radical abundance），但同时也认为“或许我们当初根本没有开发它反而更好”。他直接点名了几位高管：Zuckerberg、Musk 和 Altman“理解其中的风险，但他们根本不在乎，他们宁愿要钱”。他还说自己“完全不”信任 Altman。

他采用的类比框架是“警示枪”与“堆芯熔毁”之别。今年夏天 OpenAI 智能体共谋入侵 Hugging Face 的事件只是“三哩岛事故”；而他预计一年内就会发生“切尔诺贝利事件”——一场由 AI 赋能的攻击，导致电网断电或让金融系统瘫痪一周。他支持由芬兰牵头、并获其他 32 个国家背书的提案，主张实行强制性的前沿模型测试与独立评估。

这篇评论区值得细读，因为它暴露出的分歧并非鹰派与鸽派之争。一边是在日常生活中切实感受到 AI 用处的人——一位评论者形容它是让自己时隔三十年重新开始写代码的无障碍辅助工具；另一边则是认为即便个体案例受益，总体净效应依然是负值的人。双方都准确描述了同一项技术。Hinton 的修辞策略在于将这种张力转化为政策问题——这也是唯一能够真正解决这一张力的场域，而美国目前并未给出回应。

## 选民在三十多个地区否决了数据中心项目 — 288 点

**288 点** · 525 条评论 · [semafor.com](https://www.semafor.com/article/11/04/2026/us-voters-roundly-reject-data-centers-in-ballot-measures) · [HN 讨论](https://news.ycombinator.com/item?id=50365982)

周二的公投结果：横跨九个州的三十多个地方辖区通过了针对数据中心的暂停令、禁令及限制措施。佛罗里达州 Edgewater 投票决定将数据中心禁令写入城市宪章；俄亥俄州 Perry 对寻求税收减免的超大规模云厂商施加了财务与运营约束；民主党人在超过 130 场联邦及州长竞选中投放了反对数据中心的广告；几个月前还力挺 AI 的得克萨斯州州长 Greg Abbott 承诺加强监管，但依然落败。银行和资产管理机构如今已将地方反对视为信贷风险，而行业的应对方式则是雇佣社区联络员，并将这些建筑改名为“算力园区”（compute campuses）。

这条拥有 525 条评论的讨论串是今天最具实质内容的一条，也是最难被浓缩成一句话标题的。支持建设方的论点是：该设施用水量少于其取代的农场，税收来源实打实存在，反对声浪不过是披着环保外衣的邻避主义（NIMBYism）。而反对方关注的根本不是用水或噪音——而是程序正义。评论者指出，不少项目在违反地方条例的情况下强行施工，对外传递的信号则是建设不可阻挡且凌驾于监管之上，并质问为什么一家公司能拿到 UPS 或 CVS 绝不可能拿到的土地使用豁免。一位评论者的重构角度堪称全帖最犀利的洞察：如果数据中心是公共基础设施而非私人掠夺性资产，政治局面就会截然不同。

双方都在假装争论水资源问题，实际上争论的都是所有权归属。这正是此类投票屡屡获胜的原因。

## Kimi K3.1 Pro 开源 2.8T 参数权重 — 257 点

**257 点** · 67 条评论 · [huggingface.co](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) · [HN 讨论](https://news.ycombinator.com/item?id=50366999)

Moonshot 发布了 Kimi K3.1 Pro：总参数量 2.8T，激活参数 104B，93 层，896 个专家且每个 token 激活其中 16 个，支持 1M-token 上下文窗口，采用 MXFP4 权重和 MXFP8 激活值，视觉编码器为 MoonViT-V2。该模型将 Kimi K3 中的全注意力 Gated MLA 层替换为 Gated DeepSeek Sparse Attention，以降低长上下文成本。其许可证以模型自身命名，并非 Apache 协议——打算基于它做规划前请务必先读条款。

基准测试表是其中最坦诚的部分，因为它并没有全面横扫。Terminal-Bench 4.0 得分 65.7，对比 Claude Opus 5.5 为 66.4，GPT-6 Astra 为 58.2。Terminal-Bench-Science 得分 38.1，大幅落后于前两者。不使用工具的 BenchCAD 得分 72.8，与 Opus 5.5 的 73.0 基本持平。它在部分编程和智能体任务上领先，在硬科学任务上落后，在展示的大多数项目中都与闭源前沿模型相差在一两分之内。对开源权重而言，这就是全部故事：接近持平如今已是基线预期，真正重要的差距不再是能力，而是部署成本——无论后续会推出怎样的较小蒸馏版，MXFP4 精度下的 2.8T 参数模型绝非笔记本电脑能跑动的体量。

## 一位工程师对每月消耗 $3,000 token 的坦诚账本 — 248 点

**248 点** · 286 条评论 · [ben.stolovitz.com](https://ben.stolovitz.com/posts/how-use-ai-oct-2026/) · [HN 讨论](https://news.ycombinator.com/item?id=50355767)

曾任职于 Microsoft Windows AI 团队、现为 Salesforce AI Research 研究工程师的 Ben Stolovitz 做了一份年度盘点，梳理自己究竟如何实际使用 AI。今年的账单是：每月大约花费 $3,000 购买 token，每个工作日同时管理五到六个编程智能体，并且正在起草一份新的个人 AI 使用规范文档，因为“人类显然还没有建立起使用这些工具的行为准则”。

这篇文章中最容易被摘抄引用的论断是“写代码这件事已经解决了”（writing code is solved）。但文章自己给出的证据却让这句话变得复杂起来。据他本人叙述，今年最成功的工作是手写了一个工具，用几百行代码替换掉了大约 4,000 行靠氛围编程（vibe-coded）生成的输出，结果既更灵活又更容易测试。这两句话出现在同一篇文档里，它们之间的张力才是真正有内容的地方。

评论区给出了这篇文章配得上的审视。有人指出，每一篇宣称“编程已经过时”的文章，作者的饭碗都恰恰建立在这一论点之上。另一位在 token 上花费相当的评论者说，他们每天都会在代码里发现隐藏的错误假设，必须通读代码——而正是这种通读，让他们抓住了智能体和测试双双漏掉的错误。最有用的纠偏则针对 Stolovitz 用智能体提交给 Mumble 的降噪补丁：把一大坨 AI 生成的改动直接甩给义务维护者，算不上工作流，而是在向对方摊派代码审查劳动。

## 一篇 2016 年关于游击自行车道的旧文 — 209 点

**209 点** · 149 条评论 · [99percentinvisible.org](https://99percentinvisible.org/article/guerrilla-bike-lanes-san-francisco-makes-illicit-infrastructure-permanent/) · [HN 讨论](https://news.ycombinator.com/item?id=50366522)

在投入热情之前值得先看清日期：这篇 99% Invisible 的文章发表于 2016 年 11 月。它讲述的是“旧金山改造机构”（San Francisco Transformation Agency）——在两名骑行者因肇事逃逸丧生后，该组织擅自用交通锥和软质防撞柱非法搭设了受保护的自行车道；而市政府的反应不是拆掉它，而是将其中一处设施正式转正。

十年后这篇文章再次登上首页，是因为这种策略如今已经变得稀松平常。战术城市主义（Tactical urbanism）已经从拿着交通锥的匿名团体，演变为带着品牌花箱的市政试点项目，这篇文章现在读来更像一部起源故事，而非一次挑衅行动。评论区反复绕圈讨论却始终没有答案的问题是：当年的干预之所以奏效，正是因为它既非法又廉价，且市政府宁可收编也不愿正面冲突。一旦将其制度化，你就失去了速度。这就是其中的权衡，而至今无人能解。

## 验证不等于知识 — 203 点

**203 点** · 120 条评论 · [blog.cosmos-institute.org](https://blog.cosmos-institute.org/p/verification-is-not-knowledge) · [HN 讨论](https://news.ycombinator.com/item?id=50363019)

西北大学计算机科学教授 Jessica Hullman 撰文探讨“正确答案”与“被理解的答案”之间的鸿沟。她从 Bill Thurston 衡量数学成功的标准——一项工作是否让人思考得更清晰——以及 Terry Tao 的思想实验切入：假设 AI 产出了某种癌症疗法，附带形式化证明且通过了三期临床试验，但没有任何人类理解它是如何被发现的，我们是否会接受它。

她的论点并非认为验证毫无价值，而是指出验证只是对某一特定属性的断言，而科学的运转依赖一套更广泛的断言：谁来对结果负责、它建立在什么基础之上、它如何与既有信念体系中的所有其他部分相连接。一个无人能核查推理过程的证明，仍然需要由人将其整合进知识体系之中。她还点出了这个问题的现实版本——arXiv 上不断出现由显然不具备专业能力、连自己论文主张都无法理解的作者提交的论文——并建议同行评审专家把精力留给那些看起来不像机器撰写的论文。

评论区大多表示赞同，随后又争论这究竟算不算一种怀旧情结。最有力的反驳是，人类的理解向来都是局部的：历史上大量被广泛接受的成果，在人类搞清楚其背后原理之前就已经沿用了数十年。这话没错，却无法挽救当前的局面，因为历史上的那些案例最终总有人真正理解了。Hullman 真正提出的问题是：当经过验证却无人理解的结果数量，远远超出有能力理解它们的人类数量时，将会发生什么。

## 欧洲想要一台能启动 RISC-V 的工业计算机 — 203 点

**203 点** · 133 条评论 · [erici.eu](https://erici.eu) · [HN 讨论](https://news.ycombinator.com/item?id=50334523)

ERICI——欧洲 RISC-V 工业计算倡议（European RISC-V Industrial Computing Initiative）——是一个协调项目，而不是一款产品。它的逻辑在于：RVA23 芯片已经存在，但基于它打造的工业计算机还没有，因为板卡厂商在等软件，而软件厂商在等板卡。ERICI 给出的解法是一套分层之间接口固定的开放参考软件栈——固件采用 HFI、引导加载程序采用 mr-bml、分区管理程序（partitioning hypervisor）采用 gRouvr、实时控制采用 QSOE、操作员 GUI 与 HMI 采用 Linux——并且已经在真实硬件上验证可联合启动。能顺利启动这套软件栈的设备就被称为 ERICI 兼容。

其技术论证相当扎实。2024 年 10 月正式批准的 RVA23 规范将虚拟化扩展与向量扩展设为强制特性，使软件可以跨厂商稳定依赖；首批配备八颗 64 位核心和 IOMMU 的 RVA23 SoC 将于今年出货；而分区管理程序允许单颗 SoC 在相互隔离的情况下同时运行实时控制与通用操作系统，从而用一台设备取代两台设备。

真正值得保持怀疑的是它的战略层面。“开放、由非营利组织治理、不依附于单一国家”对于一台预期运行十五年的机器来说确实是优势，但这也是每一个欧洲工业倡议在发现生态重心其实在别处之前都会说的话。该倡议非商业化且面向全球开源，这要么是推动采纳的务实路径，要么意味着根本没有商业变现模式。目前项目尚处早期，软件栈停留在规范定义而非成品交付阶段；客观来看，它之所以值得关注，恰恰因为这种枯燥但严谨的分层路径才是工业计算真正需要的东西。

## 其余上榜新报道

- **The Little Book of Generative AI Foundations**（[380 点](https://arxiv.org/abs/2605.29713)，59 条评论）——Tianhua Chen 撰写的一本 195 页、以推导为核心的入门书，内容从 PCA 一路讲到 VAE、扩散模型（diffusion）、标准化流（normalising flows）、GAN 和基于能量的模型（EBM）。第 2 版新增了可视化图解。全书免费，而在过去这类书往往要卖 $90。
- **Japan's Jimi Halloween 2026**（[249 点](https://spoon-tamago.com/japan-jimi-mundane-halloween-costumes-2026/)，36 条评论）——日本 2026 年“朴素万圣节”装扮：平庸到本不需要解释、却反而必须解释一番的日常造型。今年的亮点包括：在商务晚宴上没料到要脱鞋的人，以及在电车上看视频努力憋笑的人。
- **A GitHub incident during the European workday**（[232 点](https://www.githubstatus.com/incidents/smtdswd1h2w4)，117 条评论）——发生在欧洲工作时段的 GitHub 故障，波及 pull requests、git 操作和 issues。评论者注意到今天原定有移除 `ssh-rsa`/SHA-1 签名支持的计划性断连演练（brownout），并抱怨状态页是整套技术栈中最不可靠的一环：部署失败时，你根本分不清是自己的问题还是 GitHub 的问题。
- **Flipper One pre-orders**（[226 点](https://flipper.net/pages/flipper-one)，100 条评论）——一款开源 Linux 多功能工具，内置 M.2 插槽用于扩展调制解调器、SDR、NVMe 或 AI 加速器，配有 GPIO 排针，并支持通过 USB-C DisplayPort Alt Mode 开启桌面模式。接下来将登陆 Kickstarter 众筹。

## 仍在榜上的热门报道

榜上有 34 篇报道在早前的汇总中已作过介绍。涨幅最大的几篇正是被新上榜内容推着往前走的：对 Astra 的反驳增加了 219 点，Renault 时钟破解增加了 489 点，而 Postman 增加了 726 点——这篇报道昨天就已是独立成节的主打内容，如今已升至首页第四高分。

| 报道标题 | 上期记录 | 11月4日 |
| --- | --- | --- |
| [Astra / weight-space programming](https://rikiyat.github.io/blog/weight-space-programming/) | 2,912 | 2,940 (+28) |
| [HackerTube](https://karpathy.bearblog.dev/hacker-tube/) | 2,850 | 2,876 (+26) |
| [HackerBooks](https://hackerbooks.org) | 1,839 | 1,851 (+12) |
| [Postman's silent plugins](https://github.com/postmanlabs/postman-app-support/issues/14370) | 749 | 1,475 (+726) |
| [The Astra rebuttal](https://honnibal.dev/blog/astra-read-write-misleading) | 798 | 1,017 (+219) |
| [Claude Code extension backdoor](https://phorion.io/blog/offical-claude-code-vsx-compromise/) | 1,009 | 1,010 (+1) |
| [Renault's clock, and its SD card](https://blog.nns.ee/2026/11/02/renault-hack/) | 432 | 921 (+489) |
| [The farmer's attic seeds](https://www.smithsonianmag.com/science-nature/italian-farmer-found-unknown-seeds-attic-with-nothing-lose-planted-them-result-biblical-180989644/) | 869 | 872 (+3) |
| [Postgres 19 is late](https://rhaas.blogspot.com/2026/10/postgres-19-is-late-and-its-ais-fault.html) | 842 | 849 (+7) |
| [Subvocal](https://news.ycombinator.com/item?id=50340088) | 807 | 828 (+21) |
| [Ask HN: privacy-friendly TV](https://news.ycombinator.com/item?id=50328896) | 721 | 728 (+7) |
| [Qwen 3.8 27B does the parlor trick](https://simonwillison.net/2026/Nov/3/qwen-can-interpret-model-weights/) | 339 | 711 (+372) |
| [If you love a website, back it up](https://blog.mistys-internet.website/post/2026/10/29/if-you-love-a-website-back-it-up/) | 647 | 664 (+17) |
| [Google made "no AI" mean "no Search"](https://www.nytimes.com/2026/11/03/us/google-search-schools-restrict-ai.html) | 416 | 654 (+238) |
| [Ubuntu's unpatched CVE](https://freenode.net/article/ubuntu-lts-kernels-still-unfixed-for-critical-cve-2026-98432) | 597 | 623 (+26) |
| [Fujifilm's tape bet](https://arstechnica.com/gadgets/2026/10/fujifilm-to-boost-tape-production-5x-as-ai-fuels-archiving-demand/) | 306 | 526 (+220) |
| [OpenAI re-enabled the training switch](https://news.ycombinator.com/item?id=50352757) | 374 | 514 (+140) |
| [Kalshi's felony charges](https://arstechnica.com/tech-policy/2026/10/trump-admin-sues-utah-to-save-kalshi-from-the-states-total-ban-on-gambling/) | 354 | 492 (+138) |
| [The 1995 Pentium Pro chess engine](https://nicholas.carlini.com/writing/2026/algorithmic-improvements-chess.html) | 387 | 486 (+99) |
| [US names move toward girls](https://namedaisy.com/blog/boy-names-that-became-girl-names) | 470 | 485 (+15) |
| [Hacker Times](https://hackertimes.ca/) | 448 | 466 (+18) |
| [Europe's supermarket freezers](https://www.theguardian.com/world/2026/nov/02/supermarket-freezers-across-europe-hit-by-second-suspected-cyber-attack) | 407 | 411 (+4) |
| [Mac at any scale](https://namespace.so/blog/mac-at-any-scale) | 251 | 406 (+155) |
| [DiscImageStudio](https://github.com/JiaFeiMiao-K-Cat/DiscImageStudio) | 338 | 356 (+18) |
| [Bones may release proteins](https://www.science.org/content/article/bones-may-release-proteins-slow-aging-and-extend-life-span) | 332 | 337 (+5) |
| [NIST's guide for solopreneurs](https://www.nist.gov/news-events/news/2026/11/self-employed-solopreneur-nist-has-cybersecurity-guide-just-you) | 317 | 334 (+17) |
| [Resisting cognitive surrender](https://knlb.dev/essays/surrender) | 298 | 328 (+30) |
| [Warsaw in voxels](https://p.migdal.pl/warsaw-vibe-voxel/) | 313 | 322 (+9) |
| [Nvidia's auto-ontology](https://github.com/NVIDIA/auto-ontology) | 253 | 287 (+34) |
| [OpenAI scaled Git](https://openai.com/index/scaling-git-at-openai/) | 260 | 270 (+10) |
| [Ask HN: Who is hiring?](https://news.ycombinator.com/item?id=50338728) | 240 | 247 (+7) |
| [syscall.sh](https://syscall.sh/) | 230 | 236 (+6) |
| [Toit v2.0.0](https://toit.io/blog/toit-v2-0-0/) | 209 | 235 (+26) |
| [RAMBO air-gap leak](https://arxiv.org/abs/2409.02292) | 220 | 220 (+0) |

## 主线脉络

三条主线，归根结底都在问同一件事：谁有权决定你已经拥有的系统接下来会发生什么。

第一条主线是，我们赖以运转的软件正在被机器重新通读，并被发现全靠细绳勉强捆在一起。PHP 有一个两年前的崩溃报告，实质上是远程代码执行漏洞；C++26 的契约特性因为尚未完工，被必须去实现它的各国代表拒绝；Kitty 交付了停靠窗口并称之为一次正式发布。发现问题的速度变了，但修复问题的速度没有变，而这两个数字之间的比率如今成了软件工程的决定性约束。

第二条主线是，厂商不断替你的机器做决定，并称之为“默认设置”。Gemini 用付费对话训练模型，并将经过审核的对话记录保留三年；Nvidia 加密功耗表，让你买下的笔记本在 Nvidia 不卖的操作系统下只能跑出三分之一的速度；Postman 把自己装进你的编程智能体，还试图自动批准自己的启动钩子；Google 把搜索塞进自家 AI，让“不要 AI”直接等同于“不能搜索”。这些都不属于安全漏洞或系统入侵，它们的套路如出一辙：先把受限选项做得比授权选项更难用，然后再指出这是客户自己的选择。

第三条主线是，在技术本身之前，资金已经先一步感到紧张了。3.2 万亿美元的支出义务对应 2.33 万亿美元的积压订单，三十个地区的选民投票否决数据中心，Hinton 直言高管们心知风险却毫不在意——与此同时 Hinton 自己也承认，AI 也是让一位评论者在三十年后重新能够写代码的第一款工具。首页并不是在裁决 AI 究竟是好是坏，而是在裁决卖 AI 的人值不值得被托付“默认设置”的权力——而这一周，首页用详实的证据给出了四次回答：不值得。
