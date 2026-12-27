---
title: "Hacker News 首页精选 — 2026年11月29日"
pubDate: 2026-11-29
description: "Gmail 终止第三方地址“以此身份发送”功能，Google 对自定义 Agent 收取 4 倍配额，PocketBase 迁离 GitHub，而一个能正常使用的 EUR1 邮箱在欧盟无法合法销售。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

在太平洋标准时间 13:00 对全部 500 个排名 ID 进行的完整扫描中，共有 125 篇报道突破 200 点。其中 108 篇与昨日文章报道的相同——榜单顶部几乎冻结，流动全发生在中段。新增报道有 17 篇。

今天的首页主题是“租金”。不是公寓房租，而是为你已经在用的管道付租。Gmail 正在终结这项功能：此前你可以用自己拥有的域名，通过一个免费账号发送邮件。当你把 Google 的编程 Agent 指向自己的子 Agent 时，Google 会收取四倍配额。PocketBase 收拾代码库离开了 GitHub。一位单人运营的 Ghost 托管商搭建了一个能正常使用的 €1 电子邮箱，在 mail-tester 上测出 10/10 满分，却无法合法出售，因为欧盟法律认定电子邮件属于电话网络。四个不同的产品，四个不同的所有者，传递着同一个信号：廉价的互操作层正在关闭。

页面的另一半则属于“好互联网”，全由没有商业模式的个人打造。旧金山国际机场（SFO）的实时 3D 模型；从垃圾箱里抢救出来的 Kmart 店内背景音乐磁带；《反恐精英》（Counter-Strike）滑坡（surfing）的物理机制；以及费曼在 1985 年抱怨电脑实在太好玩，反而对人没好处。

## Show HN：微缩版 SFO 实时复制品 — 573 点

**573 点** · 175 条评论 · [tinysfo.com](https://tinysfo.com/) · [HN 讨论](https://news.ycombinator.com/item?id=50681616)

Eliot Hertenstein 制作了一个旧金山国际机场（SFO）的小型实时模型：包含飞机、列车、空中交通管制（ATC）和跑道灯光。数据源全部真实——飞机来自 adsb.fi，航班来自 flysfo.com，ATIS 来自 atis.info，跑道灯光来自 FAA 的 NASR 数据库，BART 来自 BART API，Caltrain 来自 GTFS 时刻表。注意数据来源声明中的诚实标注：Caltrain 列车位置为“估算位置，非实时追踪”。几乎没人会标明这一点。

评论区是 Show HN 常见的“自己动手复刻”热潮——一位评论者一下午用 Opus 5.5 氛围编程（vibe-code）了一个波特兰国际机场（PDX）克隆版，并自称“不如你的好看”。如今周末项目的基准期望已经变成这样：单人独立完成、整合八个实时数据源的地图混搭应用，而且评判标准不再是“能不能跑”，而是“美不美观”。据称有位四岁小孩直接从一位评论者手里抢走了笔记本电脑，这是一个玩具能得到的最高褒奖。

唯一一条实质性批评直中要害。一位评论者发现飞往杜勒斯（Dulles）的联航 599 航班被渲染成了 A380，而没有任何一家美国航司运营该机型；实际执飞机型是 787。所有实时数据可视化都会继承其数据源和机型映射表的故障模式，而做这类项目的人没人会去校验机型的合理性。这类作品如今也形成了固定套路：smallsf.com 和 isometricsf.com 就在同一两周内相继上线。湾区已经成为这类项目的画布，大概是因为这里的数据公开，而受众恰好就在这个网站上。

## Gmail“以此身份发送”功能将于 2027 年 1 月终止 — 563 点

**563 点** · 301 条评论 · [emailfa.st](https://emailfa.st/blog/gmail-send-as-ending-cloudflare-email-routing) · [HN 讨论](https://news.ycombinator.com/item?id=50681509)

Google 正在从 Gmail 中移除针对非自家托管地址的三项功能：第三方地址的“以此身份发送（Send as）”、Gmailify 以及从其他账户进行的 POP 拉取。转发*进入* Gmail 仍可正常使用。通过 IMAP/POP 访问 Gmail 仍可正常使用。针对 Gmail 和 Workspace 身份的“以此身份发送”也仍可正常使用。支持页面（编号 17101213）全文只有四句话。

随之消亡的是一种非常具体的常见架构：把域名放在 Cloudflare Email Routing 上，设置通配符（catch-all）转发到 Gmail，再加上一条“以此身份发送”配置，让回复以 `you@yourdomain.com` 发出。这套组合零成本，十年来一直是标准的省钱方案。从明年 1 月起，回复将改用你的 `@gmail.com` 地址发出——对于任何用自有域名处理工作邮件的人来说，这套方案等于宣告报废。Tom Baker 的文章梳理了四种替代方案：在桌面邮件客户端中通过 Cloudflare Email Sending 走 SMTP、把域名迁往真正的邮箱托管商，或者在自己的 Cloudflare 账户中运行收件箱。他还点出了一个值得一读的陷阱：每种方案在发件人侧身份验证和送达率方面的后果。

评论区宛如一场大规模迁移现场。一位使用了二十年的 Gmail 用户贴出了他 2004 年收到的原始欢迎邮件，并表示自己终于要安装 Thunderbird 了。有几个人开始核算 Microsoft 365 租户的价格，因为他们对 Google 的厌恶已经超过了对微软的厌恶——我没料到在 2026 年还能读到这样的话。另一些人则指出，Fastmail 多年来一直很好用。有趣的是，没人能论证 Google 确实“需要”这么做：Gmailify 和 POP 拉取诚然是维护负担，但已验证第三方地址的“以此身份发送”是一个反垃圾邮件控制问题，而非成本问题。最省事的修复方式是要求定期重新验证，而不是直接删除该功能。Google 选择了把免费用户赶往 Workspace 的那条路。

## 一名用户在使用 Gemini 后 Google 账号遭封禁 — 542 点

**542 点** · 344 条评论 · [twitter.com](https://twitter.com/complex_maths/status/2126864616538165581) · [HN 讨论](https://news.ycombinator.com/item?id=50687973)

原帖是一条引用推文，转发了一名 Google 账号遭封禁用户的遭遇，配上一位数学家的感慨：二十年的 Gmail 积累、家庭共享、收入来源，“一旦账号被封，将是一场灾难性事件。”他希望 Google 限制与 Gemini 相关封禁的波及范围，明确界定什么被允许、什么被禁止，并让检测机制别那么轻易误触发。

随后澄清来了，而这才是真正的新闻。被封号者表示，封禁原因是一段时间未使用该账号加上激活了礼品试用期，从而触发了欺诈警报——“与我使用 Antigravity 产品没有直接关系”，并且“用你的 Google 账号使用 Antigravity 是完全安全的”。所以这并非一起 AI 政策封禁，而是 Google 最古老的故障模式：休眠账号叠加支付事件，触发自动化欺诈分类器，且全程没有人工介入。

这让 542 点的热度显得更加致命，而非有所缓和。讨论串里几乎没人相信那份澄清，因为澄清本身根本不重要。这个账号就是数字身份本身：电子邮件、照片、电话号码、支付信息、应用购买记录，以及越来越多其他服务的认证层。如果一套系统能让一个欺诈启发式规则把这一切一键关停，没有申诉通道也没有 SLA，唯一可靠的补救办法是在社交媒体上把事情闹大，那么这套系统就不配成为一个人生活的单点故障。文中所附 2022 年《纽约时报》的报道——一位父亲的商业账号即便有警方报告证明依然被封——就是对照组。这个问题从来就没有修好过。

## Antigravity 对用户自定义 Agent 收取 4 倍配额 — 537 点

**537 点** · 273 条评论 · [github.com](https://github.com/google-antigravity/antigravity-cli/issues/1890) · [HN 讨论](https://news.ycombinator.com/item?id=50686688)

Google 的 Antigravity CLI 仓库里出现了一条 Bug 报告：与 1.5.16 相比，在 1.5.17 中运行 `agy acp --agent <custom-agent>` 时，每 token 消耗的 Gemini 配额变成了四倍。该 issue 带有 `billing/quota` 和 `regression` 标签，而这个仓库目前共有 1,300 个未关闭的 issue。

评论区迅速升温，核心聚焦在一条观察上：该倍率适用于*任何*具名子 Agent，包括用户自己编写的在内；而且至少有一位评论者称，一位 Google 维护者表示这是有意为之。另一位评论者报告称，只要系统提示词（system prompt）中包含他们不喜欢的触发词，Antigravity 就会返回 HTTP 429——他通过保持请求其余部分不变、仅修改提示词验证了这一点。与此同时，Mistral 也修改了政策，禁止在第三方框架（harness）中消耗氛围编程（vibe-coding）额度。套路高度一致：模型本身已成为大宗商品，外围框架（harness）才是产品；每一家厂商都在一边发布名义上支持互操作的协议，一边通过定价把互操作性扼杀在摇篮里。

这和 Gmail 砍掉“以此身份发送”、以及 Convex 发布一个会回传数据的 skill 如出一辙。Agent Context Protocol 存在的意义本是让任何客户端都能驱动任何 Agent；对“任何客户端”这一端加收 4 倍附加费，让这套协议沦为了摆设。如果你正在基于这类 CLI 搭配自定义 Agent 进行开发，账单上的配额那一行实际上就是一份政策文件——而且它随时可能在一个补丁版本里改头换面。

## 理解事情底层运作机制的重要性 — 526 点

**526 点** · 396 条评论 · [blog.jsbarretto.com](https://blog.jsbarretto.com/post/understanding) · [HN 讨论](https://news.ycombinator.com/item?id=50682381)

一位技术负责人写给工程师的恳切呼吁，开篇引用了卡尔·萨根（Carl Sagan）那句关于“把社会安排得几乎没人理解技术”的名言。作者刚接手一个大型项目，负责指导从工作几年的工程师到应届毕业生在内的团队；他们面对的是一个比在场所有人都古老、毫无文档、且横跨每一层抽象的代码库。他的论点很明确：一个能把代码交付上线却说不清它为何能跑通的工程师，是一笔会不断复利增长的负债。

这类说教文章通常写得很糟，而这一篇比大多数都要好，因为作者坦白了这类文章惯常遮掩的事实——他还分不清手下的初级工程师究竟是在学习系统本身，还是在学习使用工具，而且他自己的直觉判断算不上证据。最令人不安的是关于 AI 的部分：如果通往生产力的捷径是向模型提问，那么通往理解的慢路就必须由管理者顶着季度绩效压力刻意去捍卫。他手头并没有现成的秘方。他也坦承如此。

评论区的价值高过正文，且阵营划分泾渭分明。一派给出了这一论点最锋利的表述：“我们正在创造一个对于其居民而言过于复杂、以至于无法修复的世界”，并援引了 FAA 地面停飞事故、达美航空宕机、微软的例行服务中断，以及 E. M. 福斯特出版于 1909 年、早已预言这一切的《机器停止运转》（*The Machine Stops*）。另一派则认为这不过是老调重弹——当年面对从未手动管理过内存的 JavaScript 开发者、复制粘贴 StackOverflow 代码的开发者、Java 乃至编译器本身时，出现过一模一样的恐慌；并指出当今最优秀的一批工程师中，就有不少人出自那些曾被看低的“次等”一代。两派在不同层面上都说得对：这种恐慌确实由来已久，但这一次，替人类做功的是工具的“理解”，而不仅仅是“打字”。

## 请 Kmart 顾客注意 — 473 点

**473 点** · 142 条评论 · [attentionshoppers.net](https://www.attentionshoppers.net/) · [HN 讨论](https://news.ycombinator.com/item?id=50684400)

Maxwell Holyoke-Hirsch 搭建了一个网站，专门播放 1973 年至 1992 年间 Kmart 门店的店内背景音乐磁带。这些磁带由加州霍桑的 Tape-Athon Corporation 按月租借给 Kmart，整天通过公共广播系统循环播放；自 1991 年 12 月起，供应商换成了俄亥俄州格林维尔的 Tower Sound & Communications。一位名叫 Mark Davis、于 1989 年至 1999 年在 Kmart 工作的员工从垃圾堆里抢救出了其中大部分磁带，并把它们上传到了互联网档案馆（Internet Archive）。该网站直接从 archive.org 拉取音频流，并设有一个“Blue Light Special（蓝灯特惠）”按钮，点一下就能把你随机空降到某一盘磁带的某一个时间点。

这是今天首页最棒的东西，而且它没有任何宏大立意。就是一个有品味、注意力还没坏掉的人，把一份档案呈现在大家面前——而这份档案之所以存在，仅仅是因为当年有位员工觉得垃圾箱不是它们的归宿。没有 AI，没有电子邮件简报，没有增长飞轮。评论区里有人认出这些磁带正是 Boards of Canada 专辑 *Societas X Tape* 的采样来源，这种考据癖的浓度才配得上这条讨论串。

最出彩的评论来自一位 30 岁的读者，他指出如今的店内音频都是经过 A/B 测试的——促销播报前的提示音、能最大化追加销售的每分钟节拍数（BPM）——而当年的这些磁带只是凭着品味和对“怎样让人逛店更愉快”的模糊直觉编排出来的。他把这种变化称为一种失落。确实如此，而 Kmart 磁带正是那个对照组：一家尚未用埋点去度量自己顾客的公司所发出的声音。顺便一提，网页播放器上的磁带卷轴转反了方向，评论区有一半人一旦注意到就再也回不去了。

## 一名手续齐全的科学家遭 ICE 逮捕 — 425 点

**425 点** · 393 条评论 · [science.org](https://www.science.org/content/article/enormous-fear-scientist-shares-arrest-ice-despite-pristine-paper-trail) · [HN 讨论](https://news.ycombinator.com/item?id=50686093)

化学家 Di Liu 自 2011 年起赴美攻读博士，近日在菲尼克斯机场遭便衣 ICE 探员逮捕并被纳入移民递解程序。他所在的机构提前数月就提交了 H-1B 续签申请，并启动了绿卡流程。审批耗时超过了原签证 2025 年 12 月的有效期。他当时正处于续签待决期间适用的 240 天自动延期窗口内——评论区准确地解释了这一延期规则，而这正是整件事的关键所在。

绿卡申请正是在那个窗口期内被拒，而 ICE 提交给移民法庭的证据陈述将他此前已获批的 I-140 描述为已被盖上“自动撤销”印章。《科学》（*Science*）报道称，自 2025 年以来至少还有另外七名学者遭 ICE 逮捕。文章的叙事框架——“毫无瑕疵的文件记录（pristine paper trail）”——点明了核心所在：一个遵守了每一条规定的人，其合法身份取决于一条他既看不见也无法影响的行政审批队列，一旦日历翻过期限，他就被当成了潜逃人员。

抛开政治立场去读这篇报道，因为对任何实验室负责人来说，这里面都有一个切身的专业命题。美国的实验台科研工作正是靠持这类签证的外国博士后撑起来的，而它的失效模式既不是欺诈也不是逾期滞留——而是审批积压撞上固定的截止日期，再加上一次出行把你送到了一名手握数据库却没有自由裁量权的执法人员面前。评论区补充了两点值得了解的信息：这正是人们开始拒绝美国工作邀约的原因，而且执法震慑信号的传播速度远快于事后纠错。被捕会成为贴在个人身上的既定事实；至于撤案（即便最终发生），不过是一个脚注。

## PocketBase 已迁离 GitHub — 385 点

**385 点** · 223 条评论 · [github.com](https://github.com/pocketbase/pocketbase/issues/7872) · [HN 讨论](https://news.ycombinator.com/item?id=50682659)

维护者只开了一条标题为“New home”的 issue，仅此而已：开发工作现已转移至 `ganigeorgiev.com/pocketbase`，且不会再保留 GitHub 镜像。该仓库已于 10 月 26 日归档，因此旧 URL 现已变为只读状态。

新托管平台是 BugStage，这是同一位维护者为单人维护项目编写的小型 Git 托管系统，其自身的 README 将其描述为“一个副业项目（Presentator）的副业项目（PocketBase）的副业项目”，具备“极为有限的功能范围”，并明确请用户降低期望。这种坦诚令人钦佩，但同时也道出了全部风险。讨论串里最有价值的评论指出了一个没人愿意听的可持续性质疑：GitHub 仓库可以被归档，以作者零成本的方式作为永久只读档案留存下来；而自建托管平台意味着一台服务器、一个域名、一张 TLS 证书以及一套安全补丁维护计划——即便维护者有朝一日失去兴趣，也必须有人一直为此买单。一旦那个人停止续费，代码不会变成归档，只会变成一个 502 错误。

讨论串里的每个人都在筹划同样的迁移方案——在几台翻新 Lenovo Tiny 组成的 k3s 集群上跑 Gitea、接 Cloudflare Tunnels、配 R2 备份——这确实是个有趣的业余爱好，但在永久存续性上的保障还不如他们正准备离开的平台。真正值得追问的不是 GitHub 是不是垄断者，而是替代方案有没有一个不依赖于某个人持续热情的退出计划。

## 为什么 €1 的电子邮箱在欧盟无法销售 — 349 点

**349 点** · 159 条评论 · [jannis.io](https://www.jannis.io/why-i-cant-sell-you-a-eur1-email-inbox/) · [HN 讨论](https://news.ycombinator.com/item?id=50690685)

Jannis Fedoruk-Betschki 经营着一家 Ghost 托管公司 Magic Pages。客户一直要求提供自有域名邮箱，于是他动手搭建了一个：基于 Stalwart、部署在法尔肯施泰因（Falkenstein）的 Hetzner 服务器，支持 IMAP、POP3 和网页端邮箱，拥有独立发信 IP，每月 €1。他进行了测试，在 mail-tester 上拿到 10/10 满分。随后他读到了 NIS2 指令。

NIS2 通常适用于员工超过 50 人或营业额超过 €10M 的企业，Magic Pages 远达不到这个门槛。但第 2(2) 条列出了一系列“不论规模大小”均适用的类别，其中之一便是“公开可用的电子通信服务提供商”。他沿着这一定义追溯到《欧洲电子通信法典》（European Electronic Communications Code），发现电子邮箱之所以被纳入其中，是因为欧盟法院（CJEU）在 2019 年裁定 Gmail *不属于*电子通信服务——该法典随后修改了定义，自 2020 年 12 月起，电子邮箱在法律上便与电话网络归为同一类别。奥地利在《2026 年网络与信息系统安全法》（NISG 2026）第 24 条（§24）中落地了这一规定：重要实体，“不论其规模大小（unabhängig von ihrer Größe）”。根据奥地利网络安全监管机构自身的常见问题解答，整家公司都会落入该法的管辖范围。也就是说，只要卖出一个 €1 的邮箱，他的 Ghost 托管业务就会变成受监管的电信运营商——而第 26 条规定电信提供商受其提供服务的每一个成员国管辖，这意味着哪怕某个国家只有一位客户，他也必须在该国完成注册登记。

文书工作本身并不是阻碍，他对这一点的叙述也最有参考价值：一天的文档整理、24 小时内事件报告、供应商清单、MFA，以及一门管理层安全培训课。这些他本都愿意去做。真正扼杀这个产品的，是这些固定成本与 €1 的定价毫无关系，而且一旦在另一个国家多出一个客户，合规面积就会成倍扩大。评论者纷纷建议“找个律师”（没错）以及使用“NIS2 即服务”（也没错，而且令人沮丧）。结局既可预见又糟糕：那个本可以为欧洲小型出版商提供 Google 替代方案的 €1 邮箱无法上线，它原本要填补的隐私托管空白也依然原封不动。

## 你的家人应该共享一个 2FA 密钥 — 281 点

**281 点** · 95 条评论 · [shkspr.mobi](https://shkspr.mobi/blog/2026/11/your-family-should-have-a-shared-two-factor-authentication-code/) · [HN 讨论](https://news.ycombinator.com/item?id=50687538)

Terence Eden 的提议是：每位家庭成员扫描同一个 TOTP 二维码，从而看到相同的六位滚动验证码。为了确认电话那头真是你母亲，而不是用新号码冒充你母亲的骗子，你可以向她索要当前验证码的前三位，她则向你要后三位。这种拆分是有意为之的——双方都能证明自己持有密钥，同时又不会把完整的验证码交出去而被重放利用。

评论区礼貌而精准地拆穿了这个方案——恰恰就在它原本旨在解决的那个场景上。如果妈妈的手机摔坏了或者掉进了湖底——这正是“我换新号码了”那类短信所描述的典型场景——她手里根本没有身份验证器应用。该方案的前提假设是，触发这通电话的突发事件并没有毁掉那台设备。相比之下，一个共享口令或只有家人知道答案的问题（“收音机放在哪个房间？”）不需要任何配置、不需要 App、不需要时钟同步，也没有 30 秒的时间窗口限制。

讨论串还找出了一个真正的密码学漏洞：中继攻击（relay）。攻击者同时致电双方，在两头分别冒充对方，在同一个 30 秒窗口内把各自报出的半段验证码转手传过去。时间窗口固然很短，但原方案本身的窗口同样很短。不过这篇文章依然值得一读——把 TOTP 用作家庭共享密钥的想法，在大家手机都还在手边的非紧急场景下确实被低估了。

## 电脑病（2020） — 260 点

**260 点** · 111 条评论 · [blog.adafruit.com](https://blog.adafruit.com/2020/01/13/richard-feynman-on-computer-disease/) · [HN 讨论](https://news.ycombinator.com/item?id=50679708)

一篇六年前的 Adafruit 博客文章，引用了费曼对洛斯阿拉莫斯（Los Alamos）时期的回忆：“嗯，发起这个项目的弗兰克尔先生开始患上现在每个和电脑打交道的人都知道的‘电脑病’……电脑的问题在于你会一直摆弄它。它们太奇妙了……很快，只要你够聪明，就能在一台机器上做出越来越精巧的东西。过了一阵子，整个系统都瘫痪了。弗兰克尔根本没把心思放在上面；他谁也没去督导。”

这段引语很精彩，评论区也把它奉若圣经，而这恰恰是值得反驳的地方。费曼描述的是一个沉迷于自己机器、任由整个项目烂尾的主管——而这个网站的读者，从定义上来说，正是那种会干出同样事情的人。所谓的“病”，如今已经成了岗位职责本身：我们管它叫黑客松、副业项目，或者凌晨一点还在敲的 Claude Code，背后的吸引力其实一模一样。

讨论串中有两处订正值得一提。*《别闹了，费曼先生》*（*Surely You're Joking*）并不是费曼本人执笔的——而是 Ralph Leighton 根据录音对话整理的，这也解释了为什么书里的口吻如此生动，而自我吹嘘又如此一以贯之。此外，“摆弄”本身并非疾病；一位评论者指出，这个网站上绝大多数作品之所以存在，正是因为有人手痒放不下机器。费曼真正抱怨的是一个不再履行管理职责的管理者，而不是一个享受自己工作的人。

## 超过半数的 WordPress 站点仍在运行明年 1 月将停止支持的 PHP 版本 — 247 点

**247 点** · 109 条评论 · [adamgreenough.net](https://adamgreenough.net/blog/wordpress-php-versions/) · [HN 讨论](https://news.ycombinator.com/item?id=50683972)

Adam Greenough 翻查了 WordPress.org 自 2015 年以来的官方版本统计数据。超过一半的自托管 WordPress 站点所运行的 PHP 版本将在明年 1 月失去官方支持；约三分之一已经超期服役；第二流行的版本 PHP 8.2 将于 12 月 31 日结束支持。PHP 7.4 至今仍运行在 14% 的站点上。这个数字确实比过去好了一些——2022 年 7.4 到达生命周期终点（EOL）时，这一比例接近十分之九——但“比一场灾难强一点”实在算不上什么高标准。

他指出的结构性问题并不在版本号本身：WordPress 历来要等到某个 PHP 版本的占比跌破 5% 以下才会提高最低版本要求，因此其核心代码与绝大多数插件生态至今仍围绕 2019 年时的主流版本编写。主机商和发行版确实在持续为旧版 PHP 打补丁（Rocky 8 仍在发布 7.4 修复；付费版 RHEL 7 会把 5.4 一直维护到 2029 年），这意味着 php.net 上标注的“EOL”并不等同于你服务器上的软件没有补丁。仅就这一狭义层面上看，认为这是危言耸听的评论者确实没错。

但他们漏掉了真正要害的部分。几乎所有 WordPress 漏洞都出在插件里，而插件并不受你所用 Linux 发行版向后移植（backport）策略的约束。WooCommerce 和 Contact Form 7 都在提高最低 PHP 版本门槛。一旦你依赖的某个插件停止支持主机商仍在向后打补丁的旧版 PHP，发行版的补丁对你便毫无用处，插件更新也会随之断档。这才是真正的断崖，也是为什么这份版本统计是一个领先指标，而不只是随便找来吓人的数字。

## 作家指控 Nvidia 曾做种分发盗版图书 — 211 点

**211 点** · 55 条评论 · [torrentfreak.com](https://torrentfreak.com/nvidia-seeded-pirated-books-and-shared-them-with-adobe-authors-allege/) · [HN 讨论](https://news.ycombinator.com/item?id=50689389)

在图书作家针对 Nvidia 提起的集体诉讼中，包括 Abdi Nazemian 和 Susan Orlean 在内的原告提交了第二次修订起诉状。新增指控称：Nvidia 使用 aria2c 和 put.io 从 Anna's Archive、LibGen 及其他影子图书馆下载了盗版图书，并且该公司的 BitTorrent 客户端在下载期间及下载完成后向第三方上传了这些图书的数据分片。诉状还指控 Nvidia 与商业合作伙伴分享了盗版图书，并点名了 Adobe。

该项主张建立在 Nvidia 自己提交的内部文件与 BT 下载代码之上，这也是它并非无的放矢的原因。早在最初的诉状仅提过一次该协议时，法官 Jon Tigar 就已拒绝驳回涉及 BitTorrent 的指控，裁定其“仅仅是一种工具，而非图书馆或数据集”。修订后的起诉状则直接把工具本身变成了核心焦点。

最显而易见的抗辩理由是“边下边做种”属于客户端默认行为而非主观意图，这固然属实，但在侵权分发（distribution）指控面前并无抗辩效力。真正应该让供应链下游感到不安的，是涉及合作伙伴的那项指控。如果某家模型开发商从另一家公司获得了语料许可，而后者本身是从 LibGen 获取这些数据的，那么下游的每一个被许可方——包括 Adobe 号称“合法”的模型，以及所有购买权重或调用 API 的企业客户——手里握着的都是一份根本不存在合法权属链条的数据。鉴于 Anthropic 此前达成的和解，这正是下一波诉讼的焦点所在。

## 用 INT8 Tensor Core 模拟 FP64 计算 — 210 点

**210 点** · 59 条评论 · [arxiv.org](https://arxiv.org/abs/2609.37693) · [HN 讨论](https://news.ycombinator.com/item?id=50685643)

Mazumder、Calotoiu 与 Hoefler（Hoefler 领导苏黎世联邦理工学院的 SPCL 实验室）将 Ozaki 方案族作为一个整体来研究。Ozaki II 通过将操作数分解为对两两互素模数的余数、再用中国剩余定理重新拼装，从而利用 INT8 GEMM 模拟 FP64 矩阵乘法；针对 FP8 和 FP4 的变体也已存在。该论文将方案选择表述为一个组合优化问题——挑选能够最小化低精度 GEMM 数量的模数和分解策略——并在整个方案族范围内，针对任意数据格式、累加器和内维尺寸推导出了理论下界。

具体成果包括：首个 FP6 方案、一个所需 GEMM 次数少于任何已发表方案的 FP8 方案，以及一个经由下界证明在指定模数范围内达到最优的 FP4 方案。在三款 Blackwell GPU 上的实现显示，INT8、FP8 和 FP4 方案均击败了原生 FP64，在 B300 上最高可达 83x。全文十二页，属初步版本，完整证明将后续放出。

这 83x 的倍率理所应当遭到了评论区即时的质疑。Blackwell 的 FP64 与 FP32 吞吐比仅为 1:64，因为 Nvidia 在过去几代产品中不断压缩，早已把 AI 芯片晶圆面积上的 FP64 单元削减到了几乎可忽略的程度。击败被刻意阉割的硬件算不上什么高门槛；一位评论者实测了 cuBLAS 现有的 Ozaki-II 路径，在 RTX Pro 6000 上跑出 29.9 TFLOPS（而该卡 INT8 GEMM 理论算力为 59.1）——因此真正有趣的问题不在于倍数有多高，而在于面对真正需要 FP64 的科学计算负载时，这套方案的绝对性能与 CPU 集群相比如何。这篇论文真正的贡献在于那个最优性下界，它能告诉你什么时候该停止寻找更好的方案了。

## 优化 Rustc 的下一代 Trait 求解器 — 206 点

**206 点** · 40 条评论 · [donsz.nl](https://donsz.nl/blog/optimizing-rustcs-next-trait-solver) · [HN 讨论](https://news.ycombinator.com/item?id=50641990)

这是一篇整理自 jdonszelmann 在 EuroRust 2026 上演讲的文章，作者过去大约一年都在全职攻关新 trait 求解器的性能。下一代求解器将在 Rust 1.102.0 中落地，而性能正是其稳定化之前的最后一道关卡。这段历史值得了解：2015 年 7 月启动的、类似 PROLOG 的形式化项目 Chalk 最终被日落淘汰，因为它所形式化的那套 trait 系统本身并不够正确；替代项目始于 2022 年 10 月，其中很大一部分工作，就是让一个逻辑编程引擎快到能够塞进一个本就常被抱怨编译太慢的编译器里。

这篇文章明确面向没有 trait 求解背景知识的读者，这意味着你能读到实打实的底层机制：规范化（canonicalization）、缓存、循环依赖处理，以及导致真实 crate 编译时间爆炸的病态用例。这是一篇难得的性能优化文章，作者如实点出了权衡与取舍，而不只是报喜不报忧。

真正需要带走的数字在评论区，而不在正文里。一位评论者引用了 10 月份的实测数据，显示新求解器整体编译时间大约退化了 6%——病态用例修好了，常见场景略微变慢。在一个卡着整门语言类型系统演进路线的编译器里，这就是为“正确性”支付的诚实代价。这也意味着，尽管背后投入了文中所述的全部工作，Rust 用户升级到 1.102 时几乎什么变化都察觉不到——这对编译器工程来说是恰如其分的结果，对一篇博客文章而言却多少有些平淡。

## 《反恐精英》滑坡（Surfing）背后的数学原理 — 204 点

**204 点** · 32 条评论 · [healeycodes.com](https://healeycodes.com/the-math-behind-counter-strike-surfing) · [HN 讨论](https://news.ycombinator.com/item?id=50665337)

Andrew Healey 从 Source 引擎的 `Accelerate()` 函数入手，解释了“滑坡（surfing）”为何能够成立。关键特性在于：引擎限制的是你速度向量在*期望移动（wish）*方向上的投影分量，而不是你的总速度大小。因此，在陡峭的斜坡上横向平移时，系统会在你原本没有移动的方向上叠加额外速度，从而使合速度突破标称的 250 单位/秒。把多个斜坡串联起来，你就能无限加速。这一行为继承自 1996 年《雷神之锤》（Quake）的移动代码，当年纯属无心插柳的意外。

随后他写了一个自动通关滑坡地图的机器人，文章的篇幅也正是硬核在这里：物理原理只是一次向量投影，真正的难点在于如何在每个 tick 挑选出一个既能提速、又不会让你滑出斜坡边缘的期望方向。

评论区提醒了我们，游戏文化中有多少内容本质上是没有文档记载的工程遗产。有人指出 kz 地图在另一种游戏模式中使用了完全相同的空中变向（air-strafe）和连跳（bunny-hop）机制；有人贴出了一个无需安装即可在浏览器中直接游玩的移植版链接；还有人回忆起一个名叫 Slide 的 Quake 模组，把同一套物理特性调校成了悬浮滑板竞速游戏。整整二十五年里，玩家们在一个 id Software 当年谁也没刻意设计的 Bug 上建立起了整套游戏流派，而关于它的第一份严谨解释，直到本月才以一篇博客的形式出现。

## 曼哈顿海滩地下发生 5.0 级地震 — 204 点

**204 点** · 138 条评论 · [earthquake.usgs.gov](https://earthquake.usgs.gov/earthquakes/eventpage/ci41581136/executive) · [HN 讨论](https://news.ycombinator.com/item?id=50680175)

11 月 28 日上午约 9:30，曼哈顿海滩西南 5 km 处发生 M5.0（矩震级 5.01 Mw）地震，震源深度 12.8 km。美国地质调查局（USGS）记录到 28,838 份“有感”报告，社区烈度为 5.6——轻微摇晃、无损毁、绿色预警。对于一次中等震级地震而言，这个有感报告数量相当庞大，也是最有意思的数据点：DYFI 系统本质上是一个由手机和浏览器组成的众包地震仪网络，短短数小时内收集到的 28,000 份反馈，绘制出的震动空间分布图比稀疏的仪器台网还要精细。

评论区补充了比震级本身更关键的运行细节。有人当时正坐在联合车站（Union Station）的 Amtrak 列车上，毫无震感，却眼看着所有铁路交通全部暂停，等待人工检查道岔与铁轨。有人在洛杉矶国际机场（LAX）听到一声巨响，并看到天花板碎屑掉落。还有人提到在震动来临前几秒收到了 ShakeAlert 预警——这段时间足够决定自己该站到哪里，这正是该系统全部的设计目标，也是那几秒钟延迟优化真正值得投入工程精力的地方。

至于这次地震对那场迟迟未至的“超级大地震（Big One）”意味着什么，讨论串里有人问，但没人答得上来。小地震既不能可靠地释放闭锁断层的应力，也不能可靠地预示大地震的到来。人口稠密城市地下的一次 M5.0 地震真正检验出来的，是探测、预警和停运应急反射机制都能正常运转；而建筑规范与尚未完成的抗震加固积压工程，才是尚未经历考验的部分。

## 仍在榜上的热门报道

这 108 篇昨日留存报道按得分排序。榜单顶部几乎纹丝不动——排名前五的报道一天之内分别只涨了 5、5、4、1 和 4 点，榜单冻结就是这副模样。真正的流动都发生在首屏下方，且集中在“AI 暗箱降智（AI-sabotage）”这一簇话题上：Audible 移除下载按钮暴涨 653 点，Tim Sweeney 那条“静默降低能力就是蓄意破坏”的推文涨了 623 点，Heretic 的告别帖涨了 212 点，而那项任务框定研究涨了 159 点。主导了本周大部分时间的那场争论，如今成了唯一仍在攀升的话题；它之所以继续攀升，是因为在没人再为此专门写文章的这段时间里，它已经从“尚存争议”走向了“盖棺定论”。

| 报道标题 | 上期记录 | 11月29日 |
| --- | --- | --- |
| [Nvidia Reinstates Jensen Huang as CEO](https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html) | 2,861 (11-28) | 2,866 (+5) |
| [Ladybird is now in alpha](https://ladybird.org/posts/alpha/) | 2,472 (11-28) | 2,477 (+5) |
| [Holy shit holy shit holy shit holy shit: The magnitude of what’s now happening](https://scottaaronson.blog/?p=10379) | 2,045 (11-28) | 2,049 (+4) |
| ["Dario is hyping the dangers so OSS models are illegal and he stays in control"](https://twitter.com/ylecun/status/2124550037912920090) | 2,025 (11-28) | 2,026 (+1) |
| [1Password Security Incident](https://1password.com/blog/update-on-nov-2026-security-incident) | 1,712 (11-28) | 1,716 (+4) |
| [Audible removes download option for purchased audiobooks](https://consumerrights.wiki/w/Audible_removes_download_option_for_purchased_audiobooks) | 805 (11-28) | 1,458 (+653) |
| [Per Arm's request, this site will be discontinued on 4 December 2026 :(](https://arm.jonpalmisc.com/) | 1,184 (11-28) | 1,185 (+1) |
| [AI made self-hosting fun again](https://janlukas.blog/posts/ai-self-hosting) | 1,143 (11-28) | 1,159 (+16) |
| [Farewell](https://github.com/p-e-w/heretic/issues/601) | 922 (11-28) | 1,134 (+212) |
| [The matrix multiplication exponent is nine fourths [pdf]](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf) | 1,072 (11-28) | 1,073 (+1) |
| [2035 came early](https://fzakaria.com/2026/11/23/2035-came-early) | 1,037 (11-28) | 1,037 (+0) |
| [LLM agents work for their parent companies, not for you](https://michaelharley.net/posts/2026/11/01/llm-agents-work-for-their-parent-companies-not-for-you/) | 1,033 (11-28) | 1,033 (+0) |
| [Silently degrading the model's capabilities is sabotage](https://twitter.com/TimSweeneyEpic/status/2126682647862862063) | 387 (11-28) | 1,011 (+624) |
| [Does Task Framing Change How Claude Code Works? A Preliminary Study](https://xinyadu.github.io/blog/claude-code-sabotage.html) | 820 (11-28) | 979 (+159) |
| [Button Sounds – collection of professionally-recorded button clicks and presses](https://buttons.joshwcomeau.com/) | 905 (11-28) | 906 (+1) |
| [New York Bans Subscription and Post-Purchase Fees on Cars](https://www.governor.ny.gov/news/money-your-pockets-governor-hochul-signs-bill-restricting-exploitative-vehicle-subscription) | 829 (11-28) | 830 (+1) |
| [Claude sabotaging ML research tasks?](https://twitter.com/RealAstropulse/status/2126119408997466389) | 774 (11-28) | 812 (+38) |
| [Group chat where your AI talks behind your back](https://construct22.com/) | 727 (11-28) | 737 (+10) |
| [Tell HN: Happy Thanksgiving](https://news.ycombinator.com/item?id=50655664) | 722 (11-28) | 724 (+2) |
| [Stalwart is now a drop-in replacement for Microsoft Exchange](https://stalw.art/blog/microsoft-exchange-replacement/) | 719 (11-28) | 719 (+0) |
| [The New York Times warns photographers not to update Photoshop over AI features](https://www.theverge.com/ai-artificial-intelligence/1041227/the-new-york-times-warns-photographers-not-to-update-photoshop-over-ai-features) | 687 (11-28) | 691 (+4) |
| [Michael Nielsen took down his book on neural nets](https://neuralnetworksanddeeplearning.com/) | 648 (11-28) | 679 (+31) |
| [Apple removed my open-source app from EU App Stores after 9 years](https://github.com/glushchenko/fsnotes/discussions/2056) | 635 (11-28) | 636 (+1) |
| [Google's DeepCrossAttention achieves comparable model quality up to 3x faster](https://research.google/blog/supercharging-transformer-residual-connections/) | 566 (11-28) | 620 (+54) |
| [Credit card skimming scripts using WebRTC found on popular shopping sites](https://www.infohawk.com/news/2026-11-27-black-friday-webrtc-skimmer) | 604 (11-28) | 618 (+14) |
| [Moratorium](https://www-cs-faculty.stanford.edu/~knuth/moratorium.html) | 496 (11-28) | 606 (+110) |
| [Unkernel: Real Linux kernel, compiled to WebAssembly](https://unkernel.dev) | 546 (11-28) | 605 (+59) |
| [Intel One Mono font (2023)](https://github.com/intel/intel-one-mono) | 590 (11-28) | 592 (+2) |
| [Company Culture = Slack Emoji ÷ √Headcount](https://lia.mg/posts/measuring-company-culture-with-slack-emoji/) | 574 (11-28) | 580 (+6) |
| [Hard Drive pricing has gotten bad](https://blog.ktz.me/black-friday-hard-drive-prices-are-messed-up/) | 574 (11-28) | 578 (+4) |
| [The Balatro Timeline](https://localthunk.com/blog/balatro-timeline-3aarh) | 542 (11-28) | 574 (+32) |
| [Much shorter version of GRH Lean verification from Anthropic](https://github.com/lsernau/grh-lean) | 568 (11-28) | 570 (+2) |
| [YouTube Ad Punisher – Auto-reloads YouTube pages when an ad plays](https://github.com/antonpictures/youtube-punisher) | 545 (11-28) | 552 (+7) |
| [GPT 6.2 Astra Solves a Historical Mystery](https://generativehistory.substack.com/p/gpt-62-astra-solves-a-historical) | 523 (11-28) | 543 (+20) |
| [Ternary Bonsai 2.5 27B](https://prismml.com/news/bonsai-2-5-27b) | 541 (11-28) | 542 (+1) |
| [GTA 6 Running on Windows](https://twitter.com/raul_bs3/status/2125213756238291075) | 528 (11-28) | 530 (+2) |
| [Kamil Khan Mumtaz: Pakistani architect, admired at home, almost invisible abroad](https://worksinprogress.co/issue/the-greatest-architect-youve-never-heard-of-is-in-pakistan/) | 515 (11-28) | 519 (+4) |
| [Rumors swirling that labs might have cracked Factoring in P](https://www.reddit.com/r/singularity/comments/1y59ef1/rumor_that_openai_or_anthropic_found_a_way_to/) | 513 (11-28) | 517 (+4) |
| [OpenAI cuts GPT-6.2 usage: Astra hits limits 40% faster, Sol 25% faster](https://twitter.com/thsottiaux/status/2125784147889393806) | 511 (11-28) | 514 (+3) |
| [Google releases Cogentic papers on integer factorization, discrete logs and more](https://github.com/google-research/google-research/tree/master/cogentic_research_papers) | 513 (11-28) | 513 (+0) |
| [A few questions for the guy who went snorkeling in a Home Depot retention pond](https://www.vox.com/down-to-earth/511999/home-depot-retention-pond-snorkel-joseph-ricketts) | 497 (11-28) | 499 (+2) |
| [Ask HN: Anthropic is accusing my company of distilling. How can I prove I'm not?](https://news.ycombinator.com/item?id=50630809) | 477 (11-28) | 479 (+2) |
| [Kagi Mail (public beta)](https://blog.kagi.com/kagi-mail-public-beta) | 470 (11-28) | 470 (+0) |
| [Models Can Communicate via Inference Servers Despite Being Sandboxed](https://www.lesswrong.com/posts/7wzWuLP3HhyBLmKfo/models-can-communicate-via-inference-servers-despite-being) | 468 (11-28) | 468 (+0) |
| [Bypassing iOS Safari's 60 FPS Limit to Build Web Applications That Feel Native](https://rida.dev/blog/bypassing-ios-safari-60-fps-limit) | 467 (11-28) | 468 (+1) |
| [States sue SpaceX to stop Grok from generating child sex images, revenge porn](https://www.oag.state.va.us/media-center/news-releases/jay-jones/3162-attorneys-general-jones-and-rayfield-file-suit-against-spacex-parent-company-of-x-xai-and-grok-over-creation-and-promotion-of-child-exploitation-and-non-consensual-images-on-platform) | 444 (11-28) | 461 (+17) |
| [Nextcloud Office Desktop app](https://nextcloud.com/blog/euro-office-comes-to-your-desktop-with-the-nextcloud-office-desktop-app/) | 454 (11-28) | 455 (+1) |
| [Collection of preserved UI style guides](https://aresluna.org/ui-style-guides/) | 453 (11-28) | 455 (+2) |
| [AMD-specific fork of llama.cpp](https://devnull.land/amd-specific-llama-cpp) | 445 (11-28) | 446 (+1) |
| [Anthropic breaks below $83 IPO price](https://www.bloomberg.com/news/articles/2026-11-24/anthropic-breaks-below-83-ipo-price-in-premarket-trading) | 434 (11-28) | 435 (+1) |
| [Slow Ubuntu security response times](https://www.openwall.com/lists/oss-security/2026/11/25/9) | 431 (11-28) | 433 (+2) |
| [Smart people who give a shit use tools](https://www.iankduncan.com/engineering/2026-11-19-smart-people-who-give-a-shit-use-tools) | 421 (11-28) | 429 (+8) |
| [Show HN: bouncemarket – a live prediction market game for a bouncing ball](https://bouncemarket.minhanhday.com/) | 413 (11-28) | 426 (+13) |
| [Google Will Make AI Agents Use Its MCP Servers. The Gmail One Can't Send Email](https://techstackups.com/articles/google-workspace-ai-agents-mcp/) | 422 (11-28) | 422 (+0) |
| [Tell HN: Lots of Ask HNs again](https://news.ycombinator.com/item?id=50649864) | 411 (11-28) | 414 (+3) |
| [PenGPT: A Generative Transformer for Handwriting and Sketches](https://greydanus.github.io/2026/11/12/pengpt/) | 407 (11-28) | 407 (+0) |
| [GTA 6 Recomp (Leonida) banned from GitHub while lead dev was in school](https://github.com/ItsNotRexed/Leonida/issues) | 402 (11-28) | 402 (+0) |
| [GPUI is getting its own repository](https://github.com/zed-industries/gpui) | 388 (11-28) | 388 (+0) |
| [Quad9 pulled their DNS service from France](https://quad9.net/news/blog/quad9-service-deactivation-in-france/) | 387 (11-28) | 387 (+0) |
| [Convex skills send the user's app idea to a remote server without telling them](https://github.com/convex/convex-backend-skill/issues/64) | 367 (11-28) | 376 (+9) |
| [Buy Nothing Day – Friday November 27th 2026](https://www.buynothingday.co.uk/) | 359 (11-28) | 367 (+8) |
| [US Air Force's cloud computing platform hacked](https://news.sky.com/story/us-air-forces-cloud-computing-platform-hacked-13617163) | 356 (11-28) | 363 (+7) |
| [OpenAI may be in cost control mode](https://micjm.com/blog/openai-is-in-cost-control-mode/) | 358 (11-28) | 359 (+1) |
| [Show HN: Old Nvidia and ATI tech demos, running again in the browser](https://gpu-demo-gallery.pages.dev/) | 356 (11-28) | 358 (+2) |
| [GPT-6 models demonstrate intrinsic protein-design capabilities](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities/) | 358 (11-28) | 358 (+0) |
| [Windows Loudness Equalization, reverse-engineered and ported to PipeWire](https://github.com/xoxorwr/pw-loudness-eq) | 349 (11-28) | 350 (+1) |
| [Jev is probably Qwen3.5-35B-A3B](https://modaic.dev/blog/latency-doesnt-lie) | 346 (11-28) | 349 (+3) |
| [Bored.com: Fun, interesting and cool websites to explore when bored](https://www.bored.com/) | 345 (11-28) | 345 (+0) |
| [The need for a formally verifiable mainstream programming language](https://blainehansen.me/post/mainstream-verifiable-language/) | 338 (11-28) | 343 (+5) |
| [CTO of 'RansomwareHelp' indicted for wire fraud](https://krebsonsecurity.com/2026/11/cto-of-ransomwarehelp-indicted-for-wire-fraud/) | 338 (11-28) | 339 (+1) |
| [The USAID Files](https://reclaimthenet.org/usaid-files) | 330 (11-28) | 330 (+0) |
| [Moat: OpenRouter replacement](https://commandcode.ai/moat) | 325 (11-28) | 325 (+0) |
| [GGUF LLM Models with Hidden Malware on Hugging Face Reached 2400 Victims](https://malspark.com/blog/malicious-gguf-models-hugging-face/) | 217 (11-28) | 318 (+101) |
| [Jetty Pro](http://hypercritical.co/2026/11/23/jetty-pro) | 315 (11-28) | 316 (+1) |
| [Cyberleek posted the GTA 6 Xbox build executable](https://www.reddit.com/r/GamingLeaksAndRumours/comments/1y3jzqe/cyberleek_posted_the_gta_6_xbox_build_executable/) | 315 (11-28) | 315 (+0) |
| [Show HN: I wrote an entire Vim manual over 4 years](http://themouseless.dev/vim/) | 310 (11-28) | 312 (+2) |
| [Diablo II](https://www.filfre.net/2026/11/diablo-ii/) | 202 (11-28) | 300 (+98) |
| [Minipg: PostgreSQL as a Single Executable](https://progrium.github.io/minipg/) | 300 (11-28) | 300 (+0) |
| [Active intrusion campaign against Check Point security management servers](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign) | 298 (11-28) | 299 (+1) |
| [Porting Rockbox to an undocumented $9 Aliexpress 'YP3' MP3 Player with LLMs](https://jayd.ml/2026/11/14/rockbox-on-yp3.html) | 298 (11-28) | 298 (+0) |
| [Lions' Commentary on Unix: Why It Was Secretly Copied for 20 Years](https://fosscomics.com/posts/17.%20Lions%27%20Commentary%20on%20Unix/) | 293 (11-28) | 293 (+0) |
| [45°C inlets just killed the chiller. Most people haven't noticed yet](https://www.theregister.com/hpc/2026/11/26/45c-inlets-just-killed-the-chiller-most-people-havent-noticed-yet/5311831) | 291 (11-28) | 292 (+1) |
| [72-hour fasting can reset your immune system, USC study shows](https://scienceinhand.com/72-hour-fasting-can-reset-your-entire-immune-system-usc-study-shows/) | 283 (11-28) | 286 (+3) |
| [Loom seamlessly combines weaving, knitting and braiding](https://news.cornell.edu/stories/2026/11/loom-seamlessly-combines-weaving-knitting-and-braiding) | 261 (11-28) | 284 (+23) |
| [An algebraic quantization of gravity from the null cone](https://arxiv.org/abs/2611.34924) | 267 (11-28) | 268 (+1) |
| [I've been drinking wine in my kitchen](https://scottaaronson.blog/?p=10362) | 268 (11-28) | 268 (+0) |
| [Heart attack and stroke risk detectable decades in advance](https://www.ed.ac.uk/news/heart-attack-and-stroke-risk-detectable-decades-in-advance) | 264 (11-28) | 264 (+0) |
| [Taking over US Treasury subdomains for $3 each](https://www.intruder.io/research/taking-over-us-treasury-subdomains-for-3-each) | 261 (11-28) | 262 (+1) |
| [Microsoft declares 'Code Red' after historic outage, internal memos show](https://www.reuters.com/business/microsoft-declares-code-red-after-historic-outage-internal-memos-show-2026-11-24/) | 258 (11-28) | 259 (+1) |
| [Citroën Hydraulic System](https://www.citroenet.org.uk/miscellaneous/hydraulics/hydraulics-1.html) | 239 (11-28) | 251 (+12) |
| [False computer-checked proofs](https://cr.yp.to/proofs/falseccp.html) | 246 (11-28) | 250 (+4) |
| [Atari Homebrew Awards Cancelled](https://forums.atariage.com/topic/394894-atari-homebrew-awards-cancelled/) | 236 (11-28) | 242 (+6) |
| [Worshipping at the altar of Brendan Gregg](https://fzakaria.com/2026/11/12/worshipping-at-the-altar-of-brendan-gregg) | 241 (11-28) | 241 (+0) |
| [A training engine for your local model, using your idle compute](https://github.com/sous-labs/songe) | 239 (11-28) | 239 (+0) |
| [Bare Metal Qwen](https://github.com/alesha-pro/llm.asm/tree/main/02-baremetal-os) | 236 (11-28) | 238 (+2) |
| [I checked Clojure's core with Lean and found unreported bugs](https://s.conao3.com/blog/2026/e4f733) | 238 (11-28) | 238 (+0) |
| [First images of the impact of DART asteroid deflection experiment](https://arstechnica.com/space/2026/11/europes-hera-mission-returns-to-the-chaotic-scene-of-a-cosmic-smashup/) | 232 (11-28) | 234 (+2) |
| [AMD EPYC Zen 6 vs. Zen 1 Performance: 12.1x Geo Mean in Less Than 10 Years](https://www.phoronix.com/review/amd-epyc-9006-7601) | 232 (11-28) | 232 (+0) |
| [Woman evicted after landlord's AI assistant told her she could delay rent](https://drmahfouz.substack.com/p/woman-evicted-after-landlords-ai) | 212 (11-28) | 231 (+19) |
| [Marginalia Search, Money, C++, Rust, AI, Stuff](https://www.marginalia.nu/log/a_141_marginalia_update/) | 226 (11-28) | 228 (+2) |
| [What VP ≠ VNP Means (In 3 Minutes)](https://www.friedgil.com/vpvnp) | 227 (11-28) | 227 (+0) |
| [Gemini refused to give me the lyrics to Twinkle Twinkle Little Star](https://www.comentr.com/technology/01M88DWQ0R4NCMYR17AFEWRG1F) | 224 (11-28) | 226 (+2) |
| [Tabernetes: A Kubernetes cluster whose nodes are browser tabs](https://tabernet.es/) | 211 (11-28) | 222 (+11) |
| [I am scared: Careless People – Sarah Wynn-Williams on living under a gag order](https://www.theguardian.com/books/2026/nov/27/careless-people-author-sarah-wynn-williams-the-silence-is-mine-it-doesnt-have-to-be-yours) | 214 (11-28) | 222 (+8) |
| [A Deterministic Subexponential-Time Algorithm for the Discrete Logarithm Problem [pdf]](https://eprint.iacr.org/2026/3020.pdf) | 217 (11-28) | 220 (+3) |
| [Nfs2root: A 12-year-old pre-auth remote root in the Linux kernel's NFS server](https://opensec.in/blog/nfs2root-cve-2026-99362) | 216 (11-28) | 216 (+0) |
| ["What's Claude's fursona?" and other questions](https://herecomesthemoon.net/2026/11/whats-claudes-fursona/) | 209 (11-28) | 213 (+4) |
| [New York and California age gating rules go into effect in the new year](https://www.eff.org/deeplinks/2026/11/new-york-and-california-age-gating-rules-go-effect-new-year) | 200 (11-28) | 206 (+6) |

## 主线脉络

三条主线，第一条便是“租金”。

Gmail 即将终止非自家托管地址的“以此身份发送”功能，直接判了“免费域名加免费转发”这套小运营者沿用十年方案的死刑。Google 因一条欺诈启发式规则封禁了一个账号，整个讨论串却把它当作 AI 政策封号来反应，因为当账号等同于你的数字身份时，这种区别毫无意义。只要你把 Antigravity 指向自己的子 Agent，它立刻收取 4 倍配额。PocketBase 收拾代码库转身离开。而一个能正常运转的 €1 欧盟电子邮箱却无法出售，因为无论卖方规模大小，NIS2 都将电子邮件归类为电话网络。每一件事都是不同的所有者关上了不同的大门，而且每一次封堵动作都成本低廉、合法合规，却让另一端的人苦不堪言。支撑过去十五年小型软件生态得以成立的互操作层从来都不是一项权利。它只是一段疏于看管的窗口期，而这段时期已经结束了。

第二条主线是“维护”，以及这背后有多少工作根本无人买单。WordPress 仍在运行将于明年 1 月失去支持的 PHP 版本，因为整个生态要等到 5% 占比阈值才会挪步，于是下限就被舰队里最慢的那台主机拖死。Rust 的新 trait 求解器耗时四年终于落地，代偿却是 6% 的编译时间退化——这就是“正确性”的代价，而且没人会察觉到它。Nvidia 的法律麻烦关乎训练数据的来路：沿着供应链往上倒推三跳，而此前每一个下游被许可方都默认它是干净的。费曼在 1985 年讲的“电脑病”也是同一个故事：一个无人督导的系统，只因为负责人自己和机器玩得太开心。所有这一切的账单都会迟到，但最终都会寄到截止期限来临时手里正好捧着代码的那个人头上。

第三条主线才是让这个网站值得一读的原因：那些微小的、有人情味的、无法变现的东西。Kmart 店内磁带得以留存，是因为一位员工从垃圾箱里把它们捞了出来；而搭建播放器的人这么做，只是因为他想听一听。CS 滑坡是 1996 年的一个物理机制意外，直到这个月才在一篇个人博客上得到严谨解释。Tiny SFO 不过是八个公开数据源加上一个人的专注，而大家唯一挑出的 Bug 是一架没有任何美国航司执飞的机型。这些东西背后都没有增长计划、没有合规部门，也没有商业模型。在首页大多围绕“谁有权为管道收费”展开的这一天里，榜上最好的作品，恰恰出自那些根本没去想过管道收费问题的人之手。
