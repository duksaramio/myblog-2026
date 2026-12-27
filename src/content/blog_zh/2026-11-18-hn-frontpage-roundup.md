---
title: "Hacker News 首页精选 — 2026年11月18日"
pubDate: 2026-11-18
description: "AI 在同一天内发现了 nginx 中存在十年的漏洞与 Java Base64 解码器中的内存破坏缺陷，微软的软件包供应链遭到拆解，而 Google 自身的随机实验证实 AI Overviews 让出版商损失了 40% 的点击量。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

今日对完整排行榜单的全面扫描中，共有 151 篇报道突破 200 点，其中 26 篇为新上榜。其余均在过去四晚有过报道，更新后的分数列于文末表格。

基础设施底座中的两个内存安全漏洞在 24 小时内接连曝光，均由 AI 测试框架发现，也都在生产代码中潜伏多年。其中一个自 2015 年起便已存在；另一个则藏在 Java 的 Base64 解码器里——这本是一句根本不该成立的话。与此同时，当天真正造成实质破坏的来自信任层——CDN、软件包仓库、DNS 解析器、域名注册商——而非任何人写错了代码。

## Java4Shell：JDK Base64 解码器中的内存破坏漏洞 — 1,143 点

**1,143 点** · 316 条评论 · [calif.io](https://calif.io/java4shell/) · [HN 讨论](https://news.ycombinator.com/item?id=50538240)

CVE-2026-114938，CVSS 4.0 评分为 9.2。无需任何凭据的远程攻击者即可覆盖 OpenJDK 中的堆内存，以类似 Heartbleed 的方式将其读回，并最终实现远程代码执行。触发条件是 64 个 `A` 字符后接单个 `=`；在 OpenJDK 17 上则是 128 个 `A` 字符后接 `=`。

其触发机制足够具体、令人信服——这是任何安全公告必须通过的第一道检验。OpenJDK 在受支持的 x86-64 CPU 上使用 AVX-512 VBMI 指令集加速 Base64 解码，而缺陷正位于处理末尾字符的手写汇编代码中。面对上述 65 个字符的输入，OpenJDK 会分配一个 50 字节的结果数组。解码完前 64 个字符后，例程错误地处理了这个孤立的 `=`，计算出一个负的输出长度，而该无效长度随后变成了一次完整的 64 字节写入——超出数组末尾 62 字节。Java 最终会拒绝该输入，但此时相邻内存已遭破坏。

受影响范围相当庞大，但前提条件也同样明确：需运行 OpenJDK 17.0.6 及更新版本，且位于支持 AVX-512 VBMI 的 x86-64 平台上——包括 Intel Ice Lake 至 Granite Rapids，以及 AMD Zen 4 及更新架构；ARM64 不受影响。Calif 演示了在默认配置下针对 Keycloak、Jira、Confluence、JFrog Artifactory、Jenkins 和 PingFederate 的认证前 RCE，以及针对 Kafka、Solr、Elasticsearch、Gerrit 和 Spinnaker 的认证后 RCE。团队还证明，向恶意服务器发起 TLS 连接的 Java 客户端可通过 samczsun 的客户端利用链被攻破，这意味着“我们没有对外暴露服务”并不构成缓解措施。目前不存在通用利用载荷，每个部署环境都需要量身定制利用链。

真正让这起事件值得细读的，是其披露背后的成本账。Calif 的 Quang Luong 仅用一小时便发现了该漏洞，三小时内写出了可工作的利用程序，总 token 成本低于 $200。Calif 将这种成果称为“半人马黑客（centaur hacker）”，这一说法半带营销意味——他们正在兜售一套 AI 辅助研究品牌——但账目本身极具说服力。一名优秀研究员一小时的精力加上两百美元的推理开销，就在支撑银行、航空和电信系统的运行时中挖出了一个严重的认证前 RCE。这为进攻性研究确立了新的成本基准，而防御方尚未做好准备。

评论区比官方公告更有实用价值。Semgrep 发布了基于五个条件的免费检测脚本——HotSpot 系列虚拟机、x86-64 主机、17.0.6+ 版本、不在已修复版本集合内、存在 AVX-512——这正是大规模集群分诊的务实手段。有评论者在厂商发布任何声明前就指出了 `-XX:UseAVX=2` 这一临时规避参数。此外，堆布局章节也坦承了多数技术文章会遮掩的细节：该攻击对 RTT 和网络抖动敏感，因此 Calif 选择在与目标同一区域租用虚拟机，而非与网络条件硬抗。利用本身是真实可行的，但稳定性数据建立在物理距离足够近的假设之上。

请立即打补丁。OpenJDK 的安全公告和 Oracle 的 CPU（关键补丁更新）均已于 11 月 17 日太平洋时间下午 1 点发布。若暂时无法升级，可通过 `-XX:-UseBASE64Intrinsics` 禁用该加速路径，或使用 `-XX:UseAVX=2` 禁用 AVX-512——仅限 x86-64 平台，因为 ARM JVM 携带该参数时会拒绝启动。

## Quad9 退出法国市场 — 870 点

**870 点** · 418 条评论 · [blog.cloudflare.com](https://blog.cloudflare.com/quad9-withdrawal-from-france/) · [HN 讨论](https://news.ycombinator.com/item?id=50538994)

11 月 24 日，运营 9.9.9.9 的瑞士非营利组织 Quad9 将停止响应来自法国的 DNS 查询。它离开并非出于运营成本原因：巴黎法院因 Quad9 拒绝代表 beIN Sports 屏蔽一份盗版体育流媒体域名清单而对其处以罚款，眼下还有约二十起类似案件悬而未决，撤出法国是它唯一负担得起的选择。

Cloudflare 在博文中将此事比作“煤矿里的金丝雀”，但随后拒绝说明如果自己遭遇同样处境会作何选择。评论者敏锐地注意到了这一点。讨论串中获赞最多的批评并非针对法国，而是指出 Cloudflare 花了四个段落暗示自己可能撤出，却始终不愿给出明确的触发底线。比利时法院此前已发布命令，若 Cloudflare、Google 和 Cisco 未能在 2027 年 1 月初之前通过其公共解析器实施屏蔽，将对其处以罚款。Cloudflare 从未执行过此类屏蔽。到头来要么照办、要么拒绝，而这篇博文显然把两条退路都留着。

真正令人担忧的是运维层面的细节，Cloudflare 对此直白点明：Quad9 的法国用户涵盖政府机构、教育机构、医院和公用事业部门，而 Quad9 根本无从通知他们。它手里没有可以群发邮件的客户名单。一旦解析器停止响应，这些网络就会在没有任何解释、也没有任何有效错误提示的情况下突然中断。Cisco 此前也曾在类似压力下将 OpenDNS 撤出法国、葡萄牙和比利时。由此形成的模式是：下达 DNS 屏蔽令的成本极低，而解析器唯一真正有效的防线只有撤离，最终将一场版权纠纷演变成公共基础设施的服务中断。

Quad9 首席技术官 John Todd 现身讨论串表示，自己正在参加 IETF 127 会议，至今未在版权方行业之外遇到任何支持法国这一裁决结果的人。他还向读者征集一篇资料翔实、有据可查的长篇论据以递交给政策制定者——随后便有一篇获 485 点的配套文章出炉，将每一项论断都溯源至法院裁决或一手文件。这比绝大多数首页讨论更有建设性。博文自身的结论——公共 DNS 解析器并非合适的卡脖子节点，因为连带损害全落在了无力绕行的人群头上——并不算什么新颖论点；它只是客观正确，并且如今已经连输两场。

## nginx 曝出两个未授权 RCE 漏洞，其一已潜伏 11 年 — 787 点

**787 点** · 329 条评论 · [wiz.io](https://www.wiz.io/blog/nginx-http2-rce-vulnerabilities) · [HN 讨论](https://news.ycombinator.com/item?id=50547374)

CVE-2026-123633 与 CVE-2026-123007 均为 CVSS 4.0 评分 9.2 的严重漏洞，均属于未授权远程代码执行，且均要求启用 HTTP/2。CVE-2026-123007 中的整数下溢问题可追溯至 2015 年的 nginx 1.9.5；另一个释放后使用（use-after-free）漏洞则已存在约六年。Wiz、Ikotas Labs、Metnir、Rapid7 和 Xint 各自独立发现了这两个漏洞——这一细节足以让人重新审视所谓“还没有人发现过”的侥幸心理。

Wiz 在仅托管普通静态文件的 nginx 实例上成功演示了代码执行——无需后端应用，也无需任何第三方模块。这一点至关重要，因为面对反向代理漏洞时，人们的本能辩解往往是“后面的应用没事”，而这一次代理服务器本身就是目标。nginx 承载着超过 2.25 亿个网站的前端流量。虽然 HTTP/2 并非默认开启，但仍有约 12% 的服务器启用了该协议，在互联网体量下这依然是一个极其庞大的数字。关闭 HTTP/2 即可彻底缓解该问题，这也正是此次漏洞披露时间线值得审视的原因。

看一看日期节点：Wiz 于 10 月 21 日报告了 CVE-2026-123633；F5 在 11 月 10 日提供了供审查的补丁。与此同时，修复提交早在协调披露前一周就已合入开源仓库，且据评论者指出，该提交信息中明确写出了报告方 Xint.io 的名字。这意味着整整一周内，任何紧盯 nginx 提交记录以寻找可利用缺陷修复的人，不仅掌握了漏洞本身，还拿到了其严重程度的强烈暗示；而防御方却一无所知，因为官方并未发布任何公开安全通告。F5 直到 11 月 18 日才正式发布版本并公开披露。认为当初哪怕冒着泄露信息的风险也应尽早发出“立即关闭 HTTP/2”公开通告的观点，显然并非没有道理。

Wiz 毫不讳言为何这类漏洞会在当下集中涌现，其原因与 Java4Shell 如出一辙：他们的 Atlas AI 测试框架找出了这两个漏洞，并借助 Gemini 4 Carbon 与 ChatGPT 5.6 Sol 验证了实际影响。他们的那句话——“复杂性已不再能作为阻碍漏洞发现或利用的屏障”——堪称本周的核心命题。短短两周内，PHP、nginx 与 JDK 这三款基础软件接连曝出三个内存安全漏洞，且全部藏身于历经多年人工审查的代码之中。

## AI 正在扼杀 All About Berlin — 732 点

**732 点** · 664 条评论 · [nicolasbouliane.com](https://nicolasbouliane.com/blog/death-by-ai) · [HN 讨论](https://news.ycombinator.com/item?id=50542705)

Nicolas Bouliane 自 2017 年起一直运营着 All About Berlin——一个面向移民的德国官僚体系指南网站。这类站点之所以存在，是因为官方文件晦涩难读，需要有人替你啃完并梳理清楚；甚至连柏林移民局都在引用他整理的*关于该机构自身*的数据。该网站的流量连续增长了七年，随后却被 Google 的 AI Overviews 夺走了大约 75%。如今他的页面在搜索结果中只占广告位下方的一个位置，紧接着就是基于他的内容训练出的 AI 回答，最后才附上一个链接。

有必要说明背景：这篇文章写于几个月前，此次是作为重新提交再度登上首页的。Bouliane 本人在讨论串中也证实了这一点，并表示此后情况进一步恶化，虽仍能靠网站维持生计，但明年或许是他全职运营该站的最后一年。文章之所以再度引发关注，并非因为那张流量下跌曲线，而是因为 Google 上周宣布 AI 回答将彻底取代搜索结果并在其中植入广告——这把一种趋势变成了明确宣告的终点。

在揭示置身其中的真实感受方面，这篇讨论串是今日全站最有价值的内容，而问题的核心其实并不在于钱。Bouliane 写道，流量的损失尚可承受，真正无法接受的是声音的消失：“如果我的作品只是被混进一段 AI 生成的回答里，我就失去了自己的声音与读者。我字斟句酌写下的文字失去了意义，也不会再有人与我握手、请我喝上一杯啤酒。”有评论者给出了比个人感慨更深一层的结构性剖析：搜索引擎在法律上向来存在争议，但之所以长期被各方容忍，是因为双方存在互惠契约——Google 展示摘要，同时为你导流读者。AI Overviews 在保留抓取的同时撕毁了这一契约。大语言模型就像一座版权洗白厂：它对文本进行足够程度的改写，从而切断回溯至原作者的纽带，而这种改写本身就是其售卖的产品。

讨论串里给出的现实建议是把你在意的一切内容都放进付费墙后——这既坦诚，也精准勾勒出了 Web 的未来图景：少数面向付费读者撰写的订阅制站点，一大层专门为了被摘要而生产的 AI 生成内容，以及中间地带的彻底消失。而 All About Berlin 赖以生存的，恰恰正是这个中间地带。

## AI 回答使出版商点击量减少 40% — 676 点

**676 点** · 525 条评论 · [revscope.co](https://revscope.co/blog/search-seo-geo-2026/) · [HN 讨论](https://news.ycombinator.com/item?id=50540178)

这正是上一节流量曲线背后的量化数字，且这一次终于有了严谨的实验设计作为支撑。RevScope 的文章介绍了 Saharsh Agarwal 与 Ananya Sen 开展的一项随机实地实验：研究人员向部分美国桌面端用户隐藏了 AI Overviews，并对比了实验组与对照组的数据。结果显示，展示 AI Overview 会使流向外部网站的点击量减少约 39.8%。

这是一项随机对照实验结果，而非流量后台的相关性推算，其结论几乎与 SEO 行业此前基于观测数据估算出的数值完全吻合——SparkToro 统计 2026 年初零点击搜索占比达 68%（2024 年为 60%），Ahrefs 则测得当 AI Overview 出现时，排名靠前页面的点击率下降了 58%，高于约八个月前的 34.5%。当受控实验数据与杂乱的观测数字在 1 个百分点内达成一致时，争论也就此终结。

讨论串中的坦诚比这组数字本身更有分量。最高赞评论承认产品体验确实更好了：过去查今晚《周六夜现场》（SNL）有哪些嘉宾，得翻过十页标题党网页再往下滑半天，如今答案直接摆在眼前。多位评论者表示，他们自己对外链的搜索点击减少幅度远超 40%，因为他们要的是答案，而非搜索过程。分歧并不在于用户是否从中受益，而在于当底层的原创内容层不复存在时，上层的答案层还能否维系——而整个讨论串里没有任何人拿得出解决这一矛盾的机制。

评论区对悲观前景的概括比原文更为精准：当供 AI 回答训练和引用的网页不再有人撰写，AI 回答的质量就会随之恶化，而由此留下的真空将被专门用来操纵 AI 输出的页面填满。这并非对 Google 激励机制的揣测，而是上一代搜索结果身上已经发生过的现实，同一批参与者必将故技重施。

## Nvidia 财报中的新加坡营收条目 — 650 点

**650 点** · 295 条评论 · [ft.com](https://www.ft.com/content/dbde7a30-548c-4f9d-a4be-7898a0c24dcf) · [HN 讨论](https://news.ycombinator.com/item?id=50534631)

《金融时报》（FT）的原文设有付费墙且无法加载，因此以下内容请视为 HN 讨论串中的转述版本，而非原报道本身。其核心说法是：恰逢总营收达到 $104bn 之际，Nvidia 停止了单独列出新加坡地区营收，且时间点与 Megaspeed 制裁风波及 Jensen Huang 辞职的消息重合。

两条评论完成了原报道本该做好的功课，但指向了截然相反的方向。第一条评论指出，$104bn 这一数字实为 Nvidia 新加坡子公司的对外营收，涵盖所有经由该实体走账的订单——这在商业上很正常，因为终端客户并不直接向 Nvidia 采购，而是通过 Wistron、Foxconn、Asus、Lenovo 等 OEM 与 ODM 厂商下单。当一家超大规模云厂商订购服务器时，由其中某家代工厂记账下单，财务报表上的地理归属跟随的是开票实体而非实际机柜所在地。按此理解，该数字纯属会计口径产物，“新加坡贡献 $104bn”的说法犯了范畴错误。

第二条评论则提出了一个亟待解释的问题。有人翻出了 Nvidia 实际的 10-Q 季报：2025 年 7 月的财报注明按“客户账单所在地（Customer Billing Location）”统计地区营收，其中新加坡单季营收被单独列为 $10bn；而在 2025 年 7 月之后，该表格的统计口径变更为“按客户总部所在地（Customer Headquarters Location）”。这种口径调整能让某个司法管辖区在实质营收毫无变动的情况下直接从披露表格中消失，且恰恰发生在出口管制审查升温的同一时间窗口内。无论背后实情如何，一家公司在某一地区刚刚成为法律审查焦点之际修改地区营收披露口径，招致如今的质疑实属必然。

## ID.me 的服务条款与你的报税登录绑定在一起 — 482 点

**482 点** · 251 条评论 · [consumerrights.wiki](https://consumerrights.wiki/w/ID.me_terms_required_for_IRS_sign-in) · [HN 讨论](https://news.ycombinator.com/item?id=50540437)

这篇 wiki 页面写得干巴巴的，而这正是它的意义所在：它白纸黑字地记录了当你使用 ID.me 登录 IRS 时究竟同意了哪些条款。除非你在 30 天内选择退出，否则任何争议都将提交具有约束力的仲裁，而非由法官或陪审团审理。隐私政策声明 ID.me“可能将信息用于营销目的”，并可在公司出售或合并时转移这些信息。条款中确实设有一项例外——在未经同意或不符合其他列明例外情况的前提下，来自州或联邦身份验证的数据不会用于 ID.me Shop 的营销——而这一例外条款的存在本身就是关键发现：它恰恰说明默认规则并非如此。

10 月 28 日，ID.me 取代了 TreasuryDirect 的传统登录方式。实际上由政府直接运营的 Login.gov 同样可用于登录 IRS，而 IRS Direct Pay 支持直接使用银行账户付款，根本无需登录。因此所谓“必须使用”的说法并不成立；替代方案确实存在，只是宣传得少得多。

讨论串中浮现出一个你虽意料之中、却很难凭空编造出来的故障模式：注册 ID.me 必须使用智能手机。有评论者表示自己认识一位持有 TreasuryDirect 债券但不用智能手机的人，如今似乎已经无法兑付。另一位评论者则在切换前宁可承担罚金卖掉了全部债券，只为彻底避开 ID.me。白宫曾表示所有联邦机构必须在两年内提供 Login.gov 登录选项。对于一笔无法取出的储蓄债券来说，两年实在太长了。

## 无薪工作三十小时后，他们动用了他的 LinkedIn 账号 — 478 点

**478 点** · 125 条评论 · [reddit.com](https://reddit.com/r/recruitinghell/comments/1xyr6ml/interviewed_at_a_yc_startup_spent_30_hours/) · [HN 讨论](https://news.ycombinator.com/item?id=50542135)

一名求职者走完了一家 YC 投资的招聘初创公司的完整面试流程：先是十小时的居家作业，随后在旧金山进行了为期两天、每天十小时的现场考核。整整三十个小时毫无报酬，做的全是实际岗位工作——联系真实的候选人、接听电话、把人选推荐给公司的真实客户。而将他的个人 LinkedIn 账号接入对方平台，被列为明确的前置条件。

在对方杳无音讯三周后，他发现自己的账号一直在不知情的情况下对外发送好友请求和私信。这些消息将他介绍为该初创公司的员工，而收到的回复则被路由至公司的一名在职员工。他的名字、他的人脉，换成了他们的销售线索。

这其实是两个相互独立的问题，而讨论串却屡屡把它们混为一谈。第一，无偿工作三十小时并直接为客户创造商业价值，在欧洲大多数国家属于违反劳动法的行为，在其他地方也是赤裸裸的压榨——评论者指出，英国仅在雇主无法从中直接获利的前提下才允许无薪试工班次，而本案恰恰相反。第二，“连接你的 LinkedIn”正在被当作一项资产予以收割，而一旦求职者对公司失去利用价值，公司可以如何处置早已获得的 OAuth 授权，至今没有任何行业规范加以约束。

标题中特地带上 YC 是有道理的，也完全公允：YC 为旗下孵化公司制定了行为准则，并对它们如何招聘有着明确态度。这正是批次级规范本应防范的问题，而那名求职者最终唯一的维权途径却只是在 Reddit 上发帖。

## Phrack 73 — 459 点

**459 点** · 72 条评论 · [phrack.org](https://phrack.org/issues/73/introduction_md) · [HN 讨论](https://news.ycombinator.com/item?id=50535992)

这一期于 11 月 17 日发布，是自 2025 年 8 月以来的首期，体量极为庞大。其中包括关于 Halvar Flake 的人物专访（prophile）、通过 vDSO 实现的 Docker 逃逸、“Sheaves 时代”的 UAF 漏洞利用、经由 Skia 实现的 Chromium 渲染器沙箱逃逸——作者正是 Quang Luong，也就是今天头条 Java4Shell 披露的同一位研究员——还有一篇基于 Lua 的堆风水研究、来自 PhrackCTF 的两个 WinFsp 0-day，以及一个名为 Mystique 的 x86 变形编译器。

让这一期成为当代文献而非怀旧纪念品的，是其中有三篇文章直接切入了今天首页所有人都在争论的主题：《LLM 时代的内核漏洞利用开发之旅》《关于信任 AI 的思考：LLM 内部的病毒》以及《现实世界中的机器学习后门攻击》。地下安全圈并没有被 AI 颠覆，而是将其吸收进了自己的工具箱——写 shellcode 的还是同一批人，如今他们也在撰写分析文章，探讨智能体（agents）对这一领域意味着什么。

讨论串提出了 Phrack 从未给出过干脆回答的那个问题：当一期杂志包含一个可用的 Docker 逃逸漏洞时，它此前是否经过负责任的协调披露？有时会，并不总是如此，也没有硬性规定。这种模糊地带正是 Phrack 得以延续至今的承重结构，讨论串里的每个人都心知肚明。

## 微软多个代码仓库突然下线，而背后的原因比断服本身更糟 — 444 点

**444 点** · 96 条评论 · [github.com/microsoft/onnxruntime](https://github.com/microsoft/onnxruntime) · [HN 讨论](https://news.ycombinator.com/item?id=50539610)

在 11 月 17 日 UTC 时间约 22:20，`github.com/microsoft/onnxruntime` 开始返回 404。没有提前通知，没有重定向，也没有归档横幅。七个或更多相关的微软仓库一并下线，连同 issue 历史和安全讨论记录一起消失。`pip install onnxruntime` 和 NuGet 软件包依然可用且仍带有签名，`onnxruntime.ai` 文档站也仍在运行；但如果你依赖源码构建、通过 `curl` 拉取 GitHub Releases 产物，或使用 git submodules，你的 CI 就会在毫无解释的情况下直接报错中断。

据《The Register》报道，原因在于微软官方 Python 软件包 `agent-framework` 遭到劫持。PyPI 上的 1.26.1 和 1.26.2 版本会安装信息窃取程序。1.26.1 曾被回滚至安全版本，但随后 1.26.2 又通过微软的官方 PyPI 发布账号上传，这说明当安全研究员报告第一个恶意版本时，发布凭据依然处于有效状态。该软件包月下载量约为 200,000 次。

该恶意软件的恶劣之处非常具体：它甚至不需要被 `import`。只要安装了该软件包的 Python 解释器启动，就足以触发数据收集流程——抓取环境变量以及 Azure、Git、Docker 和 Hugging Face 的凭据文件，经 base64 编码装入 JSON 数据块，然后发送至一个硬编码的 `webhook.site` 地址。同时它还会拉取真正的 1.26.0 版本，以维持正常功能并伪装成合法包。它不做持久化驻留——只在解释器启动时运行一次——这对检测而言反而更糟而非更好，因为事后根本找不到任何残留的植入物。

微软的官方声明是“我们在调查恶意内容期间已将部分仓库设为私有”。无论是微软还是安全研究员，都没有将 ONNX Runtime 下架与该软件包失陷直接关联起来；这可能是一次预防性清查，也可能重演了微软在 2026 年 6 月检测到恶意代码后一口气撤下约 70 个仓库的做法。但值得注意的是这种应对方式暴露出的现实：微软在那一刻手里唯一可用的杠杆，就是让自己名下的代码全部变得无法访问。每一个依赖公开仓库的下游构建流水线，都在为三跳之外的供应链失陷买单。

## 微软发布七款模型，并将其标榜为高性价比 — 415 点

**415 点** · 167 条评论 · [microsoft.ai](https://microsoft.ai/news/introducing-mai-code-2-and-mai-code-2-flash/) · [HN 讨论](https://news.ycombinator.com/item?id=50535885) · [Ignite 阵容，331 点](https://news.ycombinator.com/item?id=50548021)

Ignite 大会共发布了七款模型，其宣传口径几乎把每一项主张都包装成了与竞争对手模型的相对比值，而非绝对指标：在 CyberGym-E2E 上，MAI Cyber 2 Flash 以不到 GPT-6 Astra 单任务成本 2% 的开销超越了后者的质量；MAI Code 2 达到了 GPT-6.1 Sol 98% 的水平，价格约占 40%，并达到 Opus 5.5 96% 的水平，价格仅占 5%；MAI Code 2 Flash 在 65% 的价格下追平 GPT-6 Luna，并以 20% 的价格追平 Haiku 5.5；MAI Image 2.7 在 Artificial Analysis 图像编辑榜上登顶，定价仅为 GPT Image 2.6 Sunburst 的五分之一；MAI Realtime 1 击败 GPT-Realtime 2.1，每分钟音频起价 $0.01。

脚注里的限定条件承担了大量说明工作，而且罕见地大多对微软自身有利。Code 2 的成绩取自 DeepSWE 1.1、Terminal Bench 2.1、SWE-Atlas 和 FrontierCode v1.1 的平均值，文章还直白写道这些模型“明确尚未针对基础科学研究以及超长时程智能体任务等更困难的问题进行调优”。这属于厂商主动划出自家基准测试边界的做法，值得肯定。

讨论串中的一线实测反馈比跑分表更有信息量。一位评论者表示，今天 Copilot 以半价提供了 MAI Code 2，他切换过去后，模型顺利解决了 WSL 中棘手的 Python 构建问题和一堆 Azure Bicep 部署报错——“没觉得和 Claude Opus 有什么差别”。第二位评论者也给出了相同评价。虽然这只是两条个案，但都是来自真实生产工作而非榜单刷分的个案，而且正好印证了“以 5% 的价格实现 Opus 96% 的能力”这一说法。这才是对 Anthropic 和 OpenAI 构成的真正威胁：问题不在于微软是否拥有最强模型，而在于第二梯队如今已经足够接近，价格差距开始起到决定性作用。一位评论者说出了显而易见的结论——如果这一趋势成立，按前沿模型估值倍数去参与 Anthropic 的 IPO 并不是一笔划算的买卖。

## 德意志银行 1,500 万份泄密文件 — 409 点

**409 点** · 145 条评论 · [inside-db.com](https://www.inside-db.com/) · [HN 讨论](https://news.ycombinator.com/item?id=50547620)

这项由 Himal、《金融时报》（FT）、Malaysiakini 和 Dawn 联合展开的调查，基于超过 1,500 万份泄密文件——多为 Outlook 邮箱导出数据——覆盖了一家银行最不愿被外界翻阅的部门：反金融犯罪、制裁监控、内部审计，以及决定哪些高风险客户可以保留的委员会。目前已披露的发现包括：至少 24 笔与 Jho Low 相关的交易，总额达 1.7298 亿欧元；与一名卡塔尔王室成员之间模糊了投资者、客户与交易对手方界限的往来；以及一套向 Siemens 兜售的税务模型，每年使德国国库损失高达 3,000 万欧元。

讨论串中质量最高的一条评论来自参与调查的一名记者，谈到了技术栈：联合调查团队通过 OpenAleph 共享语料库，这是一款基于 ElasticSearch 并采用 FollowTheMoney 数据模型的工具，其源头可追溯至 Friedrich Lindenberg。1,500 万份文档并不是编辑部靠人眼去读的数量级，而是靠查询去检索的数量级；这项报道之所以诞生在 2026 年而非 2016 年，正是因为分析工具终于跟上了。

针对研究方法论的质疑同样合理，且尚未得到回应：调查联盟表示将在未来数月继续进行新闻层面的评估，但不会公开原始数据。有评论者指出，选择性隐去信息本身就是一套完整的叙事控制机制，甚至完全不需要撒谎。而反方的理由——原始邮箱转储中包含大量无辜人员的个人数据——同样成立。两件事都是事实，最终这篇报道呈现成什么样子，取决于调查联盟在二者之间更看重哪一边。

## Rømer 测出光速 350 周年 — 402 点

**402 点** · 135 条评论 · [sciencenorway.no](https://www.sciencenorway.no/culture-history-history-of-science/350-years-ago-this-man-discovered-that-light-has-a-finite-speed/2737969) · [HN 讨论](https://news.ycombinator.com/item?id=50536813)

1676 年，Ole Rømer 注意到木卫一（Io）的食相时刻会随着地球在公转轨道上的位置变化而相对预测时刻表发生偏移，并将这种偏移解读为光需要时间来跨越这段距离。由于当时天文单位的数值有误，他算出的具体光速值偏差很大；但推理本身却是正确的，这正是整件事最耐人寻味的地方——哪怕测量尺度存在他当时无法核验的倍数误差，依然得出了正确的结论。

原网页内容单薄，正文也无法加载，真正有价值的是评论区：一位评论者贴出了基于此次测量的漫画，另一位分享了位于哥本哈根郊外、Rømer 天文台旧址所在的 Kroppedal 博物馆链接，还有第三位推荐了讲解得更清楚的视频。有人提到，当他们问别人人类最早在什么时候意识到光速是有限的，最常见的猜测答案竟然是 1950 年。

## AI 编程代理将瓶颈转移到了代码审查 — 311 点

**311 点** · 421 条评论 · [complexdiscovery.com](https://complexdiscovery.com/harvard-researchers-find-ai-coding-agents-shifted-the-bottleneck-to-code-review/) · [HN 讨论](https://news.ycombinator.com/item?id=50538303)

这是一篇由哈佛大学博士候选人 Fiona Chen 和 James Stratton 撰写的工作论文，样本覆盖 718 家公司。在采用 AI 编程代理的企业中，工程师新增的代码量增加了约 30%，但最终完成交付的工作量并未出现可测量的增长，而代码通过审查的耗时则延长了 49%。

应当恰当注明其局限性：这是一篇就业市场论文（job-market paper），目前没有证据表明已完成同行评审，且仅衡量了单一环节。但趋势的方向才是关键，而且毫不隐晦：工具压低了生产代码的成本，却原封不动地留下了验收代码的成本，于是排队拥堵就发生了转移。任何引入了编程代理却仍以“代码行数”或“提交的 PR 数量”来考核的组织，在报表上看到的是凯歌高奏，实际交付的软件数量却原地踏步。

评论区宛如一份一线田野报告，来自不同角度的反馈高度趋同。一位拥有 25 年经验的代码审查者表示，如今智能体写出代码的水平至少和自己相当，而且它们互相审查代码时找 bug 的能力比他还强——但发现问题只是代码审查工作的一部分。另一位则称自己的全部工作已经变成了审查过度设计的合并请求：AI 给出的方案能跑通，却普遍存在过度工程化，换作有工期压力的人类工程师本会选择最简单的实现。第三位写道：“我整天干的活就是审查 AI 写的代码，不是自己让它写的，就是同事让它写的。我真的非常讨厌这样。”

## Codeberg 域名被注册商暂停解析 — 291 点

**291 点** · 294 条评论 · [social.anoxinon.de](https://social.anoxinon.de/@codebergstatus/117636437840688845) · [HN 讨论](https://news.ycombinator.com/item?id=50544261)

当天有一段时间，`codeberg.org` 完全没有任何响应。既不是 502 错误，也不是证书异常——该域名彻底无法访问，因为它已经从 Codeberg 的 NameSilo 账户中消失。NameSilo 随后确认该域名已被暂停，并将事件转交至滥用处理团队。待 DNS 传播完成后域名恢复访问，但 Codeberg 仍未从对方的滥用处理部门得到任何官方答复。

令人不适的细节在于，Codeberg 是一家德国非营利组织，却选择了美国域名注册商。对于整座代码托管平台而言，这就是一个单点故障——掌握在一家可以在任何人给出解释之前就先暂停域名的公司手里，而唯一的恢复通道是一条没有任何 SLA 保障的滥用申诉队列。评论者从两个方向指出了国家主权的问题：域名注册商正是司法管辖权真正长出牙齿的地方，而“我们绝不会这么做”从来不是一种有效的控制手段。

## 能量基推理器宣称推理成本降低 385 倍 — 284 点

**284 点** · 44 条评论 · [energy-based-reasoners.github.io](https://energy-based-reasoners.github.io/) · [HN 讨论](https://news.ycombinator.com/item?id=50543989)

这是一个宣称通过能量基模型（EBM）将推理效率提升 385 倍的研究站点——也正是 Yann LeCun 一直通过 Logical Intelligence 极力主张的技术路线。该主张在机制上具有合理性：EBM 通过迭代收敛到低能量解，而非逐个采样 token，因此可以根据问题难度而非序列长度来分配算力；但其局限性也正是十年来一直将 EBM 挡在生产环境之外的那些老问题。

讨论串中有两条值得一读的评论，且都以颇具建设性的方式给这一说法降了温。一条拆解了该方法在数独问题上的实际做法：将违反线索的概率清零，按能量值对单元格排序，优先修复冲突最严重的位置。评论者客气地指出，这不过是加了额外步骤的约束求解器。另一位花了一年时间研究 EBM 的评论者则表示：“它们作为验证器确实令人印象深刻，但训练起来难如登天，而且高度局限于特定细分领域。”385x 只是推理侧的数字，真正的账单在训练端，而网站却把最不反映总成本的数字摆在了最前面。

## Gemini 4 Carbon 为何响应缓慢 — 259 点

**259 点** · 135 条评论 · [kernel.dev](https://kernel.dev/blog/why-is-gemini-4-carbon-taking-so-long/) · [HN 讨论](https://news.ycombinator.com/item?id=50541790)

一篇分析 Google 前沿模型为何在 token 吞吐量和 token 利用效率上双双偏低的文章。讨论串的共识认为这是结构性取舍，而非系统 bug：Google 拥有足够的算力来专门为质量做优化，同时用另一款模型 Hydrogen 来承接高效率服务需求。Carbon 主打的是质量牌，而这一选择的时间账单由每一位苦苦等待响应的用户来买单。

一条来自真实工作场景的反向观察颇有意思：有用户表示 Carbon 虽慢，但在领教过“Claude 的推土机式作风”后，Carbon“能以更克制轻巧的手法解决问题，同时依然朝着合理的架构方向推进”，并且能很好地消化不断蔓延的需求变更。盯着模型思考时，慢与细致往往难以剥离；该用户认为这种权衡在架构设计工作中物有所值，但在快速迭代中则不然。另一位 Google 长期用户表示自己总会绕回 Argon，并指出在安全策略方面 Argon 的触发拦截要少得多——关于模型行为与拒答机制的这句话，值得做比评论区更深入的探究。

## 其余上榜新报道

- **[Solid 2.0](https://www.solidjs.com/blog/solid-2-0-the-long-hold/)**（[369 点](https://news.ycombinator.com/item?id=50536387)，115 条评论）— 距离 1.0 发布已过去五年。核心亮点是异步依赖图（async graph）：计算节点可以返回 promise，响应式系统能够原生理解它们，这相当于 Solid 终于正面回答了 Remix 曾尝试解决的服务端/客户端边界问题。一位评论者实测了代价——其计数器组件经 brotli 压缩后的体积从 1.9.18 版本的 4.8 KiB 暴涨至 2.0.0 版本的 20.3 KiB；另一位则指出文中“专为智能体编写而设计”那一节实际上只是改进了诊断信息，换言之，面向人类的特性和面向智能体的特性到头来其实是同一批特性。

- **[jQuery 4.1.0](https://github.com/jquery/jquery/releases/tag/4.1.0)**（[368 点](https://news.ycombinator.com/item?id=50537156)，197 条评论）— 仍在持续发版。评论区像是一场温情的追思会：十几年没用过 jQuery 的开发者纷纷现身，感叹“先选定再链式调用”的模式是前端领域最后一个让人觉得是在顺应语言而非对抗语言的 API 设计。被低估的损失在于其事件模型——任何对象都能触发事件，而不局限于 DOM 节点，这至今仍是比大多数现代状态管理库更干净的逻辑解耦方式。

- **[俄罗斯据报曾策划在波兰发动大规模伤亡袭击](https://www.yahoo.com/news/world/articles/russia-reportedly-planned-mass-casualty-090500574.html)**（[316 点](https://news.ycombinator.com/item?id=50547344)，130 条评论）— 一项据称旨在嫁祸给乌克兰的袭击阴谋。评论者对“假旗行动”的逻辑合理性提出强烈质疑：一场会抬升波兰民众对乌克兰支持度、甚至可能把波兰直接拉入战争的袭击，俄罗斯何以会想要看到这种结果，实在令人费解。多位评论者注意到几乎没有任何英文主流媒体跟进报道，这一现象本身和报道内容同样值得掂量。

- **[Archive Team 正在归档苹果支持社区](https://wiki.archiveteam.org/index.php/Apple_Discussions)**（[256 点](https://news.ycombinator.com/item?id=50539747)，104 条评论）— 苹果讨论区将于 11 月 20 日永久关闭，Archive Team 正抓紧抓取数据。评论区的情绪毫无滤镜可言：这个社区过去只是苹果用来敷衍用户、代替人工回答的挡箭牌，置顶回复经常是错的，真正有用的内容往往是某个陌生人埋在 700 条“我也是”跟帖底下的修复方案。但它依然值得归档，因为“大多没用”与“2014 年某台设备究竟是如何修好的唯一历史记录”这两件事并不矛盾。

- **[VisualBasic.World](https://visualbasic.world/)**（[224 点](https://news.ycombinator.com/item?id=50511874)，99 条评论）— 一座保存了 1997 年至 2012 年 Planet Source Code 投稿作品的陈列馆。评论区里到处是翻出自己少年时代上传代码的开发者。一条观察比怀旧本身更耐人寻味：这类档案记录了一个特殊的年代，那时人们会公开发布粗糙、古怪、明显未完成的作品，因为公开发布是分享代码的唯一方式。如今 AI 辅助清理正在把一切代码推向平庸而体面的中位数水平，那个时代的同类产物在当下已经找不到明显的栖身之所。

- **[完美的 SimCity](https://www.jeffquast.com/post/a-perfect-simcity/)**（[210 点](https://news.ycombinator.com/item?id=50504373)，118 条评论）— 一篇分析最优运行的《模拟城市》（SimCity）究竟长什么样子的文章，结果是全城只有铁路、没有公路，并且精确调控着饿死人口的比率。评论区指出了显而易见却略显冷峻的隐喻：优化器总能找到退化解，而由真实人类居住的现实城市根本不可能那样去优化。此外还提到一个停车场冷知识——SimCity 的设计师曾测量现实中的城市，发现杂货店按面积算绝大部分其实是停车场，这一发现直接重塑了游戏的土地利用模型。

- **[Alloy CSS](https://alloyhtml.com/example.html)**（[207 点](https://news.ycombinator.com/item?id=50532385)，37 条评论）— 基于现代 CSS 构建、在关闭 JavaScript 的情况下仍可正常工作的对话框、菜单和选项卡。评论区最有力的卖点来自安全性论证：无需 JS 的网站可以直接在 `CSP` 中彻底禁用脚本，这等于从根源上关掉一整类攻击面，而不只是事后缓解。现实阻力同样直接——它的类名过于通用，极易与现有样式表冲突，因此想要采用它，要么从零起步新建项目，要么就得给所有类名加上前缀。

## 热度变动

昨晚榜上的八篇报道值得再次提及，因为分数增量本身就是论据。

**GPT-6.2 Astra 与 Sol** 从 781 点跃升至 1,332 点，单日暴涨 551 点——成为今日全版面涨幅最大的一条。推动热度的不是跑分，而是定价：在得分大致相当的前提下比 GPT-6 Astra 便宜 20%，这让所有“我们负担不起全天候运行智能体”的反对意见都变成了电子表格里的算术题。

**NSA 机密网络故障**从 278 升至 659。昨天它还只是一则“尚无网络攻击证据的断网新闻”；今天它已是国家安全板块最受关注的报道，讨论串的焦点也从“发生了什么”转向了“这类事故到底有多频繁”。一位评论者给出了一句唯一称得上诚实的总结：NSA 内网差不多每年都会瘫痪一回，这一次的不同之处在于报道声量，而不是事故数量。

**学校手机禁令**从 1,047 攀升至 1,278，且讨论串非但没有泛化，反而变得更具技术深度。方法论质疑如今已成最高赞评论：事前趋势分歧（diverging pre-trends）、跨州界倾向得分匹配（propensity-score matching），以及在双重差分模型之上再叠加一层增值模型——这三处环节都极易出错，且同一环境下曾有一项类似研究未发现显著效果。0.01 个标准差的差异确实存在且微弱；但它是否既是 0.01 又是因果关系，至今仍在争论之中。

**苹果多项服务宕机**从 472 升至 713——状态页一直亮红灯就是这个结果。**Optimizely** 再涨 45 点至 695 点，评论区最精辟的一句话谈的不是攻击手法而是架构：标签管理器（tag managers）之所以存在，是为了让市场团队无需工程师介入就能往页面里加脚本，其最终结果就是每篇新闻文章都要从所有受害站点早已无条件信任的同一个域名加载 10 MB 的 JavaScript。**卡内基梅隆大学 CS Learn** 冲上 2,348 点，批评声音也收束到了一个非常具体的槽点上——教室正中央只架了一支麦克风录像，教授走开后整整将近一分钟声音几乎消失。**最佳测试框架（best-harness）之争**从 283 升至 415，而 **Claude Code 验证文章**从 220 升至 290，两者从两端印证了同一个结论：测试与执行框架（harness）和模型本身同样重要，最终胜出的是那些为检查输出构建了验证手段的团队。

## 仍在榜上的热门报道

以下每篇报道均在过去四期汇总中介绍过。表格中的数字为今日抓取结果与昨晚发文时的对比。

| 报道标题 | 上期记录 | 11月18日 |
| --- | --- | --- |
| [Jensen Huang resigns](https://apnews.com/article/nvidia-megaspeed-china-singapore-huang-5403f152a601cf82ce939f1d24fffa0f) | 4,058 | 4,059 (+1) |
| [Carnegie Mellon is putting computer science courses on YouTube for free](https://www.cs.cmu.edu/learn/) | 2,238 | 2,348 (+110) |
| [SpaceX catches the Starship to end Flight 15](https://www.spacex.com/launches/starship-flight-15) | 1,752 | 1,758 (+6) |
| [FAA issues national ground stop – lifted 4.5 hours later](https://www.nbcnews.com/news/us-news/faa-orders-nationwide-ground-stop-departing-flights-reasons-safety-rcna609247) | 1,654 | 1,654 (0) |
| [Tim Peters has died](https://discuss.python.org/t/in-memoriam-tim-peters-1952-2026/110028) | 1,444 | 1,445 (+1) |
| [GPT‑6.2 Astra and Sol](https://openai.com/index/introducing-gpt-6-2-astra-sol/) | 781 | 1,332 (+551) |
| [Foldable Flight: The Best Paper Airplanes](https://www.foldableflight.com) | 1,299 | 1,300 (+1) |
| [All AI-generated code should be Open Source](https://jakub.jankiewicz.org/blog/ai-code-open-source/) | 1,278 | 1,281 (+3) |
| [New Evidence Shows School Phone Bans Are Gradually Improving Test Scores](https://www.nytimes.com/2026/11/17/upshot/school-phone-bans-study-scores.html) | 1,047 | 1,278 (+231) |
| [Smart home devices should work without the internet](https://docodethatmatters.com/home-automation-overnight-success/) | 1,205 | 1,205 (0) |
| [Service degradation on Microsoft 365](https://status.cloud.microsoft/) | 1,174 | 1,176 (+2) |
| [Nvidia allegedly engineered scarcity by funding AI startups to buy its GPUs](https://www.techpowerup.com/354814/nvidia-allegedly-engineered-scarcity-by-funding-ai-startups-to-buy-its-gpus) | 1,113 | 1,113 (0) |
| [Lovable apps expose passport details and more than 200K private messages](https://www.crissyfield.de/research/lovable-en/) | 1,004 | 1,006 (+2) |
| [AWS emulator](https://github.com/aws/aws-emulator) | 993 | 994 (+1) |
| [Many of Amazon’s Black Friday and Cyber Monday “deals” offered no savings](http://groundworkcollaborative.org/news/amazons-decoy-deals-groundwork-investigation-reveals-nearly-1-in-3-black-friday-and-cyber-monday-deals-advertised-by-amazon-offered-no-savings-to-shoppers-nearly-1-in-10-w/) | 948 | 966 (+18) |
| [.name Grandfathered](https://neil.fraser.name/news/2026/11/10/) | 937 | 937 (0) |
| [Claude Fable 5.2 and Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2) | 926 | 926 (0) |
| [How to make almost anything](https://pub.cba.mit.edu/863.26/site/) | 903 | 916 (+13) |
| [Rust 1.100](https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/) | 904 | 904 (0) |
| [Qwen4-Max](https://qwen.ai/blog?id=qwen4-max) | 872 | 879 (+7) |
| [Technical issue at JPMorgan Chase triggers online banking delays for US banks](https://apnews.com/article/bank-outage-chase-wells-fargo-truist-50fee2693c22f597fa6ca51a97ef2cda) | 818 | 832 (+14) |
| [Reverse engineering my Coway air purifier to ditch the cloud](https://scottjg.com/posts/2026-11-11-reverse-engineering-my-coway-air-purifier-to-ditch-the-cloud/) | 801 | 804 (+3) |
| [Show HN: My $300 embroidery machine needed a subscription, so I built my own app](https://github.com/simpsoka/zigzag) | 742 | 742 (0) |
| [USPS now offers official ZIP Code boundary polygons](https://postalpro.usps.com/zcb) | 739 | 739 (0) |
| [Amazon saves millions by replacing Sonnet 4.6 with Strands Decider](https://strandsagents.com/blog/amazon-saves-millions-replacing-sonnet-with-strands-decider/) | 733 | 736 (+3) |
| [Windows 11 is collecting data on which coding agents and developer tools you use](https://xusheng.dev/posts/windows-coding-agent-telemetry/) | 699 | 726 (+27) |
| [Socratic Tutor](https://github.com/janestreet/agent_skills/blob/master/socratic-tutor/SKILL.md) | 721 | 722 (+1) |
| [BugMeNot has closed](https://www.bugmenot.com/) | 705 | 721 (+16) |
| [Apple Services Down](https://developer.apple.com/system-status/) | 472 | 713 (+241) |
| [Optimizely compromised, served malware on Zoom, GitLab](https://blog.report-uri.com/worlds-largest-brands-infected-with-malware-via-optimizely/) | 650 | 695 (+45) |
| [AlphaProof Code](https://deepmind.google/blog/introducing-alphaproof-code/) | 679 | 679 (0) |
| [Highly classified US national security communications network goes down](https://www.cnn.com/2026/11/17/politics/highly-classified-national-security-communications-network-goes-down) | 278 | 659 (+381) |
| [Microsoft 365 outage leads to chlorine gas poisoning of 15 hotel guests](https://www1.wdr.de/nrw/rheinland/rhein-erft-kreis/technischer-defekt-chlor-phantasialand-100.html) | 642 | 644 (+2) |
| [Why get an expensive Pi when I have an old phone?](https://so.long.thanks.fish/why-pi-when-i-have-an-old-phone/) | 633 | 634 (+1) |
| [Universal XSS in uBlock Origin from website-driven element picker](https://iter.ca/post/ubo-uxss/) | 610 | 616 (+6) |
| [A false smoke alarm almost drowned Jane Street's only NYC datacenter](https://michael.bacarella.com/2026/11/10/false-smoke-alarm-jane-street-datacenter/) | 588 | 588 (0) |
| [KDE: The documentary [video]](https://tube.kockatoo.org/w/fFinNHfanLT7aBEb2B8y4c) | 578 | 580 (+2) |
| [Apple has new Mac app coming to make running local AI models easy](https://9to5mac.com/2026/11/10/apple-has-new-mac-app-coming-to-make-running-local-ai-models-easy/) | 578 | 578 (0) |
| [Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/) | 573 | 573 (0) |
| [Gemini Decisions API](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/) | 569 | 570 (+1) |
| [Scion is back and is going to sell a kei truck in America](https://www.theautopian.com/scion-is-back-and-its-going-to-sell-a-freaking-kei-truck-in-america/) | 563 | 563 (0) |
| [Lutnick Pushed to Weaken Chip Rules That Overlap with His Family Business](https://www.nytimes.com/2026/11/15/us/politics/lutnick-pushed-to-weaken-chip-rules-that-overlap-with-his-family-business.html) | 542 | 546 (+4) |
| [Frame – 31.5" color ePaper display](https://trmnl.com/blog/introducing-frame) | 520 | 541 (+21) |
| [Court denies motion to dismiss DRAM price fixing case](https://litnews.ai/articles/garciaguirre-samsung-sk-hynix-micron-dram-conspiracy-suit-survives-dismissal) | 535 | 538 (+3) |
| [Monkey Island: all 13 versions side by side](https://monkeyisland.pages.dev/) | 508 | 509 (+1) |
| [The MacBook Pro's OLED PWM problem](https://macanorak.com/the-macbook-pros-oled-pwm-problem-when-a-better-display-becomes-worse-to-use/) | 505 | 507 (+2) |
| [Gemini 4 Hydrogen and Orchestrator](https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity/) | 507 | 507 (0) |
| [Doomsday: Friday, 13 November, A.D. 2026 (1960)](https://www.science.org/doi/10.1126/science.132.3436.1291) | 504 | 505 (+1) |
| [Show HN: Every satellite that passed over any place this week, and its photos](https://www.watched.earth) | 497 | 498 (+1) |
| [Jonathan Blow – If AI solved coding, why is my software still the same? [video]](https://www.youtube.com/watch?v=IRK8h67ol7Q) | 494 | 494 (0) |
| [Elevated errors on claude.ai, Claude Code, and platform.claude.com](https://status.claude.com/incidents/nn11wk485zfn) | 494 | 494 (0) |
| [What's Next for Nvidia?](https://steveblank.com/2026/11/15/whats-next-for-nvidia/) | 480 | 485 (+5) |
| [I'm making LLMs work on small and old devices](https://github.com/hyperionaidev/smolmaxxing/) | 483 | 485 (+2) |
| [Handwriting, as a Font](https://ductus.sorenblank.com) | 472 | 475 (+3) |
| [Protomaps: Self-hosting map tiles has gotten cheap and easy](https://bruceroettgers.eu/blog/protomaps/) | 462 | 467 (+5) |
| [A family tree of software job titles](https://zwischenzugs.com/2026/11/03/a-family-tree-of-software-job-titles/) | 459 | 460 (+1) |
| [Former Nvidia CEO Huang had a relationship with a second employee, sources say](https://www.reuters.com/technology/former-nvidia-ceo-huang-had-relationship-with-second-employee-sources-say-2026-11-12/) | 460 | 460 (0) |
| [Claude Code and Codex reverse engineered my 1994 Jeep's ECU over a $3 Arduino [video]](https://www.youtube.com/watch?v=WPj3aQ-xxpI) | 455 | 455 (0) |
| [Chinese frontier AI models carry the fingerprint of export-controlled GPUs](https://unemploymentlabs.com/checkpoint-forensics) | 452 | 453 (+1) |
| [AI unlocks Gödel's notebooks, said to contain hundreds of proved theorems](https://www.theguardian.com/science/2026/nov/13/kurt-godel-notebooks-ai-helps-unlock-hidden-discoveries-man-who-transformed-maths) | 444 | 445 (+1) |
| [Microsoft blames monster email outage on software defect introduced in July fix](https://www.theregister.com/saas/2026/11/16/microsoft-blames-monster-email-outage-on-software-defect-introduced-in-july-fix/5310026) | 435 | 444 (+9) |
| [Jiff 1.0: A datetime library for Rust](https://burntsushi.net/jiff/) | 435 | 441 (+6) |
| [Terminal borders that don't cost a cell](https://www.joshka.net/cell-borders/) | 426 | 426 (0) |
| [Ggml v1.0.0](https://github.com/ggml-org/ggml/releases/tag/v1.0.0) | 420 | 420 (0) |
| [What is the best harness for each model?](https://runta.com/blog/introducing-frontierharness-eval-v1-1/) | 283 | 415 (+132) |
| [What is w2rt6byl5nf1opmc-a.com?](https://jack.cab/blog/siterate) | 398 | 411 (+13) |
| [It Takes 16 Clicks for a Student to Open a PowerPoint on an iPad](https://www.reddit.com/r/Teachers/comments/1xuup7a/technology_sucks_it_literally_takes_16_clicks_for/) | 409 | 409 (0) |
| [Italy fines Meta $887M over Android users' data access](https://www.reuters.com/world/italy-fines-meta-887-million-over-android-users-data-access-2026-11-14/) | 408 | 408 (0) |
| [Dwarf planet candidate appears which takes roughly 280 years to orbit our sun](https://www.smithsonianmag.com/smart-news/astronomers-found-a-mysterious-object-orbiting-far-beyond-pluto-it-could-be-a-new-dwarf-planet-hidden-in-our-solar-system-180989857/) | 397 | 397 (0) |
| [Software is breaking down at a systemic level](https://www.breck-mckye.com/blog/2026/11/software-is-breaking-down-at-a-systemic-level/) | 384 | 392 (+8) |
| [$11.4M in Nvidia hardware vanishes during shipment from CA to TX](https://www.freightwaves.com/news/11-4-million-in-nvidia-hardware-vanishes-during-shipment-from-california-to-texas) | 386 | 386 (0) |
| [Old Bitly links are being hijacked](https://ransomnews.com/burger-king-tweet-bitly-link-hijack-2026/) | 378 | 380 (+2) |
| [Writing correct software is hard and math alone won’t help us (2016)](https://pron.github.io/posts/correctness-and-complexity) | 375 | 375 (0) |
| [We're Asking an Appeals Court to Require a Warrant for ALPR Searches](https://www.eff.org/deeplinks/2026/11/were-asking-appeals-court-require-warrant-alpr-searches) | 361 | 361 (0) |
| [We don't need more apps, we need better open source](https://jordankrueger.com/blog/better-open-source-not-more-apps/) | 330 | 353 (+23) |
| [Chemistry is Actually Geometry](https://chillphysicsenjoyer.substack.com/p/chemistry-is-actually-geometry) | 335 | 347 (+12) |
| [OpenCode Browse](https://opencode.ai/product/browse) | 322 | 331 (+9) |
| [Grazing sheep in fields with solar arrays](https://news.cornell.edu/stories/2026/10/sheep-grazing-solar-fields-offers-farmers-economic-ecological-gains) | 322 | 329 (+7) |
| [Interpreting claims that a theorem is correct because it was checked in Lean](https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/) | 316 | 325 (+9) |
| [Project Zero will disclose vulnerabilities 90 days after reporting](https://projectzero.google/2026/11/disclosure-policy.html) | 323 | 323 (0) |
| [The Secret ThinkPad Powerbutton Code to Bring Dead Laptops Back to Life (2007)](https://masnick.com/posts/the-secret-thinkpad-powerbutton-code-to-bring-dead-laptops-back-to-life/) | 316 | 322 (+6) |
| [How did Woz write the Apple 1 BASIC before building the computer? (2021)](https://retrocomputing.stackexchange.com/questions/17957) | 320 | 321 (+1) |
| [Crows make decisions faster than we can](https://www.nytimes.com/2026/11/15/science/birdbrain-crows-birds-research-decision.html) | 315 | 316 (+1) |
| [Show HN: Yogurt – Free, private, open-source alternative to Granola](https://github.com/FrigadeHQ/yogurt) | 306 | 306 (0) |
| [A short explainer on how El Niño works [video]](https://www.youtube.com/watch?v=7_JF3etiAv8) | 301 | 301 (0) |
| [Claude Whiteboards, Claude Sheets, and Claude Data](https://claude.com/resources/articles/sheets-whiteboards-data) | 299 | 299 (0) |
| [After 600 experiments, here's what I discovered about JEPA world models](https://haddyalchaer.com/jepa) | 296 | 296 (0) |
| [LinkedIn, Monster take down over 1000 fake job postings after CBC investigation](https://www.cbc.ca/news/canada/linkedin-monster-take-down-over-1-000-fake-job-postings-after-cbc-investigation-9.7415379) | 293 | 293 (0) |
| [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) | 220 | 290 (+70) |
| [Rust changed me as a developer](https://blog.startifact.com/posts/how-rust-changed-me/) | 282 | 290 (+8) |
| [Nvidia was in trouble before the Jensen Huang mess](https://www.wired.com/story/nvidia-was-already-in-trouble-before-the-jensen-huang-mess/) | 287 | 289 (+2) |
| [A great old-timey game-programming hack (2013)](https://blog.moertel.com/posts/2013-12-14-great-old-timey-game-programming-hack.html) | 289 | 289 (0) |
| [Why 3dfx 1 cards had such a washed out color output?](https://twitter.com/id_aa_carmack/status/2122478083319992513) | 273 | 285 (+12) |
| [What constant surveillance is doing to children and parents](https://www.theatlantic.com/magazine/2026/12/location-tracking-apps-parental-surveillance/689031/) | 282 | 282 (0) |
| [PyPI's redesigned project pages with clearer security signals are now live](https://blog.pypi.org/posts/2026-11-06-ui-updates-complete/) | 279 | 280 (+1) |
| [FM-1 Workbench](https://open.m-vave.com/fm1-workbench) | 279 | 279 (0) |
| [Show HN: DeepSeek V3 in ~200 lines of pure Jax](https://github.com/Vaibhaav-Tiwari/deepseek-v3-jax) | 276 | 276 (0) |
| [AMD's Zen 6 Family: Feeding the Beast](https://chipsandcheese.com/p/amds-zen-6-family-feeding-the-beast) | 276 | 276 (0) |
| [Our software engineering interviews are changing a little](https://blog.janestreet.com/software-engineering-interviews-are-changing-a-little/) | 268 | 268 (0) |
| [Brave Search API now accepts agentic payments via the x402 protocol](https://brave.com/blog/search-api-agentic-payments/) | 262 | 262 (0) |
| [Show HN: Valencia, Spain in Sim City/Isometric View](https://tinyvalencia.com/) | 262 | 262 (0) |
| [Unsloth Qwen3.8-27B Quantizations – Dynamic v3.1 Update](https://unsloth.ai/docs/models/qwen3.8) | 261 | 261 (0) |
| [Comcast's "fiber-powered Wi-Fi" is cable, AT&T says in false advertising case](https://arstechnica.com/tech-policy/2026/11/comcast-falsely-advertises-cable-internet-as-fiber-powered-att-lawsuit-says/) | 250 | 259 (+9) |
| [Found: A protein that drives ageing without unleashing inflammation](https://www.nature.com/articles/d41586-026-03638-3) | 259 | 259 (0) |
| [United Airlines experiencing a widespread system outage, airline says](https://www.cnn.com/2026/11/16/us/united-airlines-outage) | 253 | 256 (+3) |
| [Why did some Apollo missions carry a grenade launcher? (2019)](https://space.stackexchange.com/questions/37775) | 253 | 254 (+1) |
| [Tor Project Issues Rapid-Response DoS-Defense Fix Amid Sustained DDoS Attack](https://forum.torproject.org/t/security-release-0-4-9-17/22454) | 250 | 253 (+3) |
| [If an App Asks for Full Disk Access or System and App Protection Override](https://support.apple.com/en-us/149699) | 234 | 248 (+14) |
| [Things That Turbo Pascal Is Smaller Than (2011)](https://prog21.dadgum.com/116.html) | 247 | 247 (0) |
| [Understanding Positional Embeddings in Modern LLMs](https://magazine.sebastianraschka.com/p/understanding-positional-embeddings) | 246 | 246 (0) |
| [Faster Retrieval for Better, More Efficient RAG](https://machinelearning.apple.com/research/faster-retrieval) | 242 | 242 (0) |
| [Atuin Threads: All your agent sessions on every machine](https://blog.atuin.sh/threads-agent-sessions/) | 242 | 242 (0) |
| [Emacs Is My Browser](https://joshblais.com/blog/emacs-as-my-browser/) | 236 | 239 (+3) |
| [WebGL Flight Simulator with seed generated terrain](https://baron.by.dai.studio/) | 231 | 232 (+1) |
| [A technical vision for the Haskell ecosystem](https://discourse.haskell.org/t/a-technical-vision-for-the-haskell-ecosystem/15078) | 232 | 232 (0) |
| [Generative AI uses more energy on non-English text](https://news.umich.edu/generative-ai-uses-more-energy-on-non-english-text/) | 231 | 231 (0) |
| [We need more goat sacrifices](https://www.experimental-history.com/p/we-need-more-goat-sacrifices) | 228 | 229 (+1) |
| [Squircles](https://linebender.org/wiki/curves/squircle/) | 221 | 228 (+7) |
| [Researchers track whole body movement with just a smartwatch](https://news.cornell.edu/stories/2026/11/researchers-track-whole-body-movement-just-smartwatch) | 223 | 227 (+4) |
| [My favourite modern NES games](https://jordi.inversethought.com/blog/25-of-my-favourite-modern-nes-games/) | 220 | 221 (+1) |
| [Show HN: Live map of U.S. flights during tonight's FAA nationwide ground stop](https://grounds.top/) | 220 | 220 (0) |
| [Preserving 30 years of Salon journalism](https://blog.archive.org/2026/11/12/preserving-30-years-of-salon-journalism/) | 218 | 219 (+1) |
| [The Web Is More Than Enough](https://ftrain.com/aboard-the-web-is-more-than-enough) | 216 | 216 (0) |
| [Advancing science and engineering with Antigravity's /teamwork](https://research.google/blog/advancing-science-engineering-with-antigravitys-teamwork-feature/) | 214 | 214 (0) |
| [Queens Public Library under ransomware attack](https://connect.queenslibrary.org/) | 213 | 213 (0) |

## 主线脉络

今天的三篇核心报道其实讲的是同一个故事，而这个故事足以定调未来一年的议程。

OpenJDK 的 AVX-512 Base64 解码器中的一个内存破坏漏洞，一小时内被发现。nginx 中的两个未授权 RCE 漏洞，其中一个已潜伏十一年。它们全部由 AI 测试框架挖出，全部在数小时内完成武器化，且全部在 PHP2Shell 曝光后的一周内接连披露。Wiz 说得毫不掩饰——复杂性已不再能作为阻碍漏洞发现或利用的屏障——而这并非危言耸听。过去十年里把 nginx 1.9.5 整数下溢挡在理论层面之外的那道门槛，在于发现它需要跨越多个代码路径追踪内存操作之间的交互，而恰恰正是这类任务在本月变得极为廉价。Phrack 73 从内部记录了同一场转变：一期包含 Docker 逃逸和 Chromium 沙箱逃逸的黑客杂志，旁边紧挨着三篇探讨 LLM 的文章，而其中一篇正出自发现 Java4Shell 的那位研究员之手。

厂商 PPT 上没有写出来的推论才是关键。如果发现一个漏洞的成本骤降两个数量级，那么你手头每一套未打补丁的系统都会按同一张时间表变成现实的敞口风险，而建立在“漏洞发现速率很慢”这一假设上的年度或慢节奏协调披露规范也将随之失效。nginx 的时间线就是明证：修复补丁在公开仓库里挂了一周，提交信息里还写着报告方名字，官方却没有发出任何公开安全通告，协调披露按原定日程才姗姗来迟。这在旧规则下是完全合规的流程——只不过这套流程如今已经太慢了。

第二条主线在于，今天真正造成破坏的并非任何人写错了代码，而是出在信任层。Optimizely 从自家的 CDN、顶着自家的证书向 178 家机构分发了恶意软件，只因攻击者写进了某位客户的实验配置。PyPI 上微软的 `agent-framework` 通过微软自家的官方发布账号两次推送了信息窃取程序，而微软的应对方式是把相关仓库设为私有。Quad9 正在退出法国，因为法院把一条 DNS 记录判成了刑事责任问题，而依赖它的医院和公用事业机构直到域名再也解析不出来时才会发现断网。Codeberg 整站消失，只因域名注册商暂停了域名却不说明理由。

以上所有案例，都是一个受信任的中介节点在完全按设计规则运行的情况下，反过来对信任它的人造成了伤害。这与“你的代码有 bug”是截然不同的威胁模型，缓解措施也完全不同：你没法靠给自家代码打补丁去修好供应商的管理后台，你唯一能做的只有移除这个依赖——而大多数机构根本移不掉，因为当初引入它本来就是为了省去自建依赖的麻烦。

第三条主线则更为静默，代价也更昂贵。Google 的随机实验表明 AI Overviews 使出版商点击量减少了 40%，而以流量曲线开篇的 All About Berlin 作者表示自己损失了 75%。哈佛大学的工作论文则指出，采用编程代理的企业多写了 30% 的代码，最终交付产出却毫无变化，同时代码审查耗时拉长了 49%。这两组数字在不同尺度上揭示了同一个规律：生产层变得空前廉价，而消费与验收层却没有变快，于是排队拥堵全部堆到了人类把关节点上；把关节点的价值水涨船高，而被检查的生产品本身却在贬值。一年前就看懂这一点的人如今游刃有余；而那些买下了吞吐量、也只考核吞吐量的组织，现在正让多出 30% 的代码从同样数量的审查者眼前源源不断流过——而审查者们正在评论区里坦白，他们并不喜欢这样的工作。
