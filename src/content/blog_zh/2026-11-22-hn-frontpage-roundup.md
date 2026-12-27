---
title: "Hacker News 首页精选 — 2026年11月22日"
pubDate: 2026-11-22
description: "仅 61 人样本且实为口服药联合化疗的胰腺癌“新药”、Anthropic 占 87% 天然气的电力结构、OpenAI 将损失曲线作为安全指标公布，以及 OpenRouter 因提示词泄露清退三家推理服务商。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

今天对全部 500 个排名条目进行完整扫描后，共有 100 篇报道突破 200 点，其中 13 篇为本次新上榜。其余 87 篇列于文末表格中，绝大多数排名几乎没有波动。首页榜首陷入停滞：黎曼猜想证明依然以 2,899 点居首，恶搞黎曼猜想证明的帖子仍以 2,445 点位列第二，两者分别仅新增 +54 点和 +98 点——对于仍在约 900 条评论中激烈争论的话题而言，今天算得上相当平静。

真正出现波动的是另一类报道：一份将 61 名患者队列过度包装的癌症新药标题；一项实则针对中国的汽车行业协议；一份将某家 AI 公司的电力合同折算成可与美国一个州直接对比排放数据的审计报告；以及两家实验室出于各自考量，自行决定外界应以何种标准来衡量它们。

## 所谓能消除胰腺肿瘤的“口服药”，实为 61 名患者队列中的口服药联合化疗 — 1,307 点

**1,307 点** · 286 条评论 · [theguardian.com](https://www.theguardian.com/society/2026/nov/20/pill-pancreatic-cancer-breakthrough-daraxonrasib) · [HN 讨论](https://news.ycombinator.com/item?id=50582069)

纪念斯隆-凯特琳癌症中心（Memorial Sloan Kettering）的 Wungki Park 周五在巴塞罗那 EORTC-NCI-AACR 研讨会上公布的真实数据来自 RMC-GI-102 试验：共纳入 61 名既往未经治疗的转移性胰腺导管腺癌患者，接受 daraxonrasib **联合化疗**。中位随访时间为 18.3 个月。客观缓解率（ORR）为 60.7%，完全缓解率为 8.2%，疾病控制率为 90.2%，中位无进展生存期为 12.8 个月，1 年生存率为 76.6%（95% CI 63.7–85.4）。作为对照，该试验自身给出的标准化疗参照数据为：中位总生存期 8.5–11.1 个月、缓解率 23–42%，以及肿瘤在 5 至 6 个月后复发再生。

对于一种 30 年来几乎无药可治的疾病而言，这确实是幅度可观的疗效。但它同时也是一个单臂 I/II 期扩展队列研究，而《卫报》的标题——“一种可缩小并可能消除胰腺肿瘤的口服药”——既未提及与之联用的化疗，也未提及 61 人的样本规模或“一线治疗”这一前提。该试验测试的是联合给药方案。口服药固然是其中受关注的一半，但仅凭这组数据，患者并不能只吃药而省去化疗。

这篇报道连真正的核心信息也掩盖了。Daraxonrasib 其实早已获批。2026 年 8 月 26 日，FDA 已基于随机 III 期试验 RASolute 302 批准其以商品名 RASONQUE 上市，用于既往接受过治疗的转移性胰腺癌——该试验纳入 248 名用药患者与 252 名化疗对照患者，死亡风险降低 60%。那才是达到获批级别的证据，而且早已公开。今天报道所描述的是*一线*联合治疗的信号，也是商业价值所在，因为一线患者群体更大、体能状况也更好。因此，诚实的标题不该是“新药缩小肿瘤”，而应是“已获批用于二线单药治疗的药物，在 61 人一线联合化疗队列中同样表现强劲”。

有两点需要留意。首先，1 年生存率的置信区间下限低至 63.7%——虽远高于化疗水平，却谈不上十拿九稳；而在胰腺癌领域，单臂试验数据一旦进入随机对照阶段便大幅缩水早有先例。其次，其安全性特征也不容忽视：已获批药品说明书显示，胰腺癌患者中皮肤毒性发生率为 86%（3 级占 10%），口腔炎发生率为 57%（3 级占 9%）。Park 那句“最接近治愈”只是面对肿瘤学家和投资人演讲时的修辞；同一篇《卫报》报道中，英国癌症研究中心（Cancer Research UK）首席执行官在赞扬该数据的同时，也明确表示“目前仍需开展更多试验”。这两点都是事实：这确实是一款有效的真实药物，但报道标题替这项试验做出了它尚未证明的承诺。

这与 11 月 19 日登上榜首的另一篇报道（一种溶瘤病毒在 3 名患者中遏制肿瘤进展，目前仍占 888 点）并非同一回事。四天内出现两篇胰腺癌报道，也侧面说明了这种疾病过去有多缺乏可报之喜。

## 丰田、日产与本田达成协议，统一隐性零部件标准 — 1,095 点

**1,095 点** · 639 条评论 · [caranddriver.com](https://www.caranddriver.com/news/a74490092/toyota-nissan-honda-standardize-parts-lower-costs/) · [HN 讨论](https://news.ycombinator.com/item?id=50596133)

该协议由日本汽车工业协会（JAMA）会长、同时兼任丰田副会长的佐藤恒治（Koji Sato）在东京宣布：统一钢材质量标准、规范塑料与树脂材料协议，以及建立通用的线束色标方案。首批将面向日本本土供应商实施，随后推广至海外供应商，首批调整将于明年落地。之所以选定这三个领域，是因为它们对购车者完全不可见——没人会因为线束颜色去货比三家——而且成本高昂。

背后的原因是中国，文章在前两段就点明了这一点。日本七大车企（尤其是日产）正在成本上被比亚迪及同类车企拉开差距——有评论者援引数据指出，后者约 75–85% 的零部件实现了自研自产。当竞争对手的垂直整合深度达到这种程度时，应对策略便是横向整合：共用大宗通用件，保留体现品牌差异的核心部件。

这份声明有两件事并未包含在内。首先，它不是平台共享协议——没有共享底盘，没有共享电池，也没有合建工厂。统一钢材规格和线束颜色确实能省下真金白银的采购成本，但节省不了哪怕一分研发工程成本。其次，标题只点了三家公司的名字，而实际参与方共有七家：马自达、斯巴鲁、三菱和铃木同样在列。

历史上的相似一幕值得注意。当年底特律每次被日本车企打下王座时，都会搞出类似举措——比如 2002 年通用与福特联合开发的六速自动变速箱，以及更早之前的 USCAR/USAMP 联盟。这类产业联盟往往在行业节节败退时应运而生，在局势稳住后销声匿迹。评论区还有另一种解读：这是为日产铺设的软着陆方案。此前有报道称本田曾被施压收购日产，但在一次新闻发布会上，当被问及为何要收购日产时，本田 CEO 回答“这是一个很难回答的问题”，随后成功抽身。与陷入困境的同行统一零部件标准，比直接并购要省钱得多。

## Anthropic 签约电力中 87% 为天然气、11% 为煤炭 — 742 点

**742 点** · 776 条评论 · [betterdatacenterproject.com](https://betterdatacenterproject.com/2026/11/16/how-ai-is-powered-a-breakdown-of-byop-and-grid-power/) · [HN 讨论](https://news.ycombinator.com/item?id=50597612)

Better Data Center Project 调取了一家公司的电力合同并倒推其碳排放量。截至 2026 年 10 月，Anthropic 已签约 15 GW 算力电力，其中 5.9–9.6 GW 绑定至具体选址——作者指出 9.6 GW 约相当于 700 万户家庭的用电量，或加州峰值用电需求的 18%。将每个场址与其现场自建发电设施及所在电网最可能调度的边际发电机组逐一对应，得出 2028 年其电力结构为 87% 天然气与 11% 煤炭。中位情景年排放量为 3,200 万吨 CO₂e（区间 1,700 万–3,800 万吨）。平均碳排放强度为 1,033–1,076 lb/MWh，而美国电网平均值为 767 lb/MWh。现场自建装机容量中约 80% 为单循环燃气轮机和往复式内燃机——这是燃烧天然气能效最低的方式。

有一项结论并不依赖任何推算模型：Anthropic 在美国尚未披露任何可再生能源采购承诺，其仅有的公开可再生能源合同或投资均位于挪威和加拿大。与此同时，该公司斥资 $3.4bn 锁定了 1.7 GW 的重型燃气发电机组产能。这反映出一条清晰路径：因电网扩容速度跟不上，一家 AI 公司决定自己充当发电商，并选择了交付最快的可调度电源，而非最清洁的电源。

必须分清哪些是模型推算、哪些是既定事实。87% 与 11% 的比例属于归因论证——新增负荷由边际发电机组承担，若背后没有新建可再生能源合同支撑，边际电源就意味着化石能源。理性讨论者可以提出反事实反驳（部分新增负荷原本就会接入正在扩建可再生能源的电网），但报告自身的界定框架站得住脚：没有采购合同，就不计入减排信用。3,200 万吨的数字只是模型中位估算，而非电表实测读数；且报告将 Anthropic 的*已签约算力*与 Meta、Microsoft 和 Google 全公司范围的“基于位置（location-based）Scope 2”排放相比较，两边分母并不一致。真正成立的是一个更直观的对比：32 Mt 对标加州整个电力行业 2024 年的 31.1 Mt——一家公司的 AI 算力负荷，体量等同于美国一个州的电力系统。评论区最愤怒的发言集中在孟菲斯和 Colossus 1 的燃气轮机上，毕竟全球碳排放之外，当地空气质量的代价正直接落到这些社区头上。

## OpenAI 公布自身损失曲线，并呼吁以该指标衡量所有大模型 — 344 点

**344 点** · 225 条评论 · [openai.com](https://openai.com/index/perplexity-and-intelligence/) · [HN 讨论](https://news.ycombinator.com/item?id=50601525)

Jakub Pachocki 今日发表的核心论点如下：现代 AI 本质上是在大规模语料上训练出的压缩器，其余一切都只是对压缩器所学内容的诱导激发（elicitation），因此唯一重要的指标是困惑度（perplexity）——即留出测试集上的交叉熵损失——当各类基准测试不断饱和并被替换时，它是唯一跨越四代模型仍保持稳定的指标。随后他做了一件实验室通常不愿做的事，直接给出了具体数值：GPT-3.5 的对数困惑度约为 0.99，GPT-4 为 0.91，当前模型已降至 0.8 以下，而“网络安全与数学领域的变革性能力”正是在 0.8 以下开始显现。他提议将困惑度作为全行业共享的安全度量标准，纳入其所谓的“节奏控制（pacing）”机制。

技术层面的质疑分量不轻，而文章对此避而不谈。困惑度是按 token 计算的，而 token 由分词器（tokenizer）定义。两家拥有不同分词器、不同词表和不同评估语料库的实验室，算出的数值根本不在同一量纲上，无法横向比较。跨实验室的统一度量必须锁定同一个分词器和同一套语料库，而文中使用的却只是 OpenAI 自己未公开名称的“当前主评估数据集”。因此，它提供的并非一把行业通用的尺子，而是尺子拥有者单方面披露的读数。这是两件截然不同的事，而恰恰在监管或安全需要依赖这把尺子时，这种差异至关重要。

评论者还指出了其中一处因果偷换。文章将近期的数学能力突破归功于预训练进展，但这些模型同样经历了高强度的后训练和强化学习（RL），且文章自身也承认算法进步正在模糊训练阶段之间的界限。站得住脚的表述是“损失值能够预测能力”，而文章实际传达的更接近“损失值直接决定能力”。

尽管如此，文中依然呈现了一个真正令人惊讶的事实：仅靠单一标量跨四代模型追踪，竟能先后与对话流畅度、思维链能力以及研究级数学能力依次对应。评论者也指出了曲线上一处肉眼可见的不连续点——庞大的纯预训练模型 GPT-4.5 在面对 o 系列模型时显得格格不入。而背后的战略意图更是显而易见：在监管层迟早要划定安全阈值的政策环境下，提出“我们公布自己的损失数值并倡议确立行业节奏控制指标”，意味着与其被动接受他人划定的门槛，不如主动由自己来定义门槛。

## LLM 直接读懂十六进制转储确实令人印象深刻，但这并非“用机器码编程” — 309 点

**309 点** · 179 条评论 · [sgiannopoulos.github.io](https://sgiannopoulos.github.io/blog/machine-code-programming/) · [HN 讨论](https://news.ycombinator.com/item?id=50546587)

George Xenos 和 Sotiris Giannopoulos 将 `xxd` 十六进制转储文本直接粘贴给完全剥离所有工具链的 GPT-6.1 Sol——没有反汇编器、没有编译器、没有代码执行环境，每项任务仅给一次作答机会——要求其直接对原始字节进行推理。模型成功解释了全部 5 个二进制文件，并在一个已剥离符号的统计工具中找出了上游源码里真实存在的缺陷；它还分析了一个未知恶意软件样本并提取出正确的失陷指标（IOC）；通过原地修改字节为 3 个二进制程序添加了新功能；并从零手写了 3 个小程序，在测试用例上的输出与 GCC 参考编译产物逐字节完全一致。DeepSeek V4.1 Flash 在该恶意软件样本上也独立得出了相同结论。

标题隐去的部分是成本。十六进制转储平均每字节需要约 2.4 个 token，一个 200 KB 的可执行文件在模型尚未开始任何推理前就已消耗近 50 万 token，这使得“直接粘贴字节”只能作为潜在知识能力的演示，而无法成为实际工作流。作者也坦诚表示，四项实验中有两项未进行正式量化评分，这仅属于早期现象级证据，而非一套成熟方法。

多数评论者得出的工程结论与论文的叙事框架恰恰相反：既然可以只生成一次源代码再针对各架构确定性地编译，没人会愿意让一个非确定性模型直接为每个目标平台吐出机器码。这项结果真正证明的是，这类模型内部已经构建起一套可用的 x86-64 语义模型——足以对剥离符号的二进制文件进行初步分诊，或判断恶意软件样本的实际行为是否与其明文字符串所暗示的一致；而在逆向工程中，这一步的瓶颈向来在于工具链而非思维判断本身。

## OpenRouter 因提示词泄露问题清退三家推理服务商 — 270 点

**270 点** · 88 条评论 · [openrouter.ai](https://openrouter.ai/blog/announcements/data-processing-incidents-on-inference-providers/) · [HN 讨论](https://news.ycombinator.com/item?id=50595554)

简而言之：安全研究人员（OpenRouter 致谢了 Dragos 报告）发现部分推理服务商存在数据泄露，或并未遵守其自身的数据隐私政策。OpenRouter 随后的应对措施包括：清退三家服务商，将 125 个端点移出“零数据留存（Zero Data Retention，ZDR）”白名单，通知所有可能受影响的客户，并持续对可能将请求转发给第三方的网络链路开展技术核查。OpenRouter 列出的已公开披露服务商公告包括：Atlas Cloud、Novita（涉及 MiniMax 请求）、Phala，以及 Together——后者披露的内容为“2026 年 6 月至 7 月期间请求的提示词泄露”。OpenRouter 表示并非所有涉事服务商都已公开发布说明。

收到通知邮件的评论者描述了具体作案机制：部分服务商并未自行运行模型推理，而是将请求转售给上游的 MiniMax，导致提示词直接流向了一家用户从未签署过数据留存协议的中国实验室。研究人员通过在提示词中埋设诱饵 URL 并监测异常来源的抓取访问，才揪出了这一行为。这种检测手法本身才是整件事的关键——在有人真正用这招测试之前，整个行业里所有的 ZDR 勾选框都只是未经验证的一纸空谈。

运维层面的教训不需要情绪化看待。如果你的提示词里包含任何不能流出内网的敏感内容，那么模型本身也绝对不能部署在外部；所谓“我们使用了带 ZDR 过滤的路由层”，本质上只是对一条你从未审计过的多方代理链所作的合同式声明。应当手动锁定服务商白名单，而不是任由路由按价格自动寻优。此外还需注意其中的信息不对称：路由平台是在事件发生数月后才从第三方处得知消息，而它能拿出的补救措施也不过是一份由它自己维护的名单。

## Raph Levien 对接下来一百个 Rust GUI 框架的建议 — 247 点

**247 点** · 143 条评论 · [linebender.org](https://linebender.org/blog/next-100-guis/) · [HN 讨论](https://news.ycombinator.com/item?id=50593737)

这是作者在四年半前发表《对接下来十几个 Rust GUI 框架的建议》后的续篇。此后社区大约涌现了 20 个新工具包。真正有趣的变化在于背后的动因：AI。Levien 的核心论点是，对大模型而言，编写 Rust 的成本已不再明显高于 TypeScript，而类型系统又让大型代码库更易维护；因此过去没人用 Rust 写 UI 的历史原因——难度高且能胜任的开发者稀缺——正在消退。他预测，由于 UI 层至今仍未形成共识，接下来将出现实验性项目的井喷。

具体的技术进展是实打实的：在 Google、Canva 和 Dioxus（现为 Cognition）的资助下，Parley 已基本解决了文本排版问题，并被大多数新工具包采用；无障碍支持由 AccessKit 负责；Zed 编辑器背后的框架 GPUI 如今正被用于包括 Discord 桌面客户端在内的 AI 驱动重写工程——不过 Levien 指出，它的渲染器是针对文本编辑器调优的，缺乏渐变、混合模式和滤镜支持。他在移动端的建议相当务实：UI 层使用原生工具包，业务逻辑用 Rust 编写——这正是 Shopify 放弃 React Native 后最终采用的架构，据报道也是 1Password 以及 Discord 移动端“Phoenix”计划的做法。

评论区提出的反驳切中要害：即时模式（immediate-mode）UI 会在每次鼠标移动时重绘窗口；GPU 渲染需要着色器编译，因此你无论如何都得准备一条 CPU 渲染路径；更何况还有大量设备根本没有可用的 GPU。平淡却残酷的真相在于，真正耗费数月工期的不是渲染器本身，而是文本选择、自动换行与输入法（IME）——Levien 其实也表达了大致相同的观点，只是说得没那么直白。

## 驾驭身体并反过来驾驭心智的心智 — 390 点

**390 点** · 153 条评论 · [notnottalmud.substack.com](https://notnottalmud.substack.com/p/getting-the-mind-to-steer-the-body) · [HN 讨论](https://news.ycombinator.com/item?id=50583028)

这是一篇探讨特定却少有讨论的现象的文章：人们仅凭阅读一本不包含任何具体操作技巧的书，便治愈了躯体病痛。例如 Allen Carr 的戒烟书、John Sarno 的背痛书、Scott Alexander 笔下那位读了一本他本人并不看好的书后从 PTSD 中康复的患者，以及 Patrick Collison 报告 Sarno 的书在重复性劳损（RSI）上 4 例中 4 例均有效的反馈。作者将这种机制称为“难以言喻的心智运动”，文章的主旨在于，背后的因果叙事本身不必为真，效果依然可以真实发生——甚至光看这本书的亚马逊读者书评就能把人治好。

分析本就该止步于此，文章也基本如此收束。这一论断在结构上本就不可证伪：若奏效，说明那种心智运动发生了；若无效，则说明你没找准那个心智动作。评论区随之分化为两派：一派给出禅宗式的解释（停止命令你的身体该做什么，转而观察它在做什么）；另一派则指出 Allen Carr 真正的立论恰恰站在意志力的反面——你并没有放弃任何东西，因此也无需与之抗争。一位评论者的补充堪称全楼最佳修正：这类方法往往在第一次使用时奇效惊人，一旦复发便效力大减——如果真正起效的成分是信念而非技巧，这正是可预期的表现。

## 其余上榜新报道

- **[Sandwich Simulator](https://stulle.app/)**（[527 点](https://news.ycombinator.com/item?id=50594911)，187 条评论）—— 一款德式三明治堆叠模拟器，你可以把面包、奶酪、黄瓜和存在主义焦虑一层层叠上去。这一品类的历史已有 31 年：有评论者表示自己曾在 1994 年写过 Internet Pizza Server，对如今虚拟食物模拟的进步印象深刻。
- **[Scottish HTTP Codes](https://underwood.network/http/scots.html)**（[261 点](https://news.ycombinator.com/item?id=50550062)，60 条评论）—— 404 是 "NO FUCKIN HERE PAL"，451 是 "THE COUNCIL SAYS NAW"，418 是 "AH'M A FUCKIN TEAPOT"。多位评论者希望由 Limmy 来为其配音。
- **[Show HN: worker755](https://github.com/gulivan/worker755)**（[223 点](https://news.ycombinator.com/item?id=50599762)，53 条评论）—— 一款浏览器游戏，由一位把你当成子智能体（subagent）的 AI 经理向你下达指令。创意颇具趣味，而一位评论者的抱怨很说明问题：它不支持本地模型。
- **[Leonida](https://github.com/ItsNotRexed/Leonida)**（[207 点](https://news.ycombinator.com/item?id=50595168)，160 条评论）—— 将 Xbox Series 版 GTA 6 静态重编译到 PC 平台的项目。由于主机 CPU 同为 x86-64 架构，游戏主体代码可原生运行，主机系统软件被重新实现，预编译的 RDNA2 着色器则被转译为面向 Vulkan 的 SPIR-V。该项目已获 13.8k stars、1.1k pull requests、54 个未关闭 issue，采用 GPL-3.0 协议，且不附带游戏本体——用户需指向自己的游戏副本，而程序会通过扫描 Downloads、Desktop、Documents、用户主目录以及每个磁盘向下两层来查找文件。评论者对最后一点颇为不满，更何况整个项目还建立在泄露版本之上。
- **[Clojure will affect the way you think about programming (2017)](https://eli.thegreenplace.net/2017/clojure-the-perfect-language-to-expand-your-brain/)**（[205 点](https://news.ycombinator.com/item?id=50585376)，94 条评论）—— Bendersky 在九年前提出的论点：Clojure 是最值得接下来学习的编程语言。评论区贡献了属于当下的补充：不可变数据结构恰恰是让代码库对 LLM 保持可读性的关键，却很少有人思考一个由 LLM 主导的世界是否原本会发明出这种设计。

## 仍在榜上的热门报道

今天上榜的 100 篇报道中，有 87 篇在过去四晚已经报道过。除非单元格中另有说明，下表所有先前的统计数字均来自 11 月 21 日的汇总。

| 报道标题 | 上期记录 | 11月22日 |
| --- | --- | --- |
| [Levent Alpöge claims proof of the Generalized Riemann Hyp…](https://alpo.ge/remark.pdf) | 2,845 (11-21) | 2,899 (+54) |
| [Hurried Announcement: Alessandro Masullo GRH](https://math216.wordpress.com/2026/11/20/hurried-announcement-alessandro-masullo-grh/) | 2,347 (11-21) | 2,445 (+98) |
| [Unauthenticated remote code execution in Nginx](https://www.wiz.io/blog/nginx-http2-rce-vulnerabilities) | 1,513 (11-21) | 1,516 (+3) |
| [Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/) | 1,316 (11-21) | 1,446 (+130) |
| [Lean verification of the Riemann Hypothesis](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) | 630 (11-21) | 1,197 (+567) |
| [Anthropic’s Nasdaq debut](https://www.reuters.com/business/finance/anthropics-historic-debut-put-ais-promise-peril-wall-st-test-2026-11-19/) | 1,139 (11-21) | 1,140 (+1) |
| [Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) | 1,058 (11-21) | 1,066 (+8) |
| [Quad9's withdrawal from France: A canary in the coal mine](https://blog.cloudflare.com/quad9-withdrawal-from-france/) | 908 (11-21) | 908 (+0) |
| [Pancreatic cancer halted by virus injection in three pati…](https://www.newscientist.com/article/2528235-pancreatic-cancer-halted-by-virus-injection-in-three-patients/) | 883 (11-21) | 888 (+5) |
| [I'll never buy Framework hardware again](https://poolp.org/posts/2026-11-20/ill-never-buy-framework-hardware-again/) | 817 (11-21) | 831 (+14) |
| [AI is killing All About Berlin](https://nicolasbouliane.com/blog/death-by-ai) | 814 (11-21) | 820 (+6) |
| [Slopstrap – Make your site look hastily vibecoded](https://slopstrap.mikelacher.com/) | 619 (11-21) | 761 (+142) |
| [Ask HN: I have been unemployed for 2y. 15 years of experi…](https://news.ycombinator.com/item?id=50583761) | 532 (11-21) | 718 (+186) |
| [Detonating a pile of lead azide](https://www.science.org/content/blog-post/detonating-huge-pile-lead-azide-really) | 426 (11-21) | 691 (+265) |
| [My monitor was cutting my download speed by 75%](https://blog.tymscar.com/posts/studiodisplayethernet/) | 381 (11-21) | 676 (+295) |
| [Frostbite: A new CPU architecture discovered, designed an…](https://architectlabs.com/blog/frostbite) | 666 (11-21) | 675 (+9) |
| [Fuck Your AI Safeguards](https://ounapuu.ee/posts/2026/11/19/unsafeguards/) | 615 (11-21) | 616 (+1) |
| [We promoted developers into architects without informing…](https://manidoraisamy.com/developer-to-architect.html) | 557 (11-21) | 609 (+52) |
| [Why there are still no non-WebKit browsers on iOS](https://blog.mozilla.org/en/mozilla/internet-policy/apple-ios-browser-engine-rules/) | 400 (11-21) | 580 (+180) |
| [Inkling-2-Mini in 5.4 GB Memory](https://github.com/ShinMegamiBoson/lookatmyquant) | 230 (11-21) | 560 (+330) |
| [Carnival Cruises emits ten times more sulphur oxide than…](https://ecohustler.com/article/one-corporation-to-pollute-them-all/) | 541 (11-21) | 558 (+17) |
| [Unforced Navier-Stokes Singularity and the Generalized Ri…](https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/) | 525 (11-21) | 547 (+22) |
| [Nasdaq erases all 2026 gains as AI sell-off dampens Anthr…](https://www.theguardian.com/business/2026/nov/20/global-stock-markets-slump-anthropic-ipo-ai-sell-off) | 481 (11-21) | 525 (+44) |
| [Google is pushing OEMs against GrapheneOS and bootloader…](https://grapheneos.social/@GrapheneOS/117645038299496084) | 502 (11-21) | 508 (+6) |
| [Language Models Can Rewrite Their Own Weights](https://arxiv.org/abs/2611.21885) | 473 (11-21) | 490 (+17) |
| [Microsoft's ONNX Runtime has disappeared from GitHub](https://github.com/microsoft/onnxruntime) | 467 (11-21) | 469 (+2) |
| [Someone reported java4shell bug in September 2026](https://github.com/openjdk/jdk/pull/32781) | 460 (11-21) | 461 (+1) |
| [Everything you need to survive and rebuild society](https://lastbook.org/) | 424 (11-21) | 426 (+2) |
| [Anthropic prices initial public offering](https://www.anthropic.com/news/anthropic-prices-initial-public-offering) | 422 (11-21) | 422 (+0) |
| [PostgreSQL 19](https://www.postgresql.org/docs/release/19.0/) | 391 (11-21) | 398 (+7) |
| [If you stop writing code, you also get worse at reviewing…](https://cekrem.github.io/posts/if-you-stop-writing-code-you-also-get-worse-at-reviewing-it/) | 374 (11-21) | 396 (+22) |
| [Russia reportedly planned mass-casualty attack in Poland…](https://www.yahoo.com/news/world/articles/russia-reportedly-planned-mass-casualty-090500574.html) | 377 (11-19) | 386 (+9) |
| [NINLIVE: The Nine Inch Nails live archive](https://ninlive.com/) | 346 (11-21) | 378 (+32) |
| [The stochastic parrots have apparently proved the Riemann…](https://scottaaronson.blog/?p=10344) | 337 (11-21) | 355 (+18) |
| [Do not buy RAM, compress](https://curiousbits.nl/blog/do-not-buy-ram-compress/) | 334 (11-21) | 340 (+6) |
| [Harvard researchers find AI coding agents shifted the bot…](https://complexdiscovery.com/harvard-researchers-find-ai-coding-agents-shifted-the-bottleneck-to-code-review/) | 328 (11-21) | 331 (+3) |
| [Finite-time blow-up for the Navier–Stokes equations](https://github.com/tristanbuckmaster/navier-stokes/) | 311 (11-21) | 324 (+13) |
| [FFmpeg 9.1 'Gauss'](https://ffmpeg.org/download.html#release_9.1) | 303 (11-21) | 313 (+10) |
| [US SEC's Nvidia probe is examining potential accounting i…](https://www.marketscreener.com/news/us-sec-s-nvidia-probe-is-examining-potential-accounting-issues-sources-say-ce785ed3dd8ff627) | 298 (11-21) | 306 (+8) |
| [GnuPG Security Advisory for GPGME](https://lists.gnupg.org/pipermail/gnupg-announce/2026q4/000517.html) | 200 (11-21) | 264 (+64) |
| [Backblaze Notice at Collection and Privacy Policy](https://www.backblaze.com/company/policy/privacy) | 227 (11-21) | 251 (+24) |
| [Show HN: Take Voyager 1 apart, down to a single memory ch…](https://rshekhar.com/voyager/) | 238 (11-21) | 238 (+0) |
| [Show HN: Cornhole News – A Hacker News inspired site for…](https://cornholenews.news) | 237 (11-21) | 237 (+0) |
| [Re: Riemann](https://borretti.me/article/re-riemann) | 210 (11-21) | 216 (+6) |
| [Energy drinks linked to 11 times more reports of cardiac…](https://www.sciencedaily.com/releases/2026/11/261110042543.htm) | 214 (11-19) | 216 (+2) |
| [Jujutsu Primer](https://ethanlowman.com/posts/jj-primer/) | 205 (11-21) | 209 (+4) |
| [F-22 Next-Generation micro–Data Transfer Cartridge (mDTC)](https://sam.gov/workspace/contract/opp/8948e8601e964c6aba9c801eee16b1be/view) | 205 (11-21) | 205 (+0) |

## 主线脉络

今天有三篇报道都围绕着行业原本无意主动公开的数字展开。Anthropic 的电力结构，源于倡导组织根据合同与选址信息逆向重构；损失曲线，源于 OpenAI 权衡后认为主动公布胜过被动接受外部划定门槛；OpenRouter 的服务商事故，源于安全团队埋设诱饵 URL 并追踪外部抓取来源。在每起事件中，这些数字在披露之前早已客观存在，只是外界无从知晓；而在披露之后，每个数字又都存在争议——87% 的占比取决于边际归因模型，困惑度数值取决于外人看不见的分词器与语料库，事故清单则取决于各服务商是否愿意主动公布自查报告。

第二条脉络是“正式获批”与“对外宣布”的脱节。Daraxonrasib 早于 8 月便凭随机 III 期试验获批，而今天被冠以“数十年来最大突破”的，只是同一款药物在更前线治疗中的 61 人单臂队列；丰田、日产与本田宣布的标准化协议统一的是钢材规格和线束颜色，而非造车平台；Leonida 则是一个拥有 13.8k stars、却重编译自一款无人有权合法分发的游戏的项目。在这几则报道里，标题只是事实中最小的一层外壳，真正的实质每次都藏在再往下一层。

第三条脉络是 AI 改变了“什么事情尝试起来足够便宜”。四年内冒出 20 个新 Rust GUI 工具包，之所以呈井喷之势，正是因为对模型而言写 Rust 的成本已经与写 TypeScript 持平；模型直接读机器码，省去了教它操作反汇编器的工序；1.1k pull requests 的游戏重编译项目，本身就是靠众包智能体集群跑起来的。过去因繁琐枯燥而昂贵的事情正在变得廉价，而过去因本质艰难而昂贵的事情——例如随机对照试验、电网并网接入，或一套能妥善处理所有文字系统的文本排版引擎——依然昂贵如初。
