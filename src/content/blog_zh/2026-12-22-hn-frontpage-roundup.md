---
title: "Hacker News 首页精选 — 2026年12月22日"
pubDate: 2026-12-22
description: "Anthropic 的安全护栏陆续拒绝了分词器、XSS 审计、家谱与算术几何请求，而 Mistral、Kimi 与开源权重阵营则借势亮牌。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

太平洋标准时间 13:00 时，500 个排名条目中有 171 篇突破 200 点，高于昨日的 162 篇。35 篇为存档新增报道——其中 34 篇位于今日排名列表内，另有 1 篇在列表之外——其余 137 篇为留榜报道，其中 22 篇得分变动达到或超过 20 点。围绕 Anthropic 的风波进入第五天，拒答范围已从预训练扩散至分词器、XSS 审计、家谱研究与算术几何。竞争对手们用一整天高调宣示自身的开放立场，而首页最显眼的位置，则是一则请求开辟一个不带这些内容的首页的帖子。

## “我不能给你那个分词器” — 2,801 点

**2,801 点** · 764 条评论 · [claude.ai](https://claude.ai/share/0d902ed2-54a7-4197-9558-4317fb8ca8b1) · [HN 讨论](https://news.ycombinator.com/item?id=50999227)

链接指向一个 claude.ai 分享页面，但访问时只返回通用模板而非对话正文，因此信息来源是标题与讨论串：一名用户要求编写分词器，遭到 Opus 5.6 拒绝。据一位评论者称，该帖最初的 HN 标题是“Opus 5.6 写不出分词器”，后来被编辑精简为拒答原话本身。Anthropic 曾在 12 月 18 日声明：“带回退机制的拦截。从下一代 Opus 模型开始，我们将拦截所有模型规模下的 LLM 预训练数据、分词器、模型架构、优化器及 scaling 相关工作”——讨论串中贴出的该公告链接正是直接印证。

评论区补充的细节让情况显得更糟。一位研究分词的学者指出，该领域大多数工作多年来并未超越 BPE，而 Claude 自己的分词器是闭源、非 BPE 且非标准的（Sander Land 对其做过逆向工程），因此这道护栏实际上是在保护整条流水线中唯一无人可见的那一环。另一名评论者则被告知，仅仅请求导出刚刚进行的会话记录“也可能触发这一拦截”。第三名评论者反馈：“Opus 5.6 拒绝和我讨论我自己的论文，并把我降级到了 Opus 5.5。”与此同时，另有数名用户贴出分享链接，显示完全相同的请求在他们的会话里顺利通过。

“我这儿能用”恰恰就是症结所在。依赖会话上下文触发的拒答相当于一个无从申诉的分类器，使用者根本无法分辨失去的究竟是模型能力还是工具本身。如评论者所言，被拦截的那点东西——一个 BPE 训练器——不过几百行代码，就公开放在 Karpathy 的 `minbpe` 仓库里。这项政策并没有保护住什么算力乘数，只是让供应商变得不可预测。

## 没有“Defense Access”，Claude 拒绝完成对我自己网站的 XSS 审计 — 1,626 点

**1,626 点** · 489 条评论 · [comentr.com](https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27) · [HN 讨论](https://news.ycombinator.com/item?id=51002442)

这篇是用户 Ian 在 comentr 上发布的一组截图帖，标题本身就是核心记录：没有“Defense Access”，Claude 不愿完成他对自己网站的 XSS 审计。由于截图无法以文本形式解析，我们能够核实的仅限于该叙事框架以及讨论串中对同一堵拦截墙的描述。

真正显露出规律的是讨论串。一名同时参与 Anthropic CVP 项目与 OpenAI Daybreak 的评论者让 Opus 5.5 处理一个 Xbox 360 内核重编译项目，结果子代理被护栏拦死；而 Daybreak 不仅发现了一个新漏洞，还写出了完整的漏洞利用代码。另一名给定制硬件写设备驱动的开发者无法完成验证工作。一个并不涉及安全敏感逻辑、只是触及认证流程的 OpenWrt 802.11r 漫游补丁遭到拒答。甚至为一处自查发现的 SQL 注入编写单行修复补丁也被拒绝，且整个会话随即损坏。评论者们反复得出同一个诊断：Anthropic 已将所有网络安全相关工作设为默认拒绝，再试图按个案逐一放行防御方，但所用的分类器根本分不清“审计我自己的网站”和“挖掘漏洞利用”。

这一立场在逻辑上并非不能自洽——攻与防确实源于同一套知识——但落地实现出了问题。一个能把代码写出来、随后却拒绝打补丁的模型，本质上是在净输出漏洞，算不上安全上的胜利。

## 我决定取消 Anthropic Max 订阅 — 1,236 点

**1,236 点** · 343 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=51002983) · [HN 讨论](https://news.ycombinator.com/item?id=51002983)

正文只有一句话：“鉴于 Anthropic 近期对数学、科研、生物学与安全领域施加的限制，我决定不再为其营收做贡献。”讨论串里的 343 条评论大多出自做出同样决定的人：有人一次取消五个 Ultra 账号；Opus 5.6 在任谁都不会归为密码分析的模型论题目上被降级成 5.5；安全审查被形容为“遭了脑叶白质切除”；用户纷纷转向 Antigravity、Codex、Gemini、GLM 5.3 以及开源权重模型。

反驳的声音谈的不是惋惜，而是筹码：消费级订阅本就是引流亏损业务，企业级合同才是营收支柱，个人退订在财务报表上毫无波澜。但如果真是如此，这反而成了推动改变采购策略的理由，而不是留下的理由——这也正是紧随其后的两个帖子存在的原因。

## Ask HN：能否增加一个不包含 AI 内容的首页？ — 1,213 点

**1,213 点** · 531 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=51004044) · [HN 讨论](https://news.ycombinator.com/item?id=51004044)

今日页面上评论数最多的新帖提问：“能否增加一个不包含 AI 内容的首页？”高赞回复指向 `/pool`，即按趣味性人工捞回旧帖的二次机会池——这是 HN 上最接近精选、去时效性的信息流。另有评论指出，这至少已是第三波审美疲劳浪潮（此前还有 NFT、加密货币和社交媒体），首页本质上反映的是当下社区情绪；一旦引入过滤，就必须界定何谓炒作，并把读者分进各自的信息茧房。讽刺的是：一篇呼吁减少 AI 内容的帖子收获了 1,200 点和 530 条评论，而讨论内容几乎全在谈 AI。

## DeepSeek 的定价或许正促使 Anthropic 游说政府监管 — 1,170 点

**1,170 点** · 609 条评论 · [mutable.cc](https://mutable.cc/blog/deepseek-is-crushing-anthropic/) · [HN 讨论](https://news.ycombinator.com/item?id=51000839)

一篇成本追踪分析提出论点：在常规编程任务中，DeepSeek `v4.1 Flash 1214` 的能力大致与 Sonnet 5.5 相当，而在 ModelRun 上每次请求成本为 $0.000586，对比 Sonnet 5.5 的 $0.0331，便宜了 56x。作者列出的一张供应商对比表将这一价差定格在 34x 到 56x 之间。OpenRouter 榜单前五名中 DeepSeek 占据三席。文章点题道：“无论你认为前沿模型效率高出多少，它绝不可能高出 50x”，因此 Anthropic 的真实应对手段是游说监管以控制“前沿”市场。

这些数字应当视作作者自己的估算，而非严格基准测试——单次请求成本取决于每个任务的 token 消耗量，“能力大致相当于 Sonnet 5.5”也是一种泛化概括。讨论串的反驳颇为有力：真实开发工作并非标准可验证题目，在边际成本中，信任度与人工审查开销才是主导因素；另一位评论者则认为真正动机是与 OpenAI 共同锁定市场，而非价格恐慌。不过，没有人对这一数量级上的价差提出异议。

## Ask HN：离开 Claude Code 后你们迁去了哪里 — 1,145 点

**1,145 点** · 472 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=51002896) · [HN 讨论](https://news.ycombinator.com/item?id=51002896)

一名订阅了一年的 Max 用户不再信任该模型能写出安全代码，发帖询问该迁往何处以及该为哪套工具外壳付费。大家给出的答案不是某一款产品，而是一套组合方案：重活交给 Kimi K3，日常主力用 GLM-5.3-Flash 和 DeepSeek-V4.x-Flash，本地运行 Qwen4-35B-A3B（一款 $5 级别硬件可跑的 MoE 模型），全部通过 OpenRouter 接入；自研“约 50 行 bash”的外壳脚本；Google Neon + Antigravity；支持自选模型的 Snowflake Cortex CLI；以及搭配 Pi 的 Codex CLI。反复出现的设计共识是：执行外壳（harness）应当与底层模型解耦。这正是针对“供应商可能在会话中途修改策略”这一风险的架构解法。

## Mistral Discovery：把前沿 AI 交到科学家手中 — 1,000 点

**1,000 点** · 206 条评论 · [mistral.ai](https://mistral.ai/news/mistral-discovery/) · [HN 讨论](https://news.ycombinator.com/item?id=51008586)

Mistral 宣布组建一支约十余名科学家组成的研究团队，秉持“贝尔实验室精神”攻关科学发现，公告文案及讨论串中点名的合作伙伴包括 CNRS、INRIA、多所高校、CERN、ASML 和 Samsung。其使命有二：与外部科学家协作开展基础研究（涵盖从量子物质到材料的模拟方法，以及科学推理），并借助最棘手的科学难题反哺下一代开放模型与工具的研发。其宣传口号直白鲜明：“明日的科学不能在闭门造车中诞生”，拒绝做藏身于超大规模云厂商背后的专有神谕。

公告中没有附带论文、基准测试或实际成果，十几个人的规模也更像是实验室成立通告而非完整科研计划；对一家靠 API 收费的公司而言，“开放”同样是相对的。评论者指出该项目在架构上与 OpenAI 的 Voyager 颇为相似，区别只在于信任度；而其身位卡位——既非美国前沿实验室，也非中国实验室——所起的营销作用丝毫不亚于科学本身。在经历了一周的 Anthropic 拒答风波之后，发布时机本身就是产品。

## 上传你的智能体日志以加速开源 LLM 研究 — 925 点

**925 点** · 266 条评论 · [commontraces.org](https://commontraces.org/) · [HN 讨论](https://news.ycombinator.com/item?id=50996047)

commontraces 是一个采用 CC0 协议的真实编程智能体轨迹众包数据集：安装 CLI 工具、筛选会话、审阅并发布；密钥和个人信息均在用户本地机器上脱敏；无需邮箱，支持匿名发布；工具本身亦为开源。其核心论点在于：闭源实验室通过自家产品掌握海量真实交互会话并加以挖掘，而开源权重实验室手里几乎一无所有。

讨论串算了一笔实诚账。一位评论者指出，如今闭源模型大多只返回推理摘要，而非原始 token 轨迹，因此蒸馏价值较为有限。另一人表示，绝大多数用户数据毫无价值（“不过是我在问蠢问题”），真正有用的部分往往又涉及敏感信息。第三位从事推理优化的评论者则反驳称，即便只有摘要轨迹，也足以让研究者复现相同的爬坡优化步骤。还有人呼吁保留加密的思考轨迹，因为单凭长度本身就是一个 RL 信号。隐私工程是整个项目的核心赌注：脱敏在本地完成，发布全凭自愿，但一套“CC0 轨迹”语料库能否维系，全看大家信不信得过这套脱敏工具。

## 别取消订阅，去开源你的交互轨迹 — 812 点

**812 点** · 6 条评论 · [jonat.li](https://www.jonat.li/writing/share-your-traces) · [HN 讨论](https://news.ycombinator.com/item?id=50997088)

这是发起上述倡议的原文：留着订阅，开源你的交互轨迹，因为弥合数据鸿沟比退订更能削弱闭源实验室的领先优势。作者明确表示，Anthropic 并无义务允许所有用途——真正令人担忧的是“将决定前沿智能可用于何处的权力集中在少数人手中”。该文帖子本身仅有 6 条评论（上方项目帖有 266 条）：一条追问代码 diff 放在哪里，另一条则称此举是“削足适履”——在最大体量的公司囤积数据时，何必白白捐出专有信息。两个帖子同时登上首页，等于从正反两面呈现了同一个论点。

## Kimi K3.2 Flash — 876 点

**876 点** · 172 条评论 · [kimi.ai](https://kimi.ai/blog/kimi-k3-2-flash) · [HN 讨论](https://news.ycombinator.com/item?id=51000756)

Kimi 推出首款 Flash 模型：支持 1M 上下文与原生图像、视频输入，定位日常高频任务。博客在第三段坦承 K3.1 Pro 更强且与前沿模型仍有差距——这一诚实表态让评论者颇感耳目一新。API 定价为输入 $0.30/M、输出 $1.20/M，缓存输入 $0.006/M；模型权重承诺“在未来几周内”发布；模型针对 Huawei Ascend 950DT 与 T-Head Zhenwu M890 进行了调优。基准测试对比对象包括 DeepSeek-V4.1-Flash-1214、MiniMax M4、GPT 6.2 Sol 与 Claude Opus 5.5。

一名评论者在 23.6K-token 输入下实测端到端输出速度为 157 tok/s。讨论串随即将问题摆上台面：价格是 DeepSeek 的两倍，实测表现却持平甚至略逊，凭什么选它——除非你看重的是即将开源的权重以及非 NVIDIA 芯片路线。在权重真正落地之前，目前还只是厂商自报数据。

## Anthropic 与 Opus 5.6 安全护栏拦截用户查询自己的家谱 — 830 点

**830 点** · 127 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=51000903) · [HN 讨论](https://news.ycombinator.com/item?id=51000903)

有用户原封不动把一份家谱 gist 喂给模型，得到的回复却是“Opus 5.6's safeguards stopped the response above”。讨论串里挤满了过去一周频频撞墙的家谱研究者：五小时内被拦截五次、5.6 上线前在 5.5 上就已被拦、查询 DNA 匹配关系触发了生物安全护栏、人口普查记录转录和族谱断点排查遭拒。用户们只得退回 5.5 或改用更便宜的模型。

家谱研究是最典型的无害“泛生物相邻”任务：陈年档案、重名碰撞、DNA 亲缘比对。人口普查申报表里绝无生物武器可言。倘若分类器连这也分不清，那项政策倒也确实言行一致——宁严勿纵——只是代价全部转嫁给了正常研究。

## Claude 5.6 Sonnet 与 Opus：前提是 Anthropic 肯让它们为你干活 — 697 点

**697 点** · 111 条评论 · [simonwillison.net](https://simonwillison.net/2026/Dec/21/claude-5-6/) · [HN 讨论](https://news.ycombinator.com/item?id=50999634)

Willison 评测了昨日发布的 Sonnet 5.6 与 Opus 5.6：价格不变，假日期间为订阅用户提供 2x 用量额度并附带一次免费重置，能力确有实质性跃升——但风头彻底被 12 月 18 日的安全护栏掩盖。他引用联合创始人 Sam McCandlish 关于“算力乘数”及不愿“助推智能爆炸”的表述，随后道出了整个讨论串的心声：实在很难不把这解读为过河拆桥，即严防对手借此实现递归自我改进。他还提到目前已在 11,000 个仓库中流传的 MITNC-1.0（“MIT + NO CLAUDE”）许可证。厂商基准测试显示，Opus 5.6 在 FrontierCode 2.0 上得分 57.6%，高于 5.5 的 47.3%——其中一行脚注注明，该成绩来自关闭网络与生物安全护栏的内部测试。

他按照惯例通过让模型把 SFO 变成一台踏步机甲来做测试。评论者认为 5.6 的 3D 与视频生成效果超越 Astra 6.3，并称赞了鹈鹕视频；但随即补充说，模型如今给人一种“被阉割且不可信任”的感觉。这两点评价都属实。

## Opus 5.6 拦截数论与代数几何领域的任何研究 — 697 点

**697 点** · 141 条评论 · [twitter.com](https://twitter.com/littmath/status/2135122318204526837) · [HN 讨论](https://news.ycombinator.com/item?id=50999499)

Daniel Litt 在推文中写道：“刚向 Opus 5.6 提了一个算术几何问题，立刻就被降级到了 5.5。简直荒谬至极。”讨论串指出这并非 5.6 独有的问题——一名评论者用一条具体的数论提示词就在 5.5 上复现了触发标记——而且数论本身不存在清晰的边界：封堵丢番图方程，就等于封锁了很大一片纯数学领域。另一名评论者把这类模型比作“智子”（《三体》中锁死基础物理学的粒子）。真正要紧的具体细节在于：这次降级是在会话中途未经用户同意悄然发生的。

## 运行在 Apple Silicon M1-M6 上的 Linux — 630 点

**630 点** · 523 条评论 · [aurorasilicon.org](https://aurorasilicon.org/) · [HN 讨论](https://news.ycombinator.com/item?id=51006486)

Aurora Silicon 发布了 Aurora Beta：支持从 M1 到 M6 以及 MacBook Neo（A18 Pro）的 Apple Silicon Linux 系统，提供多个发行版的安装器，并完成了显示、扬声器与 Wi-Fi 的内核及驱动适配；Windows 驱动也在推进中。其旗舰发行版基于 Omarchy。Neo 的设备支持页面宣称有 31 项功能正常可用、3 项部分可用。

讨论串中有用户在 M1 Air、M4 Air 和 M5 Max 上连续数月运行 alpha 版本：速度快、续航不错、深度睡眠正常。反对声音集中在两点：其一是对 Omarchy 底座的抵触（“只要沾上 omarchy 我一概不碰”），其二是有评论者认为 Asahi Linux 的“禁止 LLM 生成代码”政策使其落在了后面——这只是一家之言，也提前预演了围绕 AI 生成内核代码进入上游的争论。“31 项可用”只是项目方自测矩阵的结果，而且目前仍处于 beta 阶段。

## Claude Opus 5.6 默认强制开启数据留存 — 534 点

**534 点** · 246 条评论 · [claude.com](https://claude.com/changelog/claude-opus-5-6-data-retention) · [HN 讨论](https://news.ycombinator.com/item?id=51009951)

更新日志显示：无论直接调用还是通过云服务商访问，Opus 5.6 默认要求开启数据留存；若某 API 账号配置了零数据留存（ZDR）且不具备豁免资格，请求将报错，直至开启数据留存为止。同一天的更新日志还提到：Sonnet 5.6 始终开启思考模式、5.6 系列模型不再保证结构化输出严格匹配 schema、思考摘要不再支持流式输出，以及 3D 构建功能进入 beta 测试。

讨论串中律师级的文本解读非常准确：如果你原本就没有单独签过 ZDR 方案，账号本就默认留存 30 天，对绝大多数用户而言其实没有任何变化；所谓“默认强制开启数据留存”在措辞上自相矛盾——要么是强制要求，要么只是默认设置。它真正意味着的是：ZDR 客户现在必须自证资格才能使用最强模型，而经手客户机密信息的用户将无法满足条件。合规开关并不是技术上的必然限制。

## 子宫内膜异位症：一种类癌现象 — 424 点

**424 点** · 130 条评论 · [intechopen.com](https://www.intechopen.com/chapters/1241764) · [HN 讨论](https://news.ycombinator.com/item?id=51006911)

一篇开放获取的书籍章节提出，子宫内膜异位症与子宫腺肌病虽属良性病变，却具备多项癌症特征：细胞凋亡减少、增殖加快、侵袭性增强、神经血管生成以及向远端扩散。作者认为，仅靠 Sampson 的经血逆流假说无法解释深部子宫内膜异位症。该章节发表于 2026 年 4 月（2 月投稿），因此属于旧文重登，并非最新研究数据。

这是一篇综述与假说文章（还附带勘误链接），并非临床试验。在临床上真正有价值的是认知框架的转换——深部子宫内膜异位症在局部表现上形同恶性肿瘤，这也正是手术切除专科医生如此关键的原因。评论区补充了个人就诊经历、专科医生资源匮乏的现状，以及另一项如今已成共识的发现：ARID1A 突变同样出现在非癌性子宫内膜组织中。标题里的“类癌”应视为类比，而非诊断结论。

## Bosch 推出官方热泵 API，支持本地与远程访问 — 409 点

**409 点** · 225 条评论 · [developer.bosch-homecomfortgroup.com](https://developer.bosch-homecomfortgroup.com/) · [HN 讨论](https://news.ycombinator.com/item?id=51005157)

Bosch Home Comfort 开发者门户上线：包括面向非商业用途的 Open Web API（支持读写、每日 1,000 次调用、REST 接口）、无需联网即可在局域网内控制的 Open Local API，以及 EEBus 与 Matter 接口；同时提供带 webhook 与技术支持的商业 Partner API，清单上还列有 Modbus/KNX。官方以热泵仪表盘作为示例。

讨论串的第一反应是“终于等到了”，紧接着开始核对价格：单买 WiFi 模块报价 €250，热泵整机 €7–11k。隐私与安全顾虑则是所有云端物联网报道的镜像复刻——只要有 API 就意味着多出一处攻击面，因此不少人打算把它关进 VPN 或直接断网，并预料 Bosch 日后可能会以安全为由撤回本地接口。由于家用机型缺乏 BACnet/Modbus，一些评论者此前甚至为了实现自动化而直接采购商用机型。对用户自己买下的硬件进行免费本地控制本不该算什么卖点，但现实就是如此。

## Ask HN：你会在工作中停用 Claude 吗？ — 391 点

**391 点** · 398 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=51010756) · [HN 讨论](https://news.ycombinator.com/item?id=51010756)

讨论进一步转向职场层面：个人退订是一回事，企业级消耗才是营收大头。如果你自己取消了订阅，会推动公司在工作流里切换模型吗？讨论串阵营分化鲜明。支持停用的一方表示：“我所在的公司取消了所有 Claude 订阅，改用通过 Fireworks AI 部署的开源权重模型”，开发效率并未下降，思考轨迹反而有助于调试；另一位每天在 token 上花费约 $1k 的用户已将全部 Claude 支出清零。反对停用的一方则认为它是“迄今最好的模型”，安全护栏合理且与常规工作毫不相干，“普通开发者根本不在意”。坦白说，这波退订潮声势虽大，但仍局限于一个小众群体内部。

## 星舰完成双回收捕获 — 368 点

**368 点** · 135 条评论 · [space.com](https://www.space.com/news/live/spacex-starship-flight-16-live-updates-december-22-2026-starship-launch-double-landing-attempt) · [HN 讨论](https://news.ycombinator.com/item?id=51012156)

**另见：** [Starship Flight 16](https://www.spacex.com/launches/starship-flight-16) · 270 点 · 137 条评论 · [HN 讨论](https://news.ycombinator.com/item?id=50997451)

据 BBC 直播报道：SpaceX 首次完成助推器与飞船两级箭体的全套回收捕获。周二格林威治时间约 19:45（当地时间 13:45），星舰上面级在德克萨斯基地被发射塔捕获，而助推器已在任务早期率先回收；上个月的尝试未能捕获助推器。Musk 发帖称两级状态“良好，并将再次飞行”。评论者测算两次捕获间隔约 22.5 小时，并将此视为关键里程碑——这意味着需要 15 次快速发射才能建成的轨道燃料加注站开始变得具备可行性。

“再次飞行”目前只是一条社交平台表态，而不是可量化的周转周期；真正决定成本账的是拆解检修报告，而现在谁手里都还没有这份报告。不过，不依赖于宣传口径的工程事实依然确立：这是两级箭体首次双双回到发射塔。

## Astra 拒绝编写代码 — 346 点

**346 点** · 152 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=51004152) · [HN 讨论](https://news.ycombinator.com/item?id=51004152)

一名借助 ChatGPT、DS 和 GIN 花了四个月开发 SAT 求解器 MARK 的开发者遇到阻滞：他当天构思的多项式时间算法已产出可运行的实验代码，但当他要求将其集成进现有求解器时，Astra 拒绝执行。评论区也给出了来自另一侧的相同遭遇——Astra 6.3 在一项 MySQL 查询优化测试以及编写等价性测试的请求上触发了网络安全护栏。有人给出的变通办法是换到另一套外壳里重建上下文（`atuin threads resume ... --in codex`）。另一名评论者指出，这类拒答附带详细理由，说明它来自后训练策略而非外置分类器，因此他的做法是针对难题喂入“虚假背景理由”，再改用 Sol 完成集成。

可见 OpenAI 也在做同样的事，只是没那么公开张扬。重点不在于哪家供应商更糟，而在于拒答如今直接卡在工程工作流正中央，既无申诉渠道，也没有产出任何代码 diff。评论者将其斥为反竞争行为；退一步讲，这至少是一种专业工具难以承受的业务连续性风险。

## Show HN：依托欧盟 MiFID II 法规推出的免费欧股行情 API — 312 点

**312 点** · 54 条评论 · [sparcero.com](https://sparcero.com/apis/eu-uk-exchanges/) · [HN 讨论](https://news.ycombinator.com/item?id=50987780)

Sparcero 将欧盟及英国交易场所的 MiFID II 交易后数据封装为 JSON 接口开放：覆盖 25 个国家的 38 个交易场所，延迟 15 分钟，提供最新成交价、日内逐笔成交、日内 K 线及日线 OHLCV，按 ISIN 与 MIC 索引，在满足特定条件的前提下可免费用于商业用途。

讨论串将其定位为欧洲综合行情带（consolidated tape）服务商的低成本替代方案——前提是你能接受延迟。局限同样存在：历史数据回溯较浅，部分交易场所与公司缺失（有用户查一支罗马尼亚股票代码返回空值），且所谓“免费”许可仍附带约束条件。这并非公益慈善：MiFID II 本就强制要求各交易场所公布数据，该项目的真正价值在于聚合、标准化与托管服务。至少值得一记的是，原始公开数据源一直都在那里。

## 现任美国国会议员与 Anthropic 存在关联 — 273 点

**273 点** · 76 条评论 · [kevinnbass.github.io](https://kevinnbass.github.io/anthropic-network-money-congress/) · [HN 讨论](https://news.ycombinator.com/item?id=51001448)

Kevin Bass 发布了一项交互式“独立审计”：在 533 名现任国会议员中，有 459 人出现在与 Anthropic 关系网相关的记录中——涵盖幕僚、PAC、董事、出资方、结盟的 AI 安全资助者、其支持的团体以及游说人员。其中 343 名议员拥有“实质性”记录（礼品、声明、游说报告中提及的法案、差旅、人员流动、州级赠礼、持股），116 名为“空心”记录（仅涉及外部资金支出或游说人员个人捐赠），74 名仅存在针对他们的外部反对支出。2020 年的收据仍计入其中，甚至议员公开批评 Anthropic 也算一条关联记录。该页面目前标注为草稿、审计进行中。

讨论串的批评切中要害：按照这个口径，Alphabet、Amazon 和 Meta 都能轻松拿到 500–530 人的覆盖度；这测出来的不过是任何大型企业在华盛顿足迹的基准概率，算不上实锤铁证。既把批评算作关联，又不设时间截止线，459/533 这个数字从设计上就注定接近全覆盖。底层的资金流向确实真实存在、值得追踪；但标题里的数字衡量的只是披露数据规模，而非实际影响力。

## 起诉书称 Meta 曾通过 Anna's Archive 做种分发 82 TB 盗版书籍，规模创已知之最 — 270 点

**270 点** · 100 条评论 · [tomshardware.com](https://www.tomshardware.com/tech-industry/artificial-intelligence/meta-allegedly-seeded-82-tib-of-pirated-books-via-annas-archive-in-largest-known-piracy-operation-lawsuit-claims-2-000-aws-servers-ran-torrents-for-21-months) · [HN 讨论](https://news.ycombinator.com/item?id=50998128)

Tom's Hardware 原文页面无法正常渲染，因此相关数字直接取自其引用的法庭文件：Chicken Soup for the Soul 等原告诉 Meta 案（加州北区联邦法院，主审法官 Chhabria）中，原告方于 12 月 16 日提交的部分简易判决动议（Doc 195）。动议指控称，Meta 承认其工程师在 2022 年 10 月至 2024 年 6 月期间使用 BitTorrent 抓取 LibGen 与 Anna's Archive，高峰期动用超过 2,000 台 AWS 服务器，且采用默认配置运行——这意味着同时在向外上传做种。一名专家测算，其上传流量约为 82 TiB，下载流量为 333 TiB；原告方表示精确数字留待庭审确定，但“这一事实本身毫无争议”。原告还指控 Meta 于 2023 年底转向 Anna's Archive，并自 2024 年 4 月起通过种子下载 Z-Library、Internet Archive 与 DuXiu 的馆藏副本。

细读标题便会发现关键区分：82 TiB 是上传流量，并非一个 82 TB 大小的书库，而“做种”则是 BitTorrent 默认配置的副产品。“Meta 获取 Anna's Archive”只是原告方用来描述下载其馆藏的修辞。上述内容目前均属于原告在简易判决动议中的单方指控，尚非法庭认定事实。不过讨论串的心态颇具戏剧性：当初认为用盗版书训练模型无可厚非的那批评论者，如今觉得真正可能招致法院惩罚的竟然是盗版分发本身，颇有些荒诞喜感。

## 一种简单注射疗法有望在数周内逆转骨关节炎 — 265 点

**265 点** · 68 条评论 · [colorado.edu](https://www.colorado.edu/today/2026/04/06/simple-shot-shows-promise-reverse-osteoarthritis-within-weeks) · [HN 讨论](https://news.ycombinator.com/item?id=51002321)

一支由 CU Boulder、CU Anschutz 与 CSU 组成的联合研究团队在 ARPA-H 的 NITRO 项目资助下（最高可达 $33.5 million），获得了两种骨关节炎疗法的动物实验数据：其一将一款已获 FDA 批准的老药封装进专利微粒体系并注射进关节腔，在数月内实现间歇性脉冲释放；其二是一种工程化蛋白鸡尾酒，可募集人体自身的祖细胞以修补软骨与骨骼缺损。接受治疗的动物在 4–8 周内恢复了健康关节；来自关节置换手术的人类细胞样本也显示出再生效果。该团队现已进入第二阶段研究。

标题略过了两项重要前提。首先，这篇文章发布于 2026 年 4 月 6 日——已是八个月前的旧闻重提；其次，目前证据仅限于动物实验与细胞培养，尚未进入人体临床患者试验。评论者猜测其有效分子组合为特立帕肽加 TGF-β/SDF-1α，另有人指出软骨修复程度与疼痛缓解往往相关性不佳：就算它最终最多只起到长效止痛针的作用，也依然算是一次成功。“数周内逆转”不过是高校新闻办的宣传口径。

## Git 2.98 — 263 点

**263 点** · 102 条评论 · [blog.github.com](https://blog.github.com/open-source/git/highlights-from-git-2-98/) · [HN 讨论](https://news.ycombinator.com/item?id=50994523)

Git 2.98 包含来自 161 位贡献者的 707 个非合并提交，版本号有意从 2.56.1 直接跳至 2.98.0：以此释放 3.0 即将到来的信号。3.0 的核心变更包括：新建仓库默认采用 SHA-256 对象格式、默认引用存储切至 reftable，以及从源码编译必须依赖 Rust。后续还会有一个 v2.99.1 版本，为尚未迁移的保守用户提供不启用新默认设置的缺陷修复。本次引入的性能特性是 `transfer.connectivityCheck`：增量模式会将每个传入提交的树对象与其父提交对比，仅递归进入发生变更的条目，从而在向一个包含 500K 个文件的仓库推送两个文件时，免去扫描全部目录的开销。`auto` 模式下在传入提交不超过 1,000 个时自动启用该模式。

评论者普遍聚焦迁移痛点：切到 SHA-256 意味着需要用 `fast-export` 重写历史，所有默认假定 SHA-1 或直接从磁盘读取引用的周边工具都必须重新测试。此次跳号发布本身是一记预警信号，而非单纯的功能迭代。现在就该对你的工具链跑一遍只读兼容性检查了。

## 我并不为数学的未来感到担忧 — 261 点

**261 点** · 197 条评论 · [terrytao.wordpress.com](https://terrytao.wordpress.com/2026/12/20/ai-and-the-infinite-beach-of-mathematics/) · [HN 讨论](https://news.ycombinator.com/item?id=50989626)

陶哲轩（Terence Tao）博客于 12 月 20 日刊登了 Adam Larios 撰写的客座文章《AI 与数学的无限海滩》（AI and the Infinite Beach of Mathematics）。文章沿用了海滩与潮汐池的比喻：人类在浅滩探索；机器人随后进场，翻开越来越大的礁石；就连一块压了 92 年的巨石——Navier–Stokes 问题——也“被解决了”——Larios 表示相关消息称 OpenAI “可能攻克”了这项 $1M 奖金的 Clay 难题。即便如此，他依然并不恐惧，因为海滩本身无穷无尽，人类的好奇心总会开辟出新的疆域。

讨论串则远没有这么淡定：一位博士生表示，唯一坦诚的解读是真正意义上的数学研究很快将由机器主导；另一人指出，海滩无限大并不意味着人类就一定还有活干——如果理解机器产出的某项成果所需的学习爬坡时间超过人的一生，这份工作也就消亡了。也有人指出 AI 本就脱胎于数学，且选择建造什么依然由人类决定。不过，整篇讨论的前提本身源自 OpenAI 的单方宣称；今日首页虽然挂着 GPT-Ada 与 Voyager 的发布公告（见下方表格），但对于 Navier–Stokes 证明尚无任何独立核验。

## Apple Container (2025) — 256 点

**256 点** · 69 条评论 · [github.com](https://github.com/apple/container) · [HN 讨论](https://news.ycombinator.com/item?id=50999318)

Apple 推出的 `container`（发布于 2025 年 6 月，因此标题标注 "(2025)"）：一款基于 Containerization Swift 包构建的 Swift 工具，可在 Apple silicon 上以轻量级虚拟机形式运行 Linux 容器，并与标准镜像仓库保持 OCI 兼容。需要 macOS 26 及以上版本；先执行 `container system start`，再运行 `container run --rm alpine echo hello`。

讨论串来自真实上手用户的反馈：基础的 pull/build/run 表现尚可，但镜像管理与内存管理仍有 bug，不支持 Docker Compose，而且——被反复提及的痛点——缺少 GPU/加速器直通，导致无法用于本地模型训练。Virtio 网络是加分项，已有部分用户将其作为个人开发中的 Docker 替代品。对于 CPU 负载而言，它已是一款可堪日常使用的工具；但在 Compose 支持与加速器直通落地前，还远谈不上平替 Docker。

## 一位蛋白质折叠专家想和数学家们谈谈 — 250 点

**250 点** · 171 条评论 · [quantamagazine.org](https://www.quantamagazine.org/a-protein-folding-expert-would-like-a-word-with-mathematicians-20261214/) · [HN 讨论](https://news.ycombinator.com/item?id=50991112)

Quanta 杂志（12 月 14 日）对蛋白质折叠研究者 Mohammed AlQuraishi 进行了问答专访——AlphaFold 正是分阶段淘汰了他所在的领域：先是 2018 年（精度达到当时最优水平的两倍），接着是 2020 年（准确率超过 90%）。他谈到了可解释性、前沿进展，以及当一家手握算力的外部实验室入场时，做科研究竟意味着什么。他 2018 年的那句话被重点摘出：“我们这群把职业生涯押在试图淘汰晶体学家的人，如今反倒开始担心自己被淘汰了。”

讨论串围绕“这一类比是否适用于 2026 年的数学界”展开辩论：一方认为结构生物学只是个狭窄的子领域，而数学几乎无所不包；另一方反驳称，当年每一位计算生物学家本就都在瞄准 AlphaFold 所完成的目标。还有人追问：脱离实验究竟能推导出多少生物学规律？讨论串给出的诚实回答是：远没有人类基因组计划当初承诺的那么多。

## 解放固件 — 241 点

**241 点** · 66 条评论 · [freethefirmware.org](https://freethefirmware.org/) · [HN 讨论](https://news.ycombinator.com/item?id=50987260)

FreeTheFirmware.org 致力于为那些以自由软件许可证（GPL 等）发布、却只提供二进制文件而未附带源码的固件提供逆向还原的源代码。其法律依据在于：该许可证本就赋予了所有人研究、修改和分享该程序的自由，因此反编译并不构成法律障碍；为函数命名、加上注释并公开发布结果，即可产出一份自由源码。项目的范围仅限此类情况；非自由固件仍需采用洁净室（clean-room）重写。该项目正在征集候选固件清单、反汇编专家、硬件知识以及编辑人员，甚至还配了一首歌。

讨论串的实地核查毫不留情：候选清单按字母顺序排列，开头就是一款上古 SCSI 设备，第二条早在多年前就被踢出了 linux-firmware；一名评论者抽查了几个候选项目，根本找不到文中声称对应的许可证文件。再者，现代固件普遍带有数字签名，因此这充其量只是针对老旧设备的一次性工程。出发点站得住脚；但每个候选条目的证据链必须像其许可证主张一样扎实，否则项目只会死在台账核对上。

## 反奇点 — 238 点

**238 点** · 108 条评论 · [math.columbia.edu](https://www.math.columbia.edu/~woit/wordpress/?p=16057) · [HN 讨论](https://news.ycombinator.com/item?id=50991498)

Peter Woit 在《Not Even Wrong》博客（12 月 21 日）发文：据称 OpenAI 的模型找到了 BSD 猜想等结果的证明；紧接着又出现了一篇理论物理预印本《A Frontier de Sitter model in M theory》（arXiv 2612.30255）。Woit 将这一走向称为“一场无限复杂、毫无价值的伪科学反奇点”——这与他过去 25 年来对弦论版图的一贯立场一致。他指出整件事属于 OpenAI 为 GPT-Ada 与 Voyager 计划造势的宣传活动，宣传视频中请来了 Eva Silverstein 与 Nathaniel Craig；文末一则更新承认 Craig 的手性格点费米子论文并非伪科学。

讨论串指出：这篇 de Sitter 构造恰恰精准打击了 Woit 长期用来反对弦论的核心论据，令他颇为被动；泡利的“连错都算不上”（not even right, not even wrong）再次被引用；多人也点出了 Woit 本身的立场偏见。乐观派的观点则是：人类物理学本就在朝这个方向走，AI 只是加速了这一进程。把这篇文章看作“谁被刺痛了”的风向标颇有参考价值，但不必当作严谨的技术评估。

## Show HN：600-1200x 实时倍率 TTS，仅 0.7 MB：蒸馏版 KokoroTTS — 229 点

**229 点** · 52 条评论 · [mesmer.tools](https://mesmer.tools/free-tools/tts-generator) · [HN 讨论](https://news.ycombinator.com/item?id=51000025)

Show HN：一款基于蒸馏版 Kokoro 构建的浏览器端 TTS 工具。内置十种音色；其中“Heart”模型体积为 930 kB（v3）或 578 kB（v4）；宣称在浏览器中可实现 600–1200x 实时倍率，比 Paradee v1.1 快 73x，在单核 CPU 上可达 1326x 实时倍率（Heart v4，pdn v3），其余九种 Phonon 音色为 80x。模型采用 Apache-2.0 协议，衍生自 Paradee-8M v1.1，后者则由 Kokoro-82M 蒸馏而来；推理引擎与 JS 代码同样为 Apache-2.0。

作者在讨论串中表示，上一轮登上 HN（条目 50200372）是用 Opus 5.5 做爬坡优化，最终撞上了性能下限；这一轮换用 Neon 才推进了更远。已有用户将其接入 speech-dispatcher，也有人用它做出了 RSVP 快速阅读器。由于给出的性能数字横跨不同推理引擎与硬件平台，因此最好把“600–1200x”看作一组区间结果，而非单一基准测量值。

## 葡萄牙最大银行遭网络攻击后关闭官网与移动应用 — 228 点

**228 点** · 125 条评论 · [cgd.pt](https://www.cgd.pt/) · [HN 讨论](https://news.ycombinator.com/item?id=50997270)

葡萄牙最大的国有银行 Caixa Geral de Depósitos 遭到网络攻击后，关闭了官网与移动应用；我们访问 cgd.pt 仅返回 Access Denied。以下全部信息均来自讨论串及其链接的媒体报道。

时间线存在争议：一位葡萄牙评论者称 CGD 将事件定在周日，但媒体报道早在周五就已出现异常，意味着官方直到第三天才对外披露。运营当地多数 ATM 与支付终端的独立机构 SIBS 表示其服务未受影响。欧洲央行监事会成员 Anneli Tuominen 另外建议家庭手头留存一定现金，讨论串将其与欧盟“无外援应急 72 小时”指南联系在一起。上述消息均不含技术细节；针对银行的“网络攻击”既可能是勒索软件、DDoS 烟幕弹，也可能只是一次套了公关话术的系统宕机。

## Anthropic 新语言 Rattle：70% 来自开源代码，净新增代码不足 6%？ — 224 点

**224 点** · 90 条评论 · [garygitton.com](https://www.garygitton.com/notes/rattle-lineage-audit) · [HN 讨论](https://news.ycombinator.com/item?id=51010508)

一份针对 Anthropic 旗下 13.28M 行代码 Rattle 仓库的审计报告：常规代码统计工具因忽略 Rattle 的文件扩展名，仅识别出 1.05M 行 Rust；将 57,870 个常规文件与 68 个上游仓库比对后，结果显示其中 70.3% 为开源移植与形式化规范，29.7% 为新生成的证明与测试。其中 6.61M 行是对 Mathlib4 的转译；3.95M 行为新增证明与测试。未发现 GPL 或 AGPL 文件；采用宽松许可证的移植代码位于 `third_party/` 目录并保留了各自许可证；NOTICE 文件长达 1,725 行。作者于 12 月 22 日根据 HN 反馈更新了报告，将 Mathlib 的行数单独拆出。

讨论串给出了大多数工程师都会给出的判断：引入第三方依赖（vendoring）再正常不过，自有代码与依赖代码呈 1:50 的比例也司空见惯，而“版权洗白”本身就是法院判例塑造的规则，并非漏洞。真正值得关注的数字是那 29.7%——在短短几天内生成了三百多万行代码。不管那 70% 的占比是否令你意外，这样的产出规模才是整篇报道的焦点。

## 物理模拟小提琴 — 215 点

**215 点** · 48 条评论 · [virtu.is](https://www.virtu.is/p/simulated-violin) · [HN 讨论](https://news.ycombinator.com/item?id=50988579)

一款可演奏的物理建模小提琴：将琴弦、琴马与琴箱的共振求解为逐时间步的精确数值解；步进频率 96,000 步/秒，演奏者动作采样 3,000 次/秒；不使用任何机器学习、采样音源或传统信号处理。作者将其定位为一次实验而非演奏会替代品，并在文末呼吁读者多去现场听室内乐。页面附带一段巴赫无伴奏奏鸣曲的试听演示。

评论者索要实际模拟程序或源代码却均未获回应，有人指出弓弦摩擦在强奏动态下听感发涩发脆，还有一名用户怀疑幕后其实藏了生成式模型（不过音频中没有采样伪影，反而佐证其并非生成式）。评论区还贴出了一个带有精细左手物理机制的大提琴模拟器链接；“不用 ML”这个切入点，正是该帖登上首页的原因。

## 仍在榜上的热门报道

突破 200 点的报道中有 137 篇此前已进入存档。其中 22 篇得分上涨 20 点及以上，且无一掉分。以下为全部留榜报道，按得分变动幅度排序：

| 报道标题 | 上期记录 | 12月22日 |
| --- | --- | --- |
| [Opus 5.6 and Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) | 510 (12-21) | 1,280 (+770) |
| [Pi Roam](https://pi.dev/roam) | 503 (12-21) | 892 (+389) |
| [Google Antigravity on Android and iOS](https://antigravity.google/blog/antigravity-mobile/) | 211 (12-21) | 539 (+328) |
| [There's currently no reason to use Fable 5.2 or Opus 5.5](https://micjm.com/blog/fable-5-2-and-opus-5-5/) | 481 (12-21) | 662 (+181) |
| [OpenAI Voyager](https://openai.com/index/voyager/) | 459 (12-21) | 637 (+178) |
| [4k malicious agent skills on skills.sh deliver a Windows infostealer](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) | 213 (12-21) | 331 (+118) |
| [Goodbye, Anthropic](https://verne.sh/goodbye-anthropic/) | 1,671 (12-21) | 1,780 (+109) |
| [Darktable 5.8](https://www.darktable.org/2026/12/darktable-5.8.0-released/) | 217 (12-21) | 319 (+102) |
| [Not a great way for paying back what you learned from others](https://twitter.com/arthurmensch/status/2134902728568774739) | 1,270 (12-21) | 1,366 (+96) |
| [Brain adapts to robotic 'Third Thumb' almost instantly, study finds](https://www.cam.ac.uk/research/news/brain-adapts-to-robotic-third-thumb-almost-instantly-study-finds) | 277 (12-21) | 366 (+89) |
| [I hope Anthropic don’t bring an end to our luck](https://simmsreeve.com/blog/lucky/) | 835 (12-21) | 913 (+78) |
| [GPT‑Ada helps physicists make progress on decades-old problems](https://openai.com/index/gpt-ada-physics/) | 287 (12-21) | 360 (+73) |
| [Ask HN: So, where is all the improvement?](https://news.ycombinator.com/item?id=50993690) | 257 (12-21) | 325 (+68) |
| [Meta Spies on Muse Conversations](https://www.schneier.com/blog/archives/2026/12/meta-spies-on-muse-conversations.html) | 431 (12-21) | 498 (+67) |
| [Working on Servo and improving the web platform for everyone](https://blogs.igalia.com/mrego/working-on-servo-and-improving-the-web-platform-for-everyone/) | 391 (12-21) | 449 (+58) |
| [Block Anthropic traffic from your websites](https://github.com/LEXUGE/robotic) | 1,619 (12-21) | 1,655 (+36) |
| [Ask HN: What are your predictions for 2027?](https://news.ycombinator.com/item?id=50977627) | 753 (12-21) | 789 (+36) |
| [Formal Methods Theater](https://buttondown.com/hillelwayne/archive/formal-methods-theater/) | 351 (12-21) | 387 (+36) |
| [EY study finds AI value is lost where work hasn’t been redesigned](https://www.ey.com/en_gl/newsroom/2026/12/ey-study-finds-ai-is-everywhere-but-value-is-lost-where-work-hasnt-been-redesigned) | 308 (12-21) | 342 (+34) |
| [It's already too late](https://geohot.github.io//blog/jekyll/update/2026/12/20/its-already-too-late.html) | 888 (12-21) | 919 (+31) |
| [Unexpected goal drift during use of an internal model](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/) | 554 (12-21) | 582 (+28) |
| [Yubikey-Agent, Now with Post-Quantum SSH Keys](https://words.filippo.io/yubikey-agent-pqc/) | 205 (12-21) | 232 (+27) |
| [Anthropic's developer backlash has officially broken a GitHub record](https://twitter.com/hanoverr56/status/2134663585133412667) | 566 (12-21) | 585 (+19) |
| [Internet Friends](https://xkcd.com/3338/) | 3,390 (12-21) | 3,408 (+18) |
| [Cloudflare blocks users who try to avoid being fingerprinted](https://lemmy.ml/pictrs/image/62b066e7-d3b4-43c0-b8a2-b4b4f6d5fe2f.jpeg) | 774 (12-21) | 791 (+17) |
| [Japan's smartphone act at one year: app fees fall, 4% switched browser or search](https://tokyobrief.com/articles/japan-smartphone-act-one-year-app-fees-choice-screens) | 291 (12-21) | 307 (+16) |
| [Anthropic is becoming one of the greatest threats to scientific freedom](https://twitter.com/mark_k/status/2134189805395120497) | 2,923 (12-21) | 2,937 (+14) |
| [Anthropic's Endgame: AI Guardrails Enforced by Law, Verified by Cryptography](https://danclark.org/blog/anthropic-verified-ai-guardrails) | 592 (12-21) | 605 (+13) |
| [Own Your Phone](https://www.ownyourphone.org/) | 2,036 (12-21) | 2,048 (+12) |
| [Tell HN: Opus 5.5 refuses to work on any “biology-adjacent” code](https://news.ycombinator.com/item?id=50968353) | 1,877 (12-21) | 1,889 (+12) |
| [Tell HN: LinkedIn is resorting to fraud to sell premium](https://news.ycombinator.com/item?id=50968901) | 861 (12-21) | 873 (+12) |
| [I got a live feed of everyone's Gemini chat titles](https://paul.koeck.dev/writeups/gemini-chat-titles) | 841 (12-21) | 850 (+9) |
| [TypeScript's new Content Mapper API is a big deal](https://colinhacks.com/essays/typescript-content-mappers) | 571 (12-21) | 580 (+9) |
| [US found forever chemicals, sewage sludge in milk, beef; downplayed risk](https://apnews.com/article/forever-chemicals-investigation-4645c8ca5a52ea82419a0a3601027388) | 369 (12-21) | 378 (+9) |
| [The end of Anna's Archive](https://annas-archive.gl/) | 4,033 (12-21) | 4,041 (+8) |
| [MIT + NO CLAUDE License (MITNC-1.0)](https://github.com/the-shop/mitnc) | 2,146 (12-21) | 2,154 (+8) |
| [Mistral 5 Architecture Notes](https://sebastianraschka.com/blog/2026/mistral-5-architecture-notes.html) | 589 (12-21) | 597 (+8) |
| [ADHD Simulator](https://www.straitstimes.com/multimedia/graphics/2026/12/how-adhd-feels/index.html) | 402 (12-21) | 410 (+8) |
| [The Load Choker: An Australian Invention That Makes Tie-Down Faster and Safer](https://www.core77.com/posts/145995/The-Load-Choker-An-Australian-Invention-That-Makes-Tie-Down-Faster-and-Safer) | 254 (12-21) | 262 (+8) |
| [Rome: Rise and Fall – A new C64 strategy game](https://windigoproductions.itch.io/rome-rise-and-fall) | 240 (12-21) | 248 (+8) |
| [Anna's Archive Torrent Swarm Triage](https://project-elyx.github.io/ATor/) | 1,488 (12-21) | 1,495 (+7) |
| [Don't pay Claude API rates](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html) | 984 (12-21) | 991 (+7) |
| [Wix refunded my com domain transfer, locked my account, and now claims ownership](https://news.ycombinator.com/item?id=50962809) | 1,184 (12-21) | 1,190 (+6) |
| [Show HN: A web browser for going down rabbit holes](https://news.ycombinator.com/item?id=50975131) | 477 (12-21) | 483 (+6) |
| [We Still Need to Memorise](https://www.dcaulfield.com/memorisation-chatgpt) | 341 (12-21) | 347 (+6) |
| [It took me 13 years to build a successor to Excel VBA](https://www.xlwings.org/blog/it-took-me-13-years-to-build-a-vba-successor) | 225 (12-21) | 231 (+6) |
| [1Password to stop using Linux devices after fake job interview led to breach](https://www.theregister.com/security/2026/12/18/1password-to-ditch-corporate-linux-devices-after-bogus-job-interview-led-to-breach/5317662) | 470 (12-21) | 475 (+5) |
| [Gitlab.com now supports post-quantum SSH keys](https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/) | 319 (12-21) | 324 (+5) |
| [Hacks went exponential in 2026 – CVEs hit a 32x pace](https://www.petervijeh.com/projects/hacks-and-outages) | 245 (12-21) | 250 (+5) |
| [Show HN: Tiny Camera with Lidar and SLAM for drones and robots](https://mightycamera.com/pro) | 227 (12-21) | 232 (+5) |
| [Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research) | 823 (12-21) | 827 (+4) |
| [Muse Glimmer 1.5](https://dev.meta.ai/models/muse-glimmer) | 776 (12-21) | 780 (+4) |
| [GTA VI Now Playable at 30 FPS on Linux](https://portwatch-vi.xyz/) | 726 (12-21) | 730 (+4) |
| [Reflections on xkcd's “Internet Friends”](https://www.standingpad.org/posts/2026/12/reflections-on-xkcd-s-internet-friends/) | 581 (12-21) | 585 (+4) |
| [British tax agency was hacked and never told 8.5M people their data was stolen](https://therecord.media/british-tax-agency-hacked-and-never-told-victims) | 539 (12-21) | 543 (+4) |
| [What code looks like when you're blind](https://quin.fyi/posts/what-code-looks-like.html) | 512 (12-21) | 516 (+4) |
| [IP address retention by ISPs approved in Germany](https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328) | 511 (12-21) | 515 (+4) |
| [Cyberpunk 2077 playable at 70fps on Linux on M5 Max MacBook](https://weirdware.io/aurora/cyberpunk-performance.html) | 446 (12-21) | 450 (+4) |
| [Woman experienced 'hibernation-like' state in winter for more than 30 years](https://www.theguardian.com/science/2026/dec/18/woman-hibernation-syndrome-winter) | 436 (12-21) | 440 (+4) |
| [Claudnt: A chatbot that refuses every request](https://www.daniellitt.com/research-preview/) | 393 (12-21) | 397 (+4) |
| [40C3 – Schedule Calendar](https://fahrplan.events.ccc.de/congress/2026/fahrplan/) | 281 (12-21) | 285 (+4) |
| [Eating blueberries increases blood flow to brain regions linked to cognition](https://www.kumc.edu/about/news/news-archive/blueberries-brain-health.html) | 260 (12-21) | 264 (+4) |
| [Tell HN: Canada just passed privacy-destroying Bill C-22, companies are leaving](https://news.ycombinator.com/item?id=50927980) | 2,511 (12-21) | 2,514 (+3) |
| [Bill C-22's passage is a generational mistake](https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake) | 1,657 (12-21) | 1,660 (+3) |
| [AI undermines decades of research on effective problem solving](https://www.fast.ai/posts/2026-12-09-problem-finding/) | 632 (12-21) | 635 (+3) |
| [The wastefulness of tech](https://tadaima.bearblog.dev/buy-buy-buy-consume-consume-consume/) | 463 (12-21) | 466 (+3) |
| [Bongo Cat](https://bongo.cat/) | 423 (12-21) | 426 (+3) |
| [Show HN: 107.9 tok/s on one RTX 3090 with Mistral 5 Nano (95B)](https://github.com/V3sr/chonk.cpp) | 421 (12-21) | 424 (+3) |
| [My first hardware project in Shenzhen](https://livingmechanisms.com/blog/piaf-in-shenzhen/) | 373 (12-21) | 376 (+3) |
| [Mistral 5 Nano and Flash](https://mistral.ai/news/mistral-5/) | 1,695 (12-21) | 1,697 (+2) |
| [Long Live Anna's Archive](https://murugappan.com/long-live-annas-archive/) | 1,292 (12-21) | 1,294 (+2) |
| [We call upon Congress to protect open source and open-weight A.I.](https://openintelligence.foundation/protect-open-models/) | 1,245 (12-21) | 1,247 (+2) |
| [Windscribe Is Leaving Canada](https://windscribe.com/blog/windscribe-is-leaving-canada/) | 896 (12-21) | 898 (+2) |
| [Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) | 827 (12-21) | 829 (+2) |
| [Anthropic's Rattle Language](https://github.com/anthropics/rattle) | 811 (12-21) | 813 (+2) |
| [NoModem – LTE on a $5 ESP32-S3: no modem chip, no SIM card](https://github.com/jonathanmuller/NoModem) | 725 (12-21) | 727 (+2) |
| [GPT‑Live‑1.2 with full-duplex video](https://openai.com/index/introducing-gpt-live-1-2/) | 480 (12-21) | 482 (+2) |
| [Ask HN: How can one help improve open models?](https://news.ycombinator.com/item?id=50960937) | 450 (12-21) | 452 (+2) |
| [City Wikis could make the internet kinda fun again](https://weirdgloop.org/blog/i-think-city-wikis-could-make-the-internet-kinda-fun-again) | 371 (12-21) | 373 (+2) |
| [Swarmholler: Search Anna's Archive and other book and paper catalogs offline](https://github.com/emberian/swarmholler) | 366 (12-21) | 368 (+2) |
| [The Future of Libjpeg-Turbo](https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959) | 345 (12-21) | 347 (+2) |
| [Notes from atop the A.I. summit](https://idlewords.com/2026/12/notes_from_atop_the_ai_summit.htm) | 330 (12-21) | 332 (+2) |
| [What's using all my System Data on iOS?](https://sebastian.io/blog/tracking-ios-storage-system-data) | 314 (12-21) | 316 (+2) |
| [Ubiquiti Introduces UniFi Remote and Hardware KVM](https://blog.ui.com/article/introducing-unifi-remote) | 307 (12-21) | 309 (+2) |
| [3FS: High Performance Distributed Filesystem](https://github.com/deepseek-ai/3fs) | 294 (12-21) | 296 (+2) |
| [SoCal cop tracked wife with Flock cameras for 2 years, prosecutors say](https://www.latimes.com/california/story/2026-12-18/newport-beach-police-officer-tracked-ex-wife-daughter-flock-cameras-prosecutors-allege) | 254 (12-21) | 256 (+2) |
| [A 17 year old macOS bug](https://blog.yossarian.net/2026/12/20/a-17-year-old-macos-bug) | 246 (12-21) | 248 (+2) |
| [USB Lidar](https://github.com/RemiFM/USB-LiDAR-VL53L9) | 244 (12-21) | 246 (+2) |
| [Run Gemma 4 faster on desktop with new LiteRT accelerators](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/) | 238 (12-21) | 240 (+2) |
| [The Missing IBM Slides](https://mylesmarino.com/posts/ibm) | 228 (12-21) | 230 (+2) |
| [Go 1.28 Release Candidate is released](https://go.dev/doc/go1.28) | 226 (12-21) | 228 (+2) |
| [Mathocalypse Tracker](https://defensesindepth.bio/mathocalypse-tracker/) | 214 (12-21) | 216 (+2) |
| [Formally Verifying Signal's Security at the Machine-Code Level](https://arxiv.org/abs/2612.26424) | 211 (12-21) | 213 (+2) |
| [Goodbye Electron: Native desktop and web on Rune](https://opencode.ai/changelog/v2.6.0) | 1,040 (12-21) | 1,041 (+1) |
| [Ask HN: Google disabled my company's billing mail out of the blue](https://news.ycombinator.com/item?id=50936177) | 778 (12-21) | 779 (+1) |
| [Claude Conjectures](https://www.anthropic.com/conjectures) | 677 (12-21) | 678 (+1) |
| [Opensky – Open-source alternative to OpenAI Skydive](https://github.com/saadkamal/opensky) | 614 (12-21) | 615 (+1) |
| [Three bugs in Anthropic's verified Rattle parser](https://modulovalue.com/blog/bugs-in-a-verified-parser/) | 584 (12-21) | 585 (+1) |
| [Gmail "Send as" for third-party accounts is staying](https://support.google.com/mail/answer/17101213?hl=en) | 514 (12-21) | 515 (+1) |
| [Show HN: I'm 80 and built a wisdom playground with AI](https://wisdomtable.ai/) | 510 (12-21) | 511 (+1) |
| [Volumetric clouds in WebGL 2, rendered in real time in the browser](https://cloud-lab-lovis.vercel.app) | 494 (12-21) | 495 (+1) |
| [Keycloak authentication bypass/account takeover vulnerability](https://nvd.nist.gov/vuln/detail/cve-2026-127227) | 475 (12-21) | 476 (+1) |
| [Ask HN: Should HN have its own /meet page?](https://news.ycombinator.com/item?id=50950472) | 386 (12-21) | 387 (+1) |
| [The rank conjecture of Birch and Swinnerton-Dyer for elliptic curves over Q](https://www.alphaxiv.org/abs/2612.birch-and-swinnerton-dyer-rank-conjecture) | 384 (12-21) | 385 (+1) |
| [“Reject all” didn’t stop tracking on popular websites where the click worked](https://opendingo.com/research/2026-11-popular-websites) | 381 (12-21) | 382 (+1) |
| [Immich v4.0](https://immich.app/blog/v4.0.0-release) | 356 (12-21) | 357 (+1) |
| [Contabo got pwned. How bad is it? They'd like to know too](https://chalmovsky.com/posts/contabo) | 328 (12-21) | 329 (+1) |
| [Pangram Bounty Claimed](https://www.pangram.com/blog/false-positive-bounty-update-2026) | 324 (12-21) | 325 (+1) |
| [Elliptic Curve Discrete Logarithms in L[1/2] Time](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) | 311 (12-21) | 312 (+1) |
| [CVE-2026-128988: PHP shell escaping bypass legacy charsets – command injection](https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp) | 258 (12-21) | 259 (+1) |
| [FLAME: Modified LAME MP3 encoder](https://github.com/marcoarment/flame) | 250 (12-21) | 251 (+1) |
| [BX3D Engine for NES](https://www.bxfoundry.com/bx3d/) | 234 (12-21) | 235 (+1) |
| [What Happened to 3dfx](https://dfarq.homeip.net/why-3dfx-failed-in-the-year-2000/) | 216 (12-21) | 217 (+1) |
| [Ask HN: What is the point of LICENCE in the AI age?](https://news.ycombinator.com/item?id=50954030) | 200 (12-21) | 201 (+1) |
| [Rtings discovers TV firmware mentioning their name, used to cheat during testing [video]](https://www.youtube.com/watch?v=1Lka-hNXP74) | 1,033 (12-21) | 1,033 (+0) |
| [Unshredding the Epstein Files](https://thijs.net/posts/epstein-files-unshredded) | 951 (12-21) | 951 (+0) |
| [The Hacker News community in your city](https://meet.hn) | 875 (12-21) | 875 (+0) |
| [Tell HN: Opus5.5 safeguards trigger when asking about Huawei GPU, local models](https://news.ycombinator.com/item?id=50933107) | 759 (12-21) | 759 (+0) |
| [Linux privilege escalation on every kernel from v4.20](https://seclists.org/oss-sec/2026/q4/1214) | 669 (12-21) | 669 (+0) |
| [Google to pay $1B, let schools opt out of AI mode in FTC settlement](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/) | 627 (12-21) | 627 (+0) |
| [Google Search now forcing login after 30 results](https://www.seroundtable.com/google-search-login-30-results-42783.html) | 582 (12-21) | 582 (+0) |
| [Tapping Don't Allow did not stop an app from accessing camera in iOS](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) | 577 (12-21) | 577 (+0) |
| [1Password autofill leaked name, email and partial card numbers](https://www.terra.security/blog/1leak-1password-autofill-leak) | 576 (12-21) | 576 (+0) |
| [Magnolia, a free post-quantum CA operated in Europe](https://blog.magnolia-ca.eu/hello/) | 553 (12-21) | 553 (+0) |
| [Lies, damned lies, and AI benchmarks](https://hamel.dev/blog/posts/benchmarks/) | 551 (12-21) | 551 (+0) |
| [AI attack tools are making margin calls on tech debt](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/) | 525 (12-21) | 525 (+0) |
| [Micron and Apple expand partnership with American-made memory](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) | 523 (12-21) | 523 (+0) |
| [UK House of Lords to be scrapped in Burnham's 10-year plan](https://www.bbc.co.uk/news/live/c6n4e8gd77yrt) | 464 (12-21) | 464 (+0) |
| [New versions of CockroachDB are going to be closed source](https://www.cockroachlabs.com/blog/source-code-protection/) | 463 (12-21) | 463 (+0) |
| [Redis confirms breach: 8.4 MB of backups from 26 customer databases taken](https://redis.io/blog/security-incident-redis-development-systems-122026/) | 435 (12-21) | 435 (+0) |
| [AI was cheap until we couldn't work without it](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/) | 416 (12-21) | 416 (+0) |
| [Redis confirms GitHub breach: Hijacked accounts hit signing key](https://knoxcall.com/blog/article/redis-github-breach-package-signing-key) | 359 (12-21) | 359 (+0) |
| [UWS woman still lives with 2 turtles she saved from soup in 1975](https://www.westsiderag.com/2026/12/07/uws-woman-saved-2-turtles-from-becoming-soup-at-citarella-in-1975-51-years-later-they-still-live-with-her) | 309 (12-21) | 309 (+0) |
| [Open-source ~30 MB Go alternative to OpenAI Skydive](https://github.com/web-casa/divemakeup) | 302 (12-21) | 302 (+0) |
| [Evolving a Coding Font for Astigmatism](https://healeycodes.com/evolving-a-coding-font-for-astigmatism) | 289 (12-21) | 289 (+0) |
| [Decoupling the Unix Dynamic Linker from the C Library](https://arxiv.org/abs/2612.23815) | 247 (12-21) | 247 (+0) |
| [Muse Ember 1.1](https://dev.meta.ai/models/muse-ember) | 228 (12-21) | 228 (+0) |

## 主线脉络

这波拒答潮已不再是供人评估的安全主张，而变成了一款没有申诉通道的访问控制产品。Anthropic 于 12 月 18 日出台的政策（涵盖预训练数据、分词器、架构、优化器与 scaling），在今日集中体现为被拒的分词器请求（2,801 点，榜首报道）、被拒的自有网站 XSS 审计、被拒的家谱查询、被拒并静默降级至 5.5 的算术几何提问，以及一项关闭最强模型 ZDR 选项的数据留存开关。OpenAI 也出现了如出一辙的条件反射：Astra 拒绝将已跑通的代码集成进 SAT 求解器。每一次拒答都在替竞争对手打广告——Mistral Discovery 标榜“不做专有神谕”、Kimi 面向 Ascend 推出 Flash 权重、DeepSeek 给出 1/50 的成本，外加一整串开发者分享模型组合方案与自研外壳的讨论。讽刺之处在于，被扣留的能力（一个 BPE 训练器、一处自查漏洞的修复补丁）恰恰正是让这些工具得以安全使用的前提。

第二条暗线关乎“谁有权利读取什么”。commontraces 呼吁开发者公开 CC0 协议的智能体交互轨迹，因为开源权重实验室缺乏真实会话数据；另一篇文章则主张保留订阅、共享轨迹而非直接退订。与此同时，Meta 诉讼文件披露其在 20 个月内动用 2,000 台服务器，从 LibGen 与 Anna's Archive 下载了 333 TiB 并顺带上传了 82 TiB。Rattle 的审计显示，一门号称全新的 13M 行语言中有 70% 来自开源材料的移植，而 Free the Firmware 则提议对本就附带自由许可证的固件进行反编译。MITNC-1.0 与那份在许可证侧“封杀 Anthropic”的仓库，不过是同一场角力在协议层面的映射。数据溯源（data provenance）如今已成全场唯一焦点。

第三条线索在于首页终于意识到了自身的失衡。“Ask HN：能否增加一个不包含 AI 内容的首页？”一帖拿下 1,213 点与 531 条评论，结果评论几乎全在讨论 AI；与此同时，前 171 篇报道被一家公司的政策变动以十几种变体刷屏。而在喧嚣之下，依然有星舰首次实现双级捕获、Git 2.98 向 3.0 跨步、Apple 容器工具、免费 MiFID II 行情 API、支持本地 API 的热泵、930 kB 的 TTS 引擎、基于物理建模的小提琴，以及探讨子宫内膜异位症类癌行为的论文。首页并不缺少非 AI 报道，缺少的只是看见它们的方式。
