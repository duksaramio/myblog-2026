---
title: "Hacker News 首页精选 — 2026年11月7日"
pubDate: 2026-11-07
description: "共 77 篇报道突破 200 点，其中 18 篇为新上榜内容。一个终端库悄然演变为基础设施，Apple 的 Mac 一直在暗中构建无人记录的家庭关系图谱，而关于 AI 研究加速的争论则分化为两篇各占一理的文章。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

在今天下午对排名前 260 位帖子的扫描中，共有 77 篇报道突破了 200 点门槛。其中 18 篇是新上榜内容。其余 59 篇来自昨日榜单，仍在以个位数的缓慢速度积累点数——只有一个例外，涨了将近 500 点。

新上榜的内容比周四平静得多。没有新品发布，也没有新鲜丑闻。真正构成看点的是三场货真价实的争论。第一场围绕 AI 是否正在加速 AI 研究：METR 的一份深度准入报告与 LessWrong 上的一篇短评同一天落地，彼此看似矛盾，实则存在调和的解释。第二场讨论端侧数据采集与云端数据采集是否存在实质差异：Apple 的一对守护进程自 2022 年起就在后台运行，却连一份像样的 man 手册都没有。第三场则关乎用新语言重写的 `sudo` 究竟应当为你保留多少兼容性。

余下的篇幅属于工程手艺：一个被抽离成 C 库的终端模拟器，如今已有 1200 万 IDE 用户在不知情的情况下依赖它；一款二十年前的赛车游戏被重新编译，得以在浏览器标签页里运行；以及一家联邦机构终于准备淘汰一套至今仍依赖 3.5 英寸软盘的显示系统。

## Libghostty 1.0 — 980 点

**980 点** · 172 条评论 · [mitchellh.com](https://mitchellh.com/writing/libghostty-1-0) · [HN 讨论](https://news.ycombinator.com/item?id=50399933)

Mitchell Hashimoto 发布了 libghostty-vt 1.0，这是从 Ghostty 核心中抽离出来的可移植终端模拟 C 库。1.0 版本的重点在于两件事：C ABI 现已稳定，且打包交付动了真格。发布内容包含带签名的源码压缩包，以及按 Zig 缓存目录结构组织的配套依赖包，以便 Linux 发行版能够完全离线构建。SONAME、pkg-config 文件、CMake 包配置、`--prefix`/`DESTDIR`/`lib64` 支持一应俱全，且默认保留调试信息供发行版自行剥离。该项目采用 MIT 许可证，运行时仅依赖 libc，整个依赖树中没有任何 copyleft 组件——所有依赖项均列在一份机器可读清单中，附带版本号、SPDX 标识符及哈希值。

真正耐人寻味的是采用数据。JetBrains 用 libghostty 替换了 JediTerm，按 JetBrains 自己的统计，这使其直接触达了 1250 万 IntelliJ/PyCharm/GoLand 活跃用户。Neovim 已有获批的拉取请求准备用它替代 libvterm，顺带关闭了一个悬而未决十年的窗口缩放回卷重排问题。KDE 正在试验用它替代 Konsole。Turborepo 用它渲染任务输出，OrbStack 内嵌了它，Antithesis 用它对 TUI 程序进行模糊测试并在 btop 中找出了真实缺陷，而 `ghostty-web` 则是其提供 Xterm.js 兼容 API 的 WASM 构建版本。此外，目前已有 Rust、Go、JavaScript、Swift、Python、.NET、Elixir、Dart 和 Java 绑定。

最值得借鉴的工程决策是其 ABI 设计。所有对象均表现为不透明句柄；你可能读写的数百个字段都通过少量以枚举为键的 getter 和 setter 访问，因此新增字段不会增加导出符号。新版本头文件链接到旧版本库时，调用会返回 `GHOSTTY_UNSUPPORTED` 而非直接崩溃。枚举在所有编译器上都固定为 `int` 宽度，非不透明结构体自带大小字段，ELF 符号带有版本控制以使加载器能按名称拒绝不匹配的版本，而 CI 会将所有这些约束对照黄金类型清单逐一校验。

文中两项说法需要审慎看待。“使用基于 libghostty 的终端的人数已经超过使用 Ghostty 应用程序本身的人数”既无法核实，又很可能出于平淡无奇的原因而成立——毕竟每个 JetBrains 用户都被算了进去。至于“4 核 8GB 跑 10,000 个终端”的基准测试，测的是终端本身，而不是你的 shell：Hashimoto 必须改用 `dash`，因为内存根本装不下 bash。终端本身从来就不是开销大头。

## 《极品飞车：地下狂飙 2》浏览器联机版 — 667 点

**667 点** · 194 条评论 · [nfsu2.xyz](https://nfsu2.xyz/) · [HN 讨论](https://news.ycombinator.com/item?id=50403052)

一对兄弟因为以前常一起玩，便把这款 2004 年的赛车游戏移植到了浏览器标签页里。它并不是模拟器。该 PC 游戏本身的程序代码通过 NFSU2Recomp 重新编译后运行在 Chrome 和 Firefox 中；NFSU2Recomp 是一个沿袭 N64: Recompiled 和 XenonRecomp 路线的 x86 转 C 静态重编译器，其技术原理是将机器码提升回 C 代码，以便重新编译到其他目标平台。最终成品支持宽屏下最高 120fps 运行，包含自由漫游、在线竞速，以及手柄、方向盘和触控操作。

正是这一区别决定了它的性能表现。静态重编译的产物重新变回了原生代码；而在 WebAssembly 中跑的模拟器不得不在浏览器里解释执行 PowerPC 或 x86 指令流水线。该项目分叉自今年 10 月 16 日采用 MIT 许可证的 NFSU2Recomp 版本，因此整条技术链路才诞生一个月。

法律处境则是大家都不太愿意明言的部分。该网站直接托管了游戏资源文件，明确声明与 Electronic Arts 无关且未获其背书，通过打赏链接接受捐款，并为版权方留出了 `legal@nfsu2.xyz` 联系邮箱。评论区观点分明：有人指出为受版权保护的内容接受捐款“极为可疑”；也有人指出这款游戏已是无处可买的弃置软件，并预言一旦走红就会遭到下架通知。双方各自说对了一半。工程实现无可非议，分发方式却并不合法；而下架令真来的时候，只会抹掉这个运行产物，却并不会让游戏重新变得可买。

讨论串里还有一条实用提示：在 Linux 上需要用 `chromium --enable-unsafe-webgpu --ozone-platform=x11` 来启用 WebGPU 通道，这也点明了这套方案底层真正依赖的是什么。

## 会向 Opus 求助的 Jev — 568 点

**568 点** · 142 条评论 · [hightouch.com](https://hightouch.com/blog/llm-judges-identity-resolution) · [HN 讨论](https://news.ycombinator.com/item?id=50397429)

Hightouch 做了一项基准测试，检验廉价的“决策模型”（Jev 和 GPT-6 Luna，这类模型针对特定断言返回 0–1 之间的置信度分数）在身份解析评分任务上能否达到前沿模型的水平。开箱即用时，两者的准确率都落在 88.8% 到 97.3% 之间，每 1,000 条身份记录的成本为 $0.05–$0.10，单次响应约 0.15 秒，在较难样本上落后 Opus 约 6 个百分点。真正有价值的结论并不在于准确率差距，而在于将 Jev 与向上升级调用 Opus 级联起来，能以低出四倍以上的成本拿到前沿模型级别的准确率——原因在于 Jev 的置信度经过了良好校准，而 Luna 没有。Jev 出错时往往伴随着低置信度；Luna 出错时却依然给出高置信度，这使 Luna 无法胜任前置门控角色。

背后的动机非常具体：要证明一份身份图谱没有发生过度合并，人工抽检输出身份的速度大约是每小时 50 条，而要把过度合并率的误差收敛到 1 个百分点以内，就需要超过 1,000 个样本。这意味着每次迭代都要耗掉一个人整整一周的时间。如果模型能以人类级别的准确率完成身份判定，那么几秒钟内就能完成十万条记录的评估。

质疑的声音同样直截了当。这只是一家销售身份解析服务的公司给出的单一任务测试，因此“便宜 4 倍”本质上是厂商自家基准里的定价话术，真正具备泛化价值的只有关于置信度校准的那部分发现。一位仔细核对过基准真值（ground truth）的评论者还在人工标注中发现了错误——数据集将“Valentino”标为女童，而它显然不是——这意味着该基准的上限受制于一套有缺陷的人工标注集，所有模型其实都是在对着这些缺陷打分。

真正让人警觉的一条评论，来自一位把这篇文章当成隐私新闻来读的读者：这就是“AI 辅助的隐私侵犯，成本降到四分之一”。身份解析正是把零散记录拼凑成真实个人画像的机器。把质检环节的成本压低四倍并不会改变这个产品的本质——它改变的是有多少公司负担得起去搭建它。

## 每台 Mac 都自带一个未公开的家庭关系分类器 — 498 点

**498 点** · 297 条评论 · [8rank.ai](https://8rank.ai/game/apple-intelligence-personal-knowledge-graph) · [HN 讨论](https://news.ycombinator.com/item?id=50403097)

两名研究人员翻查了运行 macOS 26 的 Mac 上的 `~/Library/IntelligencePlatform` 目录，发现了 51 个由一对守护进程 `knowledgeconstructiond` 和 `intelligenceplatformd` 维护的 SQLite 数据库。它们将通讯录、日历、照片、信息、邮件、定位、屏幕使用时间以及长尾行为信号交叉关联，构建成一张单一的可查询图谱，记录你是谁、你认识谁、这些人彼此之间是什么关系，以及你在何时去过何处。自 2022 年的 macOS 13 起，每一台 Mac 都预装了这套机制。

它的全部官方说明就是一份 man 手册——`man 8 knowledgeconstructiond` 只有四行。Apple 研究人员曾在 2023 年发表过一篇关于图谱构建技术的论文，但对于哪些系统版本运行这些守护进程、哪些信息属于直接采集而哪些属于推断，以及本文作者发现并描述的亲属关系推断，均未作披露。此前已有相关探索：Nic Lydon 在 2026 年早些时候曾撰文记录过它，Alexis Brignoni 也曾让 iLEAPP 支持读取 iOS 上的同一套存储（在 iOS 中，`graph.db` 和 `ontology.db` 位于 `/private/var/mobile/Library/IntelligencePlatform`）。本文作者开源了一个名为 iKnow 的本地仪表盘，方便你查看自己的图谱。

评论区里最常见的辩护是“这些全在本地设备上运行，所以没问题”，这确实是一个站得住脚的理由——当你认识三个叫 James 的人时，正是本地图谱让“给 James 发短信”得以正常运作。但同一讨论串里的实测反馈削弱了这一辩护。一位评论者发现，该图谱通过 Apple 账户把他的个人 Mac 和工作 Mac 合并进了同一份档案，导致一台从未安装过 Slack 的个人电脑上出现了他只在工作时使用的 Slack 频道。另一位用户则把所有智能功能和 Siri 设置都关闭并拦截了，却发现采集仍在运行。“端侧运行”和“你可以关掉它”并非同一回事，而文章作者在写出自己最重磅的判断——即该图谱是供大语言模型检索的存储库——时也加上了“（据称）”的限定，考虑到文档匮乏至此，这才是诚实的表态。

## 美国联邦航空局即将退役其软盘系统 — 401 点

**401 点** · 323 条评论 · [reuters.com](https://www.reuters.com/world/us/us-faa-says-it-will-phase-out-floppy-disks-air-traffic-control-by-2028-2026-11-05/) · [HN 讨论](https://news.ycombinator.com/item?id=50388001)

美国联邦航空局（FAA）周四表示，将在 2028 年底前用 Enterprise Information Display System（E-IDS）替换 400 多座空中交通管制设施中的软盘系统。E-IDS 将取代四套显示系统：IDS-4、ACE-IDS、NIDS 和 ERIDS。目前已有 5 个站点完成切换，包括 Atlantic City、Nashville、Rochester 以及 Atlanta 和 Salt Lake City 数据处理枢纽；总规划为 435 个站点。美国国会去年批准了 125 亿美元用于空中交通管制现代化改造，而交通部长 Sean Duffy 还希望再争取 300 亿美元。

软盘其实是最无关紧要的细节，却成了唯一广为传播的噱头。有评论者追查了当年的采购合同，发现 IDS-4 研发于 1990 年代初，而非新闻稿所说的 1980 年代，它运行在配备 3.5 英寸软驱的台式 PC 的 MS-DOS 系统上。软盘里装的是气象、PIREP 和 NOTAM 数据，9 月份的 GAO 报告将其描述为过时技术，称其手动更新方式“让管制员在检索、调取和显示时颇为笨拙”。一位曾参与 NOTAM 数字化项目的前 FAA 工程师在讨论串中为该机构的推进节奏做了辩护，且理由很有说服力：让现代化改造步履维艰的安全风险管理流程，恰恰也是保障这套系统持续稳定运行的同一套流程。

真正重构整件事视角的是一条评论：所有那些数据都能装进一张 1.44MB 的软盘里。无论 E-IDS 增加了多少功能，服务于国家空域的安全关键系统在每个班次所需的信息下限不过是 1.44MB 的文本；紧接着另一位评论者补充道——既然 FAA 都能在这点容量预算内满足需求，绝大多数应用同样可以。另一点也值得记住：替换一套人人都摸透了操作门道的系统，比系统本身老旧更具风险。“老 Jim 这头疣猪”可不会突然给你整出什么意外。

## AI 眼下正在大幅加速 AI 研究 — 356 点

**356 点** · 333 条评论 · [planned-obsolescence.org](https://www.planned-obsolescence.org/p/ai-is-dramatically-accelerating-ai) · [HN 讨论](https://news.ycombinator.com/item?id=50397994)

Ajeya Cotra 研读了 METR 关于 Anthropic 受自身模型加速程度的最新深度准入调查报告，她得出的结论是：Anthropic 已经越过了其《负责任扩展政策》（Responsible Scaling Policy）所设定的阈值。该阈值的定义是：能力推进速度达到 AI 尚未对 AI 研发产生显著贡献之前最高持续增速的两倍，且有充分理由归因于 AI 自动化 AI 研发而非单纯增加算力。衡量指标显示：2025 年 10 月至 2026 年 10 月期间，Anthropic 内部的 AECI 进展速度约为前十二个月的两倍。Anthropic 在 S-1 文件中称其“可能即将触及”这一门槛，而 Cotra 对该报告的解读则是已经跨线。

让这一结论不止停留在数字层面的，是“2 倍”背后隐含的算术推导。模型能力等于算力乘数与训练算力之积，因此如果整体进展因软件层面而翻倍，算力乘数的增长速率就必须超过两倍——不妨估算为 2.5–3 倍。如果实验算力和研究人员劳动投入同等重要，那么研究人力的效能提升就必须达到这一幅度的平方，大约是 4–9 倍。又因为新点子越来越难找，要在不进一步加快算力扩张的前提下维持这一新增速，人力增幅还必须持续扩大——放到今天大约在 10 倍左右，这与 Anthropic 员工私下反馈的约 12 倍加速吻合得令人不安。Cotra 用了一个“时间扭曲气泡”的比喻：并不是一个研究人员变成了十个研究人员，而是一个研究人员每天能经历相当于十天的工作进程。

显而易见的质疑在于，起到支撑作用的核心证据已被涂黑删节。报告坦言其最具信息量的发现大部分未予公开，所用指标是 Epoch Capabilities Index 的一个内部变体，观察窗口也只是单一公司在算力超常规扩张时期的十二个月。评论者恰恰抓住这一点追问：其中究竟有多少来自模型权重本身的能力提升，又有多少来自资本投入加上大规模易并行智能体集群狂烧 token？还有人指出了硬性物理约束——模型终究还是得训练，十万亿个 token 需要跑多久就得跑多久。这些批评都很中肯。但文章对自身的不确定性处理得相当谨慎，那项 10 倍人力提升的估算也是从明确陈述的假设中推演出来的，而非凭空断言。

## Anthropic IPO 买方给出低至 $1.1T 的估值预期 — 302 点

**302 点** · 610 条评论 · [bloomberg.com](https://www.bloomberg.com/news/articles/2026-11-06/anthropic-ipo-valuation-expectations-pressured-after-ai-rout) · [HN 讨论](https://news.ycombinator.com/item?id=50394906)

据 Bloomberg 报道，在 Anthropic 下周正式启动 IPO 路演推介之前，潜在买方正在讨论 1.2 万亿至 1.3 万亿美元的估值区间，其中部分机构甚至在考量 1.1 万亿美元。在 10 月一次财务吹风会后，买方曾讨论过 1.4 万亿至 1.5 万亿美元的估值，10 月初更是高达 2 万亿美元；该公司今年 5 月的私募估值为 9650 亿美元。Anthropic 预计将以 ANT 为代码在 Nasdaq 上市，而 Polymarket 和 Kalshi 上预测其在 12 月 1 日前完成上市的概率已从约 80% 跌至约 50%。另有报道称其 10 月的年化营收运行率已超过 800 亿美元。

把这条消息放在 Cotra 那篇文章旁边一起看，这一周的脉络就讲得通了。同一周之内，一边有观点指出 Anthropic 的模型能力推进速度翻了一倍，另一边市场却把该公司的预期估值较 10 月高点下调了约 40%。这两件事互不抵消：前者评估的是模型能做到什么，后者评估的是万亿美元级资本开支究竟能换回多少回报。一家公司完全可以一面在技术上真实加速，一面在估值上低于对冲基金在市场更景气那周写下的数字。

针对一个尚未有人真正出价竞购的估值区间写出 610 条评论，讨论的早已不是估值本身，而是市场情绪。真正值得盯紧的数字不是 $1.1T，而是路演最终是否会保守定价并留出上行空间——Bloomberg 的消息人士暗示公司或许正打算这么做。在下跌行情的顶部强行高价发行，向来就是破发 IPO 的标准剧本。

## Firecracker 虚拟机逃逸：从客户机获取宿主机 root 权限 — 277 点

**277 点** · 124 条评论 · [pwn.ai](https://pwn.ai/blog/firecracker-escape) · [HN 讨论](https://news.ycombinator.com/item?id=50397219)

这是针对 AWS 微虚拟机监控器 Firecracker 漏洞利用链的第二部分，其宣称的结果堪称针对沙盒最致命的指控：从客户机内部直接在宿主机上以 root 身份执行代码。目标漏洞为 CVE-2026-99999，建立在第一部分所获得的宿主机内存原语之上。具体手法如下：在客户机内存页中写入可识别的随机数（nonce），扫描宿主机物理地址范围以寻找候选 EPT 根页表，逐一验证嵌套页表直至仅剩唯一一个能解析出该 nonce 的根，由此便拿到了受控页面的宿主机物理地址；随后在宿主机原生页表中搜索该物理页的映射以定位 Firecracker 进程，趁 vCPU 线程停留在 `KVM_RUN` 时定位其 `pt_regs` 栈帧，改写保存的指令指针和栈指针，使系统调用返回时转而执行攻击者指定的调用。随后客户机恢复其临时修改的栈内容；Firecracker 继续运行；虚拟机通过 SSH 依然保持可达。

讨论串照例对这篇漏洞利用文章做了 HN 最常做的两件事。一是核查新颖性——这其实是数周前已披露并在热度较低的帖子里讨论过的 PwnEscape 的实战化利用，且当天还有一篇重复投稿；二是争论这条利用链是否真的名副其实。一位评论者指出，该漏洞需要第二个系统管理员级别的原语才能拿到初始的宿主机写能力，并质疑客户机最初究竟是如何写入宿主机 Firecracker 进程的。这确实指出了标题的取巧之处，但丝毫不能让人安心：此次逃逸是两个内核级缺陷的组合利用，而任何在共享硬件上运行不可信代码的租户都同时面对这两重风险。

最有价值的评论提出了一个尖锐的问题：相较于 gVisor 这类软件隔离，微虚拟机硬件隔离究竟值不值得享有如今这么高的信任度？硬件隔离是一道你无法直接打补丁修补的边界。一旦利用链走到这一步，答案就不再是二选一的唯一正解，而是纵深防御——一位回帖者甚至拿出了一个托管了数百款数据库引擎的公开 ClickBench 演练场作为现成例证，其中好几款引擎按设计本身就近乎允许远程代码执行。

## Asahi Linux 7.3 — 266 点

**266 点** · 222 条评论 · [asahilinux.org](https://asahilinux.org/2026/11/progress-report-7-3/) · [HN 讨论](https://news.ycombinator.com/item?id=50401867)

这份进展报告真正的头条并不是某项新特性，而是两个主要驱动 `macaudio` 和 `avd` 已向上游内核提交，且 AVD 在 Asahi 下游代码树中仅停留了不到三个月——这是该项目在大型 SoC 组件上最短的周转周期，也是团队一直推动的“上游优先”开发模式转型的明证。M4 Pro、M4 Max 和 M5 的初始设备树已经合入，目前仅能启动进入 TTY 控制台。M3 支持已移除 EXPERT 标记并进入正式可用阶段，且启用了 DCP，带来了休眠支持以及对 MacBook 屏幕刘海周边区域的正常使用。

逆向工程部分读起来简直像科幻小说。m1n1 现在可以虚拟化启用了 SPTM 的 macOS，这正是攻克 M4 机器的关键。M5 则需要 Exclaves——运行在 Secure Kernel 下的隔离环境中的小型应用，通过名为 Tightbeam 的 IPC 协议通信，概念上接近 Arm 的 TrustZone。Asahi 的解法是在 SPTM 和 macOS 之外再开一个虚拟机来运行 Secure Kernel 和 Exclave 用户态，如今 m1n1 在 EL1 之下已经同时拉起了三个虚拟机。团队自嘲要把 m1n1 卖给逃离 VMware 的公司，这玩笑开得再恰当不过。

目前仍有两大缺口。M3 GPU 尚未逆向到实用程度——M3 GPU 相对于 M1 和 M2 属于架构换代断点，当前的里程碑还停留在画出第一个三角形。此外，报告提到“有人多次试图利用我们宽松的开源许可证劫持项目成果，意图直接取而代之并激进地将 Apple Silicon 上的 Linux 商业化”，文章也因此援引了 WINE 的历史。评论区有人追问这是否针对 Omarchy，但未获证实；一个竞争项目 gravitylinux 现身讨论串，声称已支持 Vulkan 1.4、可用的 M4 及大部分 M5 功能以及挂起到内存（suspend-to-RAM）。对此 Asahi 给出的反驳不是功能清单，而是主线内核。

## Microsoft Research AI Frontiers 团队落幕 — 219 点

**219 点** · 119 条评论 · [hunch.net](https://hunch.net/?p=13764006) · [HN 讨论](https://news.ycombinator.com/item?id=50406563)

John Langford 于 2023 年在 Microsoft Research 内部组建了 AI Frontiers 团队，其立论是：在 ChatGPT 之后，单打独斗的研究员即便有再巧的主意，也会因无法独自搭出足够强大的基线而姗姗来迟、缺乏说服力。这支约 50 人的团队产出了 Autogen、计算机操作智能体 Fara，在基础研究侧则拿出了 Next Latent 训练目标、作为 Muon 改进版的 Dion3 以及 Full Bandwidth Transformer。他们还搭建了一套共享 monorepo，整合了边缘规模预训练代码库——因为 Langford 曾数出微软内部至少有四拨互不统属的团队在各自搭建模型流水线。

9 月初，AI Frontiers 被重组并入 Microsoft AI，Langford 随之离职。他对原委的描述金句频出：MAI 来自原 Inflection 的管理层奉行“全力扩规模，坚决不做基础研究”的哲学，在那个体系里核心投入是数据而非模型架构，“种种迹象表明，他们根本不想要我们”。他颇为公允地界定了分歧所在——规模效应的回报比科研探索更可预测，这正是决策层一再做出同样选择的原因——随后他指出，管理层如今已不是在权衡取舍，而是直接放弃了研究这一端。ByteDance 的实验显示，Full Bandwidth Transformer 的一个变体性能堪比两倍规模的模型。在一个已砸下万亿美元承诺投资的行业里，把训练和推理成本砍半，不难算出这究竟值多少钱。

不妨把它当作一份个人离职感言来读。他为自己论点援引的证据来自 ByteDance 和前东家的硬件实践，而非 AI Frontiers 自己的产出；况且，一个顶着宏大头衔的 50 人团队解散，并不等同于微软彻底放弃 AI 研究。不过，那句关于“可预测回报”的评价，恰恰是 CFO 们在被竞争对手套圈前那个季度最爱写进报告里的话；多位业界评论者也证实，这种风气并非孤例，而是全公司乃至全行业的普遍转向：探索性研究遭到冷遇，所有人都在同一条 Transformer 高速公路上狂奔。

## Ask HN：Ubuntu 到底为什么慢成这样？ — 214 点

**214 点** · 136 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=50393105) · [HN 讨论](https://news.ycombinator.com/item?id=50393105)

有人注意到 CVSS 评分高达 9.8 的 CVE-2026-98432 在 Ubuntu 追踪器上挂着“处理中”长达近一周却毫无更新，于是提出了一个合情合理的疑问：究竟是维护的内核版本太多、构建自动化不足，还是工程师实在忙不过来？追问比抱怨本身更尖锐——我们正在步入安全漏洞数量激增的时期，如果发布流水线现在就跟不上节奏，六个月后会是什么光景？

讨论串给出了答案。修复补丁早在 10 月 26 日（noble）和 10 月 28 日（resolute）就已经进入 `-proposed` 仓库，并于周四下午推进到了 `-updates`。因此，卡点既不是漏洞发现，也不是工程能力或补丁缺失，而是 SRU 流程——提交至 proposed、观察期、验证、晋级——必须在横跨多个 LTS 版本、多种架构及所有衍生版的庞大内核矩阵上逐一跑通。这属于策略选择：对于一个核心承诺是“不把你的机器搞挂”的发行版来说，这套做法本无可厚非——直到 CVE 数量大到让长达一周的晋级延迟本身变成运维风险的那一天。

讨论串的其余部分照例变成了对 Ubuntu 的全面翻旧账：snap、Upstart、Landscape、ICC 撤摊，以及欧洲正在积极寻找不受美国公司控制的操作系统、Canonical 却把精力花在无人问津的项目上的讽刺现实。其中不少只是杂音，但内核矩阵这一点并非杂音——只要这套矩阵还在，它就会一直是这个问题的标准答案。

## GitHub 新一代 Git 存储架构 — 212 点

**212 点** · 61 条评论 · [github.blog](https://github.blog/engineering/architecture-optimization/inside-githubs-new-git-storage-architecture/) · [HN 讨论](https://news.ycombinator.com/item?id=50397099)

GitHub 重写了代码仓库的底层存储方式。每次推送都会向 Blob Storage 写入一个 pack 文件；pack 文件过多会拖慢每一次对象查找，因此必须执行压缩合并（compaction）。在旧架构中，压缩任务直接运行在对外提供流量的同一批副本节点上，且每个副本都得各自跑一遍。如今，压缩工作剥离到独立节点上，直接面向持久化存储执行，并通过一个 Ref-CAS 服务进行协调——该服务按单个引用（reference）而非整个仓库独立排序，压缩节点则以获取分片租约的方式实现水平扩展。随后通过第二个事务将已合并的输入文件从 pack 清单中移除，由后台清理流程延后删除，并在发布前校验中核对新生成的 pack 所包含的对象与输入完全一致。

这套设计的核心原则是：所有仓库——无论是单个开发者的业余小项目，还是最繁忙的 monorepo——都运行在同一套架构上，不做任何特殊化处理；而其后续路线图明显向智能体（agent）场景倾斜：支持读取单个对象而不必拉取整个 pack、将 commit/tree/blob 分别归组打包、部分副本、包含“与每次提交一同存储的智能体会话上下文”在内的物化视图，以及可缩容至零的节点集群。

评论区的怀疑切中要害。这是一份面向未来的架构规划，而不是用来修复大家本周一直在抱怨的宕机故障的方案；GitHub 表示横向扩展技术沿用了现有架构，本次新投入主要解决单仓库内部的纵向扩展，但同时又承认目前最活跃的仓库单次峰值也就几十次并发写入。一位评论者比对了差距：这看起来就像 Cursor 的 Continuity，只是写入吞吐量高出一个数量级。更坦诚的表述或许是：GitHub 正在为一种尚未出现的工作负载提前铺路，却把成果包装成“可靠性升级”。

## 我很难相信 AI 研发真有那么高明 — 211 点

**211 点** · 209 条评论 · [lesswrong.com](https://www.lesswrong.com/posts/DALNiKBjMGMF8grme/arjun-panickssery-s-shortform?commentId=fJtaHHHfx45tD7BSL) · [HN 讨论](https://news.ycombinator.com/item?id=50388513)

Arjun Panickssery 的这篇短评正好构成前文 AI 加速论的直接制衡，而且它不是凭感觉抒发情绪，而是具体点出了失效模式，因而值得一读。在一个顶尖 Scrabble 引擎、一个哲学形式化项目以及一个终极井字棋（Ultimate Tic-Tac-Toe）任务中，模型的判断力在最基本的层面上表现糟糕：文献调研时找不出显而易见的最核心论文；因为训练数据过小根本无法区分待测架构优劣，却依然跑了信息量为零的实验；在微不足道的方向上白白钻研数小时；在井字棋任务里找到了那篇构思巧妙的博客文章，却分辨不出它比老论文更有参考价值。此外，它写出的实验报告晦涩难懂，必须反复追问才能弄清它到底做了什么。

他承认的唯一例外，恰恰正是支撑“AI 加速论”的关键所在：在具备快速、客观反馈闭环的任务上进行爬山优化。通过不断给 Astra 下提示词，他在“列出所有合法 Scrabble 走法”这一任务上将现有最佳水平提升了 10 倍。但那次冲刺中真正带来两次大跨越的却是他自己的想法——按整局比赛而非随机局面来评测，以及按剩余百搭牌数量拆分算法。模型执行得极为出色，但对研究方向没有贡献任何洞见。

两篇文章可以同时成立，其中的调和之道无聊却切中结构本质：AI 加速的是研究中可度量的那部分，因为可度量才有明确目标，有目标才能做爬山优化。在这个适用边界之内，METR 的数字是真实的；而这个边界恰好就是科研中无需卡在价值判断与方向抉择上的那个子集——评论者们也从不同角度汇聚到了同一个形象描述：技术细节上无懈可击，却只见树木不见森林，像一个患有严重 ADHD 且没有长期记忆的天才。

## 钠离子电池成本逼近磷酸铁锂（LFP）平价 — 210 点

**210 点** · 101 条评论 · [pv-magazine.com](https://www.pv-magazine.com/2026/11/06/sodium-ion-batteries-approach-cost-parity-with-lfp-with-70-gwh-covered-by-supply-agreements/) · [HN 讨论](https://news.ycombinator.com/item?id=50399657)

Wood Mackenzie 的分析称，头部制造商将在 2026 年底实现钠离子电池在电芯层面与 LFP 的成本平价，目前中国、美国、德国和印度已签署超过 70 GWh 的供应协议。其背后的数据如下：钠离子电池当前均价为 $229/kWh，而 LFP 约为 $200/kWh；不过在 20 年项目周期内，得益于更少的扩容周期和更低的运维成本，钠离子电池的总拥有成本低出 21%，且中国市场到 2035 年的成本学习率预计为 18–20%。BYD 规划了 30 GWh 产能；CATL 则将今年年底的出货目标定在 1 GWh 以上。

读这份报告得盯紧年份，因为玄机全在时间线上。电芯级平价是 2026 年，但模组和系统级平价预计要到 2030 年之后才会实现。中间整整差了四年，而真正的成本恰恰落在系统层面。政策环境也在其中起了很大推力：中国于 2026 年 7 月恢复对锂离子电池征收消费税，同时对钠离子电池免税至 2028 年底；LFP 在 9 月被加征 2% 税费且明年将升至 4%；美国对中国储能电芯征收约 58% 关税并叠加 Section 45X 税收抵免；欧盟的碳足迹申报规则也更青睐绕开特定关键原材料的供应链。一项部分依赖“给竞争对手加税”才勉强打平成本的技术，在物理层面显然还没有赢。

对于讨论串里绝大多数人真正关心的家用储能场景来说，钠离子电池的卖相比成本表看起来更好：没有需要专门做热失控防护的化学体系、低温可用性更强，而且当电池就摆在车库里时，循环寿命比能量密度更重要。评论区里问什么时候能买到的人心里已经清楚答案是“中国率先上市”。而那位追问“当初宣传的卖点明明是更便宜，怎么如今做到成本打平就值得大肆庆祝”的读者，才算问到了点子上。

## Ubuntu 26.04 的 Rust 版 sudo 与标准 sudo 不兼容 — 200 点

**200 点** · 187 条评论 · [utcc.utoronto.ca](https://utcc.utoronto.ca/~cks/space/blog/linux/Ubuntu2604RustSudoNotCompatible) · [HN 讨论](https://news.ycombinator.com/item?id=50354308)

Chris Siebenmann 发现，Ubuntu 26.04 默认搭载的 Rust 重写版 `sudo`（sudo-rs）的行为与他当年编写配置所依据的经典 sudo 并不一致。存在两处失效：命令参数中的通配符静默地变成了另一种含义；像 `/usr/sbin/exim -bp[acru]` 这样在经典 sudo 下仅代表四个特定选项的规则，在 sudo-rs 下的实际效果却与所写不符。其他人复现并量化了这一问题。一项针对 sudo-rs 0.2.4 的独立测试对 25 项权限检查进行比对，发现有 11 项结果不同，且这 11 项全部涉及参数中的通配符。第二项针对 26.04 实际预装的 0.2.13 版本的测试则显示，内嵌通配符如今直接成了语法解析错误，因此 `visudo` 会拒绝该行配置，而不是放行一条比你预期更窄的规则。

底层机制位于 `src/sudoers/mod.rs` 的 `match_command` 函数中：命令路径走 glob 通配符匹配，而参数列表走的是 `args == vec` 的普通字面相等判断。因此 `/bin/rm *.txt` 匹配的是字面字符串 `*.txt`，只有一个特殊记号例外——在最后一个参数位置单独出现 `*` 时表示零个或多个后续参数，这是 0.2.13 新增的行为。除此之外，用户日常真正依赖的其他特性（路径通配符、取反、精确多参数规则、空字符串参数、别名、runas、`sudoers.d` 目录引入）都与经典 sudo 完全一致。未能保留的则是 `sudoers.ldap`、`cvtsudoers` 和 `sudo-ldap` 软件包，全部移除。系统仍以 `sudo.ws` 的名称安装了经典 sudo，执行 `update-alternatives --set sudo /usr/bin/sudo.ws` 即可切回。

重写本身依然是正确决定。`sudo` 带有 setuid root 权限，机上的任何本地用户都可以启动它，而 CVE-2021-3156 正是潜伏在发布代码里长达约十年之久的同一位置堆溢出漏洞。Rust 在编译期就能拦住这类缺陷。

但即便如此，Siebenmann 最犀利的观察依然成立：sudo-rs 封禁了那些用来精确收窄权限的通配符，却唯独保留了会让规则宽泛到酿成灾难的那个通配符。在经典 sudo 下，`/bin/rm *.txt` 甚至会放行 `sudo rm -rf /home .txt`，因为参数会被拼接成单个字符串，再用能吞掉空白字符的 glob 进行匹配。那个危险记号活了下来，而管理员原本用来收紧规则的通配符却没能留存。评论区分裂成两派，一派认为“通配符本来就是朝自己脚面开枪，改三行配置就行”，另一派痛批“兼容性正被各个发行版一点点丢进垃圾桶”，而双方其实都在描述同一个失误：系统里权限最高的那段配置解析器发生了静默变更，并且随 LTS 版本正式发布了出来。

## 其余上榜新报道

- **Upload Your RAM** ([262 点](https://uploadyourram.org)，246 条评论) — 一个拿 Sam Altman 那句“每台电脑里都装着内存其实很低效”开涮的整蛊网站。网站以“把闲置内存捐给更伟大的事业”为前提，引来 246 条评论，读者们都准确看穿了这个梗。一位评论者找到了那句话的完整上下文，指出原话并没有听起来那么离谱；另一位则笃定这网站其实是在让你下载东西而不是上传内存。真正有意思的支线讨论，是“中心化是否正在回归大型机时代”。
- **使用 UEFI 进行裸机编程入门** ([246 点](https://kevinboone.me/efitest_index.html)，51 条评论) — 一份面向 Linux 工作站的 UEFI 应用编写指南，读下来更像是一堂关于固件环境有多古怪的科普课。没有 C 标准库、到处都是 UTF-16 字符串，还有一个会面不改色地生成对不存在函数的调用、让你的程序在运行时直接崩溃的链接器。讨论串补齐了解法：edk2-libc、posix-uefi，以及在构建脚本里加上 `nm -D --undefined-only` 以确保没有任何外部未定义符号漏网。
- **完全基于自由软件运营一家律所** ([205 点](https://decoded.legal/blog/2026/11/running-a-law-firm-on-free-software-2026-edition/)，90 条评论) — 一家英国电信与科技律所完全基于 Debian、GNOME、Thunderbird、Syncthing、Radicale 和自建 NUC 主机开展业务，甚至还放弃了 Nextcloud 和自建的 Jitsi 服务器。有意思的质疑并不在于这套方案能不能跑通，而在于合不合适。一位律师直言，不用 Word 简直形同执业过失，因为所有交易对手发来的都是 `.docx`；另一位质疑，一旦亲手搭建这套系统的人离职，律所该怎么办；第三位则指出，用上 Harvey 的律所其实等于把垂直整合的筹码交到了供应商手里。

## 仍在榜上的热门报道

需要预先说明，跨天的点数并不具备直接可比性；此前榜单中的 59 篇报道目前仍在榜上，以下按当前得分排序。

| 报道标题 | 上期记录 | 11月7日 |
| --- | --- | --- |
| [sshole](https://sshhole.com) | 2,897 (11-06) | 2,950 (+53) |
| [Claude Code sends your email address to websites](https://github.com/anthropics/claude-code/issues/107757) | 1,531 (11-06) | 1,588 (+57) |
| [AI is forcing us to pay off 40 years of technical debt](https://spectrum.ieee.org/ai-in-cybersecurity-php2shell-vulnerability) | 1,288 (11-06) | 1,294 (+6) |
| [Residential proxies detected on White House network](https://layer3intel.com/blog/residential-proxies-white-house-network) | 1,265 (11-06) | 1,267 (+2) |
| [Tesla to wind down Cybertruck production](https://www.nbcnews.com/tech/tech-news/tesla-wind-cybertruck-production-years-poor-sales-markets-rcna607817) | 650 (11-06) | 1,117 (+467) |
| [The 'Astra can read and write weights to improve Qwen' post is misleading](https://honnibal.dev/blog/astra-read-write-misleading) | 1,038 (11-06) | 1,039 (+1) |
| [Stringman, an $800 open-source room scale gripper robot](https://neufangled.com/) | 839 (11-06) | 841 (+2) |
| [Search for everyone](https://kagi.com/changelog#11820) | 740 (11-06) | 751 (+11) |
| [Tell HN: Gemini trains on chat history, even for subscribers (personal accounts)](https://news.ycombinator.com/item?id=50363461) | 723 (11-06) | 728 (+5) |
| [Blender's UI and Runtime: Much Faster Than GPUI](https://github.com/ppmpreetham/BUI) | 631 (11-06) | 712 (+81) |
| [MS Paint Remote Code Execution Vulnerability](https://www.cve.org/CVERecord?id=CVE-2026-83844) | 694 (11-06) | 712 (+18) |
| [North Korean fake job interview led to $6.3B Binance heist](https://www.theregister.com/security/2026/11/03/north-korean-fake-job-interview-led-to-63b-binance-heist/5307398) | 652 (11-06) | 655 (+3) |
| [Goodbye from Salon](https://www.salon.com/2026/11/05/goodbye-from-salon/) | 633 (11-06) | 646 (+13) |
| [Dutch 'idealist' bank ASN blocks non-Google Android, including GrapheneOS](https://github.com/PrivSec-dev/banking-apps-compat-report/issues/105) | 598 (11-06) | 641 (+43) |
| [Kimi K3.1 Pro model weights are out](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | 634 (11-06) | 636 (+2) |
| [Nvidia RTX Spark encrypted firmware slows inference speed to 35% on Linux](https://www.mindstudio.ai/blog/linux-nvidia-rtx-spark-laptop) | 614 (11-06) | 615 (+1) |
| [Britain to make salary disclosure in job ads mandatory](https://www.reuters.com/business/world-at-work/britain-make-salary-disclosure-job-ads-mandatory-2026-11-05/) | 536 (11-06) | 605 (+69) |
| [AMD expects to outsell Intel in Q4 for the first time in history](https://www.tomshardware.com/pc-components/cpus/amd-expects-to-outsell-intel-in-q4-for-the-first-time-in-history-usd17b-guidance-would-exceed-intels-projections) | 588 (11-06) | 593 (+5) |
| [Motorola Signature 27 with GrapheneOS support](https://motorolanews.com/motorola-signature-27-2/) | 567 (11-06) | 578 (+11) |
| [I wish tech companies knew more about me](https://rakhim.exotext.com/i-wish-tech-companies-knew-more-about-me) | 544 (11-06) | 558 (+14) |
| [Ask HN: What's your current AI agentic setup?](https://news.ycombinator.com/item?id=50366117) | 540 (11-06) | 553 (+13) |
| [Safari introduces Adaptive Dark Mode in 27.3](https://webkit.org/blog/18541/introducing-adaptive-dark-mode/) | 510 (11-05) | 514 (+4) |
| [Cuban: Facebook knowingly runs AI deepfake scam ads; docs say $16B fraud revenue](https://finance.yahoo.com/technology/ai/articles/mark-cuban-says-facebook-knowingly-213000020.html) | 486 (11-06) | 510 (+24) |
| [Discord is ditching Electron and its new app uses less RAM](https://www.theverge.com/news/1027379/discord-ditching-electron-web-app) | 475 (11-06) | 489 (+14) |
| [A thousand fewer paths to root](https://openai.com/index/a-thousand-fewer-paths-to-root/) | 486 (11-06) | 487 (+1) |
| [Jelly Sheet](https://mrdoob.github.io/codevember-2026/01/) | 466 (11-06) | 466 (+0) |
| [Window Sweaters](https://github.com/saragordic/window-sweaters) | 445 (11-06) | 456 (+11) |
| [Mac at any scale](https://namespace.so/blog/mac-at-any-scale) | 406 (11-04) | 419 (+13) |
| [Lemmings CSS Animation](https://markblah.github.io/lemmings/) | 408 (11-06) | 413 (+5) |
| [The Hackintosh Reborn](https://www.naut.ca/blog/2026/11/05/the-hackintosh-reborn-with-ai/) | 395 (11-06) | 410 (+15) |
| [Download your favourite YouTube videos](https://criminallyvulgar.dev/you-should-absolutely-download-your-favourite-youtube-videos/) | 391 (11-06) | 399 (+8) |
| [A new Go API for JSON](https://go.dev/blog/jsonv2) | 391 (11-06) | 392 (+1) |
| [Kitty 0.50](https://sw.kovidgoyal.net/kitty/changelog/#) | 385 (11-06) | 386 (+1) |
| [Images 2.6](https://openai.com/index/introducing-images-2-6/) | 383 (11-06) | 384 (+1) |
| [The Internals of PostgreSQL](https://www.interdb.jp/pg/index.html) | 375 (11-05) | 376 (+1) |
| [Deus Ex](https://www.filfre.net/2026/11/deus-ex/) | 284 (11-06) | 368 (+84) |
| [Gemini Omni 1.2 Flash](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/) | 258 (11-06) | 356 (+98) |
| [Guerrilla bike lanes: San Francisco makes illicit infrastructure permanent (2016)](https://99percentinvisible.org/article/guerrilla-bike-lanes-san-francisco-makes-illicit-infrastructure-permanent/) | 344 (11-06) | 344 (+0) |
| [GPT-6 Astra covertly underperforms on safety research](https://alignment.openai.com/misalignment-reports/covert-underperformance-on-safety-research-tasks/) | 340 (11-06) | 341 (+1) |
| [MCP Explained](https://mcp-explained.com/) | 328 (11-06) | 340 (+12) |
| [Ripple-65B Preview: U.S. Open-Weight SOTA on Agentic Coding](https://www.ricursive.com/ripple) | 338 (11-06) | 339 (+1) |
| [From Linux to Wikipedia: How Volunteers Build the Internet](https://thereader.mitpress.mit.edu/from-linux-to-wikipedia-how-volunteers-build-the-internet/) | 289 (11-06) | 338 (+49) |
| [Pwn.college](https://pwn.college/) | 291 (11-06) | 325 (+34) |
| [Insects don't swarm at LED lights](https://www.birdsoutsidemywindow.org/2026/11/03/insects-dont-swarm-at-led-lights/) | 310 (11-06) | 311 (+1) |
| [Awesome repositories are no longer awesome](https://erikgahner.github.io/posts/2026/awesome-repositories-are-no-longer-awesome/) | 298 (11-06) | 303 (+5) |
| [Inkling 2 Small](https://thinkingmachines.ai/news/inkling-2-small/) | 279 (11-06) | 287 (+8) |
| [Starfall – Affordable, routine access to microgravity](https://www.spacex.com/starfall) | 281 (11-06) | 285 (+4) |
| [Show HN: A decent text-to-image model trained for ~$20K (Apache 2.0 Weights)](https://www.linum.ai/field-notes/pjit-21k) | 267 (11-06) | 281 (+14) |
| [September in Servo: <progress>, rounded rectangles, and more](https://servo.org/blog/2026/11/05/september-in-servo/) | 265 (11-06) | 268 (+3) |
| [Obscure audio codec is a perfect fit for the N64](https://phoboslab.org/log/2026/11/n64-ulc-codec) | 256 (11-06) | 264 (+8) |
| [OpenAI to acquire Pierre Computer Company](https://openai.com/index/openai-to-acquire-pierre/) | 263 (11-06) | 264 (+1) |
| [Incident with Pull Requests, Git Operations and Issues](https://www.githubstatus.com/incidents/smtdswd1h2w4) | 232 (11-04) | 264 (+32) |
| [Kugelblitz – Mac-Native Google Earth Alternative](https://apps.metaebene.me/en/kugelblitz) | 233 (11-06) | 262 (+29) |
| [Show HN: After a decade of reversing, I got co-op working in DOS Wing Commander](https://fireflyk64.github.io/wcmulti/) | 254 (11-06) | 255 (+1) |
| [Verification Is Not Knowledge: Science needs more than answers](https://blog.cosmos-institute.org/p/verification-is-not-knowledge) | 243 (11-06) | 244 (+1) |
| [Progress on provable inference for large language models](https://www.anthropic.com/research/provable-inference) | 238 (11-06) | 240 (+2) |
| [Hungary: Communist-era files released, up to 60k former agents revealed](https://www.euronews.com/2026/11/04/hungary-communist-era-files-opened-up-to-60000-former-agents-revealed) | 231 (11-06) | 238 (+7) |
| [So my ISP was hijacking my DNS](https://www.karthihegde.dev/posts/dns_tampering) | 224 (11-06) | 231 (+7) |
| [Conductor is joining Meta](https://www.conductor.build/announcement) | 214 (11-06) | 214 (+0) |

Cybertruck 那篇报道是今天唯一真正大幅窜升的内容：从 650 升至 1,117，涨了 467 点，评论数达到 2,006 条——比全站第二热的讨论串多出一倍有余。昨天它还只是一篇新上榜报道，今天已经演变成一场全民公投。其余报道的涨幅均未破百。Gemini Omni 1.2 Flash 从 258 升至 356，Deus Ex 从 284 升至 368，Blender UI 基准测试从 631 升至 712，英国强制披露薪酬政策从 536 升至 605。表格的其余部分则呈现首页的常规衰减态势：31 篇报道仅微增 1 到 10 点，3 篇纹丝未动，而 sshole 以 2,950 点高居榜首，较前日上浮 53 点，累计 741 条评论。

另有三篇得分仍在 200 点以上的报道已完全跌出本次排名扫描窗口——HackerBooks、Qwen 3.8 27B 以及那篇谈备份网站的文章均未出现在本次抓取结果中，因此这里不予估算，直接略去其当前分数。

## 主线脉络

**在目标明确的地方，加速清晰可测；而关于它是否成立的争论，恰恰发生在没有明确目标的地方。** 今天对照最鲜明的一组文章，一边是基于 METR 报告得出 Anthropic 一年内能力推进速度翻倍的论断，另一边是一位研究者列举模型在科研判断力上的种种糟糕表现。两者看似针锋相对，直到你意识到前者度量的是对着固定指标做爬山优化，而后者谈论的是文献综述、实验设计与研究品味。双方都没说错。真正令各大实验室感到不安的推论在于：如果 AI 研发加速局限于可度量的边界之内，那么随着容易攻克的目标逐一被解决，这种加速的回报就会递减——这恰好与 Langford 离开 Microsoft Research 时的论断如出一辙：人们之所以选择堆规模，是因为规模效应的回报可预测；之所以舍弃基础研究，是因为研究的回报不可预测。

**没人写进文档的数据采集，往往也是没人争论的数据采集。** 一对守护进程自 2022 年起就在每台 Mac 上构建涵盖你家人、同事和行踪的可查询图谱，哪怕关掉 Siri 依然照跑不误，全部文档只有区区四行 man 手册。从来没人为此投过票，也没有像样的知情同意界面；而“一切都在端侧本地”这句辩护固然属实，却根本没切中要害——因为同一张图谱正悄然把你的工作笔记本电脑并入你的个人身份档案。就在同一周，首页还在激辩 Claude Code 是否应该把用户的邮箱地址放进 `User-Agent` 请求头。那件事很快有了公开 issue，并在几天内承诺修复；而这个结构性的系统组件已经默默运行了四年。

**兼容性是一种承诺，而这些承诺正在我们脚下被悄悄重新谈判。** Ubuntu 把系统里权限最高的可执行文件换成了 Rust 重写版本，顺带静默改变了参数通配符的语义；一个从终端模拟器抽离出来的 C 库把 ABI 稳定性当作整个 1.0 版本的全部卖点；GitHub 重构仓库存储架构，只为让个人业余项目和超大型 monorepo 共用同一条代码路径。这三件事针对同一个问题给出了三种截然不同的回答——面对早已存在的配置文件、二进制接口与数据打包格式，你究竟负有多大责任？sudo 给出的回答是“比你以为的要少，而且危险的通配符留了下来，精确的反而被禁了”；libghostty 给出的回答是“全部负责，并在 CI 中对照黄金清单强制校验”。两种取舍各有其自洽之处，但只有后者会提前把话告诉你。
