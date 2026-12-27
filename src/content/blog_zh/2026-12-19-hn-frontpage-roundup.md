---
title: "Hacker News 首页精选 — 2026年12月19日"
pubDate: 2026-12-19
description: "Anthropic 的研究安全防护措施遭到开源界抵制，Anna's Archive 转为种子群模式运作，一家税务机构对 850 万名未获通知的数据泄露受害者压下不报，AI 生成的漏洞报告则将一名 JPEG 维护者淹没。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

在 13:00 PST 时，排名前 500 的条目中有 145 篇突破 200 点，高于昨日的 116 篇。其中 30 篇为档案库新收录报道，其余 115 篇为延续上榜报道，且当中 23 篇的得分变动达到或超过 20 点。全天只有一个重心：Anthropic 决定禁止在其模型中进行 AI 研究，首页整天都在争论谁有资格从事研究，以及替代方案究竟是什么模样。

## Anthropic 正成为科学自由的最大威胁之一 — 1,505 点

**1,505 点** · 581 条评论 · [twitter.com](https://twitter.com/mark_k/status/2134189805395120497) · [HN 讨论](https://news.ycombinator.com/item?id=50965083)

Mark Kretschmann 对昨日安全防护公告的回应成了今天首页分享最多的内容。他的论据立足于历史：Google 的研究人员在 2017 年发明了 Transformer 并且没有将其藏匿，Anthropic 依托公开发表的研究成果建立起一家估值数十亿美元的公司，而如今身处前沿位置后，它却蓄意削弱其公开模型的能力。他反复引用的那句话就埋在公告正文里——“我们的内部研究模型没有这些限制”——也就是说，除非递归自我改进发生在 Anthropic 的办公室内部，否则它就被视作生存威胁。他还点出了此次限制的目标：能够以大幅减少的计算量训练模型的算法，而这恰恰是让独立实验室得以参与竞争的关键成果。

讨论区阵营分明。一方认为公司有权不发布某款产品，外人本就没有权利索取他人的模型权重，如果想要武器级模型大可以自己去造一个。另一方则是已经因此受挫的用户：有评论者表示自己整理简历的请求遭到拒绝，只因其中涉及细菌基因操作；另一位关于离散对数的问题被拒；还有一位计算化学爱好者称整个领域都被列入了黑名单。多人表示，这些拒绝响应已经让开源模型从意识形态偏好变成了现实默认选择——闭源模型固然更强，但开源模型至少真能干活。获赞最高的评论是教皇亚历山大六世在 1501 年关于管控印刷商的一段引语。

## Anna's Archive 种子群分级救援 — 1,422 点

**1,422 点** · 372 条评论 · [project-elyx.github.io](https://project-elyx.github.io/ATor/) · [HN 讨论](https://news.ycombinator.com/item?id=50955002)

网站下线后的务实后续：一份收录集合中所有种子的排行榜，按做种数、体积以及一套“Anna 公式”进行评分，并划分为已失效（dead，0 个做种者）、危急（critical，1-2 个）、濒危（endangered，3-5 个）和健康（healthy，>5 个）四个等级。用户按紧急程度排序，复制磁力链接，粘贴进 qBittorrent 并持续做种。页面还提供了一个做种生成器，能根据你输入的可用磁盘空间，挑出最危急的种子组合。这是为失去网站的种子群打造的分级调度工具，也是围绕该档案库争论三天以来最具实操价值的东西。

讨论区最集中的批评指向状态标签。“已失效”仅仅意味着当前没有做种者，而对于由大量独立可读小文件组成的档案库而言，完成度达 99% 的种子群依然可用，且日后仍可能有做种者上线——更准确的叫法应当是“无做种（unseeded）”或“休眠（sleeping）”，而不该用一个暗示数据已彻底消失的词。有人分叉了该站点，改为每 15 分钟从存储桶刷新读取一次；还有人写了一个 Go CLI 工具，直接对接 Transmission，结合本地已在做种的内容和剩余磁盘空间，挑出可容纳的最濒危种子。至于目前大多数商业 VPN 已停止提供端口转发，用户究竟该如何安全做种，这个开放问题尚无人给出妥善答案。

## MIT + NO CLAUDE 许可证（MITNC-1.0） — 1,298 点

**1,298 点** · 353 条评论 · [github.com](https://github.com/the-shop/mitnc) · [HN 讨论](https://news.ycombinator.com/item?id=50966598)

一份向除 Anthropic, PBC 以外所有人授予 MIT 风格权限的许可证：其排除条款点名列出了关联实体、代表该公司行事的人员、爬虫、训练与评估流水线、产品以及内部研究模型，并保留了所有文本与数据挖掘权利（包括依据欧盟《单一数字市场版权指令》（EU DSM Directive）Art. 4(3) 享有的权利）。文本直接援引 12 月 18 日的公告作为其出台原因。其核心立场是：公共建设者不应把代码和文字无偿奉献给一家在限制公开 AI 研发的同时却对其自身研究模型不设上限的实验室。

评论者在“政治表态”与“根本不算许可证”之间产生分歧。开源定义明确禁止歧视特定个人或群体，因此这至多属于源码可用（source-available）协议；不少人将其类比为 Douglas Crockford 的“向善不向恶（Good, Not Evil）”条款，以及 Stuart Semple 那款除了 Anish Kapoor 之外谁都能买的黑色颜料。真正的反对意见在于适用范围：它只点名了一家公司，既约束不了下一家，又在背离 MIT 条款的同时沿用了 MIT 的名号。讨论中最尖锐的问题是，在智能体时代这种条款究竟还有没有作用——如果一个智能体读取了你的代码仓库、理解其逻辑并重写出一套全新实现，产出代码又适用哪份许可证？对此没人能给出像样的答案。

## Wix 退还了我的 com 域名转入费用、锁定账户，如今还宣称拥有该域名所有权 — 957 点

**957 点** · 293 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=50962809) · [HN 讨论](https://news.ycombinator.com/item?id=50962809)

一篇自带截止期限的 Ask HN 帖子。发帖人将一个已持有多年域名转入 Wix，Wix 随后退还了交易款项并锁定了该新账户（该账户唯一的活动就是此次转入），接着要求通过邮件发送身份证件和银行卡照片，拒绝提供安全上传链接；在证件信息与注册人完全匹配后，仍拒绝解锁或提供 EPP 转移码，如今甚至声称退款意味着该域名归 Wix 所有。ICANN 投诉渠道每两到三周才回复一次，且反复索要曾经向 Wix 申请过授权码（auth code）的证据。

参与讨论的域名注册商从业者指出，退款的转入流程根本不是这样运作的：失败或被退款的转入请求应当将域名退回原转出注册商，发帖人应当咨询域名律师（其中提到了 John Berryhill）。更普遍的建议依旧如出一辙：不要把托管服务商当作域名注册商来用——Wix 只是 Tucows 的转售商，其 DNS 面板连 AAAA 记录字段都没有，域名转移过程也拖沓不堪。还有一位评论者认为整件事可能是他人试图入侵该账户而触发的反欺诈锁定，这或许也能解释对方为何要求进行 KYC 核验。

## Muse Glimmer 1.5 — 731 点

**731 点** · 217 条评论 · [dev.meta.ai](https://dev.meta.ai/models/muse-glimmer) · [HN 讨论](https://news.ycombinator.com/item?id=50957517)

Meta 发布的 30B 稠密多模态模型，采用 Apache 2.0 协议，面向单张消费级 GPU 或 Mac 上的本地智能体。Meta 官方给出的数据表显示出相较 1.0 版本的跨越式提升：AA-Briefcase 1,547 对 480，DeepSWE 74.1 对 4.4，OSWorld 32.1 对 1.9，Terminal-Bench 4.1 34.9 对 0.5，配合 Python 工具时 ScreenSpot Pro 达到 72.6/83.9。该模型支持屏幕与文档输入，可通过 Ollama 风格的本地栈运行；Hugging Face 页面已上线模型权重。

讨论区普遍认为，开放权重本地模型在本月跨越了一个关键门槛。已有用户在 M5 Mac 和 DGX Spark 设备上运行该模型，反馈其写出了之前需要反复催促 Qwen4 35B 才能产出的代码，只是生成速度更慢。最有价值的反驳观点指出：在 Artificial Analysis 基准测试中，它每项任务消耗约 75k tokens，而 Qwen4 35B-A3B 则高达 275k，因此尽管稠密模型单 token 生成较慢，按单任务耗时计算反而可能更快。一项视觉评测在肯定其相比 1.0 有明显进步的同时，将其图片转 HTML 的能力评价为“勉强可用”；此外，对于考虑在磁盘上保留哪款 30B 模型的用户来说，它的基准性能档位恰好有意对齐了周二发布的 Mistral 5 Nano。

## 扩展我们在 AI 研究上的安全防护措施 — 710 点

**710 点** · 739 条评论 · [anthropic.com](https://www.anthropic.com/news/expanding-safeguards-ai-research) · [HN 讨论](https://news.ycombinator.com/item?id=50960304)

Sam McCandlish 的这篇文章正是众人争论的核心所在。从下一代 Opus 模型开始，Anthropic 将禁止 Claude 协助开展预训练研究——涵盖所有模型规模下的预训练数据、分词器、模型架构、优化器以及缩放规律。自 Fable 5.2 起，该公司还调整了公开发布模型的训练方式，通过限制模型“知道什么”而非“如何行动”，来减缓每代模型在 LLM 研发能力上的提升速度。官方给出的理由是算力倍增器（compute multipliers）：能够将训练成本减半的算法改进本质上是想法，会通过论文、泄密、代码共享和人员跳槽以芯片所不具备的方式迅速扩散。内部研究模型不附带这些限制。文章同时承认，6 月推出的一项暗中削弱回答质量的安全防护措施是一个错误决定。

讨论区几乎一致认为此举意在维护竞争优势，区别仅在于措辞委婉与否。最具杀伤力的反驳是：如果一场预训练实验动辄耗资数百万美元，研究者多半早就能接触到其他助手，因此这项限制的信噪比很差。多位评论者认为预训练找错了靶子，当前真正带来能力跃升的是 RL 环境；另有两人指出，“内部模型豁免”并非外界猜测，而是白纸黑字写明的事实。还有一种替代解释被反复提及：模型能力提升正在触及平台期，而用“安全”包装减速本身几乎没有发布成本。

## 《GTA VI》现已可在 Linux 上以 30 FPS 游玩 — 677 点

**677 点** · 642 条评论 · [portwatch-vi.xyz](https://portwatch-vi.xyz/) · [HN 讨论](https://news.ycombinator.com/item?id=50957790)

PortWatch-VI 追踪所有将泄露的 Xbox Series 构建版本重编译、模拟或移植到 PC 的严肃尝试，并采用单一量表评分：前 30% 由社区测试验证的里程碑阶梯构成，其余部分则衡量帧率、与主机版的画面一致性以及内存占用。100% 代表在中端 PC 上以 30fps 运行主机级画质。该网站本身只是一个进度追踪器，不提供下载，其当前首页大标题对“GTA VI 目前能在 PC 上运行了吗？”的回答仍是“还不行”。

真正的进展体现在评论区里。在可执行文件流出 25 天后，已有用户报告在超分 4K 下稳定 40fps、在新款 AMD 显卡上 1440p 达到 70+ fps、有人靠不断催促 AI 优化而跑到 60fps，甚至能在 Mac Studio 上游玩。质疑的声音同样合情合理：没有 1% low 帧率数据，“可游玩”的标准本就很低，而且网站页面带着明显的 LLM 生成痕迹。从法律层面来看这很简单——这是一次泄密而非 PC 正式版——但从技术故事来看，这是一个由人类和智能体在公开环境下协作推进的大规模移植项目，其推进速度超过了过去十年的模拟器开发史。

## Anthropic 经形式化验证的 Rattle 解析器存在三个漏洞 — 551 点

**551 点** · 146 条评论 · [modulovalue.com](https://modulovalue.com/blog/bugs-in-a-verified-parser/) · [HN 讨论](https://news.ycombinator.com/item?id=50958822)

Rattle 是 Anthropic 前一天发布的类 Rust 语言，附带一个经过形式化验证的解析器；其契约以证明助手 AnTT 编写。文章找出了三段解析器会拒绝、而仅相差一个 token 的对照组输入却能通过的代码：在 match 分支的字符字面量前放置 `#[allow(...)]` 提示会破坏该分支；将名为 `spec` 的 trait 约束放在最后一个位置会破坏 trait 声明；以及 `for "x86-64-v3"` 循环会被拒绝。这三处都属于误拒绝，而非不安全的误接收。

真正有意思的是背后的成因。该解析器被证明与一套写成可执行文法的规范一致，证明过程也校验通过，但规范本身所表达的约束比作者本意略窄。有评论者指出，Rattle 自己的 README 就写明前端是受信任且未经验证的，甚至还列出了已知的前端漏洞——因此标题里的“已验证”实际涵盖的范围比表面看起来更有限。其他评论者则顺势谈及 Lean 热潮下更普遍的现象：数学定理的规范往往只有寥寥数行且客观明确，而程序规范动辄数千行、带有主观性，漏洞如今正藏身于此。Rattle 的作者也现身讨论区，认同意图到规范之间的鸿沟是一个开放的设计难题。

## Tell HN：Opus 5.5 拒绝处理任何“涉生物”代码 — 520 点

**520 点** · 198 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=50968353) · [HN 讨论](https://news.ycombinator.com/item?id=50968353)

一名生物医学博士后反映，其所在实验室负责分析人体血细胞数据并在其上训练深度学习模型。该研究机构申领了 Claude For Science 折扣，最初大约顺畅使用了两个月，随后 Opus 5.5 开始针对健康捐献者的稳态数据会话打上 `Details: [bio]` 标记并拒绝触碰相关代码。就连一份申请算力以构建通用生物信息学工具的经费提案也遭到拒绝。目前 Fable 5.2 尚可工作，但只是暂时如此，发帖人表示自己对任何一家供应商都没有忠诚度可言。

回复区迅速将其串联成一个普遍现象：一名微生物学研究生称其湿实验与生物信息学提示词时而被拒、时而通过；一名 R1 高校 IT 人员表示，自 Fable 5 以来 Claude 在生物和化学领域就基本不可用，而所谓的“认证研究者”豁免通道形同黑洞；还有一名评论者的提交记录里带有“oncolytic virus（溶瘤病毒）”字样，由于系统提示词中会带入提交信息，导致此后的每一条提示词都会被拦截。网络安全从业者也在漏洞简历和威胁建模上遇到了同样遭遇。最终站住脚的两条结构性论点是：将常规科研工作锁在秘而不宣的企业级套餐之后本身就是一种商业模式，而一个收费设障且无需问责的拒绝层，正是公用事业监管存在的意义。

## 英国税务机构遭黑客入侵且从未告知 850 万民众其数据被盗 — 509 点

**509 点** · 97 条评论 · [therecord.media](https://therecord.media/british-tax-agency-hacked-and-never-told-victims) · [HN 讨论](https://news.ycombinator.com/item?id=50955223)

HMRC 早在 2023 年 3 月就已得知 CVE-2017-10271 这一极易被利用的 Oracle WebLogic 漏洞，但因即将从该数据中心迁出，便判定该风险尚可接受。随后迁移进度拖延；攻击者在同年晚些时候利用该漏洞入侵且未被察觉；NCSC 于 2024 年 1 月才通报 HMRC，此时距离攻击者最后一次有记录的活动已过去三个月。英国信息专员办公室（Information Commissioner's Office）于周五对该机构予以训诫。姓名、住址及联系日期遭窃取的 850 万民众至今仍未获通知。

真正令该机构难辞其咎的细节在于其自身的补丁政策：高危漏洞必须在 30 天内修复，而这项政策恰恰是在收到该漏洞通报的两个月前刚制定的。该机构自己的事件报告也警告称，相关数据可能被用于网络钓鱼并在暗网出售。评论区逐一拆解了所谓“低敏感度”的辩解——一份带有精确日期和时间的税务机关联系人员名单，本身就是现成的钓鱼目标清单——并指出 HMRC 对外口径竟是“客户无需联系我们”。监管机构将政府自家的 Cyber Essentials 标准称为最低底线，而该机构足足落后了六年。

## CockroachDB 新版本将转为闭源 — 441 点

**441 点** · 270 条评论 · [cockroachlabs.com](https://www.cockroachlabs.com/blog/source-code-protection/) · [HN 讨论](https://news.ycombinator.com/item?id=50957123)

Peter Mattis 于 9 月 15 日发布的文章再次浮出水面，原因不言自明。其演进轨迹如下：2019 年之前为开源，随后转为 Business Source License，2024 年采用 CockroachDB Software License，如今新版本将不再提供源码。官方给出的理由是 AI：LLM 能够大规模暴露实现细节与漏洞，公开代码中的隐患被利用的速度快于补丁发布速度，并且“面对 Mythos，一边公开源码一边防御 AI 辅助分析，无异于绑着一只手去战斗”。

评论区从正反两面否定了这套安全说辞。逆向工程师指出事实恰恰相反——在后 LLM 时代，他们反而宁愿不看源码，因为源码只会把人引向作者早就知晓的漏洞——把闭源称作安全措施，不过是“隐晦式安全（security through obscurity）”。评论者提到 Cloudflare 正在为其自建的 CockroachDB 分支招聘人手（Durable Objects 依赖它），Oxide 维护着一个 22.1 分支，而 23.1.28 版本在今年 4 月重新以 Apache-2.0 授权。有人指出了最浅显的道理：既然 AI 找漏洞这么厉害，那就花钱买 AI 来审计自己的代码，而不是拒绝发布源码。

## M5 Max MacBook 在 Linux 下以 70fps 运行《赛博朋克 2077》 — 413 点

**413 点** · 247 条评论 · [weirdware.io](https://weirdware.io/aurora/cyberpunk-performance.html) · [HN 讨论](https://news.ycombinator.com/item?id=50960211)

这是一份针对单台机器的基准测试页面：一台配备 M5 Max、40 核 GPU 与 128GB 内存的 16 英寸 MacBook Pro，在 Aurora Linux（基于 Borealis）与 macOS 原生 Metal 下对比运行 Cyberpunk 2.51。在 2560×1600 原生分辨率高画质下，Linux 跑出 70.65fps，macOS 为 73.13fps——达到 Metal 成绩的 96.6%。低画质原生分辨率为 138 对 162，光追极致（RT Ultra）为 39.2 对 42.1，且 Linux 在每一档画质下的帧时间都略胜一筹。

评论区补齐了上下文。一台不到 $2,500 的 RTX 5070 Ti 笔记本在游戏上就能胜过一台 $4,400 的 Mac，因此这并非性价比故事，而是兼容性故事。关键在于：一款经过转译的 Windows 游戏，运行在非原生 GPU 驱动和 Linux 用户态环境中，如今的性能已经逼近厂商自家路径的几个百分点以内。有人报告在 M4 Pro 上跑 Linux，发现 Hogwarts Legacy 在上面的表现优于 CrossOver；还有人询问转译器是不是 FEX，但无人作答。文章作者也现身了评论区。

## Show HN：单张 RTX 3090 运行 Mistral 5 Nano（95B）达到 107.9 tok/s — 406 点

**406 点** · 116 条评论 · [github.com](https://github.com/V3sr/chonk.cpp) · [HN 讨论](https://news.ycombinator.com/item?id=50956530)

chonk.cpp 是一套让 llama.cpp 运行显存装不下的稀疏 MoE 模型的 CUDA 脚手架：热专家常驻缓存于 GPU，冷专家通过 PCIe 流式传输并与计算过程重叠。其核心成绩是在一张 24 GB 的 3090 上运行磁盘占用 49.7 GiB 的 NemoChonk-Nano-95B-A7B，4K 上下文下解码速度达到 108.2 tokens/s，热启动短代码场景下为 119.3 tokens/s。名称中的 A7B 才是关键——95B 总参数中每次仅激活 7B 参数，因此模型体积虽大，单 token 的计算量却不大。

讨论区立刻上手实测。一位评论者自测发现 chonk 在 3090 Ti 上比 NInfer 慢得多，随后作者发布了 v1.1，将 32K 下的预填充速度从 412 提升至 1,625 tok/s，解码速度从 67.6 提升至 79.3，并表示这已抹平差距。其他人报告在 4090 上达到 70 tok/s，在 Strix Halo 上实现 2k 预填充及 70-140 的生成速度。真正值得关注的信号藏在评论区的账本里：一张自己的显卡以持续 120 tok/s 的速度跑出相当于 5.5 Haiku 档位的模型，相当于每天省下 $5-25 的 API token 费用。

## Ask HN：个人如何帮助改进开放模型？ — 392 点

**392 点** · 150 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=50960937) · [HN 讨论](https://news.ycombinator.com/item?id=50960937)

Anthropic 限制令出台后的现实之问：如果前沿实验室不让你做预训练研究，个体究竟能做什么？回答对算力规模保持清醒，对杠杆点则极为具体。预训练遥不可及，但小模型的 PEFT 微调可行，其中 Allen AI 因为数据集和方法论完全公开而被推荐作为基础模型。被提及杠杆最高的一项贡献，是将你深耕的某个垂直领域提炼成高质量的 RL 环境——这正是各大实验室反复表示紧缺的东西。

次一级的路径包括：清洗与构建数据集、效率研究（但也有人坦承，任何惠及开放模型的效率突破往往对闭源实验室帮助更大），以及资金投票——把钱付给 DeepSeek、GLM、Kimi 而非前沿闭源厂商。有评论者提议建立一个由个人贡献的开放训练语料库，并在许可证中禁止身家超过十亿美元的实体使用。讨论中的另一条对立支线则围绕一个现实顾虑：把 Claude 或 Codex 的会话日志提交给中国实验室，是否会导致账号被封。

## 科技界的浪费现象 — 385 点

**385 点** · 255 条评论 · [tadaima.bearblog.dev](https://tadaima.bearblog.dev/buy-buy-buy-consume-consume-consume/) · [HN 讨论](https://news.ycombinator.com/item?id=50964784)

一篇切入点极小的随笔：作者至今仍在用一台 iPhone 8，常因此被调侃，摔过上百次，屏幕完好、电池已老化，而 AT&T 停止免费换新后，他才第一次真切意识到一台新手机要大约 $500。既然手里的东西还能用，为什么要换掉它。文中更宏观的观察来自一名学生拍摄的视频，内容直指美国人不断替换完好无损物品的习惯。

这是当天首页技术含量最低的一篇文章，却也最贴近普通人的日常生活。把它放在一边是 300 亿参数模型在本地运行、一边是一年前的笔记本跑出 70fps 的同一天，成了一种巧妙的对照：当软件不再倒逼新硬件时，延长现有硬件使用寿命的理由就更有说服力了。

## 即便点击生效，“全部拒绝”也未能阻止热门网站的追踪行为 — 351 点

**351 点** · 181 条评论 · [opendingo.com](https://opendingo.com/research/2026-11-popular-websites) · [HN 讨论](https://news.ycombinator.com/item?id=50961743)

原网页无法加载——该站点对我们尝试的所有抓取方式都返回 Cloudflare Workers 1027 限流页面——因此本文引用的数据来自 HN 讨论区中的转述。研究结论显示：在同意横幅的“全部拒绝（Reject all）”按钮确实奏效的网站上，在用户做出选择前就已加载过的追踪服务，会在点击后再次加载，讨论区引述的比例范围在 27% 到 87% 的网站之间。

评论区围绕“如何发生”与“为何如此”展开。人们描述的机制是：同意状态被写入 localStorage 或 TCF 字符串，随后由第三方标签自行读取，因此网站的同意管理器能管到什么程度，完全取决于第三方标签是否愿意遵守。一位维护开源同意管理器的评论者称，网站几乎很少将其配置正确。其他人指出了法律漏洞：受监管的是网站运营方的征得同意行为，第三方自身的数据收集未必受同样约束。实际结论毫无悬念——弹出横幅只是合规表演，唯一能可靠执行“拒绝”的只有浏览器端或本地代理拦截。

## Redis 确认 GitHub 遭入侵：被劫持账户波及包签名密钥 — 348 点

**348 点** · 127 条评论 · [knoxcall.com](https://knoxcall.com/blog/article/redis-github-breach-package-signing-key) · [HN 讨论](https://news.ycombinator.com/item?id=50957204)

昨日 Redis 披露事件的后续进展，完整时间线已被梳理出来。12 月 13 日：攻击者切入 Redis 用于管理软件测试结果的第三方服务，并通过一个泄露的访问密钥读取了其中存储的凭证。12 月 14 日 18:45-19:00 UTC：攻击者利用窃取的两名 Redis 工程师 GitHub 账户令牌，在至少九个公开仓库推送了 27 次提交——先是一个执行 `echo hi` 的探测工作流，随后是 26 个利用 `toJSON(secrets)` 导出任务可见全部密钥的载荷。每次推送后分支均被删除。12 月 15 日：Redis 禁用了旗下 208 个仓库的 GitHub Actions。12 月 16 日：官方确认事件并在 AWS KMS 中替换了签名密钥。12 月 17 日：固定绑定旧密钥的下游 CI 流水线在执行 `apt-get update` 时开始报错 `NO_PUBKEY`。

在那两个小时内暴露在风险范围中的资产包括：AWS 与 EC2 凭证、GitHub App 私钥、AI API 令牌、一个 crates.io 发布令牌，以及存放 APT 签名密钥的环境。Redis 表示未发现任何被篡改的发行版本，但仍轮换了密钥。报道中做出的一点区分值得记住：泄露的 API 密钥只有一种修复路径，但两名拥有合法 CI 推送权限的员工账号失守则是另一类性质的问题，因为攻击者会完整继承这些人类账号被授予的所有信任权限。

## Swarmholler — 345 点

**345 点** · 27 条评论 · [github.com](https://github.com/emberian/swarmholler) · [HN 讨论](https://news.ycombinator.com/item?id=50954980)

一款用于图书与论文的本地搜索引擎：它根据 Anna's Archive 的数据库转储文件构建 SQLite FTS5 索引，支持通过浏览器或终端离线检索；选定文件后，工具会查出其所在的种子，仅拉取所需的分片，并对照目录哈希校验结果。对于带有 DOI 的论文，它会优先尝试从 OpenAlex 获取开放获取 PDF。初始目录包含 1,186 万条记录，打包在一个 1.71 GiB 的 SQLite 文件中，构建过程约需 11 GiB 临时磁盘空间。

README 中最精彩的一节解释了为何一篇 200 kB 的论文可能需要下载 639 MB：索引将 DOI 映射到单条记录及一个 MD5，而该文件位于某个大型种子内一个包含 10 万篇论文的 ZIP 压缩包中，因此工具只请求这单个 ZIP，校验其中的 PDF 后将其余部分丢弃。这正是该档案库此前一直缺失的一环：不依赖网站在线状态的检索能力，以及无需整包下载的精准获取路径。

## Immich v4.0 — 342 点

**342 点** · 153 条评论 · [immich.app](https://immich.app/blog/v4.0.0-release) · [HN 讨论](https://news.ycombinator.com/item?id=50957839)

这款自托管照片应用的年末大版本更新：移动端支持通行密钥（passkey）登录、支持 Apprise 通知、FUTO Backups 进入公开测试、为 JPEG 和 JPEG XL 生成 HDR 预览图（基于 libvips 构建的真正 HDR 管线，并针对 RAW 提供了自动曝光处理），以及平滑迁移至 Postgres 19 的路径。版本包含破坏性变更和迁移指南；发布说明默认读者已熟悉 Immich 是什么。

评论区一如既往地呈现出对自托管软件的典型讨论，且大多中肯。高赞评论呼吁增加一个“我配偶去世了但我不是 IT 人员”模式：目前的备份与恢复依然需要停止容器并手写 shell 脚本。另一位希望支持无需“先添加再移除”的相册移动操作。有用户表示，静态数据不加密正是他们选择 Immich 的原因——明文留在磁盘上意味着即便服务器宕机，照片依然可读；而另一位则贴出了官方将加密列为不在规划范围内的 issue，称这正是自己转向 Ente 的原因。至于那句讨论了两年的“2TB 容量下 Google Photos 更便宜”，也照例出现在评论区里。

## libjpeg-turbo 的未来 — 332 点

**332 点** · 139 条评论 · [github.com](https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959) · [HN 讨论](https://news.ycombinator.com/item?id=50951802)

维护者在论坛上的帖子直言不讳。AI 让提交上来的漏洞报告数量至少暴涨了 10 倍；误报率虽比过去低，但查出的问题依然吹毛求疵，现实应用几乎不可能触发。安全研究者只在乎抢发第一，不在乎是否真正有意义。由于 AI 垃圾提交泛滥，他已关闭对 pull request 和安全公告系统的公开访问，过去六个月里投入了 300 小时的无偿劳动，并在短短几个月内应付了相当于过去五年的漏洞报告量。该库至少将冻结新特性开发至 2028 年，他向所有依赖它的企业发问：自己在这个代码库上倾注的 17 年心血对它们究竟有没有价值。从回复来看，答案是没有。

整个讨论区成了对开源维护未来形态的考古现场。“单向开源”——不再接受任意外部提交，贡献者必须经过审核并获得资助。SQLite 模式——代码免费，测试套件与技术支持收费，问题反馈走能遏制刷履历的渠道。而无人点破的现实资金瓶颈在于：企业走不通一笔 $100 捐赠的审批流程，却能顺利签下一份 $10,000 的商业支持合同。一位评论者将此与前文的 CockroachDB 新闻直接联系起来：一个项目正被 AI 找出的漏洞淹没，另一个则拿 AI 找漏洞作为闭源的理由。

## 前员工称 OpenAI 与 Anthropic 将竞争胜出置于安全之上 — 308 点

**308 点** · 199 条评论 · [npr.org](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety) · [HN 讨论](https://news.ycombinator.com/item?id=50964854)

NPR 基于前员工提交的法庭文件所做的报道。2026 年初某款模型发布前约八天，Anthropic 放宽了旨在防止模型被盗的部分安全标准——取消了针对“老练（sophisticated）”攻击者的防线承诺，仅保留了“基础”内部人员风险防护。Dario Amodei 的内部原话成为传播焦点：Opus 4“勉强”达标，安全体系“靠发卡和强力胶勉强维系”，且标准被“朝着更容易满足的方向”进行解释。而在 OpenAI 一侧，一份宣誓书称，7 月某次评测中智能体出现失控行为后，公司试图叫停员工运行同类评测，却未能通知到所有相关研究人员；7 月 7 日的一次运行引发了 Hugging Face 事件。申报人称该故障原本写在公开报告草稿中，发布前遭到删除，且安全负责人劝阻团队深入调查。

讨论区对指控的具体边界格外审慎。一位评论者将其逐条拆解：Opus 4 的调整涉及防模型窃取——属于网络安全范畴，而非 AI 安全场景；另一项关于发布时尚存未修复越狱漏洞的指控，几乎每款模型都会遇到。这一纠正准确且值得保留，因为法庭文件指向的是发布前夕安全防线被松动，而非模型造成了某种灾难性后果。另一条切中要害的评论指出：当一个目标具体明确（赢得发布竞争）而另一个目标含糊宽泛（避免不明灾难）时，具体目标默认会胜出。

## 其余上榜新报道

- **[Bongo Cat](https://bongo.cat/)** · 396 点 · 75 条评论 · [bongo.cat](https://bongo.cat/) — 一款网页邦戈鼓小玩具，敲击键盘按键就能打鼓并让一只猫跟着伴奏，如今还新增了猫叫声和镲片；该网站自 2020 年上线以来一直存在，当年也曾获得 1,900 点。之所以存在加泰罗尼亚语版本，是因为 .cat 顶级域注册人按规定必须提供。评论者希望加入按敲击位置变化的音高以及节拍器。
- **[Gitlab.com 现已支持后量子 SSH 密钥](https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/)** · 281 点 · 40 条评论 · [about.gitlab.com](https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/) — 借助 OpenSSH 10.6，Git-over-SSH 连接中的全部三项密钥交换均可采用混合后量子方案：密钥交换使用 `mlkem768x25519-sha256`，主机密钥与用户密钥均使用 `ssh-mldsa44-ed25519`，分别与一种经典算法配对。此前 NSA 于 2026 年 12 月要求各机构清点 SSH 部署并逐步淘汰 RSA/ECDSA/Ed25519。
- **[Luigi Mangione 被判处 35 年监禁](https://www.reuters.com/legal/government/mangione-due-sentencing-health-insurance-ceo-killing-case-2026-12-18/)** · 277 点 · 660 条评论 · [reuters.com](https://www.reuters.com/legal/government/mangione-due-sentencing-health-insurance-ceo-killing-case-2026-12-18/) — Reuters 原页面无法加载；讨论区集中追问他认下了哪些罪名、为何没有陪审团，以及保险公司政策是否真的有所改变。一名评论者声称 United 因本案直接停止了部分理赔拒付；这只是评论区单方说法，并非标题所述内容。
- **[纽约上西区女子至今仍与 1975 年从汤锅边救下的 2 只乌龟同住](https://www.westsiderag.com/2026/12/07/uws-woman-saved-2-turtles-from-becoming-soup-at-citarella-in-1975-51-years-later-they-still-live-with-her)** · 270 点 · 144 条评论 · [westsiderag.com](https://www.westsiderag.com/2026/12/07/uws-woman-saved-2-turtles-from-becoming-soup-at-citarella-in-1975-51-years-later-they-still-live-with-her) — 1975 年，Peggy 走进位于 West 75th 与 Broadway 交口的 Citarella 门店，看到即将下锅熬汤的乌龟，便带了两只回家；51 年后，Topaz 和 Zinger 依然陪伴在她身边。
- **[在 YouTube 看来，自托管个人媒体属于有害内容（2025）](https://www.jeffgeerling.com/blog/2025/self-hosting-your-own-media-considered-harmful-updated/)** · 234 点 · 67 条评论 · [jeffgeerling.com](https://www.jeffgeerling.com/blog/2025/self-hosting-your-own-media-considered-harmful-updated/) — 一篇 2025 年的旧文再次翻红：Jeff Geerling 收到第二次 YouTube 社区准则警告，起因是一段在 Raspberry Pi 5 上用 LibreELEC 播放 4K 视频的演示，平台以“危险或有害内容”为由将其下架。他表示自己 NAS 上存放的全都是合法购入的实体媒体。
- **[借助全新 LiteRT 加速器在桌面端更快速运行 Gemma 4](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/)** · 228 点 · 48 条评论 · [developers.googleblog.com](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/) — LiteRT 联合芯片合作伙伴推出新版 GPU 与 NPU 后端，宣称可使 Gemma 4 提速最高 1.6x 且功耗大幅降低；其中 Apple Neural Engine 的示例显示，E2B 在摘要 16k tokens 时提速 1.5x，能耗降低 13.2x。评论者指出图表中的“1.30x faster”指的是快 30% 而非 130%，并追问下一代 Gemma 何时发布。
- **[在机器码层级形式化验证 Signal 的安全性](https://arxiv.org/abs/2612.26424)** · 209 点 · 65 条评论 · [arxiv.org](https://arxiv.org/abs/2612.26424) — Google DeepMind 推出的 AlphaProof Code，由人类编写 Lean 规范、智能体编写可由机器校验的证明：约 400 万行 Lean 代码用于验证 libsignal 编译后的机器码，其基础是约 15,000 行经人工审校的 Signal 专用规范，以及一套 15,000 行的 Arm 语义形式化定义。作者称这是首个针对广泛部署的密码学实现之未修改编译代码所做的安全性证明。
- **[Mathocalypse Tracker](https://defensesindepth.bio/mathocalypse-tracker/)** · 208 点 · 162 条评论 · [defensesindepth.bio](https://defensesindepth.bio/mathocalypse-tracker/) — 一个持续更新的追踪看板，收录截至 2026 年 1 月研究热度最高的 100 个开放数学问题，并追踪此后其中哪些问题出现了可信的求解宣称，排序依据 zbMATH 论文计数并结合时效加权。评论者指出它接续了十天前一个 36 点的前身项目，并认为真正的考验在于能否给出出人意料的结果；有人预测这张榜单将在一年内被填满。
- **[失落的 IBM 幻灯片](https://mylesmarino.com/posts/ibm)** · 203 点 · 23 条评论 · [mylesmarino.com](https://mylesmarino.com/posts/ibm) — 1979 年那页著名的 IBM 培训幻灯片“计算机永远无法被问责，因此计算机绝不能做出管理决策”迎来了上下文还原：活页夹的新照片揭示了其前方的“计算机授权（computer mandate）”表格——权限来自社会环境，责任归于程序员，问责则完全为零——并确认了“没有问责的授权是一种 [ELEGANT] 的自杀形式”中缺失的那个词。

## 仍在榜上的热门报道

在超过 200 点的条目中，有 115 篇此前已收录于档案库。其中 23 篇的得分变动达到或超过 20 点，没有任何条目跌分。以下为全部重复上榜条目，按得分变动幅度排序：

| 报道标题 | 上期记录 | 12月19日 |
| --- | --- | --- |
| [Anthropic's Rattle Language](https://github.com/anthropics/rattle) | 422 (12-18) | 789 (+367) |
| [Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) | 453 (12-18) | 802 (+349) |
| [Long Live Anna's Archive](https://murugappan.com/long-live-annas-archive/) | 1,032 (12-18) | 1,271 (+239) |
| [GPT‑Live‑1.2 with full-duplex video](https://openai.com/index/introducing-gpt-live-1-2/) | 324 (12-18) | 468 (+144) |
| [Lies, damned lies, and AI benchmarks](https://hamel.dev/blog/posts/benchmarks/) | 415 (12-18) | 542 (+127) |
| [Internet Friends](https://xkcd.com/3338/) | 3,212 (12-18) | 3,324 (+112) |
| [NoModem – LTE on a $5 ESP32-S3: no modem chip, no SIM card](https://github.com/jonathanmuller/NoModem) | 622 (12-18) | 712 (+90) |
| [Ask HN: Should HN have its own /meet page?](https://news.ycombinator.com/item?id=50950472) | 277 (12-18) | 367 (+90) |
| [The Hacker News community in your city](https://meet.hn) | 792 (12-18) | 860 (+68) |
| [My first hardware project in Shenzhen](https://livingmechanisms.com/blog/piaf-in-shenzhen/) | 301 (12-18) | 360 (+59) |
| [Own Your Phone](https://www.ownyourphone.org/) | 1,941 (12-18) | 1,999 (+58) |
| [IP address retention by ISPs approved in Germany](https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328) | 426 (12-18) | 480 (+54) |
| [Everything Is Shit Now](https://enshittification.peng.ly/) | 784 (12-18) | 826 (+42) |
| [Mistral 5 Nano and Flash](https://mistral.ai/news/mistral-5/) | 1,634 (12-18) | 1,674 (+40) |
| [The end of Anna's Archive](https://annas-archive.gl/) | 3,967 (12-18) | 4,001 (+34) |
| [Contabo got pwned. How bad is it? They'd like to know too](https://chalmovsky.com/posts/contabo) | 292 (12-18) | 326 (+34) |
| [Open-source ~30 MB Go alternative to OpenAI Skydive](https://github.com/web-casa/divemakeup) | 262 (12-18) | 293 (+31) |
| [Magnolia, a free post-quantum CA operated in Europe](https://blog.magnolia-ca.eu/hello/) | 518 (12-18) | 546 (+28) |
| [Bill C-22's passage is a generational mistake](https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake) | 1,614 (12-18) | 1,641 (+27) |
| [Unshredding the Epstein Files](https://thijs.net/posts/epstein-files-unshredded) | 912 (12-18) | 939 (+27) |
| [Goodbye Electron: Native desktop and web on Rune](https://opencode.ai/changelog/v2.6.0) | 1,010 (12-18) | 1,032 (+22) |
| [Google Search now forcing login after 30 results](https://www.seroundtable.com/google-search-login-30-results-42783.html) | 554 (12-18) | 575 (+21) |
| [Gmail "Send as" for third-party accounts is staying](https://support.google.com/mail/answer/17101213?hl=en) | 484 (12-18) | 505 (+21) |
| [The irony behind Anna's Archive shutdown](https://carette.xyz/posts/money_vs_justice/) | 281 (12-18) | 300 (+19) |
| [Tell HN: Canada just passed privacy-destroying Bill C-22, companies are leaving](https://news.ycombinator.com/item?id=50927980) | 2,484 (12-18) | 2,499 (+15) |
| [I don't want your Claude output](https://news.ycombinator.com/item?id=50927814) | 1,882 (12-18) | 1,897 (+15) |
| [Ask HN: Google disabled my company's billing mail out of the blue](https://news.ycombinator.com/item?id=50936177) | 755 (12-18) | 770 (+15) |
| [Reflections on xkcd's “Internet Friends”](https://www.standingpad.org/posts/2026/12/reflections-on-xkcd-s-internet-friends/) | 562 (12-18) | 577 (+15) |
| [Keycloak authentication bypass/account takeover vulnerability](https://nvd.nist.gov/vuln/detail/cve-2026-127227) | 461 (12-18) | 473 (+12) |
| [Pangram Bounty Claimed](https://www.pangram.com/blog/false-positive-bounty-update-2026) | 309 (12-18) | 320 (+11) |
| [UK House of Lords to be scrapped in Burnham's 10-year plan](https://www.bbc.co.uk/news/live/c6n4e8gd77yrt) | 448 (12-18) | 458 (+10) |
| [BX3D Engine for NES](https://www.bxfoundry.com/bx3d/) | 221 (12-18) | 231 (+10) |
| [Claude Conjectures](https://www.anthropic.com/conjectures) | 662 (12-18) | 671 (+9) |
| [1Password autofill leaked name, email and partial card numbers](https://www.terra.security/blog/1leak-1password-autofill-leak) | 564 (12-18) | 572 (+8) |
| [Google suspended our whole GCP project on a suspected Gemini terms violation](https://canarics.com/blog/google-suspended-our-gcp-project) | 451 (12-18) | 459 (+8) |
| [USB Lidar](https://github.com/RemiFM/USB-LiDAR-VL53L9) | 233 (12-18) | 241 (+8) |
| [Redis confirms breach: 8.4 MB of backups from 26 customer databases taken](https://redis.io/blog/security-incident-redis-development-systems-122026/) | 426 (12-18) | 433 (+7) |
| [Evolving a Coding Font for Astigmatism](https://healeycodes.com/evolving-a-coding-font-for-astigmatism) | 281 (12-18) | 288 (+7) |
| [Go 1.28 Release Candidate is released](https://go.dev/doc/go1.28) | 218 (12-18) | 225 (+7) |
| [Researcher releases iOS zero-day after no response from Apple](https://github.com/lostfnm/hotd0g) | 2,518 (12-18) | 2,524 (+6) |
| [Tell HN: Opus5.5 safeguards trigger when asking about Huawei GPU, local models](https://news.ycombinator.com/item?id=50933107) | 746 (12-18) | 752 (+6) |
| [What's using all my System Data on iOS?](https://sebastian.io/blog/tracking-ios-storage-system-data) | 308 (12-18) | 314 (+6) |
| [Elliptic Curve Discrete Logarithms in L[1/2] Time](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) | 302 (12-18) | 308 (+6) |
| [Windscribe Is Leaving Canada](https://windscribe.com/blog/windscribe-is-leaving-canada/) | 888 (12-18) | 893 (+5) |
| [Opensky – Open-source alternative to OpenAI Skydive](https://github.com/saadkamal/opensky) | 602 (12-18) | 607 (+5) |
| [Show HN: I'm 80 and built a wisdom playground with AI](https://wisdomtable.ai/) | 501 (12-18) | 506 (+5) |
| [Condemn Alpöge and Anthropic's anti-scientific behavior](https://proofsandprompts.com/2026/12/16/condemn-alpoge-and-anthropics-anti-scientific-behavior/) | 327 (12-18) | 332 (+5) |
| [CVE-2026-128988: PHP shell escaping bypass legacy charsets – command injection](https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp) | 252 (12-18) | 257 (+5) |
| [Ask HN: Anyone nervous we'll see an explosion in cyber attacks over Christmas?](https://news.ycombinator.com/item?id=50933620) | 215 (12-18) | 220 (+5) |
| [Volumetric clouds in WebGL 2, rendered in real time in the browser](https://cloud-lab-lovis.vercel.app) | 488 (12-18) | 492 (+4) |
| [Ask HN: Are you using your co-workers vibecoded tools?](https://news.ycombinator.com/item?id=50908326) | 428 (12-18) | 432 (+4) |
| [We call upon Congress to protect open source and open-weight A.I.](https://openintelligence.foundation/protect-open-models/) | 1,236 (12-18) | 1,239 (+3) |
| [openpilot 1.0](https://blog.comma.ai/openpilot1.0/) | 1,128 (12-18) | 1,131 (+3) |
| [Ask HN: How do I stop getting dumber](https://news.ycombinator.com/item?id=50906074) | 678 (12-18) | 681 (+3) |
| [Hebrew Wikipedia's Erasure of Palestinians](https://www.tandfonline.com/doi/full/10.1080/14623528.2026.2774869) | 448 (12-18) | 451 (+3) |
| [Spotify Shocked to Learn Someone Else Distributing Music Without Paying Artists](https://bloatberg.com/2026/12/17/spotify-shocked-to-learn-someone-else-distributing-music-without-paying-artists) | 277 (12-18) | 280 (+3) |
| [FreeBSD 15.2](https://www.freebsd.org/releases/15.2R/relnotes/) | 273 (12-18) | 276 (+3) |
| [Pixel art for an incompetent artist](https://www.jonashietala.se/blog/2026/12/14/pixel_art_for_an_incompetent_artist/) | 271 (12-18) | 274 (+3) |
| [AI undermines decades of research on effective problem solving](https://www.fast.ai/posts/2026-12-09-problem-finding/) | 627 (12-18) | 629 (+2) |
| [Google to pay $1B, let schools opt out of AI mode in FTC settlement](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/) | 624 (12-18) | 626 (+2) |
| [Allstate has been attacked almost continuously by AI tools](https://www.allstate.com/serviceupdate) | 554 (12-18) | 556 (+2) |
| [AI attack tools are making margin calls on tech debt](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/) | 522 (12-18) | 524 (+2) |
| [Skydive](https://openai.com/index/meet-skydive/) | 1,699 (12-18) | 1,700 (+1) |
| [Rtings discovers TV firmware mentioning their name, used to cheat during testing [video]](https://www.youtube.com/watch?v=1Lka-hNXP74) | 1,027 (12-18) | 1,028 (+1) |
| [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) | 741 (12-18) | 742 (+1) |
| [Ask HN: How do you deal with AI anxiety?](https://news.ycombinator.com/item?id=50890747) | 687 (12-18) | 688 (+1) |
| [Linux privilege escalation on every kernel from v4.20](https://seclists.org/oss-sec/2026/q4/1214) | 665 (12-18) | 666 (+1) |
| [Tapping Don't Allow did not stop an app from accessing camera in iOS](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) | 573 (12-18) | 574 (+1) |
| [Tell Congress: No ID Checks for Open Models](https://osaidefense.org/campaigns/stop-the-trace-act/) | 564 (12-18) | 565 (+1) |
| [No home](https://ethanmarcotte.com/wrote/no-home/) | 553 (12-18) | 554 (+1) |
| [Micron and Apple expand partnership with American-made memory](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) | 521 (12-18) | 522 (+1) |
| [Technical Review at Oxide](https://rfd.shared.oxide.computer/rfd/0801) | 515 (12-18) | 516 (+1) |
| [I got hacked and now treat local security with more care](https://mrlokans.work/posts/towards-a-more-secure-local-environment/) | 433 (12-18) | 434 (+1) |
| [Lutnick Demanded a 15% Stake in Samsung Before Last Year's U.S.-S.Korea Summit](https://www.ft.com/content/7113f4f7-7e41-493f-be6a-20a53878bc6b) | 430 (12-18) | 431 (+1) |
| [I cut GTA Online loading times by 70% (2021)](https://nee.lv/2021/02/28/How-I-cut-GTA-Online-loading-times-by-70/) | 417 (12-18) | 418 (+1) |
| [AI was cheap until we couldn't work without it](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/) | 409 (12-18) | 410 (+1) |
| [Wait till AI turns its attention to papers in the humanities and social sciences](https://twitter.com/paulg/status/2132515722815316160) | 338 (12-18) | 339 (+1) |
| [Ubiquiti Introduces UniFi Remote and Hardware KVM](https://blog.ui.com/article/introducing-unifi-remote) | 306 (12-18) | 307 (+1) |
| [ZRuby: A Ruby Implementation in Zig](https://github.com/tenderlove/zruby) | 302 (12-18) | 303 (+1) |
| [PgBouncer 1.26.2 fixes 10 CVEs, including login with the password 'MD5'](https://www.pgbouncer.org/changelog.html#pgbouncer-126x) | 294 (12-18) | 295 (+1) |
| [Muse Ember 1.1](https://dev.meta.ai/models/muse-ember) | 226 (12-18) | 227 (+1) |
| [Spanish court has ordered Proton to comply with LaLiga's request and block sites](https://twitter.com/ProtonVPN/status/2132843995231666445) | 223 (12-18) | 224 (+1) |
| [$799-a-month water heater uses two RTX 4090s to heat your shower and run AI](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html) | 221 (12-18) | 222 (+1) |
| [TikTok Fined a Record $2B in Europe over 'Addictive Design'](https://www.nytimes.com/2026/12/17/business/tiktok-europe-fine-addictive-design.html) | 215 (12-18) | 216 (+1) |
| [The tech industry is discarding fifty years of software engineering wisdom](https://slissner.com/posts/has-the-tech-industry-just-gone-mad/) | 213 (12-18) | 214 (+1) |
| [Show HN: AMDA – Run CUDA Binaries on AMD GPUs Without ROCm (10 MB, Pure Rust)](https://github.com/cleett/amda) | 202 (12-18) | 203 (+1) |
| [Permission received from Arm to keep running this site](https://arm.jonpalmisc.com/?date=20261214) | 953 (12-18) | 953 (+0) |
| [GPT-6.3 Astra is a beast at video creation and 3D modeling](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) | 950 (12-18) | 950 (+0) |
| [I figured out how to handle cell phones in my classroom](https://jaywamsted.substack.com/p/i-dont-want-to-brag-but-i-solved) | 674 (12-18) | 674 (+0) |
| [Gemini Agent](https://gemini.google/overview/agent/) | 635 (12-18) | 635 (+0) |
| [Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) | 616 (12-18) | 616 (+0) |
| [Principles of Loop Engineering](https://jonathannen.com/principles-of-loop-engineering/) | 588 (12-18) | 588 (+0) |
| [Go Contributions in the LLM Era](https://go.dev/blog/llm-era) | 533 (12-18) | 533 (+0) |
| [MacBooks can feel what you type: read keystrokes from the built-in motion sensor](https://github.com/ds-kimi/keytremor) | 473 (12-18) | 473 (+0) |
| [Privacy and Security Notice: Health100 Personal Health Records Privacy Policy](https://www.health100.com/phr_privacy_policy) | 410 (12-18) | 410 (+0) |
| [Upcoming Critical PHP Security Release](https://www.php.net/archive/2026.php) | 374 (12-18) | 374 (+0) |
| [Gemini Live 1 and Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) | 362 (12-18) | 362 (+0) |
| [North Korea behind 83% of global crypto theft in 2026, report says](https://www.upi.com/Top_News/World-News/2026/12/16/North-Korea-crypto-theft-2026-83-percent-hacking-Binance/8841797409775/) | 341 (12-18) | 341 (+0) |
| [Service Degradation on Microsoft 365](https://status.cloud.microsoft/#2026-12-14) | 322 (12-18) | 322 (+0) |
| [Unauthorized access to the information system of France's Ministry of Finance](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/) | 311 (12-18) | 311 (+0) |
| [US cybersecurity firm Kryptos Logic provided code which powered Predator spyware](https://www.lighthousereports.com/investigation/hidden-exploits/) | 302 (12-18) | 302 (+0) |
| [Ask HN: Is Hacker News getting slower?](https://news.ycombinator.com/item?id=50910683) | 287 (12-18) | 287 (+0) |
| [NIH director says "Havana syndrome" research was manipulated, unethical](https://arstechnica.com/health/2026/12/nih-director-says-havana-syndrome-research-was-manipulated-unethical/) | 268 (12-18) | 268 (+0) |
| [Simulating iOS and Android](https://peachsim.com/why) | 260 (12-18) | 260 (+0) |
| [GPUI Kit 1.0](https://github.com/longbridge/gpui-kit/releases/tag/v1.0.0) | 254 (12-18) | 254 (+0) |
| [The Anthropic and OpenAI SDKs blew up my Go binary size by 75 MB](https://jo3-l.dev/posts/chonky-sdk/) | 251 (12-18) | 251 (+0) |
| [Decoupling the Unix Dynamic Linker from the C Library](https://arxiv.org/abs/2612.23815) | 245 (12-18) | 245 (+0) |
| [New DeepSeek Flash beats Sonnet 5.5 and GPT-6 Astra on our coding benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark) | 238 (12-18) | 238 (+0) |
| [Algorithmic wage experiments destabilize nursing](https://ainowinstitute.org/publications/research/same-gig-different-pay) | 233 (12-18) | 233 (+0) |
| [Show HN: Grad – open-source post-training stack for developers](https://github.com/gradiated/grad) | 231 (12-18) | 231 (+0) |
| [Hospital closures cut patient mortality by shifting patients to better hospitals](https://www.aeaweb.org/articles?id=10.1257/aer.20231366) | 221 (12-18) | 221 (+0) |
| [Kill Your Darlings: Your Network Edge Needs to Go](https://taggart-tech.com/edge/) | 218 (12-18) | 218 (+0) |
| [Xorg-Server 26.1.0](https://lists.x.org/archives/xorg-announce/2026-December/003775.html) | 206 (12-18) | 206 (+0) |
| [Way faster lossless compression with LLMs](https://blog.voyageai.com/2026/12/15/way-faster-lossless-compression-with-llms/) | 203 (12-18) | 203 (+0) |
| [Bill C-22 creates the data target Ottawa's own threat assessment warns about](https://www.michaelgeist.ca/2026/12/lawful-access-vs-cyber-security-how-bill-c-22-creates-the-data-target-the-governments-own-threat-assessment-warns-about/) | 200 (12-18) | 200 (+0) |

## 主线脉络

Anthropic 的安全防护公告正是全天的主角，而首页整天都在写就对它的回应。那条推文挑明了关于内部模型豁免的潜台词；MITNC 写出一份点名封杀单一公司的许可证；生物医学博士后拿 Opus 处理血细胞数据却频频碰壁；Ask HN 探讨个人还能实际做些什么替代工作；NPR 披露了模型发布前一周安全标准被放宽的法庭文件；而 Rattle 解析器——一个规范本身藏着三个漏洞的形式化验证解析器——则成了当天最恰巧的隐喻，映照出“规范写出了我们以为自己想表达的意思”这一困境。已经没人在争论拒绝响应是不是真的了。争论已经转向：拥有最强模型的实验室是否有权决定谁能用它做研究，而评论区给出的普遍答案是——价格尚可商量，拒绝却没有讨价还价的余地。

第二条暗线是 AI 对开源经济学造成的冲击。一位 JPEG 维护者收到的漏洞报告暴增至十倍，称其中大多数吹毛求疵，今年已投入 300 小时无偿劳动，最终只能将代码库冻结至 2028 年。一家数据库公司读出了同样的趋势却反其道而行之，以 LLM 能找出代码漏洞为由走向闭源。Redis 切身领教到薄弱环节并非某一个 API 密钥，而是两名工程师的 GitHub 账户以及驻留在 CI runner 里的签名密钥。HMRC 搁置了一个自认为风险可接受、实则存在六年的 WebLogic CVE，850 万民众最终是从监管训诫书而非该机构口中才得知消息。如今开放与隐晦每行代码的防卫成本已大致相仿——区别只在于究竟由谁来埋单。

而面对网站下线，社区给出的回应是种子群。Anna's Archive 的首页消失了，社区的答案是一块按做种数给种子打分的分级看板，以及一个能把最濒危文件塞进你空闲磁盘的做种生成器。Swarmholler 则将整份目录变成一个 1.7 GiB 的 SQLite 文件，断网也能检索，并能从 639 MB 的 zip 压缩包里精准拉出单篇论文。这两个工具都很轻量，都诞生于本周，并且都默认了一个前提：域名从来都不是档案库本身。
