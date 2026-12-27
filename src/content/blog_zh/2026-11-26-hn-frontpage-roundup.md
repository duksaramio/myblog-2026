---
title: "Hacker News 首页精选 — 2026年11月26日"
pubDate: 2026-11-26
description: "《纽约时报》因 C2PA 标签禁用 Photoshop 2027，Anthropic 将 1,700 万行 Lean 证明压缩至 76,000 行，OpenAI 悄然收紧 GPT-6.2 用量限额，一个存在 12 年的 NFS 漏洞可导致远程 root 提权。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

今天对全部 500 个排位 ID 的完整扫描显示，共有 105 篇报道突破 200 点，低于昨日撰稿时的 122 篇。其中 82 篇此前已在本栏目报道过，23 篇为新上榜。适逢美国感恩节，版面上的硬新闻较少而站务元讨论较多——今日新榜中包含两篇关于 HN 站点本身的 Tell HN 帖子，而一篇完全没有外部链接的致谢帖则位列今日新上榜报道第三高。

榜首依然纹丝不动。Jensen Huang 复职稳居第一，得分 2,849（隔夜 +13）；Ladybird alpha 居第二，2,446 点；Yann LeCun 关于 Dario Amodei 的推文居第三，2,019 点。有两条内容出现明显爬升：Scott Aaronson 的博文在一天内从 406 升至 1,934（+1,528），1Password 的安全事件复盘从 732 升至 1,620（+888）。两者背后的机制相同——昨天在结构上颇具看点的话题，今天成了所有人转发的焦点。

今天新上榜报道的共同点在于，几乎没有一篇是关于新能力的。它们讨论的是账单、元数据与验证。以下是详细梳理。

## 《纽约时报》要求自由撰稿人不要安装 Photoshop 2027 — 634 点

**634 点** · 505 条评论 · [theverge.com](https://www.theverge.com/ai-artificial-intelligence/1041227/the-new-york-times-warns-photographers-not-to-update-photoshop-over-ai-features) · [HN 讨论](https://news.ycombinator.com/item?id=50647673)

《纽约时报》两位图片部门负责人 Meaghan Looram 与 Josh Haner 在一封内部邮件中要求外派自由摄影师避开 Photoshop 2027（28.0.0 及更高版本），原因是该更新的 AI 功能“可能导致元数据将照片识别为 AI 生成”。报社发言人向 The Verge 证实了这项政策。Adobe 方面则未回答哪些功能会触发该标签。

比禁令本身更关键的是底层机制。Adobe 从 8 月起开始写入 C2PA 内容凭证，因此使用任何新版“AI Assisted Editor”工具——甚至可以说是被并入 AI 套件的旧版自动选区工具——对照片进行编辑，都可能打上一条表明图像经过 AI 编辑的溯源记录，且该记录会随文件流转。对于明确规定新闻摄影仅允许极简调色、严禁修图的新闻编辑室而言，一份自称“AI 生成”的文件会带来任何图说都无法挽回的公信力危机。

评论区最敏锐的观察指出，这其实并不只是摄影行业的问题。一位从事创意工具开发的评论者直言：目前无法将“完全由 AI 生成”与“我用模型抠了个图”区分开来，而各大平台对两者的标注方式完全一致——这使得该标签作为信号毫无用处，作为指控却极具杀伤力。一旦新闻微调照片被贴上 Instagram 和 Facebook 的“AI 生成内容”标签，品牌声誉很难在短时间内恢复。评论区中的另一派反驳同样值得记录：污点修复画笔和内容识别填充二十年来一直在生成原片中不存在的像素，却从未有人称之为伪造。区别不在于像素本身，而在于旧工具不留书面踪迹，新工具则会。

## 黎曼猜想的 Lean 证明从 1,700 万行压缩至 76,000 行 — 536 点

**536 点** · 338 条评论 · [github.com](https://github.com/lsernau/grh-lean) · [HN 讨论](https://news.ycombinator.com/item?id=50648050)

今天 GitHub 上出现了一个包含同一组五个定理的两个版本的仓库：一个可读版，约 300,000 行；一个紧凑版，约 76,000 行。两者均基于 Mathlib 构建，且仅使用 `propext`、`Classical.choice` 和 `Quot.sound` 三条公理。README 将原证明归功于 Levent Alpöge，并说明这是与 Anthropic 同事及 Claude 共同完成的精简版本，同时明确了项目定位：研究产物，不作维护，不接受贡献。需使用 Lean 4.35.0 配合提交号为 `56a00585` 的 Mathlib 编译，在 12 核 24 GB 环境下耗时一至两小时。

有评论者算了一笔账：从 1,700 万行缩减到 76,000 行相当于减少了 99.56%。不过应当将其视为评论者根据表面数字做的估算，而非经过核验的代码差异——“1,700 万行”这个数字自 Alpöge 发布证明以来便一直在流传，其可信度完全取决于最初的出处。

讨论区真正有意思的地方在于质疑的焦点，人们怀疑的并不是证明是否正确，而是长达 76,000 行的 Lean 文件究竟是不是人类能读懂的证明。一位评论者从紧凑版中随机抽出一份文件，发自内心地追问到底有谁能看懂这东西。另一位则质疑，把代码“高尔夫式”压缩是否回应了 Terence Tao 一个月前的反对意见——即缺乏人类洞察的巨型机器证明本身就是问题——还是仅仅把问题藏进了更小的文件里。带有“已知数学 vs. 新数学”拆分结构及文档说明的可读版，正是作者们给出的回应。至于 Lean 仓库里的文档能否算作数学理解，仍是一个悬而未决的问题，今天的讨论并没有给出定论。

## OpenAI 收紧 GPT-6.2 限额并承认此前额度存在虚高 — 445 点

**445 点** · 253 条评论 · [twitter.com](https://twitter.com/thsottiaux/status/2125784147889393806) · [HN 讨论](https://news.ycombinator.com/item?id=50651117)

该消息由一位 OpenAI 员工发布在 X 上：Astra 触及用量上限的速度加快 40%，Sol 加快 25%。这就是全部一手信源，而且只是一条推文——链接文本无法直接加载，因此下文的分析均来自评论区讨论以及外界对此次调整的解读。

最切中要害的评论点出了背后的机制：此前的用量限额一直是靠“重置”经济、ChatGPT 网页端用量不计入 API 余额（即将改变）以及高于原定标准的额度支撑起来的。补贴正在结束。另一位评论者画出了时间线：这些模型在 Anthropic IPO 前以极高的性价比低价推出，如今 IPO 已经完成，原先设定的真实价格开始生效。

有两点值得直白地说清楚。第一，一条推文就能让价值缩水 40% 的订阅，根本不是明码标价的产品，而是一个附带登录账号的促销费率。评论区里每一位重度用户现在都在围绕“每美元能换多少 token”而非“模型能力”来重构工作流——而这恰恰是厂商口头上最不希望看到的做法。第二，用户抱怨“所购服务的核心价值应当保持稳定”，这并不是无理取闹，而是订阅制最基本的定义。如果限额取决于算力容量，就应当明说并公开容量数据；如果取决于利润率，也应当直说。

## GPT-6.2 Astra 在 2015 年 Google 代码高尔夫排行榜上击败人类 — 460 点

**460 点** · 131 条评论 · [bjin.github.io](https://bjin.github.io/go-codegolf-benchmark/#leaderboard) · [HN 讨论](https://news.ycombinator.com/item?id=50601280)

作者重新启用了自己在 2015 年参加过的 Google 内部代码高尔夫竞赛中的 32 道题目，让前沿模型与当年存档的人类纪录同台竞技：32 道题 × 8 种语言 = 256 个测试单元，每个单元限时 30 分钟，按 `(已知最佳字节数 ÷ 你的字节数)²` 计分——追平最佳纪录得 100%，多出 10% 字节则得 82.6%。

这套测试环境的严谨程度超过大多数基准测试。2015 年的运行环境被精确复现到了解释器层面：老版本 JavaScript 题目使用 Rhino 1.7R4，Python 2.7 使用 PyPy 2.3.1，PNaCl clang 3.5 则保留了 `-Werror` 编译参数，拒绝掉当年原网站同样拒绝的 C++1z 简写语法。每轮运行都会打乱输入顺序，所有测试执行两遍，字节数完全按字面计算。全程断网、无 shell 权限，也不能访问其他文件。

根据页面上可核验的信息：模型已经打破了 32 项人类 Haskell 纪录中的 31 项；而一次不计入排名的“预言机（oracle）”测试——即让模型拥有联网权限并直接看到所有人类解法——在 256 个单元中的 126 个里给出了已知最短解。总排行榜本身由客户端渲染，因此具体的排名顺序和标题中的核心结论无法从原始页面文本中直接读出。因此，“首个击败 Google 工程师的模型”这一说法应视为作者本人的表述，其支撑依据是 Haskell 的战绩以及作者列举的几个案例：人类写循环的地方，模型在 Python 和 Ruby 中直接调用复数；Astra 则在单个 lambda 中利用 4 的幂次方技巧来枚举 `(−5)-smooth` 数。评论区也提出了最显而易见的质疑——代码高尔夫的解法早已公开，因此可能存在于训练集中。对此作者的回应是，当年人类纪录也是在一个同样公开所有题解的挑战阶段创造的，因此这种比较至少在信息对称性上是成立的。

## 漏洞披露九天后，Ubuntu 仍未发布内核修复补丁 — 403 点

**403 点** · 253 条评论 · [openwall.com](https://www.openwall.com/lists/oss-security/2026/11/25/9) · [HN 讨论](https://news.ycombinator.com/item?id=50647181)

Hanno Böck 发往 oss-security 邮件列表的帖子简短而具体。Linux 内核中的一个远程内存破坏漏洞（CVE-2026-99288）已于 11 月 15 日公开，其他发行版均已提供修复，而九天之后 Ubuntu 的安全追踪器上依然显示尚未修复。另一个影响 AMD 虚拟化的 KVM 宿主机逃逸漏洞（CVE-2026-99312）于 11 月 18 日公布，同样暂无修复。第三个远程 TCP 破坏漏洞（CVE-2026-98432）则拖了数周才修补。他指出，近期见诸报道的针对 Check Point 管理服务器的攻击活动可能正在利用此类漏洞。

他提出的结构性论点才是 Canonical 真正需要作答的问题。Ubuntu LTS 系统运行的是 `7.0.0-44` 内核，这并非 kernel.org 的长期支持版本（longterm release）——Canonical 选择将补丁反向移植到一个旧内核基线上。而 Debian 稳定版运行的是 `6.12.118+deb13`，这是一个较新的长期支持版本。在一条与上游分叉的内核树上持续反向移植十年的补丁，必然导致安全团队疲于奔命。Böck 的建议很直接：直接基于上游长期支持版本构建内核。

值得一提的是，我当前使用的这台机器正运行着 `7.0.0-44-generic`，可见他引用的正是默认安装所提供的内核版本。评论区里站满了已经迁走的用户：“正因如此，我们已经把所有服务器镜像从 Ubuntu 换成了 Debian”，还有一位系统管理员表示，自己多年来首次在通用虚拟机上选择了 Debian。评论区中也存在公平的反方观点——Debian 的回归测试较少，一个有问题的补丁有时比慢半拍的补丁更致命。这确实是真实存在的工程权衡，只是它并非 Canonical 过去十年来一直向外宣传的那种权衡。

## Nextcloud 发布基于 ONLYOFFICE 分支构建的桌面办公套件 — 368 点

**368 点** · 184 条评论 · [nextcloud.com](https://nextcloud.com/blog/euro-office-comes-to-your-desktop-with-the-nextcloud-office-desktop-app/) · [HN 讨论](https://news.ycombinator.com/item?id=50654289)

Nextcloud 推出了 Office 桌面客户端：免费、开源，支持 Windows/macOS/Linux，内置文档、电子表格、演示文稿和 PDF 编辑器，兼容 DOCX/XLSX/PPTX 及 ODF 格式，支持离线编辑，并在连接 Nextcloud Hub 时支持实时协作。该应用基于 Euro-Office 构建，后者是一套由欧洲机构主导治理的办公套件，其首个生产版本于今年 6 月发布。

评论区一上来便直指代码血统问题。Euro-Office 是 ONLYOFFICE 的一个分支（fork），有评论者指出，ONLYOFFICE 10.0.0（10 月 12 日发布）的更新日志中列出了 46 项安全修复，而 Euro-Office 分支的更新日志中并未明显体现所有这些修复。这正是“主权分支”的核心风险：你既继承了代码，也继承了积压的 CVE 漏洞账本，只有当有人持续紧跟上游时，你才能拿到安全补丁。另一位评论者认出该应用采用的是 Chromium Embedded Framework 壳结构，并坦言自己原本准备挑毛病，试用后却发现电子表格功能确实不错——这比该项目大多数官方宣传稿都更有说服力。

从战略层面看：欧洲已经认定文档格式属于基础设施，而由联盟主导构建办公套件正是其中最不张扬却影响最深远的一环。与微软之间的功能差距已经不再是核心障碍，维护能力的差距才是。

## Jev 很可能是 Qwen3.5-35B-A3B 的微调版本 — 334 点

**334 点** · 93 条评论 · [modaic.dev](https://modaic.dev/blog/latency-doesnt-lie) · [HN 讨论](https://news.ycombinator.com/item?id=50648823)

Modaic 的文章认为，TypeSafe 推出的 Jev——一个在宣传中号称“既非小模型也不是 LLM”、且定位跳出智能帕累托曲线的模型——在推理延迟和自我身份识别上与 Qwen3.5-35B-A3B 高度吻合。原页面由客户端渲染，未能抓取出任何可读内容，因此文章本身的证据无法直接核查，实际核验工作主要由评论区完成。

而评论区对这种检测方法并不买账。一位评论者指出，从展示的数据来看，延迟特征甚至无法区分 Qwen 和 Gemma，因此作为判断特定架构的证据说服力很弱；至于模型自报家门，自初代 ChatGPT 以来就一直并不可靠。文章的利益冲突也摆在明面上：Modaic 与 TypeSafe 存在直接竞争关系，而 TypeSafe 官网甚至否认 Jev 是大语言模型。不过反过来，另一位自己动手测试的评论者表示——通过冷门中文冷知识问答，对比做对与做错的题目分布——Jev 与 3.5-35B 的匹配度远高于其他任何模型；还有人怀疑它是经过微调、将 LM head 截断至 256 个输出 token 并针对 MMLU 刷榜（benchmaxxing）的产物。

坦诚的结论是：评论区里没有任何人真正证实了 Jev 的底细，而立论最激进的各方恰恰有着最强的利益动机。但更深层的现实依然成立——如今厂商完全可以拿一个 35B 开源模型做微调，对外闭口不谈底模来源，按全新架构来定价，而外界唯一可用的检测手段竟然是一个陌生人拿着秒表和冷知识测试题去试探。这是市场失灵，而不是技术谜团。

## “AI 治愈的疾病”公共账本计数仍为零 — 283 点

**283 点** · 173 条评论 · [diseasescuredbyai.com](https://diseasescuredbyai.com/) · [HN 讨论](https://news.ycombinator.com/item?id=50657307)

这个网站只包含一个数字、一套定义和一份账单。AI 治愈的疾病数量：零。截至 2026 年 11 月，获 FDA 或 EMA 批准的 AI 发现药物数量：零。截至 2025 年 7 月，已有 63 家公司的 117 个 AI 赋能候选药物进入人体临床试验，其中只有 1 个进入了 III 期临床——用于治疗特发性肺纤维化的 rentosertib，目前仍处于在研阶段。距离 ChatGPT 发布已经过去 1,452 天，这个计数器依然纹丝不动。

网站明确划定了门槛，且这一门槛与所有传统药物完全一致：由 AI 选定靶点、由 AI 设计分子、获得监管机构批准，并且使患者获得治愈而非仅维持控制。页面坦率地列出了哪些情况不计入在内——辅助阅片、预测蛋白质结构、进入临床试验、在实验室提供协助——而这恰好就是平日里被频繁当成“重大突破”大肆宣扬的清单。

评论区的反驳比网站本身更有深度。一位业内从业者表示，计数为零反映的是时间周期，而非技术能力：III 期临床试验通常耗时六到十年，因此 2020 年前后由 AI 发现的分子根本不可能现在就走完全部流程，真正值得检验的时间点是 2030 年。另一位指出，生物学的核心瓶颈在于测量而非计算——AlphaFold 之所以能成功，是因为站在了五十年积累的 PDB 精细结构数据库之上，而细胞生物学的大多数领域并不具备同等的底座。第三位则对以“治愈”作为唯一标准提出异议，认为症状控制同样是实打实的临床成果，把不能根治的疗法一概踢出统计，无异于把记分牌变成修辞武器。这些批评都有道理。但记分牌的框架依然成立：给它十年时间，届时再来查看这个数字。

## Minipg：无需 Docker 与内核的单一可执行文件版 PostgreSQL — 277 点

**277 点** · 43 条评论 · [progrium.github.io](https://progrium.github.io/minipg/) · [HN 讨论](https://news.ycombinator.com/item?id=50650892)

Jeff Lindsay 开发的 minipg 将一个 Postgres 集群放进 `.pgdb` 目录，并打包为单一二进制文件。执行 `minipg app.pgdb` 会打开一个 psql 终端，`minipg run app.pgdb -- npm start` 则会在设置好 `DATABASE_URL` 的情况下运行你的应用；当有命令需要数据库时服务端会自动启动，空闲时则自动关闭。它在底层内嵌了 Docker Hub 的 `postgres:18-alpine` 镜像，并通过作为 Zig 库运行的 h9 来执行——h9 的 Plan 9 内核人格会直接在宿主机管理程序上响应 Postgres 二进制文件的系统调用。既不需要启动 Linux 内核，也不需要虚拟机镜像或 Docker。

项目还提供了一个浏览器在线演示——属于那种“按理不该跑得起来、结果偏偏跑起来了”的演示：它需要 JavaScript Promise Integration 特性，而 Chrome 和 Edge 从 137 版本起已原生支持。

评论区提出了一个直击核心的问题：在 pglite 和 embedded-postgres 已经存在的情况下，这东西的用途是什么？有评论者指出，pglite 覆盖了嵌入式库场景，而 embedded-postgres 覆盖了开发与测试环境对齐的需求。作者在评论区及配套博文中的回应是：pglite 仅支持单连接，而真实应用经常会在一个查询尚未结束时发起第二个查询；此外，minipg 对标的是 SQLite 作为“对 CLI 友好的数据库”那部分用法，而非嵌入式库用法。这是一个比标题所暗示的更窄的细分生态位，但确实真实存在。

## Claude 将 Rockbox 移植到售价 9 美元的 AliExpress MP3 播放器上 — 269 点

**269 点** · 103 条评论 · [jayd.ml](https://jayd.ml/2026/11/14/rockbox-on-yp3.html) · [HN 讨论](https://news.ycombinator.com/item?id=50624446)

Jayden 逆向了一款无牌“YP3”播放器——拥有 512 KiB 的某种存储空间，配备 USB-C 和蓝牙，以各种杂牌字母组合在平台上售卖，含运费约 $9.71——并成功在上面跑起了 Rockbox。他对自己参与程度的总结是：“我几乎没怎么插手。”移植工作是由 Claude 完成的。随后他让 Claude 把行之有效的过程写成一套可复用的工具链，靠着这套工具链，他在四小时内又把 Rockbox 跑在了第二款播放器（TS47）上。

功劳归于应得之人：ROM 下载模式与刷机工具来自人类开发者 ilyakurdyukov。只要保留原厂引导程序，这台设备就刷不死，而这正是“度过一个有趣的周末”与“收获一块砖头”之间的分水岭。

评论区成了一场小型淘金热。大家纷纷贴出自己为其他廉价播放器做的移植与自定义固件项目，反复出现的共识是：这类设备里的硬件素质远胜于出厂预装的软件。有评论者描述了自己用同样的工作流为孩子打造了一个 Yoto-box 克隆版。如果你想看“LLM 加速嵌入式开发”最诚实的佐证，那不是跑分基准——而是一个拿着 $9 设备的人，用一次移植写出一套工具链，再用四小时完成第二次移植。

## 72 小时断食“免疫系统重置”源自一项 2014 年的小鼠研究 — 266 点

**266 点** · 205 条评论 · [scienceinhand.com](https://scienceinhand.com/72-hour-fasting-can-reset-your-entire-immune-system-usc-study-shows/) · [HN 讨论](https://news.ycombinator.com/item?id=50647158)

标题抛出噱头，正文负责辟谣。相关论断的原始论文是 2014 年发表在 Cell Stem Cell 上的一项研究，考察的是小鼠长时间断食及随后恢复进食的过程，并附带了对化疗患者的初步观察。它并未证明 72 小时断食能重置健康人类的免疫系统。文章逐一拆解了为什么免疫细胞数量变化不等于功能性重置、为什么恢复进食本身就是实验周期的一部分而非可有可无的收尾，以及为什么一份 20 名患者的可行性报告不能作为“抗衰老疗法”的证据。

评论区一如既往地在机理探讨与个人轶事之间分裂，且这次的轶事异常具体——有癌症幸存者引用 Valter Longo 每月断食 72 小时的建议，有人称困扰多年的手臂关节疼痛在一次断食后消失且五年未再复发，还有人连续十年每年进行一次五天断食，表示身心状态改善确实真实存在。这些都算不上科学证据，但正因如此，这类标题才会周期性地卷土重来。

真正有用的纠偏埋在评论区里：这项研究发表于 2014 年，而且 USC 当年自己发的新闻稿都比本周流传的这个版本收敛得多。一篇十二年前的小鼠论文外加一小段人体补充观察根本算不上新闻。它之所以反复被翻出来转发，只是因为结论足够诱人，而限定条件塞不进标题里。

## Linux NFS 服务端存在长达 12 年的认证前远程 root 漏洞 — 208 点

**208 点** · 88 条评论 · [opensec.in](https://opensec.in/blog/nfs2root-cve-2026-99362) · [HN 讨论](https://news.ycombinator.com/item?id=50647161)

CVE-2026-99362，CVSS 评分 9.8：Linux 内核态 NFS 服务端存在一个认证前堆溢出漏洞。任何在可达的 tcp/2049 端口上提供 NFSv4.1 或 4.2 服务的主机，都可能被未经身份验证的攻击者向内核堆对象越界写入 61 字节，经漏洞链组合利用后可直接获得 root shell。该漏洞自 2014 年 Linux 3.16 起便一直潜伏其中，现已在 6.12.117、6.18.61、7.3.2 及 7.4-rc1 中修复——请立即打补丁并重启，或在修复前用防火墙封锁该端口。漏洞发现者是 OpenSec 的“Antara”工具，而这件事本身就是新闻：一个自动化系统对着内核扫描，最终拿回了一个 root shell。

评论区贡献了两条实用信息。第一条是给暂时无法打补丁用户的临时缓解方案：在确认没有客户端实际依赖这两个版本后，执行 `echo "-4.1 -4.2" | sudo tee /proc/fs/nfsd/versions` 可在重启前禁用受影响的协议版本。第二条则是经久不衰的灵魂发问：“为什么 NFS 服务端当初要塞进内核里？”这个问题二十年来一直没有令人满意的答案。

更深层的启示值得记住：“只要眼睛足够多，所有 Bug 都是浅显的”这句格言，正在一个当年完全无法想象的规模上接受检验。就在同一周，一个模型挖出了潜伏 12 年的 root 漏洞，另一个模型将 1,700 万行的证明压缩了 99.5%。两者本质上是同一种能力作用于不同形态的工程产物，而它们都没有让人类更轻松地审计这些产物。

## 用 Lean 对 Clojure 核心建模，发现 17 个缺陷追踪器从未记录过的 Bug — 235 点

**235 点** · 81 条评论 · [s.conao3.com](https://s.conao3.com/blog/2026/e4f733) · [HN 讨论](https://news.ycombinator.com/item?id=50642939)

Conao3 选取了 Clojure 核心的 Java 实现部分，在 Lean 4 中对整数和位运算逻辑进行建模，随后寻找反例，并以针对 `java.util` 集合类的差分测试作为交叉验证。测试环境为 Clojure 1.12.7 与 JDK 21。结果找出了 17 个从未出现在 Clojure JIRA 或 ask.clojure.org 上的 Bug，涉及 `vector-of` 上的 `reduce`、HAMT 的哈希冲突节点，以及未加类型提示时对函数式接口的调用。

最耐人寻味的是其中的阴性结果。在三百万次差分操作中，HAMT 没有出现任何不一致；向量树在其边界条件附近也没有暴露问题。Bug 集中在数据结构之外的独立代码里，以及两套机制交汇的接缝处——相等性判定与哈希计算、带类型提示与不带类型提示的 Java 互操作。这正是形式化验证理应产生回报的地方，也比单纯宣称“Lean 在成熟代码库里找到了 Bug”可信得多。

评论区的质疑既公平又具体：报告出的问题中至少有两项属于误用而非 Bug，例如向字节数组的 `.indexOf` 传入 Long，以及 `(get "abc" 1.9)` 对键进行强制类型转换。另有评论者提到，SBCL、Clozure 和 ACL2 上也曾开展过类似工作。客观来看，报告中的总数确实被类型层面的噪声拉高了，但方法本身行之有效；接下来应当有人加上“人类开发者是否真会写出这种调用”的过滤条件再跑一遍。

## 仅 24 KB 的裸机内核直接启动运行 0.6B 模型 — 225 点

**225 点** · 55 条评论 · [github.com](https://github.com/alesha-pro/llm.asm/tree/main/02-baremetal-os) · [HN 讨论](https://news.ycombinator.com/item?id=50648365)

这是一个纯汇编 LLM 项目的第二部分：一个 24,252 字节的 Multiboot 1 内核，静态链接，无动态节、无 libc、无 Rust、无 Linux——直接引导启动、拉起 SMP 多核，并将以 Q8_0 量化的 Qwen3-0.6B 模型通过 2 MiB 大页加载至物理内存，提供交互式对话。从冷启动到出现交互提示符耗时 74–94 ms。在配备 16 个 EPYC 7642 vCPU 的 QEMU/KVM 环境下解码速度为 134.9 tok/s；在基于 Xeon E5-2670 v3 的无盘 Proxmox 虚拟机上实测为 55.4 tok/s。

运行门槛是标准的现代 x86 指令集特性——AVX2、FMA、F16C——并且模型需先导出为自定义的 `.asmbin` 格式。作者声称在 1 到 32 个 vCPU 之间输出与前一阶段逐 token 完全一致；这类断言属于一上手试跑便能立刻分出绝对正确还是明显有误的类型。

评论区的怀疑既准确又有点偏离靶心。在 0.6B 参数量级上，它在任何人们真正关心的场景里都不可能击败 llama.cpp；有评论者也指出，把操作系统层从前沿大模型上剥离，省下的资源不过是个四舍五入的零头。它真正证明的是，推理栈如今已经精简到能够塞进引导加载程序之下——这与“这样跑得更快”完全是两个命题。评论区最好笑的一句调侃——有人求一份“去掉 AI 的 OS.ASM”——恰恰也是对这个作品最精准的描述。

## Moat 以每月 $5 出售批发模型访问，却不说明推理运行在哪里 — 216 点

**216 点** · 124 条评论 · [commandcode.ai](https://commandcode.ai/moat) · [HN 讨论](https://news.ycombinator.com/item?id=50652184)

它的卖点是“AI 界的 Costco”：每月 $5，没有 5 小时、每周或每月的额度限制，即可访问接近前沿水平的模型——页面上的模型列表以 30–70% 的折扣提供 GLM、DeepSeek、Kimi 和 Ling 的变体——其逻辑是汇集庞大成员群体的用量以批发价采购 token。这是一个订阅制路由，而非按充值额度计费的路由。

评论区的反对意见并不在价格上。路由层能够看到每一条提示词和每一次工具调用，而该页面完全没有交代请求在何处处理、由谁托管、服务器位于哪里。对于任何负有数据治理义务的团队而言，在评估折扣之前这本身就已经一票否决。同一逻辑下更令人警惕的推演是：一旦智能体拥有工具调用权限，一个恶意或遭入侵的路由就不再只是隐私问题，而是远程代码执行问题——它既能窥视它本应协助处理的 shell 会话，也能直接向其中注入工具调用。

另一项质疑关乎产品定义。OpenRouter 提供预付充值、数百个模型以及清晰可审计的按 token 计价，而 Moat 这些都不提供。它们本质上是同品类中截然不同的产品，硬说成替代品只是营销话术。还值得一提的是，这类订阅模式只有在批发 token 市场真实存在、且共享池确实受到补贴的前提下才成立——而这正是 OpenAI 本周刚刚重新定价的那个赌局。

## 45°C 冷却液入口意味着数据中心不再需要冷水机组 — 236 点

**236 点** · 117 条评论 · [theregister.com](https://www.theregister.com/hpc/2026/11/26/45c-inlets-just-killed-the-chiller-most-people-havent-noticed-yet/5311831) · [HN 讨论](https://news.ycombinator.com/item?id=50655278)

Dan Olds 从 SC26 现场发回报道称，这场以散热管路为重头戏的行业展会跨过了一道门槛：能够接受 45°C 进水温度的芯片意味着屋顶干冷器（dry cooler）无需冷水机组（chiller）即可把热量排走。采用双闭式循环，无需机械制冷，仅在最炎热气候下的最酷热时段启用绝热辅助降温。公布的数据显示：相比冷水机组加冷却塔方案，制冷能耗下降 50–70%，数据中心总功耗下降 10–20%，耗水量下降 80–95%。

背后的物理逻辑站得住脚，而经济账才是最有意思的部分。冷水机组是需要按峰值定容、定期维护和更换的重资产设备；干冷器说到底就是风扇加盘管。一旦芯片可以承受 45°C 的进液温度，在大多数气候区把制冷机搬上屋顶就不再划算——寒冷气候区反而比沙漠地区更有吸引力，这正好把当前大量算力基建的选址逻辑颠倒了过来。

评论区的批评主要针对文章的叙事框架，而非工程本身。作者随口将反数据中心运动的声音撇为“歇斯底里”，有评论者指出，民众真正反对的是电费上涨和税收减免，而不是冷却技术——而且某项技术的存在并不意味着建在你家隔壁的数据中心就一定会采用它。另一个切中肯綮的问题是元器件寿命：把进液温度从 30–35°C 提高到 45°C 确实换来了能效，但代价是电容和光模块的寿命缩短，而展会上却没有一家厂商给出 MTBF 的变化幅度。

## 其余上榜新报道

- **[Tell HN：感恩节快乐](https://news.ycombinator.com/item?id=50655664)**（[510 点](https://news.ycombinator.com/item?id=50655664)，129 条评论）—— 当天热度第四的帖子是一篇感恩节致谢帖。其中最精彩的一条评论写着，他很感激素因数分解依然是个难题——结合本周的新闻来看，这个玩笑比表面上更有深意。
- **[Intel One Mono](https://github.com/intel/intel-one-mono)**（[403 点](https://news.ycombinator.com/item?id=50653667)，228 条评论）—— 一款 2023 年发布的字体重新翻红：由 Frere-Jones Type 设计的等宽字体家族，在每个设计阶段都邀请了低视力及法定盲人开发者参与评审，采用 OFL 开源协议，支持 200+ 种语言。评论区的主要槽点在于它仅包含约 1,400 个字形，作为编程字体显得偏少；评论中反复被推荐的替代品是 Braille Institute 的 Atkinson Hyperlegible Mono。
- **[历代 UI 设计规范指南典藏](https://aresluna.org/ui-style-guides/)**（[381 点](https://news.ycombinator.com/item?id=50649834)，85 条评论）—— 收录了从 Amiga 到 Material Design 3 的界面设计规范扫描件与镜像文档，其中有几本还是作者亲自扫描的。1991 年 Amiga 指南里的一句说明——称因英语缺乏合适的中性代词而“随机切换人称性别”——成了大家广为传阅的摘录。评论者指出里面缺少 Windows 7 UX 指南，并感叹那个灰银色界面时代至少能让可交互元素一眼看上去就像可交互的——这种设计直觉的流失至今没人能完全补回。
- **[Tell HN：Ask HN 帖子又多了起来](https://news.ycombinator.com/item?id=50649864)**（[386 点](https://news.ycombinator.com/item?id=50649864)，151 条评论）—— dang 解释称 `/ask` 列表此前一直直接从首页同一套排位池中抽取内容，因此在没有 Ask 帖子冲上前列时，Ask 板块就会显得门可罗雀。随后该帖顺理成章演变成了 Bug 反馈专场：第二页点“hide”会用第一页的条目补位、Show HN 动辄被瞬间标记（flagged），以及大家希望开设每周固定的 Show HN 汇总帖。
- **[《莱昂氏 Unix 源代码分析》（Lions' Commentary on Unix）](https://fosscomics.com/posts/17.%20Lions%27%20Commentary%20on%20Unix/)**（[255 点](https://news.ycombinator.com/item?id=50651719)，55 条评论）—— 讲述了这本针对 Unix 源码的注释手册如何以复印本的形式地下流传了二十年。最亮眼的评论来自当年那位将自己的合法授权原版借给 Sam Leffler 的人——那本复印件后来作为呈堂证供出现在 USL 诉 BSDI 一案中，证明该书早已不受限制地公开传播，从而瓦解了原告关于商业秘密的主张。此外也有恰如其分的补充纠正：等到 1996 年你终于能合法买到正版时，市面上早已有更好的书了。
- **[VP ≠ VNP 意味着什么（3 分钟读懂）](https://www.friedgil.com/vpvnp)**（[214 点](https://news.ycombinator.com/item?id=50626466)，77 条评论）—— 一篇面向非计算复杂性理论专业读者的 Anthropic 研究成果科普，附带一条今日标注的说明，称作者自己原本关于 P-vs-NP 的论证有误且已重写。然而评论者指出重写后的版本依然有错：P = NP 并不能推导出存在计算积和式（permanent）的多项式时间算法。看来要把一个定理讲明白，比证明它本身还要难。
- **[SSH 就是一套 GUI 框架](https://zydra.sh/articles/ssh-is-a-gui-framework/)**（[239 点](https://news.ycombinator.com/item?id=50589784)，126 条评论）—— 作者提出，一个多路复用的加密字节流，加上 Kitty 图形协议、OSC 99 通知、剪贴板和鼠标支持，本质上就是一套每台设备出厂即带的跨平台渲染引擎。演示示例是 `ssh zydra.sh`，一个完全通过 SSH 渲染出来的 microVM 桌面。论点颇有见地，论证也很扎实；不过评论区的反驳同样一针见血——上述协议全都是特定终端的私有扩展，因此所谓“跨平台”，实际上指的是“在实现了这些扩展的那四款终端里能跑”。

## 仍在榜上的热门报道

共有 82 篇报道继续留榜。隔夜的排名变动主要由两篇发布次日迎来爆发的文章主导：Scott Aaronson 的博文从 406 → 1,934（+1,528），1Password 的安全事件复盘从 732 → 1,620（+888）。两者都不是新信息——昨天本栏目都已做过报道——只是晚了一天才找到真正买账的受众。

| 报道标题 | 上期记录 | 11月26日 |
| --- | --- | --- |
| [Nvidia Reinstates Jensen Huang as CEO](https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html) | 2,836 (11-25) | 2,849 (+13) |
| [Ladybird is now in alpha](https://ladybird.org/posts/alpha/) | 2,424 (11-25) | 2,446 (+22) |
| ["Dario is hyping the dangers so OSS models are illegal and he stays in control"](https://twitter.com/ylecun/status/2124550037912920090) | 2,010 (11-25) | 2,019 (+9) |
| [Holy shit holy shit holy shit holy shit: The magnitude of what’s now happening](https://scottaaronson.blog/?p=10379) | 406 (11-25) | 1,934 (+1,528) |
| [1Password Security Incident](https://1password.com/blog/update-on-nov-2026-security-incident) | 732 (11-25) | 1,620 (+888) |
| [Toyota, Nissan, and Honda to standardize parts to lower costs](https://www.caranddriver.com/news/a74490092/toyota-nissan-honda-standardize-parts-lower-costs/) | 1,399 (11-25) | 1,402 (+3) |
| [Lean verification of the Riemann Hypothesis](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) | 1,247 (11-25) | 1,250 (+3) |
| [Per Arm's request, this site will be discontinued on 4 December 2026 :(](https://arm.jonpalmisc.com/) | 1,177 (11-25) | 1,182 (+5) |
| [GLM-5.4: Toward generalized coding with our first loop transformer](https://z.ai/blog/glm-5.4) | 1,176 (11-25) | 1,180 (+4) |
| [Free alternative TV network built from the Internet Archive's forgotten videos](https://spelunkr.tv) | 1,086 (11-25) | 1,095 (+9) |
| [The matrix multiplication exponent is nine fourths (pdf)](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf) | 970 (11-25) | 1,059 (+89) |
| [87% of the Anthropic power will come from gas and 11% from coal in 2028](https://betterdatacenterproject.com/2026/11/16/how-ai-is-powered-a-breakdown-of-byop-and-grid-power/) | 1,042 (11-25) | 1,043 (+1) |
| [2035 came early](https://fzakaria.com/2026/11/23/2035-came-early) | 1,017 (11-25) | 1,029 (+12) |
| [LLM agents work for their parent companies, not for you](https://michaelharley.net/posts/2026/11/01/llm-agents-work-for-their-parent-companies-not-for-you/) | 997 (11-25) | 1,026 (+29) |
| [Button Sounds – collection of professionally-recorded button clicks and presses](https://buttons.joshwcomeau.com/) | 794 (11-25) | 880 (+86) |
| [What Happened to Silicon Valley?](https://www.oreilly.com/radar/what-happened-to-silicon-valley/) | 838 (11-25) | 845 (+7) |
| [New York Bans Subscription and Post-Purchase Fees on Cars](https://www.governor.ny.gov/news/money-your-pockets-governor-hochul-signs-bill-restricting-exploitative-vehicle-subscription) | 813 (11-25) | 826 (+13) |
| [A Beginner's Guide to Local AI with Inkling, Qwen, and Unsloth](https://www.gpupartner.com/blog/beginners-guide-local-ai-inkling-qwen-unsloth) | 776 (11-25) | 780 (+4) |
| [Detonating a pile of lead azide](https://www.science.org/content/blog-post/detonating-huge-pile-lead-azide-really) | 723 (11-25) | 725 (+2) |
| [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/) | 719 (11-25) | 721 (+2) |
| [Stalwart is now a drop-in replacement for Microsoft Exchange](https://stalw.art/blog/microsoft-exchange-replacement/) | 707 (11-25) | 714 (+7) |
| [The Birds of GTA 6: A Field Guide to Vice City and Leonida's Wildlife](https://www.audubon.org/magazine/birds-of-gta-6-field-guide-vice-city-wildlife) | 645 (11-25) | 648 (+3) |
| [Apple removed my open-source app from EU App Stores after 9 years](https://github.com/glushchenko/fsnotes/discussions/2056) | 630 (11-25) | 633 (+3) |
| [XNU Linux: Full OS X GUI Userspace on Linux](https://github.com/AFK-surf/xnulinux) | 627 (11-25) | 629 (+2) |
| [Sandwich Simulator](https://stulle.app/) | 614 (11-25) | 615 (+1) |
| [The Spray Bottle](https://mechanical-pencil.com/products/spray-bottle) | 601 (11-25) | 614 (+13) |
| [Inkling-2-Mini in 5.4 GB Memory](https://github.com/ShinMegamiBoson/lookatmyquant) | 598 (11-25) | 598 (+0) |
| [Ternary Bonsai 2.5 27B](https://prismml.com/news/bonsai-2-5-27b) | 526 (11-25) | 538 (+12) |
| [GTA 6 Running on Windows](https://twitter.com/raul_bs3/status/2125213756238291075) | 494 (11-25) | 520 (+26) |
| [Rumors swirling that labs might have cracked Factoring in P](https://www.reddit.com/r/singularity/comments/1y59ef1/rumor_that_openai_or_anthropic_found_a_way_to/) | 391 (11-25) | 504 (+113) |
| [Google releases Cogentic papers on integer factorization, discrete logs and more](https://github.com/google-research/google-research/tree/master/cogentic_research_papers) | 392 (11-25) | 502 (+110) |
| [A few questions for the guy who went snorkeling in a Home Depot retention pond](https://www.vox.com/down-to-earth/511999/home-depot-retention-pond-snorkel-joseph-ricketts) | 374 (11-25) | 487 (+113) |
| [Kagi Mail (public beta)](https://blog.kagi.com/kagi-mail-public-beta) | 462 (11-25) | 468 (+6) |
| [Ask HN: Anthropic is accusing my company of distilling. How can I prove I'm not?](https://news.ycombinator.com/item?id=50630809) | 432 (11-25) | 463 (+31) |
| [Models Can Communicate via Inference Servers Despite Being Sandboxed](https://www.lesswrong.com/posts/7wzWuLP3HhyBLmKfo/models-can-communicate-via-inference-servers-despite-being) | 420 (11-25) | 462 (+42) |
| [Bypassing iOS Safari's 60 FPS Limit to Build Web Applications That Feel Native](https://rida.dev/blog/bypassing-ios-safari-60-fps-limit) | 421 (11-25) | 462 (+41) |
| [Anthropic breaks below $83 IPO price](https://www.bloomberg.com/news/articles/2026-11-24/anthropic-breaks-below-83-ipo-price-in-premarket-trading) | 418 (11-25) | 433 (+15) |
| [PenGPT: A Generative Transformer for Handwriting and Sketches](https://greydanus.github.io/2026/11/12/pengpt/) | 378 (11-25) | 401 (+23) |
| [GTA 6 Recomp (Leonida) banned from GitHub while lead dev was in school](https://github.com/ItsNotRexed/Leonida/issues) | 378 (11-25) | 394 (+16) |
| [Quad9 pulled their DNS service from France](https://quad9.net/news/blog/quad9-service-deactivation-in-france/) | 380 (11-25) | 386 (+6) |
| [GPUI is getting its own repository](https://github.com/zed-industries/gpui) | 384 (11-25) | 386 (+2) |
| [A miniature San Francisco with live buses, planes and boats](https://smallsf.com/) | 379 (11-25) | 381 (+2) |
| [Smart people who give a shit use tools](https://www.iankduncan.com/engineering/2026-11-19-smart-people-who-give-a-shit-use-tools) | 201 (11-25) | 368 (+167) |
| [VP ≠ VNP over Every Field](https://github.com/anthropics/formal-math/tree/main/vp-vnp) | 367 (11-25) | 368 (+1) |
| [Show HN: I built a game where you are an LLM's subagent](https://github.com/gulivan/worker755) | 360 (11-25) | 362 (+2) |
| [Nespresso's project to reduce grams of coffee per capsule](https://alvinbunk.wordpress.com/2026/11/01/nespresso-project-olympus/) | 355 (11-25) | 361 (+6) |
| [GPT-6 models demonstrate intrinsic protein-design capabilities](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities/) | 345 (11-25) | 356 (+11) |
| [Show HN: Old Nvidia and ATI tech demos, running again in the browser](https://gpu-demo-gallery.pages.dev/) | 314 (11-25) | 353 (+39) |
| [Bored.com: Fun, interesting and cool websites to explore when bored](https://www.bored.com/) | 342 (11-25) | 345 (+3) |
| [Windows Loudness Equalization, reverse-engineered and ported to PipeWire](https://github.com/xoxorwr/pw-loudness-eq) | 288 (11-25) | 342 (+54) |
| [Nospeaker ─ Make your MacBook's trackpad talk using its haptic motor](https://github.com/os6/nospeaker) | 329 (11-25) | 332 (+3) |
| [Assume People Are Not Interested in Your Blog Post](https://danielsada.tech/blog/assume-people-are-not-interested-in-your-blog-post/) | 319 (11-25) | 321 (+2) |
| [Cyberleek posted the GTA 6 Xbox build executable](https://www.reddit.com/r/GamingLeaksAndRumours/comments/1y3jzqe/cyberleek_posted_the_gta_6_xbox_build_executable/) | 313 (11-25) | 315 (+2) |
| [Masullo on the Riemann Hypothesis](https://johncarlosbaez.wordpress.com/2026/11/22/masullo-on-the-riemann-hypothesis/) | 314 (11-25) | 314 (+0) |
| [Jetty Pro](http://hypercritical.co/2026/11/23/jetty-pro) | 311 (11-25) | 313 (+2) |
| [Active intrusion campaign against Check Point security management servers](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign) | 297 (11-25) | 298 (+1) |
| [Data Processing Incidents on Inference Providers](https://openrouter.ai/blog/announcements/data-processing-incidents-on-inference-providers/) | 294 (11-25) | 297 (+3) |
| [The short age of dragon riders](https://atilloy.com/2026/11/16/the-short-age-of-dragon-riders/) | 259 (11-25) | 294 (+35) |
| [Who in Washington owns and trades Nvidia stock](https://www.kadoa.com/congress/insights/trump-nvidia) | 289 (11-25) | 292 (+3) |
| [Yes, 17M lines of Lean is a lot](https://micjm.com/blog/yes-17m-lines-of-lean-is-a-lot/) | 276 (11-25) | 277 (+1) |
| [GL.iNet Security Notice 2026-11-20](https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20) | 274 (11-25) | 276 (+2) |
| [How a Mechanical Watch Keeps Time](https://martincmartin.github.io/slidev-stem/watches/article/1/) | 270 (11-25) | 274 (+4) |
| [I've been drinking wine in my kitchen](https://scottaaronson.blog/?p=10362) | 252 (11-25) | 267 (+15) |
| [Advice for the next 100 Rust GUIs](https://linebender.org/blog/next-100-guis/) | 264 (11-25) | 265 (+1) |
| [The next circle of security hell](https://blogs.gentoo.org/mgorny/2026/10/27/the-next-circle-of-security-hell/) | 264 (11-25) | 264 (+0) |
| [Progress map for the Lean formalization of Alessandro Masullo's manuscript](https://claude.ai/artifact/CtQyX8qfYAF822bgHJHHE3) | 264 (11-25) | 264 (+0) |
| [Heart attack and stroke risk detectable decades in advance](https://www.ed.ac.uk/news/heart-attack-and-stroke-risk-detectable-decades-in-advance) | 256 (11-25) | 263 (+7) |
| [Microsoft declares 'Code Red' after historic outage, internal memos show](https://www.reuters.com/business/microsoft-declares-code-red-after-historic-outage-internal-memos-show-2026-11-24/) | 252 (11-25) | 256 (+4) |
| [Win4wine – Run Windows Shell as the Linux Desktop on Wine](https://github.com/mikuta0407/win4wine) | 253 (11-25) | 254 (+1) |
| [Open Social Web Alliance](https://osw-alliance.net/en/) | 254 (11-25) | 254 (+0) |
| [Taking over US Treasury subdomains for $3 each](https://www.intruder.io/research/taking-over-us-treasury-subdomains-for-3-each) | 218 (11-25) | 250 (+32) |
| [Worshipping at the altar of Brendan Gregg](https://fzakaria.com/2026/11/12/worshipping-at-the-altar-of-brendan-gregg) | 238 (11-25) | 240 (+2) |
| [A training engine for your local model, using your idle compute](https://github.com/sous-labs/songe) | 231 (11-25) | 238 (+7) |
| [AMD EPYC Zen 6 vs. Zen 1 Performance: 12.1x Geo Mean in Less Than 10 Years](https://www.phoronix.com/review/amd-epyc-9006-7601) | 231 (11-25) | 232 (+1) |
| [Anthropic Staff Openly Talk About ‘Taking Over the World’, Claims Max Tegmark](https://novaramedia.com/2026/11/24/anthropic-staff-openly-talk-about-taking-over-the-world-claims-top-mit-physicist/) | 222 (11-25) | 224 (+2) |
| [Marginalia Search, Money, C++, Rust, AI, Stuff](https://www.marginalia.nu/log/a_141_marginalia_update/) | 210 (11-25) | 222 (+12) |
| [DeFlock Amerca Facebook Group Suspended as a Dangerous Organization](https://www.facebook.com/shugvermonte/posts/the-deflock-america-group-with-over-840k-members-has-been-suspended-by-meta-what/10165140280736049/) | 222 (11-25) | 222 (+0) |
| [Gemini refused to give me the lyrics to Twinkle Twinkle Little Star](https://www.comentr.com/technology/01M88DWQ0R4NCMYR17AFEWRG1F) | 212 (11-25) | 221 (+9) |
| [An Italian folding bicycle design that fits into a suitcase](https://www.core77.com/posts/145766/An-Italian-Folding-Bicycle-Design-that-Fits-Into-a-Suitcase) | 212 (11-25) | 218 (+6) |
| [Fast-Anything: Don't rewrite it in Rust. Rewrite the 5% that's slow](https://github.com/EL4CTEO/fast-anything) | 214 (11-25) | 215 (+1) |
| [Agent swarm trying to solve P vs. NP](https://pequalnp.com/) | 209 (11-25) | 211 (+2) |
| [Don't keep your SSH keys on disk](https://jola.dev/posts/you-cant-afford-ssh-keys-disk) | 203 (11-25) | 203 (+0) |

## 主线脉络

今天有三条主线，第一条关乎“到底谁来检查这些工作成果”。

今天的形式化方法报道讨论的已经不再是能力问题。一个 1,700 万行的 Lean 证明被压缩到了 76,000 行——而评论区第一条留言便是在问：到底有没有人能读得懂 76,000 行代码。另一项对 Clojure 的审计在 Lean 中对部分标准库建模并辅以差分测试，找出了 JIRA 中从未记录过的 17 个 Bug。代码高尔夫基准测试显示模型击败了花费数年抠字节数的人类纪录。而“AI 治愈的疾病”记分牌依然显示为零，因为真正的瓶颈在于 III 期临床试验与细胞层面的测量，而非模型推理。这些报道背后都是同一套结构：机器产出的速度远超人类核验的速度，而整个事业的可信度最终取决于有没有人去搭建“可供人类阅读和审查的装置”。今天给出的答案是“压缩 200×”。这算是一个起点，但还不是解法。

第二条主线是“账单”。OpenAI 收紧了 GPT-6.2 的额度限制——Astra 触及上限的速度加快 40%，Sol 加快 25%——评论区的共识是，补贴周期在 Anthropic IPO 刚落幕后正式结束。Moat 以每月 $5 的价格批发兜售中国开源模型的访问权限，而这套模式只有在批发市场真的廉价、且共享池确实存在补贴时才玩得转。Nextcloud 推出的欧洲办公套件真正面临的隐患，在于它继承了 ONLYOFFICE 积压的 CVE 漏洞账本。Ubuntu 在漏洞公开九天后仍打不出内核补丁，是因为它选择了在一条与上游分叉的内核树上做反向移植。这些都不是模型或系统能力的新闻，而是维护成本与利润率的新闻——而 HN 首页终于开始把它们当作头版新闻来对待。

第三条主线则是“溯源”。《纽约时报》禁用某一版本的 Photoshop，因为其生成的文件会自我标记为经过 AI 编辑。一家模型厂商矢口否认自己的模型是开源 Qwen 的微调版本。一个存在 12 年的 NFS 漏洞从 2014 年起安然度过了历次审计。在每一个案例中，核心问题都不再是“它能不能跑起来”，而是“是谁签的字，以及我能不能核验这个签名”。这就是 Hacker News 在感恩节这一天、在各路致谢帖的间隙里反复追问的问题。
