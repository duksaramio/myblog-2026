---
title: "Hacker News 首页精选 — 2026年12月14日"
pubDate: 2026-12-14
description: "三家厂商在同一天发布计算机操作智能体，GitHub Sponsors 被曝扣留开发者款项，Azure 存储代理漏洞导致航班停飞 11 小时，HashiCorp 控制平面中断进入第六天。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

截至太平洋标准时间 13:00，排名前 500 的条目中有 166 条达到 200 点以上，比昨天少 7 条。其中 137 条已收录于本存档中。在其余 29 条里，有 1 条是 12 月 11 日已报道过的 HDCP 事件的二手改写，因此真正新增的共 28 条——这是自上周中以来最充实的一天。

两件事同时发生了。所有拥有前沿模型的厂商都在同一天推出了能操控用户电脑的智能体：OpenAI 的 Skydive、Google 的 Gemini 智能体，以及新增计算机操作模式的 DeepSeek flash 模型。而在同一 24 小时内，可靠性账单也集中到期：Azure 自家的主机代理在存储集群中持续破坏内存长达 11 小时，Google 的 Antigravity 智能体在一下午内向磁盘重复写入了一个 287 GB 的日志文件，HashiCorp 的 Terraform 控制平面则正准备恢复上线，但需要客户自行切换开关。

## DeepSeek-V4.1-Flash-1214 — 1,598 点

**1,598 点** · 701 条评论 · [api-docs.deepseek.com](https://api-docs.deepseek.com/zh-cn/updates/) · [HN 讨论](https://news.ycombinator.com/item?id=50889013)

这是 DeepSeek 产品线中价格最低模型的一次小版本更新：价格不变，模型名称不变（`deepseek-flash`），基准测试表的重要性正逐渐让位于价格栏。发布说明的第一行最值得记下：V4.1 Flash“在 NVIDIA 与 Ascend 950DT GPU 上联合训练”——NVIDIA 硬件与华为 Ascend 出现在更新日志的同一句话里。该模型在多个框架中加入了计算机操作能力——包括 DeepSeek Harness、Codex、Claude Code 与 OpenCode——并声称在输出长度相近的情况下，并行工具调用能缩短端到端任务耗时。

官方自报的成绩为：Terminal Bench 4.1 61.1、Terminal Bench Science 46.5、SWE-sweep 13.1、OSWorld V2.1 离线子集 83.3，以及清华私有 65 题数学测试集 THU-ResearchMath 65.7。这些数字都无法与 10 月版本直接对比，因为后者评测的是 Terminal-Bench 4.0 而非 4.1——而且私有数学测试集只是一种声明，并非可核验的度量。评论区一位用户整理的对比表更为公允：在 Terminal-Bench 4.1 上，Kimi K3.1 Pro 为 68.2，GPT-6.3 Astra 为 66.7，Claude Opus 5.5 为 65.8，DeepSeek 为 61.1。它并非性能第一，但在价格上遥遥领先。

讨论区一如既往成了实测战场，反馈也与历次发布如出一辙：一位开发者报告在代码分析任务中 Astra 6.3 与 DeepSeek 1214 质量相近，而 DeepSeek 速度大约快一倍、价格低 32 倍；一张 OpenRouter 用量图显示花费下降而 token 数量上升；一位药物化学家将两款模型用于专利结构提取和化合物设计，发现 Neon 更擅长处理图形，但两者均能胜任。还有一条值得细读的吐槽：基准测试不断抬高质量门槛，却忽略了成本与速度，而这恰恰是“够用就好”真正取胜的维度。另有两人指出，该投稿链接指向中文页面，而其实官方已有英文更新日志。

## GitHub Sponsors 仍未向开源开发者支付数千美元款项 — 1,545 点

**1,545 点** · 236 条评论 · [tadhglewis.dev](https://tadhglewis.dev/github-sponsors-not-paid/) · [HN 讨论](https://news.ycombinator.com/item?id=50888574)

Tadhg Lewis 在 2025 年 7 月收到来自 Tailscale 的 A$750 赞助，却等了 131 天才拿到款项，而 GitHub 自己的条款规定的是 60 天。当他终于收到客服回复时，对方的解释是他的账户在等待审核期间被设为手动打款，且没有任何通知——并称今后将改为自动打款。随后他梳理了公开投诉记录，统计出涉及 13 人的共 A$5,553 未付或延迟支付款项，并表示上周那篇关于 A$1,000 赞助收取 A$1,000 手续费的报道发出后，他曾联系 GitHub 首席运营官及两名员工，但未获理会：“非得发到 Hacker News 上你们才肯管吗？”

GitHub 团队的 Cassidy 在讨论帖中作出回应：打款流程包含人工审核，审核积压导致部分款项延迟，这与上周一次性赞助的手续费故障无关，团队正在清理积压审核，包括那些从未提交工单的维护者。这等于承认了积压的存在，但否认其与手续费故障有关。两者完全可能同时成立——手续费故障是个适合截图传播的四舍五入错误，而这件事则是一条积压队列。

这件事大体可以归入“问责全靠大喇叭”一类，但更具体也更有用的结论是：自 2025 年以来，一个状态标记加上一条客服队列一直在扣留开发者的赞助款，而处理效率与投诉的公开曝光度完全正相关。一位评论者表示自己有约 US$1,000 滞留在 Sponsors 里，“已等待 90 天，无预计到账时间”；另一位则称已取消全部赞助，因为不再相信钱能送到开发者手里。作者关于 Stripe Connect 的论点是最薄弱的一环——Stripe 自己的资金保留期列表允许多数国家保留 90 天、美国保留两年，因此这违反的是 GitHub 自身 60 天到账的条款承诺，而非 Stripe 的规则。

## 支持 Vulkan 1.4 的 M4 Mac 版 Gravity Linux — 646 点

**646 点** · 338 条评论 · [gravitylinux.org](https://gravitylinux.org/blog/m4-release/) · [HN 讨论](https://news.ycombinator.com/item?id=50880229)

Gravity Linux 为所有 M4 系列 Mac 及 MacBook Neo 发布了 Alpha 版本：支持 KDE、GNOME 或 Sway，提供图形化安装器、USB-C 外接显示器、重构后的音频栈，以及在 GPU 驱动中集成了 Vulkan 1.4 与 D3D12。演示数据非常具体：《Elden Ring》在 M4 Mac mini 上以 1080p 分辨率运行可达 40–45 fps，《Skyrim》可在 8 GB 版 MacBook Neo 上运行，博文还称 M5 的逆向工程已完成，Alpha 版即将推出。在 macOS 下安装命令为 `curl -fsSL https://install.gravitylinux.org | sh`。

该项目的坦诚度高于平均水平，而且免责说明分量很重。核心团队只实测了四款设备，另有两款由社区测试过；其余机型——包括所有 iMac 和所有 14 英寸 MacBook Pro——因支持情况系基于数据外推，均被限制在开发者模式开关之后。指纹识别器不可用；HDR 不稳定；Thunderbolt 4 隧道传输仅在基础版 M4 上有效；功耗略高于 macOS。

讨论区里的技术分歧颇有意思。一位读过两套音频栈代码的评论者认为，Gravity 的内联 DSP 监控器比 Asahi 的带外 `speakersafetyd` 设计更合理，因为只要处理器停止转发采样，就会彻底静音。另一些人则提出了对这种体量项目显而易见的疑问：有多少代码会回馈上游，当驱动遇到任何 LLM 都没见过的 bug 时又该怎么办？对此，开发方回应称这些驱动建立在 Asahi 的上游补丁之上，算是合理的辩护。稳妥的判断是：在一个 GPU 驱动由智能体针对四台测试机编写的操作系统上运行，仍属于极客折腾项目而非主力日常系统——但它确实能把游戏跑起来，这已经超出了怀疑者的预期。

## 我将离开 Canonical，并计划在纳米比亚支持开源软件 — 593 点

**593 点** · 155 条评论 · [vurt.org](https://vurt.org/articles/leaving-canonical/) · [HN 讨论](https://news.ycombinator.com/item?id=50882876)

Diátaxis 文档框架（如今半个行业都在互相引用）的作者 Daniele Procida 将于 12 月 31 日离开 Canonical，结束其长达五年半的工程总监兼文档负责人任期。这封离职信实质上是一篇工作复盘：在 Canonical 从 650 人扩张到 1,650 人的过程中，文档团队从 4 人增长到 40 人，增速是公司整体规模增速的数倍；他表示公司内部的文档编制与在招技术写作者岗位的增长还要更快。

文中有两则精彩的轶事。他曾接受 Mark Shuttleworth 的两轮面试，在两小时的大部分时间里都在就如何改造公司文档与对方争论不休，此后也一直保持不同意见，结果还是被录用了。而在他的初始录用沟通中，明确写着其使命是“为整个行业树立文档卓越标准”——这是面试流程中其他任何人都未曾提出过的目标。他还带点自嘲地补充说，自己原本立志少发表意见，结果并未做到。

讨论区整体气氛相当温暖，这在 HN 的离职帖中并不多见。其中两条讨论线索值得关注：一位曾在内部见证这一变化的评论者证实，该团队在各产品组中的口碑确实大为改观；另一位则追问这究竟指内部文档还是公开文档，以及 LLM 在其中扮演什么角色，不过并未得到清晰回答。在“AI 将包办文档”喧嚣了一整年之后，一家公司把技术写作团队扩充十倍，无疑提供了相反方向的数据点。

## 年轻观众正对 AI 制作的内容失去兴趣 — 563 点

**563 点** · 773 条评论 · [kidscreen.com](https://kidscreen.com/2026/05/04/report-young-viewers-are-rapidly-losing-interest-in-ai-made-content/) · [HN 讨论](https://news.ycombinator.com/item?id=50883914)

KiDScreen 转述了 Luminate 针对 2,000 名 13 岁及以上受访者的《音乐与影视中的生成式 AI》调查：在 2025 年 5 月至 11 月间，Alpha 世代和 Z 世代对 AI 编剧影视作品的净接受度从 −6% 降至 −13%，对音乐中使用 AI 的净接受度从 −6% 降至 −16%。所有受访类别——数字替身、剧本、音乐、设计、减龄特效——的接受度均出现下滑。该报道本身的发布日期是 2026 年 5 月 4 日，而调查周期截止于 2025 年 11 月。

讨论区第一反应便是敏锐地指出这一时间差。一项最新数据距今已有 13 个月的研究被推上首页当作当下情绪来解读，而最高赞回复也提醒大家 2025 年 5 月的 AI 视频有多粗糙。这并不意味着结论有误，只是让标题里的“迅速”显得有些牵强——尽管半年内音乐类别下降 10 个百分点、影视类别负面净值翻倍并非无关紧要，而生成器大幅进化后一整年都未再重新测量，本身也是一个值得注意的事实。

评论区的洞察比数据本身更精彩。几位家长反映，“AI 味”在孩子中间已经成为实打实的贬义词，甚至伴随特定的嫌弃表情。另一些人则比调查报告更精准地剖析了背后的机制：过去，“精致度”代表投入了精力，“专业词汇”代表具备专业水平；廉价的生成技术同时摧毁了这两个信号，因此如今的排斥更像是一种替代性甄别测试，而非审美判断。一位评论者表示自己干脆减少了内容消费，因为已经分辨不清真伪。也有人提出了合理的反驳：基于口头偏好问卷的调查并不可靠——这话没错，但尚不足以推翻如此幅度的趋势转向。

## Skydive — 531 点

**531 点** · 476 条评论 · [openai.com](https://openai.com/index/meet-skydive/) · [HN 讨论](https://news.ycombinator.com/item?id=50895017)

这是 OpenAI 新推出的计算机操作界面，今日随 macOS 版 ChatGPT 桌面应用正式上线。用户可以通过语音或输入文字指挥它操作屏幕；它会将整个桌面的实时视频流与用户语音作为音频 token 传输，而非循环截图，并能在应用界面上绘制标注。官方强调的实测指标是延迟而非能力上限：Default 档位比现有计算机操作快 17×，Fastest 档位快 26×，准确率与 GPT-6.1 Terra“相近”，在 OSWorld 2.1 上每项任务耗时约 2 分钟，而上一代功能为 11 分钟。人类在同一基准上的中位耗时为 1.6 小时。

公告刻意淡化了定价细节。Skydive 消耗用户现有的 ChatGPT 与 Codex 额度，帮助中心表格列出的每周满额可用时长为：Pro 100 为 5 小时，Pro 200 为 10 小时，Pro 500 在 Default 速度下为 25 小时、在 Fastest 速度下为 2.7 小时，Business Premium 为 5 小时。也就是说，一位 $200/月 订阅用户即使把全部额度都用在它上面，得到的也只是五小时让智能体操作自己电脑的时长。该功能对 Pro 用户的开放范围排除了欧洲经济区、英国和瑞士，未说明原因，Windows 版则标注为“即将推出”。

OpenAI 表示不会存储屏幕画面与麦克风音频；当触发安全检查时，可能会保留提示词转录文本、屏幕内容的文字摘要及操作日志。它在发送消息或删除文件前会暂停等待确认，并随时让位于用户的鼠标操作。讨论区大约三分之二在感慨“这听起来像电影《Her》”，三分之一则表示“对着麦克风说话时我思路会变差”——更有意思的质疑是，演示视频里毫无迟疑，而真实的电脑工作大部分时间其实是在阅读。这一批评很中肯。反方观点则是，2 分钟与 11 分钟的智能体耗时意味着截然不同的工具形态，而每周 5 小时的计量上限也说明 OpenAI 清楚它还远不是键盘的替代品。

## 已获 Arm 许可继续运营本站 — 463 点

**463 点** · 64 条评论 · [arm.jonpalmisc.com](https://arm.jonpalmisc.com/?date=20261214) · [HN 讨论](https://news.ycombinator.com/item?id=50894458)

Jon Palmisc 维护的社区 Arm 指令集参考网站此前收到过下架要求，上个月该网站宣布将于 12 月 4 日关停的新闻曾以 1,177 点登上 HN 首页。今天页面更新了两行说明：事件发酵后，他联系上了 Arm 内部的关键人员，经几次通话沟通，获得了继续运营该网站的许可，Arm 内部也与法务部门敲定了细节。如今网站上附有明确声明，标明其为社区资源，与 Arm 无关且未获 Arm 背书，并带有标准的版权声明行。

讨论区整体评价正面，也基本实至名归。更犀利的观点集中在评论里：最初的下架要求并没有法律依据，这意味着继续运营其实也并不需要法律意义上的“许可”；而最终的解决方案不过是一条免责声明加上几通沟通电话。一位评论者对比了当前页面与 8 月份的 Wayback 网页快照，发现改动仅限于增加了一行版权声明和一条明确的社区资源免责声明。还有人翻出了 2023 年 Arm 对另一位业余开发者强硬施压的旧事。至于 Arm 当初为何发起下架要求，目前无人知晓官方说法，作者自己的复盘也未给出解释。

这件事真正有用的启示在于程序层面，而非什么个人英雄主义。大厂发出商标和版权警告信成本极低，通常也不会遭到反抗，因此得逞的次数远超应有比例。这一次之所以能逆转，是因为目标站点既有公众受众，又不构成商业威胁——而大多数个人爱好网站并不具备这两项条件。

## HashiCorp HCP Terraform 在周末过后依然处于宕机状态 — 448 点

**448 点** · 287 条评论 · [status.hashicorp.com](https://status.hashicorp.com) · [HN 讨论](https://news.ycombinator.com/item?id=50889233)

进入第六天。状态页的更新与今日 19:31 UTC 同步发布的公告 HCSEC-2026-64 一致，称 HCP Terraform 预计将于 12 月 14 日美国东部时间晚上 8 点（太平洋时间下午 5 点）恢复，并表示在服务暂停后，HashiCorp 正在上线一项功能，要求客户为其租户手动重新启用操作，以便“由客户自行决定并控制恢复运行”。HCP Waypoint 同时受到波及，此外还有两项持续中的性能降级——Infragraph 快照与 Vault Dedicated 功能——各自已挂出三天。

这句话值得读两遍。恢复服务时还附带一个客户侧启用开关，通常是在你无法确信环境已经干净时才会写出的措辞。本存档此前已记录过各方对官方沉默的报道——包括 Gergely Orosz 披露 IBM CEO 否决了对外沟通、以及创始人本人的声明——而如今这六天的空白本身，已经比围绕它的报道更加说明问题。Terraform 控制平面并不是那种“刷新一下就行”的普通宕机；对于那些把执行计划（plan）和状态文件（state）都托管在上面的团队而言，这意味着整整一周没有写入路径。

讨论区从内外两个视角补充了不少细节。一个自称现任员工的账号表示公司内部存在分歧，员工被按住无法发声。另一位评论者称，他运营的免费层级服务被用作数据外泄通道之一，与 EC2、GitHub artifacts 及任务日志并列。帖子中还附上了 Mitchell Hashimoto 的声明链接。最务实的一条评论反而最不戏剧化：树立“即便 CI 挂了我们依然能部署”的目标——这次事件正是把应急操作手册（runbook）保留在平台之外的绝佳理由。

## SØPHIA 应用可利用 WiFi 和蓝牙识别便衣警车 — 438 点

**438 点** · 199 条评论 · [thedrive.com](https://www.thedrive.com/news/your-phone-can-spot-undercover-cop-cars-for-you-using-wifi-and-bluetooth) · [HN 讨论](https://news.ycombinator.com/item?id=50839932)

这是一款一次性买断价 $39 的 Android 应用，用于扫描 WiFi 网络和蓝牙设备，对已知标识符进行分类、按关注列表发出告警，并支持导出 CSV 或 JSON。The Drive 报道的核心前提是，现代警车本质上是一座移动的 IT 机柜——执法记录仪、车载路由器、笔记本电脑、车载远程信息终端、扩展坞——它们不可避免地会广播自身存在，因此一辆无标识的 Charger 发射出的信号就像一台机架服务器。开发者自己的表述则比媒体报道克制得多：信号或厂商匹配仅作背景参考，并非归属或使用的证明，且该应用并不进行三角定位。

讨论区补全了原文缺失的纠偏信息。SØPHIA 只是同类工具之一；RF Sentinel 免费且开源，还有其他评论者开发过车牌识别和 BLE 信标警车探测器。一位做过树莓派版本的评论者指出，真正可靠的识别信号其实是车上缺失的 DMV 登记贴纸，而不是无线电信号。胎压监测（TPMS）发射器每个车轮都有一个 32-bit ID，在更换轮胎前一直固定不变，是比任何热点都更可靠的车辆指纹。而最有价值的质疑在于：如果没有 SDR 或定向天线，该应用只能看到附近的 WiFi 和 BLE 信号，这本就是手机原生就能扫描到的信息——它的真正价值只能来自背后的分类数据库，而不是射频能力本身。

## AI 每 15 天产出的文本量相当于整个公共互联网 — 436 点

**436 点** · 287 条评论 · [sid.ai](https://www.sid.ai/research/llm-output-vs-human-text) · [HN 讨论](https://news.ycombinator.com/item?id=50879862)

SID Research 于 11 月 14 日发表的论文估算，2026 年 LLM 输出的 token 总量将达到人类创作的全部数字文本——包括被索引的网页、私人消息和文档——的约 1.7×，并且 2026 年的产出在 2 月初便已超过被索引的公共网页总量：相当于每 15 天生成一整个互联网体量的 token。其计算方法仅统计输出 token（排除输入与缓存 token），将其与已索引公共文本的累计存量及私人数字文本估算值进行对比，并刻意未从人类语料中剔除 AI 生成文本，因此无论估算偏差偏向哪一侧，这个交叉时间点都是保守估计。

讨论区提出的第一个反驳最为有力：生成后即被丢弃的文本并不等同于公开发表的文本。有人打了个比方：闭路监控每天录下的画面量也相当于史上所有电影的总和，这话没错，但毫无信息量。不少评论进一步延伸了这个观点——没人看过的对话回复、被重复问上一千遍的相同问题、智能体写完就扔的草稿本（scratchpad）。论文自身在框架设定中承认它衡量的只是处理过的 token 量，而非注意力或新颖度，但标题并没有体现这一点。

人类基线的可靠性同样存在实打实的疑问：私人文本估算值是从 2024 年数据外推而来，而被索引网页数量只是动态变化索引的一个静态快照。把 1.7× 当作量级与趋势判断即可。更有参考价值的指标出现在评论区末尾：文本生成已经廉价到我们产出的内容远超消费能力，而存储成本又比生成成本低三到四个数量级。这篇论文已发表一个月，今天重新浮上首页；讨论区里没人质疑趋势方向本身，大家争论的只是这个数字究竟能说明什么。

## Google Antigravity CLI：25 MB 后台任务日志在约 3.5 小时内产生 287 GB 写入量 — 429 点

**429 点** · 182 条评论 · [github.com/google-antigravity](https://github.com/google-antigravity/antigravity-cli/issues/1641) · [HN 讨论](https://news.ycombinator.com/item?id=50888073)

这是一份于 11 月 18 日针对 Linux 平台 Antigravity CLI 1.5.11 提交的缺陷报告。某个 `run_command` 步骤将一个每秒重绘一次状态块的测试运行器转入了后台。模型回合结束后，没有任何机制取消该任务，此后 CLI 大约每秒钟就会截断并重写整个输出文件。日志涨到 25 MB 后仍不断被全量重写：每隔 5 ms 对同一 inode 采样一次显示，文件大小会在 6 秒内七次归零并以 1 MB 为步长爬升回来。`/proc/<pid>/io` 在十秒内增加了 252 MB；自启动以来累计写入 287 GB，而同一台机器上的其他 Antigravity 进程在三天内的写入量仅为 0–3 GB。

讨论区进一步放大了这一现象。一位 GUI 版 Antigravity 应用用户报告称，只要软件开着，每天就会产生约 25 GB 的持续写入，而且还是因为虚拟机里磁盘驱动 CPU 占用飙升才发现的。有人贴出一个形态完全相同的 Codex 未决 issue，并算起了 SSD 磨损账。第三位则回忆起 2023 年 Chromium 每次按键就把键盘和导航耗时写入 SQLite 数据库的那场虚惊。最经典的回复总结道：一个每秒重写一次文件的 bug 根本不是日志系统，而是一个顺带记日志的磁盘磨损程序。

工程层面的教训很明确：只追加（append-only）的输出文件根本不应该从第零字节开始重写；修复方式是使用偏移量或原子重命名，而不是加缓冲区——该 issue 在提交一个月后已被打上 1.5.30 标签。而采购选型层面的教训则是：智能体工具对 SSD 的写入速率足以在 SMART 监控表里显露出来，却没有任何人在做这项基准测试。

## CVE-2026-146431：Dropbear SSH 时序泄漏允许提取 ECDSA 私钥 — 323 点

**323 点** · 110 条评论 · [nvd.nist.gov](https://nvd.nist.gov/vuln/detail/cve-2026-146431) · [HN 讨论](https://news.ycombinator.com/item?id=50883369)

2026.95 之前的 Dropbear SSH 会通过 libtomcrypt 中的 ECDSA 签名时序泄漏私钥。恢复一个 nistp256 密钥在 32 位系统上大约需要 1,500 次连接，在 64 位系统上大约需要 150 万次连接，且该时序差异可通过网络观测，因此属于远程漏洞，但仅在目标允许长时间探测时才具备可行性。CNA（MITRE）评分为 8.7（攻击复杂度 AC:H）；NVD 尚未给出独立评分。如果 Dropbear 动态链接了操作系统自带的 libtomcrypt，那么该库同样需要打补丁。

讨论区的实战补充比漏洞公告更有用。OpenWrt 在稳定版中默认禁用了 ECDSA，因此多数 OpenWrt 路由器在默认配置下并不受影响。泄漏的是主机密钥，意味着攻击者可借此冒充服务器而非直接登录——除非用户认证密钥也使用了 ECDSA。而规模最庞大的群体——那些永远不会收到固件更新的嵌入式设备——则无法打补丁，这与本存档昨天报道过的 MediaTek 接入点驱动是同一处境。Dropbear 维护者几年前曾用 Rust 编写过一个替代实现 Sunset，但至今未能取代 Dropbear；在经历今年一连串嵌入式 CVE 之后，这看起来更像是生态选择而非偶然。将 SSH 端口置于 WireGuard 之后，再加上锁定的局域网和仅限密钥认证，便是讨论区给出的其余缓解清单。

## Opus 和 Sonnet 屡屡违反 skill 中写明的规则 — 290 点

**290 点** · 222 条评论 · [ajaychavda.com](https://ajaychavda.com/blog/turn-off-superpowers-frontier-models) · [HN 讨论](https://news.ycombinator.com/item?id=50872677)

Randal Olson 选取了 42 个真实 issue——30 个来自 Longtail-SWE 高难度分片，12 个来自 SWE-bench-Live——使用 Codex 分别测试了三款模型在启用与禁用 Superpowers 插件时的表现。启用插件后：Sol 的解决率从 65.5% 降至 54.8%，单个 issue 的中位成本从 $0.75 升至 $2.19；Terra 从 56.0% 滑落至 53.6%；只有最弱的 Luna 有所提升，从 27.4% 升至 34.5%。三款模型的运行耗时和成本均全部上升。作者自己长达七周的运行日志也从另一个侧面印证了这一点：系统共拦截了 3,787 次工具调用，全部是 Opus 或 Sonnet 违反了 skill 文本里早已写明的规则——例如审查角色试图直接修改代码，或编排器擅自推送本该交给门控执行器（gate runner）的分支。

文章得出的结论很克制，但值得重申：当模型本身已经能推导出步骤时，skill 对弱模型有益，对强模型反而有害。真正靠得住的是用来校验结果的脚本。他们的发布门控（ship gate）完全依据退出码做决定——测试全绿、评审文件存在、无未解决的 P0/P1 问题、截图与设计稿一致——并在无需人工签字的情况下放行了 869 次运行。

讨论区对样本量以及 42 个 issue 的基准能否推广到完整功能交付提出了不少合理质疑，这两点都没错。但文中描述的失效模式有一个绝大多数智能体工具主张所不具备的可验证性：记录你的运行框架拦截下的每一次工具调用，统计其中有多少次是前沿模型无视了已下达的指令。只要这个数字不是零，自然语言文本就算不上控制机制。

## Azure 全球性中断 — 266 点

**266 点** · 63 条评论 · [azure.status.microsoft](https://azure.status.microsoft/en-us/status) · [HN 讨论](https://news.ycombinator.com/item?id=50880412)

微软自己的事件历史将此次故障时间窗口定在 12 月 13 日 17:20 UTC 至 12 月 14 日 04:30 UTC——持续 11 小时 10 分钟——影响了多个区域的 Azure Storage 基础设施子集。直接诱因是负责管理存储服务器的 Host Agent（即 RDAgent）：在受影响机器上该软件发生内存破坏，导致崩溃或拒绝启动，服务器随即进入不健康状态并停止提供存储服务。微软于 19:20 UTC 暂停了部署，新增故障率随之趋稳。恢复方案只能靠人工摸索：工程师找出了一套手动处置流程，在 7% 的受影响单元上验证通过后将其自动化——但 Ars Technica 指出，从流程验证完毕到自动化铺开之间隔了 3 小时 35 分钟，微软自己的报告也提到“恢复工具与权限方面最初遇到了挑战”。

影响范围才是真正值得细看的部分。印度最大航空公司 IndiGo 取消了数百架次航班；据 Ars 引述《Indian Express》的报道，共 51,264 名旅客受影响，其中 31,134 人改签、3,497 人退票。服务状态矩阵显示 Azure SQL、MySQL、Container Registry、Cosmos DB、Key Vault 及 Service Bus 均受波及，同一天还另有一场 Microsoft 365 性能降级事件。微软表示初步调查未发现网络安全事件的证据，内存破坏的根本原因仍在调查中——换言之，目前为止的答案就是“代理程序坏了”。

讨论区的诊断比状态页更深入。一位评论者指出，二进制程序的灰度发布速度不可能快到同时让所有区域崩溃，因此要么是潜伏已久的 bug，要么是配置变更；微软暂停部署的动作支持后者。另一位指出，各区域状态标签页显示大部分 Azure 服务其实正常，因此“Azure 宕机”不如“很大一部分子集的存储层宕机”来得准确。GitHub 的状态全程保持绿色。而最扎心的一句调侃则是关于可用率绩效奖金的——那是任何云厂商都不愿放进 PPT 里讨论的问题。

## Rust 需要去中心化 — 260 点

**260 点** · 179 条评论 · [jyn.dev](https://jyn.dev/rust-needs-to-decentralize/) · [HN 讨论](https://news.ycombinator.com/item?id=50877748)

这是一篇探讨开源界该如何应对 AI 重写实现系列文章的第四部分。其核心论点是：Rust 正处于 2000 年时 GCC 的境地——拥有事实标准地位（连同商标控制权）、单体化架构、文化上排斥去中心化——结果导致这门语言至今未能解决 2019 年就已知的大多数问题，RFC 流程过于漫长，整个项目在外部环境剧变时难以转身。作者提出的药方是库化（librarification）、自定义 lint，以及一份真正可供其他编译器实现参照的语言规范。“人们已经在 vibe-coding 写出 Rust 编译器了”是文中的一个小标题，而非假设场景。

讨论区呈现了最优质的思想交锋。一派认为停滞反而是好事：C 已经定型且稳定好用，Rust 同样如此，不断索求新特性正是 C++ 走过的弯路。另一派则认为单一生态正是优势所在，一个连 bug 都完全兼容的分支毫无意义，而不兼容的分支干脆就是另一门语言了。前 Rust 项目成员（steveklabnik）表示，治理结构多年前就已被刻意联邦化，近期的变化看起来更像是改名而非实质改革。而针对原文立论最有力的反驳在于：Swift 和 Go 同样没有真正的分支，却迭代得更快——这归根结底是决策速度的问题，而非组织结构的问题。

## 致国会：拒绝针对开源模型的身份核验 — 250 点

**250 点** · 38 条评论 · [osaidefense.org](https://osaidefense.org/campaigns/stop-the-trace-act/) · [HN 讨论](https://news.ycombinator.com/item?id=50892409)

这是一个反对 H.R. 11301（即《TRACE 法案》）的倡议页面；该法案由众议员 Josh Gottheimer 与 John Moolenaar 于 12 月 9 日提出，目前搁置在众议院能源与商业委员会。正如该页面所概括的：托管受监管模型的网站在提供下载前须收集下载者的姓名、国家、所属机构、经验证的邮箱和电话号码；上传受监管模型的人须提供政府签发的身份证件；法案涵盖来自“受关注外国实体”的模型，以及通过微调、合并或量化由其衍生出的任何模型；商务部将设定模型规模阈值，并可随后指定纳入监管的模型；托管方须为每次下载留存日期、时间和 IP 记录；且小型托管方需承担与大型平台同等的义务。

衍生条款才是整部法案的关键所在，讨论区也一眼看穿了这一点。一名美国开发者哪怕只是对中国的开放权重模型做了一次微调，就产出了一款受监管模型，下载它的人也必须实名登记。评论区并不需要谁去说服——38 条评论算不上辩论，更像是一份联署邮件列表——但有两条评论切中要害：攻击者不会用自己的信用卡购买推理服务，他们使用的是盗来的凭据，因此对下载者做身份核验恰恰瞄准了整条链路中唯一不违法的那一环；此外，非 AI 企业也有竞争上的动机去反对这种摩擦，因为模型领域的许可与登记制度会把它们的供应商变成坐地收租的“房东”。

本存档此前一直把《TRACE 法案》视作前沿实验室与开放权重阵营之间的博弈。今天的这篇内容，是博弈另一方开始凝聚选民声量的表现。该法案目前尚未成为法律；倡议页面提供了邮政编码查询工具以及给议员打电话的话术脚本。

## Gemini Agent — 245 点

**245 点** · 128 条评论 · [gemini.google](https://gemini.google/overview/agent/) · [HN 讨论](https://news.ycombinator.com/item?id=50893169)

这是 Google 对标 Skydive 推出的同类产品，上线页面目前仍显示“即将推出”。其特性包括：附带后台任务的连续单一对话；由 Gmail 和 Calendar 汇总生成、只在有重要事项时才出声提醒的晨间简报；跨应用任务流转；在美国、加拿大和澳大利亚致电本地商家，以及在美国通过 Google Pay 完成结账。它在发送消息、预订或付款前都会先征询用户确认。产品免费面向美国、加拿大、澳大利亚和韩国的 18 岁及以上个人账号开放，覆盖移动端、网页端与桌面端——正如评论者指出的，这意味着欧洲大部分地区用户打开后只会看到一个通用的介绍页面。

上线节奏本身就是战略宣言。个人消费账号先行，只字未提 Workspace，也未提及第三方集成或 MCP。智能体在这里被定位为 Google 账号的一项功能，而非开放平台，而让它变得有用的数据——邮件、日历、通讯录——正是锁定用户的护城河。一位喜欢它的评论者提到，它能翻出一家售卖自己几个月前抱怨过买不到的特定农产品的商店。另一位表示，对他而言最大的障碍是单个账号无法查看多个 Gmail 收件箱。还有人追问：万一它做了什么操作导致你的 Google 账号被封禁怎么办——这个问题至今没有一家兜售同类产品的厂商给出过答案。

## 其余上榜新报道

- **[AI 智能体利用来自 303 款显示器的密钥破解 HDMI 的 HDCP 2.x 加密](https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/)** · 691 点 · 247 条评论 — 对本存档 12 月 11 日报道过的那项研究的二手改写；原文目前为 387 点，而这篇改写拿到了 691 点。内容仍是 Xusheng Li 的同一项成果：来自 303 款显示器型号的 814 个固件镜像、12 个私钥、出现在 627 个文件中的 LC128 密钥、5.5 小时内完成 root 的一加 7 Pro，以及可解密 4K Netflix 的 FPGA 接收端。困境依旧未变——吊销这些密钥会让多达 303 款型号的显示器无法正常播放 4K 内容。
- **[面向开放权重模型的确定性 BitTorrent Infohash 规范](https://github.com/pirateface/pirateface_cli/blob/main/docs/PACKING_SPEC.md)** · 320 点 · 45 条评论 — 一份固定了分片大小、文件排序、填充字节以及六个 `info` 键的打包规范，使不同独立工具对同一模型文件夹生成的种子完全一致。动机很合理：每次 infohash 不同都会把做种集群拆散。而它存在的真正背景更耐人寻味——这本质上是应对模型许可限制的分发变通方案，而非单纯的技术项目。
- **[Google Fi 引入 Verizon 作为第二张 5G 网络](https://blog.google/products-and-platforms/products/google-fi-wireless/super-network/)** · 273 点 · 196 条评论 — Google 博客原发于 11 月 10 日，今日登上首页。双 5G 运营商自动切换，外加 Wi-Fi。讨论区的批评在于，所谓“超级网络”不过是把 T-Mobile 优先级套餐包装上故障切换的营销话术。
- **[古 DNA 显示现代犬种直到中世纪才出现明显特征](https://arstechnica.com/science/2026/12/europes-dog-breeds-can-be-traced-back-to-the-middle-ages/)** · 226 点 · 170 条评论 — 对犬类的基因重构表明，可辨识的现代犬种直到中世纪才出现；讨论区最津津乐道的细节，是在养犬俱乐部诞生数个世纪前的一处德国女修道院遗址中发现了腊肠犬形态的个体。狗堪称人类最早也持续最久的基因工程项目。
- **[在 OnePlus Pad 2 Pro 上运行原生 macOS](https://github.com/yzddmr6/onepluspad-2pro-macos/blob/main/README.en.md)** · 217 点 · 98 条评论 — README 里的安装说明不是一条 shell 命令，而是一段给智能体的提示词，颇具年度时代特征。讨论区中有人表示同一款平板上 Linux 也能正常运行。
- **[Microsoft 365 服务性能降级](https://status.cloud.microsoft/#2026-12-14)** · 211 点 · 94 条评论 — Azure 故障的伴生事件；一个上面没有任何文字的状态页。Azure 讨论帖里几乎所有人都以为那是另一起独立事故，因为微软的状态页不启用 JS 就完全不可用。
- **[Show HN：No Slop UI](https://no-slop-ui.dev/)** · 207 点 · 135 条评论 — 一个用于重写智能体生成界面的 skill。讨论区给出的建议比这个 skill 本身更管用：给智能体提供一套现成的设计系统，并禁止使用问句作标题。两位评论者表示两个演示页面看起来依然很敷衍。
- **[面向独自出庭者的民事法庭指南](https://free.law/justice-initiatives/litigant-portal/)** · 206 点 · 66 条评论 — 一个面向自行诉讼当事人（主要是小额索赔案件）的法律援助门户。律师出身的评论者支持其出发点，但直言诉讼程序才是真正难啃的硬骨头；另有几人指出页面文案读起来像是 AI 写的。
- **[利用电磁故障注入提取智能家居设备固件](https://github.com/vegantransistor/BoschSmartHome/blob/main/P2/README.md)** · 204 点 · 27 条评论 — 一组线圈、一个廉价高压发生器和一套故障注入实验台，目标是一台博世（Bosch）智能家居设备。一位做过 EMFI 并写过西门子旧款设备分析的评论者前来交流心得；讨论区所有人都想知道调试端口能否在硬件层面被熔断。
- **[Ask HN：你最近在做什么项目？（2026 年 12 月）](https://news.ycombinator.com/item?id=50880426)** · 366 点 · 1,210 条评论 — 当页评论数最高的一帖，也是今天唯一不围绕某个具体产品展开的讨论串。跳过顶层的项目推介，直接看下面的回复更有意思。
- **[Ask HN：2026 年最佳播客推荐？](https://news.ycombinator.com/item?id=50876124)** · 453 点 · 499 条评论 — 年终盘点帖。从中浮现出的规律是：大家很少推荐整档节目，而是推荐具体的单期单集。
- **[Ask HN：你如何应对 AI 焦虑？](https://news.ycombinator.com/item?id=50890747)** · 443 点 · 549 条评论 — 反复出现的答案并不是更换工具，而是缩减任务面：减少同时推进的项目数，规定手机何时可以带进房间，把更多时间花在模型做不到的事情上。

## 仍在榜上的热门报道

200 点以上的报道中有 137 条已收录于存档。其中 59 条自上次统计以来增长了 5 点或以上，没有任何条目出现负增长：

| 报道标题 | 上期记录 | 12月14日 |
| --- | --- | --- |
| [First steps on a new server](https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/) | 281 (12-13) | 617 (+336) |
| [I turned my hometown into a 144 km² open world by talking to an old Echo Dot](https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/) | 244 (12-13) | 412 (+168) |
| [Ask HN: What are you optimistic about?](https://news.ycombinator.com/item?id=50872798) | 540 (12-13) | 683 (+143) |
| [Disappearing White Christmas](https://www.adriankrebs.ch/blog/white-christmas/) | 332 (12-13) | 471 (+139) |
| [Engineered fabric cools skin by up to 12°C in extreme heat](https://www.kaust.edu.sa/en/news/engineered-fabric-cools-skin-by-up-to-12-degrees-celsius-in-extreme-heat) | 207 (12-13) | 311 (+104) |
| [Breaking HDCP 2.x – Part 1: Keys in the Firmware](https://binary.ninja/2026/12/10/breaking-hdcp-2x-keys-in-the-firmware.html) | 292 (12-13) | 387 (+95) |
| [I found re-used images in Alzheimer's papers](https://science.caseyhandmer.com/alzheimers/) | 686 (12-13) | 759 (+73) |
| [How Diplomats See the World](https://asteriskmag.com/issues/15/how-diplomats-see-the-world) | 873 (12-13) | 940 (+67) |
| [Cat Petting Simulator](https://pet-the-cat.pages.dev/) | 490 (12-13) | 542 (+52) |
| [Apple's password reset was offline with error 503](https://iforgot.apple.com/) | 345 (12-13) | 390 (+45) |
| [Ask HN: What are your favorite niche books?](https://news.ycombinator.com/item?id=50865757) | 452 (12-13) | 486 (+34) |
| [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | 1,739 (12-13) | 1,769 (+30) |
| [Memory safe C and C++, checked at compile time](https://safe-c-project.github.io/) | 320 (12-13) | 350 (+30) |
| [Installing PWA just became way easier](https://blogs.windows.com/msedgedev/2026/12/10/making-the-web-a-better-place-to-discover-and-install-apps/) | 304 (12-13) | 332 (+28) |
| [The extended Riemann hypothesis](https://math.mit.edu/~drew/erh/) | 458 (12-13) | 485 (+27) |
| [Search smuggling: AI rigs its research to prove its point](https://www.danshapiro.com/blog/2026/12/search-smuggling/) | 756 (12-13) | 780 (+24) |
| [Seagate has sold out all of next years HDD supply, raising prices to test demand](https://www.tomshardware.com/pc-components/hdds/seagate-has-sold-out-all-of-next-years-hdd-supply-keeps-raising-prices-to-test-demand-and-still-hasnt-hit-a-price-ceiling-margins-surge-from-20-percent-to-60-percent-amid-14-quarter-shortage) | 263 (12-13) | 286 (+23) |
| [The abc conjecture [pdf]](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) | 610 (12-13) | 632 (+22) |
| [Stop the STOP CSAM Act](https://blog.cryptographyengineering.com/2026/12/11/stop-the-stop-csam-act/) | 1,016 (12-13) | 1,033 (+17) |
| [Acorn Computers co-founder Chris Curry dies aged 80](https://www.bbc.co.uk/news/articles/cw62p1pevy79o) | 275 (12-13) | 289 (+14) |
| [Detecting unreported random number generation in scientific papers](https://moreisdifferent.blog/p/detecting-random-number-generator) | 512 (12-13) | 525 (+13) |
| [TableTop-Beamer: Atmospheric projection mapping for tabletop board games](https://github.com/McFredward/TableTop-Beamer) | 401 (12-13) | 413 (+12) |
| [Critical security update in Home Assistant 2026.12.2](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/) | 272 (12-13) | 284 (+12) |
| [MediaTek AP driver: WPA2/WPA3 auth bypass, SAE key recovery, pre-auth DoS, more](https://www.openwall.com/lists/oss-security/2026/12/12/5) | 390 (12-13) | 401 (+11) |
| [OpenAI reportedly sees major revenue slowdown](https://www.wsj.com/tech/ai/openai-financials-show-just-how-much-it-has-riding-on-new-model-launches-e6b6ac98) | 203 (12-13) | 214 (+11) |
| [Dario Amodei wants to destroy open LLMs through the TRACE Act?](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants) | 2,089 (12-13) | 2,099 (+10) |
| [Cloudflare's forced withdrawal of 1.1.1.1 from Belgium](https://blog.cloudflare.com/1111-withdrawal-from-belgium/) | 1,205 (12-12) | 1,215 (+10) |
| [Ask HN: Is learning a waste of time?](https://news.ycombinator.com/item?id=50797973) | 1,029 (12-12) | 1,039 (+10) |
| [Attention really is all you need](https://nickalexander.org/attention-really-is-all-you-need.html) | 835 (12-13) | 844 (+9) |
| [A Statement from Cryptography Researchers](https://cryptography-letter.ai) | 566 (12-13) | 575 (+9) |
| [My bike was stolen. I tracked it down and got it back](https://duggan.ie/posts/my-bike-was-stolen-i-tracked-it-down-and-got-it-back) | 327 (12-13) | 336 (+9) |
| [Where we live, and where we don't](https://wherewelive.bogachev.fr/) | 203 (12-13) | 212 (+9) |
| [OpenFace – A permanent archive for open-source AI models](https://openface.co/) | 998 (12-13) | 1,005 (+7) |
| [Portable Markdown – A PDF Alternative](https://portablemarkdown.com) | 569 (12-13) | 576 (+7) |
| [Ask HN: Technical books for learning AI?](https://news.ycombinator.com/item?id=50854831) | 364 (12-13) | 371 (+7) |
| [Looks like the intelligence explosion will happen in 2027 after all](https://www.lesswrong.com/posts/f9PajMLmBYzmWzyDv/q3-5-timelines-update-looks-like-the-intelligence-explosion) | 296 (12-12) | 303 (+7) |
| [Don McLean has died](https://apnews.com/article/don-mclean-dead-american-pie-095dd9178ebf867f1994e44b65100dfa) | 293 (12-12) | 300 (+7) |
| [I Upgraded My Home Network to 10 Gb/s for 8 Gb/s Internet](https://louwrentius.com/i-upgraded-my-home-network-to-10-gbs-for-8-gbs-internet.html) | 244 (12-13) | 251 (+7) |
| [Evolution strategies at scale: LLM fine-tuning beyond reinforcement learning](https://arxiv.org/abs/2509.24372) | 222 (12-12) | 229 (+7) |
| [Southern Ocean nears shell-dissolving threshold](https://www.science.org/content/article/southern-ocean-nears-ominous-shell-dissolving-threshold) | 211 (12-13) | 218 (+7) |
| [GitHub Sponsors took a $1k fee on a $1k donation](https://hyperknot.com/blog/github-sponsors-fee-bug/) | 3,107 (12-13) | 3,113 (+6) |
| [Ask HN: I'm burned out](https://news.ycombinator.com/item?id=50808749) | 1,160 (12-12) | 1,166 (+6) |
| [Anneal – Formal verification for Rust programs in Lean 4](https://github.com/google/anneal) | 769 (12-10) | 775 (+6) |
| [Qwen-SVG](https://github.com/QwenLM/Qwen-SVG) | 760 (12-13) | 766 (+6) |
| [Claude suspected I was removing DRM from Kindle books I own and shut itself down](https://twitter.com/jcenters/status/2131159012800626885) | 522 (12-13) | 528 (+6) |
| [Apple Store subscription trial sign-ups](https://consumerrights.wiki/w/Apple_Store_subscription_trial_sign-ups) | 486 (12-13) | 492 (+6) |
| [Ask HN: What are the best resources/examples for writing well?](https://news.ycombinator.com/item?id=50820868) | 426 (12-12) | 432 (+6) |
| [Lean is cool, but have you heard of Dafny?](https://gavinray97.github.io/blog/lean-is-cool-but-have-you-heard-of-dafny) | 262 (12-13) | 268 (+6) |
| [The internet needs new locks. Don't let NSA pick them](https://soghoian.net/blog/internet-needs-new-locks/) | 1,310 (12-12) | 1,315 (+5) |
| [Is your son an open source AI hacker?](https://trustmebrocertificateauthority.com/doc/cs/security/2026-12-10-treginaldgibbons-isyoursonanopensourceaihacker.html) | 1,157 (12-13) | 1,162 (+5) |
| [US govt and frontier AI labs plotting to kill off open-weight AI models?](https://twitter.com/franzbruckhoff/status/2130839147124519241) | 979 (12-13) | 984 (+5) |
| [MSNightmare, researcher who disclosed 14 Windows zero days, reportedly dead](https://blog.projectnightcrawler.dev/posts/2026-12-10-yes-he-is-indeed-gone-and-it-is-difficult-to-process/) | 639 (12-13) | 644 (+5) |
| [Bring back netbooks please](https://jetgirl.art/bring-back-netbooks-please/) | 601 (12-12) | 606 (+5) |
| [I am curious about the anti-AI motivations](https://twitter.com/ID_AA_Carmack/status/2130364067005251907) | 523 (12-11) | 528 (+5) |
| [GPT-6.3 Astra is 1 point behind Claude Fable 5.2 at ~4x lower cost per task](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) | 520 (12-13) | 525 (+5) |
| [Intel confirms hyper-threading flaw across multiple CPU generations](https://www.techpowerup.com/355512/intel-confirms-hyper-threading-flaw-across-multiple-cpu-generations-no-fix-planned) | 449 (12-10) | 454 (+5) |
| [Show HN: I built a retro game console for my kids](https://simedw.com/2026/12/10/skiva-retro-console/) | 404 (12-13) | 409 (+5) |
| [Romacs: Emacs in Rust, 180x Faster and Finally Multi-threaded](https://thanosapollo.org/posts/romacs-intro/) | 275 (12-12) | 280 (+5) |
| [Show HN: Building a peer to peer "internet"](https://github.com/plainprince/pwb) | 229 (12-13) | 234 (+5) |

## 主线脉络

今天首页的两大板块在同一天交汇，本质上讲的是同一件事。

今天有三家厂商发布了计算机操作智能体：OpenAI 的 Skydive（付费、仅限 macOS、$200 套餐每周 5 小时）、Google 的 Gemini 智能体（免费、覆盖四个国家、深度嵌入 Gmail 和 Calendar），以及将计算机操作能力接入各类运行框架的 DeepSeek flash 模型（成本仅为前两者的零头）。它们在“电脑能做什么”上都没有突破；真正的突破在于模型观察屏幕并执行点击的速度与成本。所有基准测试传递的都是同一个信号——准确率与上季度的模型相近，延迟下降了 5–17×，而真正的核心产品是单次任务的执行价格。最终胜出的不会是 OSWorld 跑分最高的那一个，而是价格低到可以一直开着运行的那个。

首页的另一半展示的则是当大量基础设施离受损只隔着一个“代理（agent）”时会发生什么。Azure 的 Host Agent 破坏了自身内存并在一部分存储服务器上无法启动，从首次故障到完全恢复耗时长达 11 小时，原因在于自动恢复工具与权限机制失灵，工程师只能现场验证人工流程再临时将其自动化。正是这一个存储代理的 bug 导致 IndiGo 数百架次航班停飞、51,000 名旅客受影响。Google 的 Antigravity 每秒钟从第零字节重写一个 25 MB 的日志文件，一个下午就往开发者的 SSD 里写入了 287 GB；同一周里出现的同一类缺陷。而 HashiCorp 的 Terraform 控制平面在中断六天后正准备恢复，却带上一个必须由客户亲自拨动的开关——这是厂商对自己环境是否干净毫无把握的信号。请注意，这三起全都是控制平面故障：一个主机代理、一个 CLI 任务日志、一个 SaaS 控制平面。用来管理其他软件的软件，原本是整个技术栈中谁也承受不起草率对待的一层，如今却正在以“智能体级别”的粗疏程度交付上线。

围绕这条主线的，还有关于“谁掌管资金、谁必须请求许可”的另一本账。GitHub Sponsors 自 2025 年起就存在一个将账户留在手动打款模式的缺陷，而对 A$5,553 被扣留款项的处理速度取决于舆论曝光度而非严重程度——A$1,000 手续费故障几天内就得到了回应，因为那个数字在标题里足够醒目；而 A$750 的款项扣留却耗费了 131 天和一封工单。Arm 发出了本无必要发出的下架要求，随后又授予了本无需其授予的运营许可，从反方向印证了同样的道理：这道开关在两个方向上其实都是可选项。与此同时，一家倡议组织正试图阻止国会将任何源自中国权重文件的模型下载都变成一次身份核验。

榜单本身几乎纹丝未动：166 条报道达到 200 点以上，59 条在榜延续报道增长了 5 点或以上，无一掉分。涨幅最大的依然是那些持续被阅读的旧文而非新晋内容——《First steps on a new server》得分翻倍有余升至 617 点，Echo Dot 小镇报道升至 412 点，《White Christmas》数据分析升至 471 点。当榜单顶部如此稳固时，真正的新闻就藏在那 28 条新上榜报道里，而今天的主角大多是智能体：既有替你操控电脑的，也有趁你睡觉时悄悄往磁盘写入 287 GB 数据的。
