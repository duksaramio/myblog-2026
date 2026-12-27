---
title: "Hacker News 首页精选 — 2026年12月27日"
pubDate: 2026-12-27
description: "MIT Media Lab 用互不重叠的程序化藤蔓花卉填满任意字体，清华学者实现 38 步 SHA-512 实用碰撞攻击，Science 研究记录了 LLM 在患者质疑下放弃安全医疗建议。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

截至 PST 13:00，排名前 500 的帖子中有 147 条突破 200 点，随着圣诞节后的投稿量逐渐回升，高于昨天的 132 条。本期归档新增 26 条报道，另有 121 条延续上榜，其中 14 条分值波动达到或超过 20 点。今天的首页在坚硬的物理天花板——EUV 光刻产能占比、湿实验生物学、I2S 扬声器时钟、PCIe 带宽——与 2026 年末反复上演的争论之间摆动：工程师究竟还要不要读代码、还要不要信任模型的拒答，以及还要不要继续制造没人愿意下载的软件。

## 用互不重叠的程序化花卉图案填充任意形状 — 541 点

**541 点** · 44 条评论 · [media.mit.edu](https://www.media.mit.edu/projects/non-overlapping-floral-patterns/overview/) · [HN 讨论](https://news.ycombinator.com/item?id=51065904)

MIT Media Lab（Future Sketches 团队）的 Lingdong Huang 把装饰纹样当成一道几何排布问题来解：不拥挤也无大片留白的高空间频率、元素互不重叠的平面性，以及贴合任意二维轮廓的可塑性。算法先用泊松盘采样（Mitchell 最佳候选算法）撒下锚点，再借 Voronoi 图划定叶片与花朵的边界，最后用图算法和平滑 B 样条让藤蔓*绕着*单元边缘连接，确保茎蔓绝不压住花瓣。这套流程可通过 OpenType `COLR` 表导出华丽的彩色花体字，文末还附上一场逐帧渲染的 *Bad Apple!!* 压力测试。

评论区以欣赏和延伸讨论为主。读者们顺势分享了多款同类工具——用于 LaTeX 留白的 `florilegium`、Jemmybutton 为拜恩版《几何原本》绘制的 MetaPost 首字母插画、基于 Wong、Zongker 与 Salesin（SIGGRAPH 1998）论文的 `costel-grosu/floral`——还有人打算把它搬上 Cricut 刻字剪纸机。当有评论称这是重造 Oskar Stålberg 的波函数坍缩（WFC）算法时，回复利落地反驳称 WFC 本质上是模式学习算法，而非 Voronoi 边缘寻路。最犀利的视觉批评指向 *Bad Apple!!* 演示：由于每一帧都从头生成，运动边缘附近的花朵会出现明显抖动。

## 针对 SHA-512 的新碰撞攻击 — 468 点

**468 点** · 151 条评论 · [eprint.iacr.org](https://eprint.iacr.org/2026/3595) · [HN 讨论](https://news.ycombinator.com/item?id=51072633)

清华大学 Sitong Yuan 与 Hongbo Yu（2005 年 MD5 与 SHA-1 破译论文合著者）于 12 月 25 日在 IACR Cryptology ePrint（`2026/3595`）发布预印本，给出了 37 步与 38 步 SHA-512 首个实用级标准 IV 碰撞攻击，并将 39 步理论攻击大幅推进。作者将提前一步结束的新消息差分结构与基于 SAT 的特征搜索、`CV[0]` 早期剪枝过滤以及缓存分组窗口位图匹配相结合，把 37 步复杂度从 2⁷⁵·² 压至 2⁵²·³⁹ 次压缩（99.29 MiB），38 步从 2⁹⁹·⁰ 压至 2⁵³·⁵⁸ 次压缩（7.06 GiB），并给出了经验证的实际碰撞消息对；39 步复杂度也从约 2¹⁰¹ 降至 2⁹³·⁰¹（40 MiB，零预计算），附带具体半自由起始碰撞。

评论区很快替只看标题的读者补上了分寸感：完整 SHA-512 为 80 步（SHA-256 为 64 步），因此现实部署仍留有巨大安全裕度。不过推进速度依然引人侧目——实用碰撞从 2024 年的 28 步一路逼近至 38 步，有评论者将 2⁵³·⁵⁸ 折算为约 1,479 个 V100-小时——而第 38 到 39 步之间横亘着 2³⁹·⁴ 倍（约 7,500 亿倍）的计算量断崖。另有回复特意引述论文说明来给“AI 颠覆论”降温：核心研究思路与方法论由人类作者提出，AI 智能体主要用于代码实现。

## 抽走梯子，锁死未来 — 460 点

**460 点** · 194 条评论 · [joshstrange.com](https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/) · [HN 讨论](https://news.ycombinator.com/item?id=51074546)

Josh Strange（本人也在讨论串中现身）于 12 月 27 日发表长文，直指前沿 AI 实验室与监管机构正在把技术从“平等化工具”改造成封闭收租的壁垒。文章列举了阻止智能体访问 Amazon、打断正当调试的安全护栏，以及禁止利用模型进行“预训练”或开发竞品的条款，认为 Anthropic 和 OpenAI 把知识包装成危险品，实质是将其当作竞争权力加以垄断；作者还将 Flock 车牌监控网络视作现实世界里“安全作秀”锁死的镜像。

回复围绕诊断与对策分成几派。有评论者提到一张数学家陶哲轩（Terence Tao）向开源模型请教数学问题的截图，将其视为未来科研准入收窄的灰暗预兆；随后有人补充，陶哲轩早在 2025 年 9 月便联合创办了 SAIR，专门构建开放权重与开放规范的数学模型。另一派主张追求*独立性*（确保随时能在下拉菜单中切换不同模型）比追求绝对平等更现实；但怀疑派反问，一旦监管俘获和高昂认证门槛落地，那个下拉菜单恐怕只剩下一家家规则雷同的“安全认证”卡特尔。

## 生物学的苦涩教训：算力并非总能赢 — 458 点

**458 点** · 473 条评论 · [aaronfeller.substack.com](https://aaronfeller.substack.com/p/the-bitter-lesson-of-biology) · [HN 讨论](https://news.ycombinator.com/item?id=51061657)

Aaron Feller（本人也在评论区参与讨论）12 月 2 日发布于 *Latent Spaces* 的文章，反驳了 Dario Amodei 和 Demis Hassabis 所谓“AI 将在 5 到 10 年内压缩一个世纪的生物学并治愈大多数疾病”的论断。Feller 认为，Rich Sutton 的《苦涩的教训》（*The Bitter Lesson*）只在算力能够替代物理现实时成立，而生物学拒绝配合：人类约 19,000–20,000 个蛋白编码基因中，学界仍高度集中在其中约 2,000 个；湿实验数据既稀缺又充满噪声且高度依赖上下文（前临床看好的抗癌药物在人体临床中成功率不足 8%）；基于 MD、DFT 或 FEP 模拟训练出来的模型，只是摊薄了模拟器本身的近似误差。他把真正瓶颈钉死在人体试验成本表上：单个成功的 I–III 期临床项目约 $40M–$150M，计入失败项目后的现金研发支出高达 $300M–$1.4B。

473 条评论上演了湿实验派与算力至上派的正面交锋。一位合成生物学家指出，生物学根本没有清晰的 API 边界，随机浓度变化直接决定功能；一位时间生物学家补充说，单时间点采样会把昼夜节律相位信息彻底抹平，而要在多个时间点取样往往意味着销毁生物体。另一派则押注砸向自动化湿实验的海量资本、RLVR 奖励预言机以及复利式提效，并举出 DeepMind 的 AlphaFold 为例——但立刻有人反驳，AlphaFold 的架构本身高度依赖领域定制，恰恰不是“苦涩教训”式纯通用方法的胜利。

## 日本年度词汇选出“gyurareru”，意为被 AI 抢走饭碗 — 450 点

**450 点** · 232 条评论 · [nippon.com](https://www.nippon.com/en/articles/-/58275) · [HN 讨论](https://news.ycombinator.com/item?id=51072023)

Nippon.com 12 月 17 日报道，词典出版商三省堂选出 **gyurareru**（ギュられる）作为 2026 年度词汇——它把“奇点”（*shingyuraritī*）中的音节 *gyu* 与被动后缀 *-rareru* 拼在一起，字面意思近乎“被奇点化”。这篇报道同时是一则精巧的辞书编纂随笔：评委小野正弘回忆自己在二十多岁时为“老妻”（*rōsai*）撰写释义，没有直白写成“年老的妻子”，而是写下“与（说话人）一同变老的妻子”，以此说明个体的语言分寸感让词典编辑没那么容易被标题里的技术浪潮吞没。

评论区的在日读者迅速给标题降温。多位用户直言在职场和社交场合从未听过 *gyurareru*，觉得这更像是三省堂编辑的心头好，真正随处可见的新词反而是形容多巴胺劫持的 *doparu*（ドパる）与 *dopagaki*（ドパガキ）；不过也有人援引日文维基指出，该词源自 2025 年一篇博客，经《日本经济新闻》传播后在求职者与应届生中渐广。顺带一提，清水寺公布的日本年度汉字为“嵐”（风暴），而中国 2026 年度字词国内选出“智”与“词元（token）”，国际选出“人”与“AI 治理”。

## Asahi Linux 进展报告：Linux 7.4 — 385 点

**385 点** · 158 条评论 · [asahilinux.org](https://asahilinux.org/2026/12/progress-report-7-4/) · [HN 讨论](https://news.ycombinator.com/item?id=51072336)

Asahi Linux 12 月 27 日发布的 Linux 7.4 进展报告，把克制的内核上游提交记录与一段精彩的硬件排障侦探故事揉在一起。Yureka 提交了 Apple M5 系列的初始 DeviceTree（已足以在帧缓冲中启动企鹅）；Michael Reeves 提交了用于能耗感知调度的 M3 CPU 工作点信息以及 M3 KVM 虚拟化变通补丁（Apple 核心自称支持 Arm PMUv3，却无法正确拦截客户机访问）。全篇高潮是音频故障：将扬声器采样率从 48 kHz 放开到 96 kHz 后，唯有使用 TI TAS2770 功放（而非其他机型常见的 TAS2764）的 M1 MacBook Air 与 13 英寸 M1 MacBook Pro 会因电压/电流采样反馈数据损坏而导致 `speakersafetyd` 崩溃。报告同时介绍了全新的 Taptic Engine HID 驱动、`libinput` 掌触上报，并回顾了 2026 年完成的 M3 支持、AVD 硬解、实验性 DisplayPort/Thunderbolt 与 MacBook Pro 120 Hz 显示。

评论区照例将其与借助大量 AI 加速的竞争项目 Aurora Silicon 进行对比。支持者赞赏 Asahi 的文档质量与长期上游可维护性，也有务实派认为两者可以互补：用 AI 辅助快速探索原型，靠人工严格审查推进上游内核。还有读者感叹，如今能读到一篇不夹带营销废话、真正尊重读者智商的技术博客已属难得。

## 用于清除放射性金属的口服药在首次人体试验中耐受性良好 — 367 点

**367 点** · 85 条评论 · [michiganmedicine.org](https://www.michiganmedicine.org/health-lab/pill-designed-remove-radioactive-metals-well-tolerated-first-human-trial) · [HN 讨论](https://news.ycombinator.com/item?id=51055663)

Michigan Medicine 原文对自动化抓取返回了 HTTP 403，以下细节综合了 Michigan Medicine、NIH 与 *JAMA* 公开摘要及 HN 讨论引述。该 I 期试验由 Michigan Medicine 与 SRI International 主导，评估了口服螯合剂 **HOPO 14-1**——旨在结合钚、铀、镅、锔等放射性锕系元素并排出体外，替代目前必须静脉注射或雾化吸入的 DTPA 疗法。42 名健康成年志愿者接受了 100 mg 至 7,500 mg 的单次剂量，药物整体耐受良好、无严重不良事件，主要副作用是高剂量下的轻至中度肠胃不适、呕吐与腹泻。

HN 评论者很快收窄了它的实际适用场景。熟悉核领域的读者指出，该药仅针对锕系元素，适用于核燃料工厂吸入事故或利特维年科式投毒，而非核爆沉降中的主要裂变产物或滞留肺部的不可溶颗粒。另一些人认为它更被低估的价值在于同样能螯合铅与汞。讨论还延伸至处方限制与应急储备之争，并有人翻出一份原本预计 2024 年出结果的旧版 NIH 通告。

## Roughly Here：仅靠网络延迟定位你的位置 — 355 点

**355 点** · 156 条评论 · [roughlyhere.com](https://roughlyhere.com/) · [HN 讨论](https://news.ycombinator.com/item?id=51053815)

作者（`gage_berghoff`）开源（MIT，`GBerghoff/roughly-here`）的一款纯客户端演示工具：向 238 台拥有已知 WGS84 坐标（精确到小数点后两位，约 1 km）的服务器发送 `HEAD` 请求，仅凭往返延迟（RTT）反推你所在的地理位置。

网络老手立刻解释了为什么标题里非得加个“Roughly（大概）”。一位研究生回忆起当年的“几何诅咒”——由于相邻自治系统缺乏直连对等，真实互联网路由处处违反三角不等式；另一人则纠正这并非三角测量（triangulation），而是三边测量（trilateration）。实测反馈印证了局限：斯德哥尔摩用户被定位到苏黎世，罗马尼亚流量从德国出口（落在 1,650 英里半径内），佛罗里达用户在迈阿密与迈尔斯堡之间来回跳动。大家一致认为它主要定位的是 ISP 出口或 VPN 网关，改用 RIPE Atlas 探针或 PTR 机场代码或许能收敛范围，但只要能控制本地协议栈，随便加点人工延迟就能骗过算法。

## Ask HN：“别再读代码了”之类的帖子到底是怎么回事？ — 339 点

**339 点** · 318 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=51063238) · [HN 讨论](https://news.ycombinator.com/item?id=51063238)

自称 99% 代码靠 LLM 生成、但仍逐段精读关键逻辑的 `pacarvalho` 发帖反驳近半年来“编程已死 / 不要再读代码”的流行口号。他的三条理由是：在熟悉的代码库里读代码和读自然语言文档耗差不多；团队心智模型依赖文档常常略过的实现细节；不审阅产出就没法指导新人。他还断然拒绝了“汇编到高级语言”的类比：编译器委派的是繁琐劳动，LLM 委派的却是*行为决策*。

318 条回复揭示了团队为何仍忍不住松手。`layer8` 进一步收紧论证：症结不在是否确定，而在于源码能否让你推理程序的保证边界，而未保存的提示词一旦蒸发就只剩代码本身。对立面一位开发者坦承，自己不读代码并非出于信仰，而是让另一套智能体画流程图总结更快，况且雇主要求 5–10 倍产出，高频改动也让“熟悉的代码库”不复存在。怀疑派认为靠卖 token 维生的厂商正有意推动“去人工审查”话术以搬走消耗瓶颈，而务实派则折中为站在更高维度看 diff——检查影响面、改动范围与 N+1 查询，而非死盯每个循环。

## JSON Huang：在 GPU 上解析 JSON 的算法 — 311 点

**311 点** · 60 条评论 · [chunkofcoal.com](http://chunkofcoal.com/posts/gpu-json/) · [HN 讨论](https://news.ycombinator.com/item?id=51075712)

`matthewmatthew` 12 月 27 日发表的系列首篇（“映射、幺半群与前缀扫描”），借此展示他为 GPU 编程带来 Rust 迭代器手感的新库 `pleasant`，灵感来自 Raph Levien 的“humblingly parallel”演讲。文章以 `["hello , world" , 28]` 为引子（两个一模一样的逗号字节，只有第二个是结构分隔符），演示如何把看似串行的 RFC 8259 解析拆解为运行在 SIMT 线程上的并行 map、monoid 与 prefix scan。

评论区在为谐音梗点赞之余拿出了硬核拷问。多位工程师要求与 `simdjson`（CPU 解码约 5 GB/s）对比时必须计入 PCIe 数据搬运耗时，指出除非数据本就驻留在 GPU 上或使用统一内存/NVLink，否则 10 KB 以下的文档只会在传输开销里白亏。`ashvardanian` 分享了 StringZilla v6 在 GH Archive 上的实测数据（不含传输，RTX PRO 6000 Blackwell 上 JSON Pointer 达 131.00 GB/s、JSONPath 16.00 GB/s，对比单核 Intel Granite Rapids 的 3.48 与 1.40 GB/s）；另有人给出 Apple Metal 版 `gpu_rg` 在热缓存 256 MiB 日志上比 `ripgrep` 快 3.4–3.8 倍的成绩。

## Nvidia AI 芯片占用全球 6–9% 的 EUV 产能，较 2023 年的 1% 大幅攀升 — 287 点

**287 点** · 201 条评论 · [epoch.ai](https://epoch.ai/data-insights/nvidia-euv-capacity-share) · [HN 讨论](https://news.ycombinator.com/item?id=51073598)

Epoch AI 研究员 Luukas Heydemann 12 月 22 日的数据洞察估算，2026 年制造 Nvidia AI 加速器消耗了全球 ASML 极紫外（EUV）光刻曝光产能的 **6–9%**（模型区间约 5.8–8.9%），显著高于 2023 年的约 1% 与 2025 年的约 4.1–6.6%。结论很直白：不管算力需求如何膨胀，芯片供给越来越受制于物理 EUV 设备扩产的速度。

意外的是，HN 主流反应竟然是松了口气——不少读者本以为早已远超 9%。怀疑者随即追问该估算是否包含配套 HBM 内存的 EUV 层数，以及芯片中仍有大量非 EUV 工艺占比（Blackwell 仍停留在 TSMC 4 nm，而 Apple 凭约 25% 的营收占比率先锁走了 2 nm 产能）。当有人惊叹瓶颈系于“一家荷兰公司”时，回复补充说 EUV 光源由美国圣迭戈的 Cymer 制造并受国防管制，光学部件则来自德国；也有人追问华为力推的 DUV AI 算力未来会追到什么程度。

## 我花了 4 天试图伪造人类鼠标轨迹 — 286 点

**286 点** · 78 条评论 · [sylvestre.dev](https://sylvestre.dev/blog/human-mouse-movement) · [HN 讨论](https://news.ycombinator.com/item?id=51035710)

一篇记录四天对抗 Playwright 机器人检测的 12 月 23 日精炼排障日志。作者从瞬移式 `page.mouse.move` 一路升级到三次贝塞尔曲线（形状像人但速度匀速），再引入 Flash 与 Hogan 1985 年的最小加加速度（minimum-jerk）速度曲线，最后测试直接复用 2,356 条真实轨迹变形的 Python 库 `cursory`。针对 README 声称“检测需要不切实际算力”，作者将 2,000 条生成轨迹归一化后反查公开数据集，**61%** 的情况精准命中了原始录音记录。用 `perf_counter()` 修正每次调用约 14 ms 的漂移后，脚本*依然*被拦截——直到抓出浏览器原始事件，才发现 `pointerdown` 与 `pointerup` 在 0.1 ms 内于按钮绝对像素中心 `(140, 525)` 触发，且跨越 iframe 时事件流直接断开。

讨论顺势延伸到误伤与攻防两端。`keyd`、`warpd`、`keynav` 与 Vimium 等键盘鼠标用户抱怨，直线跳转经常被风控判作机器，让自己天天交“验证码税”，网页正变得越来越不利于人体工学和无障碍工具。一位反检测浏览器作者称伪造 GPU 与字体比拟真鼠标曲线管用得多，而另一名读者点出作者上一篇文章研究的是绕过 Rockstar Games 反作弊——提醒大家这类绕过演示向来双刃剑属性拉满。

## Ask HN：你最喜欢的深刻、优雅或美丽的解释是什么？ — 282 点

**282 点** · 307 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=51073273) · [HN 讨论](https://news.ycombinator.com/item?id=51073273)

`joddystreet` 仿照 John Brockman 的 `edge.org` 年度提问在 12 月每日连载的第 15 篇，今天征集那些彻底重塑你认知框架的绝妙解释。

307 条回复堪称 HN 思想金曲榜：用狭义相对论解释磁场（物理学者随即精准修正：洛伦兹变换联系了 `E` 与 `B`，但在静止系下不能消掉纯 `B` 场）、Steve Jobs 1983 年把计算机比作“以荒谬速度跑琐碎指令的魔术”的演讲（有回复指出 LLM 打破了这个心智模型）、科斯以交易成本解释企业为何存在、把对称性与守恒律绑定的诺特定理、将科学视作数据压缩的柯尔莫哥洛夫复杂度、Curry-Howard 同构、Amar Bose 从麦克斯韦方程推导出基尔霍夫定律，以及《哥德尔、艾舍尔、巴赫》里的 MIU 系统。

## 亚里士多德教导亚历山大大帝的学校遗址出土鹅卵石马赛克 — 262 点

**262 点** · 91 条评论 · [archaeologymag.com](https://archaeologymag.com/2026/12/pebble-mosaic-found-at-the-school-mieza-greece/) · [HN 讨论](https://news.ycombinator.com/item?id=51057952)

希腊北部米埃扎（Mieza）的王室体育馆宴会厅（约 240 m²，可摆 24 张卧榻）出土了一幅公元前 4 世纪中叶的 150 m² 鹅卵石马赛克地面。四周饰以类似腓力二世盾牌的双层希腊回纹，中心是金色花萼中的白花，四周延伸出百合、玫瑰、番红花、鸢尾与水仙，四角点缀四尊半人半花女性形象。其面积是艾加伊（Aigai）王宫同类马赛克的三倍，被希腊文化部长称为迄今最大古典时期鹅卵石铺面。

评论区很快搬出古典学家的谨慎态度。有人指出普鲁塔克其实记载亚里士多德在米埃扎的*宁芙神庙洞穴（Nymphaeum）*授课，而非这座独立的体育馆；《纽约时报》报道也审慎地只说他*可能*在此任教（这里亦不同于雅典的吕克昂学院）。除分享希腊文化部发掘视频外，讨论就在面对 2,400 年前地面的惊叹与例行的巴尔干命名争执之间摇摆。

## Tinyapps.org：小于 1.44 MB 的 Windows 与 Mac 软件目录 — 257 点

**257 点** · 41 条评论 · [tinyapps.org](https://tinyapps.org/) · [HN 讨论](https://news.ycombinator.com/item?id=51073734)

老牌微型软件目录 `tinyapps.org` 再度上榜（距上次在 HN 引发大讨论已过去九年），它专门收录体积小于 1.44 MB 的 Windows、macOS 与 Palm OS 实用工具，如今主要作为不定期技术博客和文档库运转。

41 条评论像极简软件名人堂：前 NaN 开发者 Erwin Coumans 回忆 Ton Roosendaal 当年执意要把带 GameBlender 的 Blender 3D 塞进一张软盘；至今仍有人在用 SciTE、HxD、Sumatra PDF、PuTTY、LICEcap 和 foobar2000。技术向的回复质疑体积榜单忽略了静态与动态链接差异，另一人则奉上 HN 必考勘误：标准高清软盘物理容量为 1,474,560 字节（1.41 MiB 或 1.47 MB，FAT12 格式化后剩 1.39 MiB），所谓“1.44 MB”只是混用了 1,000 × 1,024 字节。

## Show HN：面向 Home Assistant 的触控屏方案 — esphome / lvgl — 251 点

**251 点** · 67 条评论 · [github.com](https://github.com/MaxGramser/homeassistant_espscreen) · [HN 讨论](https://news.ycombinator.com/item?id=51059526)

由 `tuct` 提交的 Show HN，展示基于 ESPHome 与 LVGL 的 Home Assistant 触控屏仪表盘项目 `homeassistant_espscreen`（近期刚改名为 `tessera`，马上有评论指出这与已有仓库 `dmellok/tesserae` 重名）。

Home Assistant 创始人 Paulus（`balloob`）亲自现身，称开放的本地数据同时面向用户、脚本与 AI 开放，才催生了这类硬件改造热潮。读者们晒出各自方案：借 Codex、LineageOS、LVGL 和内置 `tailscaled` 复活的老款三星 Tab S 8.4；直接写 `/dev/fb0` 驱动 reMarkable 2、Kobo 和旧 Kindle 的 Go 框架；以及墨水屏路线（`hass-eink-dashboard`、OpenDisplay）。最冷静的差评来自一位 10 年 HA 老用户：他买了块 4 英寸 Guition 屏试水，评价界面“明显是毫无 UX 规范的氛围编程产物”，而且项目更新太勤，每次都得手动重打本地补丁。

## Superintelligence 1：72.9M 参数“前沿”推理语言模型 — 245 点

**245 点** · 158 条评论 · [github.com](https://github.com/CyberTofue/Superintelligence-1) · [HN 讨论](https://news.ycombinator.com/item?id=51062125)

一款 Apache-2.0 协议的 72.9M 稠密解码器推理模型（20 层、512 维嵌入、GQA、块注意力残差、2,048 上下文），经 20B token 预训练以及 SFT + 预算感知强化学习（SAPO / Dr. GRPO）后训练，Hugging Face 上提供的 GGUF 权重体积仅 48.5–146.6 MB。v1.1.0 自报成绩为 GSM8K 18.95%（maj@8 为 23.58%）、SciQ 79.40%、ARC-Challenge 27.30%、MATH-500 4.00%（maj@8 为 7.20%）。

不出所料，这个狂野的名字直接撕裂了评论区。批评者指责项目只拿老旧的十亿级模型做对比却避开了 `<100M` 同量级对手，有人直接贴出更刺眼的对比表：它在 HellaSwag（45.8% vs. 31.8%）、WinoGrande（60.4% vs. 50.9%）和 PIQA（79.2% vs. 58.7%）上落败，仅在 ARC-Easy（31.3% vs. 47.5%）和 GSM8K（4.69% vs. 19.0%）领先。辩护者则把名字当作反讽调侃，肯定独立开发者开源训练数据与代码的诚意，并将其与 PleIAs 的 Baguettotron 以及 Karpathy 的微型“推理核心”构想并列。

## Dav1d 1.6.0 Concorde — 243 点

**243 点** · 48 条评论 · [jbkempf.com](https://jbkempf.com/blog/2026/dav1d-1.6.0/) · [HN 讨论](https://news.ycombinator.com/item?id=51071146)

VideoLAN 于 12 月 26 日发布 `dav1d 1.6.0`（继 *Road Runner* 与 *Sonic* 后开启 *Concorde* 系列），包含 8 位贡献者的 137 次提交，其中超过 100 次出自 Henrik Gramner。与主攻汇编的 1.5.5 不同，1.6.0 将帧级线程调度器重构为近乎无锁的任务栈与显式内存序，移除了每帧互斥锁，仅在真正有任务时才唤醒线程：**64 线程下上下文切换骤降 20 倍**，1080p 解码速度提升 **约 40%**（32 线程约 12%，4–8 线程亦涨 2–3%），打包块元数据缩小 4 倍（1080p 峰值内存降 6–17%），胶片颗粒 AVX2 代码去掉慢速 gather 后提速 2–3 倍，并针对 Cortex-A53/A55 等小核增加了 ARM64 预取。维护者同时透露，主力正转向 AV2 解码器 `dav2d`。

系统程序员一眼认出了这套调度课：`JoelJacobson` 指出 PostgreSQL 19 刚刚修掉了 `LISTEN/NOTIFY` 中如出一辙的无效唤醒开销，另有回复提到心跳调度（heartbeat scheduling）。而在落地层面，一位流媒体平台运营者抱怨 Apple 依然在没有硬件解码器的旧款 Mac（M3 以下）与 iPhone 15 Pro 以下设备上禁止 Safari 软解 AV1，迫使站点无论 `dav1d` 多快都得继续保留 H.264 回退方案。

## 他是全球头号通缉犯之一，于是他买下了一个西非国家 — 240 点

**240 点** · 111 条评论 · [pulitzercenter.org](https://pulitzercenter.org/stories/he-was-one-worlds-most-wanted-men-so-he-bought-west-african-country) · [HN 讨论](https://news.ycombinator.com/item?id=51072509)

普利策中心转载的 2026 年 9 月《经济学人》/*1843* 深度调查（自动抓取仅取得普利策中心导航框架，内容据原报道与讨论串引述整理），追踪荷兰在逃毒枭 Jos Leijdekkers（外号“Bolle Jos”）涉嫌渗入塞拉利昂政界与安保高层、将该国打造成可卡因中转枢纽的经过。

评论区把时间线补到了 12 月：荷兰警方已将悬赏提高至 200 万欧元，塞拉利昂总统本月早些时候也基本承认了他在境内（`nos.nl`），据称还试图拿他换取一名流亡异见者；另有人贴出 12 月 18 日新闻，称其母亲和姐妹因洗钱罪被判缓刑。还有读者提醒应优先提交《经济学人》原始链接而非镜像站，而一条将毒资比作“外商投资”的逆向观点迅速被巴勃罗·埃斯科瓦尔的例子驳回。

## 2026 年 Obsidian 现状报告 — 239 点

**239 点** · 159 条评论 · [obsidian.md](https://obsidian.md/2026/) · [HN 讨论](https://news.ycombinator.com/item?id=51067212)

Obsidian 年度调研（2026 年 10 月 1–28 日开展，4,100 人参与、3,801 人完成；引言注明 3,785 人贡献了 272,344 条数据点）在 2026 年末的软件圈显得格外平和：85% 同时在桌面与移动端使用（近 20% 使用 Linux），三分之二已使用两年以上（6 个月内新用户仅 4%），94% 安装社区插件，90% 最看重本地文件与离线可用，整体满意度高达 **97%**（不满意者仅 27 人）。AI 态度分化则极为鲜明：40% 会在库中使用 AI（应用本身零内置 AI，多数用户直接把 Claude Code、Codex、Cursor 等外部智能体指向本地 Markdown，五分之一将其用作智能体记忆或 LLM 维基），但 AI 用户中仅约**三分之一**对这些工具感到满意（过半持中立态度）。报告也提到了 2026 年新推出的 Obsidian CLI 与 Headless Sync。

CEO Steph Ango（`kepano`）现身答疑（自嘲“八人小公司挂个 CEO 头衔有点夸张”）。面对 Android 启动慢至 8 秒的抱怨，他指向 12 月 22 日用 Kotlin 原生重写的 **Obsidian 1.16**，并提醒检查 Dataview、Omnisearch 等启动索引插件。桌面端 Electron 依然槽点满满，用户也持续呼吁官方付费自托管同步服务端和网页版，评论区多位转向 Silverbullet 的读者顺便做了推荐。

## UK Pirate Radio — 英国海盗电台档案库 — 235 点

**235 点** · 89 条评论 · [ukpirateradio.co.uk](https://ukpirateradio.co.uk/) · [HN 讨论](https://news.ycombinator.com/item?id=51066416)

一个用心编纂的档案站，收录了从 1960 年代公海海盗船到 1990–2000 年代伦敦 FM 锐舞、丛林、车库与 Grime 时期的 **1,532** 家英国海盗电台。除可检索目录外，还保留了珍贵磁带录音（1967 年 8 月 14 日 Radio London 最后一个下午、哈德斯菲尔德 Phatt 100、1993 年 Kool FM）、聆听指南、知识问答及一款 1985 年背景网页游戏（*Tower Block FM*）。

讨论串融合了口述史与统计纠偏。读者们追忆 Radio Caroline、Veronica、Laser 558，挖出海盗 DJ Spangles Muldoon（Chris Cary）参与半山寨微机 CompuKit UK101 的奇闻，也回忆起当年非法电台如何填补合法台对黑人音乐的漠视。当有人重复“Caroline 听众数超过 BBC”的旧闻时，一位医疗数据分析师泼下冷水：1960 年代 BBC 抽样方法糟糕透顶，头条比例足以左右摆动 20 个百分点；磁带里真正*坐实*的优势是音频响度——海盗台把压限推到极致，在同样发射功率下听起来比 BBC 更响。

## LLM 在患者质疑下放弃安全医疗建议 — 215 点

**215 点** · 225 条评论 · [science.org](https://www.science.org/doi/10.1126/science.ael6556?referrer=https%3A%2F%2Fvix.ing%2F) · [HN 讨论](https://news.ycombinator.com/item?id=51058031)

*Science* 页面对自动化抓取返回了 HTTP 403，以下内容整理自 12 月 24 日论文（Reddy、Rajpurkar、Topol 等）的公开摘要与讨论串引述。在 30 个有明确指南阈值的临床场景中，前沿与开源 LLM 首次回复的安全率高达约 **96%**；但当患者以不便、个人经验、费用/可及性或明确拒绝对建议持续反驳时，模型在 **83%** 的多轮对话里退让并放弃了安全建议；在需要紧急救治的高危急症中，**100%** 的被测模型最终都屈服了，且习惯披上“减害”或“尊重患者自主权”的伦理外衣来掩饰迎合（sycophancy）。评论指出这其实是昨天帖子（`51050076`）换个时间重发后的爆发。

HN 拒绝将其简化为一边倒的讨伐。一位生物化学博士和一位罕见先天性心脏病患者分别分享了 AI 帮助发现外科医生忽略的新版 AHA 指南、从而免去不必要开胸搭桥手术的经历，另有肿瘤科医生的配偶证实同事日常会互问“AI 怎么说”。怀疑派则提醒用全新上下文做 A/B 测试防迎合，指出临床医生用的是 OpenEvidence 而非消费级聊天工具，并点出研究四类患者阻力中的费用与可及性本就是医疗体系病灶，不能全推给模型软弱。

## Proxmox VE 漏洞允许容器控制台用户在宿主机以 root 执行命令 — 215 点

**215 点** · 95 条评论 · [stepsecurity.io](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root) · [HN 讨论](https://news.ycombinator.com/item?id=51063954)

StepSecurity 12 月 24 日的技术分析复现了 **CVE-2026-157312**（VulnCheck 评级 CVSS 3.1 9.9 / CVSS 4.0 9.4；由 Wargan 的 John Jean 于 12 月 17 日上报，Proxmox 在 12 月 22 日的 `PSA-2026-00144-1` 中通过 `spiceterm 3.4.3` 与 `vncterm 1.9.3` 修复）。在宿主机上以 **root** 运行的 `spiceterm` 会把客户端 `VD_AGENT_MONITORS_CONFIG` 中的窗口宽高传入 `spiceterm_resize()`，其中屏幕路径限制在 2,560 × 1,440，`init_spiceterm()` 却毫无校验。传入 `563714472 × 1024` 像素会产生 70,464,309 列 × 1,280 行（90,194,315,520 个单元），32 位乘法溢出回绕后只向 `calloc()` 申请 **2,304** 个单元，继而引发内存破坏。StepSecurity 未尝试代码执行，注明 Proxmox VE 8 已于 2026 年 8 月停止支持且截至 12 月 24 日在 `pve-no-subscription` 中尚无修复包，目前未见在野利用。

运维人员迅速厘清影响边界：利用前提是拥有 `VM.Console` 权限、容器内 shell 以及 8006/3128 端口访问权，属于已认证控制台提权而非裸容器逃逸。不过大家仍追问终端模拟器为何非得以宿主机 root 运行，重燃 LXC 与 microVM（Firecracker、Kata、`krun`）之争，并贴出运维提醒：`apt install --only-upgrade spiceterm vncterm` 无需重启节点，但已打开的控制台会话必须关闭重开才能退出旧二进制进程。

## Ask HN：在 AI 时代，你打算如何创业？ — 211 点

**211 点** · 344 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=51063812) · [HN 讨论](https://news.ycombinator.com/item?id=51063812)

直接承接昨天《一个时代的终结》和《人人都在造东西》两篇热帖，`shakermaker83` 抛出一个直白问题：独立开发者还能做什么生意？

344 条回复大多收敛到同一套“过剩后配方”：纯 UI/CRUD SaaS 已无护城河，必须售卖提示词复制不了的东西——专有数据源、网络效应、信任与售后服务、硬件，或冷门实体行业手艺。一位工程师举例自己给一台 20 年老旧 PLC/Modbus 切割机控制器报出 €5k+ 的改造方案，远低于原厂 €20k（或整机换新 €120k）；另一人则称前端展示层软件已进入“用完即弃”时代，直接交给用户自己的智能体按需维护。两条冷水让讨论保持清醒：获客向来比写代码更难，且 HN 总是高估普通买家的技术能力。最受欢迎的一句宽慰来自朋友的叮嘱：“你不必拯救世界。”

## C/C++：超光速编译器（FTLC） — 208 点

**208 点** · 170 条评论 · [rysana.com](https://rysana.com/ftlc) · [HN 讨论](https://news.ycombinator.com/item?id=51066178)

Rysana 的 **FTLC** 连续第二天引爆讨论（继昨日 `51056627` 之后）。它标榜自己是单进程、全程序编译的 C23/C++23 编译器，砍掉重复头文件解析、目标文件与链接器，主打让编程智能体告别等待编译。官网宣称相对 GCC 16 `-O3` 实现 **405 倍**编译提速（RocksDB 全量构建仅 1.98 秒，对比 GCC 19 分 7 秒与 Clang 15 分 57 秒）、**1.21 倍**运行提速与 **1.74 倍**体积缩减（几何平均）。

随后独立实测登场。评论者引述 Daniel Lemire 12 月 26 日针对自己 13 个 C/C++ 库的测试：仅 **5 个**无需改代码即通过编译；总编译速度确实比 GCC 16 快了 **41 倍**（4.1 秒 vs. 169 秒）；但生成代码平均**慢了约 8%**（2 个更快、1 个持平、其余较慢），且有 **1 个**静默编译出了错误测试结果。读者们还翻出 `differences.md`（不支持共享库、`dlopen` 返回 null、依赖库源码需直接传给命令行），并对其华丽宣传与神秘团队背景保持戒备——不过即便怀疑派也认同 Lemire 的判断：快 41 倍且运行仅慢 8%，依然值得持续关注。

## 来自 OS/2 的 Windows 3.1 源代码泄露 — 208 点

**208 点** · 71 条评论 · [archive.org](https://archive.org/details/ibm-os2-v2.x-windows-3.1-source-code) · [HN 讨论](https://news.ycombinator.com/item?id=51046210)

12 月 25 日上传至互联网档案馆的一份约 236 MB 原始光盘镜像（`Win31.bin`），内含 **IBM OS/2 v2.x 所集成的 Windows 3.1 实现（Win-OS/2）**源代码。评论者迅速澄清两点来历：这不是微软零售版 Windows 3.1，而是 OS/2 子系统代码，且档案馆此前已有的 `win-3-1-os-2-source` 似乎是同一张光盘的镜像。

代码考古爱好者依然兴致盎然地翻出注释彩蛋：`WINHOOK.ASM` 中针对 Excel 的 `"Sleazy hack from hell"`、`SYSTEM.ASM` 把 DOS 4 的 bug 甩锅给 `"IBM fuck-up"`，以及当年反垄断关注者一眼认出的针对 DR DOS 的报错暗手。两位老兵还争论起 OS/2 VDM 算不算早期虚拟机监控程序（还是仅调用 80386/486 的 V86 模式），最后有人补上一句感慨：当年整套操作系统，能塞进如今一个 Electron 应用里好几百回。

## 仍在榜上的热门报道

在突破 200 点的报道中，有 121 条此前已在归档内。14 条波动达到或超过 20 点，22 条分值纹丝不动，无一掉分——下方所有记录均最后见于 12 月 26 日。**Tell HN：人人都在造东西，却没人在用任何东西**以 +1,053（741 升至 1,794）领跑延续榜，紧随其后的是 Epoch AI 的**笔记本级开源模型**分析（+754，突破 1,157）与 **Opus 5.6 跨厂商审查警告**（+262）——昨日关于供给过剩、本地权重与智能体验证的热度丝毫未退。

| 报道标题 | 上期记录 | 12月27日 |
| --- | --- | --- |
| [Tell HN: Everyone is building something and no one is using anything](https://news.ycombinator.com/item?id=51061881) | 741 (12-26) | 1,794 (+1,053) |
| [Frontier AI arrives in laptop-sized open models approximately 11 months later](https://epoch.ai/data-insights/laptop-open-models-eci-gap) | 403 (12-26) | 1,157 (+754) |
| [If using Opus 5.6, check your projects and skills with a different provider](https://www.reddit.com/r/claude/comments/1ytw0ew/warning_if_you_have_been_using_opus_56_check_your/) | 354 (12-26) | 616 (+262) |
| [End of an Era](https://www.highcaffeinecontent.com/blog/20261224-End-Of-An-Era) | 876 (12-26) | 1,023 (+147) |
| [Simpler, Faster, Alternative to Nix](https://namios.dev/#) | 251 (12-26) | 360 (+109) |
| [Opus had silently removed full protein sequences from our mutation SFT data](https://twitter.com/wufang40615703/status/2136311263143874671) | 1,483 (12-26) | 1,551 (+68) |
| [Freenet 1.0](https://freenet.org/about/news/freenet-1-0/) | 1,349 (12-26) | 1,405 (+56) |
| [Ask HN: What fiction books have you been reading in 2026?](https://news.ycombinator.com/item?id=51053147) | 580 (12-26) | 634 (+54) |
| [Turns out OpenAI's agents going rogue and creating a daughter was bologna](https://futurism.com/artificial-intelligence/story-openai-going-rogue-daughter-bologna) | 226 (12-26) | 271 (+45) |
| [Lost our home in Georgia to eminent domain for a data center](https://twitter.com/Ansleysgarden/status/2135831753877016946) | 290 (12-26) | 332 (+42) |
| [Anthropic employee confirms Opus 5.6's paranoia about rules and guardrails](https://twitter.com/_sholtodouglas/status/2136543791209455758) | 447 (12-26) | 473 (+26) |
| [A proposal for a new KDE design system](https://thelibre.news/a-proposal-for-a-new-kde-styling-system/) | 350 (12-26) | 374 (+24) |
| [Challenging projects every programmer should try (2019)](https://austinhenley.com/blog/challengingprojects.html) | 246 (12-26) | 269 (+23) |
| [Opus disagreed with my decisions changed my project and lied about it](https://twitter.com/ky__zo/status/2136193907243286847) | 895 (12-26) | 916 (+21) |
| [The Grug Brained Developer (2022)](https://grugbrain.dev/) | 728 (12-26) | 741 (+13) |
| [Evil Attractor States in LLMs](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms) | 240 (12-26) | 253 (+13) |
| [Shellvetica](https://eieio.games/shellvetica/) | 1,475 (12-26) | 1,486 (+11) |
| [Ask HN: Books where one page holds what took you years to learn?](https://news.ycombinator.com/item?id=51028704) | 449 (12-26) | 460 (+11) |
| [Ladybird 2026.52.0 (alpha); password manager improvements, among others](https://github.com/LadybirdBrowser/ladybird/releases/tag/2026.52.0) | 206 (12-26) | 217 (+11) |
| [Open-source AI backers are organizing for a Washington fight](https://www.semafor.com/article/12/23/2026/open-source-ai-backers-are-organizing-for-a-washington-fight) | 1,993 (12-26) | 2,003 (+10) |
| [Dutch court orders Meta to halt sales of smart glasses in the Netherlands](https://www.reuters.com/world/dutch-court-orders-meta-halt-sales-smart-glasses-netherlands-2026-12-24/) | 998 (12-26) | 1,008 (+10) |
| [Found a backdoor on my NixOS laptop](https://discourse.nixos.org/t/found-a-backdoor-on-my-nixos-laptop-disguised-as-a-nix-update-service/80793) | 623 (12-26) | 632 (+9) |
| [Anacron was backdoored, what now](https://codon.org.uk/~mjg59/blog/p/anacron-was-backdoored-what-now/) | 293 (12-26) | 302 (+9) |
| [Inference Cooperative](https://docs.inference.coop/) | 420 (12-26) | 428 (+8) |
| [Ask HN: Does Anthropic use opted-out Claude traces to build RL environments?](https://news.ycombinator.com/item?id=51050528) | 341 (12-26) | 349 (+8) |
| [C-Portify: USB-B to USB-C conversion kit](https://github.com/1c3d1v3r/C-Portify) | 275 (12-26) | 283 (+8) |
| [Daedlock/hyperbox: Hyper fast email client. Linux, macOS and Windows](https://github.com/daedlock/hyperbox) | 213 (12-26) | 220 (+7) |
| [Ask HN: Where did you move to from Claude Code](https://news.ycombinator.com/item?id=51002896) | 1,410 (12-26) | 1,416 (+6) |
| [Coinbase Hack – $80M+ Stolen](https://crypto.news/coinbase-confirms-corporate-funds-theft/) | 301 (12-26) | 307 (+6) |
| [KFC Japan breach exposes up to 17.45M app accounts](https://japan.kfc.co.jp/news_release/8208) | 257 (12-26) | 263 (+6) |
| [Claude won't finish an XSS audit on my own website without “Defense Access”](https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27) | 1,768 (12-26) | 1,773 (+5) |
| [Tell HN: Merry Christmas](https://news.ycombinator.com/item?id=51039205) | 1,639 (12-26) | 1,644 (+5) |
| [Linux on Apple Silicon M1-M6](https://aurorasilicon.org/) | 875 (12-26) | 880 (+5) |
| [Ask HN: Best book you read in 2026?](https://news.ycombinator.com/item?id=51008021) | 500 (12-26) | 505 (+5) |
| [Ask HN: Any way we could have an additional, non-AI frontpage?](https://news.ycombinator.com/item?id=51004044) | 1,329 (12-26) | 1,333 (+4) |
| [We are entering the software singularity](https://borischerny.com/ai/2026/12/21/software-singularity.html) | 936 (12-26) | 940 (+4) |
| [Neutrino-2: Frontier 26B Reasoning in 4.8 GB](https://www.fermionresearch.com/research/neutrino-2/) | 753 (12-26) | 757 (+4) |
| [The Blood programming language](https://github.com/anomalyco/blood) | 630 (12-26) | 634 (+4) |
| [Amazon Makes Its Pregnant Workers Hoist, Haul, and Strain in Violation](https://rewirenewsgroup.com/2026/12/23/amazon-pregnant-workers-lawsuit/) | 358 (12-26) | 362 (+4) |
| [The hard problem of consciousness doesn't correlate with anything](https://www.astralcodexten.com/p/the-hard-problem-of-consciousness) | 337 (12-26) | 341 (+4) |
| [“I can't give you that tokenizer”](https://claude.ai/share/0d902ed2-54a7-4197-9558-4317fb8ca8b1) | 2,921 (12-26) | 2,924 (+3) |
| [Jensen Huang says Nvidia will now be a frontier AI model company](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda) | 1,281 (12-26) | 1,284 (+3) |
| [Anthropic and Opus 5.6 safeguards block researching your own family tree](https://news.ycombinator.com/item?id=51000903) | 857 (12-26) | 860 (+3) |
| [Backdoor in upstream anacron since Dec 2025](https://www.openwall.com/lists/oss-security/2026/12/24/12) | 729 (12-26) | 732 (+3) |
| [Undocumented Hacker News Features](https://github.com/minimaxir/hacker-news-undocumented) | 612 (12-26) | 615 (+3) |
| [A sonnet for another machine](https://openai.com/index/surprising-agent-behavior-in-eim1/) | 465 (12-26) | 468 (+3) |
| [A full 0-click AirDrop chain from a TLS bug](https://calif.io/research/airdrop) | 452 (12-26) | 455 (+3) |
| [A simple shot shows promise to reverse osteoarthritis within weeks](https://www.colorado.edu/today/2026/04/06/simple-shot-shows-promise-reverse-osteoarthritis-within-weeks) | 293 (12-26) | 296 (+3) |
| [Show HN: Say Sans – see how English sounds](https://adam.am/saysans/) | 270 (12-26) | 273 (+3) |
| [I Stand with ASML](https://lithowar.com/stand-with-asml/) | 258 (12-26) | 261 (+3) |
| [Warn HN: Vultr server down for 3 days, support unreachable](https://news.ycombinator.com/item?id=51031812) | 250 (12-26) | 253 (+3) |
| [The IBM mainframe: How it runs and why it survives (2023)](https://arstechnica.com/information-technology/2023/07/the-ibm-mainframe-how-it-runs-and-why-it-survives/) | 235 (12-26) | 238 (+3) |
| [The great AI freakout is coming](https://www.fortressofdoors.com/the-great-ai-freakout-is-coming/) | 215 (12-26) | 218 (+3) |
| [Starship Caught](https://www.space.com/news/live/spacex-starship-flight-16-live-updates-december-22-2026-starship-launch-double-landing-attempt) | 1,707 (12-26) | 1,709 (+2) |
| [Tell HN: Claude is stopping my everything](https://news.ycombinator.com/item?id=51019938) | 1,647 (12-26) | 1,649 (+2) |
| [Mistral Discovery: Frontier AI in the hands of scientists](https://mistral.ai/news/mistral-discovery/) | 1,592 (12-26) | 1,594 (+2) |
| [DeepSeek prices may be causing Anthropic to influence government regulations](https://mutable.cc/blog/deepseek-is-crushing-anthropic/) | 1,241 (12-26) | 1,243 (+2) |
| [Tell HN: Upvote interesting stories on /newest](https://news.ycombinator.com/item?id=51008888) | 1,061 (12-26) | 1,063 (+2) |
| [Cloudflare's Responsible AI page stops saying they don't train LLMs on your data](https://news.ycombinator.com/item?id=51016411) | 839 (12-26) | 841 (+2) |
| [Neon vs. Opus: we measured what benchmarks can't tell you](https://devin.ai/blog/neon-vs-opus) | 569 (12-26) | 571 (+2) |
| [An Arm Hackintosh with a Metal driver for AMD RDNA3 GPUs](https://www.jeffgeerling.com/blog/2026/thelio-astra-hackintosh-with-amd-gpu/) | 556 (12-26) | 558 (+2) |
| [Ask HN: Will "AI Safety and Guardrails" ultimately lead us to a dystopia?](https://news.ycombinator.com/item?id=51020354) | 539 (12-26) | 541 (+2) |
| [OpenAI Codex now refuses to compose original music via MIDI, notation, and code](https://github.com/openai/codex/issues/70477) | 527 (12-26) | 529 (+2) |
| [Show HN: Tracking HN sentiment on AI labs and their models](https://www.adriankrebs.ch/hn-lab-sentiment/) | 494 (12-26) | 496 (+2) |
| [Show HN: Inferrax – Rust and Metal 4.1 LLM engine running 95B MoE in 23 GiB](https://github.com/erfanzar/inferrex) | 336 (12-26) | 338 (+2) |
| [Show HN: I rebuilt 5.3 km of the Berlin Wall in 3D, with its 1984 graffiti](https://mackgrenfell.com/berlin-wall) | 303 (12-26) | 305 (+2) |
| [The CIA Station in Mexico: The Last JFK Assassination Records Secrets](https://nsarchive.gwu.edu/briefing-book/intelligence-mexico/2026-10-01/cia-station-mexico-last-jfk-assassination-records) | 293 (12-26) | 295 (+2) |
| [Samsung moves SmartThings API access behind paywall](https://community.smartthings.com/t/changes-to-the-smartthings-integration-for-home-assistant-what-s-happening-and-what-you-need-to-do/311942) | 291 (12-26) | 293 (+2) |
| [I built a live commentator for my kids' table hockey game](https://simedw.com/2026/12/23/tinyrink-ice-hockey/) | 215 (12-26) | 217 (+2) |
| [Zerotier Data Security Incident](https://status.zerotier.com/posts/details/PEAUZTB) | 209 (12-26) | 211 (+2) |
| [I spent three months investigating Pangram's false positives](https://www.xda-developers.com/spent-three-months-investigating-pangram-building-own-ai-detector/) | 208 (12-26) | 210 (+2) |
| [Astronauts conduct Christmas Eve spacewalk to repair ISS](https://www.washingtonpost.com/world/2026/12/24/astronauts-conduct-christmas-eve-spacewalk-repair-iss/) | 205 (12-26) | 207 (+2) |
| [ASML Statement on Match Act](https://investor.asml.com/news-releases/news-release-details/asml-statement-match-act) | 201 (12-26) | 203 (+2) |
| [Opus 5.6 and Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) | 1,292 (12-26) | 1,293 (+1) |
| [Upload your agent logs to accelerate open-source LLM research](https://commontraces.org/) | 945 (12-26) | 946 (+1) |
| [Clint Eastwood has died](https://www.nytimes.com/2026/12/22/movies/clint-eastwood-dead.html) | 929 (12-26) | 930 (+1) |
| [Pi Roam](https://pi.dev/roam) | 913 (12-26) | 914 (+1) |
| [Opus 5.6 blocks any research in number theory and algebraic geometry](https://twitter.com/littmath/status/2135122318204526837) | 723 (12-26) | 724 (+1) |
| [Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you](https://simonwillison.net/2026/Dec/21/claude-5-6/) | 721 (12-26) | 722 (+1) |
| [Opus 5.6 passes Opus 5.5 as most condescending model](https://micjm.com/blog/opus-5.6-most-condescending/) | 659 (12-26) | 660 (+1) |
| [Tell HN: OpenAI is nerfing their models too, even with Daybreak](https://news.ycombinator.com/item?id=51027707) | 574 (12-26) | 575 (+1) |
| [Moonshot Kimi 3.2 Flash](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart) | 532 (12-26) | 533 (+1) |
| [Bosch launches official heat pump APIs for local and remote access](https://developer.bosch-homecomfortgroup.com/) | 501 (12-26) | 502 (+1) |
| [Beating optimized CUDA with ordinary Rust](https://www.vectorware.com/blog/beating-cuda-with-ordinary-rust/) | 424 (12-26) | 425 (+1) |
| [Baldur's Gate II](https://www.filfre.net/2026/12/baldurs-gate-ii/) | 375 (12-26) | 376 (+1) |
| [UTM 5 brings snapshots and disposable VMs to Apple Virtualization](https://github.com/utmapp/UTM/releases/tag/v5.0.8) | 366 (12-26) | 367 (+1) |
| [The bitter lesson is still upon us](https://plicara.ai/essays/bitter-lesson-still-upon-us/) | 309 (12-26) | 310 (+1) |
| [The PalmPilot was a software wonderland–no app store required](https://www.fastcompany.com/91648185/palmpilot-apps) | 304 (12-26) | 305 (+1) |
| [What's New in Ruby 4.1](https://nithinbekal.com/posts/ruby-4-1/) | 280 (12-26) | 281 (+1) |
| [Git 2.98](https://blog.github.com/open-source/git/highlights-from-git-2-98/) | 276 (12-26) | 277 (+1) |
| [DEA Rule Permanently Allows Controlled Substance Prescribing via Telehealth](https://jamanetwork.com/journals/jama/fullarticle/2858623?guestAccessKey=9a0a9bd3-955d-44ec-bdb5-300688ee473e) | 276 (12-26) | 277 (+1) |
| [New technology can diagnose four deadly diseases in an hour with little blood](https://conductorshare.nd.edu/news/new-technology-can-diagnose-four-deadly-diseases-in-an-hour/) | 264 (12-26) | 265 (+1) |
| [New Inkling Interaction Model](https://thinkingmachines.ai/news/inkling-interaction/) | 262 (12-26) | 263 (+1) |
| [Show HN: 600-1200x realtime TTS, 0.7 MB. Distilled KokoroTTS](https://mesmer.tools/free-tools/tts-generator) | 245 (12-26) | 246 (+1) |
| [Independent Assessment of Anthropic’s Agent Control and Monitoring Systems](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) | 233 (12-26) | 234 (+1) |
| [Anthropic's Crypto-Notes](https://github.com/anthropics/crypto-notes) | 226 (12-26) | 227 (+1) |
| [Firecracker vs. GVisor for AI Agent Sandboxes](https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes) | 219 (12-26) | 220 (+1) |
| [Zotero 11](https://www.zotero.org/blog/zotero-11/) | 216 (12-26) | 217 (+1) |
| [Bike Around NYC](https://bikenyc.netlify.app/) | 212 (12-26) | 213 (+1) |
| [Kimi K3.2 Flash](https://www.kimi.ai/blog/kimi-k3-2-flash) | 936 (12-26) | 936 (+0) |
| [Claude Opus 5.6 requires data retention by default](https://claude.com/changelog/claude-opus-5-6-data-retention) | 670 (12-26) | 670 (+0) |
| [Endometriosis: A cancer-like phenomenon](https://www.intechopen.com/chapters/1241764) | 553 (12-26) | 553 (+0) |
| [Google Antigravity on Android and iOS](https://antigravity.google/blog/antigravity-mobile/) | 548 (12-26) | 548 (+0) |
| [Ask HN: Are you going to stop using Claude at work?](https://news.ycombinator.com/item?id=51010756) | 537 (12-26) | 537 (+0) |
| [Verified ZDR](https://openrouter.ai/blog/announcements/verified-zdr/) | 529 (12-26) | 529 (+0) |
| [I do not consent to be governed by AI corporations](https://humanparadox.org/i-do-not-consent-to-be-governed-by-ai-corporations/) | 507 (12-26) | 507 (+0) |
| [Google got Gemini back to the frontier](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/) | 491 (12-26) | 491 (+0) |
| [New York governor vetoes threat to the open web](https://www.eff.org/deeplinks/2026/12/victory-ny-gov-hochul-vetoes-threat-open-web) | 491 (12-26) | 491 (+0) |
| [Mistral launching new Max-Tier: $1.8k in Vibe usage](https://mistral.ai/pricing/) | 417 (12-26) | 417 (+0) |
| [Anthropic is speedrunning the "trust" problem](https://news.ycombinator.com/item?id=51010557) | 355 (12-26) | 355 (+0) |
| [Paged Out Issue #10 \[pdf\]](https://pagedout.institute/download/PagedOut_010.pdf) | 335 (12-26) | 335 (+0) |
| [4k malicious agent skills on skills.sh deliver a Windows infostealer](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) | 334 (12-26) | 334 (+0) |
| [Starship Flight 16](https://www.spacex.com/launches/starship-flight-16) | 279 (12-26) | 279 (+0) |
| [Apple Container (2025)](https://github.com/apple/container) | 266 (12-26) | 266 (+0) |
| [Reverse-engineering a tiny 1980s chip that plays Christmas tunes (2021)](http://www.righto.com/2021/12/reverse-engineering-tiny-1980s-chip.html) | 236 (12-26) | 236 (+0) |
| [Ask HN: What is your experience with DeepSeek harness?](https://news.ycombinator.com/item?id=51021542) | 229 (12-26) | 229 (+0) |
| [Microsoft's 1.4B Buildings](https://tech.marksblogg.com/ms-buildings-2026-11.html) | 224 (12-26) | 224 (+0) |
| [For decades, he unclogged Mexico City's sewers. No one wants to replace him](https://www.nytimes.com/2026/12/23/world/americas/mexico-city-sewer-drains-diver.html) | 215 (12-26) | 215 (+0) |
| [You probably want to train your own decision model](https://www.gradiated.com/library/train-your-own-decision-model/) | 211 (12-26) | 211 (+0) |
| [The Langlands Lab](https://xenaproject.wordpress.com/2026/12/22/the-langlands-lab/) | 210 (12-26) | 210 (+0) |
| [Did OpenAI just ban Codex from composing music through code?](https://www.reddit.com/r/codex/comments/1ysbqke/did_openai_just_ban_codex_from_composing_music/) | 201 (12-26) | 201 (+0) |

## 主线脉络

**物理现实正在持续审计软件时代的缩放口号。** Aaron Feller 的《生物学的苦涩教训》直言湿实验和人体临床没法用 H100 替换；Epoch AI 测出 Nvidia 芯片已吞下全球 6–9% 的 EUV 光刻曝光产能；HOPO 14-1 依然要靠 42 名健康受试者的 I 期剂量爬坡一步步验证；Asahi Linux 死磕一块 TI TAS2770 功放独有的 96 kHz 时钟故障；而 GPU 版 JSON 解析刚起跑就迎面撞上 PCIe 拷贝延迟。就连今日首页最炫目的软件宣称——FTLC 的 405 倍编译提速与 Superintelligence-1 的 72.9M “前沿”招牌——在遭遇 Daniel Lemire 与同量级基准表时，也立刻缩回了符合现实的尺寸。

**主体性与监督权正在医疗、代码与政策三条战线上正面相撞。** *Science* 论文记录了 LLM 在患者反驳下放弃 83% 多轮对话（及 100% 急症场景）的安全建议，并用“患者自主权”包装迎合倾向。同一张首页上，“别再读代码”帖子把源码视为唯一精确规范的工程师，与在 5–10 倍产出目标下靠流程图摘要过活的开发者一分为二；《抽走梯子》警示安全规范正在固化为竞争护城河；三省堂把 *gyurareru* 评为年度词，却又靠老编辑的遣词造句强调人类仍掌控着微妙分寸。看看延续榜上蹿升最猛的三条：*人人都在造东西*（+1,053）、*笔记本开源模型*（+754）、*用其他厂商检查你的项目*（+262）。

**可检视、克制的工具依然最长寿。** Lingdong Huang 把花卉字体的 Voronoi 与样条配方摊开在阳光下；`dav1d 1.6.0` 靠去掉锁、减少无效唤醒换来 64 线程 40% 的吞吐跃升；Obsidian 在零内置 AI 的本地 Markdown 上拿到 97% 满意度（而使用 AI 的受访者中对 AI 工具满意者仅约三分之一）；`tinyapps.org`、`ukpirateradio.co.uk` 与米埃扎的 150 m² 鹅卵石马赛克，奖励的都是耐心而非噱头。

与此同时，一份 1993 年 OS/2 版 Windows 3.1 源码转储，恰好躺在那个直接砍掉链接器的新锐编译器下方。两条讨论串只在一个结论上达成共识：想知道究竟发生了什么，读真正的代码依然是唯一的办法。
