---
title: "Hacker News 首页精选 — 2026年12月6日"
pubDate: 2026-12-06
description: "密码学迁移传闻终于有了具体数值，一台二手 5G 路由器到手时已预装了别人的 VPN，而超过 200 点的 141 篇报道中有 109 篇是榜单此前已经读过的内容。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

太平洋标准时间 13:00，排名前 500 的条目中有 141 篇突破了 200 点。其中 109 篇曾出现在过去六期综述中，32 篇为新上榜内容。

前三名变动不大：NSA 公告 2,776 点（+6），巴菲特那篇 2,114 点（+3），Amazon Ergo 1,829 点（+2）。但它们身后的条目涨幅明显。Anthropic/OpenAI 密码学声明从 563 升至 1,209，“Your Attention Costs $100k” 从 928 升至 1,221，Mistral Vibe 从 220 升至 476，OpenSSH 默认密钥类型变更则从 461 升至 621。当头部固化而第二梯队持续攀升时，榜单本身就在说明哪些议题人们仍在争论，哪些大家已经读完翻篇了。

今天的新内容大体可分为四类。密码学风波终于有了算术推演——一条附带实际安全强度折损估算的传闻、一个将混合 ML-DSA 合并进 OpenSSH 的提交，以及一个存在了二十年、结果恰好落在 DKIM 底层的 Debian bug。智能体（Agent）工程依然贡献着全站最扎实的技术写作：拿原始事件日志作基准测试的记忆系统、一份归纳模型构建 UI 时高频视觉坏毛病的清单，以及一架由前沿模型以 6 秒反应时间操控飞行的无人机。第三类关乎机构与商业：Anthropic 被指并不相信自己给出的末日概率数字、OpenAI 首席财务官将单日广告收入简单年化、Intel 的勘误说明。除此之外，还有一个 589 点的网站，专门展示裹在毛巾里的猫头鹰照片——面对上述一切，这或许才是最恰当的回应。

## 腾讯开源模型解决了 140 道数学开放问题中的 65 道 — 631 点

**631 点** · 244 条评论 · [hy.tencent.ai](https://hy.tencent.ai/research/hymath?langVersion=en) · [HN 讨论](https://news.ycombinator.com/item?id=50784883)

腾讯混元（Hunyuan）团队发布研究页面，宣称其系统解决了 140 道数学开放问题中的 65 道：其中单独使用 Hy4 模型解出 52 道，将 Hy4 与其多智能体定理证明框架 HyProver 结合后又多解出 13 道。该落地页是一个 JavaScript 外壳，对非浏览器客户端仅返回十个字符，因此此处的数字均来自 HN 讨论串及其中附带的结果仓库，而非公告页面本身。

真正关键的定性不在宣传页里，而在第一条评论中。这些模型并非靠人们通常理解的“推理”去解题。它们把 Lean 当作试错反馈回路：生成证明、让编译器报错拒绝、再重新尝试，直到耗尽 token 预算为止。这次发布的真正主角是 Lean 加上一套构建精良的测试与调用框架，而不是模型本身。这固然是一项实实在在的成果，但比“开源模型做数学”要窄得多——它意味着结果受限于机构愿意为单道题目投入多少算力，以及该问题本身能否被形式化。

有两个细节值得记下。一位自行运行 Lean 形式化基准测试的评论者报告称，在 74 题子集上 Hy4-Flash 的通过率为 32%，而 Astra 6.2 为 74%，可见该基座模型在 Lean 上表现不错，但尚未达到前沿水平。另一位评论者指出，Hy4 总参数量为 800B、激活参数为 50B——只有与之对比的模型体量的三分之一。此外，结果仓库里没有任何索引：65 个文件夹，每个都必须打开 `Problem.md` 才能看清到底解出了什么。想核实他们的说法，只能自己动手逐个查验。

## 裹在毛巾里的猫头鹰 — 589 点

**589 点** · 56 条评论 · [owlsintowels.org](https://owlsintowels.org/) · [HN 讨论](https://news.ycombinator.com/item?id=50761662)

野生动物救助员会用布巾把猫头鹰裹起来，以便在不伤及鸟类或操作人员的前提下进行称重、治疗和喂食。有人把这些照片做成了一个网站。整个网站就只有这些：一格格裹在毛巾里的猫头鹰，每只都有名字，有些还附着一行简注。Rocket，心灵融化者。一只翅膀折断的棕榈鬼鸮。一对神情正如你所料般满脸愤懑的雪鸮。

讨论串讲的其实不是猫头鹰，而是一个事实：一个网站至今仍能做到名副其实，而这件事本身在今天已经稀罕到足以登上首页。有评论者自该站 2021 年上线以来就一直存着链接，专门发给心情不好的人；另一位说它让人想起早期的互联网。两者说得都对，也都不是小事。

## 智能体记忆的“苦涩教训” — 510 点

**510 点** · 158 条评论 · [hatchery.build](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory) · [HN 讨论](https://news.ycombinator.com/item?id=50779419)

销售智能体运行时的 Hatchery 认为，整整一类专用记忆系统——包括摘要器、图存储和整合流水线——都是误入歧途，直接让智能体在自身的逐字原始事件日志上使用 SQL 和全文检索，表现能击败上述所有方案。他们在自家博客上给出的数据确实很难让人视而不见：在 DolphinBench 上取得 85.7%、单次运行成本 $4.73，而 Graphon 为 84.0%（$11.84），Mem0 为 70.7%（$96.21）。LongMemEval V1 达到 94.6% 和 92.2%，并在 BEAM 最高达 10M token 的全部四个上下文规模档位中领先。在 LongMemEval V2 上他们得到 79.8%，仅次于得分 81.2% 的 AgentRunbook-C——而后者同样只是在记录文本上直接跑 grep。

他们提出的核心机制在于压缩时机。几乎所有记忆系统都在写入时压缩，所用的模式在没人知道未来会问什么之前就已定死。而在原始日志上检索则把这一决策推迟到查询时——也就是问题真正明确的那一刻。他们勾勒了一个三层结构——物化视图、索引、不可变日志——本质上就是一套缓存层级，这也是为什么事后回看显得理所当然。

真正该怀疑的是基准测试，而不是这套论点。现有测试奖励的是把明确说过的事实检索出来；它们并未考察另一种情形——即正确答案要求注意到相隔十二个月的两次会话彼此矛盾。有位评论者恰恰提出了这一反驳，并且一针见血：所谓的“事件处理相比原始日志毫无优势”只成立*在先进模型上*，这反映的是测试集分布的特征，而不是记忆机制的本质。另一个破绽在于随模型提升而显现的扩展结果——从 87.2% 升到 90.5% 再到 93.8%——这既是文章最有力的证据，也是它的软肋，因为它说明该方法的价值随模型能力同步波动，而且跑这套基准测试的恰恰就是卖这套日志系统的公司自己。

## LLM 界面的“坏味道”及规避方法 — 498 点

**498 点** · 234 条评论 · [gist.github.com](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb) · [HN 讨论](https://news.ycombinator.com/item?id=50783703)

这篇 GitHub Gist 给过去两年里大家一直见到的现象起了个名字。开篇的比喻来自电影：最糟糕莫过于毫无动机的运镜。模型做出的正是数字世界里的同款动作——为了视差而视差、环境紫色光晕、一颗不断闪烁的绿点用来暗示某个地方有某个东西正在运行。如果一个界面元素既没告诉用户这工具能做什么，也没告诉他们身处何处或下一步该点什么，那它就是噪音。

其中最具实用价值的是分类清单，因为唯有把一种“坏味道”命名出来，才能在代码评审中把它清理掉：等宽字体“眉标”与战术风装饰件（每个标题上方那个小小的 `SYSTEM / ONLINE` 标签）、智能体内部推理过程溢出到面向用户文案里的上下文泄漏、闪烁徽章与伪造遥测数据、千篇一律的紫色极光单调美学、卡片套卡片的“指甲盖”式嵌套卡片、过度的 emoji 装饰，以及作者称为“学习小组泔水（study-group slop）”的表演性营销文案。

对成因的诊断则更有意思：分布趋同（每个模型都见过一模一样的 shadcn 仪表盘）、RLHF 对浮夸风的奖励（标注员偏爱更花哨的结果），以及智能体在画布上“自言自语”导致的上下文泄漏。最后这一点解释了任何用智能体交付过产品的人都熟悉的典型故障——模型把自己的设计思路直接写进了产品文案里。解决办法不是换个更好的模型，而是在提示词里立规矩，外加一个肯动手删东西的评审者。

## OpenBridge：面向工业人机界面的开源设计系统 — 489 点

**489 点** · 111 条评论 · [openbridge.no](https://www.openbridge.no) · [HN 讨论](https://news.ycombinator.com/item?id=50778049)

这是一套来自挪威、面向海事与工业操作员界面的开源设计系统：包含 Figma 组件库、Web 组件、专为远距离一瞥即可辨识而设计的图标集，以及公开发布的设计案例。该项目自 2017 年起由挪威研究理事会和欧盟资助运行——这大概也是控制室软件设计标准唯一能获得资金支持的方式。

它能登上首页，是因为坐到过人机界面（HMI）前的人都认得清这里面的老问题。工业界面往往由控制工程师编写，靠功能清单来兜售，再照着一份根本不管操作员凌晨三点能不能找到报警复位键的功能规格书去验收。OpenBridge 为视觉层提供了一套免费且经过研究验证的基线，而一套免费基线的价值比听起来更大——它让评审者有了一个不靠个人审美拍脑袋的参照物。

它解决不了的是真正困难的那部分。设计系统治不好让 400 条常驻报警把操作员淹没的报警策略，替代不了 ISA-18.2 报警合理化流程，也生成不了受监管现场做计算机化系统验证（CSV）所需的追溯证据。应该把它视为已验证系统的 UI 层，而非验证本身。此外，组件的实际水平取决于其合规实现程度：在把它们交到戴着手套的操作员面前之前，先去 Storybook 里核查一遍其无障碍和键盘导航的真实表现。

## 本地模型现在已经足够好用了 — 440 点

**440 点** · 371 条评论 · [potluria.com](https://www.potluria.com/blog/local-models-are-good-enough-now) · [HN 讨论](https://news.ycombinator.com/item?id=50783316)

Alec Potluri 在几个月前 Qwen3.8-27B 发布时取消了自己的 Claude 订阅，理由是这个模型几乎能解决他工作领域里的所有任务。文章刻意把受众限定在已经重度使用 LLM、且只在乎算力归属权的人身上，并不打算说服任何人。

评论区的反驳比文章本身更精彩。高赞第一条回复直接发出警告，称这种体验并不具有普遍性：Qwen3.8-27B 只是*在同尺寸下*表现出色，读者切忌凭某一位开发者的个案体验就跑去买 GPU。另一位评论者指出，内容几乎一模一样的文章每六个月就会冒出来一篇——六月份那篇吹的是 Gemma 4 26B——这要么说明本地模型确实在稳步进步，要么说明“够用了”的参照系不过是你上一次用过的那个模型。至于经济账的反驳则无人能够作答：云端推理一直在降价，内存和 GPU 却没有，因此本地部署只有在你连续多年维持重度日常使用、且撑过硬件贬值速度高于模型迭代速度的周期时才可能回本。

比标题更站得住脚、也更有用的说法要克制得多：为自己的工作流建立一套评测集，如果 27B 模型加上靠谱的调度框架能够通过评测，你就从自己的依赖图谱里剔除了一家外部供应商。这是出于隐私与系统韧性的考量，目前还算不上成本账。

## 第三个移动操作系统很有必要，但没人造得出来 — 436 点

**436 点** · 394 条评论 · [blog.ovalerio.net](https://blog.ovalerio.net/archives/3359) · [HN 讨论](https://news.ycombinator.com/item?id=50776982)

Gonçalo Valério 把日常主力手机从 Android 换成了 Ubuntu Touch，原本以为会折腾整个周末，结果不到一小时就装好了。由此写成的这篇文章落款为 10 月 25 日——也就是说这是一篇六周前的旧文今天又被翻了出来，而这本身就是现象的一部分：人们总在一遍遍重新发现，替代方案比过去更近了一步，但依然够不着。

他的论点并不是说 Ubuntu Touch 已经成熟，而是认为软件组件如今都已齐备，唯一欠缺的是硬件支持，而能补上这一环的只有监管机构或国家力量。讨论串整体表示赞同，但在实现路径上分成两派。一派认为你必须成为一家垂直整合的公司——像 Apple 和 Google 那样把操作系统和手机一起做出来，嫁接在别人硬件上的路永远走不通。另一派则认为引导加载程序（bootloader）和驱动困境是法律问题而非工程问题，而且如今只要让 AI 助手帮忙考古旧驱动，在未受支持的设备上跑通 postmarketOS 不过几个小时的活。

两派其实只是从不同侧面描述同一堵墙。第三个移动操作系统需要应用生态，应用需要用户，用户需要硬件支持，硬件支持则需要一家制造商敢于与掌控分发渠道的两大巨头对赌。这个死循环已经锁死了十五年，再多的热情也没能撬开。顺着讨论串坦诚看去，鸿蒙（HarmonyOS）是唯一拥有真实用户基数的第三大移动操作系统，而它能存在，靠的是产业政策的强力推进。

## 是的，P-256 大概真悬了 — 397 点

**397 点** · 216 条评论 · [int08h.com](https://www.int08h.com/post/how-cooked-are-your-keys/) · [HN 讨论](https://news.ycombinator.com/item?id=50775795)

本周的密码学传闻终于有了一个具体数字。流传的说法是一种新算法将 *N* 位椭圆曲线密钥的安全强度从 *N*/2 位降到了 *N*/3 位。对于如今无处不在的 256 位曲线而言，这意味着实际安全强度只有 85 位，而非大家普遍假定的 128 位——整整损失了 43 位，而在对数尺度上这绝非舍入误差。

文章作者谨慎地表示自己并不清楚事态究竟有多严重，也没有任何公开论文说明到底发生了什么。他做的是把这一周的时间线拼凑起来——NSA 公告、联合声明、OpenSSH 提交记录、研究人员被告知避开可攻破密码学的数学方向——并得出结论：圈内普遍倾向于认为安全强度出现了大幅下降，但波及范围尚不明确，包括其他曲线、FROST、VOPRFs、BLS 签名以及配对运算（pairings）。用于推演情景的第二部分目前尚未动笔。

John D. Cook 在同一天发表的[另一篇文章](https://www.johndcook.com/blog/2026/12/05/dlp-attack/)做了大家都想看的部分：85 位在现实中究竟意味着什么。它并不等于立刻被攻破，而是意味着一次攻击所需的能量大致相当于煮沸一座湖泊——他粗略估算的成本区间在 $10 million 到 $1 billion 之间，并附带说明，专用硬件的假设主导了最终答案。文中还赞同地引用了比特币研究者 Justin Drake 的一句话：如果你的资产低于 $10 million，目前还不需要采取任何行动。

需要牢记的是，密码学里的“被攻破（broken）”指的是“比原先以为的更弱”，而不是“今天下午就能遭攻击”。这场迁移代价高昂，推动它的是一份未引用任何论文的政府公告，而真正的数据只能由盯着代码提交记录的人从传闻里反向拼凑出来。靠这种方式来运转互联网基础设施确实怪异，但这正是眼下正在发生的事。

## Anthropic 并未践行自己的理想 — 396 点

**396 点** · 276 条评论 · [lesswrong.com](https://www.lesswrong.com/posts/Drj97tmuiWF3e9Xya/anthropic-is-not-living-up-to-its-ideals) · [HN 讨论](https://news.ycombinator.com/item?id=50777628)

Nate Soares 于 11 月 19 日将这篇文章作为 Substack 链接帖发布，过了两周半才登上首页。其核心论点在于：Anthropic 管理层宣称超级智能有相当大的概率毁灭全人类，并以此为由继续推进研发——既然列车停不下来，最安全的做法就是由自己来开，好过交给竞争对手。Soares 的反驳并非认为这一前提错了，而是指出：把责任揽到自己身上，意味着你有义务去改变局势本身，而不仅仅是在既定局势中当那个“最不坏的参与者”。

具体的指控集中在公关口径上。文中举的例子是 Dario Amodei 在接受 Anderson Cooper 采访时，被直接问到是否真切相信 AI 可能毁灭全人类，他却转而质疑一名前员工的动机——该员工随即否认了这一说法——接着又称事情失控的概率“没那么高”，这与他自己曾给出的 25% 估算并不相符。Soares 将此与真正坦诚的回答作了对比：是的，而且这就是我个人拿你们的性命去冒的风险。

有两点需要打折看待。Soares 掌管着 MIRI，该机构在立场上天然希望 AI 实验室被叫停，至少也要在舆论上吃瘪。此外，这篇文章谈的是话术而非模型能力——文中没有任何内容证明 Anthropic 的模型比别家更危险。但当一家公司获准继续研发的合法性完全建立在“我们更负责任”之上时，话术本身就是全部产品；而一段 CEO 拒绝重申自己先前概率估算的公开访谈记录，是客观事实，而非刻意剪辑的叙事框架。

## MAI Transcribe 2.5 — 392 点

**392 点** · 120 条评论 · [microsoft.ai](https://microsoft.ai/news/mai-transcribe-2-5/) · [HN 讨论](https://news.ycombinator.com/item?id=50780836)

Microsoft 的语音模型现已支持在单次请求中传入 10,000 个关键词提示，覆盖 65 种语言，处理一小时音频耗时不到六秒，每小时定价 $0.10。其卖点直指专业术语：药品名称、SKU 编号、股票代码、街道名称和产品目录。任何见识过转写模型把一个化学名称拆成三个毫不相干词汇的人，都明白关键词偏置（keyword biasing）才是真正管用的特性；而“关键词容量是竞争对手的十倍”这类数字极易核验，因此大概率属实。

评论区比发布公告更有参考价值。有团队将其接入 Microsoft Graph 会议音频并写入 S3，反馈在说话人归属识别上击败了他们测试过的所有方案。另一些人则追问公告避而不谈的两个问题：能否处理方言，以及能否本地私有化部署。一位瑞士德语用户指出，方言识别正是整套商业场景的核心，而该模型在这方面尚未经检验；另一个在本地用 Whisper 以 15 倍实时速度转写会议的团队表示，他们绝不会把音频上传到云端服务，因此价格再低也与他们无关。

这才是语音模型真正的竞争版图。每小时成本和干净英语下的词错误率已经解决到不再是决定性因素的程度，数据驻留合规性与重口音识别准确率才是。

## OpenSSH 合并混合后量子签名 ML-DSA-87 — 387 点

**387 点** · 137 条评论 · [github.com](https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94) · [HN 讨论](https://news.ycombinator.com/item?id=50781297)

openssh-portable 中的一项提交新增了 `KEY_MLDSA87_P384` 和 `KEY_MLDSA87_ED25519`——将后量子签名 ML-DSA-87 与传统 ECDSA P-384 或 Ed25519 绑定在一起的复合密钥——并附带新的密钥文件路径、`ssh-mldsa-eddsa.c` 以及内嵌引入的 `libcrux-mlkem-mldsa.c`。这是本周早些时候 OpenSSH 后量子路线页面的实质跟进，而且是以代码而非空头公告的形式落地的，顺序很正确。

采用的是复合方案而非纯后量子方案，这一点值得弄清。混合签名只有在两部分都通过验证时才算有效，因此无论新的格密码数学基础被攻破，*还是*旧的椭圆曲线数学基础被攻破，该方案都能顶住。考虑到本周正传出椭圆曲线安全冗余缩水的传闻，把传统算法与后量子算法并行打包并不是叠床架屋式的过度防御，而是唯一能同时抵御两种失效模式的配置。

代价也是实打实的：混合密钥和证书体积大得多，握手报文随之膨胀，新的文件路径也意味着这是一种全新的密钥类型，而非对现有密钥的平滑替换。任何计划在全机群范围内推广的人，在默认它“零成本”之前都应该先算一笔报文大小账。此外，该提交目前尚未附带发行说明，因此应将其视作演进方向，而非周一就能上线部署的成品。

## Apple 将沃伦·巴菲特放上官网首页 — 341 点

**341 点** · 206 条评论 · [apple.com](https://www.apple.com) · [HN 讨论](https://news.ycombinator.com/item?id=50732263)

连续几天里，Apple 官网首页挂出了对 12 月 1 日逝世、享年 96 岁的沃伦·巴菲特的悼念页面，目前已经撤下；存档链接留在讨论串里。Apple 极少这样做。注意到此事的评论者与其说是被这份情意打动，不如说是对“它居然这么做了”感到意外。

这件事之所以打动人心，是因为 Berkshire 持有的 Apple 仓位正是巴菲特公开表示最得意的一笔投资——他在 2025 年就直言，Tim Cook 为 Berkshire 赚到的钱比他自己一辈子为 Berkshire 赚的还多。一家靠品味和设计立身的品牌把最大的外部股东放上首页，随后又悄然撤下：如果一种企业致意真的是致意而非营销活动，本就该如此克制。

当然也有没那么感性的解读。Apple 首页是互联网上最昂贵的零售橱窗，把它让出来几天，反映的是品牌定位的取舍。而且这种礼遇，是做给某位股东的家人看的，而不是做给所有股东看的。

## OpenAI 首席财务官将单日广告收入简单年化 — 320 点

**320 点** · 174 条评论 · [twitter.com](https://twitter.com/ns123abc/status/2128911006709457268) · [HN 讨论](https://news.ycombinator.com/item?id=50784182)

一段 OpenAI 首席财务官的访谈片段显示，她解释称所谓的“$3 billion 广告年化运行率（run rate）”是用单日收入乘以全年天数推算出来的，且她并不预期这一数字能在短期内维持。引发风波的《华尔街日报》报道只写了 ChatGPT 的广告业务“近期年化收入达到 $3 billion”；直到这段视频流出，分母才真正浮出水面。

公允一点的看法——也有评论者这么指出——是她毕竟坦白交代了口径，而不是藏着掖着。不那么客气的看法同样显而易见：把一天的营收乘以 365 算不上什么运行率，那只是挑了个顺手单位做出来的推演；而且说出这句话的是一家正忙着融资、同时又传出未达营收目标消息的公司。这两面都成立。这个数字不是谎言，而是一个专为了方便被媒体引用而挑选出来的数字。

讨论串里更切中要害的是那个略显枯燥的问题：当这套表述撞上上市招股书 S-1 时会怎样。如果公司已经上市，还把单日营收描述成年度运行率，那句话会直接成为呈堂证供（Exhibit A）。未上市公司可以这么说话，上市公司不行——而当前大量 AI 领域的金融叙事，恰恰就栖身于这两种话语体系的落差之间。

## 盖亚（Gaia）空间望远镜第四次数据发布 — 317 点

**317 点** · 112 条评论 · [esa.int](https://www.esa.int/articles/about-us/directorates/science/gaia/gaia-unveils-two-billion-star-map-of-our-galaxy-and-beyond) · [HN 讨论](https://news.ycombinator.com/item?id=50780204)

Gaia 的第四次数据发布（Data Release 4）是该任务首个*主发布（principal release）*而非阶段性预览，囊括了这颗探测器十一年间观测总量的一半：二十亿颗恒星、它们的位置与自行运动，以及迄今规模最大的银河系及其邻近区域巡天数据。

有两组数字值得带走：数千颗新的系外行星候选体，以及休眠黑洞数量从 3 个跃升至 23 个。新发现的休眠黑洞质量均超过 5 倍太阳质量，它们不是靠辐射被看到的，而是通过其引发伴星的摆动被间接测出的。其中两颗创下了纪录——一颗是已知质量最大的休眠黑洞，达 37 倍太阳质量；另一颗则是已知距离地球最近的休眠黑洞。“系外行星候选体”指的毕竟只是候选体；逐一确认的工作将耗去其他研究者整整十年。

这件事在天文学圈之外同样重要，因为 Gaia 就是基准参考系。银河系内几乎所有天体距离测量都要向它校准，因此一次主发布相当于重设了大量已发表天体物理学论文的误差棒。评论区争论的也正是这一点——哪些距离数据要改写，哪些论文如今因此偏离了几个百分点。

## 我把一台 $100 无人机交给了 Claude — 312 点

**312 点** · 118 条评论 · [oleksgorpynich.com](https://oleksgorpynich.com/blog/claude-drone) · [HN 讨论](https://news.ycombinator.com/item?id=50778976)

整套系统刻意做到极简：一台廉价室内无人机以 30fps 推流 960×720 H.264 视频，通过 UDP 每秒上报十次遥测数据，再由 Claude 根据最新画面决定下一步动作。提示词只有一句话——这个房间某面墙上挂着一幅画，起飞、环顾四周、移动直到画面居正，然后结束。安全兜底全靠外围框架：Depth Anything V2 将每一帧图像换算成米级深度，防碰撞护栏拦截任何终点距离障碍物小于 0.35m 的指令，帧匹配器则防止模型在根本没找到目标时谎称已经找到。

真正的看点在于延迟数据。取帧耗去半秒，深度模型耗去 0.1 秒，Claude 思考耗去 5.6 秒，再加上无人机执行动作所需的两到三秒。每一步大约九秒，其中绝大部分时间花在模型上。这算不上飞控，充其量是个反应极慢的监工，在自己慢悠悠思考时让底下的机器悬停原地等下一组航点。

文章没有报告成功率，单个房间里跑通一次也算不上充分证据，因此实事求是的结论比标题要克制得多：通用大模型加上深度估计器与安全护栏，如今已经足以尝试过去需要大量定制几何算法才能完成的室内空间任务。评论区给出了颇有参照价值的对比——DARPA 办了多年的地下与室内无人机挑战赛，当年获胜的技术流水线背后是正儿八经立项资助的科研项目；而在这里，不过是一个周末加一路视频流。评论区同样给出了中肯的泼冷水：Depth Anything 在室外的误差大约在 ±10 米量级，所以文章末尾展望的“飞行机器人未来”套用不了这套东西。

## 破译苏黎世一家律所橱窗上的密码铭文 — 292 点

**292 点** · 52 条评论 · [dogatekin.com](https://www.dogatekin.com/blog/zurich-cryptogram/) · [HN 讨论](https://news.ycombinator.com/item?id=50785014)

Höschgasse 电车站旁一栋建筑的橱窗里刻着六块由自造符号组成的饰板，作者对着照片手工抄录下来，将其按简单替换密码处理。他先破译了最短的那块饰板，结果发现那正是说明来历的题跋：“奉苏黎世法律专家 Silvanus 与 Albanus 之命立”，落款 2015 年。Silvanus 源自 *silva*（森林，德语 Wald），Albanus 源自 *alba*（白色，德语 Weiss）。这栋楼的业主正是 Walder Wyss 律所。

其余五块饰板破译出来是奥维德《变形记》（*Metamorphoses*）第一卷中讲述人类四世代的第 89 至 150 行——起句为 *Aurea prima sata est aetas, quae vindice nullo*，止于 *ultima caelestum terras Astraea reliquit*。一家律所委托制作了一首讲述人类黄金时代与衰落的拉丁诗，编成密码嵌在电车窗齐平高度的橱窗里，静静待了十年，直到某位带着笔记本又有耐心的路人经过。

这篇文章值得读的不是谜底本身，而是解题过程：它干净利落地展示了当密文较短、字母表不大且明文文本可猜时，频率分析与模式匹配究竟能走多远。

## Intel 超线程勘误说明 — 280 点

**280 点** · 130 条评论 · [tldrdailynews.com](https://tldrdailynews.com/news/technology/technology/intel-confirms-unfixable-hyper-threading-flaw-in-alder-raptor-and-meteor-lake-cpus-blwieqih1m) · [HN 讨论](https://news.ycombinator.com/item?id=50781892)

原链接页面无法加载——该聚合站的 URL 返回了 404——因此这里的信息源自替大家做完溯源的讨论串：原始报道刊载于 TechPowerUp，而权威出处是 Intel 自己的勘误文档。按 Intel 的措辞，启用超线程（Hyper-Threading）后，当同一核心上的另一个逻辑线程在特定微架构条件下执行长延迟指令时，当前逻辑线程可能会遭遇指令执行延迟。

全部事实也就这么多。这是一条勘误（erratum），意味着它是记录在案的规格偏离，并附带了明确规避方法（禁用 HT），而非安全漏洞披露。媒体标题正是做足了这两者之间的文章：从“微码更新无法改变调度器时序行为”这个意义上讲，“无法修复（unfixable）”没错，但整份文档压根没说该延迟可被用于攻击，原标题里的“缺陷（flaw）”一词可谓用力过猛。评论者问出了真正关键的问题——所谓“特定微架构条件”是否意味着存在共享资源侧信道——但讨论串里没人能给出答案，因为勘误文档本身并未说明。

受影响的产品线包括 Alder Lake、Raptor Lake 和 Meteor Lake。对于在共享或多租户环境中运行这些处理器的人而言，缓解手段与 2018 年以来别无二致，代价依然是吞吐量下降。而对其他人来说，这算是一记提醒：同步多线程（SMT）历来是一项伴随着安全攻击面的性能优化技巧，而且厂商对它的书面记录往往藏在勘误表里，不会大张旗鼓发公告。

## 为什么不用 Rust 重写 ESLint — 267 点

**267 点** · 255 条评论 · [github.com](https://github.com/eslint/eslint/discussions/21626) · [HN 讨论](https://news.ycombinator.com/item?id=50773224)

Nicholas Zakas 回答了这个被反复追问的问题，而答案关乎组织而非技术。ESLint 从未有过全职维护者。产出最高的团队成员每周投入大约十小时，大多数人更少。用任何语言重写都意味着在已经耗尽可用工时的日常维护之上，再叠加一个历时数年的大工程——在任何可行方案里，都不可能一边推进重写一边维持现有产品持续交付。

第二个原因在于贡献者构成。核心团队和贡献者梯队都是喜欢写 JavaScript 的 JS 开发者；新贡献者遇到功能缺口时，无需切换技术栈就能用自己熟悉的语言修补。转向 Rust 会把潜在贡献者池子收窄到熟练掌握 Rust 且能手写解析器的那小撮人，同时疏远撑起整个项目的现有志愿者。

最直接的反驳是 Biome 和 oxlint 已经存在且速度极快，生态完全可以绕开 ESLint。这没问题，Zakas 自己也这么说——维护者的职责不是赢下一场编程语言之争，而是靠志愿者的工时，让数以百万计构建流程所依赖的工具稳定运转下去。任何曾在代码评审里随口说过“直接重写得了”的人，都该记住这个大实话：重写反而是容易的那一半，人手与组织才是全部问题所在。

## 一台二手 5G 路由器到手时已装着别人的 VPN — 252 点

**252 点** · 116 条评论 · [blog.euhe.eu](https://blog.euhe.eu/posts/second-hand-router-backdoor/) · [HN 讨论](https://news.ycombinator.com/item?id=50772179)

作者在捷克一家分类信息网站上买了一台二手的 Telstra 5G Modem 2（型号为 Arcadyan AW1000 Ultra），通过 SSH 登录后发现它早已接入了一个 Tailscale 网络，被配置为出口节点（exit node），并将他自己的局域网网段 192.168.1.0/24 作为子网路由向外广播，且关闭了密钥过期。该节点在 tailnet 中的设备名是 `telstra-black-` 加上他的姓氏。节点创建于 11 月 25 日 13:59——正是他首次给卖家发消息的当天，比双方谈妥价格还要早一天。

真正让人警醒的正是这个时间戳。在交易尚未敲定前，这台路由器就已经被配置进某人的 tailnet、以买家的姓氏命名，并指向买家的内网网段。不管卖家作何解释，这台设备都是专门为即将接手它的人预先准备好的。文章还记录到该设备在所有网络接口上都监听着一个免密 root shell——不过这属于另一类、也更常见的糟糕现状。

后续部分才是最具实用价值的：第二篇记录了如何将 Linux 6.12 和 OpenWrt 移植到这块主板上。二手运营商硬件之所以便宜，是因为它本质上就是装着调制解调器的电子垃圾；固件沿用运营商出厂版本，管理凭据往往同批次共用，而且从来没人审计过里面的任何代码。请把二手路由器视作一台恰巧会转发数据包的不可信计算机。

## 线粒体究竟有多“热” — 248 点

**248 点** · 99 条评论 · [matthewleighton.substack.com](https://matthewleighton.substack.com/p/how-hot-are-mitochondria) · [HN 讨论](https://news.ycombinator.com/item?id=50716565)

2018 年，一个研究团队利用名为 MitoThermo Yellow 的荧光探针（它会在细胞器内富集，并通过发射光强度反映温度），测出线粒体温度高达 50°C，而细胞其余部分为 38°C。这一结论按理说本不可能成立：粗略的传热估算显示，活细胞内部出现如此悬殊的温差与物理规律相差大约八个数量级。这一矛盾甚至有了专有名称——“热线粒体悖论（hot mitochondria paradox）”，并且一直悬而未决了八年。

这篇文章是我读过的对该悖论最好的解释，因为它做了大多数科普文章都会跳过的一步：追问当你用单个分子而不是温度计去测量时，“温度”究竟意味着什么。热力学平衡态下的各种温度定义彼此一致，但活细胞里的荧光探针并不处于平衡态。作者提出的假说是，线粒体内部的非平衡涨落导致探针报出高于局部平均温度的读数——也就是说，出偏差的正是“温度计”本身。

文中小心地将其表述为假说，而非定论。但它的推理链条可供检验，背后的涨落物理学也已成熟，且由此重新框定了整个问题：如果探针确实读数偏高，那么过去十年间“线粒体高温运转”的一系列结论都需要重新审视；如果探针没有测高，那就说明现有的传热估算以某种尚未有人解释清楚的方式错了。无论哪种结果，都比标题里的那个数字本身更有意思。

## 仍有 96 个域名还在用 2008 年 Debian 漏洞密钥签名邮件 — 235 点

**235 点** · 38 条评论 · [dreamstation.systems](https://dreamstation.systems/personal/dkimdebian.html) · [HN 讨论](https://news.ycombinator.com/item?id=50776787)

引发 CVE-2008-0166 的 Debian OpenSSL 漏洞可追溯至 2006 年：在长达两年的时间里，Debian 的 OpenSSL 软件包几乎没有向随机数生成器注入任何熵，唯一变化的输入只剩下进程 ID，这意味着每种架构、每种密钥类型下总共只有 32,768 个可能的密钥。漏洞披露后几天内，整个密钥空间就被穷举完毕，所有人都打了补丁。事情原本该到此为止。

偏偏 DKIM 诞生在最糟糕的时间点——RFC 4871 于 2007 年发布，早期采用者在 2007 年生成了各自域名的密钥，其中相当一部分正是在 Debian 上生成的，而 DKIM 并不强制要求密钥轮换。作者抓取了 Tranco 排名前一百万域名的 DKIM DNS 记录，发现仍有 96 个域名在发布受 CVE-2008-0166 影响的密钥（在他发邮件提醒后，这个数字从 101 降到了 96）。他没有点名具体机构，但透露名单里包含一家大型标准制定组织和一个政府卫生部门，任何人都能够为这些域名伪造出签名完全有效的邮件。

这是对本周主题再清晰不过的注脚。密码学的现实困境往往不在于算法被量子计算机攻破，而在于生成时本就脆弱的密钥材料，被部署进一个没有强制轮换机制的协议里，然后在 DNS 中一躺就是二十年，只因为没有任何机制逼着任何人回头看一眼。除非有人把轮换机制直接写进协议本身，否则向后量子签名的迁移还会重蹈同样的覆辙。

## 其余上榜新报道

- **蛇也会侧手翻（cartwheel）**（[452 点](https://news.ycombinator.com/item?id=50722008)，77 条评论，[sciencefocus.com](https://www.sciencefocus.com/news/snakes-cartwheel-footage)）— 东南亚的小型芦苇蛇（dwarf reed snake）翻滚速度可达 3.7 m/s，大约是其最快爬行速度的四倍，而且翻滚时还能保持头部稳定。东邦大学拍下了这一画面；慢动作影像正是它登上首页的原因。
- **RSS 依然可用**（[340 点](https://news.ycombinator.com/item?id=50778105)，122 条评论，[toolbox.rss.here.now](https://toolbox.rss.here.now/)）— 一份手工维护的 RSS 阅读器、同步服务与自托管方案目录，本周刚新增了一个条目。列表本身就是论据：这个生态毫不花哨，却依然生机勃勃。
- **一只动画小猫为你生成密码的网站**（[262 点](https://news.ycombinator.com/item?id=50773516)，78 条评论，[catpassword.com](https://www.catpassword.com)）— 基于 Web Crypto API，支持 8 到 48 位字符，无网络请求，密码从不离开当前标签页。小猫动画是包装卖点，随机性实现则货真价实。
- **Open Music Theory**（[241 点](https://news.ycombinator.com/item?id=50780145)，87 条评论，[viva.pressbooks.pub](https://viva.pressbooks.pub/openmusictheory/)）— 一部托管在 Pressbooks 上的免费、完整乐理教材。评论区里不少教师正在分享自己用它替换了哪些收费教材。
- **为 Git 和 SSH 启用 PQC 后都坏了什么**（[215 点](https://news.ycombinator.com/item?id=50770294)，80 条评论，[nordlenord.github.io](https://nordlenord.github.io/my-shared-notes/?id=f86ed9e6f4ac17225617717a5a14255f)）— 一份必须通过 JavaScript 才能渲染的共享笔记，因此没能直接读到正文。评论区本身就是一份一线实测报告：密钥体积、ssh-agent 支持情况，以及哪些工具会静默回退到传统算法。
- **国会可能令加密通信面临风险**（[213 点](https://news.ycombinator.com/item?id=50775540)，54 条评论，[eff.org](https://www.eff.org/deeplinks/2026/12/congress-could-put-encrypted-messaging-risk-next-weeks-defense-vote)）— EFF 剖析被参议员 Hawley 协商塞进《国防授权法案》（NDAA）的《STOP CSAM 法案》（S.1829）。搭上“必过法案”的便车，正是客户端扫描在未经单独表决的情况下立法生效的常见路径。
- **该仓库现由新的官方 Heretic 社区维护**（[206 点](https://news.ycombinator.com/item?id=50724245)，30 条评论，[github.com](https://github.com/Vinay-Umrethe/heretic)）— 在原项目同名开发者去世后，一个“去拒绝化（abliteration）”工具的分叉仓库自称已成为新的官方主页。讨论串里众人正在梳理项目到底归谁接管。
- **斯坦福讲座：Knuth 谈 Claude 与《计算机程序设计艺术》**（[208 点](https://news.ycombinator.com/item?id=50755200)，75 条评论，[youtube.com](https://www.youtube.com/watch?v=-1AajkwngqM)）— 视频无法直接加载播放，因此我只能确认一件事：以这个标题命名的 Knuth 讲座拿到 208 点，是本周最不令人意外的事。
- **纯文本记账（Plain Text Accounting）**（[202 点](https://news.ycombinator.com/item?id=50756452)，78 条评论，[plaintextaccounting.org](https://plaintextaccounting.org/)）— ledger、hledger 与 beancount 的聚合门户。把纯文本账本放进版本控制里，这原本才是大多数财务软件应有的样子。
- **NSA、NIST 与后量子密码学（2022）**（[200 点](https://news.ycombinator.com/item?id=50770896)，23 条评论，[blog.cr.yp.to](https://blog.cr.yp.to/20220805-nsa.html)）— Bernstein 写于 2022 年的旧文再度浮出水面，因为眼下这份公告让他当年关于 NSA 影响 NIST 标准的论断显得颇具先见之明。

## 仍在榜上的热门报道

共有 109 篇连续在榜的报道，其中 77 篇分数变动达到 3 点或以上。其余则基本停滞——首页读者已经看完并翻篇了。

| 报道标题 | 上期记录 | 12月6日 |
| --- | --- | --- |
| [Joint statement from Anthropic and OpenAI on recent advances in crypto](https://www.anthropic.com/news/joint-statement-cryptography) | 563 (12-05) | 1,209 (+646) |
| [Your Attention Costs $100k](https://tornikeo.com/your-attention-costs-100k/) | 928 (12-05) | 1,221 (+293) |
| [Mistral Vibe: The coding agent for chonky codebases](https://mistral.ai/products/vibe/) | 220 (12-05) | 476 (+256) |
| [OpenSSH: "switch default key type generated to ECDSA NISTP384"](https://github.com/openssh/openssh-portable/commit/5b63da24d393ec5f08ec4371e09b692fc86587a8) | 461 (12-05) | 621 (+160) |
| [Google Play Integrity locks out alternative operating systems](https://consumerrights.wiki/w/Google_Play_Integrity_locks_out_alternative_operating_systems) | 721 (12-05) | 861 (+140) |
| [Adobe Acrobat Pro 2020 perpetual license no longer supported](https://community.adobe.com/questions-9/adobe-acrobat-pro-2020-perpetual-license-won-t-active-since-today-1658778) | 233 (12-03) | 343 (+110) |
| [California to require businesses to provide customers with human suppo](https://calmatters.digitaldemocracy.org/bills/b-29278) | 595 (12-05) | 702 (+107) |
| [FreeHand](https://microsoft.github.io/FreeHand/) | 326 (12-05) | 427 (+101) |
| [Show HN: misa77 – Up to 3x faster decompression than zstd, with better](https://github.com/welcome-to-the-sunny-side/misa77/tree/main) | 233 (12-03) | 287 (+54) |
| [Intellectual Debt After Generative AI](https://www.noemamag.com/intellectual-debt-after-generative-ai/) | 673 (12-05) | 714 (+41) |
| [Why the NSA Wants You to Hurry](https://unmitigatedrisk.com/2026/12/why-the-nsa-wants-you-to-hurry/) | 222 (12-03) | 250 (+28) |
| [Agent harnesses need their eBPF](https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/) | 273 (12-03) | 299 (+26) |
| [My OpenAI Dot made a discovery without me asking](https://echo.ls/dots-cwc/) | 788 (12-05) | 811 (+23) |
| [Make Me a Million-Bench: a benchmark where AIs build companies in the ](https://andonlabs.com/evals/mmm-bench) | 257 (12-05) | 279 (+22) |
| [Did AI rediscover a cryptographic attack NSA had known since 2015?](https://an.dywa.ng/ecc.html) | 974 (12-05) | 993 (+19) |
| [CleanYourTV: Remove Ads and Bloat from Android TV and Google TV](https://cleanyour.tv) | 585 (12-05) | 604 (+19) |
| [I just heard from a reliable source that ECC P-256 was broken](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html) | 498 (12-05) | 516 (+18) |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | 1,008 (12-05) | 1,024 (+16) |
| [How to find and upgrade SSH and PGP keys using P‑256, ED25519, and Cur](https://sethmlarson.dev/how-to-find-and-upgrade-256-bit-curve-keys) | 340 (12-05) | 355 (+15) |
| [OpenSSH Post-Quantum Cryptography](https://www.openssh.org/pq.html) | 271 (12-03) | 286 (+15) |
| [Forms at U.S. banks sending hashed data, including SSNs, to X or Reddi](https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/) | 701 (12-05) | 715 (+14) |
| [Into which trinitarian heresy hath ye fallen?](https://blesswrong.com) | 575 (12-05) | 589 (+14) |
| [BetterSPICE is a free SPICE circuit simulator](https://bspicesim.com/) | 236 (12-05) | 250 (+14) |
| [Show HN: Weavon, 99.93% Pandoc in 9.3 MB of Rust, 15-50x faster, PDF w](https://github.com/weavon/weavon) | 335 (12-05) | 348 (+13) |
| [Show HN: A GUI for polishing the text your coding agent writes](https://draftmux.raine.dev/) | 224 (12-02) | 236 (+12) |
| [Rex is now available to everyone](https://www.superlogical.com/updates/rex-available-to-everyone) | 1,092 (12-05) | 1,103 (+11) |
| [I quit big tech to build with AI](https://drawsolve.com/blog/building-with-ai) | 865 (12-05) | 875 (+10) |
| [Google sent me to collections: GCP's 20-min AI alert fired 10h late ($](https://www.reddit.com/r/googlecloud/comments/1yazk1p/google_sent_me_to_collections_20min_vertex_ai/) | 610 (12-05) | 620 (+10) |
| [Richest 0.01% of Americans now hold more than in 1929](https://bsky.app/profile/steverattner.bsky.social/post/3n3txzafd7s2j) | 582 (12-05) | 592 (+10) |
| [Bacteria linked to inflammatory bowel disease identified with help fro](https://today.ucsd.edu/story/bacteria-linked-to-inflammatory-bowel-disease-identified-with-help-from-millions-of-gamers) | 375 (12-02) | 385 (+10) |
| [After a year of tinkering, my factory is finally running smoothly](https://twitter.com/Steve_Yegge/status/2127977854944288923) | 328 (12-03) | 338 (+10) |
| [The Michigan Left is a clever highway fix for cutting left-turn crashe](https://www.jalopnik.com/2329199/highway-michigan-left-turn-crashes-median-u-turn/) | 282 (12-03) | 292 (+10) |
| [Avoiding embarrassment is getting expensive](https://tornikeo.com/avoiding-embarrassment/) | 484 (12-05) | 493 (+9) |
| [Fake Meta Ads Manager apps passed App Store review; two ran as Apple's](https://husseinsaleh.com/2026/12/01/fake-meta-ads-manager-apps-pass-app-store-review-apple-ads/) | 427 (12-02) | 436 (+9) |
| [TinyGo 0.45.0](https://github.com/tinygo-org/tinygo/releases/tag/v0.45.0) | 297 (12-02) | 306 (+9) |
| [Micromorts – visualizing your chances of dying doing everyday activiti](https://hugo0.com/micromorts) | 420 (12-02) | 428 (+8) |
| [Claude still falls for old jailbreak exploits](https://spectrum.ieee.org/anthropic-ipo-security) | 398 (12-05) | 406 (+8) |
| [OpenMono: The open-source mono font](https://openmono.com/) | 364 (12-03) | 372 (+8) |
| [Michael Levin's "Platonic Space Hypothesis" aims to explain emergent b](https://www.quantamagazine.org/does-behavior-emerge-from-beyond-the-physical-world-20261130/) | 263 (12-02) | 271 (+8) |
| [The spectrum between coding and vibe coding](https://dmitryfrank.com/articles/ai_for_coding_in_2026) | 230 (12-05) | 238 (+8) |
| [Keeping HTTPS Connections Safe in Chrome](https://blog.google/security/keeping-https-connections-safe-in-chrome/) | 517 (12-05) | 524 (+7) |
| [An OS with no threads: The Actor Model](https://www.timdbg.com/posts/dbgos-actor-model/) | 351 (12-05) | 358 (+7) |
| [The Moat Is Sinking](https://sharamp.com/personal/moat/) | 331 (12-03) | 338 (+7) |
| [Laravel Go](https://github.com/laravel/go) | 294 (12-03) | 301 (+7) |
| [Squashfs: Fix a lot of AI issues and AI style issues](https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html) | 241 (12-03) | 248 (+7) |
| [Our next chapter: Thunderbird Technologies Corporation](https://blog.thunderbird.net/2026/12/our-next-chapter-thunderbird-technologies-corporation/) | 238 (12-05) | 245 (+7) |
| [GameMaker adopts Godot's AI policy, hoping to establish consistency](https://gamemaker.io/en/blog/gamemaker-ai-contributions) | 236 (12-03) | 243 (+7) |
| [Icewind Dale](https://www.filfre.net/2026/12/icewind-dale/) | 207 (12-05) | 214 (+7) |
| [NSA advises immediate transition to post-quantum cryptography](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) | 2,770 (12-05) | 2,776 (+6) |
| [Backblaze sending the names of files on B2 to an ad tracker again](https://bsky.app/profile/simon.overgrown.garden/post/3n2wkmsxzik2b) | 374 (12-03) | 380 (+6) |
| [OpenAI's matrix multiplication paper solved a harder problem in comput](https://www.newscientist.com/article/2602472-openai-solved-a-huge-problem-in-computer-science-and-didnt-even-notice/) | 238 (12-05) | 244 (+6) |
| [Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so f](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html) | 1,000 (12-05) | 1,005 (+5) |
| [Cloudflare will be fully post-quantum in 2027](https://blog.cloudflare.com/project-quantum-leap/) | 918 (12-05) | 923 (+5) |
| [OpenAI Is Struggling to Raise Capital: "Air has come out of the bubble](https://futurism.com/artificial-intelligence/openai-financial-trouble) | 367 (12-05) | 372 (+5) |
| [macOS 27.3: New "Accessibility" Permission Warning](https://wojciechkulik.pl/blog/macos-27-3-new-accessibility-permission-warning-is-beyond-ridiculous/) | 359 (12-05) | 364 (+5) |
| [OpenAI: Smooth four-dimensional Poincaré conjecture disproved [pdf]](https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf) | 251 (12-05) | 256 (+5) |
| [B.C. home suspected of hosting North Korean 'laptop farm' raided by RC](https://www.cbc.ca/news/canada/north-korea-remote-workers-home-raid-9.7432396) | 240 (12-03) | 245 (+5) |
| [Nvidia Delays Quarterly Report Due to Material Weaknesses in Internal ](https://www.wsj.com/finance/regulation/nvidia-delays-quarterly-report-due-to-material-weaknesses-in-internal-controls-4543b645) | 211 (12-05) | 216 (+5) |
| [Prelude 9B open European model](https://openeurollm.eu/blog/prelude-announcement) | 979 (12-05) | 983 (+4) |
| [How far behind are open-weight models?](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) | 819 (12-05) | 823 (+4) |
| [Unmodified 748B DeepSeek-v4.1-Flash on one RTX 4090](https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090) | 404 (12-05) | 408 (+4) |
| [HN Jobs Trends](https://hnjobs.mathieularose.com/) | 342 (12-05) | 346 (+4) |
| [Fears over OpenAI missing revenue targets prompt tech sell-off](https://www.theguardian.com/technology/2026/dec/04/openai-missing-revenue-targets-tech-sell-off) | 267 (12-05) | 271 (+4) |
| [Amber Eye: a Slay the Spire engine approaching top-level play](https://8e9f.github.io/amber_eye/) | 252 (12-03) | 256 (+4) |
| [Wax: A User-Friendly Syntax for WebAssembly](https://tarides.com/blog/2026-11-26-wax/) | 209 (12-05) | 213 (+4) |
| [Warren Buffett has died](https://www.cnbc.com/2026/12/01/warren-buffett-dies-at-age-96.html) | 2,111 (12-05) | 2,114 (+3) |
| [Don't Trust People Who Talk Like This](https://www.honest-broker.com/p/dont-trust-people-who-talk-like-this) | 1,084 (12-05) | 1,087 (+3) |
| [Anthropic and OpenAI should release their secret internal models](https://www.dwarkesh.com/p/no-internal-external-gap) | 880 (12-05) | 883 (+3) |
| [Goals don't work. Rely on your values](https://adam.ci/train/goals-do-not-work/) | 548 (12-05) | 551 (+3) |
| [Post-quantum key exchange in Tailscale v1.106](https://tailscale.com/blog/pqc-key-exchange) | 512 (12-05) | 515 (+3) |
| [NixOS 26.11](https://nixos.org/blog/announcements/2026/nixos-2611/) | 491 (12-05) | 494 (+3) |
| [How I almost found the eMudhra d=4 Private Key](https://blog.hboeck.de/archives/910-How-I-almost-found-the-eMudhra-d4-Private-Key.html) | 364 (12-05) | 367 (+3) |
| [Jensen Huang’s defiant approach during appearance before Senate commit](https://www.politico.com/news/2026/12/03/jensen-huang-senate-testimony-01192031) | 308 (12-05) | 311 (+3) |
| [Finding your ISP router's credentials](https://xetera.dev/article/finding-your-isp-routers-credentials) | 293 (12-03) | 296 (+3) |
| [Man hooks up his 1994 Jeep Cherokee to ChatGPT](https://www.thedrive.com/news/man-hooks-up-his-1994-jeep-cherokee-to-chatgpt-and-the-results-are-astounding) | 279 (12-05) | 282 (+3) |
| [Rare books destroyed in truck crash, upending Oakland man's future](https://oaklandside.org/2026/11/25/pratum-rare-books-big-rig-crash-wuum/) | 271 (12-05) | 274 (+3) |
| [I pen plotted secp256k1 (Bitcoin's elliptic curve)](https://harmonique.one/posts/i-pen-plotted-secp256k1-bitcoin-s-elliptic-curve) | 216 (12-05) | 219 (+3) |

涨幅居前的条目依次为：联合声明（+646）、注意力经济一文（+293）、发布后的 Mistral Vibe（+256）、OpenSSH 默认密钥变更（+160）、Play Integrity（+140）、Adobe 永久授权（+110）、加州人工客服法案（+107）以及 Microsoft 的 FreeHand（+101）。

## 主线脉络

**这场迁移本质上是后勤运维问题，而首页却一直把它当成数学问题来讨论。** NSA 的公告高悬榜首，两天几乎没动过。在它之下，真正落地的全都是账本式的繁琐工作：将 ML-DSA-87 与 P-384 配对以免单侧失效的提交记录、教你排查自己哪些密钥用错了曲线的教程，以及前百万域名中仍有 96 个在用源自 2008 年 Debian 漏洞、从未被强制轮换的密钥签署邮件。数学基础或许变弱了，或许没有；但真正彻底破产的，是“密钥材料可以无限期留在 DNS、SSH 配置和固件里”这一假设，而这才是迁移真正必须修复的部分。至于人人都想打听的那个数字——85 位而非 128 位——不过是盯着代码提交记录的人从传闻里拼凑出来的，因为引发整件事的那份官方文件里压根没有写它。

**“苦涩教训”已经成为默认架构，如今批评者争论的焦点也从技术路线转向了归属权。** 在原始状态之上检索，外加一个模型和一层轻薄的调度框架：智能体记忆文章是这套逻辑，带着深度模型和防撞护栏的无人机是这套逻辑，本地模型文章是这套逻辑，甚至 ESLint 的讨论也是从反面印证了这套逻辑——一个项目无法把现有贡献者全体转换成另一门语言，于是新技术只好另起炉灶。如今真正有意思的分歧，早已不是通用方法能不能赢，而是谁来为循环买单、谁拥有那份日志，以及厂商自跑的基准测试能否当作可信证据。那篇记忆系统博客既是货真价实的实验结果，也是一份营销软文——它同时扮演着这两种角色。

**今天榜单上每一桩信息披露风波，讲的都是一个数字与其分母之间的落差。** OpenAI 的 $3 billion 广告年化运行率是单日营收年化出来的，出处是一段访谈片段而非财务备案文件；NSA 公告没有引用人人都在引述的那篇论文；Anthropic 管理层曾给出 25% 的灾难概率估算，但在电视主持人当面追问时却拒绝重申；Intel 所谓的“无法修复的缺陷”实为一份勘误，内容只是在特定条件下某个线程可能变慢；一台二手路由器送到时已经带着以买家姓氏创建的 tailnet 密钥，而创建时间早于买家同意购买。这些话严格来说都不算谎言，全都是为了经得起标题提炼而精心构造的真实陈述——而这一周阅读 HN 首页的工作，多半就是在把那些被省去的定语和分母重新补回去。

除此之外，还有一个 589 点的网站，专门展示裹在毛巾里的猫头鹰——面对上述一切，这或许才是最恰当的回应。
