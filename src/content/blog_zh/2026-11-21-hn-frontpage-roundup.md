---
title: "Hacker News 首页精选 — 2026年11月21日"
pubDate: 2026-11-21
description: "Lean 与 Mathlib 社区认证了一段无人通读的 1700 万行黎曼猜想证明，纳斯达克抹去 2026 年全年涨幅，一个 26.4B 参数的循环模型可在笔记本电脑上运行，以及一个需要 1.5 GB 输入才会触发的 OpenSSL 9.8 漏洞。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

今天对全部 500 个排名 ID 的完整扫描中，共有 163 篇报道突破 200 点，其中 42 篇未出现在过去四晚的盘点中。其余报道附于文末表格，并标注了其上次记录分数的日期。今天榜单异常凝滞：首页前列几乎纹丝不动，少数名次变动也多在个位数。

唯一的例外是黎曼猜想。昨天它还只是一份 PDF 和一篇博文。今天，Lean 与 Mathlib 社区发表联合声明认证该证明正确，陶哲轩（Terry Tao）按可消化程度对三项结果排了序，而 Scott Aaronson 则注意到，这些“随机鹦鹉”刚刚完成了他在 2021 年因断言它们做不到而遭群嘲的事。从宣称成果、形式化验证到公开认证，全部在 48 小时内完成——这一流程前所未有。数学界从未有过如此迅速的同行评审路径，也从未出现过一项被认证为真、却没有任何人类从头到尾读完其证明的定理。

## Lean 与 Mathlib 社区认证 Alpöge 的证明 — 630 点

**630 点** · 492 条评论 · [leanprover-community.github.io](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) · [HN 讨论](https://news.ycombinator.com/item?id=50589618)

这份联合声明由 Lean 与 Mathlib 社区发布，并获 Lean FRO 和 Mathlib Initiative 背书。声明称：2026 年 11 月 20 日，Levent Alpöge 将一份黎曼猜想（Riemann Hypothesis）的证明以包含 1700 万行代码的 Lean 库形式发布，“我们完全确信 Alpöge 对黎曼猜想的证明是正确的。”

真正值得注意的是其验证方法。他们核查了四项内容，明确对应 Xena 在 11 月 12 日博文中界定的“在 Lean 中经过检验”的四条标准：其一，RH 的命题采用 Mathlib 自身的 `RiemannHypothesis`，并已由数论学者审定；其二，代码库可正常编译——数十人复现了完全一致的原始证明导出结果；其三，该定理确实证明了上述命题，这一点由两个独立的比对工具 `comparator` 和 `con-leche --compare` 确认；其四，导出的证明已由多个内核重新检验，包括 Lean 官方内核、`con-leche` 和 `con-ron`。

相比多数 Lean 相关公告实际上只提供的“能编译，故为真”，这份核查清单要诚实得多。编译通过只能说明你证明了*某样东西*；比对步骤才能证明你证明的正是你所指明的那个命题。

保留之处在于体量。参与其中的人没有谁声称自己理解这段论证。陶哲轩同日发表的博文指出，跟进这项工作最合适的去处是一个 Lean Zulip 讨论串，大家在那里仍在尝试*提取证明策略*。一段 1700 万行的证明已被机器认证为正确，却依然无人读过。对数学而言，这是一种真正意义上的新状态，而社区声明中“完全确信”的措辞，是叠加在机器检验之上的社会性判断，而非对机器检验的替代。

## 陶哲轩按可消化程度排序当日三项成果 — 525 点

**525 点** · 231 条评论 · [terrytao.wordpress.com](https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/) · [HN 讨论](https://news.ycombinator.com/item?id=50578358)
**311 点** · 99 条评论 · [github.com](https://github.com/tristanbuckmaster/navier-stokes/) · [HN 讨论](https://news.ycombinator.com/item?id=50576232)

陶哲轩的博文是当天唯一冷静的梳理。他按消化程度从高到低列出了三项成果，而这个排序本身就是新闻。

第一项：Alpöge、Tristan Buckmaster 与 Matei Coiculescu 在大量 AI 辅助下，撰写了三维无外力不可压缩欧拉方程（unforced incompressible Euler equations）有限时间爆破（finite-time blowup）的人类可读证明，并在 Lean 中完成形式化。这是三项中最符合常规的一项——有一篇人类可以阅读的论文。

第二项：Alpöge 与 Buckmaster 同样借助大量 AI 生成了三维无外力 Navier–Stokes 方程有限时间爆破的证明，并完成了形式化。陶哲轩的评价十分精准：论文在技术上可供人类阅读，证明策略大致清晰——先通过数值方法构造近似的离散自相似解，再用严格的微扰理论将其转化为精确解——但“要形成一份规范、专业撰写的证明，仍有更多工作要做。”

第三项：Alpöge“使用一个内部 AI 模型”，生成了一份体量庞大、仅有 Lean 代码的广义黎曼猜想（Generalized Riemann Hypothesis）证明。

有两点值得标出。其三的模型归属并非 Anthropic，而是“一个内部 AI 模型”，这与别处流传的说法不同。而居中的那项成果才最应令编写数值 PDE 代码的人警觉：Navier–Stokes 方程的有限时间爆破曾是千禧年大奖难题，如今却成了 AI 辅助攻关另一道难题时的副产物。`tristanbuckmaster/navier-stokes` 仓库（311 点）便是其产出物；目前的人类审查状态，就停留在 4 个未关闭的 issue 和 1 个 pull request 上。

## Aaronson：随机鹦鹉看来把它证出来了 — 337 点

**337 点** · 312 条评论 · [scottaaronson.blog](https://scottaaronson.blog/?p=10344) · [HN 讨论](https://news.ycombinator.com/item?id=50581084)
**210 点** · 217 条评论 · [borretti.me](https://borretti.me/article/re-riemann) · [HN 讨论](https://news.ycombinator.com/item?id=50583982)

Aaronson 的博文以一段 1859 年黎曼的引文开篇，随后附上一则更新，针对那些把标题读成贬低 LLM、却没看出嘲讽对象是“随机鹦鹉”这个词组而非模型本身的人做出辩护。其中关于坡氏定律（Poe's Law）的那段话，是整周围绕此事写出的最滑稽的一段文字。

实质内容如下：他称 Alpöge 让 *Anthropic* 模型证明了 GRH，产出了 1740 万行 Lean 代码——这一行数不同于 Lean 社区所说的 1700 万行，模型归属也不同于陶哲轩的说法。他还提到，Quanta 前一天刚报道了一项结果：zeta 函数的非平凡零点距离临界线至多不超过 3/8，而这已经承载了完整证明在数论上的大部分推论。

随后，Federico Borretti 的《Re: Riemann》（210 点）做出了博客原本就该做的事。他全文引用了 Alpöge 自己的声明——“Claude 在冲线前飞翔、起舞、闪耀”、“把我远远甩在身后”——并将之与 Ayn Rand 观看阿波罗 11 号发射的记述并置。这个类比既公允又极具杀伤力：声明的语调近乎神学，而证明的分量却与作者的敬畏之情混在同一口气里论述。Borretti 真正想说的细节更小，也更妙：他是在澳大利亚吃早饭时看到一条 Discord 通知得知这一消息的，上面写着“they proved riemann :/”。

## Inkling 2 Mini：会循环的 26.4B 参数模型 — 1,316 点

**1,316 点** · 272 条评论 · [thinkingmachines.ai](https://thinkingmachines.ai/news/inkling-2-mini/) · [HN 讨论](https://news.ycombinator.com/item?id=50581260)

Thinking Machines 发布了一款小到足以在笔记本电脑上运行的模型，其看点在于架构而非基准测试榜。Inkling 2 Mini 是一个循环 Transformer：中间层对每个 token 运行三次。它采用混合专家架构，总参数量 26.4B，单次激活 3.4B，计入循环后每 token 的权重激活量为 5.4B。总内存占用约 20GB，大部分权重原生采用 NVFP4，最后四层为 MXFP8。

官方宣称：它在 DeepSWE v1.1（48.2%）和 Vals Index v2.2（46.5%）上领先所有总参数量低于 100B 的开源权重模型。训练部分的论据更有意思——一个未剪枝的非循环模型训练算力成本低 7.5%，但在 512k token 的智能体轨迹上要追平循环版本的损失，所需的推理算力却高出 140%。循环用训练算力换取推理算力，如果你是按 token 付费的一方，这笔交易是划算的。

博文中还有两点大多数实验室会删掉的坦诚说明。其一，知识储备不会随循环次数增加而提升——“知识主要是总参数量的函数”——因此它在 AA-Omniscience 上的表现与同体量其他模型持平。其二，该模型是围绕 r/LocalLLaMA 社区的诉求设计的，在发布博文中承认这一点既罕见又讨喜。

同日，一项综合指数将其排在约 30–70 区间中的 35.9 分——参见下文 MEI 小节。两个数字都属实。“领先所有 100B 以下开源权重模型”与“在 16 项基准的综合榜单中居中游”描述的是同一个模型，其间差距仅仅在于选定对比组别与综合汇总之间的区别。用户实测显示，在 Ryzen 395 上通过 llama.cpp Vulkan 可达约 27 tokens/s，在 32GB 内存的 M1 Pro 上约 10 tokens/s，比多数同类宣称更贴合“在笔记本电脑上运行”的说法。

## 售后服务如今成了 Framework 的核心产品 — 817 点

**817 点** · 614 条评论 · [poolp.org](https://poolp.org/posts/2026-11-20/ill-never-buy-framework-hardware-again/) · [HN 讨论](https://news.ycombinator.com/item?id=50576855)

这条投稿标题为《I'll never buy Framework hardware again》。但它指向的页面如今只剩 56 个英文单词，绝大部分是一则撤回声明：“这篇帖子上了 Hacker News，引发了远超我预期的关注。我无意在要求‘赔偿/维修’（repaid，双关）之外去伤害 Framework；我希望他们修好自己的售后支持。我只想要回我们花钱买的东西——一台能正常工作的笔记本电脑。ENODRAMA。”

Gilles Chehade 在帖子登上首页后自行撤下了原文。讨论串比原文更有价值：Framework 员工很早便现身回复，表示正在“与团队深入调查此事”，并称“产品的长寿命除了硬件可维修之外，还必须包含顺畅高效的售后支持体验”。一位评论者贴出了上一轮风波的链接——三个月前，一次官方推荐的 BIOS 更新把一台笔记本刷成了砖，当时已过保修期，官方给出的解决方案是再买一块新主板。

这里反映的规律并非 Framework 硬件差。可维修性是一项供应链承诺，而售后支持是一项人员配置承诺；一家公司完全可能在第一项上表现卓越，同时在第二项上长期掉队。讨论串里多位长期用户说的正是如此：能正常用的时候是他们用过最好的笔记本，一旦出问题，售后队列就能拖上好几个月。撤文就是明证。一个因为帖子发酵起了作用而删掉投诉的客户，已经学会了一件事：公开曝光才是唯一运转正常的客服渠道。

## Slopstrap：AI 味网页外观田野指南 — 619 点

**619 点** · 116 条评论 · [slopstrap.mikelacher.com](https://slopstrap.mikelacher.com/) · [HN 讨论](https://news.ycombinator.com/item?id=50576012)

Mike Lacher 制作了一个 CSS 框架，能让你的网站看起来像是“匆忙 vibecoding 出来的”——也就是过去两年由 LLM 生成的那种风格。组件目录既是笑话，也是分类学：给静态 HTML 强行制造“实时紧迫感”的闪烁双环状态圆点（`All Systems Operational`、`AI Engine Active`、`Thinking Really Hard`）、紫青配色的环境光晕球层、全页暗黑模式、渐变胶囊按钮。宣传文案承诺：“不花一分 LLM token，即可拥有纯正 LLM 味外观。”

它之所以戳中笑点，是因为足够精准。这些确实是典型的识别特征——谈不上品味低劣，而是一种特定品味，只因单一模型的审美先验变成了成千上万个网站的默认模板，才被大规模重复。讨论串里最精彩的一条观察给整套风潮泄了气：多位评论者指出，早在 LLM 出现之前他们就用过这些元素，粗左侧边框和手写下划线适量使用并无不妥，区别在于体量，而非语汇。Lacher 制作糟糕网站已有几十年历史（人们常提的是 Brother IntelliFax 2800 App Store），所以这算是一位专精此道的老手在本行发挥，而非跟风凑热闹。

## 巴西开源税务计算器 — 604 点

**604 点** · 198 条评论 · [gov.br](https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/novembro/receita-federal-publica-primeiro-codigo-fonte-aberto-no-github-e-amplia-transparencia-da-reforma-tributaria) · [HN 讨论](https://news.ycombinator.com/item?id=50532613)

巴西联邦税务局（Receita Federal）依据 2026 年 11 月 12 日签发、11 月 13 日刊登于《官方公报》（Diário Oficial）的 Portaria Cotec nº 342 法令，以 MIT 许可证在 GitHub 公开了其税务计算器源码。共包含三个仓库：`calculadora-rtc-regime-regular`、`calculadora-rtc-simples-nacional` 和 `calculadora-rtc-gerador-danfse`。该计算器实现了消费税改革下的 CBS 计算规则。

这之所以算得上一条真新闻而非政府通稿，原因在于：税法本质上是一份规范，而在规范变成可执行代码之前，每位纳税人都在按自己的理解去实现它。公开参考实现意味着企业可以将自己的计算结果与国家版本做 diff，而不必等到税务核查之后再争论谁的解读正确。这大幅降低了特定类型的合规风险，且政府无需承担额外增量成本。

讨论串里最精彩的一句话同时也是最尖锐的问题：“如果我在开源税务计算器里发现一个 bug，这算税务筹划还是税务欺诈？”没人回答。对这一举措最中肯的批评在于，开源计算器让复杂性变得可读，却并未降低复杂性本身——你现在拥有了这项极其复杂改革的唯一标准实现，谁控制该仓库，谁就掌控了事实上的解释权。这比闭源二进制文件强，但并不等于税制变简单了。

## 我们在未告知的情况下把开发者升成了架构师 — 557 点

**557 点** · 301 条评论 · [manidoraisamy.com](https://manidoraisamy.com/developer-to-architect.html) · [HN 讨论](https://news.ycombinator.com/item?id=50579331)

一个具体 bug 引出的普遍教训。有位同事用 vibe coding 给一个 Google Forms 插件写了日志逻辑：先尝试获取用户邮箱，拿不到就退而求其次取用户 ID，再不行就只记录发生了一次安装。每步各自只有一行代码，但其中每次调用都会扇出为多次 Google API 请求，偏偏日志又最先执行，结果欢迎界面足足花了 15 秒才显示出来。

Mani Doraisamy 想说明的是，正确的修复方式要求你清楚这些 API 调用的代价——要么只记录时间戳并告诉市场部门邮箱不可用，要么先渲染欢迎界面再异步写日志。这种经验正是过去区分资深开发者与初级开发者的分水岭，它从未写在任何文档里，只存在曾被它坑过的人的脑子里。

标题本身就是核心论点：行业把能写出像模像样代码的 AI 交到人们手里，悄悄把留下的人类推上了架构审查者的岗位，却既没改头衔、没涨薪水，也没对他们如今必须担负的职责提供任何培训。失效模式并不在于 AI 写不出循环，而在于 AI 不可能知道第一行代码背后是一次耗时 15 秒的网络往返，而负责审查的人类如今必须在 diff 里揪出这个问题，而不是在自己手写代码时就意识到它。

## 嘉年华邮轮 2017 年的硫排放旧账 — 541 点

**541 点** · 339 条评论 · [ecohustler.com](https://ecohustler.com/article/one-corporation-to-pollute-them-all/) · [HN 讨论](https://news.ycombinator.com/item?id=50572116)

这篇文章写于 2019 年 6 月 16 日，报道了 Transport & Environment 对 2017 年数据的分析：嘉年华集团（Carnival Corporation）在欧洲沿海排放的硫氧化物几乎是欧洲全部 2.6 亿辆汽车总和的十倍，排名第二的皇家加勒比（Royal Caribbean）也仍是欧洲车队的四倍。成因在于船用重油（bunker fuel）——即 2020 年限硫令生效前船舶普遍烧的那种燃料——而这篇报道本质上是一份倡导改用更清洁燃料的倡议文。

因此首先要说明，这并非新闻。它是一篇七年前的文章，引用的是九年前的数据，之所以能冲上 541 点，只是因为多数读者此前没见过。旧调查借此重新流传无可厚非，但它不能作为 2026 年排放状况的证据。

其次，监管环境已经改变：国际海事组织（IMO）0.5% 的硫含量上限已于 2020 年 1 月生效，而做出这份分析的那批倡议者在随后几年一直在争论脱硫塔（scrubber）的问题——只要船舶清洗废气，它就能继续烧高硫燃料。拿邮轮和汽车作比向来是整套论证中最薄弱的一环——汽车与船舶的排放地点、排放高度以及影响人群均不相同——但核心事实依然经得起核查：单单一艘船的污染量就可能超过一个国家的汽车车队。

## Ask HN：十五年经验，失业两年 — 532 点

**532 点** · 597 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=50583761) · [HN 讨论](https://news.ycombinator.com/item?id=50583761)

原帖内容：华盛顿特区的一名资深工程师，拥有 15 年跨世界 50 强及多家中型企业履历，在 2025 年 1 月提前得知裁员风声后辞去了一家保险科技公司的工作，此后一直没能再就业。积蓄已耗尽，手里只剩四五个月的现金流，目前靠辅导数学维生，并即将去一家披萨店当经理。“我依然会写代码（C#/.NET/AWS），也学了 AI，但如果上一份工作的结束日期写着 Jan2025，谁又会在乎呢。”

这个讨论串是今天首页最有实际用处的内容，而且里面几乎没有空洞的鼓励。反复出现的建议包括：别主动摊开空窗期，把它重塑为“用 AI 智能体做了两年项目”；公开投递渠道已经失灵，海投纯属浪费时间，内推才是唯一出路；放宽地理范围，接受线下坐班。一位评论者讲述了自己空窗四年后重返行业的经历——投了几百份简历，拿到两个 offer，全靠人脉。另一位干脆放弃软件转行当了水管工，说那边需求很旺。

令人不安的是它所处的上下文。这篇帖子挂在同一张首页上，旁边就是一个能跑在笔记本电脑上、且在智能体编程上击败更大模型的发布，一篇谈 AI 编程智能体将瓶颈转移到代码审查的文章，以及一篇认为“停止写代码就会丧失审查代码能力”的论述。讨论串里没人把那句不好听的实话说出来，那我来说：一个没有近期头衔、没有人脉网络的 15 年经验通才，恰好就是当前招聘漏斗已经停止为其定价的那类履历。“花两年做一个 AI 创业项目”的建议，对现金流充裕的人是好主意，对只剩四个月撑着的人则是馊主意。

## GrapheneOS 称 Google 正在向 OEM 施压 — 502 点

**502 点** · 205 条评论 · [grapheneos.social](https://grapheneos.social/@GrapheneOS/117645038299496084) · [HN 讨论](https://news.ycombinator.com/item?id=50570479)

一手信源是一条只有四句话的 Mastodon 帖文：Google 正在“通过将越来越多的功能和更新设为 Pixel 独占来破坏其 OEM 合作伙伴的利益”，并且“试图说服 OEM 合作伙伴不要支持 GrapheneOS 甚至不要支持 bootloader 解锁”，同时“试图直接损害 GrapheneOS”。

这是一项严厉的反垄断指控，却没有附上任何书面证据。讨论串分裂得十分干脆。一派要求拿实锤——得票最高的质疑评论称这“在我看来像引战营销”，要求他们先把证据和信源摆出来。另一派则认为，不需要内部泄密也能看出这一趋势：Pixel 独占特性已经累积多年，而 Play Integrity 加上开发者验证机制赋予了 Google 足够强的筹码，根本无需任何人去写一封威胁邮件。

讨论串中给出的具体建议是去找美国各州总检察长而非欧盟，并公开一封模板举报信。支持 GrapheneOS 一方最有力的论据在于结构而非书证：Google 控制着操作系统、应用商店、银行应用所校验的完整性证明机制，以及参考硬件。Bootloader 解锁是唯一的逃生通道，而在 Pixel 上它取决于 Google 的脸色，在其他设备上则取决于各家 OEM 的脸色。不管有没有人发过那封邮件，这种不对等的筹码是真实存在的，而且所有方向都指向同一边。

## AI 交易回吐全年涨幅 — 481 点

**481 点** · 838 条评论 · [theguardian.com](https://www.theguardian.com/business/2026/nov/20/global-stock-markets-slump-anthropic-ipo-ai-sell-off) · [HN 讨论](https://news.ycombinator.com/item?id=50574383)

纳斯达克指数周五抹去 2026 年全部涨幅，收盘点位较年初低 5%。道琼斯指数与标普 500 指数双双收于回调区间。《卫报》援引《华尔街日报》数据称，以科技股为主的纳指本周市值蒸发约 4 万亿美元。

Anthropic 创纪录的 IPO 未能守住涨势。该股上市首日开盘即高出发行价 34%、盘中一度飙升近 40%，但次日下挫 9% 至 $88.30，逼近其 $83 的发行价。Nvidia 下跌 14%，SanDisk 下跌 14%，Micron 下跌 12%，TSMC 跌约 6%，SoftBank 暴跌 14.5%，创两年多来最差单日表现。台湾加权指数下挫 6.7%，日经指数跌 5%，Kospi 跌 5.5%，Stoxx 600 指数则录得自 2025 年 3 月以来的最大单周跌幅。

其背后的机制值得点明：一名 IG 分析师指出，Anthropic 可能正在“抽干市场流动性”，因为投资者纷纷抛售其他持仓以筹资认购这只新股。这与超大规模 IPO 本应起到的作用恰恰相反。市场过去两年一直向自己讲述的故事是：一家 AI 巨头的上市将印证算力基建的合理性，并带动周边板块全线走高。实际发生的事则是：就在史上最大规模 IPO 定价后的第二天，这只新股吸走了现金，整个板块围绕它进行了重新定价。

## 一堆没人敢动的叠氮化铅 — 426 点

**426 点** · 287 条评论 · [science.org](https://www.science.org/content/blog-post/detonating-huge-pile-lead-azide-really) · [HN 讨论](https://news.ycombinator.com/item?id=50588982)
**237 点** · 121 条评论 · [cornholenews.news](https://cornholenews.news) · [HN 讨论](https://news.ycombinator.com/item?id=50561515)

Derek Lowe 写了一篇关于大量叠氮化铅（lead azide，一种起爆药，常用于雷管）的文章：这批药剂已经劣化到“搬运它比原地放置更危险”的地步。Science.org 对我无法加载：每次抓取尝试都被 Cloudflare 拦截在验证页，因此本节内容均据讨论串整理——所幸该串中的信息异常详实。

评论者梳理出的基本事实如下：涉事地点是艾奥瓦陆军弹药厂（Iowa Army Ammunition Plant），由政府在二战期间建造，20 世纪 60 年代前由政府运营，1998 年起交由承包商运营。问题大约在 2026 年 3 月被发现。这些桶无法挪动，因为挪动本身就会引爆它们；用泥土和混凝土封埋后一走了之同样无法通过监管审批，因为隐患每年都在恶化。目前讨论的方案是就地引爆，这也是原文标题取作《Detonating a huge pile of lead azide》的原因。

有两位评论者指出了要害。其一来自一位从事冲击敏感材料工作的人士：当你发现某种物质处于这种状态时，唯一正确的应对是叫来排爆小组就地销毁——这不是靠机器人就能解决的物流搬运问题。其二是问责视角：一座政府所有、承包商运营的设施在爆炸物处置上偷工减料，其失效模式就是艾奥瓦州上空的一团毒云。作为按州划分的 HN 仿站，`Show HN: Cornhole News`（237 点）的头版头条正是“美军计划引爆旧弹药，在艾奥瓦州上空制造毒云”。地方媒体比谁都先到了现场。

## “我看得出来这是你自己写的” — 425 点

**425 点** · 409 条评论 · [em-online.bearblog.dev](https://em-online.bearblog.dev/i-can-tell-you-wrote-this-yourself/) · [HN 讨论](https://news.ycombinator.com/item?id=50571189)

一名荣誉学位学生不小心把进度报告的截止日期记早了一周，于是在 48 小时内赶出了一篇关于扑翼微型飞行器的 5,000 词报告交给导师。导师的第一反应是：“我看得出来这是你自己写的。”她一时拿不准这算不算夸奖。随后导师解释道：“我最近收到了太多 AI 写的报告。”

她的文章探讨了这对仍身处这一体制内的人意味着什么。她所修工程学位的作业说明里写着“强烈鼓励学生探索 AI 的使用”，在实际操作中这几乎等同于一项预期要求。原本作为评分核心的能力——就自己的项目撰写十页技术文本——如今反倒成了因未借助外力而显得反常的标志。

讨论串里的 409 条评论争论不休：“我看得出来”究竟是一句赞美、一种威胁，还是一种新型资质凭证。更锋利的表达是：当默认产出皆由工具生成时，*不使用*工具所释放的边际信号会变得无比巨大，而这份信号的成本，只能由时间最匮乏的人来承担。一个一边打工、一边照顾家庭、凌晨两点还在写报告的学生，如今正在与一个手握 API key 和整个周末的学生同台竞争。

## 发布列车：PostgreSQL 19 与 FFmpeg 9.1 — 391 点

**391 点** · 30 条评论 · [postgresql.org](https://www.postgresql.org/docs/release/19.0/) · [HN 讨论](https://news.ycombinator.com/item?id=50569890)
**303 点** · 36 条评论 · [ffmpeg.org](https://ffmpeg.org/download.html#release_9.1) · [HN 讨论](https://news.ycombinator.com/item?id=50569998)

PostgreSQL 19 于 11 月 19 日发布。重点特性包括：新增用于回收磁盘空间并重组表内容的 `REPACK` 命令，其中 `REPACK (CONCURRENTLY)` 支持在不阻塞读写的情况下执行；用于控制查询规划器决策的 `pg_plan_advice`，以及可根据查询自动应用规划建议的 `pg_stash_advice`；I/O 工作进程的自动扩缩容；更快的外键检查；当 `wal_level` 为 `replica` 时无需重启服务器即可启用逻辑复制；序列值的逻辑复制；用于在备库上实现 read-your-writes 一致性的 `WAIT` 命令；以及带有优先级评分的表索引并行 autovacuum。

最值得留意的是 `pg_plan_advice`。一个能记住你希望某条查询采用何种执行计划的数据库，意味着数据库开始有了自己的“主见”，而主见迟早需要配套的迁移方案。至于 `REPACK`，则是 DBA 上手第一天就会用到的功能——它替代的正是他们过去只能在维护窗口里靠 `VACUUM FULL` 外加默默祈祷才能完成的操作。

FFmpeg 9.1 “Gauss”（303 点）于同一周发布，收获 36 条评论；PHP 8.6（见文末表格，249 → 294）的分数也自昨日起从 249 升至 294 点。基础设施版本发布很少引发争吵，因此讨论寥寥——一个主流数据库大版本只有 30 条评论，而一条个人失业帖子却有 597 条。支撑起一切运转的底层软件，得到的关注最少，在线时间却最长。

## 原来显示器才是瓶颈 — 381 点

**381 点** · 194 条评论 · [blog.tymscar.com](https://blog.tymscar.com/posts/studiodisplayethernet/) · [HN 讨论](https://news.ycombinator.com/item?id=50587875)

一条 2.5 Gbps 对称宽带，实测下行只有 600 Mbps，上行却有 2.4 Gbps——这种反常的非对称性正是破案线索。Oscar Molnar 为实现“一线通”桌面布局，把所有线缆都接进了 Studio Display XDR，之后半年里从未跑过测速，因为 600 Mbps 已经足够快，快到让人察觉不到整条线路其实丢了四分之三的带宽。

排查过程就是正文核心：运营商线路正常，公司笔记本测出同样速率，唯一变量落在显示器内置的以太网通路上——这正是显示器兼任扩展坞的代价。由此引出一条颇有普适性的教训：一线通整合把网卡塞进了一个没人会把它当成网络设备的装置里，既没有 QoS，也看不到链路速率，连固件更新节奏都由显示器团队决定。上行速率完好无损则是整件事之所以能被定位的关键细节：瓶颈只出现在单一方向，这把矛头直接指向某段特定链路，而非宽带外线。

## 停止写代码，你的代码审查能力也会退化 — 374 点

**374 点** · 179 条评论 · [cekrem.github.io](https://cekrem.github.io/posts/if-you-stop-writing-code-you-also-get-worse-at-reviewing-it/) · [HN 讨论](https://news.ycombinator.com/item?id=50573886)

文章用类比立论：没人会声称只要给别的吉他手写谱子、听他们弹奏反馈，就能维持自己的吉他演奏水准。然而软件工程似乎是唯一一个人们敢于自信断言“因为自己已经达到足够高的水平，所以就算停止动手也不会手生”的领域。

博文很短，主要靠这个类比支撑，因此讨论串里 179 条反驳评论反倒大多印证了作者的观点。最有力的反对意见认为：审查本身就是一门拥有独立练习闭环的技能，一年阅读上千份 diff 的资深审查者，在自己实际被要求履行的职责上完全可能越练越精。这确实成立，却回避了真正的问题。正在流失的并非抽象层面上的审查判断力——而是在阅读 diff 时预判这段代码在运行时究竟会发生什么的能力。上两节提到的 Google Forms 日志故事正是这一失效的写照：一个不再亲手调用 API 的审查者，是感受不到那 15 秒延迟的。

## Gemini 4 Neon 登顶综合指数 — 372 点

**372 点** · 244 条评论 · [git-aarvin.github.io](https://git-aarvin.github.io/mei/) · [HN 讨论](https://news.ycombinator.com/item?id=50568130)
**255 点** · 78 条评论 · [micjm.com](https://micjm.com/blog/gemini-4-neon-looks-like-a-top-model/) · [HN 讨论](https://news.ycombinator.com/item?id=50554374)

Models Engineering Index 汇总了 16 项编程基准测试，经由基准难度与缺失结果校准，使各模型均值按构造设定为 50。当前前列为：Claude Fable 5.2（67.4）、Gemini 4 Neon（67.1）、GPT-6.2 Astra（66.0）、Opus 5.5（63.0）、Gemini 4 Carbon（61.7）、GPT-6.2 Sol（60.8）。Inkling 2 Mini 为 35.9。成本以典型模型为基准按倍数报告：Fable 5.2 为 7.7×，Neon 为 3.1×，Qwen4-Max 为 12×，Hy4 Flash 为 0.025×。

应当把这些数字看作排序，而非绝对度量。任何将全体模型均值归一化为 50 的指数都舍弃了绝对尺度，而且 16 项基准的权重也只是个人判断——这只是一个 `github.io` 页面，并非行业联盟发布。它比厂商自制榜单高明的地方在于将成本与得分并列呈现，而对于任何按 token 实打实付费的人来说，这才是唯一有意义的对比。以 3.1× 成本拿到 67.1 分的 Neon 对比以 7.7× 成本拿到 67.4 分的 Fable，讲述的完全是另一个故事，而不是简单一句“Neon 排名第一”。

第二篇报道《Gemini 4 Neon looks like an Opus 5.5 competitor》（255 点）的推演更加坦率：在 Agent Duel 排行榜上，如果剔除早期投票，Carbon 是综合实力最强的模型，但输出速度较慢，只有 46 tokens/s；而 Neon 发布当天在 OpenRouter 上的服务速度已达 127 tokens/s。同水准下速度大幅提升，比 0.3 分的指数差距重要得多，而这恰恰是综合指数反映不出来的。

## OpenSSL 9.8 分漏洞需要 1.5 GB 输入才能触发 — 367 点

**367 点** · 345 条评论 · [github.com](https://github.com/openssl/openssl/pull/33652) · [HN 讨论](https://news.ycombinator.com/item?id=50569226)

CVE-2026-121481 是 `EVP_EncodeBlock()` 中的一处缓冲区溢出漏洞，CVSS 评分为 9.8。修复该问题的 pull request 针对无效输入——空缓冲区、负长度以及编码后尺寸超出 `int` 表示范围的长度——改为返回 `-1`，这正是 wolfSSL 兼容层早已采取的做法。官方安全通告仍在待发状态；OpenSSL 安全响应团队（SRT）要求以公开修复的方式处理。

读过代码的讨论串参与者达成了一项共识：9.8 分明显虚高。触发该漏洞需要大约超过 1.5 GB 的输入，而在 64 位系统上，这么大的缓冲区在多数情况下根本无法分配。一位评论者指出它与 CVE-2021-23840 颇为相似。另一位则指出了比评分更关键的设计问题：`EVP_EncodeBlock` 要求调用方用一条并不直观的公式自行计算输出缓冲区长度，却从不告知实际写入了多少字节，因此每一个调用方距离堆溢出都只差一次算术失误。API 本身才是漏洞所在；CVE 只不过是其中恰好拿到编号的那一例。

这篇报道也解释了整周可见的时间挤压效应：原定的协调披露日期是 2026-11-25，但 Ruby2Shell 漏洞迫使 GitLab 提前行动，于是 GPGME 漏洞也随之在 11 月 20 日一并公布。GnuPG 通告（200 点）涉及 GPGME 2.3.0 之前所有版本中的一处双重释放（double free），据称五年前已在 Red Hat 软件包中修复，却从未回传上游。二十年积累下来的“以后再回传上游”，恰巧与另外三个内存安全 CVE 在同一 48 小时窗口内集中浮出水面，这绝非巧合——这是同一笔历史技术债正在公众面前集中清算。

## 压缩内存，而不是花钱买内存 — 334 点

**334 点** · 271 条评论 · [curiousbits.nl](https://curiousbits.nl/blog/do-not-buy-ram-compress/) · [HN 讨论](https://news.ycombinator.com/item?id=50557661)

Therry van Neerven 碰上了内存告急，看了一眼内存条价格后，顺手启用了 zram。最高 1:4 的压缩比属于常规水平，代价是一点点 CPU 开销和些许额外延迟。Fedora 与 Pop!_OS 默认启用了它，Ubuntu 没有，而 Amazon Linux 仅在小型实例上默认开启。

文章的切入点颇具启发意义：单台工作站上并行运行的智能体负载越来越多，意味着内存需求偏偏在内存变得昂贵的节骨眼上激增，而压缩是唯一不需要填采购单就能动用的杠杆。作者在文中点出、讨论串又进一步放大的前提在于：如果你的工作负载属于无法压缩的工作集，zram 替代不了充足的物理内存——它只是为那 20% 的冷内存页提供缓冲。一位评论者指出，放在 SaaS 时代，这一招本可以省下整整一代毫无必要的实例升配，因为当时 CPU 往往闲置，真正卡脖子的正是内存。

## SEC 正在审查 Nvidia 的账目 — 298 点

**298 点** · 163 条评论 · [marketscreener.com](https://www.marketscreener.com/news/us-sec-s-nvidia-probe-is-examining-potential-accounting-issues-sources-say-ce785ed3dd8ff627) · [HN 讨论](https://news.ycombinator.com/item?id=50581438)

该报道经 MarketScreener 援引匿名消息源称，美国证券交易委员会（SEC）对 Nvidia 的调查正在审查潜在的会计问题。原文页面无法加载抓取，实质内容主要来自讨论串。

讨论串普遍解读认为，调查指向循环融资——即 Nvidia 向客户及新兴云厂商（neoclouds）投资，后者随后再采购 Nvidia 硬件——以及上一季财报电话会上提及的用量协议重新谈判。最犀利的一条评论提出了一个无需内部爆料就能发问的公司治理疑点：现任 CFO 刚刚出任临时 CEO，倘若董事会真认为存在会计问题，这项晋升未免显得蹊跷。将其放在当日股市表现——Nvidia 下跌 14%——的背景下去看，这件事与其说是某份文件的问题，不如说是一家营收确认高度依赖其自身出资扶持对象的公司所面临的质疑。

## 其余上榜新报道

- **How to CAD Almost Anything**（[387 点](https://news.ycombinator.com/item?id=50528119)，144 条评论，[ocw.mit.edu](https://ocw.mit.edu/courses/res-16-002-how-to-cad-almost-anything-january-iap-2024/)）— MIT OCW RES.16-002 课程，包含 SolidWorks、Creo、Fusion、Inventor、Onshape 与 NX 的完整课程录像。六套软件，一门课程，全部免费。
- **NINLIVE**（[346 点](https://news.ycombinator.com/item?id=50583274)，97 条评论，[ninlive.com](https://ninlive.com/)）— 乐迷维护的九寸钉乐队（Nine Inch Nails）现场演出档案馆：收录 46 个国家的 1,210 场演唱会、1,949 份录音、4,675 张照片及 363 首曲目记录。11 月 16 日新增了 1988–2026 年音频流媒体播放。
- **98% 的老虎机（The 98% Slot Machine）**（[341 点](https://news.ycombinator.com/item?id=50564159)，184 条评论，[globalcommercegraph.com](https://globalcommercegraph.com/writing/the-ninety-eight-percent-slot-machine)）— 一篇论证付费广告已沦为商业抽成税的文章。该页面采用客户端渲染且无法加载，故无法概述其数据；讨论串分歧激烈，最有力的反驳指出，广告竞价是一个双边市场，广告主的收益来自第三方买家，并非赌场自掏腰包赔付。
- **用一张 A4 纸制作 8 页小志（zine）**（[320 点](https://news.ycombinator.com/item?id=50559719)，71 条评论，[krthr.co](https://krthr.co/paper-folds-and-whats-new-in-fanzines-app/)）— 对折三次、裁开中缝折痕即可得到无需订书钉的小册子，附带一个用于排版的浏览器工具。
- **Dettato，音频转 MIDI 模型**（[294 点](https://news.ycombinator.com/item?id=50526023)，65 条评论，[kobi.music](https://kobi.music/research/dettato)）— 20M 参数，体量约为 MuScriptor 1.3B 的 1/65（小 65×），在团队自公布基准上的得分高于前者，并略高于 Mirelo 闭源的 A2M v1.1 Pro；训练过程未使用受版权保护的录音，输出可用于商业用途。
- **Google 员工抵制向学校强推 AI**（[279 点](https://news.ycombinator.com/item?id=50577901)，222 条评论，[motherjones.com](https://www.motherjones.com/politics/2026/11/google-alphabet-union-school-ai-protest-gemini-workers-petition/)）— Alphabet 工会成员联名请愿，要求公司不要惩罚拒绝采用其 AI 产品的学校。
- **Pete Warden 谈 AI 为何趋向本地化**（[270 点](https://news.ycombinator.com/item?id=50561508)，248 条评论，[thedataexchange.media](https://thedataexchange.media/pete-warden-moonshine/)）— Ben Lorica 专访 Moonshine Voice 联合创始人，探讨本地模型、语音交互界面与硬件。
- **DreamCoder**（[269 点](https://news.ycombinator.com/item?id=50581110)，111 条评论，[masteringemacs.org](https://www.masteringemacs.org/article/announcing-dreamcoder)）— 十年来一直撰写 Emacs 文章的 Mickey Petersen 推出的一款编程工具框架与 IDE，以 Lisp 历史作为切入点的 AI 工具尝试。
- **俄勒冈州一家图书馆弃用杜威十进制分类法**（[243 点](https://news.ycombinator.com/item?id=50536950)，178 条评论，[fastcompany.com](https://www.fastcompany.com/91597520/oregon-library-ditched-dewey-decimal-wayfinding-system)）— 改用“Wayfinder”浏览导引体系取代索书号。评论者随即质疑其前提：一本园艺书原本就可能被放在四个不同分类处，而书店式陈列只是以另一种形式重演了同样的问题。
- **5.4 GB 的 Inkling 2 Mini**（[230 点](https://news.ycombinator.com/item?id=50591853)，45 条评论，[github.com](https://github.com/ShinMegamiBoson/lookatmyquant)）— 一个量化编译器，宣称在同等文件体积下 KL 散度比 Q4_K_M 低 12×。有意思的指标在于 KL 散度本身，它衡量的是输出分布漂移而非权重误差。
- **Backblaze 的隐私政策**（[227 点](https://news.ycombinator.com/item?id=50585593)，84 条评论，[backblaze.com](https://www.backblaze.com/company/policy/privacy)）— 一份公司政策页面登上首页；只要你的备份业务托付给了第三方，数据留存条款如今就藏在这种页面里。
- **《Oxygene》制作幕后**（[216 点](https://news.ycombinator.com/item?id=50572822)，77 条评论，[jeanmicheljarre.com](https://jeanmicheljarre.com/aaa/the-making-of-oxygene)）— Jean-Michel Jarre 官网讲述这张 1976 年专辑的幕后故事、发行 50 周年纪念以及 David Kosten 操刀的 Dolby Atmos 混音版。
- **耳鸣频率定位工具**（[212 点](https://news.ycombinator.com/item?id=50541568)，131 条评论，[trynotched.com](https://trynotched.com/find)）— 一项在浏览器中进行的四分钟音高匹配测试，会先校准安全音量并排查经典的差八度误判。明确声明并非听力测试，且所有数据均不离开浏览器。
- **Jujutsu 入门指南**（[205 点](https://news.ycombinator.com/item?id=50570628)，188 条评论，[ethanlowman.com](https://ethanlowman.com/posts/jj-primer/)）— 面向熟悉 Git 的读者讲解 `jj`：revsets、操作日志（op log）、作为一等对象的冲突，以及书签映射。
- **F-22 微型数据传输盒（micro–Data Transfer Cartridge）**（[205 点](https://news.ycombinator.com/item?id=50547583)，139 条评论，[sam.gov](https://sam.gov/workspace/contract/opp/8948e8601e964c6aba9c801eee16b1be/view)）— SAM.gov 上一份采购公告，求购用于向战机传输任务数据的 PCMCIA 时代存储卡盒。曾制作替代品的评论者解释道，机载系统对 PCMCIA 协议的实现有误，因此每张卡都必须针对单架机身单独适配。
- **GnuPG 远程代码执行漏洞（RCE）**（[200 点](https://news.ycombinator.com/item?id=50587208)，77 条评论，[lists.gnupg.org](https://lists.gnupg.org/pipermail/gnupg-announce/2026q4/000517.html)）— GPGME 2.3.0 之前版本中的一处双重释放漏洞，波及大多数邮件客户端、Samba 以及 GitLab 中的全部签名提交路径。因 Ruby2Shell 事件而提前披露。

## 仍在榜上的热门报道

今天突破 200 点的报道中有 120 篇已在过去四晚的盘点中覆盖。真正的看点在于分数增量：黎曼猜想相关报道群在一天内新增的点数超过大多数文章一周的所得，其余榜单则几乎纹丝不动。

| 报道标题 | 上期记录 | 11月21日 |
| --- | --- | --- |
| [Jensen Huang resigns](https://apnews.com/article/nvidia-megaspeed-china-singapore-huang-5403f152a601cf82ce939f1d24fffa0f) | 4,059 (11-19) | 4,060 (+1) |
| [Levent Alpöge claims proof of the Generalized Riemann Hypo…](https://alpo.ge/remark.pdf) | 2,048 (11-20) | 2,845 (+797) |
| [Carnegie Mellon is putting computer science courses on You…](https://www.cs.cmu.edu/learn/) | 2,365 (11-19) | 2,382 (+17) |
| [Hurried Announcement: Alessandro Masullo GRH](https://math216.wordpress.com/2026/11/20/hurried-announcement-alessandro-masullo-grh/) | 844 (11-20) | 2,347 (+1,503) |
| [SpaceX catches the Starship to end Flight 15](https://www.spacex.com/launches/starship-flight-15) | 1,761 (11-19) | 1,766 (+5) |
| [Unauthenticated remote code execution in Nginx](https://www.wiz.io/blog/nginx-http2-rce-vulnerabilities) | 1,477 (11-19) | 1,513 (+36) |
| [Tim Peters has died](https://discuss.python.org/t/in-memoriam-tim-peters-1952-2026/110028) | 1,446 (11-19) | 1,446 (+0) |
| [GPT‑6.2 Astra and Sol](https://openai.com/index/introducing-gpt-6-2-astra-sol/) | 1,345 (11-19) | 1,347 (+2) |
| [New Evidence Shows School Phone Bans Are Gradually Improvi…](https://www.nytimes.com/2026/11/17/upshot/school-phone-bans-study-scores.html) | 1,300 (11-19) | 1,307 (+7) |
| [Foldable Flight: The Best Paper Airplanes](https://www.foldableflight.com) | 1,300 (11-19) | 1,301 (+1) |
| [All AI-generated code should be Open Source](https://jakub.jankiewicz.org/blog/ai-code-open-source/) | 1,285 (11-19) | 1,288 (+3) |
| [Smart home devices should work without the internet](https://docodethatmatters.com/home-automation-overnight-success/) | 1,205 (11-19) | 1,206 (+1) |
| [Java4Shell: RCE in OpenJDK when processing Base64](https://calif.io/java4shell/) | 1,176 (11-19) | 1,182 (+6) |
| [Anthropic’s Nasdaq debut](https://www.reuters.com/business/finance/anthropics-historic-debut-put-ais-promise-peril-wall-st-test-2026-11-19/) | 586 (11-19) | 1,139 (+553) |
| [Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) | 1,000 (11-19) | 1,058 (+58) |
| [Lovable apps expose passport details and more than 200K pr…](https://www.crissyfield.de/research/lovable-en/) | 1,007 (11-19) | 1,010 (+3) |
| [AWS emulator](https://github.com/aws/aws-emulator) | 996 (11-19) | 996 (+0) |
| [Many of Amazon’s Black Friday and Cyber Monday “deals” off…](http://groundworkcollaborative.org/news/amazons-decoy-deals-groundwork-investigation-reveals-nearly-1-in-3-black-friday-and-cyber-monday-deals-advertised-by-amazon-offered-no-savings-to-shoppers-nearly-1-in-10-w/) | 968 (11-19) | 973 (+5) |
| [Claude Fable 5.2 and Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2) | 926 (11-19) | 926 (+0) |
| [How to make almost anything](https://pub.cba.mit.edu/863.26/site/) | 916 (11-19) | 921 (+5) |
| [Garage Door Spam](https://blog.harrison.page/garage-door-spam/) | 630 (11-19) | 918 (+288) |
| [Quad9's withdrawal from France: A canary in the coal mine](https://blog.cloudflare.com/quad9-withdrawal-from-france/) | 902 (11-19) | 908 (+6) |
| [Rust 1.100](https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/) | 905 (11-19) | 905 (+0) |
| [Qwen4-Max](https://qwen.ai/blog?id=qwen4-max) | 882 (11-19) | 884 (+2) |
| [Pancreatic cancer halted by virus injection in three patie…](https://www.newscientist.com/article/2528235-pancreatic-cancer-halted-by-virus-injection-in-three-patients/) | 221 (11-19) | 883 (+662) |
| [Technical issue at JPMorgan Chase triggers online banking…](https://apnews.com/article/bank-outage-chase-wells-fargo-truist-50fee2693c22f597fa6ca51a97ef2cda) | 836 (11-19) | 839 (+3) |
| [We need smart people who give a shit](https://violetpixel.com/blog/2026-11-17-we-need-smart-people-who-give-a-shit/) | 758 (11-19) | 833 (+75) |
| [AI is killing All About Berlin](https://nicolasbouliane.com/blog/death-by-ai) | 801 (11-19) | 814 (+13) |
| [Reverse engineering my Coway air purifier to ditch the cloud](https://scottjg.com/posts/2026-11-11-reverse-engineering-my-coway-air-purifier-to-ditch-the-cloud/) | 804 (11-19) | 805 (+1) |
| [Inside Deutsche Bank](https://www.inside-db.com/) | 768 (11-19) | 783 (+15) |
| [Show HN: My $300 embroidery machine needed a subscription,…](https://github.com/simpsoka/zigzag) | 742 (11-19) | 743 (+1) |
| [Windows 11 is collecting data on which coding agents and d…](https://xusheng.dev/posts/windows-coding-agent-telemetry/) | 730 (11-19) | 737 (+7) |
| [Apple Services Down](https://developer.apple.com/system-status/) | 724 (11-19) | 730 (+6) |
| [BugMeNot has closed](https://www.bugmenot.com/) | 725 (11-19) | 730 (+5) |
| [How the European Commission rolled out Matrix to more than…](https://element.io/blog/how-the-european-commission-rolled-out-matrix-to-more-than-40-000-staff/) | 612 (11-19) | 715 (+103) |
| [Google's AI answers reducing search traffic by 40%](https://revscope.co/blog/search-seo-geo-2026/) | 709 (11-19) | 712 (+3) |
| [Optimizely compromised, served malware on Zoom, GitLab](https://blog.report-uri.com/worlds-largest-brands-infected-with-malware-via-optimizely/) | 706 (11-19) | 710 (+4) |
| [If you can't explain something in simple terms, you don't…](https://kottke.org/17/06/if-you-cant-explain-something-in-simple-terms-you-dont-understand-it) | 551 (11-20) | 693 (+142) |
| [UK government forced to admit it issued Apple a secret enc…](https://macanorak.com/uk-government-forced-to-admit-it-issued-apple-a-secret-encryption-order/) | 329 (11-19) | 691 (+362) |
| [DNS resolvers are the wrong place to fight piracy](https://techstackups.com/articles/quad9-leaves-france-dns-blocking/) | 676 (11-19) | 682 (+6) |
| [Nvidia stopped disclosing Singapore sales as revenues hit…](https://www.ft.com/content/dbde7a30-548c-4f9d-a4be-7898a0c24dcf) | 664 (11-19) | 670 (+6) |
| [Highly classified US national security communications netw…](https://www.cnn.com/2026/11/17/politics/highly-classified-national-security-communications-network-goes-down) | 669 (11-19) | 670 (+1) |
| [Frostbite: A new CPU architecture discovered, designed and…](https://architectlabs.com/blog/frostbite) | 564 (11-20) | 666 (+102) |
| [Microsoft 365 outage leads to chlorine gas poisoning of 15…](https://www1.wdr.de/nrw/rheinland/rhein-erft-kreis/technischer-defekt-chlor-phantasialand-100.html) | 644 (11-19) | 648 (+4) |
| [Why get an expensive Pi when I have an old phone?](https://so.long.thanks.fish/why-pi-when-i-have-an-old-phone/) | 634 (11-19) | 636 (+2) |
| [Universal XSS in uBlock Origin from website-driven element…](https://iter.ca/post/ubo-uxss/) | 617 (11-19) | 618 (+1) |
| [Fuck Your AI Safeguards](https://ounapuu.ee/posts/2026/11/19/unsafeguards/) | 315 (11-19) | 615 (+300) |
| [Seven new models at scalable price-performance](https://microsoft.ai/news/microsoft-ignite-2026/) | 590 (11-19) | 603 (+13) |
| [KDE: The documentary \[video\]](https://tube.kockatoo.org/w/fFinNHfanLT7aBEb2B8y4c) | 581 (11-19) | 582 (+1) |
| [Apple has new Mac app coming to make running local AI mode…](https://9to5mac.com/2026/11/10/apple-has-new-mac-app-coming-to-make-running-local-ai-models-easy/) | 579 (11-19) | 580 (+1) |
| [Restricting AI agents in mobile operating systems platform…](https://signal.org/blog/protecting-your-privacy/) | 399 (11-20) | 569 (+170) |
| [Claude solves two open problems in the physics of black ho…](https://www.anthropic.com/research/claude-black-hole-physics) | 259 (11-19) | 566 (+307) |
| [Lutnick Pushed to Weaken Chip Rules That Overlap with His…](https://www.nytimes.com/2026/11/15/us/politics/lutnick-pushed-to-weaken-chip-rules-that-overlap-with-his-family-business.html) | 546 (11-19) | 547 (+1) |
| [Frame – 31.5" color ePaper display](https://trmnl.com/blog/introducing-frame) | 542 (11-19) | 546 (+4) |
| [Court denies motion to dismiss DRAM price fixing case](https://litnews.ai/articles/garciaguirre-samsung-sk-hynix-micron-dram-conspiracy-suit-survives-dismissal) | 538 (11-19) | 538 (+0) |
| [ID.me terms required for IRS sign-in](https://consumerrights.wiki/w/ID.me_terms_required_for_IRS_sign-in) | 507 (11-19) | 510 (+3) |
| [The MacBook Pro's OLED PWM problem](https://macanorak.com/the-macbook-pros-oled-pwm-problem-when-a-better-display-becomes-worse-to-use/) | 507 (11-19) | 510 (+3) |
| [Monkey Island: all 13 versions side by side](https://monkeyisland.pages.dev/) | 509 (11-19) | 509 (+0) |
| [AI agents ask better questions than KPMG accountants in au…](https://europeanbusinessmagazine.com/ai-agents-better-questions-kpmg/) | 479 (11-19) | 499 (+20) |
| [Jonathan Blow – If AI solved coding, why is my software st…](https://www.youtube.com/watch?v=IRK8h67ol7Q) | 495 (11-19) | 497 (+2) |
| [What's Next for Nvidia?](https://steveblank.com/2026/11/15/whats-next-for-nvidia/) | 485 (11-19) | 486 (+1) |
| [Handwriting, as a Font](https://ductus.sorenblank.com) | 477 (11-19) | 479 (+2) |
| [Phrack 73](https://phrack.org/issues/73/introduction_md) | 472 (11-19) | 474 (+2) |
| [Language Models Can Rewrite Their Own Weights](https://arxiv.org/abs/2611.21885) | 266 (11-20) | 473 (+207) |
| [Protomaps: Self-hosting map tiles has gotten cheap and easy](https://bruceroettgers.eu/blog/protomaps/) | 471 (11-19) | 471 (+0) |
| [Microsoft's ONNX Runtime has disappeared from GitHub](https://github.com/microsoft/onnxruntime) | 464 (11-19) | 467 (+3) |
| [A family tree of software job titles](https://zwischenzugs.com/2026/11/03/a-family-tree-of-software-job-titles/) | 461 (11-19) | 466 (+5) |
| [Someone reported java4shell bug in September 2026](https://github.com/openjdk/jdk/pull/32781) | 278 (11-19) | 460 (+182) |
| [Chinese frontier AI models carry the fingerprint of export…](https://unemploymentlabs.com/checkpoint-forensics) | 454 (11-19) | 457 (+3) |
| [Claude Code and Codex reverse engineered my 1994 Jeep's EC…](https://www.youtube.com/watch?v=WPj3aQ-xxpI) | 456 (11-19) | 457 (+1) |
| [Microsoft blames monster email outage on software defect i…](https://www.theregister.com/saas/2026/11/16/microsoft-blames-monster-email-outage-on-software-defect-introduced-in-july-fix/5310026) | 445 (11-19) | 447 (+2) |
| [Jiff 1.0: A datetime library for Rust](https://burntsushi.net/jiff/) | 442 (11-19) | 444 (+2) |
| [350 years ago, Ole Rømer discovered that light has a finit…](https://www.sciencenorway.no/culture-history-history-of-science/350-years-ago-this-man-discovered-that-light-has-a-finite-speed/2737969) | 420 (11-19) | 426 (+6) |
| [Everything you need to survive and rebuild society](https://lastbook.org/) | 293 (11-19) | 424 (+131) |
| [MAI Code 2 and Code 2 Flash](https://microsoft.ai/news/introducing-mai-code-2-and-mai-code-2-flash/) | 421 (11-19) | 422 (+1) |
| [Anthropic prices initial public offering](https://www.anthropic.com/news/anthropic-prices-initial-public-offering) | 410 (11-19) | 422 (+12) |
| [What is the best harness for each model?](https://runta.com/blog/introducing-frontierharness-eval-v1-1/) | 418 (11-19) | 421 (+3) |
| [Ggml v1.0.0](https://github.com/ggml-org/ggml/releases/tag/v1.0.0) | 420 (11-19) | 420 (+0) |
| [What is w2rt6byl5nf1opmc-a.com?](https://jack.cab/blog/siterate) | 414 (11-19) | 415 (+1) |
| [15M web servers on one VM – smoltcp, DPDK, AF_XDP](https://kapteko.com/15-million-webservers/) | 347 (11-19) | 405 (+58) |
| [Ruby2ßhell: Pre-authentication RCE on stock Rails](https://verialabs.com/ruby2shell/) | 350 (11-19) | 404 (+54) |
| [Why there are still no non-WebKit browsers on iOS](https://blog.mozilla.org/en/mozilla/internet-policy/apple-ios-browser-engine-rules/) | 284 (11-20) | 400 (+116) |
| [Solid 2.0](https://www.solidjs.com/blog/solid-2-0-the-long-hold/) | 376 (11-19) | 381 (+5) |
| [Old Bitly links are being hijacked](https://ransomnews.com/burger-king-tweet-bitly-link-hijack-2026/) | 380 (11-19) | 380 (+0) |
| [jQuery 4.1.0](https://github.com/jquery/jquery/releases/tag/4.1.0) | 377 (11-19) | 379 (+2) |
| [Chemistry is Actually Geometry](https://chillphysicsenjoyer.substack.com/p/chemistry-is-actually-geometry) | 348 (11-19) | 350 (+2) |
| [Multiple vulnerabilities in Regexp and String case convers…](https://www.ruby-lang.org/en/news/2026/11/18/multiple-vulnerabilities-in-regexp-and-string/) | 328 (11-19) | 342 (+14) |
| [OpenCode Browse](https://opencode.ai/product/browse) | 333 (11-19) | 334 (+1) |
| [Interpreting claims that a theorem is correct because it w…](https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/) | 326 (11-19) | 332 (+6) |
| [Codeberg.org Not Reachable](https://social.anoxinon.de/@codebergstatus/117636437840688845) | 316 (11-19) | 329 (+13) |
| [Grazing sheep in fields with solar arrays](https://news.cornell.edu/stories/2026/10/sheep-grazing-solar-fields-offers-farmers-economic-ecological-gains) | 329 (11-19) | 329 (+0) |
| [Harvard researchers find AI coding agents shifted the bott…](https://complexdiscovery.com/harvard-researchers-find-ai-coding-agents-shifted-the-bottleneck-to-code-review/) | 322 (11-19) | 328 (+6) |
| [SSD prices may begin to decline in the latter half of 2027](https://www.drivevault.io/blog/when-will-hard-drive-prices-come-down.html) | 287 (11-19) | 324 (+37) |
| [The Secret ThinkPad Powerbutton Code to Bring Dead Laptops…](https://masnick.com/posts/the-secret-thinkpad-powerbutton-code-to-bring-dead-laptops-back-to-life/) | 322 (11-19) | 324 (+2) |
| [Energy-Based Reasoners: 385x more efficient inference](https://energy-based-reasoners.github.io/) | 315 (11-19) | 317 (+2) |
| [LLM assisted reverse engineering](https://www.slowchronicle.com/posts/llm-assisted-reverse-engineering) | 294 (11-19) | 315 (+21) |
| [Nintendo takes Picofly firmware down from GitHub \[video\]](https://www.youtube.com/watch?v=-TLCGUpoD6c) | 224 (11-19) | 304 (+80) |
| [The Cambridge Dictionary has named ‘human’ as the Word of…](https://www.cam.ac.uk/news/cambridge-dictionary-reveals-word-of-the-year-2026) | 299 (11-19) | 304 (+5) |
| [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) | 295 (11-19) | 297 (+2) |
| [What's New in PHP 8.6](https://www.php.net/releases/8.6/en.php) | 249 (11-19) | 294 (+45) |
| [Genie 4 is now available](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/) | 286 (11-19) | 293 (+7) |
| [Rust changed me as a developer](https://blog.startifact.com/posts/how-rust-changed-me/) | 291 (11-19) | 292 (+1) |
| [Nvidia was in trouble before the Jensen Huang mess](https://www.wired.com/story/nvidia-was-already-in-trouble-before-the-jensen-huang-mess/) | 289 (11-19) | 290 (+1) |
| [Distributed, high-performance blob storage on SQLite](https://zerodha.tech/blog/high-performance-distributed-blob-storage/) | 224 (11-19) | 286 (+62) |
| [Why is Gemini 4 Carbon taking so long?](https://kernel.dev/blog/why-is-gemini-4-carbon-taking-so-long/) | 274 (11-19) | 285 (+11) |
| [Why 3dfx 1 cards had such a washed out color output?](https://twitter.com/id_aa_carmack/status/2122478083319992513) | 285 (11-19) | 285 (+0) |
| [Archive Team is archiving the Apple Support Community](https://wiki.archiveteam.org/index.php/Apple_Discussions) | 266 (11-19) | 268 (+2) |
| [Comcast's "fiber-powered Wi-Fi" is cable, AT&T says in fal…](https://arstechnica.com/tech-policy/2026/11/comcast-falsely-advertises-cable-internet-as-fiber-powered-att-lawsuit-says/) | 262 (11-19) | 264 (+2) |
| [Tor Project Issues Rapid-Response DoS-Defense Fix Amid Sus…](https://forum.torproject.org/t/security-release-0-4-9-17/22454) | 254 (11-19) | 254 (+0) |
| [DaisyRose-27B](https://www.radixark.com/blog/daisyrose-27b) | 247 (11-19) | 251 (+4) |
| [Show HN: ExitPath – Open-source ways out of Slack, Notion…](https://exitpath-ruddy.vercel.app/) | 247 (11-19) | 251 (+4) |
| [If an App Asks for Full Disk Access or System and App Prot…](https://support.apple.com/en-us/149699) | 251 (11-19) | 251 (+0) |
| [Show HN: Take Voyager 1 apart, down to a single memory chip](https://rshekhar.com/voyager/) | 234 (11-19) | 238 (+4) |
| [A Perfect SimCity](https://www.jeffquast.com/post/a-perfect-simcity/) | 235 (11-19) | 235 (+0) |
| [VisualBasic.World: A gallery of Planet Source Code program…](https://visualbasic.world/) | 228 (11-19) | 230 (+2) |
| [Squircles](https://linebender.org/wiki/curves/squircle/) | 228 (11-19) | 230 (+2) |
| [Researchers track whole body movement with just a smartwatch](https://news.cornell.edu/stories/2026/11/researchers-track-whole-body-movement-just-smartwatch) | 227 (11-19) | 227 (+0) |
| [Advancing chip design with OpenAI models](https://openai.com/index/advancing-chip-design-with-our-models/) | 219 (11-19) | 224 (+5) |
| [My favourite modern NES games](https://jordi.inversethought.com/blog/25-of-my-favourite-modern-nes-games/) | 223 (11-19) | 224 (+1) |
| [Show HN: Alloy CSS, dialogs, menus and tabs that work with…](https://alloyhtml.com/example.html) | 210 (11-19) | 211 (+1) |
| [Web Browser Engineering (2021)](https://browser.engineering/) | 200 (11-19) | 200 (+0) |

## 主线脉络

今天的三条暗线彼此相连，核心都指向“验证”。

数学界刚刚展示了人类所有学科史上最快的公信力机制。周四出现一项宣称，周五发布可供机器检验的证明，到周六 Lean 与 Mathlib 社区便已认证该命题，用三个独立内核重新校验了证明，并将该定理与经过形式化审定的 RH 命题完成了比对。没有任何人通读过它。证明长达 1700 万行，其证明策略至今仍是 Zulip 讨论串上一个悬而未决的研究课题。我们在工业尺度上发明了一种“知其然却不知其所以然”的求真方式，而这套机制的缔造者也相当审慎地界定了它能说明什么、不能说明什么。不妨将其与安全板块对比：一周内曝出三个内存安全 CVE，其中一个需要 1.5 GB 输入才能触发却被评了 9.8 分，另一个五年前已在下游修复却从未回传上游。验证远未成为已解决的问题；它如今是一个覆盖极度不均衡的问题。

第二条暗线是资金面追了上来。纳斯达克在一周内回吐 2026 年全部涨幅，Anthropic 创纪录的 IPO 在上市次日收在发行价附近，而据报道 SEC 正在审查那家几乎为整个行业定锚估值的芯片公司的账目。耐人寻味的细节在于流动性逻辑：史上最大规模的上市非但没有为该板块带来增量资金，反倒可能从板块内抽走了现金。与此同时，发布列车如期驶出——PostgreSQL 19、FFmpeg 9.1、PHP 8.6——总共不过 30 条评论。万物赖以运转的基础层正在被悄无声息地维护着，而万物赖以定价的资本层则度过了极其喧嚣的一周。

第三条暗线关乎身处中间地带的人。一名拥有 15 年经验的资深工程师拿不到面试，即将去披萨店当经理。开发者在毫不知情的情况下被推上了架构审查岗，如今只能在 diff 里而非自己的代码中揪出耗时 15 秒的网络往返。一篇认为审查能力不练就会退化的文章，引来了 179 条反驳评论——其中多数人早已不再写代码。一名荣誉学位学生被告知她的报告写得好，*正因为*那是她自己写的。还有一位笔记本损坏的顾客，在闹大起效后主动删掉了自己的投诉，这精准说明了究竟哪条售后渠道才真正管用。这一切都是同一场转型在不同座位上的投影：工作并没有消失，它只是转移了位置，却没人事先发过一份通知。
