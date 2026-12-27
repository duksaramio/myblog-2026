---
title: "Hacker News 首页精选 — 2026年12月18日"
pubDate: 2026-12-18
description: "Anna's Archive 的支持者展开组织行动，Epstein 碎纸文件实现 90% 重建，欧洲落地免费后量子 CA，德国强制留存三个月 IP 日志，以及 Anthropic 发布了一门不会继续维护的已验证语言。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

太平洋标准时间 13:00，在排名前 500 的条目 ID 中，共有 116 条达到 200 点以上，低于昨天的 162 条——榜单总量上限为 500 条，一天内的新增投稿会把尾部条目挤出榜单，因此这反映的是时间窗口的收缩，而非得分下滑。其中 33 篇为本次归档的新上榜报道；其余 83 篇为续留条目，当中 21 篇的得分变动达到或超过 20 点。全天的舆论重心集中在 Anna's Archive 事件的后续发酵：一场无人认领的下架行动，演变成关于谁有权复制书籍、以及谁该为此买单的争论。

## Anna's Archive 万岁 — 1,032 点

**1,032 点** · 279 条评论 · [murugappan.com](https://murugappan.com/long-live-annas-archive/) · [HN 讨论](https://news.ycombinator.com/item?id=50951237)

这是对昨天服务器下架事件的回应文章，它并非技术论证——而是一位怒火中烧的作者在阐述，为什么此次关停事件的叙事定调才是最令人不安的地方。真正支撑全文的对比在于：Anna's Archive 因一桩无人认领的反盗版案件失去了服务器，而 Anthropic 的 Project Panama 购入数百万本珍本图书、扫描完毕后将书脊切毁，使实体书无法再进入任何档案馆——作者将此事与其所称的 Anthropic 两万亿美元 IPO 联系起来。严格来说，作者的这一指控难以直接核验，但整个讨论串反复回到同一个核心论点：在意你免费读他们小说的人，和把小说抓去做训练数据的人，根本不是同一批人。

讨论串中偏实务的那一半更有参考价值。WeLib 目前仍在运行，有评论者称其收录了全部馆藏；Shadow Library Uptime Monitor（[open-slum.org](https://open-slum.org/)）持续追踪哪些站点仍处于存活状态；而种子群分诊页面（下文提到的 [544 点](https://project-elyx.github.io/ATor/)报道）才是实际的恢复机制。有评论者指出了一个显而易见的缺口——种子文件确实存在，但目前很难知道哪个种子对应哪本书，而那个分诊页面正是为解决此问题而建——此外现有的状态标注甚至比没有还糟：“dead”意味着没有做种者，而一个完成度 99% 的种子和一个 0% 的种子被标注得一模一样。

旁边还挂着一篇针锋相对的驳斥文章（[Anna's Archive 关停背后的讽刺](https://carette.xyz/posts/money_vs_justice/)，281 点）：这根本不是讽刺，而是虚伪。Aaron Swartz 于 2011 年因通过 MIT 网络下载 480 万篇 JSTOR 论文而被起诉，面临 35 年刑期，最终在 2013 年开庭前离世；Meta 通过 BT 下载 LibGen，仅从 Anna's Archive 就抓取了 81TB 数据，其自家工程师称之为“一个相当可疑的网站”；Anthropic 支付 15 亿美元达成和解，随后估值达到 1.5 万亿美元。文章承认，针对影子图书馆的道义指控固然有讨论余地，但紧接着指出，这套规则从未被施加到任何手握资产负债表的机构身上。这并不是法律论证，而是对执法现实的陈述，而整个讨论串对此也无从反驳。

## 拼合 Epstein 碎纸文件 — 912 点

**912 点** · 349 条评论 · [thijs.net](https://thijs.net/posts/epstein-files-unshredded) · [HN 讨论](https://news.ycombinator.com/item?id=50930817)

2019 年 8 月 12 日，FBI 在 Little St. James 岛上发现了一袋碎纸。2021 年 2 月，实验室接到纽约办公室的请求，尝试将其重新拼合，并对 109 页纸屑照片使用了名为 Matchmaker 的程序。其报告称在 286 个分组中拼出了 2,735 个碎片；司法部（DOJ）公开了这些照片后，Thijs 将 PDF 交给 GPT-6.3 Astra，要求它分离每一片纸屑并匹配正反面。Astra 提取出 17,637 个切分图像，最终拼合了预估 9,772 片碎片中的 8,768 片——还原率达 89.7%，而 FBI 自己估算的 Matchmaker 还原率仅为 22.11%。

让这一结果显得可信的关键在于方法细节：模型将任务拆解给多个子智能体，并与已公布的 FBI 拼合结果交叉核对。在一份人员名单中，有两条纸屑上都写着“Carpenter”，原本被摆在了相距 22 行的位置；但背面图像显示线条无法对齐，将两条纸屑对调后，正反两面的对齐误差从 436 像素降至约 3 像素。这种规模的纠错，人工无法承受，单次通过的 LLM 也不会自行察觉——它是靠多智能体对照已知部分答案进行交叉校验，而非盲目推理。

该项目网站托管在 [JMail](https://jmail.world/jshred) 上。绝大多数纸屑在 DOJ 公开时未作涂黑处理；他们遵循了 FBI 的受害者隐私保护涂黑规范，抹去了电子邮箱和电话号码。讨论串中最具价值的质疑并不针对拼合方法，而是指向未来文档脱敏的隐患：一位评论者指出，模糊处理文字历来是糟糕的脱敏手段，如今更是能被轻易还原，因此必须使用不透明的色块遮盖。还有几名评论者指出，至少有一处图注对画面内容的描述显得不够严谨；项目方自己也注明，那两条“Carpenter”纸屑在靠下位置的摆放仍属暂定。应将其视为研究成品，而非最终定论。

## 你所在城市的 Hacker News 社区 — 792 点

**792 点** · 264 条评论 · [meet.hn](https://meet.hn) · [HN 讨论](https://news.ycombinator.com/item?id=50947153)

这是一张面向主动选择加入的 HN 用户的地图，通过在个人 HN 资料的“about”字段粘贴令牌来完成身份验证。它曾在 2024 年 9 月作为 Show HN 发布（当时有 372 条评论），今天在作者重构代码期间重新浮出水面——他在置顶评论中为存在 Bug 致歉并征集反馈。其核心机制胜在坦诚：无需注册账号，不做爬虫抓取，仅通过个人资料介导来证明你拥有某个 HN 用户名，随后你就会连同自己填写的兴趣标签出现在地图上。

讨论串的阵营分化，与所有“线下见网友”项目如出一辙。有评论者表示自己在一小时车程内找回了好几位失联的高中和大学熟人；另一位则认为，仅凭 HN 这种弱关联凑在一起喝顿酒根本没有后续——网站需要定期聚会和具体可做的事，比如争论上次聚会以来的热门帖子。这是一个切中要害的批评：名录不等于社群。有人自发建了一个纽约市页面；作者自己发起了第二条投稿（[Ask HN：HN 是否应该拥有自己的 /meet 页面？](https://news.ycombinator.com/item?id=50950472)，277 点），询问这是否应该归入 HN 本身，并得到了 dang 在帖子里的回复：他多年来一直想做这件事，“等新 API 上线后再来问我”。也就是说，官方版本的推进受阻于 API 重构，而非缺乏意愿。

隐私层面的反对意见也很有分量：在这个网站上，你的评论历史就是你的身份，而一个城市标签加上那份评论历史，简直是一套去匿名化工具包。讨论串提出的折中方案——仅对选择加入的本地用户可见的本地论坛——并不能真正解决这个问题，但至少点明了其中的权衡取舍。

## 现在一切都变烂了 — 784 点

**784 点** · 457 条评论 · [enshittification.peng.ly](https://enshittification.peng.ly/) · [HN 讨论](https://news.ycombinator.com/item?id=50950460)

一个记录“恶化（enshittification）”事件的耻辱榜追踪器，自 2005 年以来共收录了 158 项服务中的 479 起体验退化案例，并配有实时计数器：距离上一次涨价过去 14 天，距离上一次新增广告过去 51 天，距离某项功能被砍过去 78 天，以及五年来最长的 32 天无恶化连胜纪录——“直到 WhatsApp 毁了它”。分类包括移除功能、付费墙、涨价，以及在无人要求的情况下强行塞入 AI；每个条目都附有指向原始文档的链接。目前居于榜首的案例包括 Goodreads 砍掉 RSS 订阅、Reddit 关闭 RSS 并标注其公开 API 的关停时间，以及索尼从 PlayStation 媒体库中撤回用户已购买的电影。

评论区的争论集中在统计口径上。有人认为随通胀水平上调价格不应算作恶化——YouTube TV 从 $82.99 涨到 $89.99 属于正常调整，而不是收回权益。另一位评论者指出，同样这笔 $89.99 的条目也会出现在“我该停止购买哪些公司服务”的清单上，而且对于某些服务（比如涉及学龄儿童或工作刚需），你根本没有停用的余地。第三位则给出了唯一站得住脚的总体反驳：每当有一项功能被砍掉，往往也有过去不存在的新东西被推出来——这确实是事实，但这并不能为任何具体条目开脱，而这正是该耻辱榜存在的意义。严重程度标签——Brutal、Shitty、Annoying——带有编辑主观色彩，而旁边没有附上历史价格轨迹的涨价记录，也只是一条需要读者自行核实的断言。

## NoModem —— 在 $5 的 ESP32-S3 上跑 LTE：无基带芯片、无 SIM 卡 — 622 点

**622 点** · 164 条评论 · [github.com](https://github.com/jonathanmuller/NoModem) · [HN 讨论](https://news.ycombinator.com/item?id=50947421)

项目将 S3 的 Wi-Fi 射频模块用作 SDR（基于 esp-sdr 构建），以读取原始 I/Q 采样并发送自定义信号；LTE 信号处理与协议栈部分借助 srsRAN 移植至芯片运行；SIM 卡则是通过 onomondo-uicc 运行的 SoftSIM 配置文件。最终结果是一个标准的 ESP-IDF 网络接口，开发板可注册到真实网络并获得 UDP 和 TCP 套接字。10 MHz 带宽下运行正常，20 MHz 处于实验阶段。项目还提供仅限接收模式的基站扫描仪一键浏览器刷写工具；支持 10 MHz 信道探测，自测中共解码了 30 个小区。

不过前提限制很大，README 也写得很明白：建立连接需要在授权频段上发射信号，因此仅限实验室环境使用。有评论者指出了频率上限问题——S3 的射频芯片无法覆盖 850/900 MHz 频段，且 CPU 性能也只是勉强够用；反方观点则认为，低端手机多年来一直靠固件完成信号处理，真正令人意外的是这套方案能如此顺利地移植到一颗 $5 的器件上。评论还提出了更具可玩性的用途：一个只收不发的扫描仪可以做成廉价的被动式基站测绘器，有评论者想将它与 GPS 模块以及 Wi-Fi/蓝牙普查结合起来，构建一个粗略的位置数据库。

评论区里的安全视角最值得关注：如果一块 $5 的开发板配上一张 $30 的 SoftSIM 就能悄无声息地连上基站，那么没有法拉第屏蔽袋的所谓“物理隔离（air-gapped）”就形同虚设。法律视角则恰好相反——有评论者表示 FCC 对此绝不会开心，而一套正规的 4G 测试实验室仅一个 RU 起步价就得 $2,000 左右。这两点都成立：这是一个把攻击面构建成本压到极低的研究工具，任何生产网络都不应允许它接入。

## 1Password 自动填充泄露姓名、邮箱及部分银行卡号 — 564 点

**564 点** · 275 条评论 · [terra.security](https://www.terra.security/blog/1leak-1password-autofill-leak) · [HN 讨论](https://news.ycombinator.com/item?id=50939439)

该扩展在封闭的 shadow root 中绘制自动填充下拉菜单，使网页无法直接读取内容——但网页依然可以测量菜单的高度。Terra 的测试页面先猜测一个字符，将其填入自身的隐藏输入框，然后检查菜单是否仍然存在：菜单还在，就说明密码库里有条目以该猜测开头，于是再追加一个字符继续试探。每次猜测耗时一帧。在 Terra 的密码库测试中，15 秒内即获取了三张已保存银行卡的前四位与后四位数字，不到 30 秒就拿到了完整邮箱地址；姓名也以同样方式被套出。隐藏菜单的手法借鉴了 Marek Tóth 在 DEF CON 33 上发布的基于 DOM 的扩展点击劫持研究。

银行卡号泄露已在 8.12.48.25 版本修复，姓名泄露已在 8.12.50.20 版本修复；邮箱地址在默认设置下仍会泄露，因此用户端的缓解办法是关闭“Show emails and usernames in autofill suggestions”。1Password 的安全公告称，任何页面在不与自动填充元素交互的情况下都无法访问用户数据——而 Terra 的页面全程零交互就做到了，这恰恰是厂商只测试自己预设的威胁模型、却忽略现实威胁模型的典型案例。

讨论串的反应大多集中在“这就是我用 KeePassXC 的原因”和“这就是我不用浏览器扩展的原因”，前一种说法虽不全面但合乎逻辑。一位曾参与自动填充开发的评论者认为，这是浏览器安全模型的失败，而非 1Password 自身的 Bug：扩展的 UI 寄宿在页面的渲染管线中，而高度信息正是平台主动拱手让出的侧信道。该演示仅在 Chromium 中运行——文章并未验证 Firefox 的行为，评论区也指出了这一点。

## Google Search 现已限制超过 30 条结果后强制登录 — 554 点

**554 点** · 311 条评论 · [seroundtable.com](https://www.seroundtable.com/google-search-login-30-results-42783.html) · [HN 讨论](https://news.ycombinator.com/item?id=50928360)

自 12 月 16 日起，未登录的 Google Search 只展示前三页结果，到第四页便弹出“Sign in to verify you're a human and see more results”的拦截墙——只给 30 条结果，之后一无所有。把这事曝光出来的是 SEO 工具厂商，因为这直接砸了它们的饭碗：Accuranker 表示其未登录抓取只能看到前 30 名，后续结果全无，因此第 31–100 名的排名只能沿用上次完整爬取的旧数据并逐日老化；DataforSEO 则建议依赖第三页之后数据的集成客户重新评估其处理流程。

对普通个人用户而言，这几乎不算一件事——有评论者表示自己这辈子翻过第二页的次数屈指可数。真正关心的是排名追踪工具，更值得留意的是任何需要在网络上检索信息的智能体开发者。登录账号不应该成为查看搜索结果第九页的唯一途径，这作为“人类身份验证”措施根本站不住脚；它不过是一堵披着友好外衣的数据采集拦截墙。讨论串的另一项次要抱怨是，Google Search 本身正在肉眼可见地退化：页面 URL 被替换成重定向链接、泛泛的 Facebook 结果排在显而易见的 Wikipedia 页面前面，以及各种搜索运算符纷纷失效。

## Magnolia：一座在欧洲运营的免费后量子 CA — 518 点

**518 点** · 75 条评论 · [blog.magnolia-ca.eu](https://blog.magnolia-ca.eu/hello/) · [HN 讨论](https://news.ycombinator.com/item?id=50942178)

Geomys——由 Filippo Valsorda 主持的开源维护组织，负责维护 Go 加密包、age、mkcert 以及 x/crypto/ssh——正在筹建一个在欧洲运营的公共后量子证书颁发机构（CA），通过 ACME 协议永久免费签发 Merkle Tree Certificates（MTC），且无需单独注册。选择 MTC 的原因在于体积：附带 CT 信息的 ML-DSA-44 证书链约为 13.3kB，而同等安全性的 MTC 体积可小至 2,300 字节。所有主流浏览器均已释放信号，将 MTC 作为 Web PKI 的迁移路径，而只有浏览器表态却没有 CA 落地，就好比只有航线规划却没有飞机，因此他们决定亲自来当这个 CA。

文中坦诚之处在于拒绝给出具体上线日期：“我们不会对全面可用性承诺任何具体时间点，因为说出来也没人会信。”目前他们已经为 ACME 和 TLS 实现者提供了实验性服务，且相关证书已可通过 Chrome Canary 的根证书库测试功能进行试用。证书永久免费；文章未提及资金来源问题，有评论者直截了当地问道——这是否会分流 Let's Encrypt 的资源，又是否会在最不合时宜的节点分散整个生态的注意力？另一项未言明的依赖条件是：MTC 需要客户端、服务端、CA 和根证书库的同步支持，而历史上没有任何现有 CA 的普及速度曾达到该方案所需的要求。

评论区的讨论颇具技术含金量：有人询问 ACME 签发是否意味着需要轮询等待下一棵树头（tree head）发布，这恰好切中了批处理日志的运行形态；另一位则询问他们未来是否会支持 S/MIME，因为免费且支持 ACME 自动签发的 S/MIME 证书几乎不存在。不过该博文仅限 TLS 范畴，这个问题并未得到回应。

## Gmail 针对第三方账号的“Send as”发信功能得以保留 — 484 点

**484 点** · 190 条评论 · [support.google.com](https://support.google.com/mail/answer/17101213?hl=en) · [HN 讨论](https://news.ycombinator.com/item?id=50931799)

Google 在收到客户反馈后撤回了此前决定：个人版与 Workspace 账号针对非 Gmail 地址的“Send as”功能将继续保留，现有配置无需任何操作。仍将被下线的是网页端上的 Gmailify 以及通过 POP 从第三方账号抓取邮件的功能，两者均将于 2027 年 1 月终止。移动端客户端仍保留 IMAP/POP 账号支持（但不含 Gmailify 的垃圾邮件过滤和收件箱整理功能），将 Gmail 同步至其他邮件应用的机制维持不变。

从讨论串来看，损害其实已经造成：不少人表示早已迁走（转向 iCloud、Stalwart、smtp2go），语气平静且并无怨怼——毕竟这个功能曾是其中部分人保有 Gmail 账号的唯一理由。值得留意的技术细节在于，Send-as 与 SPF/DKIM 是两码事：如果你通过 Gmail 以自有域名发信，而 DNS 记录没有对齐，功能本身虽能工作，邮件却依然会被判定为伪造发件，而这正是整场风波的起因。

## Keycloak 身份验证绕过与账号接管漏洞 — 461 点

**461 点** · 145 条评论 · [nvd.nist.gov](https://nvd.nist.gov/vuln/detail/cve-2026-127227) · [HN 讨论](https://news.ycombinator.com/item?id=50942394)

漏洞编号 CVE-2026-127227，由 Red Hat 担任 CNA，CVSS 评分 9.6：当身份代理（identity-brokering）登录流程结束时，Keycloak 仅在认证会话中记录该流程已完成，却未记录究竟是由哪位用户完成的。攻击者只要拥有任意有效的代理账号，即可将会话的当前活动用户篡改为任意本地账号——包括域（realm）管理员——从而无需密码和 MFA 直接登录。该漏洞已在 26.4.19 和 26.6.10 版本修复（Red Hat 构建版本；受影响分支对应 RHSA-2026:115616 及相关公告）。Red Hat 的缓解措施字段明确写明没有任何变通方案符合其安全标准，因此唯一解法就是升级。

分诊评估时需注意触发前置条件：目标必须启用了身份代理功能，且存在一个可通过该途径登录的账号——如果外部攻击者拥有向受代理提供商自助注册的通道，局面会比没有注册通道严峻得多。考虑到有大量自托管部署将 Keycloak 暴露给代理 IdP，这意味着大批集群必须在周末打上补丁，9.6 的评分绝非高估。

## Gemini Helium — 453 点

**453 点** · 391 条评论 · [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) · [HN 讨论](https://news.ycombinator.com/item?id=50953587)

新定位的中端 Gemini 模型：在默认思考模式下智能水平持平 Hydrogen 的最高水准，同时输出 token 减少逾 40%；号称中等思考模式下预估成本降低 20–30%，在 xhigh 模式下编程轮次速度最高提升 2 倍。定价为每百万输入 token $1.50、输出 $7.50，支持 1M 上下文窗口，即日起在 API、AI Studio、Antigravity、Gemini 应用以及 AI Mode 下的 Google AI Pro/Ultra 中上线。厂商公布的数据包括：在 Zapier 更新后的 AutomationBench 上达到 52.0%，在 Artificial Analysis v5.1 指数（xhigh 模式）下得分 55（仅次于体量更大的前沿模型），内部实时编程测试中开发者的取消或回退率降低 40%。

潜台词与 Google 本季度的每次发布如出一辙：便宜、快速、“够用”的模型才是核心产品，榜单桂冠的价值远不如 token 单价实在。讨论串真正有价值的贡献，是对命名混乱的集中吐槽，这已成了实质性问题——最近三期汇总里就出现了六则 Gemini 发布报道（Titanium、Agent、Decision 2、Live 1、Duplex 1、Transcribe 1），采购方根本无法从名字判断高低排序，评论区甚至将这种发布节奏比作 2010 年代中期的 JavaScript 框架更迭潮。不过也有两点反方声音：一名基准测试运营者表示 Helium 是其基于 Minecraft 的长周期智能体测试中表现最好的 Google 模型；而另一位使用价格仅为十分之一的 DeepSeek Flash 4.1 的评论者则认为，中端模型的生态位或许本就不存在。

## 英国上议院将在 Burnham 的十年计划中被废除 — 448 点

**448 点** · 522 条评论 · [bbc.co.uk](https://www.bbc.co.uk/news/live/c6n4e8gd77yrt) · [HN 讨论](https://news.ycombinator.com/item?id=50934614)

首相的十年计划拟以“间接选举产生的国家与地区参议院”取代上议院。Burnham 向 BBC 表示他希望议院更具“代表性”；王室方面则公开要求保证上议院“现有优势”将得到“保障”，这一表态颇为罕见，以至于 BBC 王室记者专门撰文报道。反对派方面：保守党副党首称之为危险的转移视线之举，自由民主党批其半途而废，《Big Issue》的 Lord Bird 直言现行上议院腐败不堪，而 Baroness Grey-Thompson 则为其辩护，称它是制衡政府的重要力量。

耐人寻味的是时间点。一个由世袭与任命构成的议院早已令人尴尬了一个世纪，而该计划却选择在推进“本国史上最大规模权力再平衡”的同时掀起宪政之争——这类议程往往足以耗尽整个任期。HN 讨论串几乎没有触及实质内容；522 条评论里充斥着“干脆废了它”和“永远不可能实现”，不过单从立法变更的程序概率来看后者并不算误判，毕竟上议院对法案只有延宕权而无否决权，且经过两个会期后即可适用《议会法》强行通过。

## 德国批准 ISP 强制留存 IP 地址法案 — 426 点

**426 点** · 337 条评论 · [bundestag.de](https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328) · [HN 讨论](https://news.ycombinator.com/item?id=50950000)

联邦议院今日（12 月 18 日）在基民盟/基社盟（CDU/CSU）与社民党（SPD）支持、选项党（AfD）、绿党及左翼党反对下通过了该法案：ISP 必须将分配给客户的 IP 地址——连带对应的用户姓名——留存三个月，以备警方和检察机关调取。该草案（21/6581）已于 6 月完成一读，并经过委员会审议、听证会及最终三读表决。网页本身是德国议会官方记录，摘要措辞冷静，但争议毫不平静：2014 年《数据留存指令》被废止后，同款工具在欧盟层面已两次被判无效。

讨论串的价值在于对照判例法审视这部法律：有评论者援引欧盟法院（CJEU）的判例口径，指出即便针对严重犯罪，无差别大规模留存也缺乏正当性，并称该法案注定要被撤销；另一位则指出，同一揽子法案还将通信流量数据保全令扩展到了联邦警察，且适用于尚不满足法定调取前置条件的案件。这正是典型的“为期三个月的普遍性有罪推定留存”模式，而它屡屡在法庭败诉的原因在于，始终无人能证明其必要性。讨论串里流露出的宿命感本身就是一种佐证：2009 年同一项提案曾引发大规模抗议，而到了 2026 年媒体却几乎毫无报道，一位评论者对此不无苦涩地指出了这一变化。

## Anthropic 的 Rattle 语言 — 422 点

**422 点** · 304 条评论 · [github.com](https://github.com/anthropics/rattle) · [HN 讨论](https://news.ycombinator.com/item?id=50953345)

Anthropic 推出的一门类 Rust 依赖类型语言，其 README 明确列出了目标：实现从函数契约到底层 x86 可执行文件字节码的端到端形式化验证、快速编译（目标是调试构建比 Rust 快 10 倍），并通过一个经验证的自举 O3 后端生成高性能二进制文件（声称可与 LLVM O3 抗衡）。该项目包含用于契约证明的依赖类型论与证明辅助工具 AnTT，以及基于 Lean 和 AnTT 构建的形式化 x86/Linux 进程模型。编译器本身由 AnTT 自举构建；前端到 MIR 的编译过程则作为可信基础。同时声明也写得很直白：研究预览版、不予维护、不接受外部贡献、未经安全审计，不得用于生产部署或运行不可信代码。

讨论串中的技术质疑十分具体，值得留意：精化定理（refinement theorem）对公平性究竟作了哪些假设？而且仓库里的“不支持列表”只是一堆零散特例而非完整的前提清单，使人难以评估实际适用范围；此外，真实程序上的证明检查开销能否让“10 倍编译速度”目标成立？作者之一 Ben Driscoll 表示提前公开是为了交流想法并招募人才。有评论者点明了这件事无论如何都至关重要的显见理由：一旦改由智能体来编写证明，形式化验证就会从开发管线中最残缺的一环，跃升为唯一能够大规模机器生成的一环，到那时最终程序的形态远不如其背后的定理重要。

## 谎言、该死的谎言与 AI 基准测试 — 415 点

**415 点** · 162 条评论 · [hamel.dev](https://hamel.dev/blog/posts/benchmarks/) · [HN 讨论](https://news.ycombinator.com/item?id=50948647)

Hamel Husain 逐一剖析了左右模型选型的基准测试中具体且可复现的缺陷。Epoch AI 的审计页面将受审的 19 个公开基准中的 12 个评定为存在缺陷。Eugene Yan 对约 20 项评测的系统性研究发现了无法完成的任务、评分器错误，以及对核查工作反而予以扣分的现象；在 Terminal-Bench 4 上补全未明言的需求后，同一模型的得分从 63% 跃升至 89%；使用同一套智能体与裁判模型连续运行 LiveMCPBench 23 次，得分在 58% 至 77% 之间剧烈波动。DeepSWE 的概述声称其提示词“简短，且不含大段接口定义块”——而该网站上的第一条记录就是一条长达 4,561 个字符、包含 122 项代码规范的提示词。RTEB 采用 Borda 计数法对 299 个配置进行排名；只要移除其中一项仅有 32 个模型运行过的任务，Qwen3-Embedding-8B 就会从第 1 名跌至第 15 名。

令人沮丧的是，这些事没有一件是新鲜的。评分器 Bug、标准答案错误，以及考查“读提示词”而非软件工程能力的编码测试，多年来早已屡见不鲜，而排行榜截图依然不断出现在融资演示文稿里，只因图表上印着数字。文章给出的务实建议——基于自身失败案例构建专属评测集，并将公开基准视为某项能力的佐证而非排名依据——才是正确的收获。有评论者补充了更严谨的版本：只要排行榜公开单次运行数据，你就能直接计算出信噪比，而不同基准之间的信噪比差距正是最廉价的质量信号。

## 支持全双工视频的 GPT‑Live‑1.2 — 324 点

**324 点** · 148 条评论 · [openai.com](https://openai.com/index/introducing-gpt-live-1-2/) · [HN 讨论](https://news.ycombinator.com/item?id=50953208)

继 GPT-Live-1 的全双工音频之后，新一代模型现在能在对话的同时“看见”画面：在语音通话期间，ChatGPT 会持续处理来自摄像头或共享手机屏幕的语音与视频帧，自行决定何时开口，并将复杂推理任务转交给旗下的前沿模型。本次发布新增了 6 种 API 音色（土耳其语、普通话、西班牙语、韩语、埃及阿拉伯语、印度英语），总计达到 40 种，并宣称在嘈杂房间中的说话人分离效果更佳、口音也更稳定。评测数据方面：在 5 项视频基准中有 4 项领先或打平，在 5 项语音基准中有 4 项领先——全部为自测报告，未公布的项目则一律以短横线留空。

真正值得盯紧的不是基准测试表，而是延迟预算。全双工意味着模型始终在监听、判断并适时委派任务，而这个委派路径正是“全天候在线”助手唯一能把成本降下来的环节。如果由实时模型处理打断响应、由前沿模型负责深度思考，那么该产品本质上是一个分诊层，真正有趣的问题在于：在将任务转交出去之前，它悄悄丢弃了哪些信息？讨论串的整体情绪不以为然，但提出了一个切中要害的问题：视频流会被保留多少、保留多久——官方页面对此只字未提。

## Pangram 悬赏奖金已被领走 — 309 点

**309 点** · 244 条评论 · [pangram.com](https://www.pangram.com/blog/false-positive-bounty-update-2026) · [HN 讨论](https://news.ycombinator.com/item?id=50944080)

Pangram 曾悬赏 $2,500，征集首篇在 2021 年前发表、字数 750 词以上的人类撰写文本，只要其 AI 检测器判定为 AI 生成的概率达到 75% 或以上即可领奖。如今该赏金已被领走。获奖者最初采取的是一场货真价实的大规模扫荡：动用三个包含 ModernBERT 在内的小型分类器、43 个子智能体，从 2.14 亿词的网络小说和 3,460 万页 Common Crawl 网页中筛选出 9,793 篇文本，并在本地对 450 万词进行了打分——结果合格的误报样本数为零；最接近的也只有 52%。最终中标的文本源自一个截然不同的直觉：一段 2000 年代初情色催眠音频的 AI 转录稿被判定为 AI 生成，由此顺藤摸瓜找到一个 2020 年的 Google Drive 文件夹，内含 1,000 多份脚本，从中筛出三份候选样本，最终命中一篇。

这一发现真正揭示的是文体特征，而非检测器本身：来自特定亚文化的、疏离、重复、第二人称指令式文本——既属于 LLM 接受过训练的语料类型，也是它最容易写出来的文风——正是人类与机器分布重叠的地带。讨论串中最犀利的质疑有两点：其一，这项测试预设人类写作是一个固定靶，然而如今的作者早已浸淫在 Claude 的输出中并悄然向其靠拢；其二，Pangram 从这次营销事件——一场公开、可验证且难以作弊的挑战——中获得的收益，远大于其检测器本身的技术收获。这两点或许都成立。不过文章坦承有一点站得住脚：大规模扫荡一无所获，这正有力地证明了该检测器在 2021 年前人类散文上的误报率确实很低。

## 我在深圳的第一个硬件项目 — 301 点

**301 点** · 123 条评论 · [livingmechanisms.com](https://livingmechanisms.com/blog/piaf-in-shenzhen/) · [HN 讨论](https://news.ycombinator.com/item?id=50946561)

一位毫无 CAD 或 PCB 经验的开发者给自己定下在深圳 15 天做出成品消费电子产品的目标：一台带自主设计 PCB 和 CNC 铝合金外壳的墨水屏空气质量监测仪。他用 Gemini 4 Neon 和 Antigravity 来“vibe code”这套设计——刻意避开了 Claude，因为他不想让自己的账号在当地面临风险——从 Nano Banana 概念图起步，最终做出了一台可正常工作的原型机，期间还和一位完全不懂英语的供应商吃了顿饭。

评论区补充了实用的经济账：依托 JLCPCB 搭配 LCSC 进行贴片组装以及 JLC3DP 进行打印，你几乎在世界任何角落的办公桌前都能完成同样操作；一位以机加工零件为生的评论者表示单件定制的单位成本很高，花差不多的钱在美国也能做出那套原型，这才是正确的观察视角——真正的制胜点在于两周的迭代周期，而非单价便宜。另一位则指出，这类项目——开发板、小巧明确的产品、短平快的迭代闭环——正是眼下 AI 最得心应手的甜蜜区，前提是别忘了 FCC 合规测试及那些枯燥的认证工作依然得靠人来搞定。不过有一个细节无人异议：15 天做出带有定制 PCB 的工程级铝合金外壳，讲的并不是模型有多神，而是人得懂得何时叫停模型。

## Contabo 遭到入侵，情况有多糟？他们自己也想知道 — 292 点

**292 点** · 72 条评论 · [chalmovsky.com](https://chalmovsky.com/posts/contabo) · [HN 讨论](https://news.ycombinator.com/item?id=50951711)

一位客户记录了这次数据泄露的通知过程：11 月 14 日检测到未授权访问；11 月 17 日的邮件先称之为“潜在安全事件”，紧接着下一句又改口称已检测到未授权访问；随后 12 月 17 日又发来一封邮件，告知他名下两台服务器“属于风险特征升高的群体”，且他们“无法排除”这两台服务器曾被访问的可能。作者对“没有证据表明数据被篡改、复制或删除”这句套话的解读——即“我们毫不知情”——以及对前后六周时间差的算账，构成了全文的核心。

讨论串在一点上纠正了作者：有评论者贴出了 11 月 17 日那封邮件的时间戳，证明“33 天无人告知”的说法并不成立，通知其实在第三天就已经发出。但其余无人反驳的事实依然成立：12 月的邮件承认风险依然偏高且调查尚未完成，而公司自己的时间线却是在六周后才要求客户轮换凭据。多名评论者还补充了自己在 Contabo 做 KYC 认证的经历——对方要求通过邮件发送身份证件，甚至有人指出附件未经加密；另有客户表示自己看过通知后，判断受影响的仅限网页控制面板和 VNC 临时密码，于是干脆置之不理。这正是如今主机托管商发生泄露事件的常态：所谓的事件响应，就是发一连串让你改密码的邮件，却绝口不提改了究竟有没有用。

## 其余上榜新报道

- **[Show HN：我今年 80 岁，用 AI 搭建了一个智慧沙龙](https://wisdomtable.ai/)** · 501 点 · 151 条评论 · [wisdomtable.ai](https://wisdomtable.ai/) — 一位曾任裁缝、并联合创办过 The Farm 与 Book Publishing Company、在 Suzuki Roshi 禅宗法脉中修行六十年的老人，花几个月时间在 iPad 上通过与 Claude 对话搭建了这个网站：从 79 位贤哲中挑选最多 10 个声音，让他们共同回答你的问题，并礼貌地彼此切磋异议。整站仅由托管在 GitHub Pages 上的单个 HTML 页面和一个 Cloudflare Worker 构成。评论区意见分化，一派称其为“套了好看 UI 的 LLM 精神错乱”，另一派则表示“我问了个问题，回答让我深受触动”；讨论串中最有价值的问题是该网站能否在本地运行，毕竟目前的推理费用全由他自掏腰包。
- **[为散光人群演进设计的编程字体](https://healeycodes.com/evolving-a-coding-font-for-astigmatism)** · 281 点 · 76 条评论 · [healeycodes.com](https://healeycodes.com/evolving-a-coding-font-for-astigmatism) — Astigmo 字体，包含 538 个字形，涵盖粗体与斜体，作者将自身垂直散光的视觉畸变建模为方向性模糊拖影，并以此为环境筛选演化出能够抵抗模糊的字形；重点优化了 `il1I` 与 `0Oo` 等易混淆字符组。虽然属于个人向字体，但其方法论颇具启发：针对单个用户建立专属畸变模型，而非套用泛泛的“可读性”标准。
- **[给“绘画无能”开发者的像素艺术教程](https://www.jonashietala.se/blog/2026/12/14/pixel_art_for_an_incompetent_artist/)** · 271 点 · 136 条评论 · [jonashietala.se](https://www.jonashietala.se/blog/2026/12/14/pixel_art_for_an_incompetent_artist/) — 一位多年前就放弃美术的开发者，硬是把一个火星大亨游戏原型做成了像素风：先将建筑生成为体素几何体，再经由阴影、描边处理并将色彩量化为六个色阶，最终输出呈现 16 位质感的精灵图，上方再叠加程序化生成的烟雾、无人机探照灯和沙尘暴效果。作者称这套管线出自 Claude Opus 5.5，并坦言自己绝不可能想出这种方案；成品近看略显粗糙，但在游戏实际运行的缩放比例下观感不错。
- **[开源的约 30 MB Go 语言版 OpenAI Skydive 替代品](https://github.com/web-casa/divemakeup)** · 262 点 · 115 条评论 · [github.com](https://github.com/web-casa/divemakeup) — Dive Makeup，一款使用 Go 1.27.5 编写的视觉桌面导师/计算机操作助手，编译时启用 `CGO=0`，采用 Apache-2.0 协议，支持 macOS 14+、Windows 10+ 以及 Linux Wayland 与 X11，默认处于只读模式。
- **[USB 激光雷达](https://github.com/RemiFM/USB-LiDAR-VL53L9)** · 233 点 · 54 条评论 · [github.com](https://github.com/RemiFM/USB-LiDAR-VL53L9) — 将 ST 的 VL53L9 直接飞行时间（direct-ToF）矩阵激光雷达与一颗 6 轴 IMU 集成在 STM32C55xx 上，配备 USB-C 接口，使用 KiCad 10 设计，并附带用于展示点云和深度图的浏览器应用；面向微型无人机与 SLAM 任务。
- **[面向 NES 的 BX3D 引擎](https://www.bxfoundry.com/bx3d/)** · 221 点 · 41 条评论 · [bxfoundry.com](https://www.bxfoundry.com/bx3d/) — Benj Edwards 为 8 位 NES 开发的实验性 3D 场景编解码器，可在无任何 3D 硬件加速的原版主机上运行；目前仅放出演示视频，作者承诺后续完善后再发布 ROM。
- **[Go 1.28 候选发布版现已推出](https://go.dev/doc/go1.28)** · 218 点 · 93 条评论 · [go.dev](https://go.dev/doc/go1.28) — 该 RC 版本的发行说明。
- **[TikTok 因“成瘾性设计”在欧洲被处以创纪录的 $2B 罚款](https://www.nytimes.com/2026/12/17/business/tiktok-europe-fine-addictive-design.html)** · 215 点 · 193 条评论 · [nytimes.com](https://www.nytimes.com/2026/12/17/business/tiktok-europe-fine-addictive-design.html) — 欧盟委员会周四依据《数字服务法》（DSA）对 TikTok 处以 19.1 亿欧元（$2.04B）罚款，责令其禁用无限滚动和默认自动播放功能，并指出 15% 的未成年人每天在该平台花费四小时及以上；TikTok 表示“强烈反对”并将提起上诉。原始报道存在付费墙；数据引自欧盟委员会新闻稿及通讯社电讯。（NYT 页面未能加载。）
- **[Ask HN：有人担心圣诞节期间网络攻击会迎来爆发吗？](https://news.ycombinator.com/item?id=50933620)** · 215 点 · 269 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=50933620) — 提问聚焦于假期值守人手精简与 AI 规模化攻击的风险；而回帖区则摆出了真实数据：智能体驱动的攻击动用横跨 Azure、Alibaba、Oracle、GCP 和 Hetzner 的 IP 池，fail2ban 仍在持续拦截病态探测的智能体；挪威数据保护局（DPA）的通报量从每月约 70 起飙升至 11 月的 700 起（其中约 500 起为网络攻击）；瑞典本月日均报告 16 起入侵事件。
- **[利用 LLM 实现大幅提速的无损压缩](https://blog.voyageai.com/2026/12/15/way-faster-lossless-compression-with-llms/)** · 203 点 · 105 条评论 · [blog.voyageai.com](https://blog.voyageai.com/2026/12/15/way-faster-lossless-compression-with-llms/) — Voyage AI 推出的 `ilogs`：将 Qwen3-0.6B-Base 从 28 层剪枝至 13 层，在智能体日志上微调后搭配算术编码器与推测解压（speculative unzipping），宣称速度达到最佳基线的 26 倍，压缩率比 paq8px -8 高出 1.4 倍，且采用整数运算以确保压缩包跨平台完全一致。但这一成绩未计入 400MB 模型本身的体积，评测集高度偏向可能已出现在预训练语料中的 Wikipedia 文本，且运行需要一块 H100；这三点全被评论者抓了个正着。
- **[C-22 法案恰恰制造了渥太华自家威胁评估所警告的数据靶标](https://www.michaelgeist.ca/2026/12/lawful-access-vs-cyber-security-how-bill-c-22-creates-the-data-target-the-governments-own-threat-assessment-warns-about/)** · 200 点 · 1 条评论 · [michaelgeist.ca](https://www.michaelgeist.ca/2026/12/lawful-access-vs-cyber-security-how-bill-c-22-creates-the-data-target-the-governments-own-threat-assessment-warns-about/) — Michael Geist 从安全角度反驳 C-22 法案：强制数据留存与调取机制正好造就了渥太华自家威胁评估中点名的攻击靶标数据集合。该帖的讨论已被版主合并至早先的 C-22 讨论串中。

## 仍在榜上的热门报道

在 200 点以上的条目中，有 83 篇此前已收入归档。其中 21 篇得分上涨 20 点及以上，且无任何条目掉分。以下列出全部重复上榜条目，按得分涨幅排序：

| 报道标题 | 上期记录 | 12月18日 |
| --- | --- | --- |
| [Internet Friends](https://xkcd.com/3338/) | 1,067 (12-17) | 3,212 (+2,145) |
| [Mistral 5 Nano and Flash](https://mistral.ai/news/mistral-5/) | 457 (12-17) | 1,634 (+1,177) |
| [Bill C-22's passage is a generational mistake](https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake) | 1,014 (12-17) | 1,614 (+600) |
| [Goodbye Electron: Native desktop and web on Rune](https://opencode.ai/changelog/v2.6.0) | 676 (12-17) | 1,010 (+334) |
| [Claude Conjectures](https://www.anthropic.com/conjectures) | 335 (12-17) | 662 (+327) |
| [Reflections on xkcd's “Internet Friends”](https://www.standingpad.org/posts/2026/12/reflections-on-xkcd-s-internet-friends/) | 297 (12-17) | 562 (+265) |
| [Own Your Phone](https://www.ownyourphone.org/) | 1,690 (12-17) | 1,941 (+251) |
| [Ask HN: Google disabled my company's billing mail out of the blue](https://news.ycombinator.com/item?id=50936177) | 528 (12-17) | 755 (+227) |
| [The end of Anna's Archive](https://annas-archive.gl/) | 3,827 (12-16) | 3,967 (+140) |
| [I don't want your Claude output](https://news.ycombinator.com/item?id=50927814) | 1,776 (12-17) | 1,882 (+106) |
| [Tell HN: Opus5.5 safeguards trigger when asking about Huawei GPU, local models](https://news.ycombinator.com/item?id=50933107) | 642 (12-17) | 746 (+104) |
| [Google suspended our whole GCP project on a suspected Gemini terms violation](https://canarics.com/blog/google-suspended-our-gcp-project) | 354 (12-17) | 451 (+97) |
| [Tell HN: Canada just passed privacy-destroying Bill C-22, companies are leaving](https://news.ycombinator.com/item?id=50927980) | 2,407 (12-17) | 2,484 (+77) |
| [Windscribe Is Leaving Canada](https://windscribe.com/blog/windscribe-is-leaving-canada/) | 836 (12-17) | 888 (+52) |
| [CVE-2026-128988: PHP shell escaping bypass legacy charsets – command injection](https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp) | 200 (12-17) | 252 (+52) |
| [Linux privilege escalation on every kernel from v4.20](https://seclists.org/oss-sec/2026/q4/1214) | 625 (12-17) | 665 (+40) |
| [Hebrew Wikipedia's Erasure of Palestinians](https://www.tandfonline.com/doi/full/10.1080/14623528.2026.2774869) | 408 (12-17) | 448 (+40) |
| [Spotify Shocked to Learn Someone Else Distributing Music Without Paying Artists](https://bloatberg.com/2026/12/17/spotify-shocked-to-learn-someone-else-distributing-music-without-paying-artists) | 241 (12-17) | 277 (+36) |
| [Condemn Alpöge and Anthropic's anti-scientific behavior](https://proofsandprompts.com/2026/12/16/condemn-alpoge-and-anthropics-anti-scientific-behavior/) | 296 (12-17) | 327 (+31) |
| [FreeBSD 15.2](https://www.freebsd.org/releases/15.2R/relnotes/) | 246 (12-17) | 273 (+27) |
| [AI undermines decades of research on effective problem solving](https://www.fast.ai/posts/2026-12-09-problem-finding/) | 605 (12-16) | 627 (+22) |
| [We call upon Congress to protect open source and open-weight A.I.](https://openintelligence.foundation/protect-open-models/) | 1,217 (12-16) | 1,236 (+19) |
| [What's using all my System Data on iOS?](https://sebastian.io/blog/tracking-ios-storage-system-data) | 292 (12-17) | 308 (+16) |
| [Opensky – Open-source alternative to OpenAI Skydive](https://github.com/saadkamal/opensky) | 588 (12-16) | 602 (+14) |
| [I figured out how to handle cell phones in my classroom](https://jaywamsted.substack.com/p/i-dont-want-to-brag-but-i-solved) | 661 (12-16) | 674 (+13) |
| [Researcher releases iOS zero-day after no response from Apple](https://github.com/lostfnm/hotd0g) | 2,506 (12-16) | 2,518 (+12) |
| [Elliptic Curve Discrete Logarithms in L[1/2] Time](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) | 290 (12-16) | 302 (+12) |
| [Ask HN: How do I stop getting dumber](https://news.ycombinator.com/item?id=50906074) | 668 (12-16) | 678 (+10) |
| [Tapping Don't Allow did not stop an app from accessing camera in iOS](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) | 565 (12-17) | 573 (+8) |
| [PgBouncer 1.26.2 fixes 10 CVEs, including login with the password 'MD5'](https://www.pgbouncer.org/changelog.html#pgbouncer-126x) | 286 (12-17) | 294 (+8) |
| [openpilot 1.0](https://blog.comma.ai/openpilot1.0/) | 1,121 (12-16) | 1,128 (+7) |
| [Google to pay $1B, let schools opt out of AI mode in FTC settlement](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/) | 617 (12-16) | 624 (+7) |
| [Go Contributions in the LLM Era](https://go.dev/blog/llm-era) | 526 (12-16) | 533 (+7) |
| [Redis confirms breach: 8.4 MB of backups from 26 customer databases taken](https://redis.io/blog/security-incident-redis-development-systems-122026/) | 419 (12-17) | 426 (+7) |
| [AI was cheap until we couldn't work without it](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/) | 402 (12-16) | 409 (+7) |
| [Rtings discovers TV firmware mentioning their name, used to cheat during testing [video]](https://www.youtube.com/watch?v=1Lka-hNXP74) | 1,021 (12-16) | 1,027 (+6) |
| [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) | 735 (12-16) | 741 (+6) |
| [Allstate has been attacked almost continuously by AI tools](https://www.allstate.com/serviceupdate) | 548 (12-16) | 554 (+6) |
| [AI attack tools are making margin calls on tech debt](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/) | 516 (12-16) | 522 (+6) |
| [Lutnick Demanded a 15% Stake in Samsung Before Last Year's U.S.-S.Korea Summit](https://www.ft.com/content/7113f4f7-7e41-493f-be6a-20a53878bc6b) | 424 (12-16) | 430 (+6) |
| [Gemini Live 1 and Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) | 356 (12-17) | 362 (+6) |
| [Ask HN: How do you deal with AI anxiety?](https://news.ycombinator.com/item?id=50890747) | 682 (12-16) | 687 (+5) |
| [Micron and Apple expand partnership with American-made memory](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) | 516 (12-16) | 521 (+5) |
| [Upcoming Critical PHP Security Release](https://www.php.net/archive/2026.php) | 369 (12-17) | 374 (+5) |
| [North Korea behind 83% of global crypto theft in 2026, report says](https://www.upi.com/Top_News/World-News/2026/12/16/North-Korea-crypto-theft-2026-83-percent-hacking-Binance/8841797409775/) | 336 (12-16) | 341 (+5) |
| [Decoupling the Unix Dynamic Linker from the C Library](https://arxiv.org/abs/2612.23815) | 240 (12-17) | 245 (+5) |
| [New DeepSeek Flash beats Sonnet 5.5 and GPT-6 Astra on our coding benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark) | 233 (12-17) | 238 (+5) |
| [Volumetric clouds in WebGL 2, rendered in real time in the browser](https://cloud-lab-lovis.vercel.app) | 484 (12-16) | 488 (+4) |
| [Ask HN: Are you using your co-workers vibecoded tools?](https://news.ycombinator.com/item?id=50908326) | 424 (12-16) | 428 (+4) |
| [Ubiquiti Introduces UniFi Remote and Hardware KVM](https://blog.ui.com/article/introducing-unifi-remote) | 302 (12-16) | 306 (+4) |
| [Xorg-Server 26.1.0](https://lists.x.org/archives/xorg-announce/2026-December/003775.html) | 202 (12-17) | 206 (+4) |
| [Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) | 613 (12-16) | 616 (+3) |
| [Principles of Loop Engineering](https://jonathannen.com/principles-of-loop-engineering/) | 585 (12-16) | 588 (+3) |
| [Algorithmic wage experiments destabilize nursing](https://ainowinstitute.org/publications/research/same-gig-different-pay) | 230 (12-16) | 233 (+3) |
| [$799-a-month water heater uses two RTX 4090s to heat your shower and run AI](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html) | 218 (12-17) | 221 (+3) |
| [Skydive](https://openai.com/index/meet-skydive/) | 1,697 (12-16) | 1,699 (+2) |
| [GPT-6.3 Astra is a beast at video creation and 3D modeling](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) | 948 (12-16) | 950 (+2) |
| [Technical Review at Oxide](https://rfd.shared.oxide.computer/rfd/0801) | 513 (12-16) | 515 (+2) |
| [MacBooks can feel what you type: read keystrokes from the built-in motion sensor](https://github.com/ds-kimi/keytremor) | 471 (12-16) | 473 (+2) |
| [ZRuby: A Ruby Implementation in Zig](https://github.com/tenderlove/zruby) | 300 (12-16) | 302 (+2) |
| [The Anthropic and OpenAI SDKs blew up my Go binary size by 75 MB](https://jo3-l.dev/posts/chonky-sdk/) | 249 (12-16) | 251 (+2) |
| [Muse Ember 1.1](https://dev.meta.ai/models/muse-ember) | 224 (12-17) | 226 (+2) |
| [Show HN: AMDA – Run CUDA Binaries on AMD GPUs Without ROCm (10 MB, Pure Rust)](https://github.com/cleett/amda) | 200 (12-17) | 202 (+2) |
| [Permission received from Arm to keep running this site](https://arm.jonpalmisc.com/?date=20261214) | 952 (12-16) | 953 (+1) |
| [Gemini Agent](https://gemini.google/overview/agent/) | 634 (12-16) | 635 (+1) |
| [Tell Congress: No ID Checks for Open Models](https://osaidefense.org/campaigns/stop-the-trace-act/) | 563 (12-16) | 564 (+1) |
| [Wait till AI turns its attention to papers in the humanities and social sciences](https://twitter.com/paulg/status/2132515722815316160) | 337 (12-16) | 338 (+1) |
| [US cybersecurity firm Kryptos Logic provided code which powered Predator spyware](https://www.lighthousereports.com/investigation/hidden-exploits/) | 301 (12-16) | 302 (+1) |
| [Ask HN: Is Hacker News getting slower?](https://news.ycombinator.com/item?id=50910683) | 286 (12-16) | 287 (+1) |
| [NIH director says "Havana syndrome" research was manipulated, unethical](https://arstechnica.com/health/2026/12/nih-director-says-havana-syndrome-research-was-manipulated-unethical/) | 267 (12-16) | 268 (+1) |
| [Spanish court has ordered Proton to comply with LaLiga's request and block sites](https://twitter.com/ProtonVPN/status/2132843995231666445) | 222 (12-16) | 223 (+1) |
| [Hospital closures cut patient mortality by shifting patients to better hospitals](https://www.aeaweb.org/articles?id=10.1257/aer.20231366) | 220 (12-16) | 221 (+1) |
| [The tech industry is discarding fifty years of software engineering wisdom](https://slissner.com/posts/has-the-tech-industry-just-gone-mad/) | 212 (12-16) | 213 (+1) |
| [No home](https://ethanmarcotte.com/wrote/no-home/) | 553 (12-16) | 553 (+0) |
| [I got hacked and now treat local security with more care](https://mrlokans.work/posts/towards-a-more-secure-local-environment/) | 433 (12-16) | 433 (+0) |
| [I cut GTA Online loading times by 70% (2021)](https://nee.lv/2021/02/28/How-I-cut-GTA-Online-loading-times-by-70/) | 417 (12-16) | 417 (+0) |
| [Privacy and Security Notice: Health100 Personal Health Records Privacy Policy](https://www.health100.com/phr_privacy_policy) | 410 (12-16) | 410 (+0) |
| [Service Degradation on Microsoft 365](https://status.cloud.microsoft/#2026-12-14) | 322 (12-16) | 322 (+0) |
| [Unauthorized access to the information system of France's Ministry of Finance](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/) | 311 (12-16) | 311 (+0) |
| [Simulating iOS and Android](https://peachsim.com/why) | 260 (12-16) | 260 (+0) |
| [GPUI Kit 1.0](https://github.com/longbridge/gpui-kit/releases/tag/v1.0.0) | 254 (12-16) | 254 (+0) |
| [Show HN: Grad – open-source post-training stack for developers](https://github.com/gradiated/grad) | 231 (12-16) | 231 (+0) |
| [Kill Your Darlings: Your Network Edge Needs to Go](https://taggart-tech.com/edge/) | 218 (12-16) | 218 (+0) |

## 主线脉络

有三条主线其实讲的是同一件事。Anna's Archive 下线后，舆论回应正演变成一场关于谁有权复制书籍、谁该为此付费的争论——2011 年的 Swartz、Meta 的 81TB 种子库、Anthropic 的 $1.5B 和解金与 $1.5T 估值、FBI 碎纸文件 89.7% 的拼合还原，以及法官此前就同一批书籍作出的合理使用裁定，悉数被摆上台面。执法铁拳只落向没有资产负债表的群体，而今天首页关注的重点，与其说是该站点究竟该不该被关停，不如说是一个更赤裸的现实：“谁在大规模滥用受版权保护的文本”这个问题的答案，完全取决于被告的市值规模。

第二组聚落则折射出“公共互联网依然存在”这一预设的慢动作侵蚀。Google 在搜索结果第四页竖起登录墙，并将其包装成人类身份验证；Gmail 在客户迁走后只收回了两项削减措施中的一项，另一刀仍将于一月照常落下；Keycloak 的 9.6 分漏洞表明一次代理登录即可直通域管理员权限；Contabo 在入侵发生六周后才告知用户仍无法排除任何风险；“现在一切都变烂了”耻辱榜已累积至 479 个条目，上面还挂着距离上次涨价的天数计数器。单独拆开来看，每一件事似乎都能自圆其说；但合在一起，呈现出的却是一个在回答你之前先盘问身份、且每年收费水涨船高的网络。同一份榜单中唯一的制衡力量是 Magnolia：免费、后量子、支持 ACME、出自一个连定价页面都没有的维护者集体——开放基础设施依然有人在无偿提供，只是那里从来不产生利润。

第三条线索则让前两条都显得颇为局促：如今的工具已经足够强大，足以重建机构未能守护好的东西——17,637 片碎纸还原度达到 89.7%，远胜 FBI 的 22%——但用来包装这类成果的话语体系，却往往夹带着一个被刻意忽略的 400MB 模型、一张 13kB 的后量子证书，或是一个 Anthropic 明确表示不会维护的形式化验证编译器。技术能力是真实的，账目口径却并不诚实。这正是 2026 年首页的真实轮廓：过去关于标准之争的讨论，如今已沦为证据呈现的问题，而首页上摆出的证据，远比愿意正视并采用这些证据的机构要多得多。
