---
title: "Hacker News 首页精选 — 2026年12月4日"
pubDate: 2026-12-04
description: "后量子迁移有了明确的截止日期，OpenAI 的一轮融资陷入停滞，而一家证书颁发机构的私钥竟然就是数字 4。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

截至 13:00 PST，排名前 500 的条目中有 126 篇突破 200 点。其中 96 篇已在过去五期汇总中报道过，页面顶部依然凝固：NSA 公告昨天新增 1,518 点，今天又涨了 62 点。新上榜报道共 30 篇。

今天的数量低于昨天的 171 篇，原因很平淡，但值得明说：`topstories.json` 只容纳 500 条目，一整天的新投稿会把榜单尾部挤出范围。昨天表格中的六行——990 点的《被 Google 封禁》、999 点的 €1 电子邮箱、633 点的 SFO 机场复刻项目——已经完全跌出列表，因此无法再从这个窗口测得其分数。并非它们掉分了，而是统计窗口向前移动了。

今天的主线是：后量子恐慌变成了具体的发布时间表。Chrome 为淘汰 P-256 证书颁发机构划定了死线。Tailscale 上线了混合密钥交换。HAProxy 发布了检测工具。而所有人据以行动的依据，依然只是 LinkedIn 上一句“我不会感到意外”的评论。

## Qwen4-35B-A3B — 950 点

**950 点** · 228 条评论 · [huggingface.co](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [HN 讨论](https://news.ycombinator.com/item?id=50755448)

账面参数如下：总参数量 35B，激活参数 3B，256 个专家（每次路由 8 个加 1 个共享），原生支持 1,048,576-token 上下文，自带视觉编码器，采用 Apache 2.0 协议。架构为混合设计——3 个 Gated DeltaNet（线性注意力）模块接 1 个 Qwen Sparse Attention 模块，如此重复 10 组——并在第 2 层加入 20B 的 n-gram 嵌入以及单层 MTP 头。这套设计直指推理成本：长上下文尾部交给线性注意力处理，真正需要精度的部分再动用稀疏注意力。

接下来是比上述一切都更关键的数字。在 Artificial Analysis 的 Intelligence Index 上，它的得分是 25。Mistral Large 4 是 26。Qwen 自家上一代 flash 模型 Qwen3.8-Flash-Next 是 28。也就是说，按目前唯一公开的跨实验室基准来看，这个新开源模型不如它所替代的旧模型。这算不上丑闻——3B 激活参数本就属于不同的产品定位——但这确实说明，这 950 点冲的不是模型能力。

热度冲的是评论区真正争论的那件事：它塞得下。有用户在单张 RTX 6000 MaxQ 上用 NVFP4 跑视频输入能达到 438 tokens/second，Unsloth 在发布当天就放出了量化权重。另一位用户反馈说，它的文笔更好了，但指令遵循变差了——试了三次才让它真正上传文件，而不是在回复里口头描述一个上传结构。这就是对小型 MoE 的实在评价：快、便宜、顺耳，但在多步意图执行上并不可靠。

更深层的结构性优势在于许可协议。带营收上限的 Apache 2.0 让 Qwen 成了全网微调项目的默认底座，而一个能跑在用户现有硬件上的 35B/3B 模型将继续巩固这一地位。当另一边摆着的是 API 账单时，比自家上一代低 3 分根本不算什么。

## 还没点提交，你的银行就把社会安全号发给了 X — 566 点

**566 点** · 220 条评论 · [melurna.com](https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/) · [HN 讨论](https://news.ycombinator.com/item?id=50759957)

在两个月的时间里，Melurna 测试了美国多家银行和信用社的在线开户申请表，发现其中八家在用户尚未提交表单、仅在输入的过程中，就把表单字段内容发送给了广告平台。研究人员中途放弃未提交的一份申请中，某家银行把名字、姓氏、电子邮箱和社会安全号（SSN）的哈希值发往了 `analytics.twitter.com`。另外七家则发往 `alb.reddit.com`，涉及字段包括电子邮箱、电话、SSN、驾照号码、护照号码以及军人证件号。

如果真有人辩解，说辞无非是“这些值都经过了哈希处理”。这种辩解在两个层面上都毫无价值。首先，SSN 的取值空间大约只有十亿个；在现代 CPU 上把它们全部算一遍哈希只需几分钟，因此 SSN 的哈希值本质上就是多了一道工序的 SSN 原文。其次，也是更糟糕的一点，哈希具有确定性：X 原本就掌握你的电子邮箱地址，只要对自己库里的地址做一次哈希，与银行发来的摘要比对，根本无需反向破解就能把这次访问关联到你的账号。哈希只能对接收方原本不知道的数据起到匿名作用。

这篇报告有两点很显眼。研究人员把技术机制写得一清二楚，对涉事机构却只字不提——评论区不得不靠二手报道才点出 CIT Bank 和 Northwest Bank 的名字。替疏忽大意的一方遮掩，这样的披露只做了一半工作。此外，讨论帖里没人能说清背后的业务逻辑：为什么偏偏接广告平台而不是普通的数据分析供应商，到底是谁在给谁付费。唯一合理的解释是，银行市场部买了套“转化追踪”像素代码，而整条链路里从始至终没人问过一句：银行开户申请表适不适合拿来做输入源。

## AI 是否重新发现了 NSA 2015 年掌握的攻击手段？ — 555 点

**555 点** · 363 条评论 · [an.dywa.ng](https://an.dywa.ng/ecc.html) · [HN 讨论](https://news.ycombinator.com/item?id=50762585)

这是本周阅读量最高的一篇推测文章，而且它确实就是推测。其论点如下：NSA 的公告暗示椭圆曲线密码学而非基于格的后量子方案出现了破绽；NSA 在 2015 年用 CNSA 1.0 取代 Suite B 时，曾把 P-256 从自家批准清单里删去；因此该机构可能早在十年前就知道了 P-256 的弱点却秘而不宣，如今因为某个 LLM 复现了这种攻击而被迫承认。

站得住脚的拼图在于时间点，以及公告明显绕开了 RSA。站不住脚的则是信源。“NSA 自 2015 年起就知情”的唯一引证，是 Alfred Menezes 在 LinkedIn 上发的一条表示“对此不会感到意外”的帖子。评论区替原文补上了核查——有人指出，CNSA 1.0 剔除 P-256，是因为该机构把原有的两级标准合并成了一级，全面向 TOP SECRET 基线（AES-256、P-384、SHA-384）看齐，同时一并移除了 AES-128 和 SHA-256。那是政策调整，不是不打自招。

讨论中最尖锐的反驳是这套假说无法回答的问题：如果 NSA 当真认为 ECC 已破而 RSA 尚可一用，它完全可以向密码学界提议采用 PQC 加 RSA 的混合方案，而不是多年来一味坚持纯 PQC。它并没有这么做，而且那场争论最后它也没赢。

Menezes 勾勒的机制在数学上是真实存在的，并非凭空臆想：复杂度为 `(2^N)^(1/3)` 的攻击足以让国家级行为体攻破 256 位曲线，同时放过 384 位曲线，而且 Bernstein 和 Lange 多年前就发表过具备该复杂度的方案，当时只是因为预计算成本过高而不切实际。所以这套推论在逻辑上自洽。但它终究不是证据，单凭逻辑自洽就拿到 555 点未免分量太重了。

## 最富 0.01% 人口财富占比图表及其统计口径之争 — 527 点

**527 点** · 362 条评论 · [bsky.app](https://bsky.app/profile/steverattner.bsky.social/post/3n3txzafd7s2j) · [HN 讨论](https://news.ycombinator.com/item?id=50761388)

这篇投稿是一条 Bluesky 帖子：Steve Rattner 在 Morning Joe 节目中展示的图表显示，美国最富有的 0.01% 家庭——约 26,000 人——掌握了有记录以来最高比例的美国财富，约占美国家庭总财富的 12.1%。

一张不附带方法论的图表只是一个观点，算不上数据集，评论区也正是按这个标准审视它的。最有用的一条纠正指出：“超过 1929 年”在字面上没错，修辞上却很粗糙，因为该数据序列大约从 1910 年才开始，完全跳过了镀金时代。最切中要害的质疑则是：底层的分配账户忽略了非正规经济，忽略了 Medicare 和 SNAP 等实物转移支付，也没有扣除累进税，这些因素合起来都会把顶端拉得更高、把底端压得更平。而那场老生常谈的口径之争——该序列如何处理 1986 年《税收改革法案》——也绝非细枝末节，因为它恰好落在整个时间序列的正中间。

这些质疑都不足以证明图表本身有错。反过来，最少人关注的一个平淡事实是：在同一套美联储数据序列中，最富有的 1% 持有约 32.5% 的家庭财富，同样处于历史最高点。如果你想让关于不平等的论点经得起怀疑者的盘问，请直接引用公开方法论的数据序列，别用电视新闻节目上的配图。

## Google 的 C$76K 账单与迟到十小时的告警 — 508 点

**508 点** · 299 条评论 · [reddit.com](https://www.reddit.com/r/googlecloud/comments/1yazk1p/google_sent_me_to_collections_20min_vertex_ai/) · [HN 讨论](https://news.ycombinator.com/item?id=50760520)

这是 r/googlecloud 上的一篇 Reddit 帖子，所有数字都在帖子里写明了。作者于 9 月 28 日在 Vertex AI 上通宵运行了一个 Gemini 2.5 Flash 任务。Google 自家的费用异常文档承诺，在支出开始攀升后 20 到 40 分钟内发出早期信号告警。作者收到的告警迟到了 9 小时 42 分钟，到那时已花掉 C$49,000。设定的 C$286 预算告警在达到 50%、80% 或 100% 时从未触发。作者最终是通过信用卡被拒才发现异常的。控制台当时显示欠费 C$0。作者出于善意先付了 C$8,600，随后眼睁睁看着所有任务都已停止、账单金额却仍在上涨，如今欠款 C$63,896，账号被暂停，Google 催收部门也已介入。

真正切中要害的评论并不只是情绪宣泄：GCP 在 2026 年 10 月 30 日才将硬性支出上限（hard spend caps）全面推向正式版，覆盖范围包括 Vertex。也就是说，原本能阻止这场事故的功能不仅存在，而且恰好在事发一个月后才上线，Google 文档里自己也承认普通预算告警会延迟数小时。这里的教训不是“记得设预算告警”。而是告警属于监控，上限才属于控制——每家云厂商过去十年都在把前者包装成后者卖给用户。

讨论帖里的质疑也值得一记：几位评论者指出原帖读起来像是 LLM 写的，讲述 LLM 天价账单的故事却用这种文风显得颇为讽刺。还有人点出了真正解释行业动向的不对称性——花在自有 GPU 上的资本开支不会自己失控狂飙，这也正是大家突然纷纷回头买硬件的原因之一。

## Tailscale 正式上线后量子密钥交换 — 498 点

**498 点** · 95 条评论 · [tailscale.com](https://tailscale.com/blog/pqc-key-exchange) · [HN 讨论](https://news.ycombinator.com/item?id=50750276)

v1.106 为基于 WireGuard 衍生的握手协议加入了混合后量子密钥交换，这是大多数读者日常真正在用的产品里首次落地该特性。文章对适用边界的交代一反厂商博文的常态，相当坦诚：临时密钥交换获得了抗量子能力，Noise 握手的其余安全属性则没有。

Thomas Ptacek 在评论区的总结值得保留：你获得的是抗量子的临时密钥交换，这一交换在理论上仍可能遭遇中间人攻击（MITM），但 MITM 并不在这轮迁移所针对的威胁模型之内——这轮迁移防的是“先截获、后解密”。这是一个精准而克制的界定，也正是应该做出的界定。

讨论帖还有两点补充。Tailscale 自家博客默认把访客纳入分析和广告追踪，且 Cookie 横幅上没有任何操作按钮——在一家主打隐私的工具公司身上看到这点，不少人觉得有些滑稽。另外，如果你以为自己的客户端已经自动更新了，最好检查一下：有人发现自己的 Windows 安装包还停在 v1.104。

## NixOS 26.11 "Zokor" — 485 点

**485 点** · 230 条评论 · [nixos.org](https://nixos.org/blog/announcements/2026/nixos-2611/) · [HN 讨论](https://news.ycombinator.com/item?id=50751083)

这是一则常规发布公告，更新日志之外唯一值得标出的是支持周期。26.11 将获得为期七个月的缺陷修复和安全更新，截至 2027-06-30。26.05 "Yarara" 现已进入弃用状态，并将于 2026-12-31 停止接收安全更新。

对于拿来跑服务器的发行版来说，七个月实在不算长。Nix 的机制确实让升级比大多数系统更容易掌控——配置即文本，回滚只需切回上一个 generation——但这也意味着手里还有机器跑在 26.05 上的人只剩四周时间迁移。如果你就是管那台机器的人，这就是你十二月的待办事项。

## Chrome 将于 2027 年 3 月 15 日起停止信任 P-256 证书颁发机构 — 476 点

**476 点** · 264 条评论 · [blog.google](https://blog.google/security/keeping-https-connections-safe-in-chrome/) · [HN 讨论](https://news.ycombinator.com/item?id=50756729)

当天影响最深远的一篇文章标题叫《保持 Chrome 中的 HTTPS 连接安全》（Keeping HTTPS Connections Safe in Chrome），正因为名字太像公关稿才容易被略过。核心内容埋在第三段：自 2027 年 3 月 15 日起，Chrome 拟停止信任使用 ECDSA P-256 的 CA 密钥。任何证书链中包含 P-256 CA 密钥的站点，都必须向不使用该密钥的 CA（理想情况下为符合 CNSA 1.0 规范的 CA）重新签发证书。该日期过后，仍链接至 P-256 CA 的站点将触发整页拦截警告。

这涉及的是信任锚层，而不是密钥交换层，而评论区半数人恰恰把这两者弄混了——有人追问为什么 ML-KEM 这种密钥交换（KEX）算法会要求重签证书。它并不会。真正被移除的是信任链中作为签名算法的 P-256，这属于证书问题，解决办法是换新证书。Chrome 提出的另一项要求——部署混合算法 X25519MLKEM768——属于 KEX 部分，完全不需要动证书。

结合 Bruce Schneier 当天写下的短评——“刚从可靠消息源听说 ECC P-256 已被攻破”——来读，这就是整个行业不再坐等论文出炉的转折点。一家浏览器厂商正依据一份未点明具体算法的公告和一条传闻，要求全球每一家 CA 在 100 天倒计时内完成重签。这个决定或许完全正确，但目前还没有任何人公开过支持这一决定的证据。

其中内在的自相矛盾也值得点破：被推荐的混合方案 X25519MLKEM768，其经典加密部分依然在使用 X25519——同样是一条椭圆曲线。讨论帖里没人能解释，为什么浏览器厂商的共识落在了这里，而不是像 SecP384r1MLKEM1024 这样的方案（目前没有任何浏览器支持它）。如果出问题的单单是 P-256，这套立场还算前后一致；如果出问题的是整个“ECC”，那就不自洽了。

## 避免出丑正变得越来越昂贵 — 399 点

**399 点** · 236 条评论 · [tornikeo.com](https://tornikeo.com/avoiding-embarrassment/) · [HN 讨论](https://news.ycombinator.com/item?id=50757548)

这篇文章源于 X 上 @aporia9n 的一条帖子，后者提出：高智力群体的历史特权之一，就是不必向任何人推销任何东西、不必拿自己的资本冒险、也不必在公众面前显得愚蠢，就能获得体面的收入。作者在此基础上进一步延伸：从大学直通办公室白领岗位的整套路径，图的不只是安稳舒适，更是将自己与“被拒绝”隔离开来。

这一论点如果说得再实在些，核心其实是风险承受能力，评论区也正是这么指出的。多位评论者提到，“尴尬（出丑）”在其中起的作用远没有副标题宣称的那么大——去装石膏板墙并不丢人，真正被重新定价的变量，是承受财务不确定性与正面冲突的意愿。有人直指整套立论火候未到，确实如此。

但文章底层的观察在批评声中依然立得住。AI 最擅长的恰恰是那些工作内容高度可读写、产出形式为文本、且失败后果只是交出一份烂文档而非毁掉一个季度业绩的岗位。而当年人们选择这些岗位，正是因为它们不需要直面市场风险。过去享有的特权并不是聪明才智，而是“永远不必验证是否有人愿意直接为你买单”的退路。

## 在单张 RTX 4090 上运行 748B 模型 — 393 点

**393 点** · 101 条评论 · [axel-labs.com](https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090) · [HN 讨论](https://news.ycombinator.com/item?id=50751970)

Axel Labs 在一台仅配备单张 RTX 4090 和一颗 EPYC 9534 处理器的机器上，以未经修改的发布原始精度（FP8 加 MXFP4）跑通了包含全部 7480 亿参数的 DeepSeek-V4.1-Flash。体积达 510.3 GB 的模型权重完全驻留在 468.1 GiB 主机内存中，零交换分区（swap）占用。RTX 4090 显存占用为 22.7 / 24 GB；机箱内其余三张 GPU 均处于闲置状态，各自仅占 1 MiB。输出表现：91.6 秒生成 6,862 tokens 的动态 SVG，解码阶段吞吐为 78.76 tokens/s，首 token 延迟 4.5 秒。

演示本身货真价实，问题出在叙事包装上。评论区一句话点破实质：“一张 RTX 4090 加上价值约 ~$20k 的内存。”在每秒 78 tokens 的速度下，这并不是一个消费级推理的故事，而是一个把 GPU 当作高速草稿纸（scratchpad）的存储层级故事。评论区另一位用户报告称，在正经的多 GPU 平台上能跑出 300 tokens/s，这倒符合正常预期。

不过这波高赞依然实至名归，因为工程实现本身很有意思：发布原始精度下的 748B 参数、未做二次量化、通过清单的 SHA-256 校验，并且装进了一台普通人买得到的单机里。演进方向非常明确：瓶颈正从计算芯片转向内存带宽及其调度软件——而这是一个多得多的人有财力去攻克的瓶颈。

## 生成式 AI 之后的智力债务 — 364 点

**364 点** · 287 条评论 · [noemamag.com](https://www.noemamag.com/intellectual-debt-after-generative-ai/) · [HN 讨论](https://news.ycombinator.com/item?id=50757517)

James O'Sullivan 沿用了 Ward Cunningham 1992 年提出的“债务”隐喻，并将其推演到代码之外。Cunningham 当年真正的论断——人们经常记错这一点——是指你欠下的是“理解”：你先交付初版代码，相当于借用了尚未建立的认知，随后通过把习得的经验重构回代码库来偿还这笔债。O'Sullivan 提出的问题是：当一个组织彻底停止培养专业能力时，这笔债由谁来还？

这是今天榜上唯一一篇把 AI 视为需要摊销的负债、而非只管接入的能力的文章，而真正的证据都在评论区里。一位工程师讲到自己驳回了第一份由 AI 编写的 PR，原因不在于工具本身，而在于提交者概括不出这段改动究竟做了什么——团队的铁律是：解释不清的改动就维护不了，维护不了就不准合并。另一位评论者说：“用上智能体编程（agentic coding）后，我能实时感受到自己的大脑正在萎缩。”还有人补充：最先退化的是判断力和品味，因为在模型给出答案之前，你已经不再先去勾勒自己想要的大致轮廓了。

讨论中最有力也最令人不安的反驳是：既然由智能体来维护代码，那或许就由智能体来还这笔债。这套逻辑在智能体下线、厂商更换模型或系统以当前模型无法诊断的方式崩溃之前都成立。能无限展期的债务算不上债务——直到放贷方突然消失的那一天。

## macOS 27.3 要求用户绕过系统保护 — 354 点

**354 点** · 255 条评论 · [wojciechkulik.pl](https://wojciechkulik.pl/blog/macos-27-3-new-accessibility-permission-warning-is-beyond-ridiculous/) · [HN 讨论](https://news.ycombinator.com/item?id=50752861)

过去被称为“辅助功能（Accessibility）”的权限已经被改名两次：在 27.0 中改为“设备控制与数据访问（Device Control and Data Access）”，如今在 27.3 中又改为“系统与应用保护覆盖（System & App Protection Override）”，表述倒是准确，听起来却活像恶意软件警报。Wojciech Kulik 抱怨的是授权流程——为了这一个权限，用户必须走完跨多个页面的多步确认，而 Alfred、Raycast、Rectangle、Magnet、Bartender 以及绝大多数效率用户的核心工具链离开它根本无法运行。

这条讨论罕见地保持了正反均衡，而这种均衡本身就是结论所在。为弹窗辩护的人说得没错：它如实描述了该权限实际授予的能力，从未深究过的普通用户也确实应当被告知，完全磁盘访问权限足以让应用在你已登录的网站上代为操作。批评它的人同样有理：这一局面完全是 Apple 从未提供更细粒度 API 所致，导致一个只想挪动窗口的应用，在理论上不得不申请控制一切的权限。还有评论指出，这个弹窗之所以出现，部分原因正是 AI 智能体开始读取用户的聊天信息并向外部汇报。

两方面的批评都成立。Apple 正在把自家 API 设计欠下的技术债，作为用户体验税转嫁给用户，而且偏偏选在“向应用授予宽泛控制权比这套权限设计之初危险得多”的节点上。这种烦琐是现有权限模型必须付出的代价，而真正需要替换掉的，正是这个模型本身。

## OpenAI 的融资轮次与市场抛售 — 349 和 227 点

**349 点** · 315 条评论 · [futurism.com](https://futurism.com/artificial-intelligence/openai-financial-trouble) · [HN 讨论](https://news.ycombinator.com/item?id=50756365)

**227 点** · 133 条评论 · [theguardian.com](https://www.theguardian.com/technology/2026/dec/04/openai-missing-revenue-targets-tech-sell-off) · [HN 讨论](https://news.ycombinator.com/item?id=50760716)

同一天，同一家公司，两篇报道。《金融时报》（Financial Times）报道称，OpenAI 在将融资目标从 $30 billion 下调至 $20 billion 后，依然迟迟未能完成交割，该轮估值原本计划突破 $1.4 trillion。报道称投资方对其财务不透明度和烧钱速度感到不满。文中给出的对比相当残酷：Anthropic 在 IPO 中以 $1.5 trillion 的估值募得 $81 billion，尽管同样低于预期。一位同时投资了两家公司的投资人对《金融时报》表示：“Anthropic 上市最大的输家就是 OpenAI。”

紧接着，《卫报》（Guardian）援引《华尔街日报》（WSJ）的报道称：OpenAI 未能达成内部营收目标，自 9 月以来销售增长乏力，主要原因是 GPT-6.2 首发表现疲软，并引发了科技股抛售。

“引发抛售”的叙事理所当然遭到了质疑。当天早间出炉的 11 月就业报告意外糟糕，大盘随之跌去约 1.3%；把指数波动归因于一家未上市公司的传闻营收，前提是得无视同一天发布的宏观经济数据。融资受阻本身就足够说明问题，根本用不着拿大盘来凑论据。

本周真正发生变化的是，两家头部实验室如今拥有了无法横向比较的价格发现机制。一家有了公开股价，另一家只有私募传闻估值和迟迟无法交割的一轮融资。当有投资人将当下情绪形容为“泡沫里的气正在漏出来”时，关键词是“气”，而不是“泡沫”——眼下并没有什么彻底崩裂，只是边际买家停止进场了。

## eMudhra 的私钥竟然是数字 4 — 322 点

**322 点** · 62 条评论 · [blog.hboeck.de](https://blog.hboeck.de/archives/910-How-I-almost-found-the-eMudhra-d4-Private-Key.html) · [HN 讨论](https://news.ycombinator.com/item?id=50758376)

撇开量子猜测不谈，今天榜上还有一宗货真价实、有据可查的证书颁发机构沦陷事件，而它的起因比什么数学突破低级得多。eMudhra 多张签发证书的 ECDSA 私钥居然是极小的整数。其中一张字面意义上就是 `d = 4`，其余几张也都能塞进单个字节里。

受影响的共有八个下级 CA，Chrome 根证书项目（Chrome Root Program）已发布回应。ECDSA 私钥本质上是一个标量；如果这个标量小到一猜即中，曲线本身的强度便毫无意义——你不需要任何密码学攻击，只需要一个循环语句。

这篇博文出自专门用于扫描弱密钥的工具 `badkeys` 的作者之手，算得上一份自省书：他的工具差点就扫到了这一批，但终究漏了过去。他复盘了这次擦肩而过，因为教训正藏在这里。针对这类故障的扫描基础设施早已存在，且运行成本极低；失效的是覆盖范围，而不是检测思路。

这恰好为整周的新闻提供了正确的参照系。密码分析的传闻尚未证实，尽管牵连可能极其庞大；而密钥生成事故已经坐实、已经修复，起因只是一家证书颁发机构连自己生成的密钥都懒得校验一下。如果你想知道信任体系究竟是在哪里崩坏的，不妨从 d=4 这一头看起。

## 为什么我们的工作时间没有变短？ — 321 点

**321 点** · 454 条评论 · [teodordermendzhiev.com](https://teodordermendzhiev.com/writing/why-arent-we-working-less/) · [HN 讨论](https://news.ycombinator.com/item?id=50760374)

图表显示：以 100 为基数，自 1979 年以来，美国生产率上升了 88%，平均薪酬上升了 57%，而实际周薪中位数仅上升了 13%。再看更长周期的数据：年均工作时长从 1870 年的约 3,000 小时降至 1970 年的 1,931 小时，此后美国便停止将生产率红利折算成闲暇时间，而英国、法国、德国和荷兰仍在继续这一进程。

文章的论点是，这个百年承诺兑现了一个世纪，随后有一个国家中途退出了。评论区最精彩的回答都聚焦于机制而非道德：竞争会吞噬闲暇——每周工作 10 小时的公司在竞争中会被每周工作 40 小时的公司淘汰。制度决定了折算比率——丹麦保持每周 37 小时工作制配合高税收，并且接受这一权衡。而均值曲线与中位数曲线之间的剪刀差才是真正的核心，多位评论者在作者点明之前就已经看出来了：增长并没有停止，只是不再流向处于中位数水平的劳动者。

在 454 条评论中，最被低估的一个观点指出，这背后既有政策因素，也有商学院因素：有研究发现，拥有 MBA 学位的管理者倾向于向员工支付更低的薪酬。无论具体机制如何，对这张图表最诚实的解读都指向分配问题。生产率并没有停滞，停滞的是生产率向薪酬的转化率，而且这种停滞精准地发生在特定的时间和地点。

## 黄仁勋的参议院听证会之行 — 291 点

**291 点** · 916 条评论 · [politico.com](https://www.politico.com/news/2026/12/03/jensen-huang-senate-testimony-01192031) · [HN 讨论](https://news.ycombinator.com/item?id=50753804)

Politico 自家的原标题是《黄仁勋在参议院彻底演砸》（Jensen Huang bombs in the Senate），Jasper Goodman 在报道中指出，这位 Nvidia CEO 在参议院银行委员会作证时的表现几乎招致了跨党派一致愤怒，令人质疑他是否还有能力继续领导一家被政策制定者视为关键基础设施的企业。HN 投稿者把标题改成了“黄仁勋的强硬（defiant）姿态”，而那 916 条评论里有相当一部分都在争论“defiant”这个用词是否妥当。

两位看完了整场听证会的评论者都否定了“强硬”一说。其中一位称他完全没有做好准备，董事会应当采取行动；另一位则将其解读为精于算计的冷处理——无论是嘲讽还是吹捧都面不改色，只管熬过这场质询。第三位则直接质问投稿者为什么不沿用原文标题。当三条热评都在讨论叙事框架时，框架本身就成了新闻：一场实质内容争议大到双方都能各自挑选形容词来贴标签的听证会。

就评论区能梳理出的实质焦点而言，核心仍是 Nvidia 的中国业务，以及公司对于硬件流向受限买家一事究竟知情多少。这是一个悬而未决的法律问题，讨论区显然不是得出定论的地方——多条评论只是披着新闻外衣的猜测，其中一条还附上了指控芯片走私活动的 Mastodon 串贴链接；那只是一项指控，原文也仅将其作为指控引用，不应被当作任何超越指控性质的实锤。

## 其余上榜新报道

- **男子把自己的 1994 年款 Jeep Cherokee 接入了 ChatGPT**（[271 点](https://news.ycombinator.com/item?id=50736151)，149 条评论）——先让 LLM 总结了一本 348 页的原厂线束手册，再用一块 ESP32 和多块继电器板跨接了 44 根线束。控制范围涵盖车窗、后视镜、灯光、点火、空调暖通与定速巡航，外加蓝牙近距自动化触发。同一名车主此前还曾借助 Claude 让这辆老吉普通过了加州尾气排放检测。
- **Got PQC?**（[266 点](https://news.ycombinator.com/item?id=50759568)，142 条评论）——HAProxy 推出的域名检测工具，用于检查你的服务端点是否支持协商后量子密钥交换，限流策略为每个域名每 30 分钟检测一次。这是本周最实用的产出物：它把一份抽象的安全公告转化成了明确的“是/否”判定。
- **Show HN: ArchLang**（[264 点](https://news.ycombinator.com/item?id=50706368)，68 条评论）——把建筑平面图当作源代码来写，编译输出带尺寸标注的 SVG、DXF 和 PDF，并附带一个能向模型指出几何错误的 linter。演示示例用 64 行代码渲染出总面积 45.05 m² 的三个房间。有意思的设计选择在于 intent-JSON 校验门控：先把设计需求写成结构化数据，再据此校验平面图是否合规。
- **没有线程的操作系统：Actor 模型**（[258 点](https://news.ycombinator.com/item?id=50758542)，138 条评论）——DbgOS 是一个用 Rust 编写的业余爱好操作系统，采用 Hewitt 1973 年提出的 Actor 模型替代线程。评论区把 Hewitt / Hoare / Armstrong 的圆桌对谈列为必看资料，同时提出了显而易见的质疑：单向消息确实非阻塞，但也正因如此表达力不够强，所以现实中的每一个 Actor 系统最终都会重新发明一遍请求/响应机制。
- **Redmond 警方悄然搭建 AI 监控网络**（[257 点](https://news.ycombinator.com/item?id=50752383)，236 条评论）——在 Axon 的 Fusus 平台上接入了 115 个具备自动车牌识别（ALPR）与 AI 检索能力的摄像头，并在 2025 年 10 月前启用了一个实时信息中心，而警察局长在公开听证会上对此只字未提。评论区抛出的政策追问正中要害：如果这套系统是为了应对眼前的即时公共安全事件，为什么操作员在没有搜查令的情况下可以无时间上限地回溯检索历史记录？
- **CleanYourTV**（[256 点](https://news.ycombinator.com/item?id=50762368)，106 条评论）——六周收获 62,800 颗星，无需 root、不卸载任何系统组件、一条命令即可还原。评论区给出了两条有益的纠正：自 2021 年起就有人用 ADB 加 FLauncher 做过同样的事，因此新意在于打包封装而非技术本身；此外，让编程智能体代为配置可能会触发智能体自身的安全护栏，尽管普通的 ADB 命令本身并不会。
- **发布 S3 Wormhole**（[250 点](https://news.ycombinator.com/item?id=50736311)，67 条评论）——Colin Percival 提出的省钱技巧：利用同一区域内 S3 到 EC2 流量免费的特性，借道 S3 中转以削减跨可用区（cross-AZ）传输费用。评论者指出 Warpstream 此前在 Kafka 上就已经落地过同样的思路，而 AWS 的跨可用区定价顶住了多年的内部压力至今未改，可见这门生意的利润率有多高。
- **HN 招聘趋势分析**（[235 点](https://news.ycombinator.com/item?id=50762554)，146 条评论）——一张统计 Who's Hiring 月度活跃度的趋势图，拐点落在 2022 年底。看 12 月的数据需要打个折扣：本期帖子才发布 2.5 天，一位评论者分析指出，10 月共有 660 条评论，其中头三天只出现了 449 条。更站得住脚的解读是，这张图反映的既是 AI 的冲击，也是零利率时代（ZIRP）的终结。
- **将人类思维信号注入 Qwen**（[233 点](https://news.ycombinator.com/item?id=50745210)，127 条评论）——一个小型适配器将公开脑电记录映射进 Qwen 的第 18 层，随后模型就能输出受试者仅在脑海中默念的句子。该方案需要植入电极和受试者主动配合，因此在非自愿场景下完全无效。最到位的一条质疑指出：这个适配器本来就是为了生成能触发预期输出的隐空间表征而训练出来的，与其说是“读心”，不如说是“解码一组训练过的信号特征”。
- **Ask HN: 谁在招聘？（2026 年 12 月）**（[231 点](https://news.ycombinator.com/item?id=50716606)，268 条评论）——每月一期的常规帖，依然是互联网上信噪比最高的求职招聘板。
- **所有软件都很烂（2007）**（[213 点](https://news.ycombinator.com/item?id=50745164)，261 条评论）——cat-v 的经典吐槽合集再次翻红。情绪共鸣很真实，分类逻辑却经不起推敲：“危害较小的替代方案”一栏把 JSON 和 `ndb(6)` 摆在一起，还指望读者当真。
- **Claude 中的个人财务功能**（[201 点](https://news.ycombinator.com/item?id=50754549)，198 条评论）——只读式银行账户与银行卡连接功能，面向美国地区 Pro、Max 和 Ultra 用户开启公测。没有广告，没有赞助推荐，也没有 Anthropic 联名信用卡。评论区给出的替代方案比这个产品本身更好：用 Beancount 做纯文本记账，让模型只负责编写解析脚本和查询语句，从头到尾绝不接触未脱敏的真实账本。

## 仍在榜上的热门报道

| 报道标题 | 上期记录 | 12月4日 |
| --- | --- | --- |
| [NSA advises immediate transition to post-quantum cryptography](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation) | 2,690 (12-03) | 2,752 (+62) |
| [Warren Buffett has died](https://www.cnbc.com/2026/12/01/warren-buffett-dies-at-age-96.html) | 2,102 (12-03) | 2,110 (+8) |
| [Amazon Ergo: A fast, cost-effective open-weights model](https://www.aboutamazon.com/amazon-ergo) | 1,812 (12-03) | 1,824 (+12) |
| [I wish we'd stop talking about how we're going to cure cancer](https://www.science.org/content/blog-post/stop-it-just-stop-it) | 1,185 (12-03) | 1,285 (+100) |
| [What to Make of the NSA Advisory](https://words.filippo.io/nsa-advisory) | 1,107 (12-03) | 1,146 (+39) |
| [People report Claude sabotages any ML-related projects/tasks](https://www.reddit.com/r/ClaudeCode/comments/1y73h5x/claude_isnt_just_refusing_ml_work_anymore_people) | 1,112 (12-02) | 1,121 (+9) |
| [Don't Trust People Who Talk Like This](https://www.honest-broker.com/p/dont-trust-people-who-talk-like-this) | 1,049 (12-03) | 1,080 (+31) |
| [Rex is now available to everyone](https://www.superlogical.com/updates/rex-available-to-everyone) | 392 (12-03) | 1,052 (+660) |
| [Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html) | 977 (12-03) | 992 (+15) |
| [Prelude 9B open European model](https://openeurollm.eu/blog/prelude-announcement) | 484 (12-03) | 957 (+473) |
| [Nvdriver is a clean-room, open-source Rust Linux kernel driver for Nvidia GPUs](https://github.com/QuixiAI/nvdriver) | 945 (12-02) | 951 (+6) |
| [Cloudflare will be fully post-quantum in 2027](https://blog.cloudflare.com/project-quantum-leap) | 661 (12-03) | 907 (+246) |
| [Anthropic and OpenAI should release their secret internal models](https://www.dwarkesh.com/p/no-internal-external-gap) | 839 (12-03) | 874 (+35) |
| [Initial Assessment of Anthropic's Findings on Lattice Cryptography](https://cirg.org/statements/1) | 807 (12-02) | 813 (+6) |
| [How far behind are open-weight models?](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) | 352 (12-03) | 793 (+441) |
| [Cryptopocalypse](https://www.argmin.net/p/cryptopocalypse) | 774 (12-03) | 779 (+5) |
| [Michael Caine has died](https://deadline.com/2026/12/michael-caine-dead-2-1237237066) | 754 (12-03) | 757 (+3) |
| [Advent of Code 2026](https://adventofcode.com) | 729 (12-03) | 735 (+6) |
| [Ty 1.0: Fast Python type checker and language server](https://astral.sh/blog/ty-1.0) | 722 (12-03) | 729 (+7) |
| [Best Buy putting 4K UHD discs back on store shelves](https://www.mediaplaynews.com/the-odyssey-was-not-a-one-off-best-buy-putting-4k-uhd-discs-back-on-store-shelves) | 705 (12-02) | 714 (+9) |
| [The end of freelance web development](https://marcarea.com/weblog/2026/11/04/ai-and-me) | 609 (12-03) | 624 (+15) |
| [Philip Emanuel Weidmann has died](https://www.reddit.com/r/LocalLLaMA/comments/1y9gsrf/philip_emanuel_weidmann_developer_of_heretic) | 604 (12-02) | 611 (+7) |
| [CrowdGPT – A Collaboratively Trained AI](https://www.crowdgpt.net) | 595 (12-02) | 598 (+3) |
| [CellGemma – Model built to help accelerate discovery of new cancer therapies](https://deepmind.google/models/gemma/cellgemma) | 574 (12-03) | 580 (+6) |
| [Nvidia partners with SpaceX to launch datacenters into space](https://www.nextplatform.com/compute/2026/12/02/nvidia-partners-with-spacex-to-launch-datacenters-into-space/5313880) | 551 (12-03) | 565 (+14) |
| [Cryptanalytic result from Anthropic: paper title leaked](https://scottaaronson.blog/?p=10405) | 559 (12-02) | 564 (+5) |
| [Hetzner Inference API](https://www.hetzner.com/ai/inference-api) | 556 (12-02) | 563 (+7) |
| [MiniMax-M4, an open-weight, natively multimodal Mixture-of-Experts model](https://github.com/MiniMax-AI/MiniMax-M4) | 325 (12-03) | 558 (+233) |
| [We Must Pace the Frontier, Part 2](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) | 543 (12-01) | 553 (+10) |
| [A fictional, and simplified, account of an AI-enabled attack](https://ai-killchain.airwars.org) | 524 (12-03) | 546 (+22) |
| [Goals don't work. Rely on your values](https://adam.ci/train/goals-do-not-work) | 545 (12-03) | 546 (+1) |
| [Bayer's 'Feed a Bee' campaign was used to fight bee protections](https://www.grilled.media/feed-a-bee) | 445 (12-03) | 537 (+92) |
| [I built an LLM where Gemini 4 wrote the initial weights as code](https://weights-as-code.pages.dev) | 528 (12-01) | 534 (+6) |
| [Bob's Company](https://lucumr.pocoo.org/2026/11/28/bob) | 509 (12-02) | 516 (+7) |
| [Anthropic suspended us in the busiest week of the year](https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year) | 506 (12-03) | 510 (+4) |
| [Objections to "AI"](https://eugenrochko.com/robots) | 489 (12-03) | 497 (+8) |
| [Roc version 0.1.0, eight years in the making](https://rtfeldman.com/roc-0.1.0) | 477 (12-01) | 485 (+8) |
| [Code-driven AI illustrations are more useful than images from image models](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations) | 460 (12-03) | 470 (+10) |
| [Laravel for COBOL](https://github.com/pihedy/laravel-cobol) | 301 (12-03) | 469 (+168) |
| [Joint statement on transition to post-quantum cryptography](https://openai.com/index/joint-statement-post-quantum-cryptography) | 455 (12-03) | 469 (+14) |
| [Claude 5-minute prompt cache vs GPT 30-minute cache](https://www.requesty.ai/blog/claude-5-minute-prompt-cache) | 453 (12-02) | 462 (+9) |
| [A Visual Guide to Agent Harnesses](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses) | 448 (12-02) | 456 (+8) |
| [The bitter lesson ate your AI factory](https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory) | 412 (12-03) | 441 (+29) |

值得一提的涨分条目：Rex 在向所有人开放候补名单后从 392 点升至 1,052 点——一个以服务端架构构建的终端，这类架构决策往往需要一年才见回报，却能在某一天突然让人觉得理所应当。Prelude 9B 分数翻倍，从 484 点涨到 957 点，这热度超出了模型本身的水准，但对于一个真正开放、连检查点和训练日志一并放出的欧洲开源版本来说，倒也在情理之中。Raschka 分析开放权重差距的文章从 352 点涨至 793 点。MiniMax M4 凭着 README 里一句“我们将很快发布权重”就净增 233 点。Cloudflare 的量子迁移计划一天涨了 246 点，因为它现在终于有了一个可以拿来横向对标的时间表。

## 主线脉络

本周发生了三件事，而它们彼此之间并不怎么自洽。

**密码学议题在没有任何公开实证的前提下，直接从分析阶段跳进了采购与部署阶段。** Chrome 划定了日期。Tailscale 正式上线。Cloudflare 做出承诺。HAProxy 放出了检测器。与此同时，整条因果链却架在一份未点明具体算法的公告、LinkedIn 上一句“我不会感到意外”，以及一条由 Bruce Schneier 复述并明确附注“我不了解细节”的 Bluesky 周边传闻链之上。现实中的信息安全本来就是这么运转的——你必须在论文落地前动手，因为等待的代价是以被截获的流量来计量的——而这也正是为什么一条拿到 2,752 点的报道没有任何读者能够独立审计。本周唯一有案可查的 ECC 故障，是一家把私钥设成 `4` 的 CA。两件事同时成立：迁移大概率是对的，而当下的推理依据纯粹靠直觉氛围。

**AI 的资金故事变成了信贷故事，而真正关上的是信贷窗口。** OpenAI 削减了融资规模依然难以交割；Anthropic 按一个自己并不满意的估值完成了 IPO；Nvidia CEO 在参议院委员会挨了一下午训斥；一个爱好者网站统计的招聘帖子指数在 2022 年底——也就是廉价资金退潮时——就已经出现了同样的拐点。本周真正耐人寻味的话不是“泡沫要破了”，而是：token 需求可以继续攀升，同时营收却不及预期，而且这两个事实还能共存好一阵子——因为买家同时就是卖家。

**本周所有真正有用的产出物，归根结底都围绕成本与控制。** Qwen4-35B-A3B 能力不如上一代，却依然会被下载上百万次，因为它能跑在人们手头现有的硬件上。在单张 GPU 上跑 748B 的 DeepSeek-V4.1-Flash 是一场内存带宽特技，真正关键的数字是 468 GiB，而不是每秒 78 tokens。迟到十小时才响起的预算告警，是一堂价值 $76,000 的课，教会你什么叫“监控”与“硬性上限”的区别。把你的 SSN 实时发给追踪像素的银行网页表单，则是同一堂课的另一种写法。

难得有这么一天，首页上那些争论 AI 究竟被高估还是低估的文章成了最乏味的内容。一年后依然重要的每一件事，讲的都是账单、上限或死线。
