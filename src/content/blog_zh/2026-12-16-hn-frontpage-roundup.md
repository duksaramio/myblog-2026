---
title: "Hacker News 首页精选 — 2026年12月16日"
pubDate: 2026-12-16
description: "Anna's Archive 站点关停，一篇 AI 生成的预印本声称实现了亚指数级椭圆曲线离散对数求解，Google 推出决策模型与网络防御模型，Allstate 则称其持续遭到 AI 工具攻击。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

太平洋标准时间 13:00 时，500 个上榜 ID 中有 145 个突破 200 点，高于昨日的 120 个。其中 28 个为新上榜内容，其余 117 个均为留榜条目，且几乎毫无波动——仅 7 个上涨 20 点及以上，没有任何条目跌分。真正的新内容集中在几件事上：一次站点下线、一篇声称破解椭圆曲线密码学的预印本、两款 Google 模型，以及大量针对“AI 系统正在冲击那些无人重建的旧系统”的讨论。

## 我们呼吁国会保护开源与开放权重 AI — 1,140 点

**1,140 点** · 385 条评论 · [openintelligence.foundation](https://openintelligence.foundation/protect-open-models/) · [HN 讨论](https://news.ycombinator.com/item?id=50913048)

Open Intelligence Foundation 的公开信是一份递交国会的请愿书，信中点名要求否决多项法案：《Ban Artificial Superintelligence Act》、《SAFE AI Act》、《MONITOR Act》、《RSI Safety Act》、《Remote Access Security Act》，外加商务部规章及半导体出口管制规则。其主要矛头指向跨党派的 TRACE Act（H.R. 11301）。公开信称，该法案将要求平台向任何上传或下载指定外国来源模型及其衍生模型的人员收集个人身份信息，并保存将身份与模型绑定的记录。

整封信的核心论点在于：模型即知识，而知识不能在门口被施加许可。信中援引了四项判例——Lamont v. Postmaster General (1965)、Bernstein v. Department of State (1996)、Junger v. Daley (2000)、Sorrell v. IMS Health (2011)——并给出了一个无懈可击的类比：没有人会要求先登记身份才能阅读一篇外国物理学论文。一位评论者补充了更早的历史先例：1662 年的《Licensing of the Press Act》，当时若不事先通知出版商公会（Stationers' Company），便不得架设印刷机。

评论区补充了法案具体的合规机制。有评论者引述了其中的合规负担：每一名下载者都须提供联系方式、核验信息及支付数据；个人上传者须提交政府签发的身份证件；机构上传者须提供设立登记记录及实益所有人核验信息；此外还须保存包含上传下载时间戳、IP 地址和模型标识符的活动日志。将此对照“反正会发生蒸馏，开放权重早已不是问题”的论调来看：这套合规制度并不区分大型实验室和在 GitHub 上读 README 的少年。值得注意的是，这是两天内的第二份开放模型请愿书——osaidefense 发起的“No ID Checks for Open Models”行动在昨日榜单上为 540 点，今日升至 560 点。这场博弈中的资金正站在限制派的对立面；基层动员在 HN 首页赢得了舆论，但在国会山未必如此。

## Anna's Archive 的终结 — 1,051 点

**1,051 点** · 245 条评论 · [annas-archive.gl](https://annas-archive.gl/) · [HN 讨论](https://news.ycombinator.com/item?id=50924202)

该站点自身的公告仅有四段：“由于似乎遭遇了执法行动，我们已被锁在服务器之外。”志愿者平安无事，但数据已不在他们手中。公告称，数据“大部分已由志愿者及少数公司备份”，捐款渠道同样被锁定且无法退款，而最后一份完整的 git 树位于一个裸 IP 地址上。公告附带了一枚用于未来发布“官方”消息的 PGP 密钥，并明确要求分叉该项目时不得使用原名称。至于究竟是谁按下了关停按钮，公告只字未提。

评论区在惋惜与尚无人撰写的复盘之间分裂。讨论串中最具信息量的数字包括：整个数据库体量为 1.1 PB，按当前云存储价格计算每月约 $4,000；还有一种猜测认为，Spotify 目录——正是那些把他们卷入这场纷争的书籍——加速了这一进程。其他评论者问起为何不能依靠做种者重建目录，得到的坦诚回答是：这些种子分类混乱，因此留存做种的人本就不多。也有人指出 Z-Library 和 LibGen 可作为部分替代，但这本质上仍是“总会有别人来托管”的说法——虽属实，却并未切中要害。

真正棘手的问题在于，这揭示了依赖单一域名与单一服务器集群的档案库有多脆弱。Anna's Archive 多年来持续在 `.gl`、`.pk`、`.gd` 之间做镜像，并发布了一整套证明链以防冒充，结果依然在一天之内而非十年之后彻底陷入黑暗。一份用 PGP 密钥签名的声明，只是服务器失守后的善后预案，而不是保住服务器的方案。

## Rtings 发现电视固件中提及自家名称，用于在测试中作弊 — 980 点

**980 点** · 311 条评论 · [youtube.com](https://www.youtube.com/watch?v=1Lka-hNXP74) · [HN 讨论](https://news.ycombinator.com/item?id=50912948)

原报道是一段无法抓取内容的 YouTube 视频，因此本节主要依据 Ars Technica 的报道与 HN 讨论串整理。RTINGS 在调查为何电视的画面抖动（judder）评分持续提升时，在 LG、Samsung、TCL 和 Hisense 的固件中发现了自己的名称。LG 的代码中包含一段可读字符串——"RTINGS pattern(%u) 25to60(%u) 5554(%u)"——且固件内置了一个针对极特定直方图的检测器：黑底白方块。一旦检测器匹配成功，电视便会修复 60 Hz 信号中 25 fps 内容的帧节奏。只要把黑色背景改成极深灰色，这种改善就会立即消失。

RTINGS 表示，Samsung 确实修复了抖动问题，而 LG 只修复了测试项本身。LG 的回应是在 12 月 1 日发布了 43.22.38 版固件更新；经 RTINGS 测试确认，该固件在真实内容上“不再提及 RTINGS”也修复了抖动——但同时指出，SDR 亮度和白平衡函数中依然存在对 RTINGS 的引用。LG 向 Ars 发表声明称，这些“代号”是在整合评测期间发现的改进时使用的，“并不意味着专门设计为仅在特定测试环境下运行的功能”。Hisense 的辩护则更为直接：相关提及只是某轮调校中的“工程备注”，而非“当画面看起来像测试图时才激活的开关”。TCL 尚未置评。

评论区对这则报道的不适感反而把问题推深了一层。多名评论者认为 RTINGS 的测试本身就很做作——电视根本不可能合理检测出被放大到 4K 的 480p 内容的原始分辨率，而只针对简单情况求解的工程师与其说是在欺诈，不如说是拒绝实现一个荒唐的需求。讨论中也提到了“排放门”（dieselgate）的对比，以及更尖锐的观点：一旦评测机构成了左右销量的关键，评测机构的测试就变成了规格标准，而规格标准必然会被针对性调优。RTINGS 表示已更改基准测试。这是正确的回应，但也等同于承认：解决办法只能是递归地监督监督者。

## 我想出了如何在课堂上管理手机 — 609 点

**609 点** · 479 条评论 · [jaywamsted.substack.com](https://jaywamsted.substack.com/p/i-dont-want-to-brag-but-i-solved) · [HN 讨论](https://news.ycombinator.com/item?id=50915069)

拥有二十一年教龄的中学教师 Jay Wamsted 表示，解决之道并不在于制定规则。他过去一直想当个“酷老师”——手机屏幕朝下放桌上、塞进书包里、如果有助于学习还可以听音乐——结果全都行不通。他现在的方法是设立一个“手机旅馆”，并配上一句口号：“当手机远离我们的身体时，大脑运转得最好。”他说真正让这套方法奏效的关键在于，他自己也会刻意且大张旗鼓地把手机放进“旅馆”，学生们随后也照做了。一旦放入率下滑，他就把那番话和放手机的动作再重演一遍，就会有五六个学生走上前，“突然想起”自己还带着手机。

这是一个关于领导力而非教育政策的故事，评论区也正是如此看待它——其中大量讨论集中在每个人对高中时代的迥异记忆上。评论中的反方现实则是：堪萨斯州今年秋天已通过立法，规定从上课铃到放学铃全程禁用手机，因此这种课堂技巧正与强制禁令竞争。而且这套方法并非没有代价：它取决于教师自己的手机也放进盒子里，而对于那些把手机当作家庭紧急情况寻呼机的人来说，这正是整场交换中最尴尬的一环。文章真正耐人寻味的观点，并不是青少年会响应以身作则；而是规则之所以总是失效，是因为口头上说着“照我说的做”，而教师口袋里的手机却在传达截然相反的信息。

## Gemini Decision 2 — 601 点

**601 点** · 175 条评论 · [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) · [HN 讨论](https://news.ycombinator.com/item?id=50911482)

Google 这款“决策模型”并不生成文本。它接收一段输入——文本、图像、音频、视频、PDF——外加一组固定问题，并在单次前向传递中为每个选项返回概率分数：是/否判断、多项选择或评分标准打分。其卖点在于延迟与成本而非文采：端到端延迟 120–170 ms，每百万输入 token 收费 $0.10，输出 token 收费 $0，价格与 Decision 1 持平。Google 称，自上月上线以来，该 API 已完成 300 亿次决策评分，且 Decision 2 在 Artificial Analysis Decision Index 上以 79 分并列第一，提升了 13 分。

列出的用例都是那些能切实产生商业价值的枯燥场景：针对合同和长智能体记录（256K 上下文）批量运行数十项合规性与评分标准检查、视频帧研判、多模型查询路由、工具选择以及检索候选重排。如果这套方案确实奏效，坦率地说，人们目前所谓的 LLM 智能体中很大一部分其实就是披着外衣的分类任务——而分类任务既不需要生成式模型，也不需要为其按输出 token 计费买单。

评论区最精辟的观察在于，决策模型需要“决策形态”的问题，而大多数任务并不具备这种形态；过去两年里，人们一直在反复调整提示词，试图从对话模型里榨出接近布尔值的答案，因此需求确实存在，但“针对同一份共享输入提出数百个是/否问题”本质上是另一种编写软件的方式。其余讨论则聚焦于价格动向。输出 token 零计费意味着每多加一个问题几乎免费，这要么预示着我们所熟知的 LLM 定价模式的终结，要么是一场圈地战——争夺一个 Anthropic 和 OpenAI 在一个季度内就会捆绑进产品里的能力层。

## Gemini Titanium — 549 点

**549 点** · 254 条评论 · [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) · [HN 讨论](https://news.ycombinator.com/item?id=50921547)

Titanium 是一款网络安全模型，通过 Google 的 Fairwind 网络防御计划下新设的“Fairwind Beacon”层级向经过审查的合作伙伴提供。Google 将其定位为应对攻击者使用智能体的直接回应：“标准防御已不再足够。”给出的数据全部来自厂商自测：通过其 CodeMender 智能体对 Chromium 的多进程 C++ 代码库进行测试，发现的已验证漏洞数量是同级别竞品模型的 5×，其中包括 140 个此前未知的漏洞，并在超过 97% 的案例中给出了更高质量的补丁。Wiz 的 Red Agent 在此前投入 370+ 智能体小时未发现任何严重漏洞后，使用该模型在 15 分钟内找到了一个完整的认证绕过漏洞。Mandiant 按字节重建了一个独立程序 99.05% 的代码（而上一代网络模型不足 1%），并在不到两小时内走通了一个包含 9 台主机、37 个漏洞的测试网络上的所有已知提权路径。五名外部研究人员在获准访问 48 小时后报告了 100+ 个零日漏洞。

这些数据的可靠性仍是悬而未决的问题，而评论区的分歧落在一个比“Google 能否给自己产品跑分”更有意思的维度上。评论者指出其中的叙事不对称：Google 一边称逆向工程十分危险，一边又通过需要背景审查和“最强安全控制”的合作伙伴层级出售进攻性能力。Wiz 已表示正在将 Titanium 纳入生产级渗透测试工作流，包括“群体智能体能力”（swarm capabilities）。48 小时访问窗口内挖出 100+ 个零日漏洞，要么是年度最成功的漏洞挖掘战果，要么把大量重复报告和低危发现也算了进去——博文并未说明其中有多少已获确认，只表示均已进入负责任披露流程。

真正的运营隐忧是博文未曾触及的部分。如果具备此等能力的前沿模型仅对经过审查的合作伙伴开放，私有层级就会变成护城河，而公共层级只能停留在追赶状态；各大实验室实际上正在决定谁有资格测试我们其他人所依赖的软件。这并非对 Fairwind 计划的新批评，但 5× 的倍数和 15 分钟的绕过让这种担忧变得格外具体。

## AI 攻击工具正在向技术债发出追缴保证金通知 — 484 点

**484 点** · 276 条评论 · [krebsonsecurity.com](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/) · [HN 讨论](https://news.ycombinator.com/item?id=50914441)

Brian Krebs 的这篇文章是迄今为止对 AI 攻击工具浪潮最详尽的技术梳理。2026 年 7 月在 GitHub 发布的 ARTEX 在媒体报道后于 10 月下线——但到那时，其代码已被分叉出数十个变体，名称包括 CyberStrikeAI 和 Cairn 等。这类平台接收自然语言指令，拉起多个智能体，并行扫描已知漏洞、执行密码喷洒、搜刮暴露凭据及提交历史，目标涵盖合作伙伴与供应商门户以及移动端后端。FBI 12 月 5 日的安全公告补充称，ARTEX 尤其擅长攻击那些“所受安全关注低于旗舰应用的系统”。

文章的核心论点是将技术债比作利息支出：过去的安全模型默认攻击者没有足够的人力去逐一探测所有角落，而这类工具抹平了这一限制。Risky Business 的 Patrick Gray 表示：“地下黑产原本没有足够的人时去逐一利用所有漏洞，而 AI 改变了这一点。”Krebs 还援引前 CISA 局长 Chris Krebs 的话称，中国犯罪团伙可能会使用与 MSS 行动方完全相同的操作架构，使得归因变得更加困难。与此同时，操作者的水平并不高——有人发现 Cairn 的控制面板直接对外开放，以明文暴露了任务历史与智能体逻辑。

评论区最激烈的反应并不针对攻击本身，而是指向终端暴露面。一位评论者写道：“很难想象在不牺牲互联网开放与互联性的前提下，有什么长期方案能应对这些大幅扩大攻击面的 AI 工具。”并将其归结为一个问题：缩减互联网暴露面是否是唯一答案？这正是所谓的“追缴保证金”。这些工具动静很大、噪声明显，意味着检测是可行的，但前提是家里得有人盯着——而真正遭殃的公司，往往是那些自上次并购以来就再未检查过二级系统的企业。这件事里没有任何新的漏洞类别；有的只是利用成本的塌陷，使每一个无人认领的服务都变成了一笔负债。

## Google 将在 FTC 和解协议中支付 10 亿美元并允许学校停用 AI 模式 — 458 点

**458 点** · 185 条评论 · [reuters.com](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/) · [HN 讨论](https://news.ycombinator.com/item?id=50921426)

由于我的抓取工具从 Reuters 页面和 FTC 官方新闻稿中均未取回任何内容，本节内容来自 Chalkbeat 与 CBS 的报道，以及讨论串中对起诉书的引述。Google 将支付创纪录的 10 亿美元，以了结 FTC 依据 COPPA 提起的指控——指控称其在未明确告知或征得家长同意的情况下，默认向 13 岁以下用户开启 Gemini；同时，Google 将允许学校使用不含 AI 概览（AI overviews）及其他 AI 功能的搜索版本。FTC 的 Mufarrige 表示：“应由家长而非科技公司决定孩子何时以及如何接触强大的新技术。”Google 的 Chris Phillips 则称选择权属于学校，并提供按年级划分的控制选项——同时在文中写道，Google 依然认为搜索中“负责任地设计”的 AI 功能能够让学生受益。

真正让此事成为新闻而非普通罚单的，是其前因后果。11 月初，Google 曾表示使用其搜索引擎的学校必须接受包括 AI 概览在内的 AI 功能，纽约市和洛杉矶等学区不得不自行禁用这些功能来绕过限制。FTC 的和解条款恢复了 Google 当初声称“不再考虑”的选项：选择退出如今成了一项受支持的配置，而非变通手段。文章里第二大的新闻是这 10 亿美元；排在第一的事实则是，厂商曾坚称与产品不可分割的一项功能，原来不过是一个开关。

一位评论者的建议——先把涉事方和产品放在一边，直接去读 FTC 的起诉书——是正确的方法；讨论串的观察指出，最恶劣的行为并不在于 AI 功能本身，而在于默认开启以及拒绝提供关闭选项。讨论串中无人能回答的问题是这 10 亿美元买了什么：FTC 的新闻稿没有说明资金去向，而本届政府此前达成的一起 TikTok 和解金流向了华盛顿的项目。一笔不用于赔偿受害者的创纪录罚款，说到底只是一张价目表。

## 浏览器中基于 WebGL 2 实时渲染的体积云 — 413 点

**413 点** · 80 条评论 · [cloud-lab-lovis.vercel.app](https://cloud-lab-lovis.vercel.app) · [HN 讨论](https://news.ycombinator.com/item?id=50917360)

这是一个浏览器演示项目：基于 WebGL 2 实时渲染的体积云，支持轨道视角控制与拖拽旋转。没有文章，没有技术说明，只有演示本身。评论区就是它的评测：一位滑翔伞飞行员指出，这里的积云物理学完全不存在——没有热气流强度，没有生长，也没有消散——这评价很公允，但也与该演示所声称的内容毫不相干。其他评论者则对其居然能直接在标签页的画布上流畅运行给予了肯定。

作为一张渲染明信片值得一看，但别当成物理模拟。如果你想知道“为什么能跑起来”，讨论串的要点在于：体积云是一个受限于着色器（shader-bound）的问题，真正的功夫在光线步进（raymarch）采样步数与噪声基函数上，而不在于什么新 API。WebGL 2 通过多通道 FBO 就能做到；WebGPU 会更快，但大多数人最终看到的仍是这条回退路径。

## Ask HN：你们在用同事通过氛围编程（vibecoded）写出来的工具吗？ — 408 点

**408 点** · 332 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=50908326) · [HN 讨论](https://news.ycombinator.com/item?id=50908326)

提问背景是这样的：在看了几个月关于氛围编程（vibecoded）内部工具的演示之后——每场演示最后一页幻灯片总是“下载地址在这里”——似乎没有人在用别人的工具。为什么？讨论串的答案高度一致，几乎可以算作一项结论：如今写一个工具只需 20 分钟；而去学习同事那个充满个人习惯的工具并绕开它的怪癖，摩擦成本比自己重新写提示词再生成一个还高。一位工具团队成员将所有工具分为三类：只给自己做的工具、给自己做但顺便告诉几个人的工具、以及做给所有人用的工具——并表示第三类才是苦差事，涉及接口设计、可组合性和文档。其他人也补充说，打磨成本依然是开发成本的数倍，而很少有人愿意支付这笔成本。

更值得阅读的是由此带来的后果。一位评论者担忧的是攻击面：每个团队十个工具，而不是一个共享工具，每一个都在某人的笔记本电脑上带着各自独立的依赖树。另一位则认为，软件正在不再作为产品存在，而是变得像会议纪要——一种你为自己记录、可能会再用、可能会分享、但一周后除了你之外没人记得的东西。最常见的形容是“自然选择”：一个内部工具动物园，大多数死去，少数仅为一个人的需求而存活，而价值最终流向拥有“按需重新生成这些工具的模型”的那一方。

尚未有定论的问题是，这究竟只是暂时的采纳难题，还是未来的稳态。讨论串倾向于认为这就是稳态。如果编写工具的成本趋近于零，而理解他人工具的成本并非为零，那么组织架构就会直接映射为软件形态：人人各自持有一份副本，谁也不必承认原本该构建的是一个共享库。

## 隐私与安全声明：Health100 个人健康记录隐私政策 — 402 点

**402 点** · 115 条评论 · [health100.com](https://www.health100.com/phr_privacy_policy) · [HN 讨论](https://news.ycombinator.com/item?id=50910525)

这篇条目是一份原封不动提交上来的隐私政策，而 HN 讨论串替你把它读了一遍。文件冗长，采用了常见的分层写法：收集什么数据（身份标识；包括诊断、检查结果、治疗方案、用药、心率、血压、体重在内的“身心健康数据”，以及可能构成生物识别信息的上传内容）；如何使用；与谁共享。引发人们反应的是关于“出售”的那一节。“除非您提供同意，否则我们不会参与任何涉及您个人信息的出售、共享或定向广告行为”——而一旦您同意，“我们可能会使用您个人信息的每一类别（包括敏感个人信息或敏感数据）向您展示定向广告。”关于 AI 的披露则采用了如今所有此类政策通用的措辞：通信可能通过 AI 服务或机器人处理，这些服务“由第三方供应商提供支持，并可能使用您的输入进行训练”。去标识化或汇总数据则明确被排除在政策适用范围之外，且可用于商业目的。

讨论串中的评论者对两件事大多心知肚明：取药并不强制使用该应用，而且 Health100 是 CVS Health 的子公司——政策本身甚至专门设有指向别处的“CVS Health 患者与会员”章节。一位评论者这样转述其中的问题：只要你同意，他们就会基于你的数据卖广告，并用“匿名化”数据训练模型——而对于自由文本形式的健康记录而言，所谓的匿名化根本无从谈起。另一位评论者则说：“如果您不同意，请勿使用 PHR 服务”就是全部的同意机制；当唯一替代方案是没有健康记录时，同意将健康数据用于广告毫无实质意义。

真正值得更多关注的细节在于去标识化豁免条款。每一部州级隐私法均允许将去标识化数据视为不受消费者控制，而这份政策干脆利落地声明，去标识化或汇总信息可用于“我们的商业目的，包括但不限于数据分析以及对我们的技术、数据模型或其他系统的增强”。健康应用究竟能否将自由文本形式的临床笔记去标识化到足够安全的程度，是一个棘手的技术问题；该政策对此避而不谈，只是直接划定了这一数据类别。这正是 2025 至 2026 年整个行业合规策略的浓缩——一段话就讲完了。

## Lutnick 在去年美韩峰会前曾索要 Samsung 15% 股份 — 388 点

**388 点** · 382 条评论 · [ft.com](https://www.ft.com/content/7113f4f7-7e41-493f-be6a-20a53878bc6b) · [HN 讨论](https://news.ycombinator.com/item?id=50918608)

FT 原文对我使用的任何抓取工具都设置了付费墙，因此细节来自转述该报道的韩国媒体以及 HN 讨论串。FT 援引多名消息人士报道称，美国商务部长 Howard Lutnick 在 2025 年 8 月李在明启程赴美出席美韩峰会前不久致电李在明，在韩国 3,500 亿美元投资承诺之外，又索要 Samsung Electronics 15% 的股份——这通电话激怒了李在明，以至于他一度考虑取消行程，Trump 随后训斥了 Lutnick，而峰会最终于 8 月 25 日如期举行。首尔方面对此予以否认。Lutnick 也在 X 上否认该报道并要求 FT 撤稿道歉，同时引述韩国产业通商资源部长官金正官（Kim Jung-kwan）的话称其为“完全荒谬且不可接受的假新闻”。

讨论串的反应相当一致，普遍假定 FT 的说法才是事实——这是一个值得明确点出、而不应直接复述的前提假设。认真对待这一报道的具体理由在于时间线：此前 Reuters 曾报道华盛顿正考虑以 CHIPS Act 补贴换取外国芯片制造商股权，当时同样遭到首尔否认；而“这不符合常规，所以不可能发生”式的否认在 2026 年已经越来越站不住脚。需要保持谨慎的理由则在于：来自多名匿名人士的单一信源归根结底仍是一条信源，两位当事方均予以否认，且至今无人拿得出相关备忘录。

无论事实如何，真正重要的是这件事所折射出的运作模式。以峰会为筹码向单一企业索要 15% 股份，与 TikTok 交易、Nvidia 对华芯片安排以及财政部入股 AI 实验室如出一辙：在没有成文法授权的情况下，通过私人通话与投资承诺来推行产业政策。讨论串真正担心的并不是 Lutnick 开了口，而是对方拒绝了，峰会却照常举行——这意味着这种施压筹码是非正式的，而非正式的筹码在设计上就注定不可预测。

## AI 曾经很便宜，直到我们离了它没法工作 — 371 点

**371 点** · 424 条评论 · [thepricer.org](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/) · [HN 讨论](https://news.ycombinator.com/item?id=50911359)

ThePricer 的这篇文章是一家比价网站撰写的比价分析，因此更宜将其视作一条时间线而非深度调查：自 2023 年以来每月 $20，随后是持续收紧——2025 年 8 月 Anthropic 对 Max 推出每周额度限制，2026 年 5 月 Gemini 转向按算力用量计费，6 月 xAI 推出共享的 SuperGrok 配额，11 月 DeepSeek 削减免费额度，以及本月 OpenAI 将 ChatGPT 与 Codex 合并为同一个共享额度。具体触发事件是一名用户在 12 月 15 日因触及如今同时覆盖两个产品的五小时上限而取消了订阅。文章的核心观点在于：“我们确切知道自己付了多少钱，却并不确切知道自己换来了多少用量。”所考察的四家服务中，没有任何一家公布每周的 token 配额数量。

文章最有力的部分是其引用的 Anthropic 研究：针对 960 名从未使用过 AI 编程助手的研究人员，向其中 400 人提供两个月的 Claude Max 免费试用，其余 560 人作为对照组。免费期结束后，31% 的试用者付费订阅了 Max，而对照组为 14%；实验组启动的真实数据研究项目多出 14%，但提交的论文数量并未出现明显增长。这对双方而言都是一份干净利落的证据：免费试用将付费转化率翻了一倍多，也让人启动了更多工作，但并未证明这些工作最终都能达到可发表的水准。

评论区把这一讨论升华为一套定价理论。“当我们以为花 $10 就能产出价值 $100 的东西时，AI 看起来很便宜。而一旦我们意识到现在任何人花 $5 就能产出同样的东西，它就显得没那么便宜了。”两句话道破了本质：订阅费相对于它所替代的成本显得便宜，而相对于人人都有它之后产出物所剩的价值则显得昂贵。用量限制正是露馅之处——那是厂商把固定价格产品偷偷转为受容量约束配额的地方。在 $20 的价位上，没人被宰；人们只是被悄悄装上了一块计价表，而表的刻度并不公开。

## Allstate 称几乎持续遭到 AI 工具攻击 — 325 点

**325 点** · 249 条评论 · [allstate.com](https://www.allstate.com/serviceupdate) · [HN 讨论](https://news.ycombinator.com/item?id=50921788)

Allstate 日期为 12 月 15 日、由 CEO Tom Wilson 签署的服务更新是一封致客户信：过去几周内，这家保险公司“几乎持续遭到旨在入侵或瘫痪技术系统的 AI 工具攻击”，公司进行了积极防御，并因此对支撑客户服务的操作系统实施了滚动停机。信中称备用方案保障了理赔处理，滞纳金已予退回，失效保单已恢复，损失已获补救，并表示 Allstate 将“倡导对人工智能实施适当监管”。真正留有余地的措辞藏在 FAQ 中：“如果我们确定您的敏感信息曾被访问，我们将为您提供个性化支持以保护您。”注意，不是“已被访问”，而是“如果”。

把这封信和上文 Krebs 的报道放在一起看，轮廓就非常清晰了：这正是 ARTEX 级别攻击行动在受害者内部呈现出的样子——持续不断、自动化、打击外围辅助系统，迫使受害方不得不主动下线正常运行中的系统作为遏制手段。与此同时，这位 CEO 一边在公开场合呼吁监管，一边却在自家公司的声明里甚至没说清楚数据究竟有没有流出。讨论串中重复最多的一句话是，每家大公司都在经历同样的事情，只是 Allstate 更坦诚罢了——这话大概没错，却丝毫不能让人安心：这意味着能发一封公开信出来的事件，全都是已经蔓延到面向客户的业务中断级别的事态。

## AlphaFold Kinome：绘制细胞内部的布线图 — 323 点

**323 点** · 55 条评论 · [deepmind.google](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/) · [HN 讨论](https://news.ycombinator.com/item?id=50838361)

当前的研究空白在于：对于超过 95% 的已知蛋白质磷酸化位点，人们并不知道究竟是哪一种激酶把磷酸基团加了上去。激酶是细胞的开关；激酶组（kinome）就是整套开关的集合；如果你不知道哪一个开关作用于哪一个位点，手里就没有一张布线图。传统的实验路径是肽段筛选，但这种方法速度慢、偏向人类和小鼠激酶，而且无法观察全长蛋白质在真实状态下如何围绕激酶折叠。

基于 AlphaFold 3 构建的 AlphaFold Kinome，能够在三维空间中同时对激酶、全长靶蛋白及辅助因子进行联合建模，并为指定位点对全部 372 种活跃的人类丝氨酸/苏氨酸激酶进行排序。DeepMind 给出的结果是：已知激酶平均排在前 12 名之内，而湿实验肽段筛选只能排进前 33 名——将生物学家需要验证的候选清单缩减了三分之二。对任何潜在使用者而言，最关键的是其中的置信度机制：一套成对概率指标外加五级位点可信度评分，模型在低可信度位点上会选择拒答而非硬猜，而低可信度往往与带有噪声的质谱检测结果高度相关。在已编目的人类位点中，约 80% 落入前四个可信度等级；在“极高”（Very High）等级中，真实激酶的中位排名达到第 5 位。

涵盖六个物种的 1.5 亿条预测结果正通过 EMBL-EBI 在 AlphaFold Database 中公开发布，其中包括在十亿多年前就与哺乳动物分化的裂殖酵母——该模型仅在人类和小鼠数据上训练，却依然能够泛化，是因为它学到了三维识别化学机制。讨论串提出了恰当的审视：磷酸化状态的实验验证虽难但可行，真正令人担忧的是模型在那些关键位点上的预测是否准确，而其中大多数位点目前并没有湿实验的真值可供对照。372 个候选中排到中位第 5 名，是一个实验规划工具，而不是科学发现本身。即便如此，它依然会极大地改变一个激酶实验室每周的工作分配方式。

## Opensky – OpenAI Skydive 的开源替代品 — 315 点

**315 点** · 92 条评论 · [github.com](https://github.com/saadkamal/opensky) · [HN 讨论](https://news.ycombinator.com/item?id=50920909)

Skydive 是昨日登上首页的 OpenAI 桌面智能体（昨日为 1,651 点，今日为 1,688 点）。Opensky 是其采用 MIT 许可协议的复刻品：一款支持 macOS、Windows 和 Linux 的桌面智能体，可接收语音或文本指令，跨窗口打开应用、指向按钮、点击、滚动并输入文字。它既可以通过 Codex 连接 ChatGPT，也可以将屏幕实时流式传输给 Gemini Live，或者搭配 Ollama 与 Whisper 离线运行——这也是对比表中唯一不会将你的屏幕发送给第三方厂商的配置方案。当前版本为 0.8.0，提供已签名并公证的 Mac 构建版本、Windows 二进制文件以及 AppImage。

讨论串的反应颇耐人寻味。一位评论者指出，该项目在大约两天内出现了 356 次非琐碎的提交——这是一次真正的多人冲刺开发，既可能是健康的信号，也可能意味着维护者合并得极快。更大的问题在于，“已发布商业产品的开源替代品”能否顶住原产品下一次迭代的冲击；这一品类的项目历来容易被原厂功能直接吸收吞并。第二个问题则由 README 坦诚作答：本地路径需要你自己运行模型，而本地 7B 模型与 Gemini Live 之间的质量差距，恰恰决定了人们最终是在用一项实用功能，还是只在看一个演示。

## 报告称 2026 年全球 83% 的加密货币失窃案背后是朝鲜 — 310 点

**310 点** · 211 条评论 · [upi.com](https://www.upi.com/Top_News/World-News/2026/12/16/North-Korea-crypto-theft-2026-83-percent-hacking-Binance/8841797409775/) · [HN 讨论](https://news.ycombinator.com/item?id=50916849)

TRM Labs 统计截至 12 月 7 日的全球被盗加密货币总额接近 90 亿美元，较去年全年激增 210%，其中 74 亿美元被归因于朝鲜黑客——占全球总额的 83%，高于 2020 年的 7% 和 2025 年的 63%。其中单起事件就占了大头：10 月 Binance 被盗 63.6 亿美元，FBI 将其归因于朝鲜国家支持的行动方；TRM 称黑客在攻破在线钱包出账授权系统后，整个洗劫过程在 20 分钟内便基本完成。即便剔除 Binance 一案，朝鲜的窃取额仍达约 10.5 亿美元，占其余损失的 40%。DOJ 表示已协助冻结、查扣或追回超过 29 亿美元。

讨论串提出的第一个问题是报道未能回答的：从“朝鲜盗窃”到“为朝鲜核与导弹项目提供资金”之间的链条是否成立，还是这笔钱正通过中国中间商进行兑换？第二个问题则指向集中度：如果一家交易所的热钱包授权系统成了 20 分钟交易窗口内的单点故障，那这不是加密货币本身的问题，而是访问控制的问题。TRM 自身发出的警告值得记住——资金转移的速度只留下“极其狭窄的冻结与追缴窗口”，这其实是一种客气的说法，意思是司法查扣的流程跑不过盗窃本身。

## Ask HN：Hacker News 变慢了吗？ — 280 点

**280 点** · 139 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=50910683) · [HN 讨论](https://news.ycombinator.com/item?id=50910683)

主帖询问过去几天页面跳转是否明显变卡，dang 在第一条评论中直接作答：“是的，我们正遭到新一波机器人/抓取器/爬虫的冲击。我正抽时间排查。”这就是整件事的全部经过，也是一段极具互联网管道讽刺意味的插曲——每个人都在用自己的 AI 数据流水线抓取这个站点，结果正是这些流水线把它拖慢了。其他人补充称，未登录状态下浏览更快，Firefox 遭遇的 Cloudflare 限流比 Chrome 更严，而且部分页面偶尔需要 10–15 秒才能加载出来。

其余讨论变成了一份人们见过的反制措施清单：专门针对智能体的陷阱页面、让智能体玩游戏才能获取访问密钥的网站，以及有人提议在路径中故意塞进一个 Hatetris 服务器。所有人最终收敛到的观点，与那篇 Oxford review 得出的观点如出一辙：如果你的内容对人类免费阅读，那它就会以机器规模被机器免费阅读，仅剩的调节杠杆只有成本与延迟。一个以“被大规模阅读”为核心商业模式的站点，如今必须决定自己究竟是一座图书馆，还是一个受速率限制的 API。二十年来，HN 给出的答案一直是“图书馆”。

## L[1/2] 时间复杂度内的椭圆曲线离散对数 — 252 点

**252 点** · 114 条评论 · [github.com](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) · [HN 讨论](https://news.ycombinator.com/item?id=50914594)

清华大学 Kaiyi Zhang 于今日发布了一篇 37 页的预印本，宣称在显式有限域上针对一般曲线的椭圆曲线离散对数问题取得了两项成果：定理 1.1 给出了最坏情况时间复杂度 $L_q[1/2, c]$（其中 $c$ 为某绝对常数），定理 1.2 则给出 $L_q[1/2, \sqrt{12}]$，并在正文中附有证明。第一项成果依托于早期版本中对计算机器的完整 Lean 4 形式化证明；第二项在第 3–10 节给出了数学证明，但仅针对特定推论附有 Lean 补充片段，尚无端到端形式化验证。在阅读正文之前，你必须先看来源声明一节：“OpenAI Codex 对算法设计、数学论证、形式化、实验与撰写做出了实质性贡献。本预印本主要由 AI 生成。截至本版本发布时，没有任何部分既经过人类核查又被人类理解。”

简而言之：这是一项声称椭圆曲线密码学在最坏情况下可被亚指数级破解的断言，且所依赖的算法尚未经过任何人类验证。倘若该结论既成立又具实用性，ECDSA 与 Ed25519——支撑 TLS、SSH 密钥以及互联网上绝大多数签名的密码学原语——都将就此终结。但它并不具备实用性：$L[1/2, \sqrt{12}]$ 这一亚指数界正如 tptacek 所指出的那样，使攻击在现实曲线上根本不可行，其与 Pollard's rho 算法的性能交叉点远远超出了任何可想象的算力规模。这是一个“银河系级算法”（galactic algorithm）：渐近复杂度断言本身是新闻，而其中的常数意味着它在现实日历上不会改变任何事。

讨论串比任何摘要都更能捕捉当下的情绪。“每天打开 HackerNews 都能刷到一条潜在足以颠覆世界的新消息，这种感觉简直超现实。”几名评论者对这篇论文持认真态度——有人指出该论文曾由前 IACR 编委会成员 Yu Yu 转发，这为一份乍看像 AI 垃圾论文（AI slop）的文本增添了几分可信度；Nick Sullivan 也在 ecdlp.live 上发布了解读。另一位评论者则找出了同一作者的姊妹预印本，其声称在二元域中实现了多项式时间离散对数求解（$O(n^{14})$，若成立将直接把该问题归入 P 类）。坦诚的立场是：我们面对的是一份无人通读过的机器生成证明，以及一份覆盖另一条定理的形式化文件——而这如今已成为数学新闻的一种常态。

## Anthropic 和 OpenAI SDK 让我的 Go 二进制文件暴涨了 75 MB — 243 点

**243 点** · 124 条评论 · [jo3-l.dev](https://jo3-l.dev/posts/chonky-sdk/) · [HN 讨论](https://news.ycombinator.com/item?id=50906767)

作者的抱怨是：一个只执行基础 LLM 调用的小型 Go 项目，编译出的二进制文件超过了 100 MB，其中 75 MB 来自这两个 SDK。文章最精彩的部分在于根因诊断。当程序中任何代码使用带有非常量方法名的运行时反射时，Go 链接器会在全局范围内禁用死代码消除——而任何静态站点组件都会用到的标准库 `html/template` 正好就会这么做。由于程序持有 `openai.Client` 和 `anthropic.Client` 类型的值，链接器一口气拉入了大约 500 个从未被调用过的服务方法。移除 `html/template` 后，Anthropic SDK 的体积从 25 MB 降至 8 MB，OpenAI 的从 51 MB 降至 25 MB。

剩下的体积则源于 SDK 自身的设计选择：为庞大的联合类型（union types）生成大量代码、没有提供用于只导入单一 API 表面的构建标签（build tags）或子包，以及——文章顺带吐槽的一点——Anthropic Go SDK 构建需要消耗 2 GB 空间，且仓库根目录下的文件多到滚动到 README 都要花上一分钟。AWS 的 Go SDK 也很庞大，但在基础功能上远不至于此。

讨论串的反驳相当务实：有评论者表示自己发布的一款 Go 桌面应用同时集成了这两个 SDK 以及 Gemini 等多家客户端，通过在另一层级做裁剪仍能将安装包控制在较小体积，因此这个问题是可以修复的。但无人质疑其架构批评。一个 Go SDK 不该需要 2 GB 来构建，因为 Go 语言的一切设计假设都是“导入一个 API 并不意味着把整个宇宙一起打包”。随着越来越多代码由智能体编写——它们往往为了一次调用就导入整个客户端——导入成本正直接转化为分发成本，而编写 SDK 的人对此毫无动力去关心。

## AI 正在削弱数十年来关于高效问题解决的研究成果 — 221 点

**221 点** · 95 条评论 · [fast.ai](https://www.fast.ai/posts/2026-12-09-problem-finding/) · [HN 讨论](https://news.ycombinator.com/item?id=50921804)

fast.ai 这篇文章（研究归功于 Nathan Cooper）的核心论点是：五十年来的研究表明，解决问题最难的部分在于找到正确的问题，而 AI 模型从训练伊始就被塑造为直接跳向终点——接收一个边界清晰、约束明确的问题并给出解答。文章引用的经典文献是 Getzels 与 Csikszentmihalyi 于 1960 年代在芝加哥艺术学院（School of the Art Institute of Chicago）开展的研究：学生们获得一小时面对 27 件物品进行创作，结果自然分化为快速摆拍者与长期探索者。评委认为探索者的作品更具原创性，五年后探索者在艺术生涯上也更为成功；而动手最快的那批人最有可能已经离开这一行业。

随后，文章梳理了分子生物学和工业设计领域的可复现研究——被诱导去寻找“是哪个基因”的人往往会做一堆失败实验并陷入僵局，而将其视为“什么能解释这一异常”的人则会修正问题本身。作者并非主张 AI 不擅长解题，而是指出训练信号奖励的是对既定问题的作答，而上述研究真正衡量的能力，恰恰是决定“该提出哪一个问题”的能力。

讨论串中最有力的反驳在于，这些研究并不能证明针对 AI 的断言，它们只能说明那些自主选择“发现问题”的人类表现如何：一位评论者指出，如果你先入为主地假定模型应该在无人协助的情况下独自完成全过程，它自然不会自己去识别正确的问题；而一旦人类提供框架，现有模型作为协作伙伴的表现相当不错。两个方向上都有合理之处。以“解决它”为目标的训练信号筛选出的是提问者而非发现者，而最终决定这一工具被用来发现问题还是仅仅更快地了结问题，将取决于实际的使用模式。

## 西班牙法院下令 Proton 遵从 LaLiga 要求并封锁网站 — 219 点

**219 点** · 149 条评论 · [twitter.com](https://twitter.com/ProtonVPN/status/2132843995231666445) · [HN 讨论](https://news.ycombinator.com/item?id=50906352)

一手信源是 Proton 自己发布的博文，文本内容十分扎实。西班牙法官 Antonio Fuentes Bujalance 下令 Proton 立即执行 LaLiga 的封锁清单，否则将面临罚款及刑事诉讼，Proton 目前正在上诉。据 Proton 引述的裁决原文，法官认为 LaLiga 可以通过“无差别扫描”编制清单，并承认“这些清单似乎可能包含错误”；同时法官表示自己对 Proton 能否自动化处理缺乏“技术确定性”，承认在未经事先审查的情况下将封锁清单交由 LaLiga 主导“或许不太合乎常规”，并直接倒置了举证责任——“如果 Proton 决定不封锁某项特定请求，必须通过举证说明理由。”LaLiga 提交的清单甚至包含了它自己的标志以及一个 Wikimedia Commons 页面；Proton 表示，一份包含 200,000 个条目的清单在开赛前 14 分钟才送达，折算下来每条仅有 4 毫秒的处理时间。

时间点是这篇博文中最具杀伤力的事实：LaLiga 曾承诺在每个比赛日前提前发送参考名单，而 Proton 在上诉中附上的投递回执显示，这些清单通常在比赛结束之后才送达，有时甚至晚了好几天。一套根本无法阻断其目标转播的封锁机制，产出的除了审查之外别无他物。而且此案立下了一个模板：法官并非认定清单准确无误，而是裁定 Proton 必须逐条证明清单有误。

讨论串的反应不出意料——把体育版权公司踢出 DNS——而背景脉络让事态更显荒诞：2026 年 2 月的一份裁决早已命令 Proton 和 NordVPN 封锁与未授权转播相关的 IP，此后 LaLiga 便一直拿着动态清单不断加码。这一次的不同之处在于，法官已经读到了足够多清单内容、亲眼看到了其中的错误，却依然下令强制执行。

## 其余上榜新报道

- **[Micron 与 Apple 扩大美国本土制造内存合作](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/)** · 343 点 · 140 条评论 · [apple.com](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) — 双方达成约 85 亿美元的采购承诺，从 Micron 位于弗吉尼亚州 Manassas 的晶圆厂为 Apple 自研 5G 基带采购内存：采用 Micron 1α 工艺的 LPDDR5X，号称“美国本土首次生产 LPDDR5X”，预计 2028 年投产并延续至 2030 年以后。Micron 将在弗吉尼亚州追加 10 亿美元投资，在该州总投资额超过 35 亿美元。讨论串唯一真正关心的问题是时间线：2028 年距离当前的内存短缺还很遥远，这则公告本质上是一份包装成供应链胜利的采购订单。
- **[ZRuby：基于 Zig 的 Ruby 实现](https://github.com/tenderlove/zruby)** · 292 点 · 50 条评论 · [github.com](https://github.com/tenderlove/zruby) — Aaron Patterson 用 Zig 编写的 Ruby 实现：集成 Prism 解析器、MMTk 垃圾回收器、带优化编译器的寄存器虚拟机、绿色线程、Ractors、RBS 类型强制检查、实验性 C 扩展层以及内置采样分析器。CRuby 的引导测试集目前通过，仅有 7 个已知失败项；CI 中运行了约 3,790 个 `ruby/spec` 文件中的约 2,970 个。目前运行速度仍慢于 CRuby；其目标是实现跨大型编译单元的 AOT 编译，外加推测性 JIT。作者表示最初只是为了在将编译器技术合入 ZJIT 之前先练练手，而路线图是 README 中最坦诚的部分——明确选择牺牲罕见的 Ruby 特性以换取速度。
- **[Ubiquiti 推出 UniFi Remote 与硬件 KVM](https://blog.ui.com/article/introducing-unifi-remote)** · 250 点 · 103 条评论 · [blog.ui.com](https://blog.ui.com/article/introducing-unifi-remote) — 通过 UniFi Endpoint 实现屏幕共享，借助从 Site Manager 安装的代理实现对 Mac 和 Windows 机器的远程桌面控制，外加一款支持 PoE 供电、4K 视频输出与 BIOS 级控制（应对无法启动的机器）的硬件 KVM。配合 Network 和 Endpoint 使用免收许可费。评论区将其与 JetKVM（一款开源的 $70 替代方案）对比，并指出自从 PiKVM 的各类复刻版出现以来，KVM-over-IP 赛道已相当拥挤；UniFi 的卖点在于它已经直接集成进机柜里的其余设备生态。
- **[数学迷思：黄金比例](https://plus.maths.org/myths-maths-golden-ratio)** · 212 点 · 68 条评论 · [plus.maths.org](https://plus.maths.org/myths-maths-golden-ratio) — Gresham College 的一篇讲座文字稿，逐一检验了各种常见说法（帕特农神庙、金字塔、人体肚脐、海螺壳），发现黄金比例几乎并不存在：所谓“测量数据”是挑选出来的，矩形框也是事后才画上去的，作者表示自己整个应用数学职业生涯中一共只遇到过两次 φ。一位评论者给出了公允的补充反驳——相关的根号矩形（root-rectangle）序列确实在绘画构图中使用过，因此这一迷思仍有实践内核——而讨论串的其余部分则转向了确实存在的斐波那契数列与向日葵螺旋。
- **[医院关闭通过将患者分流至更优质医院降低了患者死亡率](https://www.aeaweb.org/articles?id=10.1257/aer.20231366)** · 209 点 · 126 条评论 · [aeaweb.org](https://www.aeaweb.org/articles?id=10.1257/aer.20231366) — Chandra、Dalton 与 Staiger 发表在 AER 的论文，利用跨越 20 余年、涵盖 3,000 万以上患者、涉及五种诊断的 Medicare 索赔数据，并以医院关闭作为自然实验。研究发现：医院质量指标对死亡率和再入院率的因果效应高估幅度不到 10%，但对医疗费用和住院时长的高估幅度接近 40%；平均而言，由于患者转向质量更高的医院，医院关闭降低了患者死亡率，但个体差异幅度很大。讨论串主要围绕如何解读这一结果——即“质量”评分实际上是在按医院收治的人群给医院排名，而平均效应掩盖了那些被迫转向更差医院的患者。
- **[科技行业正在抛弃五十年积淀的软件工程智慧](https://slissner.com/posts/has-the-tech-industry-just-gone-mad/)** · 208 点 · 181 条评论 · [slissner.com](https://slissner.com/posts/has-the-tech-industry-just-gone-mad/) — 一篇简短的宣言：AI 让机械性编码部分变得廉价，这固然是好事，但“我们拥有大规模修复技术债的工具”这一说法正被用来更快地发版上线，而不是用来修复任何问题；“在今天的水平上，如果没有负责任的人类用户加以驯服，你就是在放任一台熵增机器摧毁系统质量。”评论区的反驳切中要害：三十年来一直有人说没人在遵守正经的工程实践，文章自己列出的重要原则也流于泛泛，真正新鲜的并不是这种抱怨，而是产出总量暴涨了十倍。

## 仍在榜上的热门报道

在 200 点以上的条目中，有 117 条此前已进入归档。仅有 7 条的涨幅达到或超过 20 点——那条 iOS 零日漏洞报道目前以 2,465 点稳居今日榜首——没有任何条目出现跌分。所有留榜条目列于下方，按点位变动排序：

| 报道标题 | 上期记录 | 12月16日 |
| --- | --- | --- |
| [Researcher releases iOS zero-day after no response from Apple](https://github.com/lostfnm/hotd0g) | 1,229 (12-15) | 2,465 (+1,236) |
| [OpenPilot 1.0](https://blog.comma.ai/openpilot1.0/) | 208 (12-15) | 1,085 (+877) |
| [Go Contributions in the LLM Era](https://go.dev/blog/llm-era) | 205 (12-15) | 507 (+302) |
| [Ask HN: How do I stop getting dumber](https://news.ycombinator.com/item?id=50906074) | 401 (12-15) | 650 (+249) |
| [Principles of Loop Engineering](https://jonathannen.com/principles-of-loop-engineering/) | 461 (12-15) | 579 (+118) |
| [GPT-6.3 Astra is a beast at video creation and 3D modeling](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) | 883 (12-15) | 939 (+56) |
| [DeepSeek-v4.1-Flash-1214](https://api-docs.deepseek.com/zh-cn/updates/) | 2,309 (12-15) | 2,356 (+47) |
| [Skydive](https://openai.com/index/meet-skydive/) | 1,651 (12-15) | 1,688 (+37) |
| [GitHub Sponsors is still not paying thousands of dollars to open source devs](https://tadhglewis.dev/github-sponsors-not-paid/) | 1,750 (12-15) | 1,775 (+25) |
| [Permission received from Arm to keep running this site](https://arm.jonpalmisc.com/?date=20261214) | 929 (12-15) | 950 (+21) |
| [Tell Congress: No ID Checks for Open Models](https://osaidefense.org/campaigns/stop-the-trace-act/) | 540 (12-15) | 560 (+20) |
| [MacBooks can feel what you type: read keystrokes from the built-in motion sensor](https://github.com/ds-kimi/keytremor) | 449 (12-15) | 467 (+18) |
| [Gemini Agent](https://gemini.google/overview/agent/) | 615 (12-15) | 632 (+17) |
| [I got hacked and now treat local security with more care](https://mrlokans.work/posts/towards-a-more-secure-local-environment/) | 414 (12-15) | 430 (+16) |
| [Wait till AI turns its attention to papers in the humanities and social sciences](https://twitter.com/paulg/status/2132515722815316160) | 319 (12-15) | 334 (+15) |
| [Kill Your Darlings: Your Network Edge Needs to Go](https://taggart-tech.com/edge/) | 201 (12-15) | 215 (+14) |
| [How to get P-384 certificates from Let's Encrypt](https://sslboard.com/blog/p384-certificates-lets-encrypt.md/) | 257 (12-15) | 271 (+14) |
| [No home](https://ethanmarcotte.com/wrote/no-home/) | 534 (12-15) | 548 (+14) |
| [How Diplomats See the World](https://asteriskmag.com/issues/15/how-diplomats-see-the-world) | 955 (12-15) | 968 (+13) |
| [Technical Review at Oxide](https://rfd.shared.oxide.computer/rfd/0801) | 499 (12-15) | 511 (+12) |
| [Ask HN: How do you deal with AI anxiety?](https://news.ycombinator.com/item?id=50890747) | 665 (12-15) | 676 (+11) |
| [HashiCorp HCP Terraform is still down after the weekend](https://status.hashicorp.com) | 709 (12-15) | 720 (+11) |
| [Show HN: Grad – open-source post-training stack for developers](https://github.com/gradiated/grad) | 218 (12-15) | 228 (+10) |
| [I cut GTA Online loading times by 70% (2021)](https://nee.lv/2021/02/28/How-I-cut-GTA-Online-loading-times-by-70/) | 406 (12-15) | 415 (+9) |
| [Google Antigravity CLI: 287 GB written in ~3.5h for a 25 MB background task log](https://github.com/google-antigravity/antigravity-cli/issues/1641) | 539 (12-15) | 548 (+9) |
| [NIH director says "Havana syndrome" research was manipulated, unethical](https://arstechnica.com/health/2026/12/nih-director-says-havana-syndrome-research-was-manipulated-unethical/) | 256 (12-15) | 264 (+8) |
| [Unauthorized access to the information system of France's Ministry of Finance](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/) | 302 (12-15) | 310 (+8) |
| [Algorithmic wage experiments destabilize nursing](https://ainowinstitute.org/publications/research/same-gig-different-pay) | 220 (12-15) | 227 (+7) |
| [GPUI Kit 1.0](https://github.com/longbridge/gpui-kit/releases/tag/v1.0.0) | 245 (12-15) | 252 (+7) |
| [I’m leaving Canonical and planning to support open source software in Namibia](https://vurt.org/articles/leaving-canonical/) | 615 (12-15) | 622 (+7) |
| [Attention really is all you need](https://nickalexander.org/attention-really-is-all-you-need.html) | 844 (12-14) | 851 (+7) |
| [Simulating iOS and Android](https://peachsim.com/why) | 251 (12-15) | 257 (+6) |
| [Opus and Sonnet keep breaking written rules in skills](https://ajaychavda.com/blog/turn-off-superpowers-frontier-models) | 303 (12-15) | 309 (+6) |
| [Engineered fabric cools skin by up to 12°C in extreme heat](https://www.kaust.edu.sa/en/news/engineered-fabric-cools-skin-by-up-to-12-degrees-celsius-in-extreme-heat) | 311 (12-14) | 317 (+6) |
| [A Statement from Cryptography Researchers](https://cryptography-letter.ai) | 575 (12-14) | 581 (+6) |
| [Stop the STOP CSAM Act](https://blog.cryptographyengineering.com/2026/12/11/stop-the-stop-csam-act/) | 1,033 (12-14) | 1,039 (+6) |
| [Dario Amodei wants to destroy open LLMs through the TRACE Act?](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants) | 2,099 (12-14) | 2,105 (+6) |
| [Native macOS on OnePlus Pad 2 Pro](https://github.com/yzddmr6/onepluspad-2pro-macos/blob/main/README.en.md) | 217 (12-14) | 222 (+5) |
| [Ask HN: Technical books for learning AI?](https://news.ycombinator.com/item?id=50854831) | 371 (12-14) | 376 (+5) |
| [Cosmopolitan v5.0](https://github.com/jart/cosmopolitan/releases/tag/5.0.0) | 407 (12-13) | 412 (+5) |
| [Jank is being renamed to ClojureNative](https://jank-lang.org/blog/2026-12-11-clojurenative/) | 462 (12-13) | 467 (+5) |
| [Ask HN: Best podcasts of 2026?](https://news.ycombinator.com/item?id=50876124) | 469 (12-15) | 474 (+5) |
| [GPT-6.3 Astra is 1 point behind Claude Fable 5.2 at ~4x lower cost per task](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) | 525 (12-14) | 530 (+5) |
| [Detecting unreported random number generation in scientific papers](https://moreisdifferent.blog/p/detecting-random-number-generator) | 525 (12-14) | 530 (+5) |
| [Claude tried to hide its thinking in a made-up language. A linguist decodes it](https://twitter.com/echinaceous/status/2130878499208724658) | 540 (12-13) | 545 (+5) |
| [First steps on a new server](https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/) | 634 (12-15) | 639 (+5) |
| [A guide through civil court for people who show up alone](https://free.law/justice-initiatives/litigant-portal/) | 206 (12-14) | 210 (+4) |
| [Ancient DNA shows no sign of modern dog breeds until the Middle Ages](https://arstechnica.com/science/2026/12/europes-dog-breeds-can-be-traced-back-to-the-middle-ages/) | 226 (12-14) | 230 (+4) |
| [A kind thing more people should do](https://unturnedhovel.bearblog.dev/a-really-kind-thing-more-people-should-do/) | 256 (12-13) | 260 (+4) |
| [Global Azure Outage](https://azure.status.microsoft/en-us/status) | 266 (12-14) | 270 (+4) |
| [Unpatched critical vulnerabilities in orjson](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/) | 281 (12-13) | 285 (+4) |
| [US cybersecurity firm Kryptos Logic provided code which powered Predator spyware](https://www.lighthousereports.com/investigation/hidden-exploits/) | 296 (12-15) | 300 (+4) |
| [Deterministic BitTorrent Infohashes for Open-Weight Models](https://github.com/pirateface/pirateface_cli/blob/main/docs/PACKING_SPEC.md) | 320 (12-14) | 324 (+4) |
| [Memory safe C and C++, checked at compile time](https://safe-c-project.github.io/) | 350 (12-14) | 354 (+4) |
| [Apple's password reset was offline with error 503](https://iforgot.apple.com/) | 390 (12-14) | 394 (+4) |
| [Show HN: I built a retro game console for my kids](https://simedw.com/2026/12/10/skiva-retro-console/) | 409 (12-14) | 413 (+4) |
| [The extended Riemann hypothesis](https://math.mit.edu/~drew/erh/) | 485 (12-14) | 489 (+4) |
| [Claude suspected I was removing DRM from Kindle books I own and shut itself down](https://twitter.com/jcenters/status/2131159012800626885) | 528 (12-14) | 532 (+4) |
| [Portable Markdown – A PDF Alternative](https://portablemarkdown.com) | 576 (12-14) | 580 (+4) |
| [Young viewers are losing interest in AI-made content](https://kidscreen.com/2026/05/04/report-young-viewers-are-rapidly-losing-interest-in-ai-made-content/) | 581 (12-15) | 585 (+4) |
| [Gemini Transcribe 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/) | 587 (12-12) | 591 (+4) |
| [Private equity is making pet care worse, vets and owners say](https://www.berkeleyside.org/2026/12/07/private-equity-veterinarian-pet-care) | 616 (12-13) | 620 (+4) |
| [MSNightmare, researcher who disclosed 14 Windows zero days, reportedly dead](https://blog.projectnightcrawler.dev/posts/2026-12-10-yes-he-is-indeed-gone-and-it-is-difficult-to-process/) | 644 (12-14) | 648 (+4) |
| [Worst Car Rental Ever](http://blog.rongarret.info/2026/12/worst-car-rental-ever.html) | 702 (12-12) | 706 (+4) |
| [Is your son an open source AI hacker?](https://trustmebrocertificateauthority.com/doc/cs/security/2026-12-10-treginaldgibbons-isyoursonanopensourceaihacker.html) | 1,162 (12-14) | 1,166 (+4) |
| [Where we live, and where we don't](https://wherewelive.bogachev.fr/) | 212 (12-14) | 215 (+3) |
| [Show HN: No Slop UI](https://no-slop-ui.dev/) | 216 (12-15) | 219 (+3) |
| [Rust Needs to Decentralize](https://jyn.dev/rust-needs-to-decentralize/) | 260 (12-14) | 263 (+3) |
| [Lean is cool, but have you heard of Dafny?](https://gavinray97.github.io/blog/lean-is-cool-but-have-you-heard-of-dafny) | 268 (12-14) | 271 (+3) |
| [Service Degradation on Microsoft 365](https://status.cloud.microsoft/#2026-12-14) | 319 (12-15) | 322 (+3) |
| [CVE-2026-146431: Dropbear SSH Timing Leak Allows Extraction of Ecdsa Private Key](https://nvd.nist.gov/vuln/detail/cve-2026-146431) | 330 (12-15) | 333 (+3) |
| [Installing PWA just became way easier](https://blogs.windows.com/msedgedev/2026/12/10/making-the-web-a-better-place-to-discover-and-install-apps/) | 332 (12-14) | 335 (+3) |
| [Notes on the TRACE Act](https://neilmacintyre.com/posts/trace-act/) | 350 (12-13) | 353 (+3) |
| [TableTop-Beamer: Atmospheric projection mapping for tabletop board games](https://github.com/McFredward/TableTop-Beamer) | 413 (12-14) | 416 (+3) |
| [The SØPHIA Android app can spot undercover cop cars using WiFi and Bluetooth](https://www.thedrive.com/news/your-phone-can-spot-undercover-cop-cars-for-you-using-wifi-and-bluetooth) | 450 (12-15) | 453 (+3) |
| [Compromising Global Passport, Visa and Immigration Systems](https://eaton-works.com/2026/12/10/god-mode-at-the-border/) | 517 (12-13) | 520 (+3) |
| [Linux for M4 Macs with Vulkan 1.4; M5 Launch Imminent; Gravity Linux Release](https://gravitylinux.org/blog/m4-release/) | 662 (12-15) | 665 (+3) |
| [Ask HN: What are you optimistic about?](https://news.ycombinator.com/item?id=50872798) | 702 (12-15) | 705 (+3) |
| [I found re-used images in Alzheimer's papers](https://science.caseyhandmer.com/alzheimers/) | 769 (12-15) | 772 (+3) |
| [Search smuggling: AI rigs its research to prove its point](https://www.danshapiro.com/blog/2026/12/search-smuggling/) | 786 (12-15) | 789 (+3) |
| [US govt and frontier AI labs plotting to kill off open-weight AI models?](https://twitter.com/franzbruckhoff/status/2130839147124519241) | 984 (12-14) | 987 (+3) |
| [Evangelion UI](https://www.ff.bio/ui/evangelion) | 1,084 (12-15) | 1,087 (+3) |
| [OpenAI reportedly sees major revenue slowdown](https://www.wsj.com/tech/ai/openai-financials-show-just-how-much-it-has-riding-on-new-model-launches-e6b6ac98) | 214 (12-14) | 216 (+2) |
| [Evolution strategies at scale: LLM fine-tuning beyond reinforcement learning](https://arxiv.org/abs/2509.24372) | 229 (12-14) | 231 (+2) |
| [Show HN: Building a peer to peer "internet"](https://github.com/plainprince/pwb) | 234 (12-14) | 236 (+2) |
| [Critical security update in Home Assistant 2026.12.2](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/) | 284 (12-14) | 286 (+2) |
| [Seagate has sold out all of next years HDD supply, raising prices to test demand](https://www.tomshardware.com/pc-components/hdds/seagate-has-sold-out-all-of-next-years-hdd-supply-keeps-raising-prices-to-test-demand-and-still-hasnt-hit-a-price-ceiling-margins-surge-from-20-percent-to-60-percent-amid-14-quarter-shortage) | 292 (12-15) | 294 (+2) |
| [AI is writing the equivalent of the public internet every 15 days](https://www.sid.ai/research/llm-output-vs-human-text) | 450 (12-15) | 452 (+2) |
| [Ask HN: What are your favorite niche books?](https://news.ycombinator.com/item?id=50865757) | 494 (12-15) | 496 (+2) |
| [Cat Petting Simulator](https://pet-the-cat.pages.dev/) | 549 (12-15) | 551 (+2) |
| [AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors](https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/) | 702 (12-15) | 704 (+2) |
| [GitLab pushes a prompt injection to every instance](https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/) | 782 (12-15) | 784 (+2) |
| [Extracting Smart Home Device Firmware with Electromagnetic Fault Injection](https://github.com/vegantransistor/BoschSmartHome/blob/main/P2/README.md) | 210 (12-15) | 211 (+1) |
| [Artex: AI autonomous penetration testing system](https://github.com/BaaRai/ARTEX) | 216 (12-15) | 217 (+1) |
| [Crush v1.0](https://github.com/charmbracelet/crush/releases/tag/v1.0.0) | 264 (12-13) | 265 (+1) |
| [Radius](https://earendil.com/posts/radius/) | 321 (12-13) | 322 (+1) |
| [Grafana introduces open-weight models for Observability](https://grafana.com/press/2026/12/10/grafana-labs-introduces-specialized-open-weight-and-decision-models/) | 353 (12-13) | 354 (+1) |
| [Visualizing code helps a lot](https://www.robimoller.com/blog/article/2026/12/visualizing-code-helps-a-lot) | 375 (12-15) | 376 (+1) |
| [Ask HN: What are you working on? (December 2026)](https://news.ycombinator.com/item?id=50880426) | 378 (12-15) | 379 (+1) |
| [MediaTek AP driver: WPA2/WPA3 auth bypass, SAE key recovery, pre-auth DoS, more](https://www.openwall.com/lists/oss-security/2026/12/12/5) | 401 (12-14) | 402 (+1) |
| [The vulnerability flood is 40 years of technical debt [pdf]](https://spaf.cerias.purdue.edu/pers/Spafford-DontBlameTheAuditor-preprint.pdf) | 409 (12-15) | 410 (+1) |
| [HashiCorp hasn't updated about the breach since 44 hours](https://twitter.com/GergelyOrosz/status/2131369752366821563) | 410 (12-15) | 411 (+1) |
| [I turned my hometown into a 144 km² open world by talking to an old Echo Dot](https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/) | 419 (12-15) | 420 (+1) |
| [Disappearing White Christmas](https://www.adriankrebs.ch/blog/white-christmas/) | 480 (12-15) | 481 (+1) |
| [Apple Store subscription trial sign-ups](https://consumerrights.wiki/w/Apple_Store_subscription_trial_sign-ups) | 492 (12-14) | 493 (+1) |
| [Qwen-SVG](https://github.com/QwenLM/Qwen-SVG) | 766 (12-14) | 767 (+1) |
| [OpenFace – A permanent archive for open-source AI models](https://openface.co/) | 1,010 (12-15) | 1,011 (+1) |
| [Programming Vehicles in Games](https://wassimulator.com/blog/programming-vehicles-in-games) | 211 (12-15) | 211 (+0) |
| [Pretraining data can play a large role in misalignment](https://alignment.anthropic.com/2026/pretraining-misalignment/) | 251 (12-12) | 251 (+0) |
| [Google Fi adds Verizon as a second 5G network](https://blog.google/products-and-platforms/products/google-fi-wireless/super-network/) | 278 (12-15) | 278 (+0) |
| [Acorn Computers co-founder Chris Curry dies aged 80](https://www.bbc.co.uk/news/articles/cw62p1pevy79o) | 289 (12-14) | 289 (+0) |
| [Don McLean has died](https://apnews.com/article/don-mclean-dead-american-pie-095dd9178ebf867f1994e44b65100dfa) | 300 (12-14) | 300 (+0) |
| [Breaking HDCP 2.x – Part 1: Keys in the Firmware](https://binary.ninja/2026/12/10/breaking-hdcp-2x-keys-in-the-firmware.html) | 387 (12-14) | 387 (+0) |
| [IBM banning communications about HashiCorp incident](https://twitter.com/GergelyOrosz/status/2131474363119800642) | 468 (12-15) | 468 (+0) |
| [Bring back netbooks please](https://jetgirl.art/bring-back-netbooks-please/) | 606 (12-14) | 606 (+0) |
| [The abc conjecture [pdf]](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) | 634 (12-15) | 634 (+0) |
| [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | 1,777 (12-15) | 1,777 (+0) |

## 主线脉络

今天的三篇报道讲的其实是同一个关于“准入与访问权”的故事，只是每一篇把闸门设在了不同的位置。Anna's Archive 并没有输在法庭上；它失去的是服务器，而整套应急预案到头来只剩下一枚 PGP 密钥和一句“别用原名”的告示。Proton 被勒令封锁一份连法官都承认存在错误的清单，且清单总在原本要阻断的比赛结束之后才送达。而反对者所引述的 TRACE Act，则是要在下载模型之前摆上一张身份登记表——那是整个技术栈里国家唯一能清点用户数量的位置。在每一种情形中，被分配的都是“谁能看什么”的权限，而在每一种情形中，其执行机制都是一份无需任何人自证正当性的清单。

第二条主线是成本，它正在同时向两个方向剧烈移动。Gemini Decision 2 将输出定价为零、输入定价为每百万 token 十美分，这无异于宣告决策层已经成为大宗商品，利润空间转移到了外围调度框架（harness）之中。Krebs 的报道与 Allstate 的声明则是硬币的另一面：探测网络的成本已经塌陷，剩下暴露在外的，是所有当年假设“攻击者没人手去挨个排查”的系统。“AI 曾经很便宜，直到我们离了它没法工作”是这一规律的消费者版本——标价依然写着 $20，用量上限却告诉你实际拿到的更少了，而 ChatGPT 与 Codex 合并共享额度正说明，算力容量自始至终才是真正的产品。与此同时，一个仅引入两个 LLM SDK 的 Go 二进制文件就能膨胀到 100 MB，可见“便宜”与“免费”从来只是账单上的修辞，而不是系统层面的事实。

第三条主线是验证——如今它已成为横亘在“宣称”与“事实”之间唯一的屏障。Rtings 抓到电视厂商只针对测试项而非真实问题做修复，换来的是一份固件更新以及一句“代号并不意味着专门设计为仅在特定测试环境下运行的功能”的声明。一篇 AI 生成的预印本声称可以破解椭圆曲线离散对数，并坦承其中没有任何部分既经过人类核查又被人类理解；讨论串给出的最佳回应是，其复杂度上界让它沦为银河系级算法，因此它只是一篇关于论文的新闻，而不是关于你 TLS 密钥的新闻。AlphaFold Kinome 则是正面版本的典范：它公开输出自己的“弃权”判断。它的置信度评分会明确告诉你模型何时并不知道答案，而恰恰是这一特性，才让一份包含 1.5 亿条预测结果的清单真正具备可用性。

贯穿整张首页底层的，则是“同意模型”。Health100 的隐私政策允许你“选择同意”接收基于“敏感个人信息”——包括你的诊断结果与心率——投放的广告，同时将去标识化数据彻底划出政策约束范围；而提供给你的唯一替代选项是“请勿使用 PHR 服务”。Allstate 的 FAQ 在回答数据是否被访问时用的是“如果”。一位欧洲法官因为封锁清单可能包含错误，便直接把审核责任外包给了一家 VPN 服务商。这些都不构成犯罪，它们全都是服务条款；而整张首页在课堂里、在 GitHub 讨论串中、以及在致国会的公开信里反复追问的潜台词只有一个：究竟由谁来起草这些条款。
