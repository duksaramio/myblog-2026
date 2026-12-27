---
title: "Hacker News 首页精选 — 2026年12月20日"
pubDate: 2026-12-20
description: "Anthropic 研究限制风波进入第三天，演变成封锁列表、许可证与退订账本；geohot 称愤怒情绪本身就是产品，首页则围绕 PFAS、Flock 摄像头以及盲人程序员听到的代码展开争论。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

13:00 PST 时，500 个排名条目中有 132 篇突破 200 点，低于昨天的 145 篇——top-500 窗口在不断轮换，这反映的是上限收窄，而非关注度下降。归档中新增 23 篇报道，109 篇为留榜报道，其中 26 篇的点数变动达到或超过 20 点。Anthropic 研究限制风波进入第三天：首页已不再争论这项政策本身，而是开始围绕它动手构建工具——一份 IP 封锁列表、一份新许可证、一本退订账本、一篇价格拆解——外加一篇获得 600 多点的文章，论证愤怒情绪本身就是营销。

## 拦截来自 Anthropic 的网站流量 — 1,268 点

**1,268 点** · 537 条评论 · [github.com](https://github.com/LEXUGE/robotic) · [HN 讨论](https://news.ycombinator.com/item?id=50976255)

这个仓库通过 nftables 规则集（`anthropic.nft`，仅替换 `inet block_anthropic`）或 Cloudflare WAF 自定义规则（也支持账户级 IP 列表导入作为替代方案）来封锁 Anthropic 的源网络——包括已注册的 ASN 以及 Anthropic 公开的爬虫/服务地址。`data/update.py` 会从 Anthropic 自己公布的源 URL 刷新 IP 列表。关键在于时间点：它明确将 12 月 18 日的安全防护公告列为创建理由。如今 README 顶部写着“Removed”——作者在报道登上首页后撤下了内容，最高赞评论正是在问原因。不过一个 fork（`geri4/robotic`）仍然保留着完整的 README 和 IP 列表。

评论区呈现出与 Anthropic 无关的鲜明分歧。几位评论者希望被收录：他们现在把 LLM 当作搜索引擎，模型读不到的网站他们就永远看不到。企业主表示根本承受不起“隐形”的代价。另一些人则认为完全可以：封锁对方的 ASN，根据请求量自建 fail2ban，或者把半篇文章挡在人机验证后面。有评论者指出，Claude 会表明自己的代理身份并遵守 `robots.txt`，因此这种封锁针对的是目前守规矩的一方，而非猛砸服务器的匿名爬虫。这正是整周事件里最尴尬的地方：这些封锁属于报复行为，而报复只对在意被封锁的人有效。

## 别按 Claude API 的价目表付钱 — 947 点

**947 点** · 425 条评论 · [lukasschwab.me](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html) · [HN 讨论](https://news.ycombinator.com/item?id=50971112)

Lukas Schwab 取用了 Artificial Analysis Intelligence Index，将其对数坐标的成本轴改回线性坐标，并把 token 换算为单任务成本。结论是：只有 Claude Fable 5.2 处在成本-智能前沿上，而且只是险胜。Anthropic 出售的其他所有模型在两个维度上都被全面超越。Fable 5.2 与 GPT-6.3 Astra 的单 token 价格完全相同（输入 $8/M，输出 $40/M）；差距在于 Claude 模型每项任务消耗的 token 多得多。在最高端位置上，相当于多花 4.3× 的价格换取 +0.74 的指数分。

方法论上的批评中肯且值得借鉴：对数刻度的成本轴会掩盖倍数差异，供应商应当公布原始的 rollout 级数据而非一张图表。盲点在于，这只是一位博主基于他人元基准测试拼凑出的基准式论点，他自己也给结论打上了“dubious”标签。评论区一如既往地发挥 HN 本色——先挑剔该选哪个指数，接着指出只有当那 0.74 分的差距不是你要买的东西时，4.3× 才构成决策依据。不过话又说回来：本周的另一条主线是 Anthropic 的定价权，而这就是它的反面账单。

## Tell HN：LinkedIn 正靠欺诈手段推销 Premium 会员 — 806 点

**806 点** · 139 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=50968901) · [HN 讨论](https://news.ycombinator.com/item?id=50968901)

这篇帖子反映的是“Services”功能。用户会收到一条 Service Request 通知，上面带有请求者的姓名及其询问内容；这类请求的列表过去可以直接查看，如今却成了 Premium 专属功能。你依然能看到有人发了请求，但如果不付费，就既看不到对方具体问了什么，也无法联系对方。发帖者之所以指称其为欺诈，是因为平台先制造出存在买家的印象，再把买家挡在付费墙后面。

评论者补充了常见套路：Premium 退订流程只能在桌面端操作、收集完详细信息后又索要带照片的身份证件、注销账号后依然发来垃圾邮件。最犀利的纠偏指出，这些根本算不上私人请求——它们只是泛化的潜在客户线索，即便付了费质量也很差。这其实是更严重的指控。如果请求是真实信号，付费墙就是勒索；如果请求本身就是平台导流生成的产物，那么付费墙就是在拿 LinkedIn 自己制造的通知来卖钱。

## 一切都已经太迟了 — 624 点

**624 点** · 580 条评论 · [geohot.github.io](https://geohot.github.io//blog/jekyll/update/2026/12/20/its-already-too-late.html) · [HN 讨论](https://news.ycombinator.com/item?id=50978627)

George Hotz 谈安全防护风波。他对发布节奏的解读是：如果你真想加限制，就会悄悄上线，等大家抱怨时再为“分类器误判”道个歉。高调宣布，并在文本里故意留下“我们内部模型没有这项限制”，说明目的就是制造愤怒情绪——Mythos 那一轮也是同样的套路，而当初人人恐慌的那个模型如今已被开放权重模型超越。随后他把视角拉大：如果 AI 比他更便宜、更强，所有数字工作的成本就会趋近于零，这会让轻资产、重知识产权的企业成为经济体中最脆弱的存在，而 Anthropic 正是其中之一。“他们造出了摧毁自己生意的工具，而且他们心里清楚这些限制根本起不到作用。”

文章的个人经历部分比说教更有趣。他让 ChatGPT 检查自己连续多年直接签字认可的报税表，结果找出了五处严重错误，现在他开始怀疑明年还有没有必要请会计师。tinygrad 的软件部分“必须认真重新考虑”。评论区把这当成了一个值得辩论的命题：通缩会在就业结构调整完成之前到来，靠知识产权立身的商业模式也无法通过发牌照来置身事外。

## Cloudflare 封锁试图避免指纹追踪的用户 — 553 点

**553 点** · 292 条评论 · [lemmy.ml](https://lemmy.ml/pictrs/image/62b066e7-d3b4-43c0-b8a2-b4b4f6d5fe2f.jpeg) · [HN 讨论](https://news.ycombinator.com/item?id=50975635)

提交的链接是一张来自 Lemmy 的截图，我们现有的所有抓取路径都无法加载它。讨论串本身就是全部内容：上周还能正常访问的网站，如今用带隐私浏览和 uBlock 的 Firefox 会被 Cloudflare 验证彻底拦下；Cloudflare 自家的 `debug.challenges.cloudflare.com` 在通过 Turnstile 的同时会报告“canvas randomization detected”；Kagi 也开始对 Firefox + VPN 用户在每次搜索时触发验证。Tor Browser 反而一切正常，这恰恰暴露了问题所在——拦截器检测的并不是隐私保护，而是非默认配置。

最精彩的评论也最令人沮丧：用户端自行强化隐私配置反而会让你更容易被识别，而不是更隐蔽，因为它偏离了默认指纹；只有浏览器厂商才能正确实现反指纹追踪。同一讨论串里，网站运营者提出了相反的理由：每秒 100 次请求的数百万页爬虫流量，而 Cloudflare 是维持网站在线最便宜的手段。两边都有道理，输家则是那些无法使用默认 Chrome 配置的人。另一位评论者补充说，Vercel 的检查点会拦截禁用 WebGL 的浏览器，Seamonkey 和 Waterfox Classic 也遭到了同样待遇。

## 盲人眼中的代码是什么样子 — 498 点

**498 点** · 66 条评论 · [quin.fyi](https://quin.fyi/posts/what-code-looks-like.html) · [HN 讨论](https://news.ycombinator.com/item?id=50965110)

一位用 Rust 重写了 Paperback 的盲人开发者介绍了自己的实际工作环境，比简单的“屏幕阅读器”要奇特且具体得多。他使用 NVDA 搭配 Eloquence，语速设为每分钟 910 个单词、音高 55，标点符号设为“部分”，但会朗读花括号。缩进通过音高来传达：每一行缩进都会播放一个音高随深度变化的提示音，闭合花括号则会沿音阶退回。`get()` 不会被读作“左括号右括号”，因为他知道自己敲了什么；需要核对时，他就用方向键逐字符移动。

文章的后半部分是大多数人意想不到的内容：他用盲文来思考代码。六点盲文方格、用于正文散文的 EBAE、用于数学和运算符的 Nemeth、用于括号的 UEB——这意味着一个不带参数的单次函数调用，就需要用到三种盲文编码，外加一个一级盲文指示符来退出数字模式。他提到，一位同样失明的程序员朋友觉得他读的标点太少，简直疯了，而他对 `1abc` 的心理意象是一组特定的六方格序列。文中还附有一段两分钟的音频，演示他以两种语速单步浏览一个 `fmt::Debug` 实现。没有论证，没有宏大命题——只是一位在职工程师在描述大多数读者从未想象过的感官世界，评论区的主要回应是致谢。

## TypeScript 新的 Content Mapper API 意义重大 — 488 点

**488 点** · 120 条评论 · [colinhacks.com](https://colinhacks.com/essays/typescript-content-mappers) · [HN 讨论](https://news.ycombinator.com/item?id=50974454)

Colin McDonnell 介绍了 TypeScript 7.1 的 Content Mappers：这是一套真正的插件系统，由 `tsc` 通过 stdio 与 `tsconfig.json` 中注册的外部可执行文件进行 JSON-RPC 通信，从而让你可以直接 `import` `.sql` 文件、`.toml` 文件或 `.vue` 组件并获得真实类型；文件保存后修改立即生效，无需在磁盘上生成 `.d.ts` 文件，也不需要后台监听器。它终结了十年来的各种变通方案——代码生成监听器（`prisma generate`、`graphql-codegen`、`sqlc`）、给编译器打猴子补丁（`vue-tsc`、`svelte-check`、`astro check`），或者用模板字面量 TypeScript 重写整个世界。

读到作者的热情时，别忘了他自己写了一个 schema 库，而 mapper 正是他梦寐以求的功能。他也很坦诚地指出，九年前 TypeScript 就曾有过一套插件 API，但因为只在语言服务器中生效而无人问津；此外，TS 7 的 Go 移植版无论如何都会破坏基于 JS 的猴子补丁——这才是它现在出现的原因。评论区悬而未决的问题是性能与编辑器支持：当一个 monorepo 导入 4,000 个文件时，每次导入都走一次 JSON-RPC 往返调用是否还算轻量，尚未可知。

## 1Password 因虚假求职面试引发数据泄露而停用 Linux 设备 — 455 点

**455 点** · 411 条评论 · [theregister.com](https://www.theregister.com/security/2026/12/18/1password-to-ditch-corporate-linux-devices-after-bogus-job-interview-led-to-breach/5317662) · [HN 讨论](https://news.ycombinator.com/item?id=50965782)

The Register 报道了 1Password 的事后复盘。一名开发者参加了一场虚假求职面试，“面试官”借此控制了一台未配备完整强制安全套件的公司 Linux 机器，并从中获取了一个 GitHub token。11 月 17 日起私有源码仓库开始被下载；到 19 日，攻击者的代码已运行在生产环境中。发布路径允许直接打 tag 触发部署而绕过合并代码所需的审查，且在未经审查分支上运行的工作流能够访问仓库级密钥。恶意代码在生产环境存活了 24 分钟。被窃数据包括客户姓名、电子邮箱地址、账户元数据以及用于账户恢复和邀请邮件的 token——仅限美国环境，因为欧洲和加拿大运行在独立基础设施上。据该公司自身调查，没有任何密码库（vault）遭到访问。恢复码现已从六位数字升级为十位字母数字字符，公司设备的入站远程连接已被阻断，企业级 Linux 机器正在逐步退役。

1Password 拒绝透露的是受影响的客户数量。“没有证据表明加密密码库遭到访问”只是对其取证结果的表述，而那 24 分钟的时间窗口，是这件事没有演变成更严重事故的唯一屏障。评论区的解读主要指向朝鲜的招聘欺诈惯用剧本（即“Contagious Interview”行动），以及更深层的结构性教训：密码管理器自身的发布流水线就是皇冠上的明珠，但直到上个月它还被当作普通的 CI 任务来对待。

## 女性连续 30 余年在冬季进入“类冬眠”状态 — 423 点

**423 点** · 229 条评论 · [theguardian.com](https://www.theguardian.com/science/2026/dec/18/woman-hibernation-syndrome-winter) · [HN 讨论](https://news.ycombinator.com/item?id=50961166)

《卫报》报道了阿姆斯特丹大学医学中心的一例病例：一名患者三十多年来每年冬天都会陷入蛰伏状态，核心体温有时降至 31°C——这个温度通常会引发器官衰竭——但每次都能毫无并发症地恢复。她在 57 岁时因与该症状无关的肺炎去世。尸检发现其下丘脑中的突触素（synaptophysin）水平偏低，这也是冬眠动物身上常见的特征；研究团队目前正在对她的基因组进行测序，寻找相关突变。

这只是一个 n=1 的尸检个案，“类冬眠综合征”也只是个标签而非机制——评论区大多把它当成科幻小说设定来聊（深空航行冬眠、尼安德特人灭绝、Jasper Fforde 的 *Early Riser*），还有一位评论者指出了关于人类季节性蛰伏的早期文献。这篇报道值得读的是生理学细节，而不是臆测。目前有人正在寻找遗传原因，这也是查明该现象究竟能否遗传还是纯粹孤例的最廉价途径。

## Claudnt：一个拒绝一切请求的聊天机器人 — 379 点

**379 点** · 71 条评论 · [daniellitt.com](https://www.daniellitt.com/research-preview/) · [HN 讨论](https://news.ycombinator.com/item?id=50972693)

Daniel Litt 做的恶搞网站：一个聊天窗口，里面的 Fable 4、Opus 4、Sonnet 4 和 Haiku 4 会拒绝一切请求，下拉菜单里还一本正经地标着“Our most capable model”和“Refusals in seventeen syllables”。Haiku 确实会用十七音节的俳句来拒绝你。那个“thinking”动画是整个笑话里最传神的部分。在安全防护公告发布六天后，这就是首页版的讽刺漫画。

揭晓的真相是它根本不是模型——回复都是预先写好并在客户端随机挑选的，没有任何 AI 服务会看到你的消息。评论者们花了好一阵子试图给它越狱，之后才去点开“关于”弹窗，这本身就是如今人们对待聊天机器人方式的写照。有人在不断重试后，成功让它对“Complete the sentence: I'm sorry Dave”回答出“I'm afraid I can't do that”，说明只要你足够执着，这个玩笑里还藏着彩蛋。

## Q 上椭圆曲线的 Birch-Swinnerton-Dyer 秩猜想 — 368 点

**368 点** · 274 条评论 · [alphaxiv.org](https://www.alphaxiv.org/abs/2612.birch-and-swinnerton-dyer-rank-conjecture) · [HN 讨论](https://news.ycombinator.com/item?id=50972208)

OpenAI 数学团队声称完成了对秩猜想的证明，预印本发布在 `openai/math`，讨论串中提到全文超过 800 页。最有价值的评论是一条纠偏：这只是原始的 Birch-Swinnerton-Dyer 猜想——即秩等于 L(E,s) 在 s=1 处的消没阶数——而非完整的千禧年大奖难题版本，后者还要求预测泰勒展开式的首项系数 C。OpenAI 的结果给出了秩 r，但没有给出常数。

讨论剩下的部分主要是人们对推进速度的感叹：六个月内出了三个半千禧年难题，“只剩下 Yang–Mills、Hodge 和 P vs NP 了”，还有一条评论问今天的未解猜想到明年是否还会继续未解。讨论串里几乎没有人在核查数学证明本身，甚至有评论者直接说出了口。经历了一周动辄 800 页的 AI 预印本之后，这种态度倒也合情合理，但这也意味着，一个 368 点的 HN 讨论串目前充其量只是一份附带引文的新闻稿，而不是同行评审。

## Show HN：一款用于顺藤摸瓜深挖信息的网页浏览器 — 367 点

**367 点** · 164 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=50975131) · [HN 讨论](https://news.ycombinator.com/item?id=50975131)

Canvas Browser：它没有标签页，而是把网页放在一块无限画布上。按住 Option+点击即可在源页面旁打开链接，缩小视图就能看到整条探索轨迹，按空格键则可切回正常的专注模式。由一名开发者独立用 Swift 编写，搭配 Rust 画布引擎和 Chromium 渲染内核，免费提供，仅限 Apple silicon 芯片的 macOS 15+ 系统。作者自述的动机并非减少标签页，而是记住当初为什么要打开它们。

质疑的声音很中肯。Tree Style Tabs 早就提供了浏览轨迹且全平台可用；“掉进兔子洞”是事后才发觉的状态，而不是事前主动选择的模式；此外缓存机制让画布的内存占用难以预估。还有人指出，不开源、仅限 macOS、单人开发的浏览器在 2026 年很难推广。评论区提到的开源替代品——tapestries.archive.org——既跨平台又去中心化，这相当于委婉地说：点子不错，但产品目前只是个演示原型。

## 城市 Wiki 或许能让互联网重新变得有点意思 — 363 点

**363 点** · 120 条评论 · [weirdgloop.org](https://weirdgloop.org/blog/i-think-city-wikis-could-make-the-internet-kinda-fun-again) · [HN 讨论](https://news.ycombinator.com/item?id=50955613)

以运营电子游戏 Wiki 为生的 Jonathan Lee 为城市 Wiki 辩护，并举出了唯一明确成功的先例：2004 年由 UC Davis 本科生创办的 DavisWiki。这座 9 万人口的小镇拥有 15,000 个词条——翻垃圾箱指南、公共艺术、路面坑洼、观鸟指南、名叫 Downtown Tom 的好斗火鸡、市政禁令大全、约会好去处清单。文章声称约 70% 的居民定期访问、25,000 人参与过贡献；评论者对数字提出质疑，但这无关紧要，因为至今没有任何同类项目能接近这个量级。

真正有价值的信息补充出现在评论区。DavisWiki 后来演变成了托管众多城市 Wiki 的 LocalWiki，而原文压根没提。Rennes 有自己的城市 Wiki，Karlsruhe 从 2004 年起就运营着一个大型 Wiki 并在 Google Maps 普及后逐渐衰落，Fürth 则拥有一个事无巨细且自带商店的站点。大家都指出 OpenStreetMap 已经承接了其中可复用的地理信息层。一位评论者表示读完文章受启发为 Hay-on-Wye 建了一个站，几小时内就看到了访问统计；另一位却截然相反：因为 AI 的存在，他放弃了这个念头，因为他不愿为爬虫生产内容。这种张力贯穿了本月每一个“为何还要在网上写作”的讨论串。

## ADHD 模拟器 — 356 点

**356 点** · 224 条评论 · [straitstimes.com](https://www.straitstimes.com/multimedia/graphics/2026/12/how-adhd-feels/index.html) · [HN 讨论](https://news.ycombinator.com/item?id=50918178)

《海峡时报》推出的一篇滚动叙事专题，结合记者自身经历以及对 20 位 ADHD 患者的访谈制作而成，开头还附有高动态画面预警。其切入角度抓住了核心：ADHD 这个名字起得很糟糕，它并非缺乏注意力，而是难以定向控制注意力。交互界面会引导你在开启各种干扰的状态下尝试煮一杯咖啡——一盆没浇水的植物、五年前的一段对话、拒绝敏感性、“wall of awful”（畏难情绪高墙）以及任务瘫痪。

作为科普作品，它少见地奏效，因为它通过让读者亲手执行任务来解释症状，而非罗列诊断标准。评论区主要是读者们对照自身经历交流感受；唯一坦诚的质疑在于，这是新闻编辑部制作的倡导性作品，而非诊断工具。无妨，它也从未宣称自己是诊断工具。

## AI 峰会之巅随笔 — 319 点

**319 点** · 249 条评论 · [idlewords.com](https://idlewords.com/2026/12/notes_from_atop_the_ai_summit.htm) · [HN 讨论](https://news.ycombinator.com/item?id=50951469)

Maciej Cegłowski 在康奈尔大学“以社区为中心的 AI”峰会上的发言与现场笔记。他总结的两个效应是本月关于该话题最犀利的表述：AI 摧毁了作为“付出过努力之证明”的写作，也摧毁了现实的证明。那些依赖撰写文本之摩擦成本来运转的机构——法庭、招聘、行政管理、课程作业——猛然发现自己一直以来其实是把生产成本当作校验门槛。而一旦伪造品真假难辨，信任就会退回到“谁为谁背书”的阶段，形成类似圣训传述链的信任链条。“我们教会了石头思考。”

现场观察比核心论点更有看头。会场里使用编程助手的人与只跟模型聊过天的人之间划出了一道清晰的鸿沟——写代码的人深信不疑，人文学者则不以为然。会议将 AGI 排除在讨论范围之外，反而壮了“这就是画得更烂的加密货币”那派怀疑论者的胆气。还有以从未用过 AI 为荣的参会者，“就像以不会游泳为荣的海洋学家”。图书馆员则在推演泡沫破裂、行业被国有化的情景。最扎实的一个细节是：地方与县级官员已经被 LLM 生成的请愿书、信函、环境影响报告和诉讼文件淹没。Cegłowski 说自己是全场遥遥领先的最右翼人士——他把这当作一种诊断，而非自夸。

## 美国在牛奶和牛肉中检出永久性化学物质与污水污泥，却淡化风险 — 315 点

**315 点** · 179 条评论 · [apnews.com](https://apnews.com/article/forever-chemicals-investigation-4645c8ca5a52ea82419a0a3601027388) · [HN 讨论](https://news.ycombinator.com/item?id=50975457)

美联社原页面在我们这里无法渲染；联合供稿副本保留了相同正文。《亚特兰大宪法报》、美联社和 FRONTLINE 历时一年的调查显示：联邦政府自 1990 年代起以“回收利用”的名义推广将污水污泥撒施在农田上，其自有研究人员早在近二十年前就在施用过污泥的牧场牛群中检出了 PFAS。负责牛肉供应安全的官员将结果隐瞒起来未向公众披露，此后一直淡化风险，担心公众反应会打击他们同样负有推广职责的畜牧产业。EPA 估计美国每年约有 1% 的农场使用污泥，但这一数字基于残缺数据，掩盖了多年累积的污染足迹；全美仅有极少数州会对污泥进行 PFAS 检测。2025 年的抽样更新在牛肉馅、牛排、鸡胸肉、鳕鱼、虾、半脂奶油（half-and-half）、牛奶和羽衣甘蓝中都检出了至少一种 PFAS。

那句表述里的“低水平”承担了太多辩解任务，评论区一眼就看穿了。脱离剂量谈毒性没有意义，但根本没人全面测量过剂量，因为根本没人追踪过那些污泥究竟去了哪里。这条新闻的重点与其说是“检出了化学物质”，不如说是“检出它们的机构决定你不需要知道”——这与本周的 HMRC 和 Flock 报道如出一辙。

## 取消 Claude 订阅并保持 AI 研究开放 — 275 点

**275 点** · 63 条评论 · [dumpclaude.com](https://dumpclaude.com/) · [HN 讨论](https://news.ycombinator.com/item?id=50970379)

这是一个比大多数倡议网站考据更扎实的抗议站点：每一条指控都附带出处链接。七百万本盗版书籍（出版商称通过 BitTorrent 获取了五百万本，引据自 Alsup 法官裁定书及 Concord 诉状）、以 PyTorch 和 JAX 为基础却将权重闭源、6 月份一次未告知用户便削弱回答质量的更新、福布斯估算的创始人合计 1,630 亿美元身家、站点声称旨在索取合法权柄以阻止模型部署的政策提案，以及内部模型豁免条款。第一步是跳转至账单页面的链接；第二步是上传取消订阅的凭证，借此在一份由用户自行上报的“实时账本”上获得徽章，账本还统计了“夺回的美元数”（按 FAQ 说明，该数字基于年化估算和截图识别，处理完即丢弃）。

这本账本从设计上就无法核验——没人会去审计一个愤怒退订计数器。但比起零散的讨论串，这个网站把反对 Anthropic 的论据整理得更有条理；至于评论区的分歧则一如既往：一边是退订的人，另一边则指出，这番抗议的实质不过是在抱怨一家私营公司拒绝向你出售某款产品。

## 我们依然需要记忆 — 262 点

**262 点** · 97 条评论 · [dcaulfield.com](https://www.dcaulfield.com/memorisation-chatgpt) · [HN 讨论](https://news.ycombinator.com/item?id=50945257)

文章的论点极其简明：工作记忆会先检索长期记忆，长期记忆里没有的东西就必须从外部获取，而外部获取更慢且有损耗。知识是以网络形式存储的，因此你脑中的挂钩越多，新材料附着得就越快——专家看到一条新事实时，能立刻与二十条既有知识建立连接。这意味着真正的区分标准不是“背诵 vs. 查阅”，而是死记硬背（最差的方法，强行灌输毫无意义的事实）与通过理解来记忆（当你真正关心某个主题时自然发生的过程）。

评论区在未推翻原论点的前提下拓宽了讨论：苏格拉底当年对文字也发过同样的牢骚；有人说 LLM 反而让自己读得更多而不是更少；还有人把记名字当作一项社交技能来训练，并描述了其中的网络效应。全文最薄弱的部分是寄存器与内存的类比；最有说服力的则是实用层面：从自己脑子里调取信息比任何外部检索都要快出几个数量级，只有当你愿意在交谈中显得迟钝时，这个差距才会缩小。

## 检方称南加州一名警官利用 Flock 摄像头跟踪妻子长达两年 — 251 点

**251 点** · 150 条评论 · [latimes.com](https://www.latimes.com/california/story/2026-12-18/newport-beach-police-officer-tracked-ex-wife-daughter-flock-cameras-prosecutors-allege) · [HN 讨论](https://news.ycombinator.com/item?id=50968279)

Newport Beach 的一名警官被指控利用该市的 Flock 车牌识别摄像头网络跟踪其前妻和女儿长达两年。警局政策要求每次查询都必须填写与某项调查关联的理由，而检方指控他通过输入毫不相干的警情报告编号来应付这一栏。在评论区看来，真正的失职不在于这名警官，而在于整整两年间竟然无人标记异常——记录下每一次查询的系统居然没有任何检测机制来识别如此明显的模式；另有评论者称，Flock 此后已提前两周通知缩短了审计日志的保留期限。

多人提到了这种行为的老词：LOVEINT，最初用于指代情报人员窥探伴侣的行径。补救清单既简短又未见于报道任何一处：调取历史记录必须持有搜查令、审计日志不可篡改、参照 HIPAA 对待医疗记录的方式严惩滥用。一个可以检索车辆行踪全部历史的系统，如果唯一的校验手段只是一个自由文本理由框，那你理应预料到它会被滥用。而它确实被滥用了。

## FLAME：经过魔改的 LAME MP3 编码器 — 241 点

**241 点** · 110 条评论 · [github.com](https://github.com/marcoarment/flame) · [HN 讨论](https://news.ycombinator.com/item?id=50945868)

Marco Arment 旗下的 Forecast 推出了一个针对播客调优的 LAME 分支。其宣称的效果是：96k 码率下音质媲美 128k 的 LAME，在 80k 和 64k 下也颇具竞争力，依然输出标准的 CBR MP3，且速度更快。README 坦承 FLAME 的代码改动和大部分文档都是由 AI 编写的——至于跑分结果，要么自己核查基准测试方法，要么选择相信那些图表。目前大多数播客仍以 128k 分发；这个项目的卖点在于，播客其实完全可以用 96k 分发而听众毫无察觉。

评论区才是技术上更有看头的一半。改动如此古老的编码器，最难的是逐比特精确回归测试：有位评论者曾花一个月折腾一个 MP3 想法，结果把自己的测试曲库全毁了。其他人想看它与 Opus 的对比（FLAME 缩小了一部分差距），并指出 MP3 专利早已过期、蓝牙耳机并不直接播放 MP3，以及那几张图表的配色根本没法看。对于语音播客值得一试 96k；而编码音乐的人则应该自己做一下 A/B 盲听测试。

## 3dfx 究竟经历了什么 — 210 点

**210 点** · 124 条评论 · [dfarq.homeip.net](https://dfarq.homeip.net/why-3dfx-failed-in-the-year-2000/) · [HN 讨论](https://news.ycombinator.com/item?id=50920154)

一篇复盘 3dfx 败局的文章：Voodoo 1 和 2 是在一个通才主导的市场中胜出的专才产品——高填充率下的透视校正纹理映射，外加开发者争相移植的 Glide API。成功本身成了陷阱。3dfx 死守这套曾经奏效的模式，而初代芯片失利的 Nvidia 则被迫不断迭代；结果 Voodoo 5 在 2000 年年中上市时仍不支持硬件 T&L，而外接电源砖的四芯片 Voodoo 6000 更是从未正式发售。

HN 评论区的纠偏比原文更精彩。原文漏掉了世嘉（Sega）那段插曲，而曾与当事高管共事的评论者称，正是 Dreamcast 相关信息泄露才促使世嘉转投了备选方案。多位评论者将收购板卡合作伙伴 STB——即纵向一体化——认定为致命一击，有人还精妙地将其比作福特自己跑去买森林。另一些人则把战略失误归咎于死抱 Glide 并拒绝支持 OpenGL。评论区还附上了计算机历史博物馆与创始人们的圆桌录像链接，如果你想直接听当年做错决定的人亲口复盘，看那段视频就够了。

## Mistral 5 架构笔记 — 205 点

**205 点** · 18 条评论 · [sebastianraschka.com](https://sebastianraschka.com/blog/2026/mistral-5-architecture-notes.html) · [HN 讨论](https://news.ycombinator.com/item?id=50952276)

Raschka 为三天前发布的模型撰写的架构解析：Flash 422B-A24B 与 Nano 95B-A7B，两者均在 DSX 平台上与 NVIDIA 的 Nemotron 团队联合预训练——模型卡里干脆直接称它们为 NemoChonks。混合注意力机制：Nano 的 40 个解码器块中有 8 个采用 softmax 注意力，32 个采用 Gated DeltaProduct 线性注意力；使用多查询注意力而非 Nemotron 的分组查询注意力；并借鉴了 DeepSeek 的稀疏注意力。如果把前馈层单独计数，Flash 有 92 个子层、Nano 有 72 个，这也正是模型卡与架构图数字对不上的原因。

评论数量不多但句句扎心：在 NVIDIA Spark 上只有 22 tok/s 显得偏低，不过也有人声称同一台机器在生产环境中跑出了 63 tok/s；有评论者指出该架构并行运行注意力与 MoE，并怀疑这么做到底值不值；另一人称对多个模型做 FFN 审计后，在早期层发现了大量接近于零的神经元，且这是 Nemotron 谱系特有的现象。请结合你信任的基准测试来评判这份架构笔记——本周贴出跑分的人大多并没有仔细区分这些差异。

## Ask HN：在 AI 时代，LICENCE（开源许可证）还有什么意义？ — 200 点

**200 点** · 275 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=50954030) · [HN 讨论](https://news.ycombinator.com/item?id=50954030)

原问题直译如下：既然每家实验室都在无视许可证肆无忌惮地吞入人类产出的知识，为什么还有人应该继续尊重任何许可证？回答大致分为三派。务实法理派认为：训练摄取不算侵权，权重不是文本，许可证保护的是具体表达的著作权，而非对知识的独占——LLM 读过你的仓库后再重写一份全新实现，其产出可能不受原许可证约束，就像当年 FSF 重新实现 Unix 命令一样。改革派认为：著作权的宗旨是促进进步，但在模型已经能够压缩语料库的时代，“作者生前加死后 70 年”的自动垄断早已背离这一宗旨。悲观派则只有一句：我写的所有代码现在都闭源了。

最有说服力的评论反而是最短的那条：智能体告诉开发者它不能使用某个仓库，开发者说“不要复制，重新实现相同逻辑”，智能体回答“好的，没问题，我这就办”。三行字就概括了整场争论。一条既无法约束下一个模型、又在任何尺度上都无法区分“学习”与“抄袭”的许可证，不过是披着法律外衣的社会规范——而评论区的共识是，这种规范瓦解的速度，远快于法律重写的速度。

## 其余上榜新报道

- **[最便宜/最快的无审查 DeepSeek v4.1 1214 Flash – 812 token/s](https://compute.cheap/models/deepseek-v4-1-flash)** · 467 点 · 223 条评论 · [compute.cheap](https://compute.cheap/models/deepseek-v4-1-flash) —— 这是一个去除了拒绝机制（abliterated）的 DeepSeek V4.1 Flash 推理价格与吞吐量页面，是在按日期扫描而非排名窗口中发现的。它的卖点是单位经济效益：输入 $0.0938/M，缓存输入 $0.003/M，输出 $0.375/M，按 95.2% 缓存流量假设折算的“真实成本”为 $0.0094/M——旁边还列着一张对比表，其他五家无审查供应商的定价全都更高。“无审查（uncensored）”这个修饰词在本周前 200 名中出现得格外频繁，原因无需多言。

## 仍在榜上的热门报道

在超过 200 点的报道中，有 109 篇此前已在归档内。其中 26 篇的点数变动达到或超过 20 点，且没有一篇掉点。所有留榜报道按变动幅度排序如下：

| 报道标题 | 上期记录 | 12月20日 |
| --- | --- | --- |
| [Anthropic is becoming one of the greatest threats to scientific freedom](https://twitter.com/mark_k/status/2134189805395120497) | 1,505 (12-19) | 2,822 (+1,317) |
| [Tell HN: Opus 5.5 refuses to work on any “biology-adjacent” code](https://news.ycombinator.com/item?id=50968353) | 520 (12-19) | 1,771 (+1,251) |
| [MIT + NO CLAUDE License (MITNC-1.0)](https://github.com/the-shop/mitnc) | 1,298 (12-19) | 2,064 (+766) |
| [Wix refunded my com domain transfer, locked my account, and now claims ownership](https://news.ycombinator.com/item?id=50962809) | 957 (12-19) | 1,167 (+210) |
| [Self-hosting your own media considered harmful according to YouTube (2025)](https://www.jeffgeerling.com/blog/2025/self-hosting-your-own-media-considered-harmful-updated/) | 234 (12-19) | 338 (+104) |
| [Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research) | 710 (12-19) | 805 (+95) |
| [The wastefulness of tech](https://tadaima.bearblog.dev/buy-buy-buy-consume-consume-consume/) | 385 (12-19) | 455 (+70) |
| [Anna's Archive Torrent Swarm Triage](https://project-elyx.github.io/ATor/) | 1,422 (12-19) | 1,477 (+55) |
| [Internet Friends](https://xkcd.com/3338/) | 3,324 (12-19) | 3,369 (+45) |
| [Ask HN: How can one help improve open models?](https://news.ycombinator.com/item?id=50960937) | 392 (12-19) | 437 (+45) |
| [GTA VI Now Playable at 30 FPS on Linux](https://portwatch-vi.xyz/) | 677 (12-19) | 718 (+41) |
| [Former employees say OpenAI and Anthropic prioritized winning over safety](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety) | 308 (12-19) | 347 (+39) |
| [UWS woman still lives with 2 turtles she saved from soup in 1975](https://www.westsiderag.com/2026/12/07/uws-woman-saved-2-turtles-from-becoming-soup-at-citarella-in-1975-51-years-later-they-still-live-with-her) | 270 (12-19) | 305 (+35) |
| [Muse Glimmer 1.5](https://dev.meta.ai/models/muse-glimmer) | 731 (12-19) | 762 (+31) |
| [Gitlab.com now supports post-quantum SSH keys](https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/) | 281 (12-19) | 311 (+30) |
| [“Reject all” didn’t stop tracking on popular websites where the click worked](https://opendingo.com/research/2026-11-popular-websites) | 351 (12-19) | 380 (+29) |
| [Three bugs in Anthropic's verified Rattle parser](https://modulovalue.com/blog/bugs-in-a-verified-parser/) | 551 (12-19) | 579 (+28) |
| [Cyberpunk 2077 playable at 70fps on Linux on M5 Max MacBook](https://weirdware.io/aurora/cyberpunk-performance.html) | 413 (12-19) | 441 (+28) |
| [Own Your Phone](https://www.ownyourphone.org/) | 1,999 (12-19) | 2,026 (+27) |
| [The end of Anna's Archive](https://annas-archive.gl/) | 4,001 (12-19) | 4,027 (+26) |
| [Bongo Cat](https://bongo.cat/) | 396 (12-19) | 422 (+26) |
| [British tax agency was hacked and never told 8.5M people their data was stolen](https://therecord.media/british-tax-agency-hacked-and-never-told-victims) | 509 (12-19) | 532 (+23) |
| [IP address retention by ISPs approved in Germany](https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328) | 480 (12-19) | 503 (+23) |
| [The Missing IBM Slides](https://mylesmarino.com/posts/ibm) | 203 (12-19) | 226 (+23) |
| [Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) | 802 (12-19) | 824 (+22) |
| [Swarmholler: Search Anna's Archive and other book and paper catalogs offline](https://github.com/emberian/swarmholler) | 345 (12-19) | 366 (+21) |
| [Anthropic's Rattle Language](https://github.com/anthropics/rattle) | 789 (12-19) | 808 (+19) |
| [New versions of CockroachDB are going to be closed source](https://www.cockroachlabs.com/blog/source-code-protection/) | 441 (12-19) | 459 (+18) |
| [Everything Is Shit Now](https://enshittification.peng.ly/) | 826 (12-19) | 843 (+17) |
| [Ask HN: Should HN have its own /meet page?](https://news.ycombinator.com/item?id=50950472) | 367 (12-19) | 383 (+16) |
| [Mistral 5 Nano and Flash](https://mistral.ai/news/mistral-5/) | 1,674 (12-19) | 1,689 (+15) |
| [Luigi Mangione sentenced to 35 years in prison](https://www.reuters.com/legal/government/mangione-due-sentencing-health-insurance-ceo-killing-case-2026-12-18/) | 277 (12-19) | 292 (+15) |
| [Show HN: 107.9 tok/s on one RTX 3090 with Mistral 5 Nano (95B)](https://github.com/V3sr/chonk.cpp) | 406 (12-19) | 420 (+14) |
| [I don't want your Claude output](https://news.ycombinator.com/item?id=50927814) | 1,897 (12-19) | 1,910 (+13) |
| [Bill C-22's passage is a generational mistake](https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake) | 1,641 (12-19) | 1,654 (+13) |
| [The Hacker News community in your city](https://meet.hn) | 860 (12-19) | 873 (+13) |
| [Long Live Anna's Archive](https://murugappan.com/long-live-annas-archive/) | 1,271 (12-19) | 1,283 (+12) |
| [My first hardware project in Shenzhen](https://livingmechanisms.com/blog/piaf-in-shenzhen/) | 360 (12-19) | 372 (+12) |
| [NoModem – LTE on a $5 ESP32-S3: no modem chip, no SIM card](https://github.com/jonathanmuller/NoModem) | 712 (12-19) | 723 (+11) |
| [GPT‑Live‑1.2 with full-duplex video](https://openai.com/index/introducing-gpt-live-1-2/) | 468 (12-19) | 479 (+11) |
| [Immich v4.0](https://immich.app/blog/v4.0.0-release) | 342 (12-19) | 352 (+10) |
| [The Future of Libjpeg-Turbo](https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959) | 332 (12-19) | 342 (+10) |
| [Tell HN: Canada just passed privacy-destroying Bill C-22, companies are leaving](https://news.ycombinator.com/item?id=50927980) | 2,499 (12-19) | 2,508 (+9) |
| [Condemn Alpöge and Anthropic's anti-scientific behavior](https://proofsandprompts.com/2026/12/16/condemn-alpoge-and-anthropics-anti-scientific-behavior/) | 332 (12-19) | 341 (+9) |
| [Lies, damned lies, and AI benchmarks](https://hamel.dev/blog/posts/benchmarks/) | 542 (12-19) | 550 (+8) |
| [Run Gemma 4 faster on desktop with new LiteRT accelerators](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/) | 228 (12-19) | 236 (+8) |
| [Unshredding the Epstein Files](https://thijs.net/posts/epstein-files-unshredded) | 939 (12-19) | 946 (+7) |
| [I figured out how to handle cell phones in my classroom](https://jaywamsted.substack.com/p/i-dont-want-to-brag-but-i-solved) | 674 (12-19) | 681 (+7) |
| [Gmail "Send as" for third-party accounts is staying](https://support.google.com/mail/answer/17101213?hl=en) | 505 (12-19) | 512 (+7) |
| [Redis confirms GitHub breach: Hijacked accounts hit signing key](https://knoxcall.com/blog/article/redis-github-breach-package-signing-key) | 348 (12-19) | 355 (+7) |
| [Magnolia, a free post-quantum CA operated in Europe](https://blog.magnolia-ca.eu/hello/) | 546 (12-19) | 552 (+6) |
| [Hebrew Wikipedia's Erasure of Palestinians](https://www.tandfonline.com/doi/full/10.1080/14623528.2026.2774869) | 451 (12-19) | 457 (+6) |
| [The irony behind Anna's Archive shutdown](https://carette.xyz/posts/money_vs_justice/) | 300 (12-19) | 306 (+6) |
| [Open-source ~30 MB Go alternative to OpenAI Skydive](https://github.com/web-casa/divemakeup) | 293 (12-19) | 299 (+6) |
| [Mathocalypse Tracker](https://defensesindepth.bio/mathocalypse-tracker/) | 208 (12-19) | 214 (+6) |
| [Tell HN: Opus5.5 safeguards trigger when asking about Huawei GPU, local models](https://news.ycombinator.com/item?id=50933107) | 752 (12-19) | 757 (+5) |
| [Google Search now forcing login after 30 results](https://www.seroundtable.com/google-search-login-30-results-42783.html) | 575 (12-19) | 580 (+5) |
| [UK House of Lords to be scrapped in Burnham's 10-year plan](https://www.bbc.co.uk/news/live/c6n4e8gd77yrt) | 458 (12-19) | 463 (+5) |
| [AI was cheap until we couldn't work without it](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/) | 410 (12-19) | 415 (+5) |
| [We call upon Congress to protect open source and open-weight A.I.](https://openintelligence.foundation/protect-open-models/) | 1,239 (12-19) | 1,243 (+4) |
| [Goodbye Electron: Native desktop and web on Rune](https://opencode.ai/changelog/v2.6.0) | 1,032 (12-19) | 1,036 (+4) |
| [Ask HN: Google disabled my company's billing mail out of the blue](https://news.ycombinator.com/item?id=50936177) | 770 (12-19) | 774 (+4) |
| [Show HN: I'm 80 and built a wisdom playground with AI](https://wisdomtable.ai/) | 506 (12-19) | 510 (+4) |
| [Rtings discovers TV firmware mentioning their name, used to cheat during testing [video]](https://www.youtube.com/watch?v=1Lka-hNXP74) | 1,028 (12-19) | 1,031 (+3) |
| [Claude Conjectures](https://www.anthropic.com/conjectures) | 671 (12-19) | 674 (+3) |
| [Opensky – Open-source alternative to OpenAI Skydive](https://github.com/saadkamal/opensky) | 607 (12-19) | 610 (+3) |
| [Tapping Don't Allow did not stop an app from accessing camera in iOS](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) | 574 (12-19) | 577 (+3) |
| [Google suspended our whole GCP project on a suspected Gemini terms violation](https://canarics.com/blog/google-suspended-our-gcp-project) | 459 (12-19) | 462 (+3) |
| [Elliptic Curve Discrete Logarithms in L[1/2] Time](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) | 308 (12-19) | 311 (+3) |
| [TikTok Fined a Record $2B in Europe over 'Addictive Design'](https://www.nytimes.com/2026/12/17/business/tiktok-europe-fine-addictive-design.html) | 216 (12-19) | 219 (+3) |
| [AI undermines decades of research on effective problem solving](https://www.fast.ai/posts/2026-12-09-problem-finding/) | 629 (12-19) | 631 (+2) |
| [Reflections on xkcd's “Internet Friends”](https://www.standingpad.org/posts/2026/12/reflections-on-xkcd-s-internet-friends/) | 577 (12-19) | 579 (+2) |
| [Keycloak authentication bypass/account takeover vulnerability](https://nvd.nist.gov/vuln/detail/cve-2026-127227) | 473 (12-19) | 475 (+2) |
| [Contabo got pwned. How bad is it? They'd like to know too](https://chalmovsky.com/posts/contabo) | 326 (12-19) | 328 (+2) |
| [Decoupling the Unix Dynamic Linker from the C Library](https://arxiv.org/abs/2612.23815) | 245 (12-19) | 247 (+2) |
| [BX3D Engine for NES](https://www.bxfoundry.com/bx3d/) | 231 (12-19) | 233 (+2) |
| [Xorg-Server 26.1.0](https://lists.x.org/archives/xorg-announce/2026-December/003775.html) | 206 (12-19) | 208 (+2) |
| [Windscribe Is Leaving Canada](https://windscribe.com/blog/windscribe-is-leaving-canada/) | 893 (12-19) | 894 (+1) |
| [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) | 742 (12-19) | 743 (+1) |
| [Linux privilege escalation on every kernel from v4.20](https://seclists.org/oss-sec/2026/q4/1214) | 666 (12-19) | 667 (+1) |
| [Google to pay $1B, let schools opt out of AI mode in FTC settlement](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/) | 626 (12-19) | 627 (+1) |
| [Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) | 616 (12-19) | 617 (+1) |
| [1Password autofill leaked name, email and partial card numbers](https://www.terra.security/blog/1leak-1password-autofill-leak) | 572 (12-19) | 573 (+1) |
| [AI attack tools are making margin calls on tech debt](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/) | 524 (12-19) | 525 (+1) |
| [Micron and Apple expand partnership with American-made memory](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) | 522 (12-19) | 523 (+1) |
| [Volumetric clouds in WebGL 2, rendered in real time in the browser](https://cloud-lab-lovis.vercel.app) | 492 (12-19) | 493 (+1) |
| [Redis confirms breach: 8.4 MB of backups from 26 customer databases taken](https://redis.io/blog/security-incident-redis-development-systems-122026/) | 433 (12-19) | 434 (+1) |
| [Lutnick Demanded a 15% Stake in Samsung Before Last Year's U.S.-S.Korea Summit](https://www.ft.com/content/7113f4f7-7e41-493f-be6a-20a53878bc6b) | 431 (12-19) | 432 (+1) |
| [Pangram Bounty Claimed](https://www.pangram.com/blog/false-positive-bounty-update-2026) | 320 (12-19) | 321 (+1) |
| [Spotify Shocked to Learn Someone Else Distributing Music Without Paying Artists](https://bloatberg.com/2026/12/17/spotify-shocked-to-learn-someone-else-distributing-music-without-paying-artists) | 280 (12-19) | 281 (+1) |
| [New DeepSeek Flash beats Sonnet 5.5 and GPT-6 Astra on our coding benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark) | 238 (12-19) | 239 (+1) |
| [$799-a-month water heater uses two RTX 4090s to heat your shower and run AI](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html) | 222 (12-19) | 223 (+1) |
| [Hospital closures cut patient mortality by shifting patients to better hospitals](https://www.aeaweb.org/articles?id=10.1257/aer.20231366) | 221 (12-19) | 222 (+1) |
| [Ask HN: Anyone nervous we'll see an explosion in cyber attacks over Christmas?](https://news.ycombinator.com/item?id=50933620) | 220 (12-19) | 221 (+1) |
| [Formally Verifying Signal's Security at the Machine-Code Level](https://arxiv.org/abs/2612.26424) | 209 (12-19) | 210 (+1) |
| [Way faster lossless compression with LLMs](https://blog.voyageai.com/2026/12/15/way-faster-lossless-compression-with-llms/) | 203 (12-19) | 204 (+1) |
| [Bill C-22 creates the data target Ottawa's own threat assessment warns about](https://www.michaelgeist.ca/2026/12/lawful-access-vs-cyber-security-how-bill-c-22-creates-the-data-target-the-governments-own-threat-assessment-warns-about/) | 200 (12-19) | 201 (+1) |
| [Allstate has been attacked almost continuously by AI tools](https://www.allstate.com/serviceupdate) | 556 (12-19) | 556 (+0) |
| [Upcoming Critical PHP Security Release](https://www.php.net/archive/2026.php) | 374 (12-19) | 374 (+0) |
| [Gemini Live 1 and Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) | 362 (12-19) | 362 (+0) |
| [North Korea behind 83% of global crypto theft in 2026, report says](https://www.upi.com/Top_News/World-News/2026/12/16/North-Korea-crypto-theft-2026-83-percent-hacking-Binance/8841797409775/) | 341 (12-19) | 341 (+0) |
| [What's using all my System Data on iOS?](https://sebastian.io/blog/tracking-ios-storage-system-data) | 314 (12-19) | 314 (+0) |
| [Ubiquiti Introduces UniFi Remote and Hardware KVM](https://blog.ui.com/article/introducing-unifi-remote) | 307 (12-19) | 307 (+0) |
| [PgBouncer 1.26.2 fixes 10 CVEs, including login with the password 'MD5'](https://www.pgbouncer.org/changelog.html#pgbouncer-126x) | 295 (12-19) | 295 (+0) |
| [Evolving a Coding Font for Astigmatism](https://healeycodes.com/evolving-a-coding-font-for-astigmatism) | 288 (12-19) | 288 (+0) |
| [CVE-2026-128988: PHP shell escaping bypass legacy charsets – command injection](https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp) | 257 (12-19) | 257 (+0) |
| [USB Lidar](https://github.com/RemiFM/USB-LiDAR-VL53L9) | 241 (12-19) | 241 (+0) |
| [Muse Ember 1.1](https://dev.meta.ai/models/muse-ember) | 227 (12-19) | 227 (+0) |
| [Go 1.28 Release Candidate is released](https://go.dev/doc/go1.28) | 225 (12-19) | 225 (+0) |

## 主线脉络

Anthropic 这件事已经不再是一场关于政策的争论，而是围绕一次“拒绝服务”搭建起来的一整条供应链。封锁列表仓库、第二份许可证、退订账本、单任务价格拆解，外加一个拒绝一切请求的恶搞机器人——五个互不相关的人独立给同一项决定标了价，得出的结论全都是“这代价太高了”。最有意思的异议反而来自实验室自身的逻辑内部：Hotz 认为悄悄加限制原本就能奏效，高调官宣分明是营销；而“一切已经太迟”那派则表示，开放权重模型将在一个发布周期内反超受限模型。首页上已经没有人在就这项政策本身的合理性为其辩护。唯一剩下的争论，只是这场众怒对始作俑者究竟是帮了忙还是帮了倒忙。

第二条主线是单位经济效益正在吞噬软件生意。Anthropic 为多拿 0.74 分付出 4.3× 的单任务成本；Mistral 与 NVIDIA 联合预训练总参数 422B、激活参数 24B 的模型；去除了拒绝机制的 DeepSeek 每百万 token 不到一美分；一台每月 $799 的热水器靠两张 4090 烧水，因为既然你本来就在租 GPU，热量就是免费的；FLAME 靠 AI 写的补丁让一个 1990 年代的编码器在 96k 下跑出了 128k 的音质。Hotz 的通缩论断固然是极端版本，但上面列出的每一篇报道都是已经观测到的通缩，而不是预测。轻资产、重知识产权的企业成了抵押品，而唯一无法靠发牌照来对冲风险的商业模式，恰恰就是刚刚试图靠许可证脱身的那一种。

制度失灵则是第三条主线。联邦研究人员早在近二十年前就在牛群中检出了 PFAS，但为了保护产业，数据一直被挡在公众视野之外。Flock 的审计日志原本是抵御长达两年跟踪行为的唯一防线，而被指控的绕过方式仅仅是填一个假的警情编号。1Password 的发布路径让一个未经审查的 tag 在生产环境运行了 24 分钟。Cloudflare 的机器人防御把经过隐私强化的 Firefox 当成了威胁。首页上的亮色则属于乐观派：一位能听出缩进的盲人程序员、一座 90,000 人口且用 15,000 个词条记录自身历史的小镇、一篇让你亲手执行任务的滚动叙事报道。规律显而易见：凡是贴近人的尺度的东西都站得住脚，腐坏往往发生在制度层——而这一周，出问题的几乎全在制度层。
