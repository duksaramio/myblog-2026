---
title: "Hacker News 首页精选 — 2026年12月10日"
pubDate: 2026-12-10
description: "一位维护者在自行对账时发现，GitHub 长期以来只向他支付一次性捐赠金额的 6%；而当天榜单其余篇幅则都在争论究竟谁有资格掌握密钥。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

在太平洋标准时间 13:00 时，排名前 500 的条目中有 165 条突破了 200 点。其中 124 条曾出现在最近四期汇总中。按 URL 计有 41 条为新面孔，但这 41 条里有两条属于最近四篇文章已经讨论过的后续跟进——此前顺带提及的 Soghoian 文章，以及关于 LibreOffice 数据的第二次提交——因此真正的新条目为 39 条。

榜首位置几乎没有变动。NSA 公告在五天后仍以 2,783 点居首，Amazon Ergo 位于 1,839 点。但第二名换了新面孔：一位维护者撰文披露 GitHub 对一笔 $1,000 的捐赠只支付了 $60，该文在一天内冲上 2,697 点并引发 732 条评论。其下方攀升最快的是各类争论而非产品——Theta 从 400 升至 595，关于 AI 高管的 Ask HN 从 682 升至 836，Solitaire 从 426 升至 548。

今天有三条报道讲的是同一个主题：有人在事后才发现，自己信任的系统暗地里在做另一件事。GitHub 的付款公式。默认 IIS 站点上出厂即启用的 .NET 运行时。一家备份服务商的文件浏览器把文件名装进 base64 数据块里发往 LinkedIn。这三起问题没有一起是由厂商自己发现的。

## GitHub Sponsors 对 $1,000 捐赠收取了 $1,000 手续费 — 2,697 点

**2,697 点** · 732 条评论 · [hyperknot.com](https://hyperknot.com/blog/github-sponsors-fee-bug/) · [HN 讨论](https://news.ycombinator.com/item?id=50837118)

Hyperknot 运营着 OpenFreeMap——每月独立访客 2.19 亿，月流量 2 PB，完全依靠 GitHub Sponsors 资助，月入约 €1,100。上线五个月后，捐款已足以覆盖服务器成本。随后他注意到，GitHub 发来的“您收到一笔一次性赞助”邮件从未真正变成到账资金。

算术本身就说明了一切。一笔来自机构账户的 $1,000 一次性捐赠只支付了 $60。GitHub 对机构账户收取的手续费率是 6%。$100 的捐赠只付了 $6。$50 的捐赠只付了 $3。系统实际打款的金额恰好是手续费本身，而不是捐赠额减去手续费。他导出了全部交易记录：每一笔机构一次性捐赠都精确只付了 6%，而每一笔个人捐赠——手续费率为 0%——则分文未付，因为无论基数是多少，按这个公式算出来的 0% 都是零。

GitHub 在评论区露面并给出了标准回应：受影响的维护者不到 20 位，总金额低于 $20k，修复正在推进中。即便按字面信以为真，这起事件依然很有启发性。这个漏洞不过是付款公式里的一个符号错误，却潜伏了两年之久，原因在于双方没有任何一方在做对账。GitHub 的账本将交易标记为已结算。维护者联系赞助者的唯一渠道是从通知邮件里抓取出来的公开致谢邮箱，因为平台本身不提供向捐赠者发消息的功能。最终揪出这个错误的，只是一个自己动手记账的个人——今天披露的那起 .NET 漏洞和 Backblaze 追踪像素事件也是如此。

一位德国评论者的观点最为尖锐：换作银行干出这种事，早就会收到 BaFin 的问询，而后者有权将其关停。捐赠平台则处于这道监管防线之外。教训并不在于“去审计 GitHub”，而在于一个既无对账要求、又无监管约束的支付产品，迟早会以一种只有最不轻信它的用户才能发现的方式出错。

## 两位密码学家就如何解读 NSA 清单产生分歧 — 1,260 点

**1,260 点** · 523 条评论 · [soghoian.net](https://soghoian.net/blog/internet-needs-new-locks/) · [HN 讨论](https://news.ycombinator.com/item?id=50826306)

**1,157 点** · 332 条评论 · [words.filippo.io](https://words.filippo.io/nsa-advisory/) · [HN 讨论](https://news.ycombinator.com/item?id=50734452)

Chris Soghoian 的文章关注的是清单背后的体制问题，而非数学细节。NSA 的批准清单目前仅保留 384 位及以上的椭圆曲线；Mozilla 表示其了解到针对至少一种广泛部署的公钥体制已出现重大攻击进展；Chrome 也将于 2027 年 3 月 15 日起停止信任基于 P-256 的证书。Soghoian 的核心论点指向机构信任：那个在 Logjam 漏洞期间保持沉默、并曾主导 Dual_EC_DRBG 行动的机构，如今却成了整个互联网该用什么替换现有密码体制的主要建议来源；它给出的建议更像是暗示而非研究结论，而且据报道正试图将底层研究隐匿于公众视野之外。他引用的《纽约时报》报道称，Anthropic 研究人员估算该攻击的成本在数亿至数十亿美元之间。

Filippo Valsorda 解读了同一份公告，却对“该怎么做”得出了截然相反的结论。他的文章面向需要交付实际产品的人，逐条拆解了公告内容：256 位曲线——P-256 以及 Curve25519/X25519/Ed25519——很可能已被攻破，或远比此前设想的脆弱；3072 位 RSA 和 P-384 只是窗口期正在迅速缩小的过渡方案；ML-DSA 和 ML-KEM 目前安全可靠，迁移工作已刻不容缓，其中包括他所称刚刚从“以后再说”变成“立刻推进”的后量子*身份认证*。格密码本身未见新的担忧。

评论区一如既往地展开了核查。一位评论者翻查历史记录后指出，NSA 自 2015 年起便在 CNSSP-15 中推荐 384 位曲线，推荐 RSA-3k 也已有十年之久——清单本身并未改变，因此建立在“清单发生变化”之上的分析不过是在占卜茶叶末。另一位运维工程师则指出了两篇文章都没能解决的现实难题：你今天就可以为 TLS 密钥交换配置 X25519MLKEM768，但 Let's Encrypt 并不提供后量子认证，市面上也没有任何商用硬件 SSH 密钥支持 ML-DSA 或混合方案。这并不是密码学本身的分歧，而是关于瓶颈究竟在于“信任”还是“采购落地”的分歧，而两位作者在各自的那一半命题上都说得没错。

## 诉讼文件称 Dario Amodei 曾批准从 LibGen 种子下载 500 万本图书 — 1,115 点

**1,115 点** · 639 条评论 · [twitter.com](https://twitter.com/i/trending/2130681329087906197) · [HN 讨论](https://news.ycombinator.com/item?id=50826766)

原帖提交的链接指向一个毫无用处的 Twitter 趋势页面，但评论区给出了真正的法律文书：12 月 4 日提交的 *Concord Music Group et al. v. Anthropic, Dario Amodei and Benjamin Mann* 案第三次修订诉状，镜像位于 torrentfreak.com/images/concord-anthropic-tac.pdf。应当看诉状正文，而不是标题。

诉状附带证词引述指控称：Anthropic 创始人曾使用 BitTorrent 从 LibGen 及其镜像站 PiLiMi 下载数据，并且——这正是高管个人而非仅仅公司成为被告的原因——Amodei “亲自讨论、指示并授权”了种子下载行为，近期披露的证据显示他曾“筹划并参与”其中。第 74 段记载，Amodei 曾向 OpenAI 同事分享过一条维基百科词条，其中写明 LibGen 收录了“超过 270 万本图书和 5800 万份科学期刊文件”，而该词条紧邻的上一段便说明了该文库的非法性质。具名原告是多家音乐出版商——Concord、Universal、ABKCO——因歌词版权提起诉讼，附件 A 中列有 714 部作品。标题里的“500 万本图书”出自 *Bartz* 案卷宗，而非本案诉状。

评论区最精准的纠偏在于时间线：这些行为发生在 Amodei 还在 OpenAI 任职期间，因此称其为“Anthropic CEO”在时间上错位了大约四年。评论区最糟糕的论调则认为这是一场版权制度改革之争。在法律层面上并非如此。*Bartz* 案早已确立，基于合法获取的图书进行模型训练属于合理使用（fair use）。本案指控的核心在于“获取方式”——而这份诉状的写法，正是用被告自己的话在第 74 段彻底堵死了“我们当时不知道 LibGen 是什么”的辩护退路。

## Cloudflare 被迫将 1.1.1.1 撤出比利时 — 972 点

**972 点** · 595 条评论 · [blog.cloudflare.com](https://blog.cloudflare.com/1111-withdrawal-from-belgium/) · [HN 讨论](https://news.ycombinator.com/item?id=50836021)

1 月 2 日起，Cloudflare 将停止通过 1.1.1.1 响应来自比利时 IP 地址的 DNS 查询。该裁定由布鲁塞尔法语商业法院应 DAZN 与 The 12th Player 两家版权方的请求作出，共同指向 Cloudflare、Google 与 Cisco，不合规的罚金高达每日 €100,000。Cloudflare 正在上诉，但预计在临时救济阶段仍会败诉。

该公司的理由值得细读而非一笔带过：按司法辖区对公共解析器进行过滤，意味着必须构建一套带地理围栏的审查设备，并接入由版权方维护的封锁清单；一旦建成，全欧洲其他法院都会蜂拥效仿。Quad9 此前宁可退出法国市场也不愿照办。最终结果是用户失去了这个解析器。

真正会随之瘫痪的，是那些无人运维的长尾设备。路由器、温控器和传感器出厂时往往硬编码了 1.1.1.1；设备主人既没有地方可改设置，也不记得曾配置过它。这些设备不会大张旗鼓地报错，只会表现为“断网了”，而排查故障的人根本不会想到去检查家里温控器用的到底是哪个 DNS 解析器。有评论者一针见血地指出了 DNS 级封锁的本质——因为信件内容而惩罚邮政服务——但更深层的问题在于，版权执法找到了一层协议栈，在这一层造成的附带损害对执法机制本身而言是完全不可见的。

## 丹麦非营利 Facebook 替代品两天完成两年用户目标 — 806 点

**806 点** · 359 条评论 · [maccus.fr](https://maccus.fr/en/theta-danish-social-network/) · [HN 讨论](https://news.ycombinator.com/item?id=50836606)

Theta 是一家采用合作社模式运营的丹麦社交网络，以群组为核心，由八家丹麦基金会出资、Os & Data 负责运营。该平台于 12 月 6 日开启公测。据 Ritzau 报道，截至 12 月 8 日上午用户数已达 86,000；Os & Data 次日向法新社表示已达 98,000。其此前设定的目标是在 2028 年底前达到 50,000 名用户和 500 个由志愿者运营的群组。

这里有个容易让扫读榜单的人混淆的巧合：今天页面上还有另一条同样叫 Theta 的报道，那是一个在潜空间中编辑神经网络权重的模型。两个项目完全不同，来自不同国家，毫无关联。

评论区的质疑很有价值，因为言之有物而非条件反射式的唱衰。一位曾搭建过类似平台的评论者指出，靠捐赠维持的社交网络往往在上线初期迎来一波峰值，随后便面对一条持平的固定成本曲线，两者的走势并不匹配。另一位评论者则点出了决定成败的关键区别：丹麦人之所以离不开 Facebook，并不是因为它的功能，而是因为当地足球俱乐部、学校家长群和童子军全都在上面。正因如此，以群组为先是一个正确的赌注——六个月后真正重要的指标不是 98,000 个注册账号，而是其中有多少群组停止了在两个平台上同步发同一条消息。

## 奥克兰在教室安装空气净化器后，学生缺勤率下降 — 722 点

**722 点** · 342 条评论 · [oaklandside.org](https://oaklandside.org/2026/12/04/after-oakland-installed-classroom-air-purifiers-kids-missed-less-school/) · [HN 讨论](https://news.ycombinator.com/item?id=50828982)

2025 年 1 月至 2 月在奥克兰两所学校开展的一项研究显示，在教室和公共区域安装空气净化器后，空气中的细菌数量和因病缺勤率均有所下降。此后，该学区已为每一间学前班教室、特殊教育教室、校医室和行政主办公室配齐了净化设备。

有两个合理的保留意见：试点仅涵盖两所学校，且硬件由学区已有合作关系的公司 Protect/ED 提供——这是一份学区内部汇报，而非经过同行评审的临床试验，汇报人也受雇于该学区。但效应量本身就说明了问题：大到足以改变学校拨款公式的缺勤率降幅，绝非小样本偶然波动所能产生，且其作用机制实在算不上光鲜，也没有造假的动机。

评论区是最精彩的部分，因为其中一半人早就知道这一点。空气传播在 2021 年曾是盖棺定论的科学共识，却在体制惯性下被悄悄搁置了。另一派评论者则指向 CO2——教室里的二氧化碳浓度随着一天授课推移不断累积，学生的认知表现随之波动，却无人监测。坦诚的总结是：我们在 2020 年做了一场全球性实验，认清了空气处理本就是公共卫生基础设施，随后便半途而废，只因往每间教室摆一台净化器背后既没有手握游说预算的供应商，也没有可供剪彩的政绩工程。

## 随着欧洲对美国科技产生戒心，LibreOffice 下载量与捐赠额激增 — 635 点

**635 点** · 270 条评论 · [theregister.com](https://www.theregister.com/software/2026/12/08/libreoffice-downloads-and-donations-surge-as-europe-grows-wary-of-us-tech/5315394) · [HN 讨论](https://news.ycombinator.com/item?id=50827884)

这与上一期汇总中收录的 Document Foundation 官方博客文章（当时 351 点）属同一则新闻，本次是 The Register 基于同一组数据的转述被重新提交——因此应将这 635 点视为第二批受众的关注，而非第二个独立数据点。具体数据为：7 月和 8 月每月下载量约为 400 万次，9 月 450 万次，10 月 550 万次，11 月接近 600 万次。环比增长超过 45%。

Italo Vignoli 的定性值得记住：“四十年的错误”让西方数字基础设施落入少数几家美国公司手中，如今到了集中买单的时刻。The Register 的解读更为直白——关税威胁与反复无常的政策不利于商业稳定，欧洲采购官员如今正在把迁移成本与被“断供”的风险放在同一张账本上权衡。

下载并不等于迁移，下载只是成本最低的意向信号。但捐赠额随之同步走高则是另一回事，这一证据表明大家并不只是出于好奇。不过，下个季度真正值得关注的数字依然不是下载量，而是是否有大型公共部门机构公布已完成的迁移案例——毕竟迄今为止，欧洲每一项“数字主权”计划产出的都只是新闻通稿，而非实际落地案例。

## Olo — 一套传承 BeOS 精神的完整 Linux 桌面环境 — 575 点

**575 点** · 288 条评论 · [olo-desktop.com](https://olo-desktop.com/) · [HN 讨论](https://news.ycombinator.com/item?id=50829167)

基于同一套共享开发套件用 Rust 编写的 Wayland 窗口服务器及 24 款原生应用，面向 x86_64 架构的 Fedora 44 和 45，采用 MIT 许可证，可与 GNOME 共存安装且互不干扰。每个窗口左上角带有标签页、窗口内置菜单栏、Deskbar、每个工作区提供七种平铺布局，以及空间化文件管理器——这是对 BeOS 窗口模型的全面重建。

宣传文案里有一句话足以让不少读者直接关掉标签页：“每个窗口都可由 AI 智能体直接读取。”但在这句话背后，才是真正关键的设计。Agent Armada 维护着一组由 Claude Code、Codex、Antigravity 和 Pi 会话构成的持久化集群，支持经校验的断点恢复和共享存储库（vault），命令面板则由一个在用户自身操作选择上本地训练的小模型进行排序。作者也在评论区补充了官网没写明的情况：这正是他自己的主力日常桌面，肯定存在 Bug，而且“每当遇到问题，我就让我的智能体去修复或加功能”。

真正的新闻点就在那句话里。桌面环境——包括窗口服务器、文件管理器、终端、文本编辑器，堪称软件领域集成度最高的门类——竟由一个人借助智能体劳动力构建完成，且交付水准足以在一向对 UI 极为挑剔的受众手中拿下 575 点。评论者吐槽官网文案充满“Claude 味”，说得没错，那段文字读起来确实像是生成的，大概率也真是如此。但能够把整套系统做出来本身，就是最有力的论据。

## Qwen-SVG — 543 点

**543 点** · 80 条评论 · [github.com](https://github.com/QwenLM/Qwen-SVG) · [HN 讨论](https://news.ycombinator.com/item?id=50837516)

Qwen 团队推出了一款专门用于生成 SVG 而非光栅图像的专用模型。评论区解释了为什么这件事比听起来更有意思：SVG 属于代码输出，因此擅长生成 SVG 的模型，意味着它能画出可编辑、可无损缩放、且可做 diff 对比的图形——并且产出结果不会带有那种让人一眼就能看穿的扩散模型纹理。

背景源于 HN 上一个流传已久的内部梗，后来演变成了非正式基准测试。去年有人让模型画“骑自行车的 3D ASCII 鹈鹕”，这种考法迅速传开，如今甚至形成了一个专门拿模型从未专门训练过的矢量艺术去测试的副业市场。一位评论者提到，他们此前一直在对通用模型微调 SVG 生成，但“效果有限”，一直盼着有人推出专用模型。这就是他们等来的东西。

值得保留的质疑在于：专用模型同时也是能力面更窄的模型，靠人眼看“鹈鹕画得好不好”也算不上什么严谨基准。但方向本身是对的。图像生成真正有意思的前沿阵地不是照片级逼真度，而是人类可以直接编辑的输出格式——而所有还在搭建扩散模型流水线的人，都站在了这个趋势的错误一侧。

## 在 Android 上以应用形式运行 iOS 27 — 494 点

**494 点** · 169 条评论 · [github.com](https://github.com/tiann/iDroid) · [HN 讨论](https://news.ycombinator.com/item?id=50833569)

tiann/iDroid 将 iOS 打包成了一个 Android 应用。评论区里实际运行过该项目的人给出的结论是：能启动，但漏洞百出——滑动手势会被 Android 系统截走导致无法返回导航，摄像头不能用，Wi-Fi 也连不上。拿来作演示还行，离日常可用还差得远。

真正有价值的是具备技术功底的评论。这是 XNU 移植谱系中的最新一例：此前已有小米盒子跑 Apple TV、iPod Nano 跑 watchOS、Linux 用户态跑 macOS。这类项目之所以层出不穷，是因为一旦模型能够直接读懂机器码，“二进制”和“源码”之间的实质界限就消失了，而且 Darwin 内核本身就是公开的。

原帖讨论里没人提及的应用场景，或许才是真正有商业价值的那个：无需采购一整机柜苹果硬件就能进行自动化 iOS 测试。一位正在为任务管理应用开发 Android 客户端的评论者表示，在 Mac 上通过 PlayCover 运行已解密的 IPA 包是可行的，而像 iDroid 这样的方案有望彻底把 Mac 从测试环路中拿掉。那可是实打实的成本中心。“在 Pixel 上跑 iOS”只是噱头；“在通用 ARM 设备上跑 iOS CI”才是正经产品。

## 苦涩教训吞噬了你的 AI 工厂 — 455 点

**455 点** · 306 条评论 · [zmievsa.org](https://zmievsa.org/posts/the-bitter-lesson-ate-your-ai-factory/) · [HN 讨论](https://news.ycombinator.com/item?id=50727922)

Stanislav Zmiev 这篇发表于十月、如今再度翻红的文章提出一个论断：我们在模型之上搭建的每一层工作流，最终都会被下一代模型吞噬。代码补全、提示词工程、Harness 工程、规范驱动开发（spec-driven development）、循环工程、软件工厂——他把这些一一列作墓碑，并指出大多数人在它们早已不再起作用之后，还会继续沿用好几个月。

他摆出的证据让这篇文章不只是随口吐槽。Dan Luu 曾拿 26 套测试指令和几款热门测试技能（skills）去测实现 Zstd 的智能体，结果“不附带任何额外指令”超越了平均水平，而热门技能反而拉低了表现。Kun Chen 的实测显示，要求智能体做 TDD 反而会使其表现变差。在 DeepSWE 基准上，几乎裸跑的 mini-swe-agent 表现追平了 Claude Code 和 Codex CLI。

评论区最有力的反驳指出：如果你曾在受严格监管或强领域知识约束的环境中交付过任何系统，“不需要规范（specs）”简直是荒谬之谈——模型无法凭空推断出没人写下来的业务需求，而把需求写清楚本身就是工程的核心工作。第二条反驳则更有意思：国际象棋的类比其实是把双刃剑，因为事实证明，用 1997 年代的消费级硬件运行 2026 年的引擎逻辑，照样能击败卡斯帕罗夫和深蓝。进步并不全靠暴力搜索和算力堆砌，其中一部分来自算法层面的理解，而且这部分沉淀留存了下来。

## Kimi K3.1 Pro 在我们新建的网络靶场上表现与 Claude Mythos 5 相当 — 446 点

**446 点** · 152 条评论 · [aisi.gov.uk](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges) · [HN 讨论](https://news.ycombinator.com/item?id=50826435)

这份出自 AISI 的基准评测，其核心发现并不在于某一款模型本身，而在于开源权重模型的追赶差距。2026 年 10 月发布、11 月开源权重的 Kimi K3.1 Pro，在三个新建网络靶场上的表现与 2026 年 6 月发布的闭源前沿模型 Claude Mythos 5 相当。这意味着二者之间的代差仍维持在 AISI 今年 7 月估算的 4–7 个月左右，而绝对能力水位仍在持续攀升。两款模型都未能打通难度最高的那座靶场。

比跑分本身更值得关注的细节是：Kimi 没有拒绝任何一项任务。AISI 既不需要对它越狱，也不需要进行去拒答（abliterate）微调，而是直接通过 API 按原样发布版本调用。对于一个开源权重模型而言，“零拒答”并不是一项安全属性，而是明确宣告：任何下载了它的人都能直接获得同等的攻防能力。AISI 表示，这批新靶场如今内置的是加固后的真实防御体系，而非预先埋好的攻击路径，这使得本次对比比早期测试更有说服力。

评论区分化为两派：一派直接外推到“国家级黑客集群”，另一派则准确指出这只是一个大多数评论者此前都没听说过的研究所发布的内部基准。客观的解读居于两者之间。这样的数字并不能说明某个模型会攻陷一家公司；但它确实说明这项能力不再受限于 API 使用协议，而且留给政策制定者追赶的时间表，如今是由一家中国实验室的发布节奏来决定的。

## 一项旨在对前沿 AI 实施联邦监管的法案 — 418 点

**418 点** · 324 条评论 · [sarajacobs.house.gov](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf) · [HN 讨论](https://news.ycombinator.com/item?id=50833479)

这是众议员 Sara Jacobs 提出的《SAFE AI Act》讨论稿，是一份严肃的立法草案，而非公关通稿——全文 113 页，附有完整目录，各项定义也都经过了推敲。读法案一定要读定义条款，因为这类法案通常就死在定义里。

“前沿模型”定义为算力消耗达 10^26 次整数或浮点运算的模型，而且——关键在于——该阈值是*累计计算*的：原始训练加上后续任何微调、强化学习（RL）或其他修改都要算在内。通过修改前沿模型（包括微调、蒸馏、量化、剪枝或模型合并）产出的衍生模型，本身也被视为前沿模型，除非修改方能向新设立的 AI 标准与创新中心（Center for AI Standards and Innovation，简称 CAISI）证明该衍生模型没有任何能力超出风险阈值。第七编授权 CAISI 在可接受的补救方案获批前禁止发布模型权重。第 802 条规定，无论开发者尽到了何种程度的审慎义务，均须对可合理预见的第三方损害承担责任。法案每年拨款 $300M，其中 $200M 无需额外审批即可直接拨付，第二至第七编设有十年日落条款。

评论区在一点上罕见地达成了一致，而且与党派立场无关：按当前草案条文，这将直接终结美国的开源权重模型研发。衍生模型条款波及量化与模型合并，责任条款属于严格责任，权重条款实质上构成发布禁令。无论这是否属于立法初衷，这就是客观效果，评论者反复将其与完全不受此类约束的中国实验室作对比。同样值得注意的一点是：第 3 节（§3）中对“人工智能”的定义直接套用了 2023 年 OECD 的模板措辞，即能够作出“预测、建议或决策”的系统——这个范围宽泛到连电子表格都能被框进去。

## .NET Framework 漏洞允许未经身份验证的攻击者执行代码 — 332 点

**332 点** · 135 条评论 · [radar.cloudflare.com](https://radar.cloudflare.com/zero-wire/dotnet-framework-aspnet-iis-rce) · [HN 讨论](https://news.ycombinator.com/item?id=50828804)

Cloudflare 自己的分析文章被拦截页挡住无法读取正文，因此本节基于评论区整理——而且这一次，一线运维人员的讨论比厂商公告本身更有价值。漏洞位于旧版 Framework 的运行时编译流水线中，在 IIS 托管的 ASP.NET 上无需身份验证即可触发。.NET Core 以及 .NET 5 及更高版本均不受影响。

来自中招或受影响团队的两个运维细节。第一：默认的 IIS 站点出厂即默认启用 .NET Framework，因此即便团队已经把所有业务都迁到了 .NET Core，服务器上依然暴露着一个自己毫不知情的攻击面——一位评论者表示，他们收到的探测扫描正是从这里打进来的。第二：Cloudflare 页面称截至 12 月 8 日尚未发现野外利用，而英国 NCSC 当时已经掌握了活跃利用的情况；当你在权衡今晚要不要紧急打补丁时，这种信息差至关重要。

评论区更宏观的讨论指向防御的经济学。有三位不同的评论者都提到正在迁往托管服务，理由不是托管服务性能更好，而是“我可以把问责责任转嫁给他们”。这是一个真实的信号：自建基础设施的维护负担已经越过了正常团队力所能及的临界线，如今 WAF 账单比维持 24 小时值班轮转还要便宜。

## Meta 通用大脑模型：单编码器适配五类脑机设备，训练数据达 113k 小时 — 324 点

**324 点** · 206 条评论 · [github.com](https://github.com/facebookresearch/universal-brain) · [HN 讨论](https://news.ycombinator.com/item?id=50832741)

一个能够同时读取脑电图（EEG）、脑磁图（MEG）、颅内脑电（intracranial EEG）、fMRI 和 fNIRS 的单一基础模型，在 113,000 小时的记录数据上完成预训练，并适配了 NeuralBench 上的 74 项任务，通过各设备专属的分词器接入共享编码器。采用 MIT 许可证，已获 1.1k stars，目前仅有一次提交。模型权重与论文均已发布。

评论区最有价值的一条回复，纠正的不是论文而是媒体的报道口径：它读取的是大脑*活动信号*，而不是“思想”，两者之间的距离，相当于 CPU 风扇转速与正在运行的计算逻辑之间的距离。第二条则是一名从心电图（ECG）重建心脏活动的从业者提出的硬件层论据：从颅骨外部读取电偶极子属于欠定问题，这个逆问题并不会因为模型参数量变大而变得更容易求解。

这两点都说得没错，但也都没切中该项目之所以重要的原因。一个能够跨五种截然不同的采集模态泛化的统一编码器，是后续一切应用枯燥却不可或缺的前提——包括临床脑机接口（BCI）、睡眠分期、癫痫发作预测，当然，也包括评论区有人立刻想到的广告投放应用。科学突破在于构建共享表征。真正的风险并不在于“读心术”，而在于一个低成本、通用的大脑活动模型，会让“哪类内容刺激强度最高”变成一个可量化测量的问题——而地球上只有一家公司同时握有这个模型和广告竞价系统。

## Backblaze 用户发现追踪像素将用户文件名发送至 LinkedIn — 318 点

**318 点** · 75 条评论 · [arstechnica.com](https://arstechnica.com/information-technology/2026/12/backblaze-customer-found-a-tracking-pixel-that-sent-user-file-names-to-linkedin/) · [HN 讨论](https://news.ycombinator.com/item?id=50828924)

一名 Bluesky 用户在浏览 B2 文件管理界面时注意到页面加载了多个追踪器，其中之一指向 LinkedIn。安全研究员 Simon Fondrie-Teitler 对此进行了溯源：点击某个文件名会向 `px.ads.linkedin.com/wa/` 发送请求，其载荷表面上像是一串随机噪声，经过 base64 解码和 gunzip 解压后还原为 JSON，而在底部的 `attributes` 字段下，赫然躺着包含完整路径的被点击文件名 `data-file-details-name`，外加一个上传时间戳。

Backblaze CEO 表示，已从所有登录后的页面中移除该第三方工具，目前仍在调查具体原因。Ars Technica 顺带提到，该公司在 2021 年也曾不慎在部分网页上嵌入过 Facebook 追踪像素——这让“孤立事件”变成了“反复出现的行为模式”。

真正应该让人不安的技术细节并不只是文件名本身，而是编码方式。一段包含结构化元数据的 base64 加 gzip 载荷，绝不是标签管理器意外漏出的产物——必然有人专门挑了一种不透明的格式，用来传输他们心里大概也清楚本不该离开页面的数据。而注入途径又是再平庸不过的手段：在每一位付费用户都会打开的页面里引入第三方脚本。你无法审计自己没写过的代码，而“我们已经删掉了”也回答不了“持续了多久、究竟谁收到了这些数据”的问题。对于一家备份公司而言，它卖的核心产品就是“没人能看到你的文件名”这一承诺。

## 看来智能爆炸终究会在 2027 年发生 — 266 点

**266 点** · 445 条评论 · [lesswrong.com](https://www.lesswrong.com/posts/f9PajMLmBYzmWzyDv/q3-5-timelines-update-looks-like-the-intelligence-explosion) · [HN 讨论](https://news.ycombinator.com/item?id=50822139)

AI 2027 的作者团队以及 Thomas Larsen 等人更新了他们的时间线预测，依据是 METR 估算 Anthropic 当前推进 AI 研发的速度大约是其历史基准速率的两倍（区间为 1.3× 至 3×），并推测其中约 80% 的加速可归因于 AI 本身。这使他们的整体情景推演比此前提前了五个月。假设没有人为刻意减速，所有人目前都将“超人级 AI 研究员（Superhuman AI Researcher）”落在了 2027 年的某个时间点，并给出 35–65% 的概率出现能够压倒顶尖人类专家、从而自动化全部白领工作的 AI。

应当按照这篇文章的真实属性来读它：这是一群把最多职业声誉押注在“自己必须猜对”这件事上的人所作的公开押注，而此次修正的方向也恰好是让他们声誉损失最小的方向。这并不意味着它一定是错的。但它确实意味着，这份更新值得接受与厂商基准测试同等严苛的审视。

评论区最有分量的反驳并不是“AI 被过度炒作了”，而是概念定义层面的质疑。一位评论者指出，白领工作中有相当大一部分是在处理人际与办公室政治关系；如果智能本身在某种程度上正是从这些关系网中涌现出来的，那么一个只自动化了“具体业务”、却对人际关系毫无触动的模型，并没有自动化这份工作——它只是自动化了原本就已经可以被写成文档的那部分工作。另一条高水准评论来自一位一线工程师：他确实看到各类基准跑分一路飙升，但在自己的日常工作里却感受不到这种变化。这两种观察很可能同时为真——这虽是最令人不痛快的答案，却也是最接近现实的答案。

## AI 究竟消耗了多少水和电？ — 258 点

**258 点** · 274 条评论 · [openai.com](https://openai.com/index/how-much-water-and-electricity-does-ai-use/) · [HN 讨论](https://news.ycombinator.com/item?id=50828791)

这是 OpenAI 自己公布的 2026 年 7 月数据，它之所以有参考价值，首先在于数据来源是实际提供服务的数据中心真实请求日志，而不是拿模型去推算另一个模型的估算值。第二个有价值之处在于统计口径——他们同时报告了数据中心直接消耗的水量以及发电环节消耗的水量，正是这一区分解释了为何过去公开估算的跨度高达三个数量级，从“每封邮件一瓶水”到“每次提示词五滴水”不等。

不过，文章的叙事框架同样值得警惕。全文反复将资源消耗描述为查询本身的固有属性——“回答一次 ChatGPT 或 Codex 查询需要消耗多少水和电”——却只字不提这是公司自己做出的采购与选址决策。一位评论者敏锐地指出了这一点：文章在描述他们搭建的基础设施时主语是“我们”，而在描述资源消耗时则彻底省去了主语。这算不上撒谎，而是一种语法选择，把账目从资产负债表上挪到了用户头上。

评论区补充了两组指向相反方向的对比数据。美国高尔夫球场每天用水约 14.6 亿加仑，而数据中心为 4780 万加仑——因此从总量上看，AI 并不是用水危机的主因。但局部问题与全国总量完全是两码事：一座从水资源紧缺流域抽水的数据中心所产生的影响，在全国平均值里是看不出来的。边际消耗与平均消耗之别才是全部争论的核心，而没有任何厂商会公布按站点变化的边际数据，因为那正是因地而异、难以粉饰的数字。

## 苹果测试因逾期未付分期款项而锁定 iPhone 应用 — 248 点

**248 点** · 242 条评论 · [geekspin.co](https://geekspin.co/apple-tests-locking-iphone-apps-over-missed-device-payments/) · [HN 讨论](https://news.ycombinator.com/item?id=50835942)

苹果于 12 月 7 日发布的支持文档介绍了“受管融资（Managed Financing）”机制：通过参与该计划的经销商购买运行 iOS 27.2 的 iPhone 15 或更新机型时，经销商会将设备纳管，用户手机上会安装一批在还清款项前无法删除的应用；一旦逾期未付款，放贷方即可将设备置入受限模式（Restricted Mode），届时应用图标变暗或提示“App Not Allowed”。结清余额后，放贷方再移除这些管控应用。

对外口径是“让购买 iPhone 更轻松”。而实际机制是一个由第三方债权人控制的远程应用锁死开关，且机主无权卸载实施管控的软件。苹果表示部分应用——如支持（Support）、App Store——不会被限制，这恰恰暴露了设计意图：把你留在生态体系里的入口始终保持畅通。

曾在设备融资行业工作过的评论者指出，类似做法此前在一些市场已经通过第三方 MDM 实现，苹果不过是把原本的变通方案产品化了。更有意思的讨论指向它对二手市场的冲击：一台二手 iPhone 从此可能背负着未知的融资状态，而买家无从核验。至于对外口径里的那个问题本身就是自问自答：没有人是为了“买起来更轻松”才去办手机分期的，他们分期是因为入门价格已经超出了支付能力，而这套正在打造的产品机制，旨在让违约变得足够痛苦。

## 免费证明（Proofs for Free） — 241 点

**241 点** · 77 条评论 · [elm-lang.org](https://elm-lang.org/news/proofs-for-free) · [HN 讨论](https://news.ycombinator.com/item?id=50826406)

Elm 的这篇官方新闻页无法直接抓取正文——该页面是一个只向所有提取器返回 20 个字符的 JavaScript 空壳——因此本节依据评论区整理，而评论区的火力几乎全部集中在“correct（正确）”这个词上。按评论者的复述，原文论点承袭自 Wadler 的 *Theorems for Free*：强类型系统意味着只要程序能够通过编译，就已经免费证明了一组性质。最高赞评论的反驳值得记住：优秀的函数式语言提供的是*安全性（safety）*——坏事 X 永远不会发生——而不是*正确性（correctness）*，而这篇文章过度夸大了两者之间的跨越，足以误导任何从未写过形式化规范的人。

另一条颇具分量的评论则从分类学角度展开：“构造即正确（correct by construction）”只是“经证明正确（correct by proof）”的一个特例，前提是该正确性命题恰好能够通过对定义的归纳来证明——这也解释了为什么保证不可变性很容易，而证明分布式共识协议却难得多。

这篇文章之所以能在一众安全漏洞报道中拿下 241 点，背后隐含着一个现实推销点：在每人每天提交 20 到 30 个 pull request 的节奏下，单元测试不再是提供信心的机制，而更像是一种祈祷咒语。类型级证明能否扩展到那种世界，目前仍无定论。但那个核心问题——究竟什么能为这段代码背书，以及这种背书需要付出多大代价——正是如今每一份 AI 生成的 diff 都面临的追问，而目前还没有人能给出比“直接拒绝编译的编译器”更好的答案。

## Vevo 即将停止运营，但音乐视频仍将保留 — 239 点

**239 点** · 122 条评论 · [rollingstone.com](https://www.rollingstone.com/music/music-news/vevo-ending-operations-music-videos-1235672327/) · [HN 讨论](https://news.ycombinator.com/item?id=50817238)

Vevo 于 2009 年 12 月 8 日作为 Google 与四大唱片公司中三家的合资企业上线，旨在“为音乐视频打造一个高端阵地”——而恰在彼时，YouTube 正在成为事实上的音乐视频归宿。十七年后，董事会终于叫停：销售与视频业务将于 3 月 30 日前收尾，片库继续留在 YouTube 上，毕竟原本大家也都是在那里看的。

它的悼词几乎不用费心去写——一个高端品牌生来是为了解决版权授权问题，而 YouTube 早就靠成为所有用户的聚集地顺手解决了这个问题。但比怀旧情绪更值得一看的是背后的结构性细节：Vevo 存在的全部理由，在于唱片公司想要一个可控的展示界面，以便拿到比 UGC 平台更高的广告单价。如今 TikTok、Shorts 以及唱片公司自己的官方频道把这件事做得更好，中间商的利润空间自然归零。

对习惯在本地留存备份的人来说，有一点值得标出：这些视频之所以没有消失，是因为 YouTube 本身承担着分发，而不是因为 Vevo 的档案库被妥善保存在什么地方。这个单点故障已经持续了二十年，而从评论区的语气来看，大多数人早已接受了这个现实。

## 据报道 DeepSeek 寻求在上海 IPO 中获得 $250B 估值 — 237 点

**237 点** · 125 条评论 · [maccus.fr](https://maccus.fr/en/deepseek-ipo-250-billion/) · [HN 讨论](https://news.ycombinator.com/item?id=50842707)

路透社 12 月 10 日援引两位知情人士称：DeepSeek 期望获得约 2500 亿美元估值，目标在 2027 年 2 月 6 日前提交上海上市申请，并于 2027 年中前后挂牌交易。这一数字几乎是其今年 10 月估值的三倍。目前尚未确定发行价，也未提交正式文件，因此这只是一个对外放风的目标数字，而非最终定价。

争论的核心在于估值倍数。一位评论者做了一组报道普遍回避的对比：Anthropic 上市估值约为 1.5 万亿美元，对应约 600 亿美元的年化营收；而 DeepSeek 谋求 2500 亿美元估值，据报营收仅在数亿美元量级，且其推理服务对用户而言大部分免费。这究竟是估值泡沫，还是一个需要国家级战略资产的体制在为这类资产定价，才是真正的问题——而路透社的报道给不出答案。

同样值得留意的是这篇帖子的实际来源：maccus.fr，评论区指出这是一家发布 AI 摘要新闻的营销机构。文中事实确实可追溯至路透社，来源标注也算老实，但这已经是今天第二条由聚合站而非原始信源占据高赞链接的报道了。这算不上什么丑闻，只是当通讯社内容全面筑起付费墙、而其他人都在洗稿重写时，HN 首页必然呈现的模样。

## Anthropic 试图阻止 Claude 被用于破解安全系统 — 233 点

**233 点** · 204 条评论 · [bbc.com](https://www.bbc.com/news/articles/cmg46px4gee7o) · [HN 讨论](https://news.ycombinator.com/item?id=50825328)

**228 点** · 241 条评论 · [claude.com](https://claude.com/changelog/cyber-safeguards-cryptanalysis) · [HN 讨论](https://news.ycombinator.com/item?id=50811208)

Anthropic 自己的更新日志比 BBC 的报道精确得多，应当直接看原文。自 12 月 8 日起，其《使用政策》禁止使用 Claude 开发旨在破解广泛使用加密算法的新方法或改进方法，也禁止用于求解密码学安全性所依赖的数学难题。该防护措施已在 Opus 5.5、Fable 5.2 和 Mythos 5.2 上线，适用于包括“网络验证计划（Cyber Verification Program）”客户在内的所有人，预计影响不到 0.006% 的 Opus 会话。Anthropic 明确承认，此举可能会误拦正当工作——例如新密码学体制设计、数论以及计算复杂性理论研究。

最后那句话既坦诚又致命。一家自认旗下模型有望推动椭圆曲线领域悬而未决 25 年的公开难题取得进展的实验室，最终选择的应对方案居然是禁止客户发问——哪怕提问的人正是试图研发替代方案的研究者。评论区已经出现了意料之中的反馈：有人在做固件开发或折腾旧款 iPad 时触发了分类器拦截，随后干脆转向本地去拒答模型，或者不再用 Claude 处理任何触及底层系统的任务。

一位评论者指出的战略层面问题，才是 Anthropic 真正该担心的：在竞争对手——包括前两节 AISI 基准测试中“零拒答”的中国开源权重模型——继续保留同等能力的情况下，单方面限制自家模型并不会削弱这项能力本身，只会让你在真正懂行的用户群体中丢掉市场份额。如果你确信该能力确实危险，这或许是一笔站得住脚的取舍；但如果指望靠这种限制作为全行业的解决方案，那就完全站不住脚——因为这个行业既没有强制执行机制，也没有达成共识的成员。

## AlphaFold Kinome：绘制细胞内部的信号布线图 — 225 点

**225 点** · 32 条评论 · [deepmind.google](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/) · [HN 讨论](https://news.ycombinator.com/item?id=50838361)

AlphaFold 3 预测的是结构，Kinome 预测的则是*功能*——具体而言，是哪种激酶会磷酸化哪种蛋白上的哪个位点，而这正是细胞传递信号的方式。在湿实验室中逐一验证其中哪怕一条关联关系，都需要耗时且昂贵的实验测定；而细胞内存在数以万计的激酶、底物和位点。DeepMind 正联合 EMBL-EBI 向 AlphaFold Database 释放覆盖六个物种的逾 1.5 亿条预测结果，并同步提供了一项用于 Google Antigravity 的技能（skill）。

评论区最有价值的观点来自一位正从事该领域研究的从业者，他的态度相当审慎：AlphaFold 的结构预测仍存在足够的不稳定性，直接拿来当作定论会有风险；但如果把模型当成一种粗粒度的筛选工具来压缩搜索空间——先生成 1.5 亿个假设，再动手验证真正关键的那几个——则是另一种截然不同且稳妥得多的用法。这才是解读过去四年所有蛋白质模型成果的正确方式，只是几乎没人愿意直白地说出口。

真正的实用价值在于“空白地带”。如果某个预测的磷酸化位点没有任何已知激酶能够匹配，那要么意味着建模存在缺口，要么意味着存在一条尚未被归属的新信号通路——无论哪种情况，都足以写出一篇论文。这正是一个优质数据库发布后应起的作用：它不替你回答问题，而是告诉你哪些实验从此再也不值得去做了。

## 唇疱疹病毒如今成为阿尔茨海默病的主要嫌疑因素 — 206 点

**206 点** · 98 条评论 · [sciencealert.com](https://www.sciencealert.com/common-herpes-virus-linked-to-44-higher-odds-of-alzheimers-major-study-finds) · [HN 讨论](https://news.ycombinator.com/item?id=50831834)

发表在 *Open Forum Infectious Diseases* 上的一项荟萃分析发现，HSV-1 感染与阿尔茨海默病或痴呆症风险升高 48% 存在关联——文章很严谨地指出这是相对风险，而非绝对风险：1% 的基线风险上升至 1.48%。（URL 路径里仍写着 44，正文则是 48，以正文为准。）由于底层证据来自观察性研究，它只能确立相关性而非因果性，论文作者自己也承认这一点。

评论区提出的结构性质疑最为切中要害，且并不带情绪化偏见。根据世卫组织数据，全球 50 岁以下成年人中约有三分之二曾暴露于 HSV-1，感染几乎是普遍现象；因此一项对比“暴露组”与“未暴露组”的研究，实质上多半是在对比免疫系统能压制病毒的人群和免疫系统压制不住的人群。如果这才是真正的自变量，那么研究发现揭示的其实是免疫机能差异，HSV-1 只是指示标志而非致病原因——即便如此依然很有价值，只是指向的干预路径会完全不同。

值得留意的是，为什么这件事直到现在才成为新闻，而不是在 2005 年：淀粉样蛋白假说在临床试验中接连失败了十年，学术界对替代路径的信心下降，转而研究病原体的意愿才随之上升。这并不是某个假说一定为真的理由，却足以解释为什么一个假说终于能拿到研究经费了。

## 其余上榜新报道

- **[在内存危机（RAMpocalypse）中求生：Linux 上的 swap、zram 与 zswap](https://blog.bosscher.ch/posts/linux_memory_hierarchy/)** · 318 点。今天页面上最实用的系统工程文章：系统梳理了内存页类型、在开启与关闭 swap 时哪些内存页可被回收，以及为什么在一台只有 8GB 内存且无磁盘的机器上，zram 会彻底改变这套账本的计算方式。
- **[Ask HN：有哪些学习把文章写好的最佳资源或范例？](https://news.ycombinator.com/item?id=50820868)** · 408 点，239 条评论。经久不衰的经典提问，至今仍胜过绝大多数写作课程——主要因为大家推荐的是具体的句子，而不是空洞的规则。
- **[GPUI 拥有了自己的独立仓库](https://zed.dev/blog/gpui-own-repository)** · 290 点。Zed 的 Rust UI 框架从编辑器主仓库拆分独立，采用 Apache 2.0 许可证并发布至 crates.io。Nathan Sobo 的这篇文章篇幅精炼，清晰解释了为什么 Electron 存在能力上限。
- **[Gemini Transcribe 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/)** · 281 点。Google 发布的语音转文本模型，这是一周内登上 HN 首页的第三款转录模型。
- **[兽医与宠主表示，私募股权正在让宠物医疗变糟](https://www.berkeleyside.org/2026/12/07/private-equity-veterinarian-pet-care)** · 267 点。伯克利四家诊所被收购；两名兽医离职自建诊所；一位宠主在自己的腊肠犬离世后搭建了监督网站。虽是地方报道，反映的却是普遍现象。
- **[将人类想法传入 Qwen](https://ruxytrace.com/research/thought-transfer/)** · 266 点。一个参数占比不到 1% 的适配器将公开的颅内记录映射进 Qwen2.5-7B 的第 18 层；100 个句子中有 21 句得以一字不差地还原。作者罕见地坦诚说明，该方法需要植入式电极以及受试者的主动配合。
- **[发布 S3 Wormhole](https://www.daemonology.net/blog/2026-12-02-Launching-S3-Wormhole.html)** · 264 点。Colin Percival 针对跨可用区（cross-AZ）数据传输费用推出的工具。评论区正围绕一个核心问题展开争论：这究竟是巧妙的路由设计，还是下个季度就会被 AWS 堵上的资费套利漏洞。
- **[Fortinet 确认 FortiManager 身份认证绕过漏洞已在野外遭到利用](https://www.fortiguard.com/psirt/FG-IR-26-290)** · 227 点，以及 **[Cisco Secure Email Gateway 存在未经身份验证的 root 级 RCE 漏洞](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW)** · 214 点。Fortinet 的公告附带了失陷指标（IOC）和可供排查的文件路径；Cisco 的公告正文页面则直接返回 404，这本身就是对其现状的最佳注脚。一位评论者数了数，Cisco 邮件产品在不到一年内已经爆出四个 root 级别漏洞。
- **[SwiftCrossUI](https://swiftcrossui.dev)** · 226 点。类 SwiftUI 风格的 API，在 macOS、Linux、Windows、iOS、Android 和 tvOS 上调用原生控件。官网坦诚说明这并非零改动直接替换方案。
- **[Raspberry Pi 5 迎来挂起到内存（suspend to RAM）支持](https://blog.adafruit.com/2026/12/07/raspberry-pi-5-finally-sees-suspend-to-ram-support/)** · 220 点。呼声已久的功能终于合入固件；评论区第一时间追问起 CM5 的支持情况以及对闭源固件（blob）的逆向分析。
- **[All software sucks（2007）](https://harmful.cat-v.org/software/)** · 220 点。Uriel 的经典清单再度浮出水面。半数评论都在争论“suckless”究竟意味着可靠，还是仅仅意味着陈旧。
- **[迈向聚变能源的等离子体物理进展](https://www.fusionenergybase.com/articles/fusion-physics-part-2-plasma-physics-progress-towards-fusion-energy-lawson-criteria)** · 200 点。劳森判据、磁约束，以及一条瞬间泼冷水的评论：为 1 GW 的氘-氚（D-T）聚变反应堆增殖足够的氚，大约需要 500 GW 规模的重水裂变堆作为支撑。

## 仍在榜上的热门报道

突破 200 点的报道中有 124 条曾在最近四期汇总中介绍过。其中 44 条自上次统计以来变动幅度达到或超过 8 点：

| 报道标题 | 上期记录 | 12月10日 |
| --- | --- | --- |
| [Theta – A foundation model trained on neural network weights directly](https://weightspacelabs.ai/theta/) | 400 (12-09) | 595 (+195) |
| [Why are we taking AI executives seriously?](https://news.ycombinator.com/item?id=50822944) | 682 (12-09) | 836 (+154) |
| [Solitaire shows ads on Windows 11, charges $19.99 a year to remove them](https://www.windowslatest.com/2026/12/09/solitaire-was-free-from-windows-3-0-to-windows-7-now-it-shows-mattress-ads-on-windows-11-and-wants-19-99-a-year-to-go-ad-free-on-one-pc-and-some-paying-players-say-ads-came-back/) | 426 (12-09) | 548 (+122) |
| [Anneal – Formal verification for Rust programs in Lean 4](https://github.com/google/anneal) | 713 (12-09) | 769 (+56) |
| [The EU is sneaking Chat Control through the backdoor](https://www.thomasfazi.com/p/the-eu-is-sneaking-mass-surveillance) | 1,029 (12-09) | 1,073 (+44) |
| [Kodak Revives Microfilm for Long-Term Records Preservation](https://www.kodak.com/en/company/press-release/kodak-revives-microfilm-for-long-term-records-preservation/) | 451 (12-09) | 495 (+44) |
| [On Donald Knuth’s lecture “Claude and The Art of Computer Programming”](https://www.lesswrong.com/posts/g4fRpj6S9joAhSkWk/donald-knuth-near-the-end) | 1,061 (12-09) | 1,101 (+40) |
| [I am curious about the anti-AI motivations](https://twitter.com/ID_AA_Carmack/status/2130364067005251907) | 477 (12-09) | 517 (+40) |
| [Ask HN: I'm burned out](https://news.ycombinator.com/item?id=50808749) | 1,098 (12-09) | 1,135 (+37) |
| [Tell HN: Ten years ago I asked HN for help](https://news.ycombinator.com/item?id=50805617) | 1,514 (12-09) | 1,543 (+29) |
| [Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) | 1,278 (12-09) | 1,307 (+29) |
| [State of AI, 2026](https://openrouter.ai/state-of-ai/2026) | 599 (12-09) | 625 (+26) |
| [Un cri de Cœur chiffré: restricting LLM usage for cryptography research is bad](https://web.eecs.umich.edu/~paulgrub/essay.html) | 480 (12-09) | 504 (+24) |
| [Local LLM development is here?](https://blog.klabbet.com/2026/12/07/local-llm-development-is-here/) | 492 (12-09) | 507 (+15) |
| [Life has seven secrets but I can only remember one at a time](https://www.experimental-history.com/p/life-has-seven-secrets-but-i-can) | 355 (12-09) | 370 (+15) |
| [Intel confirms hyper-threading flaw across multiple CPU generations](https://www.techpowerup.com/355512/intel-confirms-hyper-threading-flaw-across-multiple-cpu-generations-no-fix-planned) | 435 (12-08) | 449 (+14) |
| [Alpöge claims proofs for ABC, Vojta, and other major number theory conjectures](https://twitter.com/__alpoge__/status/2130080183470411888) | 776 (12-09) | 788 (+12) |
| [Rex is now available to everyone](https://www.superlogical.com/updates/rex-available-to-everyone) | 1,103 (12-06) | 1,114 (+11) |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | 1,024 (12-06) | 1,035 (+11) |
| [Ask HN: Is learning a waste of time?](https://news.ycombinator.com/item?id=50797973) | 1,013 (12-09) | 1,024 (+11) |
| [So all software is free as in money now?](https://matduggan.com/so-all-software-is-free-as-in-money-now/) | 682 (12-09) | 693 (+11) |
| [The bitter lesson for agent memory](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory) | 705 (12-08) | 715 (+10) |
| [How fast can you break an elliptic curve?](https://ecdlp.live/) | 291 (12-07) | 301 (+10) |
| [How far behind are open-weight models?](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) | 823 (12-06) | 832 (+9) |
| [CleanYourTV: Remove Ads and Bloat from Android TV and Google TV](https://cleanyour.tv) | 604 (12-06) | 613 (+9) |
| [Into which trinitarian heresy hath ye fallen?](https://blesswrong.com) | 589 (12-06) | 598 (+9) |
| [The need for at least a third mobile OS option](https://blog.ovalerio.net/archives/3359) | 467 (12-07) | 476 (+9) |
| [OpenSSH adds support for composite ML-DSA 87 / ECDSA p384](https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94) | 426 (12-07) | 435 (+9) |
| [21-year-old Linux kernel flaw enables firewall bypass via crafted IPv6 packets](https://orca.security/resources/blog/21-year-old-linux-kernel-flaw-enables-firewall-bypass-via-crafted-ipv6-packets/) | 355 (12-08) | 364 (+9) |
| [How to find and upgrade SSH and PGP keys using P‑256, ED25519, and Curve25519](https://sethmlarson.dev/how-to-find-and-upgrade-256-bit-curve-keys) | 355 (12-06) | 364 (+9) |
| [FreeCAD 26.3 released, moving to three releases a year](https://github.com/FreeCAD/FreeCAD/releases/tag/26.3) | 338 (12-08) | 347 (+9) |
| [Android 17 running in a browser tab on Linux compiled to WebAssembly](https://wasmdroid.dev/) | 336 (12-08) | 345 (+9) |
| [Frank Miller has died](https://www.hollywoodreporter.com/movies/movie-news/frank-miller-dead-batman-dark-knight-returns-sin-city-1236771716/) | 335 (12-09) | 344 (+9) |
| [How Hot Are Mitochondria?](https://matthewleighton.substack.com/p/how-hot-are-mitochondria) | 332 (12-07) | 341 (+9) |
| [GameStop exits its entire Bitcoin position at below purchase price](https://www.coindesk.com/business/2026/12/08/gamestop-exits-all-of-its-bitcoin-position-at-nearly-20-below-purchase-price) | 297 (12-09) | 306 (+9) |
| [DKIM was introduced at a unlucky time; or, happy 20 years of CVE-2008-0166](https://dreamstation.systems/personal/dkimdebian.html) | 235 (12-06) | 244 (+9) |
| [Lawmakers Probe Data Security at ID Verification Firms](https://krebsonsecurity.com/2026/12/lawmakers-probe-data-security-at-id-verification-firms/) | 208 (12-08) | 217 (+9) |
| [LLM UI smells and how to avoid them](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb) | 1,146 (12-09) | 1,154 (+8) |
| [Pelican Ride – a 3D ASCII pelican on a bicycle, rendered in a single pre](https://chetaslua.github.io/pelican-ride/) | 715 (12-08) | 723 (+8) |
| [Show HN: I found a dead Microsoft URL on a $3 shirt and registered it](https://defyallchallenges.com/) | 537 (12-09) | 545 (+8) |
| [After the Lead Detonation in Iowa](https://www.science.org/content/blog-post/after-lead-detonation-iowa) | 366 (12-09) | 374 (+8) |
| [Finding a zero-day RCE in Zoom's custom video codec](https://mrbruh.com/zoom/) | 336 (12-09) | 344 (+8) |
| [What AI math is like: a look into the sub-n-log-n multiplication algorithm](https://vitalik.eth.limo/general/2026/12/07/what_ai_math_is_like_a_look_into_the_sub-n-log-n_multiplication_algorithm.html) | 258 (12-08) | 266 (+8) |
| [Why did big pharmaceutical companies abandon antibiotics?](https://www.construction-physics.com/p/why-did-big-pharmaceutical-companies) | 237 (12-09) | 245 (+8) |

关于这份表格有三点说明。首行是今天最耐人寻味的数字，尽管它并非最大的新闻：Theta——指的是那个在潜空间中编辑权重的模型，而非丹麦社交网络——在一天内从 400 升至 595，对于一篇附带在线演示的研究文章而言，这是人们在“动手试用”而非仅仅“阅读”的典型信号。排在 836 点的“AI 高管” Ask HN 是榜上唯一一个背后没有新制品支撑、却仍增长超过 150 点的帖子，因为吵架根本不需要新材料。而密码学这一簇帖子如今已明显减速：OpenAI 与 Anthropic 的联合声明停在 1,260 点，P-256 的讣告停在 498 点，OpenSSH 的复合密钥提交停在 435 点，仍在继续攀升的只剩那篇追问“究竟谁有资格研究这个问题”的文章——而那才是真正的战场。

## 主线脉络

三条主线，彼此交织。

**对账是用户自己完成的。** GitHub 的付款公式漏洞，是一位维护者自己导出交易流水时发现的。.NET 攻击面，是一位评论者注意到默认 IIS 站点仍启用着旧版运行时才发现的。Backblaze 的追踪像素，是一位用户在自己付费使用的页面上盯着浏览器 Network 面板抓出来的。至于 Cloudflare 的比利时用户，他们要到 1 月 2 日一切突然无法解析、却没有任何提示告诉他们原因时才会知道发生了什么。在每一桩事件里，厂商自己的监控系统都显示一切正常——因为厂商衡量的是自己造出来的东西，而不是自己承诺过的事情。这两者之间的落差构成了信任的全部内容，而弥合这道落差代价高昂，所以除非用户自己找上门，否则没人会主动去补。

**密码学之争已经不再是数学问题，而是机构权威问题。** 今天的两篇文章拿着完全相同的事实——256 位曲线已被攻破或接近失守，应当迁移至 ML-KEM 和 ML-DSA——却得出了截然相反的结论，因为一篇追问的是“清单是谁写的”，另一篇追问的是“哪个月能交付上线”。评论区用两篇文章都解决不了的现实回应了双方：市面上根本不存在任何支持这些公认必需算法的商用硬件密钥。与此同时，《SAFE AI Act》试图把整个问题收归新设的商务部下属中心管辖，其算力阈值一路管到模型量化并施以严格责任条款；而 Anthropic 则认定，应对自家模型数学能力的正确方式是直接拒绝回答问题。如今已经没人在争论能力是否存在，大家争论的是由谁来掌管它，而今天摆上台面的每一个答案，本质上都是一套权限控制系统。

**而“认证的代价”成了如今仅剩的稀缺品。** AISI 的靶场测试表明，一款中国开源权重模型如今在网络进攻能力上已追平六个月前的闭源前沿模型，且对任何任务都不拒答——这意味着真正稀缺的不再是能力本身，而是基准测试本身。AlphaFold Kinome 的价值在于告诉你哪些实验不必去做。Olo 之所以能存在，是因为一个人把智能体指向了桌面环境中那枯燥乏味的 90% 集成工作。那篇谈“苦涩教训”的文章断言所有工作流封装层都已死去，而它自家评论区里的反驳——运行 2026 年引擎逻辑的 1997 年硬件照样能击败深蓝——才站得住脚：曾经看似只是搜索与规模堆砌的东西，有一部分实际上沉淀为了真正的理解，而理解，是没法按 token 论价买来的。

合在一起看，今天的首页在一点上呈现出罕见的一致性。每一篇引发真正讨论的报道，背后都有一条他人可以核验的主张——一份交易导出流水、一份真实请求日志、一个公开靶场测试的基准、一个包含 1.5 亿条可证伪预测的数据库，或者一份标明段落编号与证词引述的起诉状。靠氛围拿到高赞的，只有桌面截图和骑自行车的鹈鹕。其余所有内容都附带了一张可供核对的凭据，而凭据本身正是今日的重点。
