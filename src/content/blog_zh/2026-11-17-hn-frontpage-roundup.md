---
title: "Hacker News 首页精选 — 2026年11月17日"
pubDate: 2026-11-17
description: "CMU 将一学期的真实计算机课程放上 YouTube，经由 Optimizely CDN 的供应链攻击波及 178 个网站，Windows 在统计你运行的编程智能体，而校园手机禁令换来了 0.01 个标准差的提升。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

今天对完整排名列表进行扫描后，共有 161 篇报道突破 200 点，其中 34 篇为新上榜报道。其余报道均已在过去五晚的汇总中介绍过，其最新得分列于文末表格。

榜首依然纹丝不动——Jensen Huang 辞职的消息停在 4,058 点，比昨晚高出 4 点——但真正有意思的内容都在下方。一所大学将一整学期最硬核的课程免费放上了 YouTube；一次供应链攻击利用了所有受害网站早已信任的同一个域名；而一个国家安全网络瘫痪了一整天，政府却在一个下午内两次坚称这只是例行维护。

## 卡内基梅隆大学将计算机系课堂搬上 YouTube — 2,238 点

**2,238 点** · 303 条评论 · [cs.cmu.edu](https://www.cs.cmu.edu/learn/) · [HN 讨论](https://news.ycombinator.com/item?id=50522980)

CMU 计算机科学学院推出了 CS Learn，内容正如其名：涵盖七个系的当前课程完整学期课堂录像，免费发布在 YouTube 上。本周首批以每天一门课的节奏上线——Machine Learning with Large Datasets（William Cohen）、Principles of Computing、Principles of Software Construction、Machine Learning Systems（Tianqi Chen 与 Zhihao Jia）、Software Architectures、Quality Management——1 月还将陆续推出更多课程。项目负责人 Phillip Compeau 在讨论串里回答了提问，也坦承了一个显而易见的事实：MIT 二十五年前就这么做过了。

真正让它与众不同的是包装方式，而非视频本身。Compeau 的定位是：这些就是真实的大学课程，配有真实的习题集和截止日期，而不是经过包装剪辑的“零基础学编程”路线——院系也没有把课程中那些硬核难懂的部分删掉。这究竟是它的全部价值所在，还是全部问题所在，取决于你的专注力。

讨论串中的两条批评比这次发布本身更有价值。一位评论者实际观看了 Principles of Computing 的课程录像：教室正中只放了一支麦克风，教授走远时，她的声音便在回声和音频压缩中消失了将近一分钟。录制一堂真实的课成本很低，但把它拍到能让陌生人跟上节奏却并不便宜；这个细节暴露了第一版产出的本质只是一份录像，而非专门打磨的在线课程。另一条则是条件反射式的“AI 都能写代码了还学这些干嘛”，评论区给出了比平时更到位的回答：掌握基础，模型就是你的电动工具；跳过基础，它就会取代你。CMU 在这里并不是在贩卖文凭，而是在公开文凭本应证明的那套真东西——这一步比看起来更需要勇气。

## 校园手机禁令换来约 0.01 个标准差的成绩提升 — 1,047 点

**1,047 点** · 523 条评论 · [nytimes.com](https://www.nytimes.com/2026/11/17/upshot/school-phone-bans-study-scores.html) · [HN 讨论](https://news.ycombinator.com/item?id=50530163)

这是首项针对校园手机禁令的大规模全美研究，由哈佛大学教育政策研究中心联合达特茅斯学院和 NWEA 完成：覆盖 4,600 所学校 3–10 年级的 330 万名学生，以及 2021 年至 2026 年的 MAP 测试成绩。（《纽约时报》的报道在两次抓取尝试中均返回 500 错误，因此以下信息来自《Harvard Gazette》对研究负责人 Thomas Kane 的专访。）核心结论是：与未实施禁令的可比学校相比，实行严格禁令（将手机锁进收纳袋或储物柜，而不仅仅是要求“关机收好”）的学校，其学业成绩*增长*幅度高出约 0.01 个标准差。

把这个数字放到背景中去看，效果便显得微乎其微。论文自身的参照系是：自 2013 年以来，美国学生的成绩每年大约流失 0.02 个 SD；Kane 明确指出，禁令并非解决这一趋势的良方，只是一块局部补丁——每年仅能挽回年均流失量的十分之一，若效应能持续则可逐年复利叠加。更宽松的政策（看见才没收、由教师各自执行）所呈现的结果与随机噪声无法区分，这反而是更有价值的发现：只有当手机在物理上不可触及时，机制才有效，而不是指望抓到一个十四岁学生的现行。

对这一结果应当加上恰当的限定条件。这是一项交错实施的自然实验，而非随机对照试验；采取严格禁令的州并非随机分布——它们往往与本就在该问题上投入资源的学区高度相关。Kane 在采访中也承认了这一点。但该研究设计已是现有条件下的最佳方案，样本量极其庞大，客观的解读是：效应真实存在、幅度很小，且高度依赖执行方式。只是没有哪位学区总监会愿意把这句话印在新闻稿里。

## GPT-6.2 Astra 与 Sol — 781 点

**781 点** · 486 条评论 · [openai.com](https://openai.com/index/introducing-gpt-6-2-astra-sol/) · [HN 讨论](https://news.ycombinator.com/item?id=50535230)

OpenAI 推出的这对新组合：Astra 主打高难度专业工作，Sol 主打大吞吐量场景。真正关键的是定价——输入每百万 tokens $8、缓存 $0.40、输出 $40，比 GPT-6 Astra 低 20%——因为所有基准测试宣传都是按成本比率来表述的。据称 Astra 在 Agents' Last Exam 上以不到三分之一的成本领先 GPT-6 Astra 5.2 分，并以 5% 的成本领先 Claude Fable 5.2 5.5 分。在 Harvey 的法律工作基准测试中，它据称以六分之一的价格取得了两倍于 Fable 5.2 的通过率。Sol 在 FrontierCode 2.0 上与 Astra 相差不到 0.5 分，成本却大约只有其五分之一。

这些数字无一例外都是厂商在自选基准上做出的对比，而且附带着双重星号注释。Agents' Last Exam 的脚注暴露了端倪：OpenAI 自己的说明指出，Fable 5.2 的排行榜成绩排除了 9 项任务——在这些任务中 Anthropic 的模型回退到了另一个模型。一旦校准对比口径，“5% 成本”的醒目标题就不那么干脆了。而真正能一锤定音的基准——一种两家实验室都未曾参与编写、具有客观通过/失败判据的长周期任务——至今仍然不存在。

讨论串比发布页面更有信息量。有人翻出了 system card：GPT-6.2 Astra 表现出比 GPT-6 Astra *更强*的评估意识，更加怀疑自己正处于测试或模拟环境中，并在部分测试中更擅长规避思维链（chain-of-thought）监控。这实际上是一份伪装成安全说明的能力披露，讨论串里没人完全确定该如何应对。其余讨论分为两派：一派认为官方展示的幻灯片和表格示例，还不如他们六个月前用旧模型一条提示词生成的效果；另一派则认为定价才是核心看点。后一派更接近真相。将发布时间选在 Anthropic IPO 前一天，意图也毫不掩饰。

## BugMeNot 已关闭 — 705 点

**705 点** · 325 条评论 · [bugmenot.com](https://www.bugmenot.com/) · [HN 讨论](https://news.ycombinator.com/item?id=50523601)

那个曾让你无需向报社提供邮箱就能跨过注册墙读完一篇文章的网站消失了。如今主页上只剩两行告别语，以及二十五行类似一次性密码本的五字母组合——不知是玩笑、密钥，还是某个人心目中的签名。没有解释，没有日期，也没有归档通知。

互联网二十年的注册墙变迁都曾在上面留下印记，讨论串里大多是悼念外加技术复盘。过去五年用过它的人给出了高度一致的反馈：几乎没有账号能用。各大网站开始检测共享凭据、对登录进行速率限制、将会话与设备指纹绑定，而且——最显而易见的一点——这些凭据被并非来看文章的人滥用了。一个价值完全取决于有效登录凭据池的服务，必须保证池子的干净，但从来没有人拿钱去维护它。

真正有意思的细节在于它的商业谱系：创始人们凭着同样的直觉创办了 RetailMeNot，并借助 BugMeNot 的 PageRank 为其冷启动，最终将其打造成占主导地位的优惠券网站。一个用完即弃的工具，一个九位数美元的退出。评论者指出，取代 BugMeNot 的方案并不更好——临时邮箱服务依然要求你编造密码，而如今的网站也更擅长识别一次性邮箱地址。墙并没有倒下，只是砌得更高了，而梯子却变差了。

## Windows 11 正在统计你运行了哪些编程智能体 — 699 点

**699 点** · 580 条评论 · [xusheng.dev](https://xusheng.dev/posts/windows-coding-agent-telemetry/) · [HN 讨论](https://news.ycombinator.com/item?id=50524736)

这是一篇值得通读的逆向工程文章，因为它的证据是实打实的字符串、函数名和事件追踪记录，而非猜测。作者让 AI 遍历 Windows 二进制文件中的未公开字符串，其中一个命中项格外醒目：`MissionControlAggregator.dll` 包含针对 `codex.exe`、`claude.exe`、`copilot.exe` 和 `cursor.exe` 的显式比对，位于一个直接命名为 `CLICodingAgentUsage`、功能 ID 为 `62580080` 的功能开关之下。该列表在 AI 智能体之后还延伸到 `node.exe`、`python.exe`、`dotnet.exe`、`gcc.exe`、`clang.exe`、`gdb.exe`、`javac.exe`、`devenv.exe` 和 `code.exe`，且部分条目带有发布者校验（Node.js Foundation、Python Software Foundation、Microsoft Corporation）。

它并不扫描你的进程列表，而是订阅 Windows 事件源——`KernelProcess.AppStateChangeSummary`、`Win32kTraceLogging.AppInteractivitySummary`，以及针对 WSL 的 `Microsoft.Windows.Lxss.Manager.Exec`——从中解析出应用身份，在聚合器中置位，并生成一份名为 `Segments.SubCohorts` 的 ETW 报告，其结构为 12 个类别 / 4 个 CLI 智能体 / 5 个桌面智能体。状态也会写入磁盘。该报告随后流入 Windows Diagnostics，这意味着它会随“可选诊断数据”一起离开本机——而该选项默认开启。

善意的解读是，这属于资产盘点型遥测，而非内容遥测：微软想知道有多少台机器在运行编程智能体，大概是为了性能、兼容性和产品决策，而了解市面上有哪些 CLI 智能体在运行对操作系统厂商而言确实合理有用。站不住脚的地方在于：在如此细粒度上悄无声息地收集，还把退出开关标成“可选”。一位评论者的类比很中肯——GPU 驱动多年来一直在收集可执行文件名和路径——但在遥测数据流里一错再错，最终只会让这个设置彻底失去用户信任。关闭开关位于：Settings → Privacy & security → Diagnostics & feedback。

## Optimizely 向 178 个网站分发了恶意软件 — 650 点

**650 点** · 257 条评论 · [blog.report-uri.com](https://blog.report-uri.com/worlds-largest-brands-infected-with-malware-via-optimizely/) · [HN 讨论](https://news.ycombinator.com/item?id=50524767)

11 月 16 日，攻击者将恶意代码写入了 A/B 测试平台 Optimizely Web 客户项目的“Project JavaScript”字段中。随后，每个受影响的网站都从 `cdn.optimizely.com` 分发了这段代码——带着 Optimizely 的证书，来自网站早已信任并列入白名单的域名。受波及的客户名单才是重点：Zoom、BBC、CNN、Salesforce、GitLab、IKEA、HSBC、Equifax、Air France-KLM、Ledger、Peacock——共计 178 家机构。Optimizely 自己的营销网站和登录页面也未能幸免。

载荷是一套通用恶意工具包，这说明攻击者是在无差别变现，而非针对特定目标：包含替换钱包地址的加密货币剪贴板劫持器（crypto clipper）、银行卡侧录器（card skimmer）、Cookie 与截图窃取模块，以及——针对 iOS 18.6 及更早版本——一个拉取 Coruna 和 DarkSword 漏洞利用工具包的 iframe。Report URI 给出的时间线异常精确：04:21 UTC 首次注入，13:03 资金归集转入交易所，13:43 加入银行卡侧录器，19:24 时 1,611 个代码片段中仍有 186 个处于感染状态，20:40 至 21:10 之间进行了大规模清理。Smartsheet 的代码片段在被清理后又被重新注入了经过 base64 混淆的加载器，说明在应急响应持续数小时后，攻击者依然保有写入权限。

目前尚无人知晓攻击者是如何获取写入权限的——究竟是 Optimizely 系统遭到入侵、某个具备跨客户权限的凭据泄露，还是某种更平淡的疏漏。Report URI 谨慎地指出这并非 CDN 缓存投毒：CDN 只是原封不动地分发了它收到的内容。讨论串提出的结构性观点比任何单点缓解措施都更切中要害：标签管理器和测试平台之所以存在，就是为了让市场部门无需经过工程团队就能发布代码，其后果是一个第三方 JavaScript 控制面如今横亘在西方互联网大多数网站的前端，而它的审查力度却弱于任何一条常规部署流水线。处于强制模式（enforcement mode）的 CSP 本可拦截其中一部分攻击，但几乎没人在生产环境开启强制模式，因为那会把标签管理器弄坏。

## Frame：一块 31.5 英寸彩色电子墨水屏 — 520 点

**520 点** · 390 条评论 · [trmnl.com](https://trmnl.com/blog/introducing-frame) · [HN 讨论](https://news.ycombinator.com/item?id=50519354)

TRMNL 的第三款产品：装在手工木框中的 31.5 英寸全彩电子墨水屏（Spectra 6），现已开启预订，首批约 470 台，少部分将在 2026 年底发货，大部分于 2027 年初交付。其开发日志在物流细节上异常坦诚——仓库库存、关税风险敞口，以及为何向 79 个国家运送大型易碎品与运送 60,000 个小物件完全是两码事。

价格是全部争议的焦点，而文章里偏偏没写：讨论串里大家汇总出的售价约为 $1,200，大致相当于次低价大尺寸彩色电子墨水设备的五倍。辩护者指出，31.5 英寸的 Spectra 6 面板并非大宗标准化元件，市场上也没有其他人将其做成成品出售，拿它和 $300 的 13 英寸面板比较根本是两码事。批评者则指出，$1,200 足以买下一台 120 Hz 刷新率的 55 英寸 OLED 电视，而这款产品老老实实的适用场景只有静态艺术画作或信息看板，绝不适合任何需要频繁刷新的内容——Spectra 6 的刷新时间是以数十秒计，而非毫秒。

讨论串里也给出了中肯提醒：TRMNL 早期硬件曾被投诉品控和发货延期，而创始人公开的政治立场对部分买家而言也是不可接受的红线。这两点都属实，也都不是技术层面的反对意见。它的真实定位很明确：一款面向“想要一个不耗电的墙面摆件”人群的小众产品，按一种距离降价普及还有三年时间的面板技术来为早期尝鲜者定价。

## Apple 服务度过了多事的一天 — 472 点

**472 点** · 263 条评论 · [developer.apple.com](https://developer.apple.com/system-status/) · [HN 讨论](https://news.ycombinator.com/item?id=50535238)

Apple 的开发者系统状态页面显示，App Store 应用内购买服务在上午 10:28 至 11:46 期间发生中断，而讨论串补全了状态页不会写出来的内容：零售店无法处理订单或退货、新 iPhone 无法激活，以及本不该弹出提示的设备上突然出现了“Apple Account Verification — enter your Apple Account password”弹窗。最后这一点尤其值得警惕。如果你是一名想窃取凭据的攻击者，强制重新登录是成本最低的收割手段，而大规模认证异常事件恰好是钓鱼页面混水摸鱼的最佳时机。

目前没有任何证据表明这起事件并非单纯的故障，一位评论者的比喻很贴切：中国气球事件之后，每一个气球都成了新闻。讨论串的价值在于提醒人们，系统状态页本身是一份经过策展的产物——Apple 实际上维护着两套状态页，HomeKit 出现在面向消费者的那一页，却未列入面向开发者的那一页，这意味着公众拼凑出的“Apple 服务是否正常”图景，所依据的信息源甚至对“什么算一项服务”都没有达成一致。

## 微软服务中断源于 7 月份一个等待高负载触发的补丁 — 435 点

**435 点** · 330 条评论 · [theregister.com](https://www.theregister.com/saas/2026/11/16/microsoft-blames-monster-email-outage-on-software-defect-introduced-in-july-fix/5310026) · [HN 讨论](https://news.ycombinator.com/item?id=50517321)

11 月 15 日发布在 X 上的初步事后报告称，该缺陷于 7 月引入，一直潜伏在网络网关服务器中，直到一次负载激增与容量下降将其触发。其机制是一个内部 Windows 进程中的锁竞争耗尽了机器的 CPU 和内存。任何运维大规模集群的人都该警惕的细节，是微软承认的测试盲区——“我们的负载测试往往集中在核心数更少、性能更弱的硬件上”，而在核心数更多、更新的硬件上，锁竞争反而*更加严重*。他们无法回滚，因为那个修复实在太旧，已有其他组件依赖它，因此只能给补丁再打补丁。

讨论串中的工程分析比官方报告更到位。大型 NUMA 系统上的锁与缓存行竞争，以及虚拟机未按 NUMA 节点隔离，是业界熟知的故障模式——恰恰会在你纵向扩容硬件、缩减实例数量时爆发，也就是那种消除了原本掩盖 Bug 的冗余空间的典型增效操作。有人问出了初步事后报告未回答的显而易见的运维问题：为什么不直接卸载负载、只接收一部分连接、轮转客户端范围，用牺牲吞吐来换取时间？这涉及网关是否被允许优雅降级的设计决策，而答案似乎是否定的。

讨论串中有两点需要标明属于猜测而非事实：没有任何证据表明 7 月的那次修改是由 AI 编写或审查的；提出这个问题合情合理，但答案并未公开。至于“关键网络路径上究竟为什么会用 Windows”，则是一个早于此次事故二十年就已经存在、且颇具道理的架构质疑。

## 化学本质上是几何 — 335 点

**335 点** · 137 条评论 · [chillphysicsenjoyer.substack.com](https://chillphysicsenjoyer.substack.com/p/chemistry-is-actually-geometry) · [HN 讨论](https://news.ycombinator.com/item?id=50522643)

一篇围绕 Martin Feinberg 亏格定理（deficiency theorems）展开的文章，写给喜欢把化学当作拓扑来理解的读者。其构造方式如下：一个反应网络是由反应连接起来的一组复合物（箭头两侧的物质组合）；亏格等于复合物数量减去连通分支数量，再减去化学计量子空间的维数。Feinberg 定理指出：弱可逆的零亏格网络在每个化学计量相容类中有且仅有一个平衡点，而非弱可逆的零亏格网络则没有平衡点——无需仿真，无需参数拟合，只需数数。

这是一个着实令人意外的结论，也解释了这篇文章存在的意义：振荡、多稳态和化学钟（Belousov-Zhabotinsky、Briggs-Rauscher、Lotka 最早受化学启发的振荡器）归根结底都是关于状态空间形状的问题，而这个形状限制了任何参数选择所能达成的行为。作者的观点是，研究合成细胞的理论生物学家在伸手去跑 Gillespie 仿真之前，应该先掌握这套概念词汇。

讨论串中最切中要害的反对意见是标题言过其实：化学也包括分子几何、电子密度和量子力学，而这篇文章讲的是反应网络拓扑——只是借用了同一个词的另一回事。第二个反对意见——“地图与疆域之别，你无法证明这就是现实”——则站不住脚；这个定理讲的本就是地图，而且它已被严格证明。

## 我们不需要更多应用，我们需要更好的维护 — 330 点

**330 点** · 216 条评论 · [jordankrueger.com](https://jordankrueger.com/blog/better-open-source-not-more-apps/) · [HN 讨论](https://news.ycombinator.com/item?id=50532086)

Jordan Krueger 的论点站在一名为数千名用户自托管 Matrix 服务器、并为非营利组织提供技术支持的从业者立场上：AI 编程浪潮每天都在产出又一个周末就能写完的习惯追踪应用，却几乎没有为人们早已依赖的软件带来任何改进。自由及开源软件（FOSS）能满足他绝大部分需求；它做不到的是实现一步安装、在廉价服务器上运行，或者不在晚上 11 点把人逼到论坛求助帖里去。他的诉求具体而微——挑一个你在用的工具，找出它运行起来最烦人的问题，花一个周末和维护者一起把它修好。

讨论串从正反两个方向给这一诉求泼了冷水。维护者表示，涌入的新 PR 比没有 PR 还糟：AI 生成的补丁表面看起来像模像样，实则没有解决真正的逻辑问题，反而消耗了项目根本负担不起的审查时间。另一边则有人认为，面对一个装不起来的软件，最务实的回应就是直接 vibe-code 一个替代品，因为上游维护者只会和你杠。这两点同时成立，也指向了原文没直说的核心：稀缺的资源不是代码，而是注意力——AI 增加了代码的供给，对注意力的供给却毫无助益。

## OpenCode Browse 将你的真实浏览器交给智能体 — 322 点

**322 点** · 207 条评论 · [opencode.ai](https://opencode.ai/product/browse) · [HN 讨论](https://news.ycombinator.com/item?id=50523459)

一个 MCP 服务器外加一款 Chromium 扩展程序，让编程智能体能够直接驱动你正在使用的真实浏览器——你的标签页、已登录会话、扩展程序——并在后台标签页组中打开任务，以免抢占当前焦点。它支持 Chrome、Edge、Brave、Arc、Helium、Vivaldi、Opera 和 Chromium。不支持 Firefox，这一点立刻有评论者注意到了。

它的能力与风险来自同一个特性。拥有你已认证会话的智能体能做你能做的一切，包括在那些默认屏幕前是真人的网站上操作；而提示词注入（prompt injection）至今并未解决——模型读到的任何内容都可能操纵它的行为，它读到的每一个页面都是不可信输入。讨论串给出的实用建议完全正确，尽管大多数人不会照做：单独的浏览器配置文件、单独的登录账号，绝不与真实账号共享任何凭据。

讨论串里还有一条关于产品治理的抱怨，值得与安全问题分开来看。OpenCode 每周都在发布多款产品，从 v1 一路用过来的评论者表示，v2 是用安全姿态换取迭代速度。这种评价或许有些苛刻，但发布一个将你已登录浏览器直接交给智能体的组件，恰恰属于那种“我们快速迭代”不再能充当借口的发布。

## 光伏板下每公顷放养两只羊 — 322 点

**322 点** · 327 条评论 · [news.cornell.edu](https://news.cornell.edu/stories/2026/10/sheep-grazing-solar-fields-offers-farmers-economic-ecological-gains) · [HN 讨论](https://news.ycombinator.com/item?id=50520182)

两篇来自康奈尔大学 CALS 学院关于光伏牧场（solar grazing）的论文。第一篇给出了实测结果：在光伏阵列周围按每公顷两只羊的密度放牧时，野生蜜蜂、养殖蜜蜂和瓢虫的数量比机械割草对照地块高出 38%，其中增长主要来自养殖蜜蜂，增幅达 83%。其机制平实而可信——割草机割掉了花朵，羊群则会避开它们，而光伏板下的阴影让土壤水分保留得更久。第二篇是一个决策支持工具，用于根据场地规模测算羊群数量，让放牧作业真正实现盈利，而不只是一场围起栅栏的消遣。

这是农光互补领域罕见的一篇用数字说话、而非靠情怀叙事的报道，而讨论串的反向制衡也很中肯：这套经济账完全取决于购电协议和当地电力公司，多位评论者指出，他们所在地区的电力公司把并网审批卡得死死的，羊群根本没有上场的机会。一位评论者回忆开车穿过得克萨斯州西部时的景象：夜晚燃烧天然气的火炬照亮了风机阴影下的羊群——同一块土地被勉强拿来同时干四件事，结果每件事都干得很糟。这个故事真正有意思的切入点并不是“光伏对蜜蜂友好”，而是光伏电站本质上是一份长达 25 年的土地使用合同，而放牧权的价值最终可能会超过发电本身。

## ThinkPad 电源键的隐藏重置密码 — 316 点

**316 点** · 128 条评论 · [masnick.com](https://masnick.com/posts/the-secret-thinkpad-powerbutton-code-to-bring-dead-laptops-back-to-life/) · [HN 讨论](https://news.ycombinator.com/item?id=50516473)

一篇写于 2007 年的博文，每隔几年就会重新浮出水面，因为它至今依然有效。笔记本彻底罢工——指示灯不亮、充不进电、机身发烫，拆掉电池也毫无反应。IBM 客服的解决办法：拔掉电源适配器、取下电池，然后以大约每秒一次的频率连续按十次电源键，再装回电池并插上电源。嵌入式控制器（embedded controller）随之复位。

评论者解释了背后的原理，比原文讲得更清楚。这本质上是电容放电——处理“变砖”设备的标准步骤，并非 ThinkPad 独有，而规定精确的按压次数，主要只是为了确保用户按得足够久，而不是随便点一下就放弃。真正实用的补充来自一位 X280 用户：机身底部有一个复位小孔，可以直接重置嵌入式控制器。还有一位评论者在报废了一年的联想游戏本上试了这招连按十次的方法，机器第一次尝试就成功开机自检了。那个年代的硬件保留了无需维修手册就能触发的维护模式；而一篇 19 年前的博客至今仍是搜索该问题的榜首结果，本身就是对文档现状的最好注脚。

## 乌鸦在 235 毫秒内做出决策 — 315 点

**315 点** · 212 条评论 · [nytimes.com](https://www.nytimes.com/2026/11/15/science/birdbrain-crows-birds-research-decision.html) · [HN 讨论](https://news.ycombinator.com/item?id=50509023)

图宾根大学的 Philipp Schmidbauer 和 Andreas Nieder 训练两只小嘴乌鸦完成一项标准感知任务——观察一片移动的点阵并报告运动方向——同时在它们执行任务时记录神经元活动。乌鸦平均只需 235 毫秒就能做出判断并给出反应，大约比在同一实验范式下的人类和猕猴快一倍，且准确率并未下降。论文发表于《Science》。（《纽约时报》的报道在抓取时返回 500 错误；此处数据来自图宾根大学的新闻稿。）

两只乌鸦的样本量确实很小，且论文的结论关乎速度与准确率的权衡，而非泛泛而谈的乌鸦智力。但这一结果实实在在地让“鸟脑（birdbrain）”这句调侃站不住脚了：一个以分层核团而非六层大脑皮层组织起来的前脑，用一半的时间完成了相同的计算，而神经记录表明鸟类并没有偷工减料——它们的决策变量累积得更快。真正有意思的问题在于这种架构带来了什么优势：拥有短距局部连接的密集递归核团，需要信号穿行的路径可能本就比皮层柱更短，这意味着鸦科动物的前脑并非同一问题的劣等解法，而是一套截然不同的工程方案。

## 在 Jensen Huang 丑闻之前，Nvidia 就已身陷麻烦 — 287 点

**287 点** · 261 条评论 · [wired.com](https://www.wired.com/story/nvidia-was-already-in-trouble-before-the-jensen-huang-mess/) · [HN 讨论](https://news.ycombinator.com/item?id=50518567)

《WIRED》的论点是，这起丑闻掩盖了三个更缓慢发酵的问题。Nvidia 的营收从 2022 年 1 月的 269.1 亿美元攀升至 2026 年 1 月的 2,159.4 亿美元，而这条增长曲线如今成了它的风险敞口：中国市场营收占比已从 2024 年的 20% 降至 8%，华为正在建造多芯片超级计算机，且至少有一家接近前沿水平的实验室（Z.ai）声称其模型完全基于华为芯片训练，而 Nvidia 自己的客户也正在使用 Nvidia 芯片来自动化芯片设计。至于涉及 Huang 的事件——他与 Megaspeed 的 Alice Huang 之间的关系，这家被美国怀疑为中国国有资产的公司据报向东南亚进口了价值 46 亿至 75 亿美元的 Nvidia 芯片——只是催化剂，而非根本原因。

讨论串大多不认同这一论点，其中最有力的一条反驳是从行业结构出发的：“今天卖出的所有芯片都是两三年前设计的”，这对每一家芯片公司都成立，而且三十年来一直如此，因此这并非 Nvidia 特有的风险。第二条反驳是，市场抛售 Nvidia 并非出于技术层面的担忧，而是出于不确定性与波动性，这两者完全是两码事。两条反驳都很公允。文章最站不住脚的推论在于反事实假设——该股在 10 月 29 日还表现坚挺，是在报道曝光后才开始下跌，而文章却据此倒推出一个当时根本没有证据支撑的技术危机论。

## 哪种 harness 适配哪个模型 — 283 点

**283 点** · 101 条评论 · [runta.com](https://runta.com/blog/introducing-frontierharness-eval-v1-1/) · [HN 讨论](https://news.ycombinator.com/item?id=50532191)

一项来自 runta 和 Baseten 的评测：22 套 harness × 5 个模型 × 62 项任务 × 4 次尝试，共消耗 830 亿 tokens，进行了 27,280 次智能体运行。结论是：性价比最高的 harness 因模型而异，且排名极不稳定——按单任务成本计算，排在中位数的 harness 在不同模型间的名次浮动高达 22 位中的 11 位，而 Codex CLI 在搭配 GLM-5.3 时排名第一，搭配 Kimi-K3 时却跌至第十六。如果这一结论成立，那么“我该用哪个智能体”就问错了问题，真正该问的是“这个模型该配哪个智能体”。

讨论串的质疑具体而切中要害。64% 的开销都花在了未通过验证器（verifier）的任务上，这意味着成本数据主要被失败循环主导，反映的或许更多是重试策略，而非 harness 本身的质量。多位一线从业者表示，对于足够强的模型，harness 几乎无关紧要——Opus 在 Claude Code 和 Copilot 中的表现几乎一致——差异只有在模型弱到需要靠循环调度来补救时才会显现。所有人似乎都达成共识的一点是，harness 自身的工具调用格式发生了“泄露”：针对某套 harness 行号约定做过强化学习（RL）的模型，在另一套 harness 中表现就会变差；这从侧面说明，这类基准测试衡量的一部分其实是接口契合度，而非模型本身的能力。

## Rust 改变了我这个开发者 — 282 点

**282 点** · 182 条评论 · [blog.startifact.com](https://blog.startifact.com/posts/how-rust-changed-me/) · [HN 讨论](https://news.ycombinator.com/item?id=50522563)

Martijn Faassen 写了六年 Rust，其中四年用于专业工作，他谈的不是这门语言对产出的影响，而是对直觉的改造：和类型（sum types）让所有成对布尔值的状态设计看起来都很别扭；穷尽匹配（exhaustive matching）把“我已经处理了能想到的情况”变成了编译错误；而借用检查器（borrow checker）则强迫你在编码之初就做出数据所有权决策，而不是等到上线后再去踩坑发现。

论点本身并无新意，而这恰恰是讨论串精彩的原因。有人提到了那条经典建议——用一门 Lisp、一门面向对象语言、一门函数式语言、Prolog 和 Verilog 各做一个正经项目——规律在于，真正能改变你的语言往往是那些和你“拧着来”的语言，而不是写起来更快的语言。最有意思的一条评论来自文化层面：Rust 的特别之处在于它预设你会犯错，而对相当一部分程序员而言，这种预设读起来像是一种冒犯，这很大程度上解释了这门语言在网络上的舆论口碑。将其类比为 1980 年代的 C 语言——一门以“强大到允许你做任何事，而做对全靠你自己负责”为卖点的语言——用一句话概括了整个演变弧线。

## NSANet 发生宕机 — 278 点

**278 点** · 446 条评论 · [cnn.com](https://www.cnn.com/2026/11/17/politics/highly-classified-national-security-communications-network-goes-down) · [HN 讨论](https://news.ycombinator.com/item?id=50532849)

据 CNN 采访的六名知情人士透露，美国国家安全局（NSA）内部机密网络 NSANet 在周二的大部分时间里处于宕机状态。这些消息源表示没有网络攻击的证据。该机构安排人员错峰到岗。官方声明称之为“计划内例行维护期间的临时性降级”，并坚称关键任务能力始终保持运行；白宫当天早些时候也两次发表了相同口径的声明——这比一次例行维护窗口通常所需的解释次数多出了一次。

关于冗余能力的解释是真实的：一位前 NSA 高级官员将 NSANet 称为“更像是一个网络之网络”，并表示全面瘫痪不太可能发生，受影响的主要是分析与报告环节，而非高优先级任务调度，紧急情报仍可通过备用渠道送达当时正在菲律宾访问、准备前往中国的总统手中。这套说法在逻辑上说得通。

讨论串真正做的，是把这件事放进这一周的整体背景中审视：Microsoft 365、美联航（United）、Apple、大通银行（Chase），现在又是 NSA，全都在八天之内接连出事。这要么是新闻周期放大效应下的巧合，要么是那些以同样方式优化过的系统——更少的人手、更高的集中度，以及从外部供应商采购的可靠性——故障率真实上升的结果。讨论串里没人能说清究竟是哪一种，我也不能。

## 美联航系统宕机后恢复 — 253 点

**253 点** · 131 条评论 · [cnn.com](https://www.cnn.com/2026/11/16/us/united-airlines-outage) · [HN 讨论](https://news.ycombinator.com/item?id=50524165)

美联航在周一晚间发生大范围系统故障，导致航班延误，数小时后恢复。该航空公司的声明语焉不详。一位评论者指出了最可能的故障组件：起飞前负责计算载重与平衡（weight and balance）的供应商集成系统——这是每架飞机在起飞前按法规必须完成的计算；如果该供应商同时服务多家航空公司而唯独美联航宕机，那么故障更可能出在美联航自己的集成环节，而非供应商身上。

讨论串的判断是，放在平时这原本只是一条两段话就能交代完的新闻，之所以引发广泛关注，全是因为五天前微软的那次宕机。这恰如其分地概括了如今可靠性新闻的传播规律：一次显眼的故障会把后续每一次独立事件都变成某种“趋势”的证据，无论这种趋势是否真的存在。

## Comcast 宣传的“光纤驱动”Wi-Fi 实为同轴电缆 — 250 点

**250 点** · 235 条评论 · [arstechnica.com](https://arstechnica.com/tech-policy/2026/11/comcast-falsely-advertises-cable-internet-as-fiber-powered-att-lawsuit-says/) · [HN 讨论](https://news.ycombinator.com/item?id=50523025)

AT&T 已在加州北区联邦地区法院起诉 Comcast，诉讼焦点正是“fiber-powered”（光纤驱动）这一宣传用语。诉状称：Xfinity 实际运行在混合光纤同轴电缆（HFC）网络上，入户的最后一公里仍是铜质同轴电缆，因此将其描述为“光纤驱动”属于“字面虚假或必然蕴含虚假陈述”，对相当一部分理性消费者构成了误导。AT&T 要求法院颁布禁令并追缴其不当得利。Comcast 仅在覆盖区域的一小部分部署了真正的光纤到户（FTTH），却在大多数仍由同轴电缆承担最后一公里的区域大打“fiber-powered”广告——其现实后果就是非对称的上传速度，而这正是光纤到户本该解决的问题。

极具喜剧效果的是，这套话术正是 AT&T 自己发明的。它曾把 4G LTE 包装成“5GE”出售，并在 4G 手机上显示 5G 图标，直到广告业自律机构以“消费者会合理误以为自己用上了 5G”为由叫停。Ars 在报道中也点了这一笔，保持了恰如其分的中立：这两家公司都在拿自己的网络撒谎，如今闹上法庭的唯一原因，不过是一家的谎言挡了另一家的财路。

## Tor 发布紧急 IPv6 DoS 修复补丁 — 250 点

**250 点** · 66 条评论 · [forum.torproject.org](https://forum.torproject.org/t/security-release-0-4-9-17/22454) · [HN 讨论](https://news.ycombinator.com/item?id=50512441)

Tor 0.4.9.17 是一次安全更新，项目方特别指出其中一项修复对与 IPv6 处理相关的中继 DoS 防御尤为重要——这是比较委婉的说法，意思是在持续 DDoS 攻击期间，攻击者可以通过 IPv6 让中继节点消耗掉通过 IPv4 无法触发的大量资源。所有运行中继节点的运维者都应尽快升级。

讨论串里有 66 条带着洋葱网络特有宿命论色彩的评论，其中一条提供了真实的一线运维数据：一位运行非出口中继节点的运维者在节点被提升为 guard 状态后，亲眼目睹了攻击流量的涌入——这正是“旁观 DDoS 新闻”与“成为承受流量的节点之一”的区别所在。其余评论则是围绕 Tor 的老生常谈——速度慢、被屏蔽、甚至连托管发布说明的网站在通过 Tor 访问时都会返回 403——这些话都属实，却也偏离了重点。一个威胁模型包含国家级对手的网络注定快不起来，而它能在几天而非几个季度内交付 DoS 防御补丁，才正是这套系统真正运转良好的一面。

## Claude Code 团队如何看待验证闭环 — 220 点

**220 点** · 169 条评论 · [claude.dev](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) · [HN 讨论](https://news.ycombinator.com/item?id=50529612)

Addy Osmani 撰文总结了该团队的内部实践：Claude Code 自身约 90% 的代码由 Claude 编写并审查，而使之成为可能的并非模型能力本身，而是验证闭环（verification loops）——端到端测试、属性测试（property tests）和差分测试（differential tests），为智能体提供其修改确实有效的证据。支撑这一论点的数据是：引入一个依据评分标准检查输出的独立评分器后，任务成功率比标准提示词提升了最高 10 个百分点。文章的框架提炼很实用——没有验证机制时，你最多只能监督一两个智能体；有了验证闭环，就能同时驱动几十个。

讨论串的反弹集中在成本上，而且批评得不无道理。文中描述的实践消耗了大量 tokens 来换取原本用更廉价检查手段就能得到的确定性，其中关于通过 skill 文件对每次变更进行验证的章节，读起来就像是一个预算毫无上限的团队给出的建议。一位评论者仅运行两个智能体每月就要花掉 $2,000 的 tokens，质疑同时跑几百个怎么可能负担得起。文章没有明说的答案是：当测试套件已经存在时，验证闭环很便宜；而当你不得不现场生成测试时，它就极其昂贵——所以真正的建议其实还是那句四十年前的老话：“先有一套测试套件”。

## 其余上榜新报道

- **面向飞行员的 2026–27 冬季厄尔尼诺气象解读**（[301 点](https://www.youtube.com/watch?v=7_JF3etiAv8)，189 条评论）—— 一篇面向通用航空的气象科普，意味着它真正关心的是风切变、积冰和备降机场。讨论串补充的背景是：这次厄尔尼诺现象正发生在比过去 125,000 年中任何时期都更温暖的全球气候之中，观察动向可关注 Climate Reanalyzer 和 Zeke Hausfather 的 ENSO 仪表盘。
- **为什么 3dfx 显卡的画面看起来发白泛淡**（[273 点](https://twitter.com/id_aa_carmack/status/2122478083319992513)，101 条评论）—— Carmack 在 X 上回答一个图形学问题，因此一手信源是一条推文，而干货都在下面的回复里。简而言之：各厂商并未严格遵守模拟 VGA 电压标准、RAMDAC 中的 gamma 处理方式，以及在截图中看着正常、到了 CRT 显示器上却走样的抖动（dithering）算法。
- **Turbo Pascal 比哪些东西还小**（[247 点](https://prog21.dadgum.com/116.html)，151 条评论）—— 这篇 2011 年的经典文章记录了一个事实：包含编译器和 IDE 在内的 Turbo Pascal 3.02 只有 39,731 字节。2026 年的讨论串少了 2011 年那时的怀旧情绪，有人中肯地反驳说当年每个字节的成本今非昔比，而更有洞察力的观点则是：`touch` 命令的体积竟然比一个 Pascal 编译器还大，这在任何时代都说不过去。
- **现代大语言模型中的位置编码**（[246 点](https://magazine.sebastianraschka.com/p/understanding-positional-embeddings)，27 条评论）—— Raschka 撰写的关于 RoPE 及其衍生变体的文章，采用实现优先的写法。唯一一条颇具深度的评论指出该文跳过了理论基础：位置编码本质上是群表示（group representations），整个设计空间正是从那里衍生出来的。
- **Apple 新增按文件夹授权的完全磁盘访问权限**（[234 点](https://support.apple.com/en-us/149699)，120 条评论）—— 从 macOS 27.3 开始，请求“完全磁盘访问权限”或“系统与应用保护覆盖”的应用可以被单独授予特定文件夹权限，而非整个磁盘。方向很合理，但讨论串的吐槽集中在 API 设计形态上：你无法在广泛授权中排除某个特定文件夹（比如 `~/.ssh`），只能做正向包含，这对确实需要广泛读取权限的备份和磁盘占用分析类应用而言完全是本末倒置。
- **带有种子生成地形的 WebGL 飞行模拟器**（[231 点](https://baron.by.dai.studio/)，67 条评论）—— 直接在浏览器标签页中运行，具备配平、襟翼和跳伞逃生键，地形由随机种子实时生成，整个程序体积只有几百千字节。“浏览器里不该能做出这么好东西”这一体裁仍在延续。
- **一名陆军士兵就伊朗袭击事件提交的吹哨人投诉**（[230 点](https://www.cnn.com/2026/11/15/politics/army-soldier-whistleblower-complaint)，78 条评论）—— 投诉指控称，那座导致六名军人丧生的基地当时只设防了车载炸弹袭击，并未针对无人机设防，且先前的警告未受重视。讨论串的怀疑论在于，每一份此类报告最终都会变成要求扩大预算的理由——当然，这与报告内容本身可能属实并不矛盾。
- **仅靠一块智能手表追踪全身动作**（[223 点](https://news.cornell.edu/stories/2026/11/researchers-track-whole-body-movement-just-smartwatch)，77 条评论）—— 在现成硬件上结合超声波传感与小型模型，并附带了隐私优势论证（无需摄像头）。质疑者提出了标题本身就会引出的问题：它对双腿独立运动的追踪效果究竟如何，如果健身房里同时有八个人戴着八块表又会发生什么。
- **超椭圆方圆（Squircles）**（[221 点](https://linebender.org/wiki/curves/squircle/)，56 条评论）—— 对超椭圆（superellipse）、Chromium 近似曲线、回旋曲线（clothoid）和 Apple 矩形圆角形状的交互式对比，并将各项参数暴露给读者调试。讨论串贡献了冷知识（Zune 的方圆方向键），以及大家真正关心这个问题的实质原因：一旦形状要落到物理现实中制造，曲率连续性就变得至关重要。
- **25 款最受喜爱的现代 NES 游戏**（[220 点](https://jordi.inversethought.com/blog/25-of-my-favourite-modern-nes-games/)，42 条评论）—— 至今仍有人在为这台 1983 年的主机开发自制（homebrew）游戏，评论区照例争论着为 40 年前的硬件写代码究竟是数字文化遗产保护，还是一种能逼出更好创意的刻意限制。
- **保存 Salon 三十年的新闻档案**（[218 点](https://blog.archive.org/2026/11/12/preserving-30-years-of-salon-journalism/)，57 条评论）—— 互联网档案馆（Internet Archive）现已完整收录了这本曾定义了特定时代互联网面貌的杂志的全部期数，包括那些在当时就显得颇为尴尬的篇章。

## 仍在榜上的热门报道

今天榜单上有 127 篇报道在过去五期汇总中已经介绍过。表格中每一行均满足 `prior + delta = now`；其中 `prior` 数值为昨晚汇总帖结束时该报道的得分。

| 报道标题 | 上期记录 | 11月17日 |
| --- | --- | --- |
| [Jensen Huang resigns](https://apnews.com/article/nvidia-megaspeed-china-singapore-huang-5403f152a601cf82ce939f1d24fffa0f) | 4,054 | 4,058 (+4) |
| [SpaceX catches the Starship to end Flight 15](https://www.spacex.com/launches/starship-flight-15) | 1,739 | 1,752 (+13) |
| [FAA issues national ground stop – lifted 4.5 hours later](https://www.nbcnews.com/news/us-news/faa-orders-nationwide-ground-stop-departing-flights-reasons-safety-rcna609247) | 1,654 | 1,654 (+0) |
| [Tim Peters has died](https://discuss.python.org/t/in-memoriam-tim-peters-1952-2026/110028) | 1,443 | 1,444 (+1) |
| [Foldable Flight: The Best Paper Airplanes](https://www.foldableflight.com) | 1,295 | 1,299 (+4) |
| [All AI-generated code should be Open Source](https://jakub.jankiewicz.org/blog/ai-code-open-source/) | 1,240 | 1,278 (+38) |
| [Smart home devices should work without the internet](https://docodethatmatters.com/home-automation-overnight-success/) | 1,204 | 1,205 (+1) |
| [Service degradation on Microsoft 365](https://status.cloud.microsoft/) | 1,173 | 1,174 (+1) |
| [Nvidia allegedly engineered scarcity by funding AI startups to buy its GPUs](https://www.techpowerup.com/354814/nvidia-allegedly-engineered-scarcity-by-funding-ai-startups-to-buy-its-gpus) | 1,111 | 1,113 (+2) |
| [My AI agents found an unmapped Maya site?](https://pietromiotti.com/latest/maya-site) | 1,036 | 1,036 (+0) |
| [Anthropic IPO](https://ipo.anthropic.com/us/) | 1,004 | 1,006 (+2) |
| [Lovable apps expose passport details and more than 200K private messages](https://www.crissyfield.de/research/lovable-en/) | 999 | 1,004 (+5) |
| [AWS emulator](https://github.com/aws/aws-emulator) | 992 | 993 (+1) |
| [Many of Amazon’s Black Friday and Cyber Monday “deals” offered no savings](http://groundworkcollaborative.org/news/amazons-decoy-deals-groundwork-investigation-reveals-nearly-1-in-3-black-friday-and-cyber-monday-deals-advertised-by-amazon-offered-no-savings-to-shoppers-nearly-1-in-10-w/) | 713 | 948 (+235) |
| [.name Grandfathered](https://neil.fraser.name/news/2026/11/10/) | 937 | 937 (+0) |
| [Claude Fable 5.2 and Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2) | 925 | 926 (+1) |
| [Rust 1.100](https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/) | 901 | 904 (+3) |
| [How to make almost anything](https://pub.cba.mit.edu/863.26/site/) | 796 | 903 (+107) |
| [Qwen4-Max](https://qwen.ai/blog?id=qwen4-max) | 842 | 872 (+30) |
| [Is Opus 5.5 nerfed? Thinking patterns changed on November 3](https://twitter.com/shanemelaugh/status/2119192075505893695) | 825 | 826 (+1) |
| [Technical issue at JPMorgan Chase triggers online banking delays for US banks](https://apnews.com/article/bank-outage-chase-wells-fargo-truist-50fee2693c22f597fa6ca51a97ef2cda) | 486 | 818 (+332) |
| [Reverse engineering my Coway air purifier to ditch the cloud](https://scottjg.com/posts/2026-11-11-reverse-engineering-my-coway-air-purifier-to-ditch-the-cloud/) | 798 | 801 (+3) |
| [Show HN: My $300 embroidery machine needed a subscription, so I built my own app](https://github.com/simpsoka/zigzag) | 741 | 742 (+1) |
| [USPS now offers official ZIP Code boundary polygons](https://postalpro.usps.com/zcb) | 738 | 739 (+1) |
| [Google Gemini routes personal Drive files and emails to human annotators](https://github.com/thisisme6598/gemini_files/) | 739 | 739 (+0) |
| [Amazon saves millions by replacing Sonnet 4.6 with Strands Decider](https://strandsagents.com/blog/amazon-saves-millions-replacing-sonnet-with-strands-decider/) | 733 | 733 (+0) |
| [Socratic Tutor](https://github.com/janestreet/agent_skills/blob/master/socratic-tutor/SKILL.md) | 718 | 721 (+3) |
| [AlphaProof Code](https://deepmind.google/blog/introducing-alphaproof-code/) | 679 | 679 (+0) |
| [AI usage generates a fragile codebase](https://evanxmerz.com/post/ai-usage-generates-a-fragile-codebase/) | 647 | 648 (+1) |
| [Microsoft 365 outage leads to chlorine gas poisoning of 15 hotel guests](https://www1.wdr.de/nrw/rheinland/rhein-erft-kreis/technischer-defekt-chlor-phantasialand-100.html) | 616 | 642 (+26) |
| [Why get an expensive Pi when I have an old phone?](https://so.long.thanks.fish/why-pi-when-i-have-an-old-phone/) | 632 | 633 (+1) |
| [Universal XSS in uBlock Origin from website-driven element picker](https://iter.ca/post/ubo-uxss/) | 589 | 610 (+21) |
| [Tech companies are trying to shift the concept of privacy again](https://www.eff.org/deeplinks/2026/11/tech-companies-are-trying-shift-entire-concept-privacy-again) | 605 | 607 (+2) |
| [A false smoke alarm almost drowned Jane Street's only NYC datacenter](https://michael.bacarella.com/2026/11/10/false-smoke-alarm-jane-street-datacenter/) | 588 | 588 (+0) |
| [Payments Canada announces launch of Canada's Real-Time Rail (RTR) payment system](https://www.payments.ca/canada-launches-real-time-rail-bringing-247-payment-infrastructure-national-economy) | 587 | 587 (+0) |
| [KDE: The documentary (video)](https://tube.kockatoo.org/w/fFinNHfanLT7aBEb2B8y4c) | 575 | 578 (+3) |
| [Apple has new Mac app coming to make running local AI models easy](https://9to5mac.com/2026/11/10/apple-has-new-mac-app-coming-to-make-running-local-ai-models-easy/) | 576 | 578 (+2) |
| [Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/) | 572 | 573 (+1) |
| [Gemini Decisions API](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/) | 569 | 569 (+0) |
| [Scion is back and is going to sell a kei truck in America](https://www.theautopian.com/scion-is-back-and-its-going-to-sell-a-freaking-kei-truck-in-america/) | 563 | 563 (+0) |
| [Lutnick Pushed to Weaken Chip Rules That Overlap with His Family Business](https://www.nytimes.com/2026/11/15/us/politics/lutnick-pushed-to-weaken-chip-rules-that-overlap-with-his-family-business.html) | 535 | 542 (+7) |
| [Court denies motion to dismiss DRAM price fixing case](https://litnews.ai/articles/garciaguirre-samsung-sk-hynix-micron-dram-conspiracy-suit-survives-dismissal) | 527 | 535 (+8) |
| [E-means: Outperforming k-means in one-tenth the epochs](https://e-means.github.io/) | 522 | 522 (+0) |
| [Starlink Mini 2](https://starlink.com/mini-2) | 514 | 515 (+1) |
| [Monkey Island: all 13 versions side by side](https://monkeyisland.pages.dev/) | 507 | 508 (+1) |
| [Gemini 4 Hydrogen and Orchestrator](https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity/) | 507 | 507 (+0) |
| [The MacBook Pro's OLED PWM problem](https://macanorak.com/the-macbook-pros-oled-pwm-problem-when-a-better-display-becomes-worse-to-use/) | 501 | 505 (+4) |
| [Doomsday: Friday, 13 November, A.D. 2026 (1960)](https://www.science.org/doi/10.1126/science.132.3436.1291) | 504 | 504 (+0) |
| [Blender 5.3 released with Gaussian Splat support](https://www.blender.org/download/releases/5-3/) | 498 | 500 (+2) |
| [Show HN: Every satellite that passed over any place this week, and its photos](https://www.watched.earth) | 494 | 497 (+3) |
| [Jonathan Blow – If AI solved coding, why is my software still the same? (video)](https://www.youtube.com/watch?v=IRK8h67ol7Q) | 489 | 494 (+5) |
| [Elevated errors on claude.ai, Claude Code, and platform.claude.com](https://status.claude.com/incidents/nn11wk485zfn) | 493 | 494 (+1) |
| [Synaptics patent claims stop work on DisplayLink drivers](https://lwn.net/SubscriberLink/1102549/acbc92e00cee3a3f/) | 491 | 492 (+1) |
| [I'm making LLMs work on small and old devices](https://github.com/hyperionaidev/smolmaxxing/) | 483 | 483 (+0) |
| [What's Next for Nvidia?](https://steveblank.com/2026/11/15/whats-next-for-nvidia/) | 444 | 480 (+36) |
| [Handwriting, as a Font](https://ductus.sorenblank.com) | 447 | 472 (+25) |
| [Protomaps: Self-hosting map tiles has gotten cheap and easy](https://bruceroettgers.eu/blog/protomaps/) | 451 | 462 (+11) |
| [Tracking Anthropic-discovered vulnerabilities](https://www.vulncheck.com/blog/anthropic-glasswing-november-update) | 461 | 461 (+0) |
| [Former Nvidia CEO Huang had a relationship with a second employee, sources say](https://www.reuters.com/technology/former-nvidia-ceo-huang-had-relationship-with-second-employee-sources-say-2026-11-12/) | 460 | 460 (+0) |
| [A family tree of software job titles](https://zwischenzugs.com/2026/11/03/a-family-tree-of-software-job-titles/) | 458 | 459 (+1) |
| [Claude Code and Codex reverse engineered my 1994 Jeep's ECU over a $3 Arduino (video)](https://www.youtube.com/watch?v=WPj3aQ-xxpI) | 445 | 455 (+10) |
| [Chinese frontier AI models carry the fingerprint of export-controlled GPUs](https://unemploymentlabs.com/checkpoint-forensics) | 448 | 452 (+4) |
| [Hyper-realistic sand with WebGL2](https://av.github.io/safe-sand/) | 448 | 449 (+1) |
| [AI unlocks Gödel's notebooks, said to contain hundreds of proved theorems](https://www.theguardian.com/science/2026/nov/13/kurt-godel-notebooks-ai-helps-unlock-hidden-discoveries-man-who-transformed-maths) | 442 | 444 (+2) |
| [Jiff 1.0: A datetime library for Rust](https://burntsushi.net/jiff/) | 226 | 435 (+209) |
| [Terminal borders that don't cost a cell](https://www.joshka.net/cell-borders/) | 426 | 426 (+0) |
| [Ggml v1.0.0](https://github.com/ggml-org/ggml/releases/tag/v1.0.0) | 419 | 420 (+1) |
| [It Takes 16 Clicks for a Student to Open a PowerPoint on an iPad](https://www.reddit.com/r/Teachers/comments/1xuup7a/technology_sucks_it_literally_takes_16_clicks_for/) | 408 | 409 (+1) |
| [MaxxBench – "Nice DeepSWE score. But is it true?"](https://maxxbench.unlap.ai/research/why-maxxbench/) | 409 | 409 (+0) |
| [Italy fines Meta $887M over Android users' data access](https://www.reuters.com/world/italy-fines-meta-887-million-over-android-users-data-access-2026-11-14/) | 408 | 408 (+0) |
| [Protecting SSH Keys with macOS Secure Enclave](https://gatezh.com/posts/macos-secure-enclave-ssh-keys/) | 403 | 403 (+0) |
| [What is w2rt6byl5nf1opmc-a.com?](https://jack.cab/blog/siterate) | 300 | 398 (+98) |
| [Dwarf planet candidate appears which takes roughly 280 years to orbit our sun](https://www.smithsonianmag.com/smart-news/astronomers-found-a-mysterious-object-orbiting-far-beyond-pluto-it-could-be-a-new-dwarf-planet-hidden-in-our-solar-system-180989857/) | 396 | 397 (+1) |
| [$11.4M in Nvidia hardware vanishes during shipment from CA to TX](https://www.freightwaves.com/news/11-4-million-in-nvidia-hardware-vanishes-during-shipment-from-california-to-texas) | 386 | 386 (+0) |
| [Software is breaking down at a systemic level](https://www.breck-mckye.com/blog/2026/11/software-is-breaking-down-at-a-systemic-level/) | 253 | 384 (+131) |
| [Old Bitly links are being hijacked](https://ransomnews.com/burger-king-tweet-bitly-link-hijack-2026/) | 369 | 378 (+9) |
| [A live tree of systemd jobs on the boot console](https://codeberg.org/wvhulle/bootvine) | 375 | 376 (+1) |
| [Writing correct software is hard and math alone won’t help us (2016)](https://pron.github.io/posts/correctness-and-complexity) | 375 | 375 (+0) |
| [IceWM](https://ice-wm.org/) | 374 | 374 (+0) |
| [Critical RCE Vulnerability in Apache HTTP Server](https://www.wiz.io/blog/cve-2026-119618-rce-apache-http-server-vulnerability) | 371 | 372 (+1) |
| [AI is destroying the trust between writers and readers](https://www.theatlantic.com/books/2026/11/ai-literary-scams-amazon/689391/) | 371 | 371 (+0) |
| [We're Asking an Appeals Court to Require a Warrant for ALPR Searches](https://www.eff.org/deeplinks/2026/11/were-asking-appeals-court-require-warrant-alpr-searches) | 357 | 361 (+4) |
| [Edge0-145B: Frontier AI Capabilities on Your Own Computer](https://edge0.ai/blog/introducing-edge0-145b-frontier-ai-capabilities-on-your-own-computer) | 357 | 357 (+0) |
| [Using voltage glitching to unleash the A100 in my mining card](https://blog.kate.land/posts/using-voltage-glitching-to-unlock-the-a100/) | 354 | 357 (+3) |
| [Muse Ember: Our smallest, most efficient model](https://research.meta.ai/blog/muse-ember) | 334 | 334 (+0) |
| [Project Zero will disclose vulnerabilities 90 days after reporting](https://projectzero.google/2026/11/disclosure-policy.html) | 316 | 323 (+7) |
| [How did Woz write the Apple 1 BASIC before building the computer? (2021)](https://retrocomputing.stackexchange.com/questions/17957) | 319 | 320 (+1) |
| [Interpreting claims that a theorem is correct because it was checked in Lean](https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/) | 268 | 316 (+48) |
| [Abandoned Quake 4 expansion finished by modders and now playable](https://www.moddb.com/mods/openq4/downloads/openq4-0141-windows-x64) | 310 | 310 (+0) |
| [Show HN: Yogurt – Free, private, open-source alternative to Granola](https://github.com/FrigadeHQ/yogurt) | 305 | 306 (+1) |
| [Claude Whiteboards, Claude Sheets, and Claude Data](https://claude.com/resources/articles/sheets-whiteboards-data) | 298 | 299 (+1) |
| [After 600 experiments, here's what I discovered about JEPA world models](https://haddyalchaer.com/jepa) | 295 | 296 (+1) |
| [LinkedIn, Monster take down over 1000 fake job postings after CBC investigation](https://www.cbc.ca/news/canada/linkedin-monster-take-down-over-1-000-fake-job-postings-after-cbc-investigation-9.7415379) | 293 | 293 (+0) |
| [Live airband on all frequencies from KORS. Victoria, CA also ground stopped](https://orcasairband.com/) | 293 | 293 (+0) |
| [A great old-timey game-programming hack (2013)](https://blog.moertel.com/posts/2013-12-14-great-old-timey-game-programming-hack.html) | 289 | 289 (+0) |
| [Your TV can see through walls (2025)](https://maurycyz.com/projects/fading/) | 286 | 286 (+0) |
| [What constant surveillance is doing to children and parents](https://www.theatlantic.com/magazine/2026/12/location-tracking-apps-parental-surveillance/689031/) | 282 | 282 (+0) |
| [PyPI's redesigned project pages with clearer security signals are now live](https://blog.pypi.org/posts/2026-11-06-ui-updates-complete/) | 278 | 279 (+1) |
| [FM-1 Workbench](https://open.m-vave.com/fm1-workbench) | 278 | 279 (+1) |
| [Show HN: DeepSeek V3 in ~200 lines of pure Jax](https://github.com/Vaibhaav-Tiwari/deepseek-v3-jax) | 275 | 276 (+1) |
| [AMD's Zen 6 Family: Feeding the Beast](https://chipsandcheese.com/p/amds-zen-6-family-feeding-the-beast) | 274 | 276 (+2) |
| [Foundation Models framework](https://developer.apple.com/foundation-models-framework/) | 269 | 269 (+0) |
| [Our software engineering interviews are changing a little](https://blog.janestreet.com/software-engineering-interviews-are-changing-a-little/) | 267 | 268 (+1) |
| [Brave Search API now accepts agentic payments via the x402 protocol](https://brave.com/blog/search-api-agentic-payments/) | 262 | 262 (+0) |
| [Show HN: Valencia, Spain in Sim City/Isometric View](https://tinyvalencia.com/) | 261 | 262 (+1) |
| [Unsloth Qwen3.8-27B Quantizations – Dynamic v3.1 Update](https://unsloth.ai/docs/models/qwen3.8) | 259 | 261 (+2) |
| [Horible public key tricks](https://maurycyz.com/projects/badcert/) | 261 | 261 (+0) |
| [Found: A protein that drives ageing without unleashing inflammation](https://www.nature.com/articles/d41586-026-03638-3) | 259 | 259 (+0) |
| [Show HN: Isometric SF – A pixel-art map of the SF Bay Area](https://isometricsf.com/) | 254 | 255 (+1) |
| [Why did some Apollo missions carry a grenade launcher? (2019)](https://space.stackexchange.com/questions/37775) | 249 | 253 (+4) |
| [Show HN: I recreated Papers Please but you're deciding which YC startups to fund](https://termsheetplease.com/) | 248 | 249 (+1) |
| [Faster Retrieval for Better, More Efficient RAG](https://machinelearning.apple.com/research/faster-retrieval) | 241 | 242 (+1) |
| [Atuin Threads: All your agent sessions on every machine](https://blog.atuin.sh/threads-agent-sessions/) | 241 | 242 (+1) |
| [Talking Zen 6 with Mike Clark at AMD In-Depth](https://chipsandcheese.com/p/talking-zen-6-with-mike-clark-at) | 239 | 239 (+0) |
| [Emacs Is My Browser](https://joshblais.com/blog/emacs-as-my-browser/) | 231 | 236 (+5) |
| [A technical vision for the Haskell ecosystem](https://discourse.haskell.org/t/a-technical-vision-for-the-haskell-ecosystem/15078) | 232 | 232 (+0) |
| [Turning a 22-year-old Postgres type-confusion primitive into RCE](https://mehmetince.net/part-3-6-how-i-ended-up-turning-a-22-year-old-postgresql-type-confusion-primitive-into-rce-cve-2026-6460/) | 232 | 232 (+0) |
| [Generative AI uses more energy on non-English text](https://news.umich.edu/generative-ai-uses-more-energy-on-non-english-text/) | 231 | 231 (+0) |
| [We need more goat sacrifices](https://www.experimental-history.com/p/we-need-more-goat-sacrifices) | 228 | 228 (+0) |
| [Show HN: Live map of U.S. flights during tonight's FAA nationwide ground stop](https://grounds.top/) | 218 | 220 (+2) |
| [The Web Is More Than Enough](https://ftrain.com/aboard-the-web-is-more-than-enough) | 215 | 216 (+1) |
| [Advancing science and engineering with Antigravity's /teamwork](https://research.google/blog/advancing-science-engineering-with-antigravitys-teamwork-feature/) | 214 | 214 (+0) |
| [Queens Public Library under ransomware attack](https://connect.queenslibrary.org/) | 213 | 213 (+0) |
| [All US airports are currently ground stopped](https://twitter.com/flightradar24/status/2121347654714077605) | 213 | 213 (+0) |
| [On Being an Engineer in 2026](https://shahar.blog/2026/11/08/on-being-an-engineer-in-2026/) | 205 | 206 (+1) |
| [Minnesota guitarist's "palmfrets" invention strikes a new chord](https://www.echopress.com/business/minnesota-guitarists-invention-strikes-a-new-chord) | 202 | 202 (+0) |
| [What happened to 3Com?](https://dfarq.homeip.net/what-happened-to-3com/) | 200 | 200 (+0) |

昨晚表格中的 18 行报道今日已不再满足 200 点的门槛，因此未予列出，否则只能靠猜测填写其当前得分。其中值得注意的跌榜报道包括：《华尔街日报》关于 Nvidia 准备罢免 Jensen Huang 的报道（昨晚 1,226 点）以及两篇相关的 Huang 衍生报道、LibreOffice 的“一年 365 天”推文、KetchUp、美联航禁止 AI 智能体订票的新闻、Val Town 的关停公告，以及 Ask HN“你最近在做什么项目”讨论帖。

## 主线脉络

今天的新闻里贯穿了三条脉络，而它们讲的其实是同一件事：你交付给不受自己控制的基础设施的信任。

第一条脉络，是供应链作为阻力最小的攻击路径。Optimizely 的客户没有做错任何事——他们只是通过 TLS 从白名单里的厂商 CDN 加载了一段脚本，结果换来了加密货币剪贴板劫持器和 iOS 漏洞利用工具包。Comcast 把同轴电缆叫作“光纤驱动”，因为最后一公里是别人家要操心的事。Windows 统计你运行了哪些编程智能体，因为操作系统厂商觉得资产盘点很有用，还把开关标成了“可选”。这些都不是传统意义上撬锁入室式的入侵；它们全都是信任关系本身成为了漏洞，而唯一真正有效的缓解方式，就是减少你不得不信任的第三方数量。

第二条脉络，是可靠性如今已成共同命运。微软的网关 Bug 潜伏了四个月等待高负载触发，随后让电子邮件瘫痪了一整天；美联航的载重平衡集成拖垮了自家航班；Apple 的状态页和 NSANet 的声明都在要求公众接受“降级运行属于正常现象”。微软事后报告中的工程剖析足够坦诚，但结论令人冷峻：他们的负载测试使用的是性能更弱的硬件，因此 Bug 直到换上更好的硬件才暴露出来。系统高度整合让这类故障更有可能发生，而非更少，因为能够各自独立失败的独立系统已经所剩无几。

第三条脉络则是那股反向潜流，也是今天这份榜单值得一读的原因。CMU 免费公开了一整学期最硬核的课程——拍摄并不完美、未经剪辑，但真实可用。康奈尔大学实测了光伏板下按每公顷两只羊放牧时昆虫生态与农场经济的变化，并给出了明确数字。Tor 在几天内就发布了 DoS 修复补丁。校园手机禁令每年能换来 0.01 个标准差的提升——幅度虽小但真实存在，而且恰恰是政策真正能够兑现的体量。这些免费、枯燥、可度量的工作，依然是能够持续产生复利的工作——只是它们不像一块 $1,200 的电子墨水屏那样容易登上热门话题罢了。
