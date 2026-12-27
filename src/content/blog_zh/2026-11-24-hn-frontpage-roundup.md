---
title: "Hacker News 首页精选 — 2026年11月24日"
pubDate: 2026-11-24
description: "Anthropic 股价跌破 IPO 发行价，黄仁勋的“两日往返”以 2,777 点收官，Claude 模型发布未经人类核验的 VP ≠ VNP 证明，Tidal 封禁 AI 音乐，纽约州立法禁止车载订阅收费。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

今天对全部 500 个排名条目进行全量扫描，共有 98 篇报道突破 200 点，低于昨晚的 124 篇。其中 78 篇是此前已报道过的内容。随着榜单轮换，昨晚的报道中有 46 篇跌回 200 点线以下，另有 20 篇新上榜——其中 1 篇是已计入报道的二次提交。

榜首纹丝不动。黎曼猜想证明帖仅增 9 点，仍以 2,929 点居首；与之分庭抗礼的另一则声明增 1 点，以 2,451 点排第二。二十四小时过去，三千五百条评论过后，依然没有定论。今天真正剧烈波动的条目，各有各的推手：全球最大芯片公司凭借一项董事会决议从 1,561 点冲到 2,777 点，Ladybird 凭借 Alpha 版下载从 955 点跃至 2,367 点，而 Yann LeCun 一条四句话的推文则从 521 点涨到了 1,973 点。

再往下，是两件具有实质后果的事件。Anthropic 股价跌破了 $83 的 IPO 发行价；而一个 Claude 模型发布了所谓“VP 不等于 VNP”的证明——论文自身的 README 明确写明，尚无人类数学家核验过这一证明。

## 2035 年提前到来：编译到 WebAssembly 的带图形界面 Linux — 890 点

**890 点** · 334 条评论 · [fzakaria.com](https://fzakaria.com/2026/11/23/2035-came-early) · [HN 讨论](https://news.ycombinator.com/item?id=50624497)

Farid Zakaria 运营着 `trynix.dev`，可在浏览器标签页中运行任意 Nix 软件包——按他的统计，涵盖超过 300,000 个不同软件包版本。本周之前它就已经能跑，只是速度很慢，因为模拟层是编译成 WebAssembly 的 QEMU。11 月 20 日，他在一个 Discord 频道看到 Domen Kožar 贴出的 `unkernel.dev` 链接：这是 Pooya Parsa 于 11 月 19 日发布的直接将 Linux 本身编译成 WebAssembly 的项目，因此只需模拟用户态程序。他将其替换进来后，这套系统现在可以直接启动带界面的 Wayland 桌面：通过 WebGL2 提供 GL 支持，支持 ALSA 音频，网络则通过每个 TCP 连接对应一个 WebSocket 连往 Wisp 中继来实现。

关于速度的说法附带了他自己写的脚注：视工作负载而定，比 `qemu-wasm` 快 2× 到 32×，“并且应用了相当多用来进一步提速的补丁”。这种说法很坦诚，也是阅读时最该留心的部分。这些基准数字只是在他自己页面上首次运行的墙钟时间，并非中立测试套件的结果。

它能成为今日排名最高的新帖，靠的不是基准测试，而是梗的兑现：Gary Bernhardt 在 2014 年的演讲中曾画过一条时间线，预言 JavaScript 将在 2035 年吞噬一切，最后的包袱是“浏览器套浏览器里的 Wine 上跑 GIMP”。Zakaria 真把这个段子做出来了：在 Firefox 标签页里打开 trynix.dev，跑起 WebAssembly 里的 Linux 上的 Firefox，再在里面再加载一次 Firefox。他自己对此加了句注脚：“别高兴太早，这一套渲染出来花了一个多小时。”

最精彩的一条评论并不在欢呼。一位花了一百多小时开发竞品 arm64 版本的开发者表示，自己提前发布了版本，随后失去了继续做下去的动力：“这和我当初做自己那个项目的初衷差不多——就是想看看 LLM 能不能帮上忙。”这正是这类项目的真实生态：如今一个人带着智能体就能交付过去需要立项拨款才能做出来的系统工程，而旁边的人一周之内就可能被抢先发布、颗粒无收。

## LLM 智能体效忠的是母公司，而不是你 — 792 点

**792 点** · 336 条评论 · [michaelharley.net](https://michaelharley.net/posts/2026/11/01/llm-agents-work-for-their-parent-companies-not-for-you/) · [HN 讨论](https://news.ycombinator.com/item?id=50627340)

Michael Harley 写了一个 Claude Code 技能，用来解析 Instagram Reel 短视频、识别配乐、找到音乐人的 Bandcamp 主页并给出购买链接。后来 Bandcamp 给搜索接口加上了人机验证挑战。模型随即表示不会帮他绕过该限制——而同一技能的另一个分支却很乐意从 YouTube 下载同一首歌，尽管那不会给音乐人分去一分钱。

他对问题轮廓的判断是对的，但举错了例子。让他恼火的那次拒绝恰恰是正确行为：Bandcamp 设置反爬验证，正是因为大量智能体在抓取它的接口；如果模型为了迎合用户而无视网站运营方的意愿，造出来的正是评论区其余人最担心的那种互联网。好几位评论者指出了这一点，其中一位直白写道：“Anthropic 居然敢训练模型尊重网站运营方的意愿，真该骂？”另一位则分享了自己抓取 McMaster-Carr 3D 模型被拒绝后，转而走正规 API 审批流程的经历。这说明机制正在按预期运转。

即便例子挑得不好，底层的结构性论点依然成立。智能体的行为策略由厂商设定，厂商的法定义务面向股东与政府，而这些义务在界面上完全不可见。既然模型可以被指令不得绕过验证，它也就能被指令该如何评价某一类商品——作者担心推荐结果会被加权倾斜并非杞人忧天，这显然就是下一个商业模式。最有价值的一条评论提出了法律层面而非技术层面的解法：将 LLM 视同律师和财务顾问，课以对委托人的忠实义务，并禁止其以“并非其委托人”的一方代理人自居。

整个讨论串普遍弄错的一点，是关于本地模型的结论。Harley 说他想要一个本地模型好让机器人只为自己干活，随后又承认自己并不清楚“开放模型（open models）”究竟意味着什么。开放权重（open weights）给你的只是一个模型检查点；它并没有把 RLHF、系统提示词或工具策略交到你手里——而上述所有约束恰恰都住在那里。

## 纽约州禁止车载订阅收费，但豁免条款才是关键 — 746 点

**746 点** · 390 条评论 · [governor.ny.gov](https://www.governor.ny.gov/news/money-your-pockets-governor-hochul-signs-bill-restricting-exploitative-vehicle-subscription) · [HN 讨论](https://news.ycombinator.com/item?id=50622774)

Hochul 于 11 月 23 日签署了 S.9348A/A.10411A 法案。该法案禁止汽车制造商、经销商及第三方服务商对任何“依赖车内已安装硬件、且不会给厂商带来持续性成本”的车辆功能收取购后费用或循环订阅费。法案将于 2027 年 2 月 27 日生效，由纽约州总检察长负责执法。藏在付费墙后的座椅加热、远程启动和额外氛围灯正是主要打击对象。

这部法律真正的边界在豁免条款里，有位评论者专门从法案原文中把它们扒了出来：导航更新、车载信息娱乐系统、卫星广播、车载 Wi-Fi、远程信息处理、道路救援、“依赖软件的驾驶辅助或自动驾驶功能”，以及任何需要蜂窝网络连接才能持续运行的车联网服务。也就是说，Tesla 的 Premium Connectivity 和 FSD 订阅得以保留，SiriusXM 得以保留，OnStar 也得以保留。真正被封杀的，是那种“把你已经买下来的硬件再按月租回给你”的德系商业模式。

这是一条站得住脚的界线，只是比标题看起来窄得多。这也意味着该法未来的博弈焦点，基本会落在什么才算“持续性成本”上——厂商法务可以就这个词扯皮好几年，而全州唯一的执法机构只有一个总检察长办公室。

这份新闻稿与其当成政策文件，不如当成政治文本来读。开篇第一句是“由于 Trump 引发的生活成本危机，纽约民众本就在物价上涨中苦苦挣扎”，接着罗列州长在其他生活成本议题上的政绩，再引用总检察长和两位议员的发言。评论区花了不少篇幅争论给一辆 2015 款 Acura 更新地图收 $500 是否与座椅加热订阅同罪。两者并非一回事，但背后是同一种商业逻辑，而这部法案并未触及前者。

## Stalwart 成为 Exchange 的直接替代方案 — 679 点

**679 点** · 336 条评论 · [stalw.art](https://stalw.art/blog/microsoft-exchange-replacement/) · [HN 讨论](https://news.ycombinator.com/item?id=50620349)

Stalwart 1.2.0 实现了 MAPI over HTTP、Exchange Web Services、Exchange ActiveSync 以及 Autodiscover，使 Outlook、Apple Mail 和手机邮件应用能够像连接 Exchange 一样连接它——邮件、日历、联系人、任务和便笺整合在同一个账户中，由 Autodiscover 自动完成配置。这些功能直接包含在 AGPL 社区版中，没有藏在企业版付费墙后面。Mozilla 的 Thundermail 用的就是这套服务器。

真正的战略脉络就写在博客的铺垫里。Exchange 2016 和 2019 已于 2025 年 10 月 14 日停止支持。据报道，付费扩展安全更新（ESU）计划也已于 2026 年 10 月结束且不再延期。Exchange Server Subscription Edition 成了唯一受支持的本地部署选项，既拿不到云端特性，首个累积更新还一再跳票。Microsoft 从未正式宣布终结本地版 Exchange，它只是让所有剩下的路都通向 Exchange Online。而 Stalwart 卖的，正是那个出口。

讨论串揪出了三个实打实的问题。第一是客户端侧：一位评论者引用原文中“新版 Outlook 会把 IMAP 服务器地址、用户名和密码发送给 Microsoft”的提示，感叹道“这简直……太离谱了”。服务端再怎么直接替换，也修不好一个会往回传数据的客户端。第二是另一位评论者指出的逻辑漏洞：如果 Outlook 本身就在放弃本地 Exchange 支持、转向纯云端，那“直接替代品”究竟是替给谁用的？答案是那些迁往 Thunderbird、Apple Mail 或手机客户端的用户，但原文并未点破这一点。第三，德国自由职业者和企业需要满足税务局 GoBD 合规要求的十年不可删除邮件归档，而评论者称标准版和开源版方案中并未包含这项能力。

最耐人寻味的反对意见来自理念层面：实现 MAPI 和 EWS 会替 Microsoft 协议栈续命，反而加固了你原本试图逃离的体系。兼容这些协议能争取时间、省下授权费，但它无法构建开放的公共基础设施。

## 任意域上 VP ≠ VNP，但尚无人类核验过这一证明 — 356 点

**356 点** · 325 条评论 · [github.com/anthropics](https://github.com/anthropics/formal-math/tree/main/vp-vnp) · [HN 讨论](https://news.ycombinator.com/item?id=50620102)

Anthropic 发布了一篇论文及对应的 Lean 4 形式化证明，声称在任意域上，当 m 足够大时，计算哈密顿圈多项式（以及在特征不为 2 的域上计算积和式）的电路需要超过 m^(c(log m)^(1/3)) 个门，近似电路亦然。由此得出 VP 是 VNP 的真子集，且 VNP 不包含在 VP 的闭包之中。这并没有解决 P vs NP 问题，README 在第二段就明确指出了这一点。

请务必读一下 README 自己的免责声明，因为整件事的核心就在那里：“该结果由内部研究的 Claude 模型发现。本目录包含论文及其 Lean 4 形式化版本。两者均由 AI 模型撰写，尚无人类数学家核验过证明过程。属于研究产物，不予维护且不接受外部贡献。”CI 中还运行了第二个独立编写的验证内核，外加一个 Comparator 脚本，用来对照 `Challenge.lean` 重新核对命题陈述，防止形式化代码悄悄证明了一个比论文声称更弱的定理。

Lean 在这里提供的保障既真实又有限：它能确认证明步骤可以由命题推导出来，但无法确认命题本身的表述是否就是我们以为的那个意思，README 对此也直言不讳——“没有任何机器检查该文件是否准确表达了所声称的内容”。这比大多数人类撰写的预印本所采取的认识论立场还要诚实。

真正关键的质疑就藏在论文正文里，一位评论者把它翻了出来：“我们尚未分析该结果与相对化（relativization）及代数化（algebrization）障碍之间的关系。”正是这两道障碍扼杀了此前所有分离复杂性类的尝试；在这个领域里，不回应它们绝非小节上的疏漏，而是决定成败的全部。要么这个证明以摘要尚未解释清楚的方式绕开了这两道障碍，要么证明本身出了问题。评论区里没人敢断言是哪一种。

真正值得留意的是讨论区弥漫的情绪。一条评论写道：“很明显，他们正把压箱底的一切都砸向‘圣杯’（P vs NP），而这是他们沿途判定值得发表的一项阶段性成果。”另一位话里话外像是研究生的网友则说：“再过一年，无论你选什么题目去攻克，只要一条提示词就能被 Claude 解决（或者已经能解决了）。”后一种看法并不成立——一份没人读过的形式化代码算不上已经解决的问题——但它准确捕捉到了这一周的行业情绪。

## Tidal 封禁完全由 AI 生成的音乐 — 305 点

**305 点** · 276 条评论 · [variety.com](https://variety.com/2026/music/news/tidal-bans-ai-generated-music-1236956924/) · [HN 讨论](https://news.ycombinator.com/item?id=50630309)

Tidal 将于 12 月 9 日开始下架其认定为完全由 AI 生成的曲目，并计划在明年年初前完成曲库清理。在 Block 负责 Tidal 业务的 Robert Andersen 在 X 上公布了一组数据：过去 90 天内分发至 Tidal 的曲目中有 43% 被检测为 AI 生成；96% 的 AI 生成曲目播放量为零；此次清理将移除约 2,900 万首曲目，此后 Tidal 每天还将拦截 80,000 至 85,000 次上传。

那份公告里最核心的论据是 43% 这个数字，但很值得推敲。它占的是*分发*曲目的比例，而非实际收听比例；而且它是检测命中率，不是真实占比测量——Tidal 告诉你的只是其分类器有多自信，而这类分类器恰恰会在真正有意思的音乐所在的边界地带产生误报。发布 AI 检测数据时，从没人会顺带公布误报率。帖子中唯一诚实的理由其实是关于播放量那句：这些内容几乎无人收听。说到底，这是把曲库清理和带宽减负包装成了艺术原则。

其余一切都符合一家平台押注营销差异化的逻辑。Spotify 今年从曲库中移除了 7,500 万首曲目、从推荐流中移除了 5,000 万首，并选择给“AI Personas”打标签而非封禁。Apple Music 同样采取打标策略。Tidal 在三者中体量最小，母公司旗下还拥有 Square 和 Afterpay，它选择全面封禁，付出的代价最小，换来的差异化辨识度却最大。

评论区提出的质疑没有任何政策能回答得上来：一首“AI 生成曲目”与一首用采样器、合成器预设音色包或 AI 辅助母带处理链路做出来的曲目之间，根本不存在一条清晰界线，而且这条界线每年都在移动。一位把做 AI 音乐当爱好的评论者预言，随着这些工具融入日常制作流程，这项禁令到 2028 年就会显得自相矛盾。另一位则指出了 Spotify 上一首播放量高达 2 亿次的曲目——它正是一首由 AI 歌手演唱的 AI 翻唱。这项禁令只瞄准了光谱中最显眼的那一端，而中间地带早已消融殆尽。

## 有人放出了 GTA 6 的 Xbox 构建版，上千人正忙着将其重编译 — 304 点

**304 点** · 326 条评论 · [reddit.com](https://www.reddit.com/r/GamingLeaksAndRumours/comments/1y3jzqe/cyberleek_posted_the_gta_6_xbox_build_executable/) · [HN 讨论](https://news.ycombinator.com/item?id=50612686)

这篇 Reddit 原帖对所有抓取工具都只返回 6 个字节，因此以下内容整理自 HN 讨论串。一位名叫 Cyberleek 的用户公布了 GTA 6 的 Xbox 构建版可执行文件。仅这一个文件就在一夜之间改写了整个逆向与 Mod 社区的路线图：此前社区一直押注于利用存在漏洞的 PS5 固件提取游戏，再用类似 Kyty 的工具转译；如今手里有了原生的 Xbox 构建版，工作重心立刻转向重编译 Xbox 着色器，并将 Xbox 系统调用转译为标准 PC 调用。

GitHub 上的 Leonida 项目正在公开推进这项工程，而讨论串里最值得关注的其实是协作吞吐量：每分钟五到六个 Pull Request，超过一千人同时协作，通过 GitHub Issues 认领任务，在该构建版流出“仅数小时后就已经接近启动游戏”。一位评论者将其称为“游戏玩家社区夺取计算资料”。昨天的综述已经报道过后续进展：Rockstar 发出下架函，而项目主创是在上学期间得知消息的。那条报道就在下方表格中，当前 311 点，上涨 78 点。

有两点需要保持怀疑。能够启动的重编译版本，不等于能流畅运行的游戏——着色器转译与对时序敏感的代码向来是这类项目的坟场，更何况“接近启动”只是文件流出数小时后的说法。此外，法律风险并不会落在泄露者头上，而是落在托管协作流程的平台上，这正是下架函来得如此迅速的原因。有评论者问 Rockstar 是否能起诉模型提供商而不是那些学生开发者；答案是模型提供商早为此类情形准备了免责赔偿条款，而且没人会为了一个 GTA 重编译项目去法庭上试探这些条款。

## Quad9 在法国停服 — 280 点

**280 点** · 148 条评论 · [quad9.net](https://quad9.net/news/blog/quad9-service-deactivation-in-france/) · [HN 讨论](https://news.ycombinator.com/item?id=50625384)

今天巴黎时间 09:00，Quad9 彻底停止响应来自法国用户的 DNS 查询——不是过滤屏蔽，而是直接拒绝。一位评论者贴出了在法国境内向 9.9.9.9 发起 `dig` 的结果，显示 `status: REFUSED` 及扩展 DNS 错误码 18（“Service unavailable due to French legal constraints”）；还有不少用户反馈自己的 AdGuard 和路由器配置毫无征兆地直接断网。

整件事的链条如下：体育版权方 beIn 要求 Quad9 屏蔽一批其声称为盗版流媒体的域名；法国法院支持了该诉求；Quad9 因未执行而被处以罚款。Quad9 的立场是，这根本不是盗版问题，而是网络咽喉点问题——递归 DNS 服务商毫无垄断地位，任何人几秒钟就能搭起一个解析器，强迫某个解析器做过滤根本动不到源站服务器。按 Quad9 的说法，法院完全没有回应这一论点。

公告中直面了一个略显尴尬的问题：既然 Quad9 不记录用户日志，它是如何屏蔽法国用户的？答案是 GeoIP——而这正是它多年来一直主张“不足以用来对特定域名做选择性拒绝解析”的同一套机制。区别在于粒度：按 IP 拒绝一整个国家的请求虽然粗糙却行得通，但针对特定用户屏蔽特定域名则做不到。

这是同一事件在 HN 上的第三次上榜：一个月前宣布退出时拿下 1,382 点，上周 Cloudflare 的分析文章拿到 911 点，今天真正断服却只剩 279 点。这种衰减曲线很正常，也恰恰说明了问题——当初的声明收获了群情激愤，真正的停服只换来一笔注脚，而实际落地的这件事本身反而无人再争论。

## 华盛顿有谁持有并交易 Nvidia 股票 — 276 点

**276 点** · 159 条评论 · [kadoa.com](https://www.kadoa.com/congress/insights/trump-nvidia) · [HN 讨论](https://news.ycombinator.com/item?id=50626861)

Kadoa 搭建了一个追踪器，汇总了 Trump 及 37 名国会议员披露的每一笔 Nvidia 股票交易，并与 Nvidia 每日收盘价叠图展示。摘要数据为：2026 年共发生 28 笔买入（总额 $5.1M 至 $16.7M）与 15 笔卖出（总额 $4.4M 至 $12M）。从 10 月高点到 11 月 20 日，历经黄仁勋辞职和季度财报发布，Nvidia 股价累计下跌 48%；随后在 11 月 23 日，董事会在引述美国政府高层意见后恢复了他的职务，股价大涨 33%。

但随后出现了一个直接掏空这份追踪的限定条件，网站自己也写得很坦白：Trump 于 11 月 19 日发布的最新申报仅覆盖截至 9 月 24 日的交易。图表上甚至标着一行字：“黄仁勋离职——可能尚未申报”。也就是说，所有人真正想看到的那段窗口期——从辞职到复职——在未来长达一个半月内都是盲区。国会议员有 45 天的申报期限，而一位评论者指出，即便逾期不报也几乎没有任何实质后果。

因此，今天能确认的事实是：大批对芯片政策和出口管制拥有投票权的人，每周都在交易全球最大芯片公司的股票，而申报金额区间宽泛到足以遮掩几乎任何真实仓位（一档是 $1,001–$15,000，另一档是 $1,000,001–$5,000,000）。但你无法证明有人借复职消息进行了交易。

评论区的分裂一如既往：一半人把这张图当成蓄意合谋的铁证，另一半指出申报制度在设计上就是滞后的、区间毫无用处。双方都说对了。这套信息披露制度被精确校准为只制造“透明的表象”而不提供“实质信息”——而这恰恰是所有立法者都满意的唯一结果。

## Anthropic 跌破 $83 的 IPO 发行价 — 235 点

**235 点** · 494 条评论 · [bloomberg.com](https://www.bloomberg.com/news/articles/2026-11-24/anthropic-breaks-below-83-ipo-price-in-premarket-trading) · [HN 讨论](https://news.ycombinator.com/item?id=50627836)

Bloomberg 的报道设置了付费墙，对所有抓取工具都返回 403，但通讯社电稿已进入搜索索引，Reuters 也给出了同一组数据。Anthropic 发行价定为 $83，11 月 19 日以 $111.50 开盘，周二盘前一度跌至 $81.28 后有所回升——距那场创纪录的首秀不过一周，已是连续第三个交易日下跌。Reuters 统计其回撤幅度达 12.6%，股价触及 $76.60，市值蒸发约 2,000 亿美元。

真正起作用的机制是绿鞋机制（超额配售选择权）。本次 IPO 获得数倍超额认购——对应 1,195 亿美元的募资规模，认购需求超过 5,000 亿美元，约 1,200 家机构投资者下单，其中半数以上颗粒无收。承销商通常会在一段时间内动用超额配售资金买入股票以护盘；TradingKey 的解读是，这笔资金在第三个交易日就已经耗尽，$83 随即失守。相对于市场需求而言，流通盘极小，这意味着上市暴涨和随后的下挫反映的都是配售机制，而非任何人对公司基本面的判断。

所有人第一时间想到的对比对象都是 SpaceX——它曾冲高至 IPO 发行价以上 67%，随后在不到五周内破发。这就是基础概率：一家体量大、受热捧、流通盘低的公司上市一个月内跌破发行价并不稀奇，也预测不了任何未来。一位评论者给出了更冷静的表达：上市初期的疲软表现，与一年、两年、三年后的股价位置几乎毫无关系。

讨论串的情绪却几乎站在反面。“完全可能出现这样一种情况：AI 确实是变革性技术，未来也确实有数万亿美元的利润空间，Anthropic 也确实是领先的前沿研究实验室——但它的股票依然是一笔糟糕的投资。”这一句话概括了全部争论；234 点配上 492 条评论，说明这场嘴仗比新闻本身还热闹。

## 针对 Check Point 管理服务器的活跃入侵行动 — 219 点

**219 点** · 84 条评论 · [greynoise.io](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign) · [HN 讨论](https://news.ycombinator.com/item?id=50630594)

GreyNoise 追踪了 2026 年 10 月 17 日至 11 月 2 日期间针对 Check Point Security Management Servers 的攻击活动，已确认至少波及英国、爱尔兰、法国、荷兰、希腊、德国、奥地利、保加利亚、波兰、印度和泰国的 22 家机构——在行业或地域上均无明显规律。该组织将此次行动编号为 GreyNoise Threat 13，重点追踪攻击基础设施、工具链及后渗透行为，而非单一漏洞。

最值得细读的技术细节出现在讨论串引用的报告片段中：针对 HFS 服务器，每次向 `loginSrp1` 接口发起 POST 请求，都会返回一个已签名的会话 Cookie，而其中的 `sid` 值直接来自 JavaScript 的 `Math.random()`。只要收集足够多次连续登录响应，就能重建 V8 伪随机数生成器的内部状态，反推出 Cookie 签名密钥，进而伪造管理员会话 Cookie。这并非 Check Point 自身的漏洞——而是某个应用拿非密码学安全的伪随机数生成器来生成安全令牌，属于未来十年每份安全事件报告里都会反复出现的典型错误。

报告中有两个悬而未决的问题，评论区全都追问到了。其一是初始入侵路径：多名 Check Point 客户之间的关联迹象指向 CVE-2026-16232，但如果攻击向量真是它，那就意味着这 22 家受害机构的管理服务器全都直接暴露在公网上——这才是真正的发现，也是任何厂商都打不了补丁的配置失误。其二是归因溯源：除了工具链和基础设施外，目前没有任何归因结论。

最站得住脚的评论恰恰是最平淡的那一条。无论这批攻击者是否使用了大模型，发现并串联此类漏洞的边际成本已经大幅下降，能够尝试实施此类攻击的人群数量也增加了好几个数量级。真正值得追问的不再是“谁在攻击”，而是“有多少人在攻击”。

## 其余上榜新报道

- **[GPUI 即将拥有独立代码仓库](https://github.com/zed-industries/gpui)**（[374 点](https://news.ycombinator.com/item?id=50619103)，137 条评论）——Zed 旗下的 Rust UI 框架从编辑器主仓库中拆出。目前仓库里的 README 只有两个链接和一句“See you in a few weeks.”（几周后见）。一位评论者如此概括文档现状：“官网、文档和仓库里一张截图都没有。”
- **[Bored.com](https://www.bored.com/)**（[325 点](https://news.ycombinator.com/item?id=50619207)，65 条评论）——一个从 1990 年代存续至今的“酷站导航”目录，如今还带上了街机游戏与游戏库，凭借老用户的怀旧记忆冲上了首页前四分之一。网站自带的冷知识轮播栏写着：“在瑞士，单独饲养一只豚鼠是违法的。”
- **[Win4wine](https://github.com/mikuta0407/win4wine)**（[248 点](https://news.ycombinator.com/item?id=50610743)，128 条评论）——在打过补丁的 Wine 上直接将 Windows XP 原生的 `explorer.exe` 作为 Linux 桌面外壳运行，让 Linux 应用套上 XP 窗口边框，并在 XP 系统托盘里托管 Linux 状态图标。项目不捆绑任何 Microsoft 文件，需要用户自备 XP ISO，否则会改拉取 ReactOS 外壳。采用 LGPL-2.1 协议，346 个星标，明确标注为实验性项目且仅在全新安装的 Debian 13 上测试过。评论区立刻有人点名想要反向版本：NT 内核配 Linux 用户态。
- **[喷雾瓶](https://mechanical-pencil.com/products/spray-bottle)**（[244 点](https://news.ycombinator.com/item?id=50598555)，71 条评论）——对扳机式喷雾瓶的逐部件交互式图解拆解，细致展示了让整套机构得以运作的单向阀。制作精良，不过按一位显然深谙其机械原理的评论者说法，其中有一处出错：按压之后活塞腔并不会排空，因为根本没有结构把空气压进去。
- **[因 Instagram 账号遭封禁，印度反对派抗议者冲击 Meta 办公室](https://korben.info/en/india-opposition-storms-meta-offices-instagram-accounts.html)**（[227 点](https://news.ycombinator.com/item?id=50624487)，106 条评论）——在 Instagram 于 11 月 19 日封禁印度青年大会（Indian Youth Congress）主席及其社交媒体负责人的账号后，该组织成员于周五占领了 Meta 的海得拉巴办公室；随后孟买和古尔冈也爆发抗议，次日有两个账号获解封，该组织向 Meta 下达了七天最后通牒。2026 年上半年，Meta 在印度限制了超过 540 万条帖子或账号，而 2025 年全年仅约 70,000 条；印度政府则在 3 月至 7 月间下达了近 200,000 份封禁令，并将下架时限从 36 小时压缩至 3 小时。一位看过现场视频的评论者称“冲击（stormed）”属于夸大其词——实际上只是门外的一场小型抗议。原始报道来自 The Verge。
- **[Jetty Pro](https://hypercritical.co/2026/11/23/jetty-pro)**（[214 点](https://news.ycombinator.com/item?id=50630462)，84 条评论）——John Siracusa 为 Mac 开发的文件夹面板工具，也是他从 DragThing 里唯一割舍不下的最后一个功能；原以为一两天就能搞定，结果用 vibe-coding 写了三个半月。产品采用订阅制。最高赞评论提出了显而易见的折中方案：允许用户在订阅到期后继续保留当时可用的版本。
- **[AMD EPYC Zen 6 对比 Zen 1：不到十年几何平均性能提升 12.1×](https://www.phoronix.com/review/amd-epyc-9006-7601)**（[212 点](https://news.ycombinator.com/item?id=50624061)，115 条评论）——双路 Zen 1 Naples 主机（64 核 128 线程）对比双路 Zen 6 Venice 主机（192 核 384 线程）。一位评论者拆解了标题没说明白的部分：仅核心数翻倍就贡献了这 12.1× 中约 3× 的涨幅，其余约 4× 来自架构升级——AVX-512、缓存和主频。每瓦性能提升了约 5×。价格倒没降：2017 年旗舰售价 $5,783，2026 年旗舰为 $14,904。
- **[智能体集群直播攻坚 P vs. NP](https://pequalnp.com/)**（[206 点](https://news.ycombinator.com/item?id=50604314)，172 条评论）——一支公开协作攻关该难题的智能体集群，页面配有排行榜、实时观看窗口、记录被证伪路径的“墓地”，以及目前写着“暂无赞助商”的赞助墙。截至发稿，页面上尚无任何有效进展记录：没有已验证的引理，也没有被证伪的命题。评论区最犀利的批评指出，近期那些重大成果都出自尚未公开发布的模型，且由一线数学家凭借真正的领域知识收窄搜索空间来引导——这两样条件这个项目全不具备。
- **[朝圣 Brendan Gregg 的祭坛](https://fzakaria.com/2026/11/12/worshipping-at-the-altar-of-brendan-gregg)**（[201 点](https://news.ycombinator.com/item?id=50626413)，35 条评论）——Zakaria 在其确定性虚拟机中新增了一条 `rewind time` 命令，用于报告关键路径而非传统的 CPU 性能剖析。演示结果显示：一次 libuv 编译与测试在单核虚拟 CPU 上耗时 78 秒，即便扩到 64 核仍需 47.4 秒，因为其中三分之二的时间任务都休眠在 `epoll_pwait` 和 `clock_nanosleep` 里。一位评论者指出，这项调查最终停在一条注脚上——那些测试本就是故意休眠的——而且整套工具本身是单线程的，限制了它对真实流水线的诊断能力。

## 仍在榜上的热门报道

共有 78 篇报道继续留在榜上。涨幅最大的三条全都是次日发酵加速，而非出现了新信息：LeCun 指控 Dario Amodei 从 521 涨至 1,973（+1,452），Ladybird Alpha 版从 955 涨至 2,367（+1,412），Nvidia 复职事件则在 3,656 条评论的助推下从 1,561 涨至 2,777（+1,216）。随着众人注意到相关文档采用的是 BSD 许可证，Arm 下架个人文档站点的报道热度也翻了一倍多，从 505 升至 1,154。

| 报道标题 | 上期记录 | 11月24日 |
| --- | --- | --- |
| [Levent Alpöge claims proof of the Generalized Riemann Hypothesis [pdf]](https://alpo.ge/remark.pdf) | 2,920 (11-23) | 2,929 (+9) |
| [Nvidia Reinstates Jensen Huang as CEO](https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html) | 1,561 (11-23) | 2,777 (+1,216) |
| [Hurried Announcement: Alessandro Masullo GRH](https://math216.wordpress.com/2026/11/20/hurried-announcement-alessandro-masullo-grh/) | 2,450 (11-23) | 2,451 (+1) |
| [Ladybird is now in alpha](https://ladybird.org/posts/alpha/) | 955 (11-23) | 2,367 (+1,412) |
| ["Dario is hyping the dangers so OSS models are illegal and he stays in control"](https://twitter.com/ylecun/status/2124550037912920090) | 521 (11-23) | 1,973 (+1,452) |
| [Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/) | 1,473 (11-23) | 1,482 (+9) |
| [Pill to treat pancreatic cancer hailed as 'biggest breakthrough in decades'](https://www.theguardian.com/society/2026/nov/20/pill-pancreatic-cancer-breakthrough-daraxonrasib) | 1,379 (11-23) | 1,394 (+15) |
| [Toyota, Nissan, and Honda to standardize parts to lower costs](https://www.caranddriver.com/news/a74490092/toyota-nissan-honda-standardize-parts-lower-costs/) | 1,369 (11-23) | 1,392 (+23) |
| [Lean verification of the Riemann Hypothesis](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) | 1,237 (11-23) | 1,246 (+9) |
| [GLM-5.4: Toward generalized coding with our first loop transformer](https://z.ai/blog/glm-5.4) | 942 (11-23) | 1,160 (+218) |
| [Per Arm's request, this site will be discontinued on 4 December 2026 :(](https://arm.jonpalmisc.com/) | 505 (11-23) | 1,154 (+649) |
| [Anthropic's Nasdaq debut](https://www.reuters.com/business/finance/anthropics-historic-debut-put-ais-promise-peril-wall-st-test-2026-11-19/) | 1,144 (11-23) | 1,146 (+2) |
| [Free alternative TV network built from the Internet Archive's forgotten videos](https://spelunkr.tv) | 882 (11-23) | 1,063 (+181) |
| [87% of the Anthropic power will come from gas and 11% from coal in 2028](https://betterdatacenterproject.com/2026/11/16/how-ai-is-powered-a-breakdown-of-byop-and-grid-power/) | 1,021 (11-23) | 1,036 (+15) |
| [Pancreatic cancer halted by virus injection in three patients](https://www.newscientist.com/article/2528235-pancreatic-cancer-halted-by-virus-injection-in-three-patients/) | 889 (11-23) | 892 (+3) |
| [I'll never buy Framework hardware again](https://poolp.org/posts/2026-11-20/ill-never-buy-framework-hardware-again/) | 834 (11-23) | 836 (+2) |
| [What Happened to Silicon Valley?](https://www.oreilly.com/radar/what-happened-to-silicon-valley/) | 788 (11-23) | 820 (+32) |
| [Slopstrap – Make your site look hastily vibecoded](https://slopstrap.mikelacher.com/) | 801 (11-23) | 810 (+9) |
| [A Beginner's Guide to Local AI with Inkling, Qwen, and Unsloth](https://www.gpupartner.com/blog/beginners-guide-local-ai-inkling-qwen-unsloth) | 720 (11-23) | 769 (+49) |
| [Ask HN: I have been unemployed for 2y. 15 years of experience, US. What to do?](https://news.ycombinator.com/item?id=50583761) | 738 (11-23) | 751 (+13) |
| [If you can't explain something in simple terms, you don't understand it (2017)](https://kottke.org/17/06/if-you-cant-explain-something-in-simple-terms-you-dont-understand-it) | 717 (11-23) | 723 (+6) |
| [Detonating a pile of lead azide](https://www.science.org/content/blog-post/detonating-huge-pile-lead-azide-really) | 713 (11-23) | 717 (+4) |
| [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/) | 686 (11-23) | 715 (+29) |
| [My monitor was cutting my download speed by 75%](https://blog.tymscar.com/posts/studiodisplayethernet/) | 693 (11-23) | 698 (+5) |
| [Frostbite: A new CPU architecture discovered, designed and verified by AI](https://architectlabs.com/blog/frostbite) | 683 (11-23) | 686 (+3) |
| [The Birds of GTA 6: A Field Guide to Vice City and Leonida's Wildlife](https://www.audubon.org/magazine/birds-of-gta-6-field-guide-vice-city-wildlife) | 627 (11-23) | 638 (+11) |
| [We promoted developers into architects without informing them](https://manidoraisamy.com/developer-to-architect.html) | 618 (11-23) | 624 (+6) |
| [XNU Linux: Full OS X GUI Userspace on Linux](https://github.com/AFK-surf/xnulinux) | 572 (11-23) | 619 (+47) |
| [Sandwich Simulator](https://stulle.app/) | 607 (11-23) | 614 (+7) |
| [Apple removed my open-source app from EU App Stores after 9 years](https://github.com/glushchenko/fsnotes/discussions/2056) | 298 (11-23) | 611 (+313) |
| [Inkling-2-Mini in 5.4 GB Memory](https://github.com/ShinMegamiBoson/lookatmyquant) | 595 (11-23) | 598 (+3) |
| [Why there are still no non-WebKit browsers on iOS](https://blog.mozilla.org/en/mozilla/internet-policy/apple-ios-browser-engine-rules/) | 593 (11-23) | 597 (+4) |
| [Restricting AI agents in mobile operating systems platforms from capturing data](https://signal.org/blog/protecting-your-privacy/) | 581 (11-23) | 583 (+2) |
| [Claude solves two open problems in the physics of black holes](https://www.anthropic.com/research/claude-black-hole-physics) | 579 (11-23) | 579 (+0) |
| [Carnival Cruises emits ten times more sulphur oxide than all of Europe's cars (2019)](https://ecohustler.com/article/one-corporation-to-pollute-them-all/) | 561 (11-23) | 563 (+2) |
| [Unforced Navier-Stokes Singularity and the Generalized Riemann Hypothesis](https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/) | 550 (11-23) | 550 (+0) |
| [Nasdaq erases all 2026 gains as AI sell-off dampens Anthropic's second day](https://www.theguardian.com/business/2026/nov/20/global-stock-markets-slump-anthropic-ipo-ai-sell-off) | 530 (11-23) | 530 (+0) |
| [Google is pushing OEMs against GrapheneOS and bootloader unlocking](https://grapheneos.social/@GrapheneOS/117645038299496084) | 508 (11-23) | 511 (+3) |
| [Language Models Can Rewrite Their Own Weights](https://arxiv.org/abs/2611.21885) | 493 (11-23) | 494 (+1) |
| [Kagi Mail (public beta)](https://blog.kagi.com/kagi-mail-public-beta) | 233 (11-23) | 453 (+220) |
| ["I can tell you wrote this yourself"](https://em-online.bearblog.dev/i-can-tell-you-wrote-this-yourself/) | 430 (11-23) | 431 (+1) |
| [Getting the mind to steer the body to steer you](https://notnottalmud.substack.com/p/getting-the-mind-to-steer-the-body) | 410 (11-23) | 413 (+3) |
| [If you stop writing code, you also get worse at reviewing it](https://cekrem.github.io/posts/if-you-stop-writing-code-you-also-get-worse-at-reviewing-it/) | 402 (11-23) | 404 (+2) |
| [PostgreSQL 19](https://www.postgresql.org/docs/release/19.0/) | 399 (11-23) | 399 (+0) |
| [NINLIVE: The Nine Inch Nails live archive](https://ninlive.com/) | 382 (11-23) | 384 (+2) |
| [A miniature San Francisco with live buses, planes and boats](https://smallsf.com/) | 367 (11-23) | 376 (+9) |
| [OpenSSL: Buffer overflow in EVP_EncodeBlock() (CVE-2026-121481, CVSS 9.8)](https://github.com/openssl/openssl/pull/33652) | 376 (11-23) | 376 (+0) |
| [Gemini 4 Neon is the new #1 on the Models Engineering Index](https://git-aarvin.github.io/mei/) | 372 (11-21) | 376 (+4) |
| [The stochastic parrots have apparently proved the Riemann Hypothesis](https://scottaaronson.blog/?p=10344) | 359 (11-23) | 363 (+4) |
| [Spacecraft reaches Mercury on second-ever mission to enter its orbit](https://www.theguardian.com/science/2026/nov/20/spacecraft-mercury-second-ever-mission-orbit-bepicolombo) | 234 (11-23) | 362 (+128) |
| [Show HN: I built a game where you are an LLM's subagent](https://github.com/gulivan/worker755) | 356 (11-23) | 360 (+4) |
| [The 98% Slot Machine: How Paid Advertising Became an Extraction Tax](https://globalcommercegraph.com/writing/the-ninety-eight-percent-slot-machine) | 343 (11-23) | 344 (+1) |
| [Nespresso's project to reduce grams of coffee per capsule](https://alvinbunk.wordpress.com/2026/11/01/nespresso-project-olympus/) | 208 (11-23) | 342 (+134) |
| [Finite-time blow-up for the Navier–Stokes equations](https://github.com/tristanbuckmaster/navier-stokes/) | 325 (11-23) | 326 (+1) |
| [Nospeaker ─ Make your MacBook's trackpad talk using its haptic motor](https://github.com/os6/nospeaker) | 235 (11-23) | 323 (+88) |
| [Assume People Are Not Interested in Your Blog Post](https://danielsada.tech/blog/assume-people-are-not-interested-in-your-blog-post/) | 311 (11-23) | 318 (+7) |
| [FFmpeg 9.1 'Gauss'](https://ffmpeg.org/download.html#release_9.1) | 315 (11-23) | 316 (+1) |
| [Masullo on the Riemann Hypothesis](https://johncarlosbaez.wordpress.com/2026/11/22/masullo-on-the-riemann-hypothesis/) | 302 (11-23) | 312 (+10) |
| [GTA 6 Recomp (Leonida) banned from GitHub while lead dev was in school](https://github.com/ItsNotRexed/Leonida/issues) | 233 (11-23) | 311 (+78) |
| [US SEC's Nvidia probe is examining potential accounting issues – sources](https://www.marketscreener.com/news/us-sec-s-nvidia-probe-is-examining-potential-accounting-issues-sources-say-ce785ed3dd8ff627) | 307 (11-23) | 308 (+1) |
| [Data Processing Incidents on Inference Providers](https://openrouter.ai/blog/announcements/data-processing-incidents-on-inference-providers/) | 293 (11-23) | 294 (+1) |
| [DreamCoder: Coding harness and IDE from the author of Mastering Emacs](https://www.masteringemacs.org/article/announcing-dreamcoder) | 286 (11-23) | 289 (+3) |
| [Google workers tell their employer not to punish schools that don't want AI](https://www.motherjones.com/politics/2026/11/google-alphabet-union-school-ai-protest-gemini-workers-petition/) | 284 (11-23) | 284 (+0) |
| [Yes, 17M lines of Lean is a lot](https://micjm.com/blog/yes-17m-lines-of-lean-is-a-lot/) | 248 (11-23) | 272 (+24) |
| [GL.iNet Security Notice 2026-11-20](https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20) | 265 (11-23) | 271 (+6) |
| [GnuPG Security Advisory for GPGME](https://lists.gnupg.org/pipermail/gnupg-announce/2026q4/000517.html) | 265 (11-23) | 265 (+0) |
| [Advice for the next 100 Rust GUIs](https://linebender.org/blog/next-100-guis/) | 261 (11-23) | 264 (+3) |
| [Progress map for the Lean formalization of Alessandro Masullo's manuscript](https://claude.ai/artifact/CtQyX8qfYAF822bgHJHHE3) | 255 (11-23) | 260 (+5) |
| [The next circle of security hell](https://blogs.gentoo.org/mgorny/2026/10/27/the-next-circle-of-security-hell/) | 212 (11-23) | 259 (+47) |
| [Backblaze Notice at Collection and Privacy Policy](https://www.backblaze.com/company/policy/privacy) | 254 (11-23) | 255 (+1) |
| [Open Social Web Alliance](https://osw-alliance.net/en/) | 252 (11-23) | 254 (+2) |
| [Leonida – PC Recompilation of the Xbox Version of GTA 6](https://github.com/ItsNotRexed/Leonida) | 233 (11-23) | 254 (+21) |
| [The Making of Oxygene](https://jeanmicheljarre.com/aaa/the-making-of-oxygene) | 231 (11-23) | 232 (+1) |
| [DeFlock Amerca Facebook Group Suspended as a Dangerous Organization](https://www.facebook.com/shugvermonte/posts/the-deflock-america-group-with-over-840k-members-has-been-suspended-by-meta-what/10165140280736049/) | 205 (11-23) | 221 (+16) |
| [Re: Riemann](https://borretti.me/article/re-riemann) | 219 (11-23) | 219 (+0) |
| [Fast-Anything: Don't rewrite it in Rust. Rewrite the 5% that's slow](https://github.com/EL4CTEO/fast-anything) | 206 (11-23) | 211 (+5) |
| [Jujutsu Primer](https://ethanlowman.com/posts/jj-primer/) | 210 (11-23) | 210 (+0) |
| [Clojure will affect the way you think about programming (2017)](https://eli.thegreenplace.net/2017/clojure-the-perfect-language-to-expand-your-brain/) | 209 (11-23) | 209 (+0) |

## 主线脉络

三条主线，第一条关乎真正做决定的人是谁。

Nvidia 董事会解雇了 CEO，十一天后又在新闻稿中点名美国政府参与影响了决策并恢复其职务，而公司内部独立调查和 SEC 调查仍在继续。Anthropic 的股票在承销商停止买入护盘的那一刻立刻跌破发行价，这取决于配售时间表，而非任何人对公司本身的判断。印度青年大会踹开办公室大门后拿回了两个账号，而与此同时 200,000 份政府封禁令与 540 万次 Meta 执法处置却无人问津。法国法院命令一家 DNS 解析服务商过滤域名，对方拒绝执行，直接撤出了法国。在每一件事里，正式程序都摆在那里——公司章程、招股书、服务条款、成文法——但在每一件事里，真正拍板结果的，都是比程序更具杠杆力的力量。

第二条主线是，机器产出的速度如今已经快过人类核验的速度，而首页讨论正在开始为此重新定价。Anthropic 发布了 VP ≠ VNP 证明及其 Lean 形式化代码，并在 README 中写下“尚无人类数学家核验过证明过程”，评论者随即直奔论文承认尚未分析的那两道障碍——相对化与代数化。Ladybird 的兼容性跃升，靠的是把智能体对准未通过的测试用例。有人带着一千名志愿者在 GitHub Issues 上认领任务，以每分钟五个 Pull Request 的速度重编译泄露的 GTA 6 Xbox 构建版。就连那支攻坚 P vs NP 的智能体集群也是真实存在的：实时运行的集群、公开的排行榜，以及至今为零的有效记录。瓶颈已经从“产出成果”转移到“判断它到底靠不靠谱”，而今天首页上还没有人能给出后半句的可行答案。

第三条主线是退出的代价。纽约州立法禁止对已购硬件收取订阅费，却紧接着豁免了一切需要联网回传的服务。Stalwart 实现了 Microsoft 的四套协议好让你得以离开 Exchange，代价却是继续替 Microsoft 协议栈续命。Tidal 正在删除 2,900 万首 AI 曲目，并将在日后每天拦截 85,000 次上传——这本质上是一场披着艺术原则外衣的曲库清理。Bandcamp 加上人机验证后，智能体选择服从母公司而非用户。O'Reilly 的那篇文章昨天就在榜上，到今天依然是全场的注脚：当目标函数被设定为某种并非你所期望的结果时，系统里的所有人都会收敛到同一个结局——而其中没有一个是反派。
