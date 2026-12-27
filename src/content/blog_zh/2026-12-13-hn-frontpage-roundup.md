---
title: "Hacker News 首页精选 — 2026年12月13日"
pubDate: 2026-12-13
description: "第三方使用 Lean 检验 OpenAI 的黎曼猜想证明；一项耗资 $100 的审计在阿尔茨海默病论文中发现重复使用的图像；希捷以翻三倍的利润率售罄未来一年的硬盘产能。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

太平洋标准时间 13:00，排名前 500 的条目中有 173 篇突破 200 点，比昨天少了 9 篇。其中 150 篇已收录在本归档中。在其余 23 篇里，有一篇是《华尔街日报》关于营收目标的报道重新提交（本归档已于 12 月 5 日报道过），因此真正新增的报道为 22 篇。

新上榜的报道大致分为两类。第一类是可由机器验证的主张：经第三方 Lean 严苛检验的黎曼猜想证明、花费不到 $100 Token 对阿尔茨海默病论文进行的图像重复审计，以及在编译期确定安全性的 C++ 子集。第二类是现实账单的兑现：希捷已售罄明年的硬盘产能，而 350 位医疗保健公司 CEO 合计拿走了 43 亿美元。与此同时，页面顶部几乎没有变动。150 篇留存报道中有 54 篇增加了 5 点或更多；仅有一篇掉分，少了 2 点。

## 扩展黎曼猜想：由 OpenAI 以外的学者在 Lean 中完成验证 — 458 点

**458 点** · 273 条评论 · [math.mit.edu](https://math.mit.edu/~drew/erh/) · [HN 讨论](https://news.ycombinator.com/item?id=50870672)

MIT 数论学家 Andrew Sutherland 为 OpenAI 的 `openai/math` family 384 发布了一则验证页面：针对戴德金 zeta 函数的扩展黎曼猜想（ERH），以及 RH、本原狄利克雷特征的广义黎曼猜想（GRH），还有赫克和阿廷 L-函数。证明模块共包含 1,081 个文件、199,784 行 Lean 代码，仅构建在 Mathlib 之上，无其他依赖。构建过程在无网络的沙箱中运行，210 秒完成且零报错，并且可逐字节精确复现。`lean4lean` 对全部模块（共 2,008 个，包括同一目录下单独构建的 abc 猜想证明中的 927 个模块）进行了重放验证，在 410 秒内以 2,008/2,008 全部通过。运行环境为一台 192 核的 EPYC 服务器。

真正重要的是另一件事，而非定理本身。从页面信息来看，Sutherland 与 OpenAI 没有任何雇佣关系；他用 Claude Code 亲自跑完了验证，并在页面上公开了哈希值与日志。如果扩展黎曼猜想成立，它将蕴含经典的 RH 与 GRH，成为本十年最重大的数学成果——而提出它的是一家更以聊天机器人闻名的实验室。本归档曾在去年 11 月分两篇报道过 Alpöge 声称的 GRH 证明；一位评论者指出，此次的 ERH 证明与那份相互独立，且在 mrubinst.github.io/openai-erh-lean-check/ 还有第二份独立检验。

页面上附有 Sutherland 本人的保留声明：“所检验的陈述是 OpenAI 挑战文件中的陈述；它们是否真的表达了论文所声称的内容则是另一个问题，并非这些检验所能解决。”这才是关键所在。Lean 证明某个 Lean 陈述可证，只能说明形式化产物内部自洽，并不能证明英文论文的表述与 Lean 代码所写的一致。有两件事加剧了这种疑虑：首先，挑战文件——即 OpenAI 的形式化陈述，而非 Sutherland 编写的部分——虽然零报错，但编译时带有五个 `sorry` 警告，这一点值得深究而非一笔带过；其次，评论区获得最多共鸣的高赞评论正是一位提出完全相同质疑的数学家，而除了作者自己的免责声明外，没人给出进一步解答。

尽管如此，检验一项证明的成本已经降到了低于轻信它的成本之下。一位 MIT 教授借助智能体，在不到 11 分钟的计算时间内重放了两份证明的共计两千个模块。这是一种新型的同行评审报告，而且是不请自来的。

## 我在阿尔茨海默病论文中发现了重复使用的图像 — 686 点

**686 点** · 311 条评论 · [science.caseyhandmer.com](https://science.caseyhandmer.com/alzheimers/) · [HN 讨论](https://news.ycombinator.com/item?id=50870018)

Casey Handmer 将他的错误发现流水线指向了阿尔茨海默病研究，在一台桌面 GPU 上花费不到 $100 的 Token 费用和几天时间，便报告在引用量排名前 200 的研究团队中，有 17 个存在明显的图像复用。真正有意思的是他的方法：他选取了作为末位作者或通讯作者引用量排名前 200 的研究者，提取了他们从 1995 年到 2025 年间合著的所有论文，并映射至 PubMed Central——约 28,000 篇论文、14,700 篇带图表文件、共 86,000 张图像——然后让 GPU 将同一位研究者的每块图像区域与其他所有区域进行比对，允许裁剪、缩放、旋转、镜像、重新着色和对比度反转。系统返回了 1,616 对候选结果；每一对都经过肉眼核查与像素相关性校验。

其中 6 个团队在不同实验中复用同一图像的方式直接影响其研究结论，另有 3 个团队的复用影响相对较小。被记录在案的案例是：Isidro Ferrer 的团队于 2020 年 1 月在 *Acta Neuropathologica* 发表共聚焦显微视野，展示注射了 MAPT P301T 患者 tau 蛋白的小鼠胼胝体；随后在 2020 年 6 月的 *Frontiers in Molecular Neuroscience* 中，又将完全相同的两个视野作为另一种疾病模型中的少突胶质细胞发表。细胞核完全一致，斑点分布完全一致，对齐后的相关性高达 0.88。绿色通道在一篇论文中标注为组蛋白标记物，在另一篇中则成了少突胶质细胞标记物。

争议点在于文章的立论框架，这个帖子之所以值得一读，看点在于评论区的反驳而非义愤。一位评论者算了一笔账：前 200 名团队中占 17 个，在整个文献库中比例约为 0.1%，固然存在漏检，但远称不上“灾难性”。一位在职阿尔茨海默病研究员指出，淀粉样蛋白假说之所以站得住脚，并非靠一两篇造假论文——无论图表拼装层面发生了什么，遗传学与生物标志物证据都在数千项研究中得到了重复验证。作者事先用谨慎的限定措辞规避了部分批评：他并未指控主观故意，并解释了原因——重复图像面板可能源自共用对照组、文件贴错标签，或两项研究共用了同一组对照样本。较难自圆其说的是 Handmer 那句“照顾老人实际上正在让年轻人的未来黯淡”，包括一位照护者在内的多位评论者认为，这句话比它旁边揭露的学术造假更糟糕。他们说得没错；在一篇本该以证据说话的文章里，这是个不必要的乌龙球。

我反复回味的数字是这次审计本身的成本。NIH 在阿尔茨海默病研究上的投入大约是每秒 $124。这次审计耗费不到其中一秒钟的预算，却没有任何一家期刊在收稿时运行它。同样值得了解的是：撤稿论文会从 PMC 中删除图表文件，因此作者在 42 篇已知有问题论文上做的召回率测试毫无收获，而且这些论文中只有大约一半附带了图像文件。一次“未发现问题”的检测结果，只意味着“在能获取到的数据里没看到明显异常”，而不等于“论文完全清白”。

## 联发科无线接入点驱动：认证绕过、密钥恢复与 32 位伪随机数生成器 — 390 点

**390 点** · 120 条评论 · [openwall.com](https://www.openwall.com/lists/oss-security/2026/12/12/5) · [HN 讨论](https://news.ycombinator.com/item?id=50867581)

一篇发布在 oss-security 邮件列表的帖子梳理了联发科（MediaTek）无线接入点 Wi-Fi 驱动中的八类漏洞，分析基于 GL.iNet 4.11.x 固件。其中 WPS 相关的漏洞最为恶劣：只要网络具有可见 SSID，携带 WPS 厂商元素（`dd 04 00 50 f2 04`）的关联请求就会在不校验 RSN 元素的情况下被直接接受——甚至无需开启 WPS 功能。通过该路径将一次被拒绝的关联串联进第二次关联请求，四次握手就会在 PMK 为 32 字节全零、且双方 MAC 地址均归零的状态下继续执行。ANonce 来自 `GenRandom()`，其本质是以 MAC 地址和 jiffies 为密钥的 PRF-SHA1，而时钟 tick 可以从任意普通 Message 1 中恢复。经过 32 到 40 次猜测即可完成握手并获取 DHCP 租约。该漏洞在强制要求 PMF 的纯 WPA3 模式下同样有效。

密钥恢复漏洞则以一种更隐蔽的方式显得更加严重。`RandomByte()` 是一个由 jiffies 单次播种的 32 位 LFSR。AP 的 SAE rand 与 mask 取自连续输出的 64 字节，两者的和作为 commit scalar 明文发出，因此只需一次 2^32 的搜索——耗时约十秒——就能在没有密码的情况下恢复捕获到的 WPA3 登录的 PMK。该生成器此前已在 WPS 中被曝出问题（CVE-2023-32831，pixiewps）；但将其用于 SAE 似乎是首次发现。其余漏洞还包括：无需密钥交换且使用全零 PMK 即可接受过期的 SAE 登录；在关联建立至四次握手结束之间可注入未经认证的明文帧（CVE-2025-20674，DEVCORE）；由于组主密钥与组随机数在同一 tick 内均由 `GenRandom` 生成导致两者相等；针对断开连接帧与动作帧的 PMF 绕过；以及两个在两三个帧内即可重启路由器的预认证空指针解引用。模糊测试与二进制代码审计还另外找出了 47 个问题，其中 17 个涉及内存安全。

最关键的一句话是：“在我检查的固件镜像中，没有一个修复了第 1、2、4、7 或 8 项。”DEVCORE 披露的 CVE 补丁虽已存在于联发科 7.6.7.3 源码中，但在他检视的所有 7.6.x 固件镜像里均未出现。全球极高比例的消费级 AP 都搭载了联发科芯片，包括大量受 OpenWrt 支持的硬件，评论区挤满了去核对自家路由器却发现自 2023 年以来再无更新的用户。一位评论者提到了早年博通（Broadcom）同类型的解析器漏洞，当时博通甚至以“不需要”为由拒绝分配 CVE 编号。

## 苹果密码重置服务因 503 错误下线 — 345 点

**345 点** · 193 条评论 · [iforgot.apple.com](https://iforgot.apple.com/) · [HN 讨论](https://news.ycombinator.com/item?id=50875702)

原贴链接指向的页面只返回了一行七个字符的错误提示，因此真正的内容在评论区，而评论区实际上成了“当账号恢复机制成为数字生活唯一钥匙时会发生什么”的集体盘点。多人反馈 `idmsa.apple.com` 自 9 月起就时常返回 503 错误、通行密钥（passkey）登录失败、因自动化脚本撞库尝试导致账号反复被锁，以及 App Store 网页搜索返回 401 “An error occurred.”。一位用户直接描述了这种死锁困境：服务故障误报密码错误，他重试后因在坏掉的登录界面请求次数过多而被锁定账号，随后连密码重置页面也无法加载。

最出色的一条评论不再把这仅仅视为苹果公司的问题。身份认证与授权已经成为基础设施，但当你的“Apple ID 被锁”时，并不存在一个能走进去求助的政府办事窗口。护照有这样的渠道，电子邮箱和手机号码却没有。联邦法律明确规定了信用卡欺诈的责任归属，却对谁来掌控通往你退休账户的身份认证只字未提——而政府强制要求用于身份核验的私营服务（电子钱包中的驾照）此前泄露了所有人的数据，且并未处于有效的公共监管之下。

钓鱼攻击的切入点让局势雪上加霜。点赞最高的故事讲的是一位亲属把密码重置验证码交给了一名自称 Apple Card 客服的来电者，随后攻击者利用 iCloud 锁死并抹除了每一台设备。苹果的提示邮件里明明写了绝不会索要该验证码，不懂技术的亲属依然会上当——而对于那些以 iCloud 作为恢复路径的受害者来说，唯一的申诉与恢复通道，偏偏就是那个正在返回 503 的流程。

## 在美国民众被医疗账单压垮之际，医疗行业 CEO 合计入账 43 亿美元 — 444 点

**444 点** · 605 条评论 · [arstechnica.com](https://arstechnica.com/health/2026/12/report-healthcare-ceos-made-17m-on-average-last-year-a-19-increase/) · [HN 讨论](https://news.ycombinator.com/item?id=50875995)

Ars 的 Beth Mole 转述了 Stat 的分析报告：去年超过 350 位美国医疗保健企业 CEO 合计拿走 43 亿美元，平均每人 1700 万美元，同比增长 19%。再生元（Regeneron）的 George Yancopoulos 以 5.14 亿美元居首，其中几乎全部来自已归属的股票和期权。礼来（Eli Lilly）的 David Ricks 获得了 1.04 亿美元（名下还持有 12 亿美元股票），同年礼来凭借 GLP-1 药物的销售额市值突破 1 万亿美元——而雇主医保计划已因价格过高开始限制该类药物的报销。销售这些药物仿制配制版本的 Hims & Hers CEO Andrew Dudum 则入账 9600 万美元。

统计口径是值得争论的地方，Stat 自己也说明了原因：他们采用的是“实际变现收益”（高管在 2025 年行权并兑现已归属股票所得的资金，包含多年前授予的股份），而非薪酬摘要表中的数据。这能更真实地反映应税收入，但并不能准确反映董事会当年决定支付多少报酬。这也意味着股票表现特别好的某一年会主导整体数字，再生元的 5.14 亿美元正是如此。

评论区大都跳过了方法论之争，直接切入意料之中的方向：就在保险公司因成本问题砍掉 GLP-1 医保覆盖的同一年，卖药的高管和配制仿制药的中间商各自净赚九位数。文章里没有任何人被指控违法。这恰恰是报道和评论区要表达的核心——这不是欺诈问题，而是分配问题，而且分配正在单向倾斜。

## 编译期检查的内存安全 C 与 C++ — 320 点

**320 点** · 223 条评论 · [safe-c-project.github.io](https://safe-c-project.github.io/) · [HN 讨论](https://news.ycombinator.com/item?id=50873078)

Safe C 和 Safe C++ 接受 ISO C 与 C++ 的一个可检查子集，拒绝 `new`/`delete`、指针算术运算以及悬空引用，并在每处报错时指明对应的安全替代方案。它的推广切入点相当巧妙：你可以在现有构建流程和现有编译器中以 `safec++ -fsyntax-only` 运行它，仅输出错误信息而不生成任何文件，让团队在改动任何代码前先评估问题规模。将其作为编译器运行时，它会在无法静态证明索引安全的部位插入运行时边界检查——在该项目自身的移植测试中带来了 0% 到 9% 的性能开销，并允许在热点循环中通过 `__unsafe` 退出检查。

所需的代码改写通常幅度很小。`int sum(const int *a, int n)` 变为 `int sum(std::span<const int> a)`。在全部移植代码中，最常见的两类错误是取对象地址以及创建持有借用（borrow）的类的临时对象，两者均有直截了当的替代写法。对于未来十年内不可能用 Rust 重写的庞大 C++ 存量代码库而言，这是一条颇具可行性的路径。

评论区的质疑也都切中要害。几位用户提到了 Filip Pizlo 的内存安全 C 运行时 Fil-C，询问为什么不直接向那里贡献代码。一位评论者指出了更锐利的技术区别：这里的许多规则属于动态检查，而 SPARK 能够对每一条执行路径静态证明不存在越界访问和溢出，这属于完全不同层级的保证。还有人注意到了落地页的营销腔调——比如用“writes no files”而不是“no files generated”——这暴露了落地页很可能是大模型写的。这些都不足以否定该工具的价值，但真正决定成败的问题不在于“它能不能抓出 bug”，而在于“是否有人愿意持续维护第二套 C++ 方言”，而评论区并未给出答案。

## Home Assistant 2026.12.2 关键安全更新 — 272 点

**272 点** · 175 条评论 · [home-assistant.io](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/) · [HN 讨论](https://news.ycombinator.com/item?id=50867211)

Trail of Bits 于 12 月 10 日披露了 `orjson` 中的严重漏洞；Home Assistant 使用该库处理 JSON，因此次日便发布了 2026.12.2 版本。出于预防措施，Nabu Casa 禁用了 2026.12.1 及更早版本通过 Home Assistant Link 进行的远程访问，并向每位 Link 用户发送了邮件——这一处置顺序完全正确，但也意味着身处外地的人在完成更新前暂时失去了对家里设备的远程控制。`orjson` 漏洞披露本身已被本归档收录，目前得分 281 点且仍在上升。

评论区给出了两点很有价值的纠偏。第一，这是一个依赖库漏洞，而非 Home Assistant 本身的漏洞；将其表述为“Home Assistant 严重漏洞”会导致许多内嵌了 orjson 的项目忽略此次更新。第二，标题里的版本号表述方式很容易让人误判：受影响的是 2026.12.1 及更早版本，而 2026.12.2 才是修复版本——这一点在公告正文里写得很清楚，但一目十行的系统管理员很可能会看反。

略带讽刺的是，更新流程反而成了大家称赞的部分。在这条挤满了以运维企业软件为生的评论者的帖子里，大家都在夸一键点击、自动备份、然后升级的体验。不过评论区也有另一种声音：有人从 2026.9 升级后丢失了所有设备名称，这就是智能家居自建折腾税的另一半代价。

## 希捷已售罄明年全部机械硬盘产能 — 263 点

**263 点** · 204 条评论 · [tomshardware.com](https://www.tomshardware.com/pc-components/hdds/seagate-has-sold-out-all-of-next-years-hdd-supply-keeps-raising-prices-to-test-demand-and-still-hasnt-hit-a-price-ceiling-margins-surge-from-20-percent-to-60-percent-amid-14-quarter-shortage) · [HN 讨论](https://news.ycombinator.com/item?id=50871734)

原文正文对我来说没能加载出来——Tom's Hardware 只返回了邮件订阅框而没有文章内容——因此这里的数字来自标题和评论区：希捷（Seagate）已售罄明年全年的 HDD 供应量，持续提价以试探价格上限却仍未触顶，且在持续 14 个季度的短缺周期中，利润率从 20% 飙升至 60%。如果这些数据属实，这就是本月含义最明确的一则 AI 热潮故事。当供应商明知需求缺乏弹性时，就会做出这种事：在利润率翻三倍、价格持续上涨的情况下卖光一整年的产能。

评论区最犀利的质疑在于到底是谁在买单。一位评论者追问：这波售罄中有多少是分销商和转售商为囤货而提前扫货，而非数据中心实际消耗？因为这是两个截然不同的故事——前者是真实需求，后者是对需求的押注，一旦反转会猛烈去库存。另一位评论者指出了行业整合的问题：希捷和东芝（Toshiba）正在竞购 TDK 的磁头业务，而那是业内唯一独立的磁头供应商，也是东芝的唯一供货来源。至于“为什么这居然合法”，没人能给出像样的回答。

消费端已经一片狼藉，用户的抱怨接连不断——有人升级一块 SSD 的花费甚至超过了整台机器的残值；还有不少曾经发誓再也不买希捷的用户，在缺货期间破例买单后，再次贡献了大量只针对希捷的故障报告。如今人们真正用来救急的替代方案，是以五年前的单 TB 价格购入翻新的企业级 SAS 硬盘。

## 正在消失的白色圣诞节 — 332 点

**332 点** · 179 条评论 · [adriankrebs.ch](https://www.adriankrebs.ch/blog/white-christmas/) · [HN 讨论](https://news.ycombinator.com/item?id=50874752)

这是一篇克制到极点的数据分析文章：跨越美国 28 个都会区、德国/奥地利/瑞士 22 座城市以及波兰和捷克 14 座城市，回溯至 1951 年的气象记录，统计圣诞节清晨地面有积雪的频率究竟有多高？2025 年的答案是：美国 16%，德语区 5%，波兰/捷克 10%。美国的五年平均值曾在 20 世纪 60 年代初达到 54% 的峰值。

真正有价值的是统计方法。NOAA 的定义是圣诞节清晨地面至少有一英寸积雪，哪怕雪是几天前下的也算；欧洲气象站则以整厘米记录，因此其阈值为 3cm。每座城市仅取一个气象站并赋予相同权重，且只纳入在 1951–1980 年和 1996–2025 年两个区间内均至少有 20 次圣诞节观测记录的城市——这也解释了为何美国 52 个百万人口以上都会区中有 19 个不在图表中：它们在两个时期内都没有过白色圣诞节，自然无从绘制。英国的记录需要注册登录才能访问，瑞典和芬兰的气象站数据缺口太大，因此地图很坦诚地说明了自身的覆盖局限。

2010 年的尖峰是一个富有启发性的异常值，而非反例。那一年在德国经历了自 1969 年以来最冷的 12 月之后，22 座德奥瑞城市中有 18 座迎来了白色圣诞节；一年之后，这个数字变成了 1 座。五年滚动平均值平滑掉了这次波动，而到了 2015 年，当 2010 年滑出统计窗口时，曲线再次陡然下滑。如果你想争论这究竟是气候变化还是短期天气波动，这篇文章提供了正确的工具：单一年份说明不了任何问题，滚动均值曲线才是真正的信号。

## 南大洋逼近贝壳溶解临界点 — 211 点

**211 点** · 227 条评论 · [science.org](https://www.science.org/content/article/southern-ocean-nears-ominous-shell-dissolving-threshold) · [HN 讨论](https://news.ycombinator.com/item?id=50866496)

在海面与 2,000 米深处之间往复沉浮的生物地球化学 Argo 浮标，迄今已对南大洋进行了数万次剖面观测。蒙特雷湾水族馆研究所（MBARI）的 Ken Johnson 本周向美国地球物理学会（AGU）表示，南极附近冬季表层海水距离文石未饱和状态仅剩约四年时间——一旦越过这一临界点，碳酸钙将停止沉淀并开始溶解。“我们距离那个节点只剩不到四年了。”这并非模型预测，而是对海水趋势的实测结果：当处于未饱和状态时，翼足类动物的贝壳以及所有需要构建文石结构的幼体生物都将开始流失钙质。

其具体机制值得了解。南大洋会上涌深层海水，这些水体聚集了上方生物死亡分解后沉降下来的碳；强劲的绕极风将其推向海表，而冬季则起到双重推波助澜的作用——更冷的海水吸收更多 CO2，并进一步放大这一效应。McNeil 和 Matear 曾于 2008 年在《美国国家科学院院刊》（PNAS）预测这一现象将在 2030 年代出现，当时还被指为危言耸听。如今浮标实测表明，把节点放在 2030 年代初反倒过于乐观了。

评论区分化成两派：一派疑惑为何海洋酸化受到的关注如此之少，另一派则辩称奥陶纪的大气 CO2 浓度更高，所以肯定没什么问题。后一种论调是典型的范畴谬误：真正的问题在于变化速率与生物适应时间尺度之间的对比，而不是去跟一个生物圈结构截然不同的地质年代比绝对数值。此外有位评论者要求所有论文都必须严格区分酸度与 pH 值，从技术角度讲没错，但文章本身从头到尾也并没有混淆这两个概念。

## 工程织物在极端高温下可使皮肤降温最高达 12°C — 207 点

**207 点** · 98 条评论 · [kaust.edu.sa](https://www.kaust.edu.sa/en/news/engineered-fabric-cools-skin-by-up-to-12-degrees-celsius-in-extreme-heat) · [HN 讨论](https://news.ycombinator.com/item?id=50875205)

这是阿卜杜拉国王科技大学（KAUST）为一种绰号“Anti-B”的织物发布的新闻稿，相关论文发表于 *Microsystems & Nanoengineering*：将虾蟹壳提取的壳聚糖与聚甲醛通过氢键结合，纺成全聚合物光子纤维，既能反射阳光、散发体热，又能抑制导致汗湿衣物产生异味的细菌。相比以往降温织物，其进步在于抗菌功能直接内建于纤维本身，而无需添加金属氧化物纳米颗粒或金属有机框架（MOF）——后者会在汗液中降解或带来健康隐患。该织物采用卷对卷工艺生产米级幅面的布料，正是这句话把它与常见的纳米材料实验室演示区分了开来。

12°C 指的是极端高温条件下与纯棉相比测得的皮肤温差；既然来源是新闻稿，就该按新闻稿的读法去对待：这个数字代表理想上限，对比对象只有单一织物，而且新闻稿只字未提水洗五十次后的性能、每米面料的成本以及穿着手感。壳聚糖因为来自海鲜加工废料而价格低廉，聚甲醛也是大宗工业塑料，因此成本论证听起来合理，但尚待证实。

评论区里大多是希望它能早日上市的读者，此外还有一个准确的观察：相比空调，个人局部降温的价值被严重低估了——用几百克布料为人体降温，而不是用一千瓦功率为整间屋子制冷。这才是这项技术真正的说服力所在，而且比 12°C 这个数字更有分量。

## TableTop-Beamer：面向桌游的氛围感投影映射系统 — 401 点

**401 点** · 84 条评论 · [github.com](https://github.com/McFredward/TableTop-Beamer) · [HN 讨论](https://news.ycombinator.com/item?id=50867196)

一台吊装在天花板的短焦投影仪、一个接在树莓派上的 USB 摄像头，外加一个 Node 服务：你在桌游版图上把各个房间框选为多边形、分配动画，就能在游戏进行时用手机触发警报、火灾、扫描仪和入侵者特效。在《复仇女神号》（Nemesis）及其续作（Nemesis: Lockdown）中，摄像头能对齐投影并根据桌面物理状态触发对应效果，还内置了可选的外星人 AI 玩家。项目采用 GPLv3 协议，已有 2,496 次提交、61 个版本标签、当前版本 2.2.1，README 也坦承开发过程中大量使用了 AI 且存在 bug。版图视觉识别的训练数据全部来自作者自己的桌面、相机角度和光照条件——这一点 README 明明白白写了出来——因此换到你的环境中很可能会漏识别棋子。

评论区反而比代码更有意思，因为大家的讨论大多不在代码本身。最强烈的反对意见认为，这把原本属于“脑海剧场”的想象空间做成了重度视听产品：主持人每花一小时采购素材和编排特效，就少了一小时真正带团跑游戏的时间——而如今市场上甚至已经出现了专门承接这类声光电演出的职业桌游主持人。一位觉得复杂桌游上手困难的评论者提出了公允的反驳：第一局游戏如果能在版图上直接投影出提示和建议行动，可能正是玩家“玩得下去”与“直接弃坑”的分水岭。

评论区梳理的技术脉络也值得记录。这套方案本质上沿用了 Dynamicland 的形态——投影仪加摄像头再加一台理解桌面状态的计算机——只是换成了更便宜、亮度更高的硬件。Tilt Five 曾尝试过头显方案但未能普及；桌面嵌入式平板屏幕也从未走出科幻电影。评论区反复出现的替代建议是在半透明桌垫下方放置一块大尺寸平板显示器，这样能彻底消除遮挡和光线干扰问题，代价则是失去了投影投射在实体配件上的那种魔幻感。

## Show HN：构建点对点“互联网” — 229 点

**229 点** · 146 条评论 · [github.com](https://github.com/plainprince/pwb) · [HN 讨论](https://news.ycombinator.com/item?id=50864434)

PlainWeb 是用 Rust 实现的无服务器网络：没有矿池、没有重复计算，索引、排序、验证以及域名分配全都分片到各个节点上，并把 `search.plain`、`register.plain`、`gossip.plain` 等作为协议级服务。`.plain` 是浏览器自带页面的官方命名空间；`.pwb`、`.non`、`.yep` 等一系列后缀则可由参与者使用“sparse credits”认领。项目目前共有 75 次提交。

最能说明项目本质的设计细节在于引导节点（bootstrap）。整个网络只有一个种子节点，通过带签名的 `deploy/join.json` 描述文件接入，而添加第二个种子节点必须使用维护者的发布密钥——客户端会固定校验该签名者，自签名描述文件在设计上会被直接拒绝。对于一个核心卖点就是“没有中心服务器”的网络而言，单一启动节点就是单点故障。README 对此倒很坦诚（称新增种子节点可在“单一节点宕机时”提供帮助），这比藏着掖着要好，但在维护者掌握签名密钥且只有一个引导地址的前提下，所谓去中心化网络在改变之前实际上就是一个单中心联邦。

这也正是看待整个同类项目的诚实视角。点对点网络最难的部分从来不是 DHT——而是内容发现、垃圾信息治理、审核机制，以及总得有人先跑起第一个节点。这个项目在命名和搜索上给出了实打实的方案，但其余三个难题目前依然无解。

## 对着一台旧 Echo Dot 说话，我把家乡做成了 144 km² 的开放世界 — 244 点

**244 点** · 114 条评论 · [quesma.com](https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/) · [HN 讨论](https://news.ycombinator.com/item?id=50876644)

库多瓦-兹德鲁伊（Kudowa-Zdrój）是波兰紧邻捷克边境的一座温泉小镇。作者在 Codex 上花了约 $100、历时三周，大部分时间通过一台 Echo Dot 语音沟通，最终做出了一个面积达 144 km²、可驾车、可飞行、可步行漫游的小镇世界——从能玩滑翔伞的温泉公园，到捷克村庄里可以驾驶滑翔机起飞的简易机场。他的女儿们曾问能不能走到祖父母家，现在真的可以了。文章开篇那句“Meta 在元宇宙上花了 800 亿美元，人们却讨厌它”，起到了很强的定调作用。

语音驱动的开发流程才是本文真正的主题：一个会主动提问澄清需求、并在任务完成后汇报的双向助手，只是这次拿一款完整游戏而非演示 Demo 来做测试。评论区在成本与质量两个维度上给出了同等力度的质疑。一位用 Claude 做过类似尝试的开发者表示，单栋建筑生成高质量贴图就要 $0.50，换用更好的模型甚至高达 $10，除非流水线比表面看起来更聪明，否则整座城市的成本账远不止 $100；另一位则直言至今没见过一款真正好玩的“氛围编程（vibe-coded）”游戏。这两种说法可以同时成立——这座小镇一眼就能认出来，而且半个镇子的人都玩过它，这本就是一套与“好游戏”不同的成功标准。

## 安装 PWA 刚刚变得简单得多 — 304 点

**304 点** · 162 条评论 · [blogs.windows.com](https://blogs.windows.com/msedgedev/2026/12/10/making-the-web-a-better-place-to-discover-and-install-apps/) · [HN 讨论](https://news.ycombinator.com/item?id=50871407)

Web Install API 已在 Edge 及其他基于 Chromium 的浏览器中上线：网站现在可以在自己的界面里展示自定义的安装按钮，然后交由浏览器的安装对话框接管。仅此而已。耐人寻味的是，这样一个显而易见的问题——过去只有在浏览器决定显示一个小图标时用户才能发现“可以安装”——居然等了这么久才拥有一个由网站自己掌控的接口。

这件事之所以重要，在于分发能力。如果一个网页应用能够在用户正好需要的时候主动提示安装，而不必指望用户去翻菜单或注意地址栏图标，就能为一整类软件填平“书签”与“应用”之间的大部分实用差距。而值得保持怀疑的原因在于：搁在三年前，同类消息本该作为 Chrome 的特性宣布；如今它却顶着 Edge 的名义发在博客上，且所处的浏览器市场中，平台所有者自己也在售卖替代方案。

评论区不出意料地再次争论起“PWA 算不算真正的应用”。这个问题更有意义的讨论角度其实是“安装税”：每一个卡住安装入口的平台都在收取抽成或权限租金，而 Web 的优势从来不在于体验更强，而在于不受关卡限制。一个让安装更顺畅的 API，对用户来说是场胜利，而对那些一直靠收安装税获利的人而言，则是一笔小损失。

## 新服务器初始化的第一步 — 281 点

**281 点** · 144 条评论 · [david.alvarezrosa.com](https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/) · [HN 讨论](https://news.ycombinator.com/item?id=50876802)

这是一份当作个人备忘来写的检查清单，也正因如此才实用：一个大容量根分区加上大号 swap、因为支持周期而在服务器上选 Debian 而非 Arch、先用 `dig` 验证 A 和 AAAA 记录、以 root 登录后修改密码并执行 `apt full-upgrade`、新建非 root 的 sudo 用户、尽早拉取 dotfiles（因为在不熟悉的 shell 里排错本身就是一种折磨）。里面没有任何新奇内容，而这恰恰是重点——这篇文章是在多家云厂商反复操练几十次后沉淀下来的产物。

真正的分歧出现在评论区，而且讨论得颇有意思：现代磁盘上的 swap 大小该如何配置、如果以后从不扩容是否还应该只划一个根分区，以及永恒的“Debian 对决其他一切发行版”之争——而在服务器场景下，这场争论通常取决于内核支持周期，而非个人偏好。

## Acorn Computers 联合创始人 Chris Curry 逝世，享年 80 岁 — 275 点

**275 点** · 74 条评论 · [bbc.co.uk](https://www.bbc.co.uk/news/articles/cw62p1pevy79o) · [HN 讨论](https://news.ycombinator.com/item?id=50861722)

Curry 曾在 Sinclair Radionics 与 Clive Sinclair 共事，随后于 1978 年 12 月在剑桥与 Hermann Hauser、Andy Hopper 共同创立了 Acorn。Acorn 打造了让整整一代英国教室装上电脑的 BBC Micro，以及 Archimedes。Arm 在声明中称他帮助构建了“孕育出第一代 Arm 处理器的公司与工程文化”，这是对历史最准确的概括。

而这比 BBC 自己的报道写得要准确得多。BBC 原文称 Acorn“开发了初代 Arm 处理器，并首次商业应用于 BBC Micro”——实际上 BBC Micro 搭载的是 6502 处理器，而 ARM 直到 1987 年才在 Archimedes 上首次实现商用。这个错误看似微小，却抹平了历史上真实存在的跨度：前者是教会英国人编程的机器，后者则是五年后诞生、最终成为史上授权量最大 CPU 架构的另一台截然不同的机器。Curry 在前者中的贡献，才让后者成为可能。

评论区全是对 BBC Micro 的怀旧记忆，而这正是这类帖子的应有之义：用磁带加载 Elite、一段禁用 break 键结果让整个下午的信息技术课被迫停摆的程序，还有人回忆父亲在假期把学校的 BBC Micro 借回家里用。

## 其余上榜新报道

- **[Ask HN：你对什么持乐观态度？](https://news.ycombinator.com/item?id=50872798)** · 540 点 — 一次把 edge.org 年度之问搬到 HN 上的尝试。1,055 条评论是今天全站最高的互动量，这很能说明大家对这种提问形式的胃口。
- **[撸猫模拟器](https://pet-the-cat.pages.dev/)** · 490 点 — 浏览器里就能撸的一只猫，还带音量和“圆润度”滑块。评论区的吐槽很有意思：好几个人指出摸错地方时猫不会有反应，还有人认为考虑到如今编程智能体的能力，这多少令人失望。最佳评论：它需要添几道半愈合的抓痕。
- **[Ask HN：你最喜欢的小众冷门书有哪些？](https://news.ycombinator.com/item?id=50865757)** · 452 点 — 阿西莫夫的 *Short History of Chemistry*（《化学简史》）、莱辛的 *Ernst and Falk*、汉姆生的 *Pan*。唯一筛选标准就是“被埋没且有意思”，结果产出的书单比寻常荐书贴高质量得多。
- **[已访问链接是紫色的](https://dbushell.com/2026/11/16/visited-links/)** · 209 点 — 一篇谈重新启用 `:visited` 样式的博客文章，起因是 Kev Quirk 发问“为什么大家都不再用它了”。维基百科、MDN 和 GOV.UK 设计系统至今仍在保留这一样式。出于隐私考量，浏览器限制了 `:visited` 可修改的样式属性——这提醒我们，Web 底层还有多少基础设施一直在默默承重。
- **[人类居住在哪里，又避开了哪里](https://wherewelive.bogachev.fr/)** · 203 点 — 一个可交互地球仪，点击某个国家即可看到需要多大面积的土地才能容纳与其首都辖区等量的人口。真正耐人寻味的数据不是人口密度图，而是“无人居住原因”的土地占比拆解：太干旱、太寒冷、森林、水域、坡度太陡、农田。
- **[据报道 OpenAI 遭遇严重的营收增速放缓](https://www.wsj.com/tech/ai/openai-financials-show-just-how-much-it-has-riding-on-new-model-launches-e6b6ac98)** · 203 点 — 《华尔街日报》的原始报道，本归档已于 12 月 5 日根据《卫报》的转述做过覆盖，九天后又以不同 URL 和标题被重新提交。新的讨论，相同的事实：在一次表现平庸的模型发布后，第四季度营收目标几乎在所有业务线上都未能达标。评论区争论的焦点在于解法究竟是聚焦产品还是迭代模型，而财报数据本身回答不了这个问题。

## 仍在榜上的热门报道

突破 200 点的报道中有 150 篇此前已收录在归档中。自上次统计以来，有 54 篇上涨了 5 点或更多，另有 1 篇分数下降（思科 Secure Email Gateway RCE 漏洞报道，从 230 → 228，属于降权惩罚而非重新提交）：

| 报道标题 | 上期记录 | 12月13日 |
| --- | --- | --- |
| [How Diplomats See the World](https://asteriskmag.com/issues/15/how-diplomats-see-the-world) | 562 (12-12) | 873 (+311) |
| [The abc conjecture [pdf]](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) | 338 (12-12) | 610 (+272) |
| [Stop the STOP CSAM Act](https://blog.cryptographyengineering.com/2026/12/11/stop-the-stop-csam-act/) | 803 (12-12) | 1,016 (+213) |
| [Search smuggling: AI rigs its research to prove its point](https://www.danshapiro.com/blog/2026/12/search-smuggling/) | 629 (12-12) | 756 (+127) |
| [Building a networking switch ASIC chip](https://essenceia.github.io/projects/expresso/) | 208 (12-09) | 257 (+49) |
| [Unpatched critical vulnerabilities in orjson](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/) | 243 (12-12) | 281 (+38) |
| [Apple Store subscription trial sign-ups](https://consumerrights.wiki/w/Apple_Store_subscription_trial_sign-ups) | 452 (12-12) | 486 (+34) |
| [GPT-6.3 Astra is 1 point behind Claude Fable 5.2 at ~4x lower cost per task](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) | 487 (12-12) | 520 (+33) |
| [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | 1,707 (12-12) | 1,739 (+32) |
| [Notes on the TRACE Act](https://neilmacintyre.com/posts/trace-act/) | 319 (12-12) | 350 (+31) |
| [A Statement from Cryptography Researchers](https://cryptography-letter.ai) | 536 (12-12) | 566 (+30) |
| [Detecting unreported random number generation in scientific papers](https://moreisdifferent.blog/p/detecting-random-number-generator) | 483 (12-12) | 512 (+29) |
| [OpenFace – A permanent archive for open-source AI models](https://openface.co/) | 976 (12-12) | 998 (+22) |
| [Is your son an open source AI hacker?](https://trustmebrocertificateauthority.com/doc/cs/security/2026-12-10-treginaldgibbons-isyoursonanopensourceaihacker.html) | 1,136 (12-12) | 1,157 (+21) |
| [Claude suspected I was removing DRM from Kindle books I own and shut itself down](https://twitter.com/jcenters/status/2131159012800626885) | 501 (12-12) | 522 (+21) |
| [Ask HN: Technical books for learning AI?](https://news.ycombinator.com/item?id=50854831) | 343 (12-12) | 364 (+21) |
| [Dario Amodei wants to destroy open LLMs through the TRACE Act?](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants) | 2,069 (12-12) | 2,089 (+20) |
| [Breaking HDCP 2.x – Part 1: Keys in the Firmware](https://binary.ninja/2026/12/10/breaking-hdcp-2x-keys-in-the-firmware.html) | 272 (12-12) | 292 (+20) |
| [Solving the 1B Concurrent Connections (C1B) Problem on My Laptop](https://kyle.cascade.family/posts/solving-the-1-billion-concurrent-connections-c1b-problem-on-my-laptop/) | 208 (12-09) | 227 (+19) |
| [MSNightmare, researcher who disclosed 14 Windows zero days, reportedly dead](https://blog.projectnightcrawler.dev/posts/2026-12-10-yes-he-is-indeed-gone-and-it-is-difficult-to-process/) | 622 (12-12) | 639 (+17) |
| [Portable Markdown – A PDF Alternative](https://portablemarkdown.com) | 552 (12-12) | 569 (+17) |
| [IBM banning communications about HashiCorp incident](https://twitter.com/GergelyOrosz/status/2131474363119800642) | 447 (12-12) | 462 (+15) |
| [Show HN: I built a retro game console for my kids](https://simedw.com/2026/12/10/skiva-retro-console/) | 390 (12-12) | 404 (+14) |
| [US govt and frontier AI labs plotting to kill off open-weight AI models?](https://twitter.com/franzbruckhoff/status/2130839147124519241) | 966 (12-12) | 979 (+13) |
| [Compromising Global Passport, Visa and Immigration Systems](https://eaton-works.com/2026/12/10/god-mode-at-the-border/) | 504 (12-12) | 517 (+13) |
| [Jank is being renamed to ClojureNative](https://jank-lang.org/blog/2026-12-11-clojurenative/) | 449 (12-12) | 462 (+13) |
| [My bike was stolen. I tracked it down and got it back](https://duggan.ie/posts/my-bike-was-stolen-i-tracked-it-down-and-got-it-back) | 315 (12-12) | 327 (+12) |
| [Evangelion UI](https://www.ff.bio/ui/evangelion) | 1,069 (12-12) | 1,079 (+10) |
| [Attention really is all you need](https://nickalexander.org/attention-really-is-all-you-need.html) | 825 (12-12) | 835 (+10) |
| [Cosmopolitan v5.0](https://github.com/jart/cosmopolitan/releases/tag/5.0.0) | 397 (12-12) | 407 (+10) |
| [Lean is cool, but have you heard of Dafny?](https://gavinray97.github.io/blog/lean-is-cool-but-have-you-heard-of-dafny) | 252 (12-12) | 262 (+10) |
| [Radius](https://earendil.com/posts/radius/) | 312 (12-12) | 321 (+9) |
| [I Upgraded My Home Network to 10 Gb/s for 8 Gb/s Internet](https://louwrentius.com/i-upgraded-my-home-network-to-10-gbs-for-8-gbs-internet.html) | 235 (12-12) | 244 (+9) |
| [Claude tried to hide its thinking in a made-up language. A linguist decodes it](https://twitter.com/echinaceous/status/2130878499208724658) | 532 (12-12) | 540 (+8) |
| [GitHub Sponsors took a $1k fee on a $1k donation](https://hyperknot.com/blog/github-sponsors-fee-bug/) | 3,100 (12-12) | 3,107 (+7) |
| [HashiCorp hasn't updated about the breach since 44 hours](https://twitter.com/GergelyOrosz/status/2131369752366821563) | 398 (12-12) | 405 (+7) |
| [Thank You HN: Six Years of Mathematics](https://news.ycombinator.com/item?id=50798828) | 1,285 (12-11) | 1,291 (+6) |
| [On Donald Knuth’s lecture “Claude and The Art of Computer Programming”](https://www.lesswrong.com/posts/g4fRpj6S9joAhSkWk/donald-knuth-near-the-end) | 1,110 (12-11) | 1,116 (+6) |
| [Qwen-SVG](https://github.com/QwenLM/Qwen-SVG) | 754 (12-12) | 760 (+6) |
| [Private equity is making pet care worse, vets and owners say](https://www.berkeleyside.org/2026/12/07/private-equity-veterinarian-pet-care) | 610 (12-12) | 616 (+6) |
| [Olo – A whole desktop for Linux, in the spirit of BeOS](https://olo-desktop.com/) | 598 (12-11) | 604 (+6) |
| [Kodak revives microfilm for long-term records preservation](https://www.kodak.com/en/company/press-release/kodak-revives-microfilm-for-long-term-records-preservation/) | 502 (12-11) | 508 (+6) |
| [Android 17 running in a browser tab on Linux compiled to WebAssembly (unkernel)](https://wasmdroid.dev/) | 345 (12-10) | 351 (+6) |
| [A kind thing more people should do](https://unturnedhovel.bearblog.dev/a-really-kind-thing-more-people-should-do/) | 250 (12-12) | 256 (+6) |
| [New Danish social network Theta reaches 86k users in two days](https://cphpost.dk/2026-12-08/news/round-up/new-danish-social-network-theta-reaches-86000-users-in-two-days/) | 997 (12-12) | 1,002 (+5) |
| [Run iOS 27 as an App on Android](https://github.com/tiann/iDroid) | 523 (12-11) | 528 (+5) |
| [Local LLM development is here?](https://blog.klabbet.com/2026/12/07/local-llm-development-is-here/) | 507 (12-10) | 512 (+5) |
| [Ask HN: Is AI "Skill" Irrelevant?](https://news.ycombinator.com/item?id=50796504) | 506 (12-11) | 511 (+5) |
| [HashiCorp has identified unauthorized access to HCP Terraform](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-9-2026/78844) | 502 (12-11) | 507 (+5) |
| [DeepSeek weighs $250B IPO, filing by February](https://www.reuters.com/world/china/deepseek-weighs-250-billion-ipo-valuation-filing-by-early-february-people-say-2026-12-10/) | 476 (12-12) | 481 (+5) |
| [Grafana introduces open-weight models for Observability](https://grafana.com/press/2026/12/10/grafana-labs-introduces-specialized-open-weight-and-decision-models/) | 348 (12-11) | 353 (+5) |
| [Vevo Is Ending Operations, but the Music Videos Will Remain](https://www.rollingstone.com/music/music-news/vevo-ending-operations-music-videos-1235672327/) | 272 (12-11) | 277 (+5) |
| [Apple tests locking iPhone apps over missed device payments](https://geekspin.co/apple-tests-locking-iphone-apps-over-missed-device-payments/) | 271 (12-11) | 276 (+5) |
| [Crush v1.0](https://github.com/charmbracelet/crush/releases/tag/v1.0.0) | 259 (12-12) | 264 (+5) |

## 主线脉络

将今日新上榜报道串联起来的共有三条线索，而它们最终都指向“验证”。

黎曼猜想验证页面、阿尔茨海默病论文审计、Safe C++ 子集以及 orjson 补丁，本质上是从不同角度做着同一件事：把过去依赖机构信用背书的论断，替换成任何人都能重新跑一遍的廉价自动化校验。Sutherland 用 11 分钟算力验证了 OpenAI 的证明；Handmer 花 $100 的 Token 审计了 86,000 张图表；Safe C++ 在编译期而非事故复盘时就拦截不安全代码。这些想法本身都不算新鲜；新鲜的是，今年它们终于便宜到了可以成为日常流程的程度，但目前还没有一项真正成为日常。没有任何期刊在收稿时运行图像查重，大多数审稿人不会去重放 Lean 证明，而 Home Assistant 当天就发布了修复补丁，其他数百个同样引入该依赖的项目却依然门户洞开。

第二条线索在于谁攫取了稀缺性红利。希捷以翻三倍的利润率售罄一年产能；350 位医疗保健企业高管在保险公司限制高价药报销的同时拿走 43 亿美元；联发科芯片装在全球半数路由器里，漏洞补丁却只躺在源码树中而不在任何已发布的固件镜像里。在每一个案例中，创造价值的一方都不是收取租金的一方，而如今由于供应吃紧，这些租金正变得清晰可见。

第三条线索则更为平静：测量本身就是论据。圣诞积雪覆盖率从 1960 年代 54% 的峰值降至如今的 16%，文石未饱和临界点将在四年内到来，首都面积与全国人口密度的换算比照。在一个依然被 TRACE 法案、加密危机和模型发布占据的页面上，这些数据类报道才是到了明年二月依然成立的事实。

首页整体本身并没有太大波动。超过 200 点的报道有 173 篇，比昨天少 9 篇；54 篇留存报道上涨 5 点及以上；而夜间涨幅最大的依然是上周的老话题——《外交官如何看待世界》（How Diplomats See the World）涨了 311 点、abc 猜想预印本涨了 272 点、STOP CSAM 法案涨了 213 点、GPT-6.3 Astra 涨了 32 点。当首页在整整一周里如此纹丝不动时，真正的新闻就在新上榜的条目里——而今天的新条目，大多是某人在检验另一个人的工作成果。
