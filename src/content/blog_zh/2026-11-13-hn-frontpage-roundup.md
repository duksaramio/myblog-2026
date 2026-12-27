---
title: "Hacker News 首页精选 — 2026年11月13日"
pubDate: 2026-11-13
description: "71 篇报道突破 200 点，其中 40 篇为新上榜内容。Microsoft 365 耗时一整天仍未能恢复服务，Nvidia 内部工程师发起请愿要求召回被董事会解雇的 CEO，Eli Lilly CEO 向 Dario Amodei 表示生物学图谱大部分仍是空白，而一篇 1960 年论文所选定的末日日期则风平浪静地走了过去。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

在前 200 条排名的帖子与过去 40 小时的时间范围扫描中，共有 71 篇报道突破 200 点门槛。其中 42 条投稿未出现在过去五期摘要中；有两条是此前已报道过内容的重新提交，因此净增 40 篇新报道——此外，由于 Microsoft 宕机事件占了三个链接、Claude 故障占了两个链接，实际独立事件数量还要少于 40 起。文末表格列出了 40 条重复上榜条目，页面上另有 4 条缺乏可比历史数据的条目。

今日并无单一主导头条，而这本身就是新闻。Microsoft 的邮件与身份认证基础设施中断了 26 小时，其自身的修复措施也在中途失效；Anthropic 的登录系统几乎在 Microsoft 宕机的同时出现故障。Nvidia 员工联署请愿，要求恢复前一天被董事会免职的 CEO 职务，与此同时，新加坡发表声明指责美国未配合其针对该案核心人物的调查。另一方面，Eli Lilly 首席执行官用三句话回应了业界最昂贵的承诺，而一篇 1960 年论文所选定的末日日期则风平浪静地走了过去。

## Microsoft 365 宕机一整天，状态页面还在喋喋不休 — 1,145 点

**1,145 点** · 966 条评论 · [status.cloud.microsoft](https://status.cloud.microsoft/) · [HN 讨论](https://news.ycombinator.com/item?id=50471731)

**452 点** · 299 条评论 · [twitter.com](https://twitter.com/MSFT365Status/status/2121079061774491735) · [HN 讨论](https://news.ycombinator.com/item?id=50478609)

**281 点** · 176 条评论 · [cnn.com](https://www.cnn.com/2026/11/12/business/live-news/microsoft-global-outage-intl-hnk) · [HN 讨论](https://news.ycombinator.com/item?id=50479098)

美国东部时间周四中午左右，Exchange Online 停止投递邮件。26 小时后，Microsoft 向客户表示服务已“接近正常水平”，根本原因已经解决。在这期间受波及的包括 Outlook、Teams、管理中心，以及——由于所有服务都通过同一套身份认证管道进行鉴权——一长串银行、法院、铁路、医院、政府部门和 AI 公司。

该公司自己公布的时间线是最不体面的部分。周五凌晨，Microsoft 发布公告称，为“提高可维护性”而应用的变更经监控后“确认未按预期生效”，目前正在“确定可在持续流量管理失衡的情况下用于提升容量的替代工作流”。这是一段由六个人撰写、又经四个人审批的公关辞令。翻译成人话就是：补丁没修好问题，负载均衡器依然没有均衡流量，他们现在正在逐一试错。一名评论者在宕机期间转存并还原了状态页面的 RSS 源，因为状态页面本身也不可靠——这大概就是整个行业目前的真实水准。

“流量管理失衡”这个说法值得琢磨。Microsoft 表示故障出于技术原因而非网络攻击，但未给出具体机制。不过，这种失效模式——全球性的身份认证与邮件网络进入无法绕开自身热点节点的死锁状态，前后两次发生，中间还夹着一次失败的修复——正是当系统的控制平面建立在“单区域架构”假设之上时的必然结果。外界流传的经济损失估算约为 70 亿美元的生产力损失，这只是一家智库基于薪资做的算术题，其可信度与同类数字相当，也就是说它仅仅确立了一个数量级，别无他用。

评论区里满是老生常谈：一家没有电子邮件可用的印度银行分行、称“没有备选方案”的英国公务员、因邮件双因素认证（2FA）被锁在远程医疗预约之外的患者。最有价值的观察也是最枯燥的一条：所有受影响方之所以选择这家供应商，恰恰是因为它看起来是安全、稳妥、企业级的选项，而他们花钱购买的冗余，仅仅是同一家公司账户边界内部的冗余。

## Claude 认证服务与 Microsoft 认证同期故障，这恐怕并非巧合 — 473 点

**473 点** · 376 条评论 · [status.claude.com](https://status.claude.com/incidents/nn11wk485zfn) · [HN 讨论](https://news.ycombinator.com/item?id=50481187)

**192 点** · 165 条评论 · [status.claude.com](https://status.claude.com/history) · [HN 讨论](https://news.ycombinator.com/item?id=50481220)

周五 09:58 UTC，Claude.ai、Claude Code、控制台以及 Claude Cowork 全部开始抛出认证错误；修复补丁于 11:05 上线，故障于 11:58 关闭。仅仅两小时便冲上首页前十，因为如今一款智能体编程工具的两小时认证中断，所造成的代价已经超过了 2019 年两小时的邮件中断。

Anthropic 的状态页面仅写着“用户在登录认证 Claude.ai 和 Claude Code 时遇到问题”，别无他言——这要么是坦白自己所知有限，要么是刻意回避提及“Entra”一词。评论者立刻将两者联系起来：Claude 的企业单点登录正是通过 Microsoft 的身份提供商运行的，而 Microsoft 的身份提供商一整天都在流量路由失败中挣扎。目前尚未有人证实这一因果关联，而一条状态页面事故仅凭“疑似依赖关系”便获得 473 点，这本身就说明了问题。

两条评论经受住了推敲。一条说：“取决于你的工作性质，这要么相当于成年人的暴雪停课日，要么是许久以来最大的精神压力。”另一条指出：这类故障规模越大反而越*不*令人恐慌，因为当所有人都受影响时，就没人指望得到解释了。对于如今支撑着软件行业相当比例计费工时的基础设施而言，这绝不是一个健康的均衡状态。

## Nvidia 工程师要求召回他；新加坡称华盛顿未提供协助 — 777 点

**777 点** · 636 条评论 · [wired.com](https://www.wired.com/story/nvidia-employees-petition-for-jensen-huangs-return/) · [HN 讨论](https://news.ycombinator.com/item?id=50477231)

**443 点** · 473 条评论 · [reuters.com](https://www.reuters.com/technology/former-nvidia-ceo-huang-had-relationship-with-second-employee-sources-say-2026-11-12/) · [HN 讨论](https://news.ycombinator.com/item?id=50473190)

**182 点** · 61 条评论 · [nytimes.com](https://www.nytimes.com/2026/11/12/business/nvidia-megaspeed-alice-huang.html) · [HN 讨论](https://news.ycombinator.com/item?id=50471621)

Nvidia 内部意见箱中一篇在辞职消息公布前提交的帖子，如今已累积超过 1,600 条评论，演变成了一份请愿书。“如果你相信公司的使命，就把那位老大请回来，”一名评论者写道。“人非圣贤，孰能无过。Jensen 做了那么多好事，他需要第二次机会，”另一人写道。还有一名员工向全公司发送邮件，要求公开此次离职的透明度。

员工的情绪是真实的，但论据却站不住脚，多位评论者对此毫不留情地指出：一次婚外情或许是失误，但目前曝光的已达三次且还在增加——其中一次对象被美国情报机构据报评估为中国线人，一次是直接下属，周四 Reuters 又披露了另一起——这已经是一种行为模式。董事会成员主要由早期投资人和黄仁勋的长期亲信组成；他们绝不会轻率行事，却在一个上午之内便做出了决定。

后续报道才是真正的核心所在。新加坡政府周四表示，因涉及 Megaspeed 的“潜在虚假申报”，当局曾于 2025 年 6 月至今年 2 月扣留 Alice Huang 的护照，随后在给予严厉警告后将其释放并禁止她再次入境；同时，新加坡曾两次请求美国协助促使 Supermicro 配合调查，但仅得到“有限的信息或协助”。Supermicro 否认 Megaspeed 曾是其客户。这家据称在两年内资产增长 90 倍、且在被出售四天后便成为 Nvidia Cloud Partner 的公司，如今正面临警方的刑事调查，而按新加坡方面的说法，美国并未对此提供协助。

至此，整整一周潜藏在表面之下的出口管制问题终于浮出水面，而这与任何人的婚姻都无关。一名记者在讨论串中提出了那个显而易见的问题：如此规模公司的创始人兼 CEO 是否有竞业禁止协议，还是他完全可以在隔壁另起炉灶？目前尚无答案。蒸发的一万亿美元市值，正是此前无人落笔评估的关键人物风险所付出的代价。

## Rust 1.100 终于稳定了 never 类型 — 866 点

**866 点** · 312 条评论 · [blog.rust-lang.org](https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/) · [HN 讨论](https://news.ycombinator.com/item?id=50472038)

历经十年和五次失败的稳定化尝试后，`!` 终于迎来稳定，可在任意位置命名使用，`Infallible` 成为其类型别名，而 never-to-any 隐式转换也终于实现了人们自 2016 年以来一直靠变通写法模拟的行为。官方博客将此放在开头，因为团队深知这才是头条新闻。

对于一个仅是凑整版本号的发布而言，该版本的其余内容也异常扎实。自定义分配器落地，`DropGuard` 落地。Cargo 现可报告未使用的依赖项，支持设置最低发布时长（即依赖冷却期，避免被篡改的新发布包在上线同一小时内即被拉取），减少了缓存冲突，且 `cargo install` 默认使用 .crate 压缩包内的 lockfile。评论者还补充了公告未提及的新 API：`bool::toggle()`、`Box::map()`、`str::trim_prefix()` 以及 `Path::trim_prefix()`。

最有价值的一条评论恰恰最不起眼：对系统程序员而言，他们实际与之搏斗的内存安全问题并非释放后使用（use-after-free），而是内存耗尽，而标准容器在分配失败时直接 abort 一直是个古怪的默认行为。自定义分配器正是对此的修复。与此同时，老生常谈的抱怨依然存在——编译器速度慢，增量编译临时文件动辄膨胀到几十 GB，`cargo clean` 成了每日例行公事。两方面都是事实，这也正是为什么本次发布令人印象深刻，而工具链依然让人恼火。

## 一台 $300 刺绣机需要订阅才能用，于是他自己写了软件 — 713 点

**713 点** · 235 条评论 · [github.com](https://github.com/simpsoka/zigzag) · [HN 讨论](https://news.ycombinator.com/item?id=50470488)

ZigZag 是一款开源刺绣编辑器：基于 Rust 引擎，支持可视化针迹编辑，输入 SVG，输出 PES/DST/EXP/JEF/VP3 格式，可通过蓝牙连接 Brother Skitch PP1，并内置 MCP 服务器以供智能体驱动。提供经过签名和公证的 Apple Silicon 版本以及 Windows 压缩包，无需配置编译工具链。整个项目目前只有六次提交。

它之所以诞生，也正是讨论串能盖到 235 条评论的原因：刺绣软件是一个典型的“人质市场”。机器本身便宜又好用，软件却停留在几十年前、价格昂贵且越来越倾向于按量计费。一名曾为妻子机器自研工具的评论者直言，刺绣爱好者多年来一直被大型刺绣软件厂商挟持。另一名用户指出，一台功能完好的 Brother PE-150 在 eBay 上只卖 $100，却往往因为专有卡带数据无处获取而沦为废品。有意思的并不是某个人解决了自己的痛点，而是一名借助智能体的业余爱好者如今能够做出经过签名、跨平台、支持智能体调用的替代品，去取代过去售价 $1,000 的商业授权——并且市面上早已存在的免费替代方案（Inkscape 插件 InkStitch）却从未足够易于发现以至于能平息抱怨。

我们必须清醒看待它的实质与局限。仅有六次提交、支持一对平台、没有像样的测试套件，而且把针迹生成直接交给大语言模型的 MCP 接口对布料来说确实是个馊主意，但对折腾这项爱好的人来说却妙趣横生。不过，“厂商锁死了我的设备实用性，于是我花一个周末重写了整套工具链”如今已成为一种可复现的叙事范式，而设备厂商至今尚未根据新的复刻成本调整其定价策略。

## LibreOffice 社交媒体团队赢下了这次宕机 — 695 点

**695 点** · 222 条评论 · [twitter.com](https://twitter.com/LibreOffice/status/2121205272479998268) · [HN 讨论](https://news.ycombinator.com/item?id=50486482)

LibreOffice 官方账号发帖称：“LibreOffice 一年 365 天都能正常使用。顺便一提。”——浏览量达 100 万，在 Hacker News 上拿下 695 点，互动量与信息量之比相当惊人。这确实是个抖机灵的偷袭，但之所以奏效，是因为它说的就是事实。

讨论串更精彩的一半是 Bug 考古。OpenOffice 曾因周二无法打印而闻名，原因是它将星期几的字符串写入了 PostScript 的 `%%CreationDate` 注释中，导致打印机解析卡死——这种缺陷只会出现在尚未普及测试框架年代编写的软件里。那个故事已经过去 17 年了，但它依然是支持你电脑里保留一份本地离线办公套件的最佳论据。

紧接着是同样中肯的反驳意见：如果 LibreOffice 真有那么好，它早该更普及了；它在 Windows 上的启动依然要花四五秒，原因至今无人修复；而本周刚刚更新的离线版 Microsoft Office 2024 也一向很好用。这个玩笑的笑点并不在于 LibreOffice 更优秀，而在于 Microsoft 整个周四都未能交付的这套东西，其核心价值命题本就是一套装在本地、谁也关不掉的应用程序。

## 逆向工程 Coway 空气净化器，以及通过 HTTP 下发的 CA 证书 — 604 点

**604 点** · 171 条评论 · [scottjg.com](https://scottjg.com/posts/2026-11-11-reverse-engineering-my-coway-air-purifier-to-ditch-the-cloud/) · [HN 讨论](https://news.ycombinator.com/item?id=50474959)

这是对一项糟糕产品决策的精彩拆解。Coway Airmega IconS 本质上就是一个带 HEPA 滤网和 Wi-Fi 模块的箱式风扇，外加一个几乎每次启动都要你修改密码的配套 App。官方的 Home Assistant 集成通过伪装成手机 App 并经由 Coway 云端代理指令来工作，这意味着每一次“调高风速”都要经过一个本不该存在的服务器绕一圈。

文章一步步梳理了固件分析过程：抓取 App 通信流量、定位本地接口，然后彻底切断云端依赖。评论者从中敏锐地抓住了最致命的一行细节——这台净化器竟然通过明文 HTTP 获取根 CA 证书，因此从一开始就完全暴露在中间人攻击之下。这正是整个同类产品线的典型破绽：App 里看似启用了 TLS，设备端却毫无信任锚点，还要用一次云端往返来代替一个两字节的本地指令。

评论区如今已经变成了互助小组。有人通过在闲置 Wi-Fi 模块内部的 ESP32 上飞线焊接并刷入 ESPHome，成功解放了 Haier 空调；有人用 Shelly 智能插座、Broadlink 桥接器和 Home Assistant 搭了一套基于二氧化碳浓度驱动的风扇系统；还有人推荐用箱式风扇加四片 MERV-13 滤网自制 Corsi-Rosenthal 空气净化箱，花更少的钱就能获得比上述任何产品都更大的风量。所有这些实践得出的一致结论是：硬件本身向来胜任工作，云端也从未真正承担关键功能，它存在的唯一目的只是为了把 App 包装成一项产品。

## Gemini 新的 Orchestrator 将模型选择权交给了模型自己 — 491 点

**491 点** · 160 条评论 · [antigravity.google](https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity/) · [HN 讨论](https://news.ycombinator.com/item?id=50472260)

Google 的 Antigravity 工具链框架现在新增了一个名为 Orchestrator 的模型选项，但它本身并不是一个模型，而是一套调度策略：先由 Gemini 4 Carbon 在只读阶段梳理依赖关系并制定带有明确重规划触发条件的方案，再由 Gemini 4 Hydrogen 接手编写修改并运行测试；当 Hydrogen 遇到阻力时，再交还给 Carbon 修复计划。其卖点在于，静态路由器——即仅凭第一条提示词猜测任务难度并将整个任务绑定到单一模型的做法——随着智能体运行链路变长会逐渐失效，因为不同阶段需要不同的模型，而这些阶段往往是在执行过程中才逐步显现的。

官方给出的基准测试数据来自 Terminal-Bench 4.1：成功率接近 Carbon，配额消耗减少 24%，速度提升 19%。这些都是厂商自测数据，听起来合情合理，但外部均无法复现。一名评论者提供的独立数据点比宣传稿更有意思：Hydrogen 在一项公开的数据分析考试中拿下了 100% 的满分，成为第四个达成此成绩的模型，而成本仅为另外两个同样通过该考试的前沿模型的大约三分之一。

真正的变化并不在于基准分数，而在于编程工具链里的模型选择器如今变成了一套附带预算约束的调度策略，Google 正要求用户把这项决策权委托给第二个模型。一名运维多子智能体集群的评论者给出了与 Google 宣传截然相反的看法：他会刻意手动为各个子智能体指派模型，因为模型往往“对自身能力过于乐观”，他不愿交出这一控制权。两种立场都有道理，但只有其中一种是掏钱买单的人自己能够直接度量的。

## 在 1GB 可用内存上运行 160 亿参数模型 — 463 点

**463 点** · 177 条评论 · [github.com](https://github.com/hyperionaidev/smolmaxxing/) · [HN 讨论](https://news.ycombinator.com/item?id=50468888)

smolmaxxing 是一个遵循严格规则的基准测试项目：每一项数据均在真机上实测所得。一台 Xiaomi TV Box S（Amlogic S7D，四核 Cortex-A55，1.9GB 内存，其中约 1GB 可用）日常运行 Qwen3.5-2B 可达 7.7 tok/s，极限状态下运行 16B 的 Ling-mini-2.0 可达 5.1 tok/s。一台 2013 款 iPad Air（A7 芯片，1GB 内存，约 700MB 可用，已越狱）运行 1-bit 的 Bonsai-1.7B 可达 24–26 tok/s，运行同一款 16B 模型为 2.6–4.5 tok/s。一台 OnePlus Nord CE 2（Dimensity 900，7.4GB 内存，剩余 3GB 可用）运行 Qwen3.6-35B-A3B 为 4.9–5.7 tok/s，运行 Qwen3-Next-80B-A3B 为 2.6–3.1。

这套实现机制正是这些数字并非天方夜谭的唯一原因：每个混合专家（MoE）模型只有部分参数常驻内存，其余部分则在路由器请求时从闪存流式加载。稀疏激活让计算成为可能；闪存带宽决定了它不可能快；而定制算子则让它勉强快到了能用的程度。该仓库公开了相关内核、补丁以及修改后的权重。

有两名评论者提出了一个很实在的问题：这些东西到底有没有*实用价值*？坦率的回答是，在十年前的平板上以 5 tok/s 跑起 16B MoE 模型虽是一场技术炫技，却带有实打实的干货——它证明了内存墙本质上是一个带宽与调度问题，而非容量问题。最搞笑也最令人泄气的一条评论则说：推理引擎几乎全是纯乘法运算，现在的智能体一口气就能把整套代码写出来；真正剩下的难点，反而是搞到硬件并拿到它的 SSH 权限。

## 世界末日原定于今天到来 — 398 点

**398 点** · 277 条评论 · [science.org](https://www.science.org/doi/10.1126/science.132.3436.1291) · [HN 讨论](https://news.ycombinator.com/item?id=50482379)

1960 年 11 月，Heinz von Foerster、Patricia Mora 和 Lawrence Amiot 在《Science》发表了一篇标题天生适合被引用的论文：*Doomsday: Friday, 13 November, A.D. 2026 — At this date human population will approach infinity if it grows as it has grown in the last two millenia.*（世界末日：公元 2026 年 11 月 13 日星期五——如果人类人口按过去两千年的趋势继续增长，将在这一天趋于无穷大）。他们将约 2,000 年的人口估算数据拟合成双曲线，并算出了一个垂直渐近线。当时全球人口约为 30 亿。

今天正是 2026 年 11 月 13 日星期五。人口没有趋于无穷，人类也没有被挤死，这十年的群体人口焦虑恰恰指向完全相反的方向——生育率下降、人口老龄化、各国政府花钱催生。该论文原本的立意其实很少被人引用，它谈的并非饥荒：Von Foerster 的论点是人类不会饿死，而是会被挤死——真正构成硬性约束的是空间密度，而不是卡路里。

评论区大多在讨论外推法，其中最精辟的一条指出，“趋近无穷大”几乎是一句空话——几乎所有半单调序列都会如此，而且这条曲线本身就决定了你的预测绝不可能只偏离一百倍这么简单。这一批评切中要害，且同样适用于这个网站上的所有预测，包括关于数据中心和超级智能的那些论断。另一条评论也很值得记下：这篇论文在今天登上热榜，折射出的与其说是 1960 年，不如说是 2026 年的世相。

## 一颗新的矮行星候选体：距太阳 46 AU，早在 1937 年便已被拍入底片 — 386 点

**386 点** · 184 条评论 · [smithsonianmag.com](https://www.smithsonianmag.com/smart-news/astronomers-found-a-mysterious-object-orbiting-far-beyond-pluto-it-could-be-a-new-dwarf-planet-hidden-in-our-solar-system-180989857/) · [HN 讨论](https://news.ycombinator.com/item?id=50472490)

Matthew Holman 与 Kevin Napier 在筛选 Vera Rubin 天文台的观测数据时，发现大约 2,000 个新探测天体中有一个看起来体积不小。随后他与 Mario Jurić 在回溯十年的历史存档图像中找到了它的踪迹，最终甚至在 Harvard 馆藏的 1937 年照相底片中锁定了它。“每次你去预测的位置上看，它就在那里。”

这颗天体编号为 2026 ED138：距离太阳 46 AU，公转周期 281.1 年，轨道平面相对主要行星倾角约为 25°——这一倾角指向海王星曾对其轨道产生摄动。如果它的质量足够大，将成为第六颗矮行星，打破这个长期停留在五颗的名单。

需要留意的限定词在于“候选体”本身，发现者自己也坦承：在如此遥远的距离上，亮度只能用来猜测体积，而天文学界从不乏先以为发现了火星、结果只找到一块石头的前车之鉴。真正毫无悬念的是整套观测管线。一台一次巡天就能产出 2,000 个外太阳系新天体、并能与跨越一个世纪的玻璃底片进行交叉比对的巡天望远镜，所代表的已是与发现前五颗矮行星时截然不同的天文学形态。

## 模型权重知道自己是在哪款 GPU 上训练出来的 — 352 点

**352 点** · 147 条评论 · [unemploymentlabs.com](https://unemploymentlabs.com/checkpoint-forensics) · [HN 讨论](https://news.ycombinator.com/item?id=50474883)

Unemployment Labs 发布了一份取证报告，声称 DeepSeek、Moonshot、MiniMax 和 Ant Group 曾接触到受出口管制的 Blackwell 芯片。其研究方法颇为耐人寻味：他们从开源发布的权重中还原出模型初始参数值的痕迹，再搜索能够复现这些痕迹的硬件配置与初始化方案。自 2026 年 4 月以来发布的六款模型与 Blackwell 相匹配；同一批实验室更早期的模型则匹配 Hopper，这与其公开披露使用的 H800 芯片相符。针对 DeepSeek-V4-Flash 和 Kimi K3，研究团队还在实体 Blackwell 芯片上复现了这一匹配结果。

这份报告在关键的免责细节上措辞极为谨慎，却在足以构成实际执法依据的地方含糊其辞。报告称，该指纹只能识别权重是如何被*创建*的，这支持但并不能证明 Blackwell 也承担了后续的*训练*任务；报告还表示，其发现无法确定芯片的物理所在地、获取途径或是否违反了管制规定。此外，报告排除了某一款模型使用 AMD 芯片的可能性，并称其余五款使用 AMD 的可能性微乎其微——这本质上是一种基于缺乏反证的推论。

评论区的质疑主要分成了三个方向，且都站得住脚。首先，中国实验室完全可以在中国境外合法租用 Nvidia 算力，因此“使用过 Blackwell”与“违反出口管制”并不是同一句话。其次，作者是一名主张加强出口管制的前 OpenAI 员工，且报告并未随文公布任何代码。第三则是技术层面的反对意见：初始化指纹或许只能反映初始化器的环境，而非实际训练集群。该报告最有分量的地方并不在于其结论，而在于它开辟的体裁——将模型权重作为监管链证据，是一种全新的出口管制执法思路，而它偏偏出现在这家芯片制造商失去首席执行官的同一周。

## IceWM 已经 29 岁了，依然是远程桌面的正确选择 — 350 点

**350 点** · 202 条评论 · [ice-wm.org](https://ice-wm.org/) · [HN 讨论](https://news.ycombinator.com/item?id=50478515)

Marko Maček 这款首次发布于 1997 年的窗口管理器至今仍在发版（4.1.0，2026 年 8 月），依然只需 `./configure && make` 即可编译，依然配有带虚拟桌面切换器的任务栏，依然拥有 450+ 套主题和几十种语言翻译，且依然轻量到几乎不占资源。没有合成器，没有 portal 守护进程，没有 D-Bus 会话管理器，也不会为了画一个菜单就吃掉 2GB 内存。

它本不该登上首页却偏偏上了榜，因为评论区里满是*当下*仍在生产中使用它的人：通过 RustDesk 连接的无头远程桌面、留给孩子用的旧笔记本、试过 MangoWM 后又逃回传统浮动窗口的平铺窗口管理器老手，以及在一台不必追新的机器上流畅运行 Wine、Reaper 和 Thunar 的用户。反复出现的抱怨集中在审美层面——多层嵌套的下拉菜单、毫无内边距的设计、2003 年风格的盒子阴影——而反复出现的回应则是：它的替代品需要堆叠十五个后台服务才能画出同一个窗口。

半开玩笑地解读，这和前面 Microsoft 宕机以及 Coway 净化器其实是同一个故事：只做好一件事且零外部依赖的软件会一直稳定运转，而依赖十一个服务的软件则会不断制造“新闻”。

## Edge0 发布可在笔记本上运行的 145B 模型，但附带一个 29GB 的星号条件 — 333 点

**333 点** · 101 条评论 · [edge0.ai](https://edge0.ai/blog/introducing-edge0-145b-frontier-ai-capabilities-on-your-own-computer) · [HN 讨论](https://news.ycombinator.com/item?id=50475713)

Edge0 开源了一款 145B 模型、一款 120B 模型以及配套推理框架，并宣称 145B 模型在 MacBook Pro 上运行峰值内存仅为 29GB，预填充（prefill）速度超过 1,100+ tokens/s，解码（decode）速度超过 80 tokens/s，编程与推理能力“可与特定前沿云端模型一较高下”。按发布说明，其架构诀窍在于激进的权重共享：每组 64 个专家共享两个大矩阵，每个专家仅保留一个小型增量矩阵。

这存在两个问题。首先，“29GB 峰值内存”指的绝非普通笔记本——那至少是 36GB 或 48GB 内存的机器，属于开发者工作站而非大众个人电脑，一名评论者直接指出了显而易见的现实：“普通人”手里实际只有 16GB 内存、没有统一内存、只有核显。其次，官方发布的格式是 NVFP4（意味着需要 Blackwell 架构级别的 Nvidia 硬件），搭配一套尚无其他人实现的自研推理引擎，且不提供 GGUF 文件。对于一个主打“在你自己的电脑上运行”的发布来说，其兼容硬件列表既短小又挑剔。

讨论串普遍怀疑，这很可能是某款现有前沿 Flash 级模型的量化换皮版，只是套上了新权重和另一个名字。这种猜测或许有失公允，也可能正中靶心；发布公告对此避而不谈，基准测试对比的也是未具名的“前沿云端模型”。唯一确定无疑的事实是内存墙确实向外推移了：一个 145B 参数的 MoE 模型仅需 29GB 常驻内存，这是实打实的工程成果——而它之所以只需要 29GB，是因为其中绝大多数参数都处于休眠状态。

## AI 打破了曾让“阅读”得以作为质量信号的成本不对称 — 289 点

**289 点** · 177 条评论 · [theatlantic.com](https://www.theatlantic.com/books/2026/11/ai-literary-scams-amazon/689391/) · [HN 讨论](https://news.ycombinator.com/item?id=50481870)

Rachel Kadish 发表在《The Atlantic》的这篇文章表面上谈的是 Amazon 上的假书：AI 生成的书籍挂上真实作家的署名，文风与标题模仿得足够相近，以至于直接出现在这些作家的名下。美国作家协会（The Authors Guild）的 Mary Rasenberger 表示，Amazon 确实投入了精力打击，但“永远是一场猫鼠追赶游戏”；Amazon 允许单个个人账号每周最多上传六本书——几乎相当于一天一本，这是任何人类作家从未做到过的产能。

全文最精彩的一段并不关乎骗局本身，而在于对注意力经济学深层断裂的洞察：无论你读完一篇文章需要多久，作者写下它几乎肯定花了更长的时间——正是这种成本不对称，构成了读者将文字视为“有人认为此事值得耗费心血”的证明的全部基础。语言模型甚至不需要写得多好，就已经摧毁了这种不对称。机器生成文本的速度远超任何人类消费文本的速度，于是，一段语句通顺的文字仅仅存在这一事实，便不再能证明任何东西。

讨论串补充了文章着墨不多的激励机制分析：Amazon 从每一笔销售中抽成，因此反欺诈部门属于与营收直接对立的成本中心，这也是其治理永远只能事后追责的原因。一名评论者建议将标题改为“AI 正在倒逼作者与读者之间信任建立方式的重构”——这确实是个更准确的描述，尽管作为标题没那么抓人。令人不安的是，真正的解药并不是技术检测，而是退回到高成本、实名背书的线下或熟人渠道：小型出版社、知名编辑、实体书店，以及你亲眼见过的人。

## Apple 的 Foundation Models 框架如今成了中立路由器 — 262 点

**262 点** · 35 条评论 · [developer.apple.com](https://developer.apple.com/foundation-models-framework/) · [HN 讨论](https://news.ycombinator.com/item?id=50474361)

Apple 面向大语言模型的 Swift API 如今已不再局限于自家模型：引导式生成（guided generation）、工具调用、接入 Vision OCR 与条码识别的图像理解、动态配置文件，以及新增的功能——只要服务商提供符合 Language Model 协议的 Swift 包，开发者便可通过同一套接口调用 Claude 和 Gemini 等服务端模型。端侧推理免费且支持离线；对于首次下载量低于 200 万次的小型企业计划开发者，Private Cloud Compute 同样免费。

发布时机本身就是最好的论据。Apple 周四刚看着两家云服务接连翻车，随后便推出了这样一个框架，其主张直截了当：“你应用的智能能力就是一次本地 API 调用；如果你需要更大的模型，它依然是一次本地 API 调用，只是背后换了一家供应商。”无论是有意为之还是巧合，这层抽象方向是对的：应用本身既不应该知道、也不必关心究竟是谁的模型权重给出了回答。

评论区的关注点偏重实用而非宏大战略，这对生态落地来说是个好兆头。有人正在一台 8GB 内存的 M1 设备终端里用 Apple 端侧模型做命令纠错；有人提到了 `apple/coreai-models`，大量开源权重模型正在那里被转换以便在 Swift 中原生运行；也有人指出 Anthropic 其实数月前就已支持 App Attest。唯一欠缺的，是开发者放弃普通 HTTP 客户端而改用这套接口的充分理由——而“SDK 已经预装在设备上，且用户数据无需离开本地”，倒确实是个说得过去的理由。

## Eli Lilly CEO 表示生物学图谱大部分仍是空白 — 258 点

**258 点** · 353 条评论 · [garymarcus.substack.com](https://garymarcus.substack.com/p/breaking-eli-lilly-ceo-becomes-latest) · [HN 讨论](https://news.ycombinator.com/item?id=50483480)

Dario Amodei 在启动 IPO 宣传时对着镜头表示，癌症、阿尔茨海默病、心脏病和精神疾病将在不到十年内成为“历史的遗迹”。Eli Lilly 董事长兼 CEO Dave Ricks 对此回应道：“我觉得那会很了不起，但我认为不太可能。生物学图谱在很大程度上仍是一张白纸，而随机人体临床验证才是决定周期的真正瓶颈。我对 AI 在我们行业中的应用感到兴奋，但进展很可能是稳健且渐进的。”

这就是整段反驳——只有短短三句话，却出自真正掏钱做临床试验的人之口。评论区给出的佐证数字比任何观点都更让这番上市路演显得尴尬：在最近获批的 20 款药物中，从首次人体给药到 FDA 批准的平均耗时为 14 年，中位数为 10 年。今天进入临床试验的药物，要到 2030 年代才能到达患者手中。你无法靠生成更好的科研假设来压缩这段时间，因为瓶颈从来不是假设——而是随机人体试验数据、规模化生产和监管审批，而这三者都不随 token 数量扩展。一贯支持 AI 的 Eric Topol 在肯定该技术的同时，也直言这一目标无法实现。

包括 Gary Marcus 在内的大约四十个人都不约而同地想到了 Theranos：一位富有魅力的创始人、一场演示、一个关于检测的承诺，外加一轮融资。不过关键的区别在于，Theranos 拿出的是一台造假设备，而 Anthropic 拥有真实的产品；出问题的是夸张的断言，而非产品本身。一位曾带两家公司上市的评论者从招股书持有者最关心的角度作出了评价：在 IPO 路演中说出这种话简直疯了。

## Brave 将以半美分的价格向你出售一次搜索，无需注册账号 — 254 点

**254 点** · 142 条评论 · [brave.com](https://brave.com/blog/search-api-agentic-payments/) · [HN 讨论](https://news.ycombinator.com/item?id=50477649)

Brave 的 Search API 现已针对智能体流量支持 x402——即被重新激活的 HTTP 402 支付状态码。未附带付款的请求会收到一个包含价格与付款详情的 402 响应；智能体在 Base 网络上签名一笔 USDC 转账，随后附带支付凭证重试请求，即可获得搜索结果与收据。全程无需 API key、无需订阅套餐、无需账号。LLM Context 以及网页、新闻、图片、视频和本地搜索统一定价为每次请求 $0.005。Brave 自行运营验证协调节点（facilitator），目前还代付 Base 网络的 gas 费。官方推荐的客户端是 Stripe 的 Purl CLI 钱包。

这套理念本身很自洽，但真实需求尚未得到验证。讨论串中最有价值的一条评论来自一位在高频被爬取网站上部署了 x402 的开发者：他至今没见过哪怕一笔真实交易成交，并指出 x402 子版块里充斥着同样的反馈——唯一在流动的资金，全都是开发者在测试这条支付通道到底能不能跑通。第二有价值的评论指出：按每次查询半美分计算，一次执行 30 次搜索的对话就要花掉 15 美分，而且这还是在没人判断这些搜索是否值得一跑之前就已经产生的开销。

这两个问题都可以解决，但目前都还没有解决。真正耐人寻味的后果其实至今无人定价：如果搜索开始按次计费，曾支撑万维网免费运转的广告模式将被按量计费模式取代，而有能力抓取网页的主体，也将从“拥有爬虫的机构”变成“拥有钱包的机构”。至于这是否比追踪广告更有利于消费者，完全取决于最终把持钱包的是谁。

## Jane Street 现在要在面试中考察你的工程品味了 — 249 点

**249 点** · 225 条评论 · [blog.janestreet.com](https://blog.janestreet.com/software-engineering-interviews-are-changing-a-little/) · [HN 讨论](https://news.ycombinator.com/item?id=50467297)

这家量化交易公司正在为校招候选人试点新的现场面试轮次：减少手写代码，增加软件设计，并且明确允许使用大语言模型生成代码，同时评估候选人是否能确保产出结果正确、结构清晰且切中真正的问题。多数轮次仍维持传统无辅助形式。博文刻意对具体形式含糊其辞，因为流程本身仍在动态调整。

背后的理由相当坦诚。如今代码生成已是这项工作中最廉价的部分；真正昂贵的是判断该构建什么的品味、选择经得起时间考验的抽象，以及验证构建出来的东西是否真的可靠——而旧面试恰恰只考核了最廉价的那一部分。Jane Street 也是极少数有财力先跑一套未经验证的面试流程、甚至宁愿一年不招人也要先把标尺校准的公司。

评论区提出了两点切中要害的批评。其一：几乎没有哪家公开谈论面试哲学的公司能拿出证据证明其面试题真能预测入职后的绩效，大家其实都是在盲人摸象。其二：用人方真正想考察的信号——能否把模糊的业务需求转化为可落地的方案——并不会因为刷更难的 LeetCode 题目而显现，而让候选人监督 LLM 干活的面试轮次至少更贴近真实工作。评论里还有一个贯穿始终的调侃：Jane Street 已经连续三天登上首页了，这要么是因为到了招聘季，要么本身就是一套内容营销策略。

## AMD 在 Zen 6 中倒置了自家的核心层级结构 — 239 点

**239 点** · 8 条评论 · [chipsandcheese.com](https://chipsandcheese.com/p/talking-zen-6-with-mike-clark-at) · [HN 讨论](https://news.ycombinator.com/item?id=50467460)

Chips and Cheese 对 AMD 架构师 Mike Clark 的采访中，最耐人寻味的细节在架构层面：在 Zen 6 中，高密度版本的 Zen 6c 核心反而成了 IPC 更高的那一方，每个核心配备完整的 4MB L3 缓存，而标准经典核心则主打高主频。两种设计实质上互换了角色，且 AMD 表示尽量不留下软件层面可见的差异，以便同一套优化策略适用于两类核心。

这与过去两代对 c 核心和经典核心的定位叙事截然不同——过去紧凑核心主打密度，大核心主打性能。如今让高密度核心在 IPC 上领跑，意味着两者之间的取舍变成了主频与缓存、芯片面积之间的权衡；对于调优而言这是一个更有意思的博弈，但对于软件调度器而言也更难准确探测。

这条新闻下最实在的一条评论是：换作往年，这绝对是条大新闻。AMD 在 CPU 核心架构上的层级反转是一项实打实的重大工程变革，但偏偏撞上了云服务大宕机、CEO 辞职和两款大模型发布，结果只能以 239 点排在下方。

## Claude 读懂了 Gödel 的速记手稿，但这不等于证明了他的定理 — 238 点

**238 点** · 60 条评论 · [theguardian.com](https://www.theguardian.com/science/2026/nov/13/kurt-godel-notebooks-ai-helps-unlock-hidden-discoveries-man-who-transformed-maths) · [HN 讨论](https://news.ycombinator.com/item?id=50486748)

自 2017 年起，Jan von Plato 在赫尔辛基领导一个项目，试图解读 Gödel 于 1940 年代初写下的 16 本笔记本：共计 1,009 页高密度数学与逻辑推导，全部采用 Gabelsberger 速记法书写——这种速记法甚至在 Gödel 当年使用时就已经过时。团队此前每周只能推进大约一页。今年 9 月，von Plato 将这批资料交给 Claude；短短几天内，他便得到了整套语料的摘要，摘要声称其中包含数百条无人知晓的定理、数十项直到 1970 和 1980 年代才被重新发现的成果先声，以及 14 个从未被后续探讨过的逻辑主题。“我震惊得说不出话，”他表示。

既要严肃看待这项主张，也要严肃看待其中的限定条件。一个能够识别已消亡速记文字并为一千页手稿生成结构化摘要的模型，确实做到了两年前根本不可能做到的事，而且给出这一评价的是全球研究这批笔记本的最高权威，而非 AI 厂商。然而，摘要只是关于文本的假设，而不是数学意义上的证明：这数百条所谓定理中的每一条，依然必须由世上屈指可数能读懂一手原文的学者逐一核验。

讨论串中最精彩的一条评论把问题拉回了更复杂的真实语境。Gödel 是出了名的完美主义者，只发表自认无懈可击的成果，许多研究一压就是几十年——比如 Dialectica 解释直到他最初产生想法约二十年后才发表。因此，这些笔记本里装的大概率是大量敏锐但尚未完成的思考草稿，而非他本人确信无误的数百条成熟定理。报道标题写的是“证明了定理”；而更诚实的说法是“写下了可能包含数百项结论的论证草稿，而我们如今终于第一次能够对其建立索引”。

## 一个存在了 22 年的 Postgres 原语，以及一个言过其实的标题 — 228 点

**228 点** · 40 条评论 · [mehmetince.net](https://mehmetince.net/part-3-6-how-i-ended-up-turning-a-22-year-old-postgresql-type-confusion-primitive-into-rce-cve-2026-6460/) · [HN 讨论](https://news.ycombinator.com/item?id=50471761)

Mehmet Ince 花了数月时间挖掘 Postgres 扩展中的内存破坏漏洞，在通过 `pg_clickhouse` 实现代码执行后，开始追问 Postgres 究竟如何理解自身的数据。答案是：将一个值放入复合类型中，修改其中一个字段的类型，再把该值读回来。由此引发的类型混淆显然已经存在了 22 年，编号为 CVE-2026-6460。

这篇技术分析写得很扎实，利用手法也相当巧妙——针对一张底层表结构发生变更的表执行预处理语句（prepared statement），而执行计划并未按预期失效。作者还提到自己在钻研 Postgres 内部机制时把 AI 智能体当作一对一答疑导师，这如今已成了某个领域专家跨界习得第二专长的标准路径。

评论区提出的异议十分中肯，且针对的是定性而非发现本身：该漏洞前提是需要一个经过身份认证的数据库会话，因此它本质上是从数据库账号向宿主机提权，而非未认证的远程代码执行。对于单租户 Postgres 而言，这只算一个中等漏洞；但对于托管多租户服务——也正是他这组系列文章的标题《托管 PostgreSQL 行业的系统性风险》——这恰恰是最致命的问题，因为数据库账号本身就是直接交付给客户的东西。

## 从 `errdefer` 出发，论证为何用 Zig 替代 C — 201 点

**201 点** · 178 条评论 · [mtsoukalos.eu](https://www.mtsoukalos.eu/2026/11/why-zig-over-c-for-systems-programming/) · [HN 讨论](https://news.ycombinator.com/item?id=50483611)

此前曾围绕 Rust 写过同类文章的 Mihalis Tsoukalos，如今又针对 C 写了一篇——他谨慎地声明自己依然热爱 C，无意宣称 Zig 会取代它。他的论据非常聚焦且具体：在 C 语言中，如果一个函数需要依次申请多项资源并在失败时回滚，惯用写法是一串阶梯式的 `goto` 标签，清理逻辑远离资源分配点，而且标签顺序必须靠人工与分配顺序严格倒序对齐。而 Zig 的 `errdefer` 直接紧贴在它所撤销的分配语句下方，且仅在出错路径上执行。

这比单纯谈“内存安全”更有说服力，因为它无法在代码审美层面轻易反驳。反方意见在于，整篇文章其实只讲了一个语法特性，读者在 C 里完全可以靠编程纪律和静态检查工具实现同等约束。这确实没错，但也恰恰概括了大多数语言迁移最核心的价值：它们把“你得小心”变成了“你不可能忘”。

值得留意的细节是，文中代码使用 Zig 0.17 与 clang 编译，且 Zig 依然通过 C ABI 与现有 C 库交互。台面上的提案并不是推翻重写，而是新代码不再用 C 写、旧代码继续照常运行——这是此类技术路线之争历史上唯一真正赢过的方式。

## 同一份报告里，化石燃料排放量下降，总排放量却上升了 — 183 点

**183 点** · 277 条评论 · [news.exeter.ac.uk](https://news.exeter.ac.uk/faculty-of-environment-science-and-economy/fossil-co2-emissions-decrease-in-2026/) · [HN 讨论](https://news.ycombinator.com/item?id=50437752)

2026 年《全球碳预算》（Global Carbon Budget）报告预计今年化石燃料 CO2 排放量为 382 亿吨，同比下降 0.4%，驱动因素包括光伏与风电对传统发电的替代，以及伊朗冲突引发的能源冲击导致石油消费下降 1.9%。中国下降 0.9%，美国下降 1.3%，欧盟下降 1.5%，日本下降 1%，世界其他地区下降 0.7%。印度上升 4.4%。全球能源需求增量的三分之二由光伏、风电和电动汽车满足。

接着是新闻稿绝不敢写进标题里的数字：今年土地利用变化带来的排放量升至 51 亿吨，主要源于东南亚的泥炭地火灾与森林退化，因此*总* CO2 排放量反而从 428 亿吨升至 433 亿吨。将升温控制在 1.5°C 以内的剩余碳预算仅剩 1,500 亿吨，按当前速度不到四年就会耗尽。化石排放降了，大气状况却恶化了。

科学家在受访引语里说出了隐晦的实话。Friedlingstein 指出，部分由地缘政治冲击驱动的下降并非可持续的气候解决方案；Peters 表示，除非背后是结构性变革，否则单一年度的下降并不构成达峰。最直击要害的一条评论指出，这种逐项核算看错了图表——大气碳浓度曲线是单调上升的，伊朗冲击不过是其中的一个微小波动。在首页另一条气候新闻正报道 AI 数据中心建设狂潮的同一天，出现这样一篇聚焦某项分指标下降 0.4% 的报道，恰如其分地提醒我们：行进方向与行进速率是两个完全不同的问题。

## Relax 边编译边运行 Rust 代码 — 176 点

**176 点** · 102 条评论 · [makepad.github.io](https://makepad.github.io/relax/) · [HN 讨论](https://news.ycombinator.com/item?id=50458849)

Makepad 推出的 Relax 是一款面向 Rust 的实时编译器与 JIT 运行时：流程中没有 rustc、没有 LLVM，也没有链接器。它在每个函数首次被调用时进行编译，在程序运行期间对热点函数重新优化，并将代码修改直接热补丁注入正在运行的进程中以保留状态。在 M4 设备上从零检出构建，一款大型 3D 游戏的首帧时间从 `cargo build` 的约三分钟降至 11 秒；小型应用则从 3.7 秒降至 0.41 秒。保存文件后，92 个测试在 2.2 秒内即可重跑完毕。

官方页面主动列出了代价，而非等用户自己踩坑，这很难得：优化后的代码相比 `--release` 在 x86-64 上慢 1.12×，在 arm64 上慢 1.24×；JIT 代码采用只追加模式，因此内存占用会持续增长；编译器本身达 438,000 行代码且零 crates.io 依赖。项目明确标注为实验性质，并提示任何对外发布的产品都应继续使用 `cargo build --release`。

第一位用户的评论提供了一针官方页面给不了的现实清醒剂：他的大多数项目根本没能跑起来，有一个编译出错导致测试失败，唯一跑通的那个启动 Web 服务器花了 14 秒，而普通增量构建只需 2.3 秒。这就是实验性编译器上线第一周的真实面貌。更耐人寻味的是，短短一个月内冒出了三款聚焦快速迭代的 Rust 编译器——这充分说明，长达 30 秒的“编辑-编译-运行”循环已成为当前 Rust 生态中最令人深恶痛绝的痛点。

## 一位 81 岁的科幻小说家赢得了布克奖 — 169 点

**169 点** · 123 条评论 · [theguardian.com](https://www.theguardian.com/books/2026/nov/09/m-john-harrison-the-end-of-everything-wins-2026-booker-prize) · [HN 讨论](https://news.ycombinator.com/item?id=50437242)

M John Harrison 凭借设定在近未来肯特海岸的后末日小说 *The End of Everything* 摘得布克奖（Booker Prize）。他今年 81 岁，成为该奖项历史上最年长的得主，超过了 2019 年以 79 岁获奖的 Atwood；这张 £50,000 的支票，是在他持续出版作品六十年后才迟迟送达的。布克奖基金会的 Gaby Wood 称这是“一次历史性的胜利，属于一位数十年功力举重若轻地沉淀在每一页字里行间的作家”，并精准地指出，尽管往届得主中有人涉足过科幻元素，但 Harrison 是“第一位真正从正统科幻界走出来的布克奖得主”。

这个区分既耐人寻味，又带着几分可笑。布克奖多年来一直在给推想小说颁奖；真正改变的，只是如今报道里终于可以堂堂正正贴上这个标签，而不必附带一句辩解。Harrison 职业生涯的大部分时间都待在文学副刊从不写书评的那片角落——比如 Viriconium 系列和 Kefahuchi Tract 三部曲——然后写了一部沉静隽永的晚年之作，大到奖项本身也再无法视而不见。

评论区里毫无争吵，而这正是重点所在。夹在一家公司蒸发一万亿美元和两朵云服务接连宕机的新闻之间，这是今天首页上唯一一条纯粹关于匠心与创作的好消息。

## 其余上榜新报道

- **[Utah Teapot（犹他茶壶）](https://graphics.cs.utah.edu/teapot/)**（[195 点](https://news.ycombinator.com/item?id=50457618)，46 条评论）— Utah Teapot 官方页面现支持重新生成该模型的每一个历史版本，从 Martin Newell 1975 年的初版，到 Blinn、Crow、Driskill、Fish 乃至 Cem Yuksel 的 2026 年重建版一应俱全，并直接开放贝塞尔曲面片参数设置。SIGGRAPH 2026 恰逢其问世 50 周年。
- **[AI 正把 Apple 应用审核流程变成合成器开发者的噩梦](https://synthanatomy.com/2026/11/ai-is-turning-apples-app-review-process-into-a-nightmare-for-developers.html)**（[194 点](https://news.ycombinator.com/item?id=50474311)，231 条评论）— Apple 应用审核队列正被 AI 生成的提交应用压垮。据估算每天新增 10–20 款 iOS 音乐应用，审核周期不断拉长，依赖 App Store 分发的 AUv3 插件开发者首当其冲。
- **[把一个 €40 的 USB-C 扩展坞改造成 Nintendo Switch 2 底座](http://blog.nozomi.space/posts/sw2_dock/)**（[169 点](https://news.ycombinator.com/item?id=50431971)，64 条评论）— 通过嗅探 USB-PD 厂商自定义握手协议，并修补 RTD2142 固件以解决 HDR 画面发灰问题，成功让一款售价 €40 的 Cable Matters USB-C 扩展坞充当 Nintendo Switch 2 底座。代码已开源。
- **[Apple 支持社区将于 2026 年 11 月 20 日永久关闭](https://discussions.apple.com/welcome)**（[166 点](https://news.ycombinator.com/item?id=50449440)，237 条评论）— Apple 支持社区今日起转为只读模式，并将于 11 月 20 日永久关闭，流量将重定向至 Apple 官方支持页面。这是昨日新闻的第二次提交，此次来源为 Apple 官方而非 The Verge。
- **[美国 10 月 PPI 同比上涨 6.5%，创近四年新高](https://news.ycombinator.com/item?id=50484421)**（[160 点](https://news.ycombinator.com/item?id=50484421)，191 条评论）— 美国 10 月生产者价格指数同比上涨 6.5%，创 2022 年 11 月以来最高涨幅；PPI 环比上涨 0.3%，9 月数据则由 1.3% 上修至 1.4%。
- **[学生在 iPad 上打开一个 PowerPoint 需要点击 16 次](https://www.reddit.com/r/Teachers/comments/1xuup7a/technology_sucks_it_literally_takes_16_clicks_for/)**（[156 点](https://news.ycombinator.com/item?id=50487522)，73 条评论）— 一名教师数了数在学校配发的 iPad 上打开一份 PowerPoint 所需的点击次数：整整 16 次。评论区随即成了各类受管设备集群遭遇同样荒诞体验的吐槽清单。
- **[巴西 Caixa 保险公司数据泄露暴露全部 760 万名客户的姓名与税号](https://filemanager-cdn.mziq.com/published/3972906b-e50b-4f74-ab74-4d0d32125d11/9567a559-d20a-486e-a7ae-5c6bbc030c5e)**（[156 点](https://news.ycombinator.com/item?id=50485295)，65 条评论）— Caixa Seguradora 的数据泄露事件波及全部 760 万名客户，涉及姓名、电话号码和 CPF 税号。巴西评论者直言：CPF 早就半公开且反复泄露过多次，真正新鲜的只有电话号码。
- **[破解 Meta Ray-Ban 智能眼镜](https://p0pcycle.com/2026/11/06/hacking-the-meta-ray-ban-smartglasses/)**（[155 点](https://news.ycombinator.com/item?id=50406224)，57 条评论）— 对 Meta Ray-Ban 智能眼镜的逆向拆解：固件暴露了哪些接口、App 与哪些服务端通信，以及语音助手的功能有多少可以在本地截获。
- **[做了 600 次实验后，我发现了关于 JEPA 世界模型的这些事](https://haddyalchaer.com/jepa)**（[153 点](https://news.ycombinator.com/item?id=50487185)，30 条评论）— 针对 LeCun 的 JEPA 世界模型 LeWM 进行了 600 次实验：将学得的预测器替换为仿真器的真实物理引擎，对 Push-T 任务表现几乎没有影响，而目标图像中的某一个细节反而比模型架构本身更关键。
- **[Libreagi——保存开源权重模型](https://libreagi.com/)**（[153 点](https://news.ycombinator.com/item?id=50467439)，31 条评论）— LibreAGI 是一个专用于保存模型权重的私有 BitTorrent tracker，积分随资源稀缺度浮动，并提供一份包含所有哈希值的签名公开目录，以便站点关闭后仍可重建做种网络。仅限成员访问，疑问通过 IRC 沟通。
- **[Show HN：将《黑色行动 II》静态重编译为原生 ARM64 macOS 版本](https://github.com/adrbn/bo2-mac)**（[150 点](https://news.ycombinator.com/item?id=50449891)，67 条评论）— 将《使命召唤：黑色行动 II》（Call of Duty: Black Ops II）从 32 位 x86 Windows 静态重编译为 ARM64 macOS 原生程序——通过 Remill 转为 LLVM IR，搭配手写 Win32 运行时以及基于 Metal 实现的 Direct3D 11。无需 Wine，项目不分发游戏资源文件，用户需基于自己的 Steam 正版副本自行构建。

页面上另有四篇报道此前已在本栏目出现过，因此无法计算干净的增量差值。*Why I wrote the BEAM book* 昨日作为正文章节出现时为 202 点，目前为 210 点。Tom Moertel 的复古游戏编程技巧、等距视角瓦伦西亚地图以及皇后区公共图书馆勒索软件公告昨日仅在文中一笔带过且未记录具体点数，因此没有可靠的基线可减——这三条目前仍在继续攀升，而那座图书馆至今仍处于离线状态。

## 仍在榜上的热门报道

| 报道标题 | 上期记录 | 11月13日 |
| --- | --- | --- |
| [Jensen Huang resigns](https://apnews.com/article/nvidia-megaspeed-china-singapore-huang-5403f152a601cf82ce939f1d24fffa0f) | 2,323 (11-12) | 3,991 (+1,668) |
| [Tim Peters has died](https://discuss.python.org/t/in-memoriam-tim-peters-1952-2026/110028) | 1,385 (11-11) | 1,422 (+37) |
| [Foldable Flight: The Best Paper Airplanes](https://www.foldableflight.com) | 1,260 (11-11) | 1,274 (+14) |
| [Nvidia is preparing to oust Jensen Huang](https://www.wsj.com/business/nvidia-is-preparing-to-oust-nvidia-ceo-jensen-huang-30f421ad) | 1,210 (11-12) | 1,220 (+10) |
| [Smart home devices should work without the internet](https://docodethatmatters.com/home-automation-overnight-success/) | 1,181 (11-11) | 1,194 (+13) |
| [My AI agents found an unmapped Maya site?](https://pietromiotti.com/latest/maya-site) | 1,025 (11-11) | 1,033 (+8) |
| [Anthropic IPO](https://ipo.anthropic.com/us/) | 721 (11-12) | 988 (+267) |
| [AWS emulator](https://github.com/aws/aws-emulator) | 959 (11-11) | 982 (+23) |
| [.name Grandfathered](https://neil.fraser.name/news/2026/11/10/) | 930 (11-11) | 935 (+5) |
| [USPS now offers official ZIP Code boundary polygons](https://postalpro.usps.com/zcb) | 732 (11-11) | 732 (0) |
| [Amazon saves millions by replacing Sonnet 4.6 with Strands Decider](https://strandsagents.com/blog/amazon-saves-millions-replacing-sonnet-with-strands-decider/) | 725 (11-11) | 727 (+2) |
| [Socratic Tutor](https://github.com/janestreet/agent_skills/blob/master/socratic-tutor/SKILL.md) | 615 (11-12) | 694 (+79) |
| [United Airlines bans AI agents from booking flights on behalf of travelers](https://www.cbsnews.com/news/united-airlines-bans-ai-agents-booking-flights/) | 656 (11-12) | 677 (+21) |
| [AlphaProof Code](https://deepmind.google/blog/introducing-alphaproof-code/) | 674 (11-11) | 677 (+3) |
| [A false smoke alarm almost drowned Jane Street's only NYC datacenter](https://michael.bacarella.com/2026/11/10/false-smoke-alarm-jane-street-datacenter/) | 567 (11-11) | 583 (+16) |
| [93% of paint splatters are valid Perl programs (2019)](https://www.mcmillen.dev/sigbovik/) | 558 (11-12) | 581 (+23) |
| [Gemini Decisions API](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/) | 551 (11-12) | 565 (+14) |
| [Apple has new Mac app coming to make running local AI models easy](https://9to5mac.com/2026/11/10/apple-has-new-mac-app-coming-to-make-running-local-ai-models-easy/) | 550 (11-11) | 563 (+13) |
| [Scion is back and is going to sell a kei truck in America](https://www.theautopian.com/scion-is-back-and-its-going-to-sell-a-freaking-kei-truck-in-america/) | 559 (11-11) | 561 (+2) |
| [Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/) | 345 (11-12) | 555 (+210) |
| [Tracking Anthropic-discovered vulnerabilities](https://www.vulncheck.com/blog/anthropic-glasswing-november-update) | 457 (11-11) | 459 (+2) |
| [Hyper-realistic sand with WebGL2](https://av.github.io/safe-sand/) | 430 (11-11) | 444 (+14) |
| [Protecting SSH Keys with macOS Secure Enclave](https://gatezh.com/posts/macos-secure-enclave-ssh-keys/) | 396 (11-11) | 401 (+5) |
| ["Humble Bundle just killed most of their security through vibecoding"](https://forums.spacebattles.com/threads/humble-bundle-just-completely-killed-most-of-their-security-through-vibecoding.1346295/) | 349 (11-12) | 400 (+51) |
| [A live tree of systemd jobs on the boot console](https://codeberg.org/wvhulle/bootvine) | 326 (11-12) | 371 (+45) |
| [Critical RCE Vulnerability in Apache HTTP Server](https://www.wiz.io/blog/cve-2026-119618-rce-apache-http-server-vulnerability) | 347 (11-12) | 367 (+20) |
| [Writing correct software is hard and math alone won’t help us (2016)](https://pron.github.io/posts/correctness-and-complexity) | 323 (11-12) | 365 (+42) |
| [Using voltage glitching to unleash the A100 in my mining card](https://blog.kate.land/posts/using-voltage-glitching-to-unlock-the-a100/) | 335 (11-11) | 343 (+8) |
| [Lock Your GitHub Actions](https://hugovk.dev/blog/2026/lock-github-actions/) | 323 (11-12) | 333 (+10) |
| [Nintendo Takes Down Emulators and Firmware in Massive GitHub DMCA Sweep](https://www.ign.com/articles/nintendo-takes-down-switch-emulators-and-mod-chip-firmware-in-massive-github-dmca-sweep) | 201 (11-12) | 317 (+116) |
| [Abandoned Quake 4 expansion finished by modders and now playable](https://www.moddb.com/mods/openq4/downloads/openq4-0141-windows-x64) | 206 (11-12) | 305 (+99) |
| [Show HN: Yogurt – Free, private, open-source alternative to Granola](https://github.com/FrigadeHQ/yogurt) | 282 (11-12) | 296 (+14) |
| [Claude Whiteboards, Claude Sheets, and Claude Data](https://claude.com/resources/articles/sheets-whiteboards-data) | 289 (11-11) | 296 (+7) |
| [What constant surveillance is doing to children and parents](https://www.theatlantic.com/magazine/2026/12/location-tracking-apps-parental-surveillance/689031/) | 277 (11-11) | 279 (+2) |
| [AMD's Zen 6 Family: Feeding the Beast](https://chipsandcheese.com/p/amds-zen-6-family-feeding-the-beast) | 271 (11-11) | 273 (+2) |
| [Show HN: I recreated Papers Please but you're deciding which YC startups to fund](https://termsheetplease.com/) | 236 (11-12) | 241 (+5) |
| [Faster Retrieval for Better, More Efficient RAG](https://machinelearning.apple.com/research/faster-retrieval) | 232 (11-12) | 237 (+5) |
| [Atuin Threads: All your agent sessions on every machine](https://blog.atuin.sh/threads-agent-sessions/) | 231 (11-12) | 235 (+4) |
| [We need more goat sacrifices](https://www.experimental-history.com/p/we-need-more-goat-sacrifices) | 215 (11-12) | 221 (+6) |
| [The Web Is More Than Enough](https://ftrain.com/aboard-the-web-is-more-than-enough) | 213 (11-11) | 214 (+1) |

## 主线脉络

三条主线，第一条尤其值得记取。

**两朵云在同一天先后倒下，却没人说得清原因。** Microsoft 的 Exchange Online 于周四中午宕机，26 小时后仍未完全恢复；第一次修复尝试被公开放弃；官方给出的“流量管理失衡”解释只是描述了症状，而非根因。Anthropic 的认证系统在周五中断了两小时，事故报告只有干巴巴的一行字。每一家受波及的机构都花钱购买了冗余，结果买到的却只是单一供应商边界内部的冗余。同一条线索也贯穿了那些至今仍在稳定运转的事物：诞生 29 年的 IceWM，一个不依赖守护进程的单一二进制文件；LibreOffice 那句一年 365 天都能用的单行玩笑；以及那台本可用两字节指令调速的 Coway 空气净化器，如今却非得把控制指令绕道互联网服务器走一圈，只为了让配套 App 有存在的理由。带有十一个依赖的软件或许更有趣，却也远不如零依赖的软件可靠，而整个行业正不断以最昂贵的方式重新领悟这个道理。

**一整天里，断言都跑在了证据前面，耐人寻味的是究竟谁在负责核查。** Amodei 在 IPO 路演上许诺十年内攻克多种绝症；Eli Lilly 的 Dave Ricks 回应称生物学图谱仍是一张白纸，随机人体临床验证才是决定周期的真正瓶颈——出钱做试验的人，当场纠正了正在募资的人。Edge0 推出了一款号称可在“笔记本”上运行的 145B 模型，但其内存门槛实际上是 36GB 起步的机器，格式也绑定单一厂商芯片。Unemployment Labs 发布了取证分析，指出中国实验室曾在受出口管制的 GPU 上初始化权重，但同时也严谨地声明，这并不足以证明芯片身处何地或是否涉及违法——这份克制反倒是最值得注意的地方。而一套 1,009 页的速记笔记本两天内被 AI 整理出号称包含数百条新定理的摘要，这同样只是关于文本的假说，而非数学意义上的证明，最终仍需世上屈指可数能读懂 Gabelsberger 速记法的学者逐一裁定。

**Nvidia 的新闻已经不再只是 Nvidia 自己的事。** 辞职是周四的旧闻；周五的新进展则是员工请愿、Reuters 披露第三段不当关系，以及新加坡政府发表声明称曾两次请求美方协助促使 Supermicro 配合其对 Megaspeed 的调查，却只得到“有限的信息或协助”。一家市值四万亿美元的公司因一场婚外情失去了创始人，如今却成了检验出口管制执法的风口浪尖，而华盛顿方面似乎无人愿意公开作答。今天的首页覆盖了这件事，也覆盖了 1937 年玻璃底片上的矮行星候选体、Utah Teapot 问世五十周年，以及一位 81 岁科幻作家摘得布克奖。五十年后，这其中只有两件事依然重要。不妨猜猜是哪两件。
