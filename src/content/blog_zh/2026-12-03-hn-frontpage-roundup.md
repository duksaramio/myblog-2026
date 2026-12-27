---
title: "Hacker News 首页精选 — 2026年12月3日"
pubDate: 2026-12-03
description: "后量子迁移已变成一纸采购令，Derek Lowe 要求 IPO 路演停止承诺治愈癌症，而 NVIDIA 则把数据中心搬进了轨道。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

太平洋标准时间 13:00 对全部 500 个排位 ID 的完整扫描显示，共有 171 篇报道突破 200 点。其中 137 篇已见于前四期汇总，榜单头部几乎纹丝不动：复职的 NVIDIA CEO 仅涨了 3 点，Ladybird 涨了 1 点，Buffett 的讣告涨了 49 点。新上榜报道为 34 篇。

唯一打破常规的数字来自 NSA 的后量子公告——它在 24 小时内从 1,172 飙升至 2,690。这并非因为密码学本身出现了变化，而是因为昨天互联网上最大的八家公司联合签字背书。这才是当日真正的主线：一份原本声明“尚未发现任何算法被攻破”的技术评估，在一周之内被转化为迁移强制令、厂商联合声明与协议重写。

页面的另一半则围绕“AI 究竟有何用”展开了一场互不相容的四方争论：一位实验室 CEO 承诺十年内攻克癌症，一位写了三十年药物研发博客的作者让他住口，一位播客主提议强制实验室公开发布模型，以及一位自由职业者关停了自己经营 17 年的业务。

## Derek Lowe 叫停 IPO 路演话术 — 1,185 点

**1,185 点** · 701 条评论 · [science.org](https://www.science.org/content/blog-post/stop-it-just-stop-it) · [HN 讨论](https://news.ycombinator.com/item?id=50744748)

这篇文章读完只需两分钟，且通篇几乎都是链接——这本身就是重点：Derek Lowe 从 2007 年起就在重复同一套论点，如今只需引用自己即可。导火索是 Dario Amodei 在 Anthropic 计划 IPO 前发布的一段视频，他在其中宣称：“癌症、阿尔茨海默病、心脏病、精神疾病——我认为在不到十年的时间里，这些都将成为历史。”

Lowe 列出的旧账才是值得留存的部分。2003 年，FDA 局长立志在 2015 年前“消除癌症带来的痛苦与死亡”。2015 年，Fred Hutchinson 癌症研究所所长表示，“十年内为大多数（即便不是全部）人类癌症找到治愈方法和疗法，其实是很有可能的”。2016 年，Microsoft 宣称要在五到十年内治愈癌症。Demis Hassabis 在 2025 年也遭到了同样的翻旧账。这些预言背后无一不站着一轮融资周期，而且无一不悄然过期作废。

最值得摘录的是文末那句：“别再空谈我们将在多少年内治愈癌症和其他一切疾病了……多花点时间真刀真枪地去做。我明白这没那么有趣，既抢不到头条，也抬不高即将到来的 IPO 估值。”评论区最高赞的补充来自顶部的结核病类比——廉价且有效的结核病疗法我们已经拥有了 70 年，但去年仍有 110 万人死于该病，因为瓶颈在于落地交付而非药物发现，而交付环节并不是你在数据中心里靠 RLHF 就能优化出可验证结果的事情。

评论区里的反驳看似有力，实则经不起推敲：有人认为 Lowe 只是对时间表过于苛刻的牢骚客，而这一波浪潮有所不同，因为模型能够搜索假设空间。或许吧。但做出“十年承诺”的那群人，恰恰就是需要在路演期间稳住股价的人；而反驳这一承诺的人，即便判断失误也没有任何经济利益可图。

## 一位亲手实施者的视角：解读 NSA 后量子公告 — 1,107 点

**1,107 点** · 317 条评论 · [words.filippo.io](https://words.filippo.io/nsa-advisory/) · [HN 讨论](https://news.ycombinator.com/item?id=50734452)

Filippo Valsorda 以一线运维实施者的眼光精读了这份七页的公告，得出了最核心的结论：这并不是一份笼统警告“量子计算即将到来”的文件，而是一份要求“弃用 256 位椭圆曲线”的文件。他特别指出其中一行——清点所有“未获 CNSA 2.0 或 CNSA 1.0 批准的算法（例如 DSA、P-384 或 P-521 以外的椭圆曲线……）”——并指出按排除法，P-256、X25519、Curve25519 和 Ed25519 均在其列，而 RSA 根本没有被点名说成已遭攻破。

他的第二层解读是，同一句话也说明 ML-DSA 和 ML-KEM 目前是安全的：公告通篇的主旨是“PQC”而非被降格到脚注里的“CNSA 2.0”，意味着官方对格密码本身并无新的担忧。考虑到这场恐慌最初正是由一篇格密码论文引发的，这种反转本身就是整份公告的全部要点。他还点出了一个出人意料的政策转向：在多年来一直宣称混合方案毫无必要之后，NSA 如今明确批准了 RFC 10024 下的 X25519MLKEM768 混合方案。

评论区则精准补齐了文章最薄弱的环节。一位评论者补上了 Valsorda 遗漏的截止期限——自 2027 年起，任何新的国家安全系统（National Security Systems）产品出厂时都不得再烧录基于非抗量子原语的信任根，且到 2030 年底所有系统都必须支持 PQC——这使得 RSA-3072 只能算有保质期的权宜之计，而非避风港。另一位评论者则认为这套解读有些过度巧思：获批的经典算法清单自 2016 年的 CNSSP-15 以来从未改变，NSA 从 2015 年起就一直推荐 P-384，这份文件里没有哪句话是它过去十年没说过的。这两种说法可以同时成立，而真正暴露本质的是下游所有人的反应——他们表现得仿佛这全是今天才冒出来的新消息。

## 八家公司联合签署声明 — 455 点

**455 点** · 422 条评论 · [openai.com](https://openai.com/index/joint-statement-post-quantum-cryptography/) · [HN 讨论](https://news.ycombinator.com/item?id=50740554)

全文只有三句话，没有任何数字：Amazon、Anthropic、Apple、Cloudflare、Google、Microsoft、OpenAI 与 Oracle“强烈支持该指南”，并“正致力于支持各组织和政府在全互联网范围内落实这一变革”。这就是整份文件的全部内容。

细想一下这究竟意味着什么。那些靠出售迁移服务赚钱的人——云算力、数字证书、HSM、TLS 终结、密钥管理——在一家 AI 实验室抛出论文制造迁移紧迫感六天后，联手背书了一项政府迁移指令。他们没有披露任何关于该论文的内部知情，也没有对任何日期做出承诺。署名名单本身就是信息所在：这如今是一个自带预算的产业工程，不再只是一个学术研究成果。

评论区最犀利的洞察在于：这八家签署方恰恰也是“先截获、后解密”（harvest now, decrypt later）攻击所针对的密文的最大持有者。要求把一切重新加密的强制令，本质上就是要求向签署这份声明的人采购新的基础设施。

## Cloudflare 将自身最后期限提前至 2027 年 — 661 点

**661 点** · 368 条评论 · [blog.cloudflare.com](https://blog.cloudflare.com/project-quantum-leap/) · [HN 讨论](https://news.ycombinator.com/item?id=50744609)

Cloudflare 原先承诺在 2029 年前实现全面后量子化，如今将其提前至 2027 年，并以 Project Quantum Leap 之名公布。博文罕见地给出了具体原因：目前发往 Cloudflare 的浏览器连接中已有 73% 采用了后量子加密，剩余工作集中在证书和身份认证，而其一直在推进标准化的 Merkle Tree Certificate 正是让证书侧在其体量下具备可操作性的关键。

这里有两件事值得剥离开来看。工程投入是真的，且早在恐慌出现之前就已经存在——自 2023 年起向所有客户免费开放后量子 TLS、长达十年的技术博客积累，以及实打实的开源实现。但“提速”的叙事不是：博文将时间表提前两年的理由归结为“昨天的联合声明”以及 AI 加速的研究进程。一家提前布局十年的公司，无论怎么讲故事都会显得颇有先见之明；正因如此，才更应该剥离包装叙事，只保留事实：目前达成 73%，下一步解决证书，2027 年覆盖全栈。

## WireGuard v2 与预共享密钥的逃生通道 — 977 点

**977 点** · 223 条评论 · [lists.zx2c4.com](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html) · [HN 讨论](https://news.ycombinator.com/item?id=50736464)

这是当天最实用的一篇帖子，全文只是邮件列表里的四段话。WireGuard 维护者指出，WireGuard 本身提供一个 256 位预共享密钥（PSK）选项；如果你能离线预先分发该密钥，协议的安全性就归约为破解 256 位 ChaCha20 密钥——“这是不可能发生的事”——而不再依赖任何非对称密码原语。如果无法离线分发，也可以通过已建立的隧道执行一次或多次 PQ 密钥交换，再把结果塞进 PSK 槽位里。

随后他坦承自己已经开始着手 WireGuard v2 的工作，因为“ECC 当年确实处于人机工程学的最佳甜点区，而我们不得不告别它了”，在现有的 PQ 原语之上设计出同等优雅的方案“颇具挑战（但希望并非不可能）”。他还一针见血地点出了“PQ”在这轮讨论中悄然演变出的实际含义：“尚未被 AI 攻破的密码原语。”

这句话是整周发表的所有言论中最坦诚的一句，连那份官方公告本身也不例外。标准里的每一个 PQ 算法，本质上都是在赌格问题能够守住防线。而引发这场风波的论文，并没有证明它们守不住。

## OpenSSH 自 2022 年起便已就绪 — 271 点

**271 点** · 31 条评论 · [openssh.org](https://www.openssh.org/pq.html) · [HN 讨论](https://news.ycombinator.com/item?id=50734745)

OpenSSH 项目的后量子页面提醒人们，这一问题中“密钥交换”的半壁江山早在数年前就已解决并设为默认配置：2022 年 4 月发布的 9.0 引入了 sntrup761x25519，9.9 加入了 mlkem768x25519-sha256 并在 2025 年 4 月的 10.0 中设为默认选项。从 10.1 起，任何未协商 PQ 方案的连接都会打印关于“先存储、后解密”（store-now-decrypt-later）的警告。

真正缺失的是身份认证，而这才是硬骨头——评论区给出了具体的卡点：`ssh-mldsa44-ed25519` 密钥在当前 OpenSSH 中已经可用，但 GitHub 尚未接受该密钥类型。因此一线运维的实际路径是：升级服务端、升级客户端、生成新密钥，然后发现你要推送代码的每一家服务都不收这种密钥。这才是真实迁移的模样，而眼下它正沿着一份刚被公告强行缩短的时间表推进。

## Anthropic 自家论文称该攻击仍属“银河级” — 313 点

**313 点** · 163 条评论 · [github.com](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf) · [HN 讨论](https://news.ycombinator.com/item?id=50707904)

所有人都在热议的那篇论文终于以本尊名字登上了首页，其摘要的措辞远比外界报道审慎得多。论文给出了针对若干格问题的准多项式时间量子算法，包括“对于 2 的幂次分圆环上具有多对数秩（polylogarithmic rank）的模格”，可求解 SVP、SIVP 和 CVP 的近似问题，针对带有短秘密值与短误差的随机搜索 Module-LWE“在合适的多项式规模模数下”的求解，以及对 NTRU 的一种密度攻击。

紧接着就是那句无人引用的原话：“这些算法属于银河级算法（galactic）：其运行时间界限仅在渐近意义上成立，且这些算法对 ML-KEM 和 ML-DSA 的参数集并不实用。”

仔细看那些限定词。多对数模秩并不是 ML-KEM 实际采用的参数秩。渐近界限也不是算力成本估算。“对参数集并不实用”则是作者在直接告诉你过去一周的各路评论究竟一笔带过了什么。这项结果确实颇具研究价值——它打击的是 ML-KEM 所依赖的代数结构，而不只是一般的格——但按作者自己的描述，它同样远称不上攻破。这两个事实完全可以放进同一句话里，可几乎没人写出这句话。

## Dwarkesh 提议设立必须公开发布的等待期 — 839 点

**839 点** · 547 条评论 · [dwarkesh.com](https://www.dwarkesh.com/p/no-internal-external-gap) · [HN 讨论](https://news.ycombinator.com/item?id=50735572)

Amodei 在讨论节奏控制的文章中提议，实验室在使用新模型训练下一代模型之前应设置 60 至 90 天的等待期。Dwarkesh Patel 对此提出修正：在此窗口期内，该模型必须对外公开发布，且在对外开放至少满 90 天之前，不得用于构建其继任模型。

这一论证十分严密。如果你的对齐与监控机制脆弱到连让公众接触模型都不敢，那就更不可能放心让它在你的数据中心内部推动智能爆炸——他的比喻是，这好比觉得比特犬去公园太危险，于是把它单独留在家里陪婴儿。公开发布前必须解决的失效模式，只是你信任模型去构建下一代前必须解决问题的子集；而且第二种失效模式严格更糟，因为继任模型不仅能做当前模型能做的一切，还会更强。

评论区的讨论质量远胜常规的派系口水战。有人拎出了一句真正值得警惕的话：应当把实验室看作“顺便在途中服务用户的 RSI 公司”，总有一天服务用户会变得不再必要。另一人指出了背后的激励算术——据报道 API 毛利率高达 80-90%，意味着实验室可以用成本价自用自家模型——因此“发布与否”实则是围绕谁能垄断唯一副本的政策博弈。第三人则指出，对外发布流程既繁琐又伴随法律责任，这恰恰说明它永远不可能靠实验室自觉自愿地发生。

## NVIDIA 正把数据中心送入太空轨道 — 551 点

**551 点** · 1,608 条评论 · [nextplatform.com](https://www.nextplatform.com/compute/2026/12/02/nvidia-partners-with-spacex-to-launch-datacenters-into-space/5313880) · [HN 讨论](https://news.ycombinator.com/item?id=50730556)

在 GTC DC 大会上，NVIDIA 展示了与 SpaceX 合作打造的 Kyber Galaxy：一台精简版 Vera Rubin 机架，体积约为标准 NVL72 的三分之一，在相同算力密度下容纳 72 颗 Rubin GPU 和 32 颗 Vera CPU，缩减体积的理由是“发射经济性”。Ian Buck 的卖点是无限的太阳能、无限的扩展空间，而且就紧挨着已经在采集数据的卫星。

评论区只用一条回复就拆穿了这套叙事。在太空中只能依靠辐射散热。要在 40°C 下维持 1 GW 算力的散热，在发射率 0.9 且无遮挡朝向深空的条件下，大约需要 2.04 km² 的散热器面积，再加上以 30% 转换效率计算的 2.45 km² 太阳能电池阵列。这就是物理规律，它可不在乎发射成本。排名第二的高赞评论援引了 FT 的报道，称贷款方正试图阻止 SpaceX 将价值 400 亿美元的芯片发射入轨——这说明融资才是真正的约束条件，而这场发布会正是用来打通融资的手段。

值得注意的是报道中一带而过的背景：Jensen Huang 本周正在华盛顿出席三场国会听证会，议题涉及中国间谍、流向中国的 GPU，以及总统在其重返 CEO 一职中所扮演的角色。太空数据中心，本质上是一家眼下正面临政治麻烦的公司，在距离国会山两英里的一场大会上讲给外界听的故事。

## 干了 17 年自由职业，两个月内戛然而止 — 609 点

**609 点** · 498 条评论 · [marcarea.com](https://marcarea.com/weblog/2026/11/04/ai-and-me) · [HN 讨论](https://news.ycombinator.com/item?id=50732864)

一位从业 17 年的 Web 开发者表示，这门生意已经难以为继：客户花几美元买 token 就能得到更好的结果，而“只要 token 还这么便宜”，自己就没什么可卖的了。唯一剩下的工作是管理编程 Agent，他称之为微观管理而非真正的管理，因为你必须通读它们生成的每一行产物。等哪天这变成真正的管理时，也就意味着编程本身已经被彻底解决了。

留意一下日期。这篇文章写于 11 月 4 日，花了一个月才登上首页——与那篇癌症论文讨论帖的滞后时间如出一辙，这本身就说明了现实中的转型推进速度与舆论热议速度之间的落差。

评论区阵营分明，而反对意见比原文更有含金量。好几个人指出，这类活计早在 2017 年就已经被 Squarespace、WordPress 主题和无代码工具蚕食殆尽；客户从来都不是为 TypeScript 代码本身买单，他们付钱买的是“系统出事时有个人能出来扛责任”。一位在职自由职业者表示，自己的项目排期毫无变化。评论区最有价值的概括是：别人付钱给我们，是让我们替他们操心，从而他们自己可以不用操心——这一点尚未被自动化。真正被自动化的，只是过去一直用来充当开票借口的那部分工作。

## 开源权重到底落后多远？按这一口径只差三个月 — 352 点

**352 点** · 290 条评论 · [sebastianraschka.com](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) · [HN 讨论](https://news.ycombinator.com/item?id=50748168)

Raschka 使用 Artificial Analysis Progress Index v1 绘制了从 2024 年 5 月至今开源权重模型的落后曲线。他选对了度量工具，因为常规的 Intelligence Index 会在版本迭代中更换评测集，导致时间序列断裂。具体测算方法是：针对每一个开源发布，找出最早出现同等分数的公开闭源模型，然后计算两者之间的时间差。

在各自发布时，Llama 3.1 405B 落后 71 天，DeepSeek-R1 落后 130 天，Kimi K3 落后 95 天，Amazon Ergo 落后 175 天。如今 Claude Fable 5.2 以 368 分领跑；Kimi K3.1 Pro 为 337 分，相当于 93 天前的前沿水平；Ergo 为 323 分，相当于 177 天前的前沿水平。也就是说，中国领先的开源权重模型大约落后三个月，美国的开源权重模型大约落后六个月。

文章里提了一个前提条件，但评论区普遍忽略了：闭源实验室可能在公开前很久就已经在内部跑出了这些分数，因此这组数据衡量的是“发布滞后”，而非“能力滞后”。评论区更切中要害的观点是，多年来闭源实验室一直在反向吸收开源界的成果——GRPO 就出自 DeepSeek-R1 论文，如今已成行业标配——而且对绝大多数实际工作而言，三个月前的模型完全够用。一位评论者提到，在开启缓存的 DeepSeek 接口上，每美元可以跑 100M 个 token。所谓前沿模型只是营销品类；真正好用的模型往往落后它一年，且几乎免费。

## MiniMax M4 与 Prelude 9B：一个已发布，一个“即将发布” — 325 点

**325 点** · 108 条评论 · [github.com](https://github.com/MiniMax-AI/MiniMax-M4) · [HN 讨论](https://news.ycombinator.com/item?id=50747624)

MiniMax 的 M4 总参数量为 2.74T，激活参数量为 66B，支持 1M token 上下文与原生多模态，采用名为 MSA2 的稀疏注意力变体，并支持将 KV cache 卸载到 SSD——这是针对 HBM 内存墙给出的真方案，而不只是跑分 PPT。其吞吐量数据对标的是 Ascend 950DT 硬件而非 NVIDIA，这对追踪中国本土技术栈的人来说相当耐人寻味。而在 README 顶部不起眼的位置写着一句：“We will release the weights soon.”

在这条 325 点的讨论帖下，高赞第一条评论瞄准的就是那个词：没有放出权重的公告算不上开源模型，汇总应当如实记账——一份论文外加一张空头支票。先记在账本上，日后再来复核。

另一边的发布倒是实打实的。

**484 点** · 114 条评论 · [openeurollm.eu](https://openeurollm.eu/blog/prelude-announcement) · [HN 讨论](https://news.ycombinator.com/item?id=50749376)

Prelude 9B 是 OpenEuroLLM 联盟推出的首个模型：纯文本稠密模型，采用 Qwen 3 架构，在 Leonardo 超级计算机的 1,024 颗 GPU 上基于横跨 35 种语言的约 10 万亿 token 完成训练，采用 Apache 2.0 协议开源，且将基础模型、退火前及退火后检查点、训练数据、配置文件、W&B 日志和评测面板悉数公开。它交付时未经对齐也未做内容过滤，并在模型卡中明确说明——这才是发布基座模型的正确姿势。唯一的坦诚短板写在配比数字里：训练 token 中 80% 是英语、数学和代码，因此所谓“35 种语言”只是覆盖面上的宣称，而非能力上的保证。

## Bayer 的“救蜂行动”完美达成了受雇目标 — 445 点

**445 点** · 140 条评论 · [grilled.media](https://www.grilled.media/feed-a-bee/) · [HN 讨论](https://news.ycombinator.com/item?id=50746447)

两份公关奖项申报文件揭示了“Feed a Bee”项目的真实目的。2012 年至 2019 年间，Bayer 及其合作的公关公司——Porter Novelli、BBDO 和 Mastermind Marketing——发起了一项公众活动，号召人们承诺种花，并配套推出研究者资助、校园活动和亲子博主推广；与此同时，该公司及其行业协会则在多个州游说反对限制杀虫剂。公关顾问在申报材料中亲口写下了项目目标：维护 Bayer 的“运营许可”、“对抗反农业立法”，以及“拉拢并消解”批评者。仅 2015 年一年，该活动就报告获得了 870 万次社交平台曝光。

其运作机制值得精准拆解，因为它靠的根本不是说服。蜜蜂本质上是人工饲养的家畜——蜂群数量比以往任何时候都多，毫无灭绝风险——因此一场大张旗鼓“拯救蜜蜂”的活动，巧妙地将公众视线从本土野生传粉昆虫身上引开，也引开了针对新烟碱类杀虫剂的实证研究，而同一批公关顾问正把这些研究斥为伪科学。英国已于 2018 年禁止在户外使用新烟碱类杀虫剂；美国如今却在放宽杀虫剂监管规定，而与此同时养蜂人报告称一个冬季就损失了超过一半的蜂群。

评论区最切中要害的一条意见指出了真正有效的惩戒方式：直接点名这些公关公司，并将此类营销活动定性为商业言论——在第一修正案框架下，商业言论受到的保护远弱于它所伪装的政治言论。

## 剥开标题党看劳动收入占比 — 355 点

**355 点** · 351 条评论 · [wsj.com](https://www.wsj.com/economy/jobs/american-workers-gross-domestic-income-73176236) · [HN 讨论](https://news.ycombinator.com/item?id=50745275)

WSJ 的标题宣称劳动者在国内总收入中的占比已跌破 50%。评论区给出的数字让这件事变得具备可讨论性：二十年前是 53.1%，如今是 49.6%。这确实是一次真实下降，但远非断崖式暴跌。同期企业利润占比从大约 11% 升至 13%，而且其中一部分属于会计口径变化——企业组织形式向 S 型公司（S-corporations）转移，使得原本实质上是劳动报酬的收入在账面上被重分类为企业利润。

在这二十年间，实际产出增长了约 50%，这意味着雇员总报酬实际上仍然增长了约 40%。所有人都在变富，只是资产所有者变富得更快。这与新闻标题渲染的故事截然不同，却是唯一贴合数据的故事。

也正因如此，真正值得追问的不是总比例，而是比例内部的分布结构。如果收入最高的 10% 人群拿走了绝大部分的薪酬增长，那么宏观总占比几乎不会出现剧烈波动，但普通人的切身感受却会天差地别。评论区有人追问寻租行为在 GDP 中的占比，可惜没人能给出一个靠谱的数字。

## 图解 AI 杀伤链 — 524 点

**524 点** · 392 条评论 · [ai-killchain.airwars.org](https://ai-killchain.airwars.org) · [HN 讨论](https://news.ycombinator.com/item?id=50742477)

Airwars 虚构并简化了一次 AI 辅助军事打击的全过程，拆解为六个阶段——传感器与数据、监视、情报与识别、目标选定、打击、战果评估——并在每一步附上技术说明，界定模型能做什么、不能做什么。故事是虚构的，但系统不是：该网站指出，文中描述的技术如今已被先进军队投入实战，包括在乌克兰、加沙和伊朗的行动中。

这份材料的价值在于颗粒度。每一个阶段都是错误静默放大的节点：第一阶段训练集里的一个错误标注，到了第三阶段变成高度自信的身份识别，到了第四阶段就变成打击名单上的一个名字。人类监督并不是因为有人主动取消了它才消失的；它消失是因为机器运转得太快，人类在最后期限的催逼下沦为了盖章机器。

这类文章的评论区里永远会有人跳出来辩称“人类仍在决策环路中”。该网站的回应则是结构性的——它清晰标出了人类决策点在每个阶段的具体位置，以及他们在那个瞬间究竟来得及看到什么。这才是值得展开争论的标靶，而这份文档提供了展开争论的基础。

## Agent 调度框架也需要自己的 eBPF — 273 点

**273 点** · 79 条评论 · [ut-infraai.github.io](https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/) · [HN 讨论](https://news.ycombinator.com/item?id=50740535)

来自 University of Texas 的一个研究团队指出，Agent 调度框架（harnesses）正在演变为新一代操作系统，并且重蹈了早期操作系统的覆辙：在工作负载本身更清楚最优策略的地方把策略写死。Claude Code 和 Codex 都内置了固定的上下文压缩阈值、通用的摘要提示词以及固定的推理投入度。他们提出的 `ext` 方案允许 Agent 自行编写执行策略，并在加载前先通过验证器（verifier）检查——这走的是 eBPF 模式而非 exokernel 模式，因为在调度框架里，一条存在缺陷的策略消耗的是运维方的真金白银预算，而不只是 Agent 自己的任务。

他们举的动机示例非常具体：在 100K 上下文预算下，一种压缩策略能顺利跑完构建，另一种则会失败，而模型自身恰恰掌握着做出选择所需的信息。这比“自我改进 Agent”题材下的任何空谈都更有说服力，因为它的边界由形式化校验器锁定，而不是靠玄学直觉。

显而易见的质疑是验证器本身会成为新的攻击面，原文对此也做了正面回应——策略只能访问一小组受限的可观测信号，安全属性则由运维方定义。这套防线能否扛住一个专门针对验证器进行优化的模型，目前仍是个悬而未决的问题，评论区里也没有人能给出答案。

## Steve Yegge 的软件工厂只有五个玩家 — 328 点

**328 点** · 413 条评论 · [twitter.com](https://twitter.com/Steve_Yegge/status/2127977854944288923) · [HN 讨论](https://news.ycombinator.com/item?id=50736864)

原始帖是一条不启用 JavaScript 就无法加载的 Twitter 串，因此直接看评论区即可。Yegge 在折腾了一年之后宣称他的 Agent 工厂终于运转顺畅了，但评论区扒出来的细节才真正说明问题：那些所谓的“串珠（beads）”——没完没了需要他亲自动手敲键盘处理的杂事：跑一下这个命令、建一下那个账号、轮换一下这个凭证、到那边去注册一下——以及他自己得出的结论：他已经沦为了自家 Agent 们的 IT 运维部门。

评论区的意见几乎一边倒，且论据异常扎实。软件工厂不过是瀑布模型的最新借尸还魂：其前提假定是只要把程序规格说明书写完备，具体实现就只是枯燥的体力活。但任何写过规格书的人都知道，规格书才是最难的部分，而且只要你一看到实际跑出来的代码，规格书就得跟着改。另一位评论者指出，目前工厂里干的活大多是在修补工厂自己制造出来的问题。最扎心的一句评论则是：那款游戏总共只有五到十个活跃玩家，而报道里真正拿来吹嘘的不是成品，而是生产过程。

如果替 Yegge 说句公道话——一个能在一年里造出一款平庸游戏的工厂，好歹也算是个关于吞吐量的数据点——但行业最知名的一位工程师耗费整整一年外加巨额算力额度，最后产出一个只有五个玩家的作品，这显然不是帖子标题想暗示的那种示范效应。

## Rex：一个自以为是服务器的终端 — 392 点

**392 点** · 164 条评论 · [superlogical.com](https://www.superlogical.com/updates/rex-available-to-everyone) · [HN 讨论](https://news.ycombinator.com/item?id=50749139)

在积累了近 140,000 人的候补名单并经过一个月的公测后，Rex 今天正式向所有人开放。其架构本身颇有意思：一个终端前端搭配运行在 Rex 服务器上的多路复用后端，提供原生 macOS 和 iOS 客户端，服务端支持 Linux/Windows/FreeBSD，底层通过 SSH、Unix socket 或 Tailscale 承载自定义多路复用协议。会话状态驻留在服务端，因此断网、重启或服务端更新都不会中断，任何设备都能随时从断点接管。

真正撑得起它存在价值的功能是 Activity Mode，它把正在运行的进程按“运行中”、“等待你确认”和“已完成”分类。这相当于专门针对“进程里现在混进了会阻塞等待人类输入的 Agent”这一现实而重新设计的 tmux 替代品，而现有的多路复用器均未对这种状态建模。

但来自两方面的质疑同样有理有据。绑定私有客户端的私有协议本质上是在押注单一厂商，而终端恰好又是程序员最拒绝重新学习使用习惯的软件品类。至于公告里最亮眼的那项数据——140,000 人的候补名单——它衡量的只是营销声量，而不能证明真有人愿意放弃 iTerm 和 tmux。

## 用 Go 和 COBOL 重写的 Laravel — 294 和 301 点

**294 点** · 227 条评论 · [github.com](https://github.com/laravel/go) · [HN 讨论](https://news.ycombinator.com/item?id=50733083)

Go 版本是货真价实的项目，位于官方 `laravel` 组织下：路由、中间件、会话、加密 Cookie、CSRF、签名 URL、带迁移和填充器的查询构建器、队列、校验、支持 SSR 的 Inertia，以及无需启动服务器即可运行整个应用的测试客户端——全部构建在 `net/http` 之上，因此普通的 Go 中间件依然可用。它要求 Go 1.27 和 Node 22.18，且目前的脚手架通过同级目录路径依赖框架本身，足见该项目尚处于多早期的阶段。

**301 点** · 104 条评论 · [github.com](https://github.com/pihedy/laravel-cobol) · [HN 讨论](https://news.ycombinator.com/item?id=50748433)

COBOL 版本则是一出讽刺剧，而且是更精彩的作品。它自诩为“面向雄心勃勃应用的 COBOL 框架”，页面上挂着“COBOL since 1959”、“build: batch job queued”、“mainframe ready”、“AI-first”和“understanding: optional”等徽章。它的基准测试对比表就是个段子：每秒 80 次请求对比 Laravel 的 137 次，但它给 p99 延迟（~250 ms 对比 ~700 ms）颁了奖杯，还给每个端点 188 行代码（对比 1 行）颁了奖杯。贯穿全文的核心论调一本正经地宣称：一旦代码全由 Agent 来写，编程语言本身就不再重要了，那还不如干脆选一门有 66 年历史战绩的语言。

两个项目同一天登上首页，成了首页自己给自己开的一个玩笑。Go 移植版展示的是当一个框架的品牌生命力超越其原生语言时会发生什么；COBOL 移植版展示的则是当有人察觉到这件事时会发生什么。

## Amber Eye 100 局胜 90 局 — 252 点

**252 点** · 114 条评论 · [8e9f.github.io](https://8e9f.github.io/amber_eye/) · [HN 讨论](https://news.ycombinator.com/item?id=50733552)

这是一个用于《杀戮尖塔》（Slay the Spire）战士（Ironclad）进阶 20（Ascension 20）碎心局的 AlphaZero 风格引擎：在一台桌面电脑上从零开始训练约一个月，累计对战约 1,380 万局，在 100 局测试样本中赢下 90 局，其中包括一波 19 连胜。它没有预设任何游戏机制先验知识——完全从对局结果中学习。

这个项目值得一看的原因并不在于胜率，而在于作者直言自己对深度学习所知甚少，却详尽记录了整套工程实现：环境封装、训练循环、推理服务器，以及当游戏本身是一个单机 Java 应用时，如何跑出数百万场对局。作者形容它的打法“和我见过的任何人类玩家都不太一样”，这才是真正的发现——在一个已经被主播们研究透彻十年的游戏里，一套“搜索+神经网络”循环找到了人类主流打法之外的路线。

## misa77：解压速度超越 zstd — 233 点

**233 点** · 71 条评论 · [github.com](https://github.com/welcome-to-the-sunny-side/misa77/tree/main) · [HN 讨论](https://news.ycombinator.com/item?id=50742379)

这是一个面向“一次写入、多次读取”数据的 LZ 编解码器：具备极快的单线程内存解压速度，在同等级别下压缩率可与 LZ4 和 zstd 媲美，压缩过程无论输入大小均只占用恒定内存，而作为代价则接受了较慢的压缩速度。在 Silesia 语料库上，3–6 级压缩的解码速度全面压过 LZ4，6 级在体积更小的同时解码速度约为其两倍——尽管编码速度要慢得多。

真正值得关注的工程取舍是它的安全性声明：面对损坏或恶意构造的输入，解压过程保证能够安全终止且绝不越界。对于面向归档文件、CDN 和冷存储的格式而言，这项保证的价值远胜过再多榨出 5% 的压缩率。

评论区的质疑非常在理——基准测试工具往往会美化新编解码器，单颗 CPU 上的 lzbench 数据并不能代表生产环境画像。此外，标题里宣称的“比 zstd 快 3 倍”在正文中并无支撑：正文说的是在同等压缩率下大约快 2 倍。

## 用数据看“密歇根左转” — 282 点

**282 点** · 342 条评论 · [jalopnik.com](https://www.jalopnik.com/2329199/highway-michigan-left-turn-crashes-median-u-turn/) · [HN 讨论](https://news.ycombinator.com/item?id=50719276)

这种间接左转设计——先右转汇入分隔式主干道，在中央隔离带处掉头，再重新汇入——外地司机深恶痛绝，本地人却交口称赞，背后的原因在于安全数据。FHWA 的研究发现，双向停车让行版本将致命及致伤事故降低了 54%；MDOT 给出的降幅区间则是 30–60%。理解这一数字重要性的背景是：密歇根州 30% 的交通事故发生在交叉路口，其中 58% 为正面碰撞和斜向碰撞——而这正是致命事故的主因。该设计通过彻底取消直接左转消除了冲突点，1960 年引入它是为了缓解底特律拥堵，后来保留下来则是因为事故率的显著下降。

评论区基本呈现出“密歇根本地人解释它确实有效”与“外地人吐槽它简直反人类”的对垒，这种观点与证据的分布比例倒也恰如其分。其中最有价值的补充是：该设计的代价在于占用土地和增加通行时间，而真正出问题的地方，往往是那些中央隔离带宽度不足、导致掉头不够安全的路段。

## 关于墨水屏的实话实说 — 268 点

**268 点** · 152 条评论 · [riddle.press](https://riddle.press/the-e-ink-computing-challenge/) · [HN 讨论](https://news.ycombinator.com/item?id=50705804)

一位作者手头有两篇论文要在一个月内写完，此前在装满各类效率工具和防分心插件的 MacBook 上寸步难行，随后换成了一台高刷墨水屏平板配廉价蓝牙键盘，结果两周就写完了两篇论文。他对两者差异的描述最为精辟：一块屏幕像纸张一样反射光线且采用翻页交互；另一块则是无限滚动，而且离浏览器标签页永远只有一次按键的距离。

评论区起到了很好的纠偏作用。多位 Boox Android 平板用户指出这类设备存在安全隐患——系统更新稀少、存在后台回传行为——因此千万不要在上面登录任何金融账号。有一位用户买了 Daylight 平板，直言新鲜感只持续了 20 分钟，彩色显示并非可有可无。还有人正在打造一款高刷新率且运行开放操作系统的墨水屏笔记本。而最犀利的泼冷水评论则是：如果问题出在“屏幕太多”，那再买一块屏幕简直是个冷笑话；你大可以把论文打印出来、用索引卡片，人们过去一直都是这么干的。

## GameMaker 照搬 Godot 的 AI 贡献政策 — 236 点

**236 点** · 266 条评论 · [gamemaker.io](https://gamemaker.io/en/blog/gamemaker-ai-contributions) · [HN 讨论](https://news.ycombinator.com/item?id=50729675)

GameMaker 正在向社区贡献者开放源码，并全盘采纳了 Godot 的 AI 贡献指南——这大概是该领域厂商做出的最明智决定。政策核心如下：人类是第一道也是最后一道关口，所有架构设计、规划、缺陷修复与合入审批都必须经过人类审阅；拒绝“不再手写代码”的路线，也不强制用户使用 AI 工作流。官方给出的理由直截了当——AI 工具“大幅降低了参与门槛”，使得“任何人都极易在不理解底层架构的情况下提交低质量贡献”。

评论区切中肯綮地聚焦于执行难题。一条写着“禁止低质量 AI 补丁”的规定在边界处几乎无法量化执行；真正行之有效的是 Godot 的做法，即高强度的代码审查，以及一位敢于直接关闭你 PR 的维护者。但大方向无疑是对的，而另一条路——一个开放源码的引擎被大量生成的 Pull Request 淹没——只会更糟。

## 藏在 Surrey 民宅里的笔记本农场 — 240 点

**240 点** · 229 条评论 · [cbc.ca](https://www.cbc.ca/news/canada/north-korea-remote-workers-home-raid-9.7432396) · [HN 讨论](https://news.ycombinator.com/item?id=50731512)

加拿大皇家骑警（RCMP）太平洋网络犯罪小组于 4 月 27 日取得搜查令，并于次日突袭了 Surrey 的一处联排住宅，查获了与包括 Telus 在内的多家公司关联的电脑和手机。未被起诉的住户描述了 12 名警员上门、在拘留室待了一天以及公寓被翻了个底朝天的经过。CBC 的《the Fifth Estate》栏目已调查在加拿大的朝鲜 IT 人员长达一年多，其中涉及设立虚假加拿大公司、同时渗透进私营部门和政府机构的操盘手。

整件事的关键在于其运作机制：人远在海外，笔记本电脑却摆在北美的客厅里，于是雇主的 VPN、门禁凭证和背景审查全部顺利通过，因为那台机器确实就在它宣称的地理位置上。企业现行的一切远程办公风控手段——设备认证、地理定位、IP 信誉度——都建立在“设备与人在同一地点”的假设之上。如今这个假设本身成了漏洞，而靠多弹一次 MFA 提示根本修不好它。

## Adobe 的“永久授权”被远程失效 — 233 点

**233 点** · 154 条评论 · [community.adobe.com](https://community.adobe.com/questions-9/adobe-acrobat-pro-2020-perpetual-license-won-t-active-since-today-1658778) · [HN 讨论](https://news.ycombinator.com/item?id=50747415)

Acrobat Pro 2020 永久授权突然无法激活，Adobe 客服的口径是“这些永久授权已不再受支持”，且没有任何补救方案。该版本的停止支持日期原定于 2025 年 11 月 30 日——这本是正常的产品生命周期公告——但公告中从未提及会停用用户早已买断的授权，而正是这一步把一项支持政策变成了远程关停开关。

一位手握多份授权的用户留言道出了全部真相：停用激活并不在停止支持（EOL）通知里，而且现在完全没有恢复激活的途径。这就是当初被作为“永久”来兜售的东西，而授权服务器才是这份合同里真正执行条款的一方。

评论区跑偏出的支线话题比主线更耐人寻味：一位平面设计师感慨，程序员当年可以靠自由软件建立职业生涯，而设计师却被锁死在订阅制里，他好奇 LLM API 提供商接下来是不是也要对开发者故技重施。

## Zig 重写浮点数解析 — 271 点

**271 点** · 64 条评论 · [codeberg.org](https://codeberg.org/ziglang/zig/pulls/37793) · [HN 讨论](https://news.ycombinator.com/item?id=50733624)

昨天合并的一个包含 13 次提交的 PR，将 `std.fmt` 的浮点数格式化与解析替换为源自 Russ Cox 的 research.swtch.com/fp 中的算法，并将其从 f64 扩展到了任意精度的浮点类型。实测结果：格式化速度约为 Ryu 的 2 倍，比 Eisel-Lemire 快 10–20%，与 zmij 大致持平；作者给出的理由是同一套底层原语可以同时服务于编码与解码两个方向。

真正重要的修复其实毫不炫酷：过去位宽超过 f64 的浮点数会退回到缓慢的大整数解析路径，现在不再如此了。边界情况下的绝对正确性正是这个问题的难点所在，也是人们不断重写它的原因——一个哪怕差出 1 个 ULP 的浮点数解析器，都会污染下游的每一个数值，而业界甚至专门围绕捕捉这种误差建立起了一整套测试套件生态。

## 其余上榜新报道

- **Apple 在首页挂出 Buffett 悼念页面**（[333 点](https://www.apple.com)，186 条评论）——悼念报道的第二次提交，评论区大多在争论公司首页是否适合用来做这件事。
- **Ask HN: Who is hiring?（2026 年 12 月）**（[224 点](https://news.ycombinator.com/item?id=50716606)，239 条评论）——月度例行招聘帖，依然是观察市场真实需求的最佳单一风向标。本月顶层评论的措辞比往常更加直白。
- **Fortnite 现已通过 Proton 在 Linux 上运行**（[220 点](https://twitter.com/FortniteStatus/status/2128130519758234032)，185 条评论）——Epic 官方状态账号正式确认；原文链接是一条推文，不开 JavaScript 无法加载。评论区的含金量在于反作弊机制的讨论，这正是过去八年一直阻碍此事落地的核心原因。
- **Show HN：按偏旁部件学习日语汉字**（[209 点](https://p.migdal.pl/kanly/)，82 条评论）——基于部件拆解的汉字学习工具。小巧聚焦，但实际学习者在评论区给出的反馈比网站本身更有用。
- **NSA 为何催促你抓紧时间**（[222 点](https://unmitigatedrisk.com/2026/12/why-the-nsa-wants-you-to-hurry/)，137 条评论，[HN](https://news.ycombinator.com/item?id=50739205)）——针对 Valsorda 解读的制衡视角：那份公告的真正受众是需要保障军用通信设备连续运行数十年的人，对他们而言，“加快行动”是一道采购指令，而非威胁评估。文章还点出了技术讨论帖普遍跳过的论据——如果 AI 辅助数学研究将持续在现有困难性假设中挖出弱点，那么真正的价值在于具备“在不中断服务的前提下再次更换算法”的能力。

## 仍在榜上的热门报道

今天 171 篇上榜报道中有 137 篇已被前四期汇总覆盖，其中 102 篇的分数波动不超过 9 点。冻结的榜首依然稳如磐石：NVIDIA CEO 报道停在 2,871 点，Ladybird 在 2,487 点，Buffett 在 2,102 点。打破这一格局的两条异动报道背后其实是同一现象——昨天在两小时内迅速刷屏的帖子继续产生复利增长，这才是真正首页爆款的正常轨迹，也是过去一周那些抱怨“榜单卡死了”的帖子误以为出现平台期的原因。

| 报道标题 | 上期记录 | 12月3日 |
| --- | --- | --- |
| [NSA advises immediate transition to post-quantum cryptography](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) | 1,172 (12-02) | 2,690 (+1,518) |
| [Don't Trust People Who Talk Like This](https://www.honest-broker.com/p/dont-trust-people-who-talk-like-this) | 798 (12-02) | 1,049 (+251) |
| [The bitter lesson ate your AI factory](https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/) | 325 (12-02) | 412 (+87) |
| [Warren Buffett has died](https://www.cnbc.com/2026/12/01/warren-buffett-dies-at-age-96.html) | 2,053 (12-02) | 2,102 (+49) |
| [Amazon Ergo: A fast, cost-effective open-weights model](https://www.aboutamazon.com/amazon-ergo) | 1,766 (12-02) | 1,812 (+46) |
| [The Moat Is Sinking](https://sharamp.com/personal/moat/) | 291 (12-02) | 331 (+40) |
| [Objections to "AI"](https://eugenrochko.com/robots) | 451 (12-02) | 489 (+38) |
| [CellGemma – Model built to help accelerate discovery of new cancer therapies](https://deepmind.google/models/gemma/cellgemma/) | 544 (12-02) | 574 (+30) |
| [Cryptopocalypse](https://www.argmin.net/p/cryptopocalypse) | 750 (12-02) | 774 (+24) |
| [Code-driven AI illustrations are more useful than images from image models](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/) | 439 (12-02) | 460 (+21) |
| [Advent of Code 2026](https://adventofcode.com/) | 709 (12-02) | 729 (+20) |
| [Can we stop with the vulnerability fear, uncertainty and doubt, please](https://shubs.io/can-we-stop-with-the-vulnerability-fear-uncertainty-and-doubt-please/) | 325 (12-02) | 343 (+18) |
| [Michael Caine has died](https://deadline.com/2026/12/michael-caine-dead-2-1237237066/) | 737 (12-02) | 754 (+17) |
| [Ty 1.0: Fast Python type checker and language server](https://astral.sh/blog/ty-1.0) | 706 (12-02) | 722 (+16) |
| [OpenMono: The open-source mono font](https://openmono.com/) | 348 (12-02) | 364 (+16) |
| [Finding your ISP router's credentials](https://xetera.dev/article/finding-your-isp-routers-credentials) | 277 (12-02) | 293 (+16) |
| [Get a Cable Modem Go to Jail (1999)](http://telecom.csail.mit.edu/judy-sammel.html) | 225 (11-30) | 241 (+16) |
| [Usb2shell: Root on Linux from a USB Plug-In](https://usb2shell.com/) | 360 (12-01) | 375 (+15) |
| [C++ needs to catch up](https://www.vinniefalco.com/p/c-needs-to-catch-up-and-fast) | 353 (12-02) | 368 (+15) |
| [AI is now smarter than me](https://geohot.github.io//blog/jekyll/update/2026/11/30/ai-is-smarter-than-me.html) | 262 (12-01) | 277 (+15) |
| [GTA 6 and the weaponization of copyright](https://blog.dera.page/posts/gta-6-weaponization-of-copyright/) | 335 (12-02) | 347 (+12) |
| [Banned from Google?](https://bannedfromgoogle.com/) | 979 (12-01) | 990 (+11) |
| [Goals don't work. Rely on your values](https://adam.ci/train/goals-do-not-work/) | 534 (12-02) | 545 (+11) |
| [Sudoku's Hidden Rule](https://cyrusjavan.com/posts/solving-with-uniqueness/) | 478 (12-01) | 489 (+11) |
| [ATProto's private data protocol is now in beta](https://atproto.com/blog/the-spaces-public-beta-is-now-live) | 400 (12-02) | 411 (+11) |
| [Underrated reasons to be thankful VI](https://dynomight.net/thanks-6/) | 229 (11-30) | 240 (+11) |
| [Why I can't sell you a €1 email inbox](https://www.jannis.io/why-i-cant-sell-you-a-eur1-email-inbox/) | 989 (12-01) | 999 (+10) |
| [Show HN: I made a tiny live replica of SFO](https://tinysfo.com/) | 623 (12-01) | 633 (+10) |
| [Anthropic suspended us in the busiest week of the year](https://weli.dev/blog/anthropic-suspended-us-in-the-most-critical-time-of-the-year/) | 496 (12-02) | 506 (+10) |
| [Backblaze sending the names of files on B2 to an ad tracker again](https://bsky.app/profile/simon.overgrown.garden/post/3n2wkmsxzik2b) | 364 (12-02) | 374 (+10) |
| [Behringer shuts down its German development center after 37 years](https://synthanatomy.com/2026/11/behringer-shuts-down-its-german-development-center-after-37-years.html) | 261 (12-01) | 271 (+10) |
| [Homomorphic encrypted Llama 3.1 8B at 1.7 tokens per second](https://bel.belfortlabs.com/) | 253 (12-01) | 263 (+10) |
| [Squashfs: Fix a lot of AI issues and AI style issues](https://lkml.iu.edu/hypermail/linux/kernel/2611.2/22806.html) | 231 (12-02) | 241 (+10) |
| [Netflix turns low-fidelity media into production-grade HDR with GlowNet](https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da) | 222 (12-01) | 232 (+10) |

表中有两行值得一提。NSA 公告净增 +1,518 点是货真价实的增长，并非重复提交——同一条目 ID、同一个 URL，评论数也随之从 714 涨到 1,266，这就是典型的自然增长。另一行则反映了汇总持续遇到的老问题：CellGemma 在不同 ID 下有两条同时活跃的提交（574 点和 303 点），因此任何以 URL 为主键的统计表都会只抓取最后被提及的那一条。

## 主线脉络

**密码学新闻已经不再是关于密码学的新闻了。** 昨天，一份没有任何数字的公告还只是一篇博客文章；今天，它变成了厂商联合声明、Cloudflare 提前两年的截止期限、启动中的 WireGuard 协议重写，以及 Hacker News 的榜首热点。数学本身没有任何改变。改变的是大型机构拍板了——而一旦机构拍板，真正值得追问的问题就不再是“格问题是不是真的被攻破了”，而是“谁来为这场迁移开具账单”。这一周唯一安然无恙、未被情绪淹没的文件是那篇论文本身，它在摘要里清清楚楚写着：这些攻击仅在渐近意义上成立，对 ML-KEM 实际部署的参数并不实用。从这句话到八家公司联合声明之间的落差，就是科研与采购之间的全部距离，而这段距离在六天之内就被填平了。

**四个人讲述了同一个关于 AI 的故事的四个版本。** Amodei 在为 IPO 预热的视频里宣称，疾病将在十年内成为历史遗迹。从 2003 年起就听过无数遍这种话的 Derek Lowe 让他闭嘴干活，并指出做出承诺的人恰好就是股价指望这个承诺的人。Dwarkesh Patel 说行，那就先把模型公开发布出来，再用它训练下一代——而这是实验室在不放弃自己所谓“安全护城河”的前提下无法答应的要求。最后，一位从业 17 年的开发者表示自己的生意已经没了，因为客户现在花几个 token 的钱就能自己搞定。四种说法，同一个行业，对于 AI 究竟为何而存在却没有任何共识。其中最先接受现实检验的将会是那位自由职业者，因为只有他的账本上连着实实在在的损益表。

**在所有喧嚣之下，真正的工程推进从未停歇。** 基于验证器护航的 Agent 调度策略层。被重构为服务端架构的终端。同等压缩率下解码快 2 倍的压缩器。重写以实现 128 位精度下既快又准的 Zig 浮点数解析器。用于卡牌游戏的 AlphaZero 复刻引擎。移植到 Go 的 Laravel，以及用 COBOL 写就的讽刺版 Laravel——它对当下软件行业现状的针砭比任何长篇大论都要犀利。这些工作不需要任何宏大宣言，但一年之后它们依然会有价值——这大致与本周“高调官宣与实际交付”的比例恰成反比。
