---
title: "Hacker News 首页精选 — 2026年12月2日"
pubDate: 2026-12-02
description: "NSA 要求国家安全系统立即迁移至后量子密码学，GitHub 为 Take-Two 处理了 10,100 起下架请求，而 Advent of Code 则测出了一年的智能体依赖让所有人手生到了什么程度。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

在 13:00 PST 对全部 500 个排名 ID 的完整扫描中，共有 160 篇报道突破 200 点。其中 133 篇已被过去四期汇总覆盖，而前三名分别只变动了 3 点、2 点和 2 点——这就是榜单停滞时的样子。新上榜的有 26 篇，对应 27 条提交，因为 Google 将 CellGemma 提交了两次。

奇怪的是，停滞与暴涨同时出现在同一页榜单上。Amazon 的开源权重编程模型一夜之间从 377 涨到 1,766。ty 从 261 涨到 706。Michael Caine 的讣告从 216 涨到 737。榜单突然释放了此前压住的帖子——当单日新增内容推动衰减曲线重新洗牌时，就会出现这种现象。真正的新动态其实包括三部分组成的同一个量子论战（NSA、Scott Aaronson 和 Cloudflare 均就此发文）、一场涉及 10,100 个仓库的下架行动，以及一个强烈的信号：许多开发者在不知不觉中业务水平变差了。

## Warren Buffett 逝世，享年 96 岁 — 2,053 点

**2,053 点** · 829 条评论 · [cnbc.com](https://www.cnbc.com/2026/12/01/warren-buffett-dies-at-age-96.html) · [HN 讨论](https://news.ycombinator.com/item?id=50722317)

Berkshire Hathaway 宣布他于周二逝世。他此前已完成交棒：Greg Abel 于 2025 年底出任 CEO，Buffett 于 9 月转任名誉董事长，其子 Howard 担任董事长。他的战绩如下：六十年间年化复合收益率约 20%，大约是 S&P 500 的两倍；个人财富达 1,600 亿美元，在 99% 捐献承诺下已捐赠超过 600 亿美元；就在感恩节那周，他将年度捐赠额翻了四倍至 55 亿美元，并表示希望剩余资产在 2034 年前分配完毕。

媒体讣告尽是圣徒传式的吹捧，而讨论串比讣告更有看头。最高赞评论指出了新闻报道不愿点破的论点：Buffett 的优势并不在于某种可复制给任何人的“理解企业能力”，而是长达六十年的保险浮存金，加上重仓那些行为近似受监管垄断行业的标的——铁路、能源、公用事业、Coca-Cola、Apple、DaVita。他曾建议 Bill Gates 分散投资，这让 Gates 损失了巨额财富；而他自己几十年里因不懂科技而拒绝投资科技股，这让他错失了一万亿美元。这两件事本质上源于同一种特质。

坦诚的总结是：他的方法平淡无奇，非凡的是他的持有周期。讨论串里没有一个人能从中提炼出一条 2026 年的 30 岁年轻人可以照搬的经验，而且好几位评论者直接指出了这一点。

## NSA 要求国家安全系统立即迁移至后量子密码学 — 1,172 点

**1,172 点** · 714 条评论 · [nsa.gov](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) · [HN 讨论](https://news.ycombinator.com/item?id=50730738)

在 Cryptography Incident Review Group 称该格密码攻击的代价为*天文级*两天后，NSA 发布了一份七页的公告 [Immediate Actions to Push Toward Post-Quantum](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF)（PP-26-4956），要求国家安全系统（National Security Systems）的所有者、运营方和供应商立即加速推进。注意其中的反向逻辑：技术评估认为当前没有任何算法被攻破，而政策回应却是无论如何都要加快脚步。

这份公告比新闻稿具体得多。六项行动按影响范围排序：清点所有使用密码学的位置，并标记所有不在 CNSA 2.0 或 1.0 范围内的组件；将 TLS 升级至 1.3，并在需要的地方使用 RFC 10024 混合方案；基于 RSA-3K 或 P-384 建立 PQC 证书颁发机构和根证书；重新签发证书并重新签名软件和固件；更新产品以解锁 PQC 功能，随后*移除非 PQC 默认选项*；对于一切无法修复的系统，将其隔离并对残留的弱加密算法运行实时检测。文件援引了第 14412 号行政命令（Executive Order 14412）。附录才是最有价值的部分——CNSA 2.0 强制要求在所有涉密级别使用 ML-KEM-1024 和 ML-DSA-87，固件签名使用 LMS/XMSS，硬件启动完整性校验则仅限 SHA-3。

注意文件中缺少的东西：技术依据。没有威胁评估，没有时间表，也没有说明究竟发生了什么变化。文中给出的理由——也是评论区对此的解读——是对手“现在收集密文，日后解密”，外加目的段落里的一句话，提到了 NSA 的“超级智能（SI）任务（super intelligence (SI) missions）”，而这个词一年前还从未出现在 NSA 的公开文件中。英国的 NCSC 在同一天也发布了声明，并未提前其 2031 年的截止期限。

评论区的分歧不出所料地落在两条线上。一派将向来行动迟缓的机构释放出的紧迫感视为值得立即采取行动的信号。另一派则指出，“过渡”和“必须优先实施”并不等于“停止使用 RSA”，而一份没有任何量化数据的公告本质上是采购指导文件，而非警报。

## “不要相信这样说话的人” — 798 点

**798 点** · 373 条评论 · [honest-broker.com](https://www.honest-broker.com/p/dont-trust-people-who-talk-like-this) · [HN 讨论](https://news.ycombinator.com/item?id=50728302)

David Ellison 凭借其父亲提供的 400 亿美元个人担保，以 1,110 亿美元拿下 Warner Bros 控制权后，Ted Gioia 观看了他在 CNBC 上的访谈，并统计了他的用词：*win in every vertical*（在每个垂直领域胜出）、*greatest content engine*（最强大的内容引擎）、*marquee intellectual properties*（招牌级知识产权）、*incredibly profitable linear portfolio*（利润极高的线性业务组合）。他的观点是，创意产业几年前根本没人这么说话，这套话术源自互联网泡沫时期，而当年讲这套话的人在几周内就失业了。

读文章之前先看日期：这篇发于 10 月 14 日。它今天重新浮上榜首并拿到 798 点，这件事本身就是一个数据点，说明人们对这种论调有多大的胃口。文章本身更偏情绪表达而非实证——“毕加索可没在每个垂直领域胜出”是句漂亮的俏皮话，但算不上论证——而评论区的反驳也很公允：有些高管向来这么说话，而且那些把“内容引擎”挂在嘴边的人描述的是资产负债表，而不是创作理念。

但 Gioia 识别出的破绽是真实的，值得被精准命名。这套词汇并非蠢话，而是当你买的是分发渠道、卖的是访问权时才会说的话。Ellison 买下 Warner 不是为了拍电影；他买的是市面上仅存的、人们愿意付费重看的最大片库，并且正像描述一项金融资产那样描述它。拍电影的人在这套描述里只是一个成本项，而他的措辞已经告诉你他们排在哪一行。

## Advent of Code 2026，与手生的现实 — 709 点

**709 点** · 654 条评论 · [adventofcode.com](https://adventofcode.com/) · [HN 讨论](https://news.ycombinator.com/item?id=50698717)

第 1 天题目已于 12 月 1 日上线。赛制一如既往——25 天、每天两部分、每人一份输入——网站依然是一页 ASCII 艺术加上赞助商列表。

今天的讨论串是首页最有价值的内容，因为它无意间变成了一场技能退化的自我坦白。“花的时间比正常情况久太多了。过去 4 到 6 个月重度依赖 AI 之后，我简直不敢相信自己手生到这个地步。认真考虑每周留出 1 到 2 天只手写代码。”另一位写道：“一年来第一次不用 AI 智能体写代码。我甚至上了 Stack Overflow 查怎么给列表排序。”第三位庆幸自己还能手写出来，并预料后面的题目会把自己虐惨，“不过往年一直也都是这样。”

评论里还埋着一个颇有深意的轶事，来自一位曾把 AoC 当作前东家安全演练的人：挑一个难度大的日子，从 Reddit 汇总帖里拿一个能跑通的解法，加上经过轻度混淆的凭证窃取代码，发到一个像模像样的仓库里，再让同事在办公室里推荐它。那个故事里没人去攻破编译器；他们利用的是开发者进度落后、急着找代码抄近路时的习惯——而这恰恰也是如今智能体正在大规模做的事。

## Scott Aaronson 的更正写出了这次量子风波中最好的一段分析 — 559 点

**559 点** · 775 条评论 · [scottaaronson.blog](https://scottaaronson.blog/?p=10405) · [HN 讨论](https://news.ycombinator.com/item?id=50701252)

他的文章《Now It Can Be Told》开篇就是 Charles Hoskinson 在推特上发出论文标题的哈希值、而 Michael DeBono 用 Gemini 和 Fable 暴力猜出标题的那篇，如今文末附上了论文发布后的更新内容。直接看更新部分，其余跳过即可。

新闻报道遗漏的技术补充在于：*在固定秩 r 的情况下*，该攻击的复杂度随结构次数 n 按 n^O(log n) 增长，但对 poly(r) 仍呈指数级。ML-KEM 和 ML-DSA 提升安全级别的方式正是保持 n 为 256 不变而增大秩 r。也就是说，该算法优化的恰恰是标准中不会扩大的那个参数——这和我昨天写的一样，而 Aaronson 补上了我漏掉的另一半：对于任何*固定*的秩，秩相关的项依然是指数级的，因此真正决定这事是否紧要的，是对秩的依赖关系。

随后，Noah Stephens-Davidowitz 在他博客评论区给出了令人不安的数字。ML-KEM-512 使用的秩为 2。在这个秩下，新攻击之所以不切实际，“仅仅”是因为常数因子达到了天文数字。Aaronson 的回应是本周公开发表过的最坦诚的一句话：他对“任何安全性仅建立在常数因子上、而非建立在任何攻击耗时均随某个参数呈指数级增长的假设之上的密码系统深感不安”。天文级别的常数终究会被改进。一句话概括了整部密码分析史。

他还拿自己做反面教材，总结了流程教训：信息真空——演讲日程、吊胃口的声明、一个哈希值，以及持续数周的半公开传言——正是导致他在转述听闻时漏掉秩依赖关系的原因。他说，要么立刻全部公开，要么在保密协议下只向至多三位外部专家通报。走中间路线的结果，就是整整一周的猜测外加猜测者本人的一纸更正。

## CellGemma 预测细胞响应，而基线本身才是争议焦点 — 544 点

**544 点** · 108 条评论 · [deepmind.google](https://deepmind.google/models/gemma/cellgemma/) · 302 点 · 80 条评论 · [blog.google](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/) · [HN 讨论](https://news.ycombinator.com/item?id=50726701)

DeepMind 发布的这款新开放模型基于超过 5.64 亿个细胞状态训练，用于预测人类细胞对四类干预——小分子、细胞因子、CRISPR 扰动以及真实患者治疗——的响应。它基于 Gemma 4 E4B 构建，可在单张工作站 GPU 上运行，为约 20,000 个人类基因各自分配了独立 token 而非将基因名称拆成碎片，体积仅为去年 27B 模型的六分之一。在与学术伙伴的合作中，该模型筛选出了能使耐药肿瘤细胞对 CAR T 疗法重新敏感的药物，并获得了实验室的验证。

标题中的核心宣传语是“比简单统计平均值多捕获近 50% 的真实生物学信号”。这句话很讲究分寸，而一位通读了论文的最高赞评论者将其拆解得一清二楚。在与 CellGemma 对比的七个模型中，有好几个根本没能跑赢均值偏移基线（mean-shift baseline），这对整个领域来说相当尴尬。此外，CellGemma 在其上下文窗口内直接获得了每种上下文的平均表达量，因此对于它而言，“击败平均值”的门槛比那些没有拿到该输入的模型要低。第二位评论者补充了公允的修正：这个门槛其实并不像听起来那么低，因为预测平均偏移量只能拿到 33% 的分数，已发表的最佳竞品是 31%，而 CellGemma 达到了 49%。

这两种说法可以同时成立。相对于一个连均值都普遍跑不赢的领域来说，这个模型确实是实质性进步；但这项基准测试体现的是相对于弱参照组的相对提升，还不足以证明它理解了细胞机制。对于身处受监管行业的人来说，第三位评论者的定位更为实用：它当前的价值在于分诊筛查——告诉你手头的组学（-omics）结果究竟是已知生物学现象还是新发现——而不是直接完成发现。

## Eugen Rochko 的反对清单 — 451 点

**451 点** · 646 条评论 · [eugenrochko.com](https://eugenrochko.com/robots) · [HN 讨论](https://news.ycombinator.com/item?id=50729515)

这位已于 2025 年卸任的 Mastodon 创始人发布了一份持续更新的文档，列出他个人对 LLM 的反对意见，分为伦理、认识论和社会三个维度。未经授权使用他人作品进行训练；为了产出随后还得人工核查的结果而消耗大量能源；经济与信息权力集中在掌握生产资料——如今同时也是信息资料——的人手中；数字污染让真实材料更难被找到；文化的扁平化；以及促使人独自完成一切的激励机制。

不出所料的驳斥出现在最高赞评论里：“这里面没有任何新东西。”这话没错，但没打中要害，因为这份文档并未宣称独创性——第一句话就写明了这是个人反对意见的动态文档。更有意思的批评出现在讨论串中段：第二条和第三条用来形容 AI 出现之前的技术也完全严丝合缝。数据中心并不是第一个消耗不可替代资源的行业，而媒介权力的集中比 Transformer 架构还要早一个世纪。

经受住上述反驳而留存下来的，是认识论层面的质疑，也是讨论串反复绕不开的问题：人们把聊天机器人当成神谕来接受，而专业素养败给了手头拥有更便捷答案的人。这不是对工具本身的抱怨，而是对当工具变得廉价时你周围人会如何行事的抱怨——而这没有配置开关可以关掉。

## 用 AI 做插画，代码胜过像素 — 439 点

**439 点** · 195 条评论 · [simonwillison.net](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/) · [HN 讨论](https://news.ycombinator.com/item?id=50724017)

Simon Willison 的观察是：2026 年的文本模型在视觉设计上比前代强出许多，向它们索要 SVG 或 3D 代码，比向图像模型索要一张图片更有实用价值。他用 Gemini 4 Neon 为 Kakapo 保护恢复项目制作了一张 1970 年代风格的海报，通过多轮迭代——让面部更写实、修正溢出圆角胶囊框的文字——最终得到了一张可以直接放进 Inkscape 或 Illustrator 编辑的 SVG。

优势不在于画质，而在于一切都保持可编辑状态，采用设计师可以直接打开的格式，版式以精确数值表达，而非每次重新掷骰子。他还把模型印在海报上的数据与其找到的信源做了核对，结果全部准确。

局限性就藏在他自己的对话记录里：AI Studio 不渲染 SVG，因此模型看不见自己犯的错，需要由他来口头描述问题。这就是当前的技术前沿水平——一个非常出色的版面引擎，但在人类或渲染步骤告诉它哪里出错之前，对自己的输出一无所知。

## ATProto Spaces 开启公测 — 400 点

**400 点** · 159 条评论 · [atproto.com](https://atproto.com/blog/the-spaces-public-beta-is-now-live) · [HN 讨论](https://news.ycombinator.com/item?id=50719485)

Bluesky 协议迎来了自发布以来最大规模的扩展：spaces（空间），一种用于定义小于公共互联网的社交语境的机制，小到个人日记，大到数百万人的群组皆可覆盖。数据依然存储在个人的 PDS 中，并由 lexicon 定义；一个 space 本质上是围绕一组记录划定的边界，并附带访问列表。现有账号可直接使用，应用从今天起即可基于它开发，且 24 小时内已有超过 1,300 台 PDS 主机启用了支持。此外还带来了新的同步机制、TypeScript 和 Go SDK，以及一个 Jetstream 工具。

仔细阅读公告，注意它没说什么。“加密”这个词一次也没有出现。space 是在一个完全围绕“跨主机复制的公开仓库”设计的协议上划出的一道访问边界——因此这里的“私密”指的是不被公开索引、且未获授权的应用无法访问，而不是托管你数据的服务器无法读取。这是一套自洽的设计，只是信任模型与 Signal 截然不同；公告没有点明这一区别，因为它本质上是一篇产品发布通告。

对这项公测最实在的问题，依然是 Bluesky 从未彻底回答过的那个：是什么阻止访问列表演变成平台审查政策，以及当 PDS 主机决定不再托管某个 space 时，它会怎么样。协议文档里或许有答案，但这份公告里没有。

## 两万名《Borderlands》玩家发现了炎症性肠病信号 — 375 点

**375 点** · 135 条评论 · [today.ucsd.edu](https://today.ucsd.edu/story/bacteria-linked-to-inflammatory-bowel-disease-identified-with-help-from-millions-of-gamers) · [HN 讨论](https://news.ycombinator.com/item?id=50720734)

UC San Diego 和 McGill 利用来自《Borderlands 3》——游戏内置的微生物组小游戏 Borderlands Science——的公民科学数据训练了一个模型，识别出与炎症性肠病相关的两项微生物特征：*Alistipes* 和 *Pseudoruminococcus* 的丰度水平。超过 20,000 名玩家参与了贡献。论文的资深作者是 Rob Knight 和 Jérôme Waldispühl，这几乎代表了该领域最高的可信度背书。

结论的尺度必须拿捏准确。这是在游戏玩家这一便利样本中发现的相关性，而非因果机制，论文本身也指出还需要在小鼠和人类中开展后续研究。尤其是 *Alistipes*，相关文献中充满了相互矛盾的结论——保护性和促炎性作用均有报道——因此围绕它发现的新相关性只是一个假说，而非可以直接用于指导行动的定论。

真正有趣且被低估的是这种方法：微生物组研究的瓶颈早已不再是测序成本，而是人类在序列比对和数据整理上的注意力。把谜题塞进人们本来就在玩的游戏里，就能免费获得 20,000 名数据整理员。这一手法的适用范围远不止肠道细菌，而且它之所以奏效，恰恰是因为玩家并没有被要求“去做科研”。

## Backblaze 再次将 B2 文件名泄露给广告追踪器 — 364 点

**364 点** · 66 条评论 · [bsky.app](https://bsky.app/profile/simon.overgrown.garden/post/3n2wkmsxzik2b) · [HN 讨论](https://news.ycombinator.com/item?id=50717723)

Simon Fondrie-Teitler 在 Backblaze 更新隐私政策后检查了其网站，发现 B2 正在将用户的文件名发送给一个 LinkedIn 广告追踪器。早在 2021 年，Backblaze 就曾承认对 Facebook 做过同样的事。

文件名恰恰是至关重要的元数据。客户项目、医疗文档或源代码的备份，仅凭文件名就足以泄露整个目录结构，而再强的静态加密也无济于事，因为服务商必须知道自己存了什么才能提供访问。缓解手段是使用能同时加密文件名和内容（restic 和 borg 都能做到）的工具进行客户端加密——讨论串前四条评论之内就给出了这个建议。

需要注意的是，这已经是第二次了。第一次事件换来了一纸道歉和承诺。六年之后，同样的数据流向了另一家广告网络，这说明公司层面的默认做法从未改变，改掉的只是上一次被抓个正着的那一个具体集成。

## Take-Two 迫使 GitHub 下架了 10,100 个仓库 — 335 点

**335 点** · 274 条评论 · [blog.dera.page](https://blog.dera.page/posts/gta-6-weaponization-of-copyright/) · [HN 讨论](https://news.ycombinator.com/item?id=50720975)

Mubelotix 出于好奇 fork 了一个 GTA 6 重编译项目，既没写过一行代码，也没编译过它，却依然收到了 Take-Two 发来的 DMCA 通知。他的 fork 是 `fxceless/victory-fork` 仓库网络中约 1,000 个仓库之一。在四份下架通知的推动下，GitHub 共移除了约 10,100 个仓库：11 月 24 日下架了 Leonida 网络中的 3,007 个，一周后又下架了 VIctory 中的约 2,700 个以及 VIctory-NVIDIA 中的 3,400 个。

争议的核心就在通知文本里。Take-Two 在通知中明确承认用户必须自行提供游戏文件——“要求‘自带文件’的说明企图转移责任”——也就是说，申诉方完全清楚软件本身与其所处理的受版权保护素材之间的区别。整份通知没有指出任何一个包含 Rockstar 代码、贴图、模型或音效的文件。GitHub 自己的说明也承认“未发现足以认定有效反规避主张的信息”，但随后依然以其他版权理由禁用了这些仓库。

让局面更糟的先例，文章专门花了一节来写。今年 9 月，一名代表 Mojang 行事的 Microsoft 员工针对 AnarchyMod 提交了 DMCA 通知——这是一个用于 Minecraft 无政府主义服务器的 Fabric 模组，其中不包含任何 Minecraft 代码、美术资源或身份验证绕过逻辑。GitHub 禁用了整个仓库网络。开发者提交了反通知，称 40 天后仍未收到任何人工回复。Sega v. Accolade 和 Sony v. Connectix 两案确立了出于互操作性目的的逆向工程可以构成合理使用；这一点至今未变。真正改变的是：如今接收通知的那一方，本身就拥有这个代码托管平台。

## 苦涩的教训吞噬了你的 AI 工厂 — 325 点

**325 点** · 259 条评论 · [zmievsa.org](https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/) · [HN 讨论](https://news.ycombinator.com/item?id=50727922)

Stanislav Zmiev 于 10 月 26 日提出了一个论点：你在模型之上搭建的每一层工作流，都会被下一代模型吞噬。代码补全、提示词工程、脚手架工程（harness engineering）、规范驱动开发、循环工程、软件工厂、黑灯工厂——无一幸免，而且它们的消亡时间都可以精确标定。o1 让少样本和思维链提示变得多余。Sonnet 3.5 开启了氛围编程（vibe coding）。Sonnet 3.7 让精心雕琢提示词不再必要。Opus 4 和 4.5 让智能体编程真正可行，从而终结了 Tab 补全。GPT-5.4 无需规划模式就能跟踪长任务列表，直接淘汰了规划模式、规范驱动开发以及 Ralph 循环。

他引用了实证数据而非空口断言，这也是这篇文章不只是暴论的原因：在 Zstd 的实现任务上，Dan Luu 的 26 条测试指令和各类热门测试 skill 的表现还不如不给任何指令；Kun Chen 的实测显示 TDD 反而让智能体变差；而近乎裸奔的 mini-swe-agent 在 DeepSWE 上打平了 Claude Code 和 Codex CLI。

夸大其词之处在于标题。就*基准测试的峰值分数*而言，工作流确实死了；但对于可复现性、审计追踪以及受监管行业真正需要的“可向他人展示的流程”而言，它们活得好好的。当一次失败运行的代价是一整套验证合规成本时，哪怕会拉低均值、但能收窄方差的脚手架依然物有所值。不过他的核心观察依然成立，且令人如坐针毡：人们今年投入心血打磨的 skill 和脚手架，其半衰期是以模型发布周期来计算的；理性的应对之道是守住与你自身业务领域相关的部分，而非那些用来弥补模型短板的部分。

## 请停止散播漏洞恐慌 — 325 点

**325 点** · 249 条评论 · [shubs.io](https://shubs.io/can-we-stop-with-the-vulnerability-fear-uncertainty-and-doubt-please/) · [HN 讨论](https://news.ycombinator.com/item?id=50723511)

Shubs（Assetnote 联合创始人）指出，过去三个月里围绕前沿模型漏洞的通告——php2shell、nginx2shell、java4shell——都被包装成了足以击穿互联网的级别，而实际上其中大多数都需要苛刻的前置条件，根本不具备大规模利用的现实性。他用来做参照的是 log4shell、react2shell 和 wp2shell，那些漏洞几乎无需前置条件就能轻易利用，也确实引发了大规模沦陷。制造这种混淆的代价是防御者疲劳：疲于追逐每一个“完蛋了”标题的团队，在真正致命的漏洞降临时反而会反应变慢。

他并非中立第三方——他卖的是攻击面管理产品，这篇文章某种程度上也是在论证他自己所处品类的那种细致、枯燥的扫描才真正重要。但这并不意味着他的观察是错的。他也坦白了一处具体失误：他的团队早在 9 月 22 日就发现了 java4shell 缺陷，但当时并未向 Oracle 报告。

评论区里主要是安全从业者在表示赞同的同时，争论近期哪些漏洞在实战中真正可被利用——这才是值得开展的讨论，而且几乎从不在公开场合发生。他这一论点的可量化版本是补丁延迟时间：如果严重级别通告数量增速加快的同时，中位打补丁耗时也在上升，那就证明他说得对，根本不需要去揣测或信任他的动机。

## TinyGo 0.45.0 发布 — 297 点

**297 点** · 46 条评论 · [github.com](https://github.com/tinygo-org/tinygo/releases/tag/v0.45.0) · [HN 讨论](https://news.ycombinator.com/item?id=50724771)

这是该项目历史上规模最大的一次发布：包含超过 560 个提交，并将最低 Go 版本要求提升至 Go 1.26。对所有编写实际程序的人来说，最大亮点是 `reflect` 包已经更加接近完整——`StructOf`、`FuncOf`、`MapOf`、`Value.Call`、`MakeFunc` 以及 channel 支持全部可用，正是这类特性能把“TinyGo 跑不动这个库”变成“TinyGo 可以跑”。

嵌入式方面：初步支持 ESP32-P4，cores 调度器现已在初代 ESP32 上运行，支持 ESP32 WROVER 和 S3 Octal 的 PSRAM，新增 `machine/watchdog` 包，支持 ESP32 和 S3 的电容触摸，C6 新增 WiFi 以及 PWM/SPI/flash 支持，并为 Waveshare、Elecrow P4 开发板以及 Arduino Nano R4 新增了板级定义。在 Linux 上，`os` 包现在使用 `posix_spawn` 启动进程，因此 `Process.Wait`、`Kill` 和 `Signal` 已全部就绪。

有必要直白地说一句：一个健康的小型语言运行时项目在第八年就该是这副模样。没有融资通稿，没有成立基金会，没有品牌重塑——只有一份每一行都对应着有人实际踩过的坑的更新日志。

## 护城河正在沉没 — 291 点

**291 点** · 314 条评论 · [sharamp.com](https://sharamp.com/personal/moat/) · [HN 讨论](https://news.ycombinator.com/item?id=50721809)

这篇写于 11 月 24 日的文章核心论点是：每当你摸索出一种编排智能体的方法，你都是在为 Anthropic 做免费研发，而对方会把这项技术直接吸收到下一代模型中。套壳产品已经被吃掉了，接下来轮到工程师及其个人工作流。作者打的比方是超大规模云服务商模式——服务器按需租用，毫无浪费，无需遣散费——只不过这次按需租用的是工程产能。

文章论据单薄而怨气很重，开篇第一句（“你们其实都在给 Anthropic 免费打工，知道吗”）属于那种凌晨两点读起来像真知灼见、大中午再看只剩牢骚的话。其中无法证伪的部分理所当然地在评论区遭到了质疑。

但文章里有一个论断是可以检验且已经被检验过的：套壳层确实被吸收了。2024 年所有“提示词加 UI”形态的产品，到了 2026 年都变成了模型自带的一个功能，而当年打造这些产品的人没有一个从这种过渡中获得补偿。将这一规律外推至工作流还只是预测而非既成事实，但在今天这页榜单上，它是历史战绩最硬的预测。

## 如何找回运营商路由器的 PPPoE 密码 — 277 点

**277 点** · 110 条评论 · [xetera.dev](https://xetera.dev/article/finding-your-isp-routers-credentials) · [HN 讨论](https://news.ycombinator.com/item?id=50723105)

xetera 搬了公寓，宽带从千兆降级成 100 Mbps，随后才搞明白他这栋楼所谓的“光纤宽带”其实是光纤入地下室、VDSL 入户。这是文章吐槽的那一半，也是大多数人都能感同身受的部分：营销话术把线缆材质包装成了一种接入技术。

技术部分则是一个利落的小实践。运营商不肯告诉他自家线路的 PPPoE 凭证，于是他在 pfSense 上起了一个 PPPoE 服务器，把运营商路由器接过去，用 tcpdump 和 Wireshark 抓取 CHAP 握手交换，然后破解它——CHAP 使用 MD5，有时是 DES，这种质询-响应机制在现代硬件上完全可以暴力跑出来。他对威胁模型的界定很严谨：你必须对路由器拥有物理接触权限，且现实中几乎没有用户通过这种方式被劫持的记录，这恰恰说明运营商拒绝提供密码纯属安全作秀，而非真正的安全防护。

如果你想自己动手，文章记录了完整的 PADI/PADO/PADR/PADS 序列，并附上了自动化工具链接。而他在和运营商周旋到最后挖出的真正有用的细节是：电话里的技术员仅用三十秒就告诉了他 FTTB 的实情，而网页客服端足足瞒了他三周。

## Michael Levin 的柏拉图空间假说 — 263 点

**263 点** · 214 条评论 · [quantamagazine.org](https://www.quantamagazine.org/does-behavior-emerge-from-beyond-the-physical-world-20261130/) · [HN 讨论](https://news.ycombinator.com/item?id=50718594)

Natalie Wolchover 就 Levin 发表在 *Philosophies* 上的论文《Ingressing Minds: Causal, Non-Physical Patterns In-Form Natural, Synthetic, and Hybrid Embodiments》对他进行了专访。论文的中心论点是：我们在细胞、有机体和 AI 智能体身上看到的形态与目标导向行为，并非由其物理基底产生；它们作为模式存在于一个非物理的“柏拉图空间”之中，并*进入*（ingress）物理载体。数字与几何形状是那个空间里固定不变的磐石；蝾螈的腿、生物学目标和思维过程则是其中的活动部件。

Levin 的学术地位足以让人认真对待他的观点，这也是文章能登上首页而非被一笑了之的原因。能游动并修复神经组织的生物机器人（Anthrobots）、长出两个头并将该记忆传递给切下断段的涡虫、长在蝌蚪尾巴上的功能性眼睛、移植后自行重塑成腿的尾巴——这些实验结果都是真实的，且没有一项能用“基因组就是这么写的”来解释。

问题在于，一个不可能被证伪的假说毫无解释力。Levin 表示他的实验项目将探测柏拉图空间的结构，这也是整套理论中唯一可供评估的部分——但文中引用的神经科学界回应切中了要害：“我认为世界最多只有一个。”发育生物学本就已经拥有物理机制——生物电梯度、力学转导、组织层面的反馈——无需诉诸另一个界域就能产生完全相同的结果。报道中的追捧主要来自技术圈人士（Packy McCormick 称他为这个时代最重要的科学家），而质疑则来自生物学家，这种阵营分化本身就说明了到底是谁希望这是真的。

## FAA 终于解释了 11 月 13 日全国停飞的原因 — 226 点

**226 点** · 215 条评论 · [local3news.com](https://www.local3news.com/regional-national/cause-of-faa-systems-failure-that-grounded-flights-nationwide-identified-contractor-says/article_194bc6e5-67cd-57e0-9cf9-ee66f381e067.html) · [HN 讨论](https://news.ycombinator.com/item?id=50710127)

FAA 局长 Bryan Bedford 在众议院航空小组委员会作证，L3Harris 也发布了自己的调查结论。10 月 21 日，一名技术人员试图在阿肯色州 El Dorado 的一处 FAA 设施安装一台新的电信路由器，但未能成功；作业随后暂停。11 月 13 日他回来继续操作。他所连接的主光纤线路本身存在故障，导致路由器自动配置失稳；当他强行推进完成配置后，错误配置级联蔓延到备用铜线上，并向网络倾泻信令洪水——据 FAA 称达到“每 4 到 5 秒发起 1,000 次连接尝试”。全美 22 个航路管制中心中有 17 个的无线电和雷达信号陷入不稳定，这正是全国航班被迫停飞的原因。

L3Harris 给出的版本是“两种不同型号网络路由器之间存在不兼容性，并在近期一次铜缆升光纤改造后进一步加剧”。FAA 在调查期间已经暂停了 Juniper Networks 路由器的安装，而 Bedford 与 L3Harris 均拒绝点名路由器厂商，也未说明当时的应急修复措施。

真正值得深思的不是厂商名字。而是一名现场技术人员仅仅因为重试一项此前已经失败过的作业，就能把一个 3.4 亿人口国家的空中交通管制系统拖垮——没有操作锁定，没有金丝雀发布，对承载雷达信号的网络做变更时也没有第二双眼睛复核。Bedford 得出的结论是申请 500 亿美元经费，比该机构最初要求的 300 亿美元还要高。钱或许是答案的一部分，但它不是这次事故的教训。

## 其余上榜新报道

- **OpenMono**（[348 点](https://openmono.com/)，107 条评论）——基于 Iosevka 构建的开源等宽字体，由 Anomaly 为 OpenCode 委托定制：包含 9 种字重、5 种字宽、55 个连字、覆盖 6 套书写系统的 3,527 个字符，采用 OFL 协议开源。共 90 个样式并内置 Nerd Font 变体——这正是决定是否有人愿意切换使用的关键细节。
- **Amazon S3 支持读取上传过程中的分片**（[265 点](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-supports-reading-parts-multipart-uploads/)，69 条评论）——新增 `GetPart` API 以及 `s3:MultipartUpload:PartUploaded` 事件，让流水线可以在其余数据仍在上传时就开始对前 5 GB 进行转码或转录。平淡无奇，却货真价实，属于那种能从上千个代码库里删掉自研临时凑合方案的功能。
- **用于润色编程智能体输出文本的图形界面**（[224 点](https://draftmux.raine.dev/)，100 条评论）——Show HN：一个面向智能体文本产出的 diff 与编辑界面，立论前提是模型输出只是草稿，人类的工作在于打磨最后 10%。
- **British Airways 因证书过期导致机上 WiFi 断网**（[223 点](https://twitter.com/andrewjscott/status/2127358922671497266)，149 条评论）——`shop.ba.com` 上的证书自 10 月 25 日起生效，因此提前一个月自动续期了，但 Web 服务器从未重新加载。讨论串里一位机上互联工程师指出了更有意思的另一种可能：如果认证门户是由机载设备提供的，上行链路中断同样会导致证书无法更新而过期，“该把 CTO 开除”并不是准确的诊断。
- **Heretic 迎来新维护者**（[204 点](https://github.com/Vinay-Umrethe/heretic)，30 条评论）——这款去拒答（abliteration）工具的社区仓库在原作者逝世四天后接棒维护。讨论串里大家对这个时间节点大多保持体面克制，另外还有一条确实有用的提示：仅针对实际遇到的拒答场景做定向消融，对模型能力的退化远小于极端的完全无审查变体。
- **在业余无线电上跑无线 TCP/IP**（[204 点](https://m17project.org/2026/11/27/tcp-ip-over-the-air-with-linht/)，35 条评论）——两台笔记本电脑借助 LinHT 手持电台和名为 FART（Fast Amateur Radio Transport）的协议在 162 km 距离上完成了数据包互通，从构想到实地测试仅用六天。在 25 kHz 信道下速率为 14–88 kbit/s，宽带配置下最高可达 400 kbit/s。他们原本想用它联机打 Quake。
- **Show HN：Device，一款免费开源的 DAW**（[204 点](https://devicedaw.github.io/)，96 条评论）——AGPL 协议、pre-alpha 阶段、内置 44 种乐器和效果器，支持 VST3/CLAP/AU，并可导出为 Ableton Live 工程文件。最高赞评论一针见血，下载前值得一读：如果你发布的是一个用智能体照着成熟工具做出来的复刻品，别拿功能清单来推销——请直接说明它有什么不同，以及在你停手之后由谁来维护。

## 仍在榜上的热门报道

今天 160 篇报道中有 133 篇已被过去四期汇总覆盖。榜单顶部依然稳如磐石：Jensen Huang 2,868 → 2,871，Ladybird 2,484 → 2,486，Aaronson 的“HOLY SHIT”一文 2,055 → 2,057。至于发生变动的条目，榜单在 200–400 分数段异常头重脚轻，昨天那些陪跑帖分数纷纷翻倍。

| 报道标题 | 上期记录 | 12月2日 |
| --- | --- | --- |
| [Amazon Ergo: A fast, cost-effective open-weights model](https://www.aboutamazon.com/amazon-ergo) | 377 (12-01) | 1,766 (+1,389) |
| [Michael Caine has died](https://deadline.com/2026/12/michael-caine-dead-2-1237237066/) | 216 (12-01) | 737 (+521) |
| [Ty 1.0: Fast Python type checker and language server](https://astral.sh/blog/ty-1.0) | 261 (12-01) | 706 (+445) |
| [Cryptopocalypse](https://www.argmin.net/p/cryptopocalypse) | 345 (12-01) | 750 (+405) |
| [Claude 5-minute prompt cache vs GPT 30-minute cache](https://www.requesty.ai/blog/claude-5-minute-prompt-cache) | 259 (12-01) | 453 (+194) |
| [Goals don't work. Rely on your values](https://adam.ci/train/goals-do-not-work/) | 341 (12-01) | 534 (+193) |
| [Micromorts](https://hugo0.com/micromorts) | 242 (12-01) | 420 (+178) |
| [Anthropic suspended us in the busiest week of the year](https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year/) | 388 (12-01) | 496 (+108) |
| [C++ needs to catch up](https://www.vinniefalco.com/p/c-needs-to-catch-up-and-fast) | 265 (12-01) | 353 (+88) |
| [Hetzner Inference API](https://www.hetzner.com/ai/inference-api/) | 501 (12-01) | 556 (+55) |
| [Fake Meta Ads Manager apps passed App Store review](https://husseinsaleh.com/2026/12/01/fake-meta-ads-manager-apps-pass-app-store-review-apple-ads/) | 387 (12-01) | 427 (+40) |
| [Philip Emanuel Weidmann has died](https://www.reddit.com/r/LocalLLaMA/comments/1y9gsrf/philip_emanuel_weidmann_developer_of_heretic/) | 569 (12-01) | 604 (+35) |
| [Bob's Company](https://lucumr.pocoo.org/2026/11/28/bob/) | 474 (12-01) | 509 (+35) |
| [Clairic and Clairic-flash are now open-weight](https://blog.cloudflare.com/open-clairic/) | 285 (12-01) | 318 (+33) |
| [Best Buy putting 4K UHD discs back on store shelves](https://www.mediaplaynews.com/the-odyssey-was-not-a-one-off-best-buy-putting-4k-uhd-discs-back-on-store-shelves/) | 673 (12-01) | 705 (+32) |
| [Nvdriver: clean-room Rust kernel driver for Nvidia GPUs](https://github.com/QuixiAI/nvdriver) | 919 (12-01) | 945 (+26) |
| [Redheads are linked to a mutation that makes them resistant](https://health.clevelandclinic.org/why-do-redheads-need-more-anesthesia) | 309 (12-01) | 330 (+21) |
| [CrowdGPT – A Collaboratively Trained AI](https://www.crowdgpt.net/) | 576 (12-01) | 595 (+19) |
| [A 5090 has more transistors than existed on the planet in 1995](https://piyh.github.io/transistor-history-vs-flagship-devices/) | 389 (12-01) | 408 (+19) |
| [People report Claude sabotages ML-related projects](https://www.reddit.com/r/ClaudeCode/comments/1y73h5x/claude_isnt_just_refusing_ml_work_anymore_people/) | 1,094 (12-01) | 1,112 (+18) |
| [Squashfs: fix a lot of AI issues and AI style issues](https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html) | 213 (12-01) | 231 (+18) |
| [A Visual Guide to Agent Harnesses](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses) | 431 (12-01) | 448 (+17) |
| [Nvidia reportedly cuts gaming GPU supply another 20-30%](https://videocardz.com/newz/nvidia-reportedly-cuts-gaming-gpu-supply-by-another-20-30-for-q4) | 273 (11-30) | 290 (+17) |
| [Post-quantum cryptography is still safe](https://blog.cloudflare.com/pq-is-still-safe/) | 221 (12-01) | 238 (+17) |
| [The state of Rust allocators in 2026](https://cetra3.github.io/blog/state-of-allocators-2026-finally-stabilised/) | 203 (11-30) | 218 (+15) |
| [Initial Assessment of Anthropic's Findings on Lattice Cryptography](https://cirg.org/statements/1/) | 793 (12-01) | 807 (+14) |
| [Writing a paper is no longer a signal](https://lemire.me/blog/2026/11/30/writing-a-paper-is-no-longer-a-signal/) | 371 (12-01) | 385 (+14) |
| [Advent of Puzzles](https://adventofpuzzles.io/) | 362 (12-01) | 375 (+13) |
| [The matrix multiplication exponent is nine fourths](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf) | 1,076 (11-30) | 1,078 (+2) |

其余条目大多只移动了 1 到 5 点，包括几篇昨天才上榜、如今已基本见顶的文章：CIRG 评估涨了 14 点，Cloudflare 文章涨了 17 点，泄密论文仓库涨了 2 点。唯一不符合任何规律的数字是涨了 4.7 倍的 Ergo——同一个 item ID、同一个 URL、也没有重新提交——这是其底层排名机制重新洗牌的结果，而非掀起了第二波关注热潮。

## 主线脉络

今天有两条主线，而且都不是泛泛而谈的 AI 议题。

**政策的推进速度已经快过威胁模型本身，只是没人愿意公开把话说透。** 在技术界刚得出结论——针对关键参数，该格密码攻击需要超过 2^1000 次量子操作——的仅仅两天后，NSA 就发布了这份七页公告。Aaronson 读完同一篇论文后同样感到不安，但理由恰恰相反：现有标准的安全性如今寄托在常数因子而非渐近复杂度上，而常数因子总有被一步步攻破改进的规律。Cloudflare 则再次公布，其流量已有 73% 采用后量子加密，且攻击所需的硬件门槛高达数十亿个逻辑量子比特。三方说的都是实话，但其中只有一方构成了真正的警讯——正是那位发帖自我更正的博主。

**今年，“所有权”变得更加字面意义上的直白了。** Take-Two 删掉了 10,100 个仓库却说不出哪怕一个侵权文件；接收通知的那一方本身就拥有托管平台，而它的人工反通知处理队列似乎只存在于传说中。Backblaze 再次把你的文件名卖给 LinkedIn，因为上一次道歉并没有改变默认设置。ATProto 所理解的“私密”，只是挂在一台不由你运行的服务器上的访问列表。而这个论点最犀利的版本，藏在一篇拿到 291 点的博客文章里：你搭出一套工作流，模型将其吸收，你赖以获得报酬的东西就变成了别人产品里的一个功能。这些并非同一件事，但它们共享着同一种轮廓——你以为掌握在自己手里的东西，到头来只是被许可使用的租借品，而许可条款由运营基础设施的人来书写。

第三条线悄无声息，却可能是最重要的一条：昨天有上千人亲手去写 Advent of Code，结果发现自己比今年一月时慢了不少。这并非怀旧情绪，而是对整整一年“把活交给智能体”所付出代价的第一次大样本测量——而测出来的数字，比任何人都愿意放进头条里的结果还要难看。
