---
title: "Hacker News 首页精选 — 2026年10月18日"
pubDate: 2026-10-18
description: "四十七篇报道突破 200 点，其中十六篇为新上榜。最出色的几篇不约而同地做了一件事：在别人找上门之前，先把自身的失效模式摆到台面上。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

今天共有四十七篇报道突破 200 点——其中四十六篇落在前 170 名的排名窗口内，另有一篇完全被排名窗口遗漏。十六篇首次进入本汇总：十四篇昨天还不存在，一篇是二次提交且热度翻倍，还有一篇根本没有进入扫描窗口。

旧帖依然霸占首页顶端。《Things to know when you get cancer》上榜第四天已达 1,955 点；Tesla Roadster 的产品页面自周四起再无新消息，仍挂在 1,628 点；Claude 的 ECDSA 文章则达到 1,047 点，是初始热度的四倍。这并非批评读者——这本就是 HN 衰减曲线使然——但这也意味着，今天真正有意思的内容不在榜首，而在 200 至 560 点之间。

而这些有趣的内容有着共同的轮廓。今天几乎每一篇值得一读的新报道，都专门花了大段篇幅交代自己究竟会在哪里出问题：附带兼容性页面的图表引擎、仅适用于克隆体的珊瑚论文、作者事先警告读数有时会出错的字体、标榜仅达 31% 速度的 CPU 模拟器、以及每次跳过都会记入日志的 `yolo` 绕过式 git hook。首页奖赏了这种坦诚披露。光凭这一点，就足够罕见到成为今天的主题。

## Pele —— 可定制主题的 SVG 格式 Mermaid 图表引擎 — 558 点

**558 点** · 53 条评论 · [pele.run](https://pele.run/) · [HN 讨论](https://news.ycombinator.com/item?id=50132193)

Obsidian 重写了 Mermaid 渲染器，并将其作为独立的 MIT 协议库发布。输入语法与图表类型保持不变——据称支持 Mermaid 12.1.0 中的所有图表类型——但输出改为由开发者自行插入的 SVG，样式通过 CSS 变量而非主题配置对象控制，依赖树也从二十三个缩减为零。

对比表上的数字就是它的全部卖点：gzip 压缩后 230 kB 对比 Mermaid 的 1.6 MB，渲染耗时 0.05–0.3 ms 对比 6–82 ms。体积相差 60×，速度相差 100× 以上，而这两项优势都源于同一个架构选择——没有 DOM 操作，没有布局引擎，也不依赖浏览器。Mermaid 的体积开销主要在于其渲染器，而 Pele 只是直接输出标记文本。

这些数字在你的具体图表上能否成立仍是未知数，评论区也恰好沿此分成了两派。`bilibali` 此前在构建脚本中启动 Chromium 实例来为静态站点把 Mermaid 代码块转为 SVG，换用 Pele 后表示布局并非 1:1 复刻，但更喜欢 Pele 的效果。`Ancapistani` 认为单凭子图行为就值得切换——在 Pele 中，即使子图向外连线也能保持自身的方向，这正是 Mermaid 长期以来的痛点。持相反意见的 `lukeify` 则指出，Mermaid 的问题从来不是样式，而是“晦涩且拓扑结构糟糕的布局”，而 `burgeonlab` 早已转投 D2。

客观来看：Pele 并不打算成为更好的图表语言。它想做的，只是一个针对现有语法的快速、轻量、可定制主题的渲染器。如果你的 Mermaid 痛点是打包体积与暗色模式 CSS——在文档构建管线中通常如此——它能解决问题；如果你的痛点是箭头总往莫名其妙的地方指，那它帮不上忙。

## 抗议日当天 Zuckerberg 旗下 Meta 下架 No Kings 的 Instagram 账号 — 555 点

**555 点** · 359 条评论 · [meidasnews.com](https://meidasnews.com/news/zuckerbergs-meta-takes-down-no-kings-instagram-during-massive-protest-day) · [HN 讨论](https://news.ycombinator.com/item?id=50136881)

周六全美约 3,000 场抗议活动同步进行、主推提前投票动员期间，No Kings 联盟的 Instagram 主账号遭到封禁。关于持续时长各家报道不一——组织方称账号静默了约 90 分钟，恢复后仍无法发帖；《卫报》则称持续了数小时。Meta 随后致歉，并将原因归咎于平台在“账号以极高频率发帖、分享或评论时”触发的自动化处置。

姑且按字面意思接受 Meta 的解释——它大概率是真的，而这恰恰也是最致命的地方。该账号被封，仅仅是因为做了任何政治运动在最重要的一天都会做的事：高频发帖。Meta 之所以采用自动化执法，是因为这种规模下的人工审核成本根本无法承受；而自动化执法又极易被有组织的批量举报所利用。一个拥有数百万关注者的联盟加上全国行动日，正好同时触发了这两套启发式规则。根本不需要任何人下达指令，系统照常运转就会得出这个结果。

`dgoldstein0` 把这一论点讲得很透彻：“Meta 等大型科技公司往往过度依赖自动化执法，因为这比雇佣足够多的审核员更省钱。”`koolba` 给出了反向观点：一家大公司花了 90 分钟才响应，这真的算丑闻吗？`weknowbetter` 则给出了标准答案——改用 Fediverse——这话没错，十年来一直没错，但对受众在哪里毫无改变。

有两条元信息值得记录。首先，这条 HN 投稿本身在白天遭到过标记，至少有三位评论者（`jaybrendansmith`、`rasso`）追问是谁在标记以及原因，这条讨论串比停服事件本身更有意思。其次，这篇报道从未出现在前 170 名的排名窗口中——它是通过按日期扫榜发现的。一篇拿到 555 点却被排名扫描漏掉的报道提醒我们，所谓“首页”其实比看上去要狭窄得多。

## 白化珊瑚在接触健康邻居后数日内即可恢复生机 — 536 点

**536 点** · 115 条评论 · [nature.com](https://www.nature.com/articles/d41586-026-03266-x) · [HN 讨论](https://news.ycombinator.com/item?id=50126253)

10 月 14 日发表在 *Science Advances* 的一篇论文显示，只要将白化珊瑚碎片与来自同一个体的健康珊瑚碎片进行物理接触，白化现象就能在几周内完全逆转。其机制是组织桥：两块碎片发生融合，共生藻类随之跨桥迁移。

实验设计简单到几乎有些直白：十对 *Pocillopora damicornis* 碎片，每对包含一块白化碎片和一块健康碎片。其中五对相互接触，另外五对相隔几毫米。相互接触的白化碎片在八周内全部恢复；到第二周时，共生体数量每四天翻一倍，远快于任何野外观测到的恢复速度。而相隔放置的碎片在二十周后全部死亡。仅仅接触一周，就足以让白化分枝靠自身完成后续恢复。

真正削弱标题含金量的细节藏在第六段，HN 讨论串第一时间就盯上了它：融合仅发生在同一个无性系（genet）的碎片之间——即同一个体、基因型完全相同。不同物种不会融合，同物种的不同个体同样不会融合。`Okkef` 评论道：“仅限克隆体——遗憾的是，这意味着在实践中用处不大。”

这并不是否定该成果的理由，而是精准解读它的理由。论文证明的是，阻碍恢复的瓶颈在于 *共生体的可获得性*，而非下游组织损伤——并且珊瑚本身具备在兼容组织间输运共生体的机制。Palumbi 于 2025 年在实验水箱中偶然发现了这一现象。顺理成章的工程跟进思路，是从单一无性系培育嫁接苗圃，让碎片得以共享共生体。而显而易见的局限，则来自多年潜入大堡礁的 `anakaine`：在珊瑚礁尺度上，白化事件的范围极其庞大，“方圆极远的距离内往往根本找不到未白化的邻居”。一种要求物理可及范围内存在幸存者的救援机制，成不了气候解决方案；但对于尚存少数健康群落的珊瑚礁而言，它是一把好用的工具。

`skew-aberration` 补充了颇有价值的背景：白化珊瑚并非死亡珊瑚，而且它在恢复时可以接纳 *不同* 种类的共生体——即适应性白化假说——这使得移植问题比新闻稿所呈现的更加耐人寻味。

## DeepSeek 搜索与抓取接口 —— 每 1000 次成功请求 $0.75 — 481 点

**481 点** · 234 条评论 · [api-docs.deepseek.com](https://api-docs.deepseek.com/guides/search/) · [HN 讨论](https://news.ycombinator.com/item?id=50138531)

DeepSeek 上线了两个原始 JSON 接口——`POST /v1/tools/search` 与 `POST /v1/tools/fetch`——沿用与其模型 API 相同的 bearer 鉴权，底层由自研爬虫而非第三方驱动。Search 返回结构化结果及可选页面正文，Fetch 则将指定 URL 转为 Markdown 返回。

定价才是焦点：每 1,000 次成功请求 $0.75，按请求而非按 token 或返回条数计费，且仅在调用返回 HTTP 200 并包含有效结果时扣费。失败、空结果集和超时均不计费。`count` 参数最高设到 50 也不会改变单价。每个账号在两个接口上的 QPS 均为 5，Fetch 另设单域名限流。此外，在 2026 年 11 月 1 日之前，若通过 DeepSeek 自家工具链、Claude Code 或 Codex 调用，服务端工具调用全部免费。

与同类产品相比，按请求计价根本不在一个量级：讨论串提到 Brave 约为每千次 $5，Kagi 为 $12。`ggnore7452` 用自建基准测试跑了一遍 DeepSeek 的 search 和 fetch，对质量并不满意——“不过确实够便宜”——这正是摆在面前的交易条件。先采购最便宜的检索层，等评估指标证明需要时再为更好的服务付费，这是站得住脚的架构选择；对便宜货质量较差感到惊讶，则大可不必。

最触及结构本质的评论来自 `mjmvisser`：“这些服务之所以存在，纯粹是因为 Google 拒绝提供付费搜索 API。”这就是整个市场的全貌。Google 靠广告变现搜索，不愿出售干净的检索结果，于是全世界的智能体框架如今都在向第三方购买略逊一筹的索引。`londons_explore` 把这个逻辑推向了终点：如果控制智能体检索到的内容比检索本身更值钱，搜索 API 的价格可能会跌至零甚至为负，由服务商倒贴钱换取流量路由。这并非玩笑，与两节之后报道中 Meta 所做的正是同一笔买卖。

## 纽约议员宣布游戏所有权法案，要求赋予所有权而非仅授予许可 — 409 点

**409 点** · 186 条评论 · [tomshardware.com](https://www.tomshardware.com/video-games/new-york-rep-announces-game-ownership-bill-that-would-require-consumer-ownership-rather-than-sale-of-licenses-would-also-require-publishers-to-keep-the-game-functional-after-support-ends) · [HN 讨论](https://news.ycombinator.com/item?id=50136536)

纽约州民主党籍众议员 Ritchie Torres 宣布提出 Power to the Players Act，拟指示联邦贸易委员会（FTC）将数字游戏销售作为所有权而非可撤销许可进行监管，并要求含联机组件的游戏在停服前提供可正常运行的离线模式。昨天的汇总中，原始新闻稿获得了 217 点；Tom's Hardware 这篇转述拿到了 409 点——信息增量更小，热度数字却更大，这一点值得留意。

评论区拆穿得格外干脆。`dabinat` 从标题开刀：这是一名纽约州议员提出的 *联邦* 法案，并非纽约州法律，几乎所有聚合媒体都写错了。`JumpCrisscross` 言辞更犀利：“宣布将要提出”并不等于“已提出”——目前既没有法案文本，甚至可能连草案都没有，而 Torres 正身处一个稳操胜券的民主党选区竞选连任。`xg15` 直言：这就是一份“预告的预告”。`semiquaver` 质疑的则是法案结构而非提案人：让 FTC 去凭空制定规则，无异于国会在回避明确表态。

真正该写进法案正文的是 `torben-friis` 的意见。他担心的不是 2025 年能否运行 2005 年的游戏——模拟器总会找到办法——而是这一代玩家失去了二手市场：$30 买进、$20 转手，一款游戏净花十美元。不能转让的所有权，比实体介质赋予你的权利还要弱，而任何离线模式强制令都无法凭空创造出这项权利。如果法案按目前这种形式通过，你名义上拥有了游戏，却依然无法转卖它。

## 黄金现已成为美国第一大出口商品 — 398 点

**398 点** · 217 条评论 · [numismaticnews.net](https://www.numismaticnews.net/gold-now-top-u-s-export) · [HN 讨论](https://news.ycombinator.com/item?id=50132870)

自 2025 年 10 月起，黄金几乎每月都位居美国所有出口品类之首——超过了原油、药品与飞机。2026 年 2 月不仅按金额计、按吨位计也可能创下了历史新高，从而排除了金价上涨作为唯一解释的可能。

黄金流向何处才耐人寻味。第一是瑞士，意味着精炼厂；第二是香港，意味着中国内地；第三是英国，意味着全球最大的黄金交易市场伦敦金银市场协会（LBMA）。美国政府报告称其官方储备未发生变化，因此流出的黄金来自当期矿产与回收，而非国库金库。

Patrick Heller 的解释被明确标为推测——外国央行正在减持美元储备以实现多元化，各国央行持有的黄金总价值现已超过其持有的美国国债，其中中国持有的美债从 2021 年 4 月的 1.096 万亿美元降至 2026 年 2 月的 6,930 亿美元，并推动以黄金结算。HN 讨论串则给出了更平实的机制解释：`JumpCrisscross` 指出全球精炼产能正接近满负荷运转，美国精炼厂已开始限购并拒接客户——因此大量黄金流向瑞士和香港的精炼厂，从外部看就是一条供应链瓶颈的表现。而 `legitster` 则泼了这则报道最需要的一盆冷水：其中相当大一部分几乎肯定是再生废金——婴儿潮一代变现首饰——这是一个真实存在的市场，反映的更多是家庭资产负债表，而非货币战略。

这里有两种解读同时成立。各国央行增持黄金的速度表明，它们对去美元化是动真格的；而创纪录的出口数字，也完全可能只是美国人批量卖掉祖母的戒指所致。原报道的叙事明显倾向于前者，但数据本身无法做出区分。

## Furifont：自带假名注音的日语字体 — 392 点

**392 点** · 82 条评论 · [furifont.antfu.me](https://furifont.antfu.me/) · [HN 讨论](https://news.ycombinator.com/item?id=50100994)

Anthony Fu 开发的 Furifont 直接把假名注音（furigana）做进了字体本身。不需要 `<ruby>` 标签，不需要 JavaScript，也不需要插件：只需设置 `font-family: 'Furifont Sans'`，读音就会出现在汉字上方。该字体基于思源黑体（Source Han Sans）或思源宋体 JP（Source Han Serif JP）编译，在构建阶段遍历数千词条的词典，将每条读音绘制为新字形并绑定连字规则，使“今日”变成上方带有“きょう”的单个字形。长词优先于短词——“日本語”优先于“日本”——而没有唯一明确读音的汉字则保持不注音。

凡是支持自定义字体的地方它都能生效，这正是其意义所在。发布版提供黑体（Sans）与宋体（Serif）、平假名与罗马音注音、常规 OpenType 与 WOFF2 格式，外加一款注音粗细随正文字重同步变化的可变字体。项目还附带 CLI 工具，支持更换基础字体、词表或罗马音拼写方案自行构建，并提供书签脚本（bookmarklet）与用户脚本（userscript），可直接套用到任意正在浏览的网页上。

页面上最耐人寻味的是作者自己的警告：“受限于字体机制，注音可能出错：字体每次只能看到一串连续的汉字，看不到前后的整句语境。”日语读音对上下文的依赖程度使得这一点在原则上几乎是致命的，而 `TazeTSchnitzel` 对此展开了长篇剖析——汉字最常见的情况是有两种读音，有些甚至有六种，人名还有专有读法，这只是一种“对连字机制的巧妙滥用”，任何人都不该真拿它来学习。`jwolfe` 找出了一个具体的失效案例：跨换行断开的词会得到错误读音。`omoikane` 则发现了最搞笑的一个——字体把“この先生きのこる”读成了“この先生（sensei）”，而不是“この先 生きのこる”，这恰好是网络上经典的断句梗，说明词典没准是从梗图里学来的。

随后日语母语者 `shun_dev` 指出，该字体自己的日语演示页面就把“合字”误读成了“じ”，而“合”字干脆留空，因为它不在词典里。作者直接把 bug 端进了展示页面。这是整个项目最坦诚的地方，也恰好概括了这一类方案的本质：自动注音是一种渲染技巧，绝大多数时候都对，剩下的时候则错得理直气壮——而出错的地方，恰恰正是学习者自己最无法察觉的。

## 拆坝行动正让鱼群重返美国东北部河流 — 346 点

**346 点** · 88 条评论 · [smithsonianmag.com](https://www.smithsonianmag.com/science-nature/dam-removals-are-bringing-fish-back-across-the-northeastern-united-states-striking-down-one-tiny-barrier-at-a-time-180989679/) · [HN 讨论](https://news.ycombinator.com/item?id=50126312)

Ben Goldfarb 为 bioGraphic 撰写的这篇报道开篇于 1859 年：梭罗受雇测绘康科德河，以便当地农民拿出依据拆掉 Billerica 的一座纺织厂水坝。梭罗本人也痛恨这座水坝，十年前他曾为被阻断洄游的鱼群写道：“可怜的鲥鱼啊！何处寻公道？”测绘结果支持农民的主张，但州政府依然保留了水坝。梭罗当时预言，大自然或许会在“几千年后”将它夷平。

实际用了大约 160 年。自 1912 年以来，美国已有超过 2,300 座水坝被拆除，其中大多数发生在过去二十五年；这一浪潮在 2024 年达到顶峰，据 American Rivers 统计，当年的拆坝行动重新连通了超过 2,500 英里的河道。规模最大的是克拉马斯河（Klamath）项目：耗资 5 亿美元拆除四座水电站大坝，重新打通超过 400 英里的产卵栖息地，于 2024 年 8 月恢复自由流淌，2024 与 2025 两年均有数千尾帝王鲑（chinook）游过昔日大坝旧址。在此之前则是埃尔瓦河（Elwha）。

这篇文章真正要纠正的是地理认知偏差。拆坝并不只是西部鲑鱼的故事：大多数拆除行动发生在东部各州，且规模小得多。宾夕法尼亚州在 2024 年清除了 27 座废弃拦水坝，高度均不超过约二十英尺；佛蒙特州、缅因州和新罕布什尔州也各拆除了一座。而待拆积压量依然庞大——一项清单统计显示，东北部仍有至少 35,000 座水坝阻断鱼类洄游路线，其中马萨诸塞州 3,000 座、康涅狄格州 5,000 座、纽约州 9,000 座。

`m_herrlich` 提出了未来每年都会愈发突出的反对意见：随着冬季变暖，用来蓄存雨水而非依赖积雪的水库正变得更有价值，而水电装机容量也并非微不足道，他更倾向于修建鱼道。`just_howl` 则点出了真正推动政策的动因——这些水坝绝大多数是废弃的私有建筑，对产权方而言纯粹是责任负担，拆除一次比永久维护便宜得多。真正把它们拆掉的不是生态考量，而是经济账。

讨论串里还有一条实用提示：`twright` 指出这篇文章是联合供稿，在 [biographic.com/death-by-a-thousand-dams](https://biographic.com/death-by-a-thousand-dams/) 上的阅读体验好得多。

## 用 Doritos 玉米片调味粉让鸡肉变透明 — 342 点

**342 点** · 86 条评论 · [chillphysicsenjoyer.substack.com](https://chillphysicsenjoyer.substack.com/p/making-chicken-transparent-using) · [HN 讨论](https://news.ycombinator.com/item?id=50131213)

其背后的论文确有其事，研究结论也货真价实：Ou 等人的论文《Achieving optical transparency in live animals with absorbing molecules》表明，将生物组织浸泡在柠檬黄（tartrazine，即 Doritos 中使用的橙黄色食用色素）中，可以使其变为半透明。其原理是折射率匹配：组织之所以会散射光线，是因为脂肪、水分与蛋白质的折射率各不相同，而适当浓度的强吸收染料能够改变周围介质的折射率，从而填平这一差距。这与食用油能让纸张变透明的原理如出一辙。

这篇 Substack 文章是一次刻意降低了实验条件的复现尝试。原论文使用 0.62 M 柠檬黄溶液在 40°C 下配合机械摇床处理；而作者只用了 0.19 M 溶液在室温下将 2 mm 厚的生鸡胸肉切片浸泡了六小时，理由是他“找不到安全的加热方法，也没有相应设备”。结果是实现了部分透明：透过肉片可以看到下方的网格线，触感质地毫无变化，视觉效果宛如一颗小熊软糖。至于浸在清水里的对照组，则因操作过程比较狼藉而沾上了些许粉末，也微微泛黄。

好的复现就该是这个样子——实验条件受限、如实汇报，把与原方案的偏差摆在明处而非藏着掖着。`Eridanus2` 一眼猜中了物理原理。`masfuerte` 和 `_Microft` 给出了作者欠缺的实操改进建议：切片前先将肉半冷冻以获得平整切面，并在界面处加水以消除表面散射。`layer8` 补充称，欧洲销售的 Doritos 根本不含柠檬黄，且在欧盟凡使用该色素的包装都必须标注“可能对儿童活动及注意力产生不利影响”的警示语。`teo_zero` 预测这项研究能拿搞笑诺贝尔奖——十有八九会中，而且这应当被视为一种赞美。

## Elizabeth Holmes 纪录片《You Can See Everything》是如何施展“欺骗”的 — 323 点

**323 点** · 437 条评论 · [readtheprofile.com](https://www.readtheprofile.com/p/elizabeth-holmes-documentary-you-can-see-everything) · [HN 讨论](https://news.ycombinator.com/item?id=50137620)

这篇文章并不是说这部纪录片拍得不好。它的核心论点是：这部纪录片本身就是一台制造其所描绘的那种认知错误的机器，而作者亲眼目睹了满场成年人悉数落入圈套——观众对着银幕大喊大叫，一名女士甚至对着并非 Holmes 本人的人高喊“罪犯！”。导演是 Nathan Fielder，这就已经说明了一切。

光是文章中段埋着的那条事实纠偏，就足以值回一次点击：在涉及欺诈患者的全部四项指控上，Holmes 均被判无罪。她之所以入狱，是因为陪审团认定她蓄意误导了投入逾 7 亿美元的投资者。这一区分至关重要，而文章指出几乎没人记得住这一点，因为这个故事从一开始就是以黑色高领毛衣和一管假血的形象传播开来的。文中拿 Canon 2015 年的那场实验作比——六位摄影师面对同一个男人，得到六段截然不同的人物描述，拍出六张面目全非的肖像——算不上含蓄，却精准切中了要害。

评论区沿显而易见的分界线裂成两派。`allturtles` 敏锐地指出文章只断言存在“欺骗”，却从未加以论证：“这基本就是一个标题党硬拉成博客文章的长度。”`somefoobar` 更为言简意赅：“作者似乎对电影能操纵观众情绪大感惊奇。”持反对意见的 `jdorfman` 则赞同地引用了原文最精彩的一句话——你坐下来时以为自己在看一部关于某个欺骗了世界的女人的纪录片，结果却发现自己正在经历一场“你有多容易被骗”的现场演示——而周五刚看过片的 `nanolith` 表示，这部片子“相当烧脑”，留下的疑问比答案还多。

最有力也最公允的反驳来自 `zug_zug`：影片淡化了 Holmes 本人犯罪的大量铁证——明知自家设备无能却隐瞒使用竞争对手机器的事实、伪造军方合同、虚报营收预期，以及她在证人席上的亲口承认。纪录片的形式手法固然有趣，但它是否值得为此把一桩本靠确凿证据定谳的案件搅浑，则是另一回事了。

## RepRapMicron：微米级自复制 3D 打印机 — 277 点

**277 点** · 38 条评论 · [github.com/VikOlliver](https://github.com/VikOlliver/RepRapMicron/wiki) · [HN 讨论](https://news.ycombinator.com/item?id=50141076)

Vik Olliver 的 µRepRap 试图“仅使用常见且易得的材料”，打造一台微米级分辨率的自复制 3D 打印机。它的技术脉络源自 OpenFlexure 项目的 3D 打印显微镜载物台——精度正是从那里继承而来；其余部分则靠柔性机构、探针与大量迭代堆出来。

当前版本 PIKA V0.02 在 8 mm 立方空间内可实现约 1 µm 的重复定位精度与可靠的 10 µm 绝对精度。利用 PIKA 机构自身蚀刻出的细探针，它能沉积小至 4 µm 的紫外光敏树脂微滴；换用光纤探针则可固化出 9 µm 宽的树脂线条。它甚至以 4 µm 层高打印出了一艘 0.5 mm 大小的“Benchy”小船。目前已废弃的早期版本 MAUS 曾凭借非线性运动机构在 4 mm 见方的区域内达到 5 µm 精度。

针对“能打印出更小打印机的打印机”这一战略主张，`le-mark` 提出了相当合理的反驳：按 1/1000 比例自复制意味着需要 1/1,000,000 的打印精度，这笔账根本算不拢。该项目真正正在建造的是一条工具链：让制造探针、螺杆与柔性机构的精度高到足以开启下一阶段。`mikewarot` 把它放进了正确的历史坐标中——Ramsden 将圆周刻度分划至角秒级、Maudslay 的车丝车床、Wilkinson 的镗床——每一次精度革命，都始于有人造出了“用来造测量机器的机器”。`godber` 则接了一个恰如其分的段子：“谢天谢地，再过 18 个月我们就能自己造内存条了。”

## 爱沙尼亚在线投票系统源代码 — 228 点

**228 点** · 216 条评论 · [github.com/valimised](https://github.com/valimised/ivxv) · [HN 讨论](https://news.ycombinator.com/item?id=50127586)

IVXV 是爱沙尼亚的互联网投票（i-voting）系统，已发布在 GitHub 上供公众审查——目前拥有 478 个 star、65 个 fork。README 明确交代了前提条件：日常开发并不在该仓库进行，但代码保持同步，因此你看到的正是实际用于选举运行的程序。由于系统必须紧跟立法变动，开发工作由国家选举办公室监督。

这条讨论串贡献了今天全页关于“开源能买来什么、不能买来什么”的最佳论述。爱沙尼亚人 `kuratkull` 表示，电子投票自 2001 年启用、2007 年起用于议会选举，其开源状态在当地早已广为人知并备受认可，国内外专家界对其有效性并无实质疑虑。曾任爱沙尼亚公共部门 IT 首席架构师的 `belZaah` 补充了辩论中很少提及的设计约束：纸质选票永远覆盖电子投票，且法律规定在必要时可取消电子投票并回退至纸质流程。这套系统的合法性不在于密码学，而在于制度设计。

同为爱沙尼亚人的 `AndroTux` 点破了真正的脆弱点：只要民众信任政府，系统就能运转；一旦信任崩塌，计票究竟是模拟的还是数字的根本无关紧要。`cryptonector` 给出了经典反驳——《Reflections on Trusting Trust》、无法验证的固件，以及机器根本不可能被形式化证明绝对正确，只能事后靠统计抽样核验。而 `cristaloleg` 则留下了最没人想听的评价：恕我直言，“我本以为会看到水准高得多的代码。”

最后这一句值得拿来收尾。公开选举代码是一项实打实的承诺，已经比任何一家美国供应商走得都远。但公开也意味着代码会被人读到，而被人读到并不等于会被人夸赞。

## Commodore 64 硬件级仿真器 — 227 点

**227 点** · 34 条评论 · [github.com/antirez](https://github.com/antirez/c64-hw-simulator) · [HN 讨论](https://news.ycombinator.com/item?id=50100366)

Salvatore Sanfilippo 为 Commodore 64 主板（ASSY 250407）打造了一款引脚级硬件仿真器。它不是传统模拟器：它由网表加上每颗芯片的引脚精确模型构成，因此你可以翘起一根引脚、将其短接到地或 +5V、把芯片从插座拔出或断开某颗电阻，然后观察整台机器作何反应。

其设计原则就是全部精髓：仿真器“对坏掉的 Commodore 64 应该是什么样一无所知”。如果在通电前撬起色彩 RAM 的第 17 号引脚，机器开机后表面一切正常，这并非预先编排好的故障模式——而是因为 CPU 和 VIC 同时寻址到同一个错误位置，导致 RAM 发生地址混叠的自然结果。把引脚接回后，从未被写入的那一半就会显示出随机颜色。这是由电路直接算出来的真实 2114 芯片行为。

真正打动人的是它对性能的坦诚。真机 C64 在 M3 Max 上只能跑到 31% 的速度，在 Ryzen AI Max+ PRO 495 上为 39%，在 M5 Max 上为 48%。“这不是一个用来打游戏的模拟器”——这句话就明明白白写在 README 里。它标明的用途是：在真实硬件上无法安全触及的深度上学习这台机器，以及验证维修假设，好让你以正确的顺序、尽可能少的次数动烙铁拆焊。

`linker3000` 立刻用真实案例检验了第二个用途：250407 主板上更换 PLA 替代芯片时的时序边缘问题，现场修法是在 /CASRAM 走线上并一颗约 100 pF 的电容，那么原理图里是否对应上了？`tombert` 将其与当年 byuu 对 Higan 为何“慢”的解释联系起来——精确度是要拿同步开销来换的，当年甚至有个跑在 10 FPS 的 Pong 电路仿真让人惊叹。`clhodapp` 则问界限究竟在哪里：再往下仿就得模拟串扰、电感与射频了。而 Sanfilippo 实际上已经给出了答案：界限就在实时运行之前——并且把这条边界清晰地亮出来，本身就是产品特性。

## Show HN：Sphinx —— 在提交前针对 AI 所写代码向你提问的 Hook — 225 点

**225 点** · 76 条评论 · [sphinx-six-theta.vercel.app](https://sphinx-six-theta.vercel.app/) · [HN 讨论](https://news.ycombinator.com/item?id=50137950)

一个会在推送前拦下操作、就你自己的 diff 向你提问的 git pre-push hook。它不是代码审查工具——它不看你的聊天记录，只读 diff，然后追问如果这段改动出错会发生什么。演示对话里举的例子恰到好处地刁钻：你的 webhook 在调用 `charge()` 之前就保存了事件 ID，随后 Stripe 超时并重试，而这个 hook 会一直追问下去，直到你想明白扣款失败意味着客户永远不会被收钱。

这比再加一个 AI 审查器高明得多，因为它考的是人，而不是往没人看的队列里继续倾倒机器输出。它消耗的 token 极少，可直接调用你现有的智能体或任何 OpenAI 兼容接口，支持 Codex、Claude Code、Cursor、OpenCode 和 Pi，且你的回答绝不会回传给编码智能体。运行 `sphinx yolo` 可以放行本次推送，并将跳过记录记入日志。

讨论串中最敏锐的建议来自 `fwlr`：把关口往前移。在 *请求人类投入注意力* 之前设卡，而不是在推向生产环境之前设卡，这样你拦截掉的是一类精力浪费，而不只是一类线上故障。`rDr4g0n` 指出，他平时靠认真写 PR 描述就已经在做这件事了——“用紧凑的语言描述复杂逻辑本身就要求理解”——恰恰是写作过程把隐藏的设计决策逼了出来。`chacha-bong` 亲手搭了一套类似的，结果因为被反复盘问烦不胜烦而停用了，这倒是最真实的失效模式：一个要求你证明自己懂了“花钱请智能体代写的东西”的工具，理论上人人都叫好，用起来人人都嫌烦。

`pjmlp` 的视角虽然犬儒，却不无道理——“我们为了给行业里硬推出来的现有做法自圆其说而发明的各种花招，总是让我大开眼界”——但 `freshnode` 那句“悬崖底下的救护车”才是更精准的批评。如果问题出在人们会合并自己根本没看懂的代码，那么到 push 时再来一场理解力小测验已经太晚了。不过总比什么都没有强，而眼下的默认状态恰恰是什么都没有。

## 我加入了日本国籍 — 221 点

**221 点** · 165 条评论 · [derekwessman.com](https://www.derekwessman.com/blog-1/natural) · [HN 讨论](https://news.ycombinator.com/item?id=50133150)

一篇关于入籍日本的第一人称自述。真正构成看点的是其中的具体细节：繁重的材料要求，包括有生以来住过的每一个地址及起止日期；作者形容这一流程晦涩且带有任意性，但按他自己的说法，门槛也恰好校准到足以筛掉意志不坚定者；以及由于日本不允许双重国籍，申请人必须提供已放弃原国籍的证明。

评论区分成两派：一方认为这道门槛情有可原，另一方则觉得它像一场羞辱性的入门仪式。`excannuk` 结合亲身经历认真站在了前一边：“我不觉得公民身份是件轻飘飘的事。让入籍变得毫无摩擦或飞快完成并不合理。2012 年时我还没准备好入籍……这套制度当时正确地把我筛了出去。”`entropyneur` 则持后一种看法：“不知道是不是我有问题，但这听起来就像一场羞辱仪式”——为什么要为一个这样折腾你的国家效力。`gcanyon` 从实际可行性上直接弃权：对于很多童年时期随家跨国迁徙的人来说，列出毕生完整居住地清单根本办不到。

有两条纠偏值得带走。`precommunicator` 指出，这份材料清单的严苛程度已经超过了许多国家做安全审查的要求。而 `sonar_un` 则对这篇文章本身的叙述抱有怀疑——一个在日本居住时长足以申请归化入籍、却从未持有永住卡、直接跳过了常规路径中六年环节的人，描述的绝非寻常轨迹。把正文当成个人经历来读，把评论区当成校准镜，这才是阅读这类文章的正确姿势，尽管人们很少这么做。

## macOS 15.8.2 破坏了 OpenGL — 217 点

**217 点** · 212 条评论 · [developer.apple.com](https://developer.apple.com/forums/thread/850550) · [HN 讨论](https://news.ycombinator.com/item?id=50141909)

一则来自苹果开发者论坛的 bug 报告：将 M1 Pro MacBook 从 macOS 15.8 升级至 15.8.2 RC 候选版后，所有绑定到窗口的 OpenGL 上下文都会丢失默认帧缓冲（framebuffer）。`NSOpenGLView` 和 `-[NSOpenGLContext setView:]` 无一幸免，窗口一片空白。

这份故障诊断既完整又具体，也正是它能登上首页的原因：`kCGLCPHasDrawable` 返回 0，`glCheckFramebufferStatus` 返回 `GL_FRAMEBUFFER_UNDEFINED`，`glClear` 抛出 `GL_INVALID_FRAMEBUFFER_OPERATION`，每次尝试绑定时内核都会记录 `IOGPUGLDrawableUserClient::set_surface ... Invalid surface ID`，而 `CGLSetSurface` 返回 `kCGLBadDrawable`，原因是在 `CGSBindSurface` 成功之后，对应的 user-client 调用以 `kIOReturnBadArgument` 失败。同一上下文中的离屏 FBO 仍可正常工作，`CAOpenGLLayer` 与 `NSOpenGLLayer` 渲染也完全正常，唯独窗口表面（window-surface）路径彻底坏了。发帖人已附上基于公开 API 的最小复现代码并提交了 Radar 工单。

全页最有价值的评论是对叙事框架的纠正。`Aurornis` 指出：15.8.2 尚未正式发布，这只是开发者论坛上一份针对 RC 版的测试反馈，且原帖的第二条回复就是一位 Apple 工程师确认了该 bug、分配了追踪编号并请求在下一构建中复测——这说明整个反馈机制正在正常运转。大家真正产生共鸣的，其实是 `ryandrake` 的观点：OpenGL 早在 macOS 10.14 就已被弃用，能凑合运转八年全靠运气，真坏了的时候没人该指望 Apple 动一根手指。`corysama` 给出了退路——LunarG 基于 Metal 的 Vulkan 封装层本月刚刚通过 Vulkan 1.4 一致性测试，结合 Mesa 的 Zink 与 KosmicKrisp 就能在其上跑起 OpenGL。

真正的教训不在于 Apple 弄坏了什么，而在于一个已被弃用的 API 不会在宣布弃用那天立刻失效，而是在数年后某个平平无奇的周二突然崩掉——你一再拖延的迁移工作，会在一个不由你挑选的时刻变成燃眉之急。评论区还顺带完成了一次无关 macOS bug 的普查——音频路由、蓝牙、M4 Air 窗口闪烁——这让整个讨论串与其说像故障报告，不如说更像一个互助小组。

## 其余上榜新报道

- **法律专家警告 Meta 新条款依然授予宽泛的抓取权限** — 206 点 · 58 条评论 · [niemanlab.org](https://www.niemanlab.org/2026/10/legal-experts-warn-metas-new-terms-still-grant-broad-scraping-permissions-despite-language-changes/) · [HN 讨论](https://news.ycombinator.com/item?id=50139692)。这是昨天 Meta 条款报道的后续，也是更有信息量的一半：律师审读了修订后的措辞，认为改写并未收紧权限。`Retro_Dev` 给出了务实的观察：尽管站点配置了 robots.txt，Meta 已经在抓取他的网站了，所以问题只在于抓取强度还会增加多少。`Bender` 的态度是：配置 robots.txt，但永远别指望它。`mitxela` 一针见血——既然对方无论如何都会爬，条款里到底授权了什么又有什么区别呢。

## 仍在榜上的热门报道

首页几乎没怎么换血。昨天的报道中有二十九篇今天依然停留在 200 点以上，其中四篇在一天内涨了超过 150 点。下表中的增量为昨天读数到今天读数的变化。

| 报道标题 | 上期记录 | 10月18日 |
| --- | --- | --- |
| [Things to know when you get cancer](https://jjmaxwell4.com/writing/things-to-know-when-you-get-cancer/) | 1,949 (10-17) | 1,955 | +6 |
| [Tesla Roadster](https://www.tesla.com/roadster) | 1,590 (10-17) | 1,628 | +38 |
| [Claude reveals ECDSA curve origins](https://www.anthropic.com/research/ecdsa-curve-origins) | 1,007 (10-17) | 1,047 | +40 |
| [OpenCode Hacked: user credentials leaked](https://twitter.com/opencode/status/2111516673953935833) | 269 (10-17) | 930 | +661 |
| [DeepSeek-v4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | 541 (10-17) | 929 | +388 |
| [Muse Spark Open](https://research.meta.ai/blog/muse-spark-open) | 913 (10-17) | 915 | +2 |
| [Neural networks are clean](https://already-clean.goodfire.com/) | 808 (10-17) | 819 | +11 |
| [Wayland desktop with skeuomorphic design](https://github.com/fyzugx/DEsk) | 689 (10-17) | 694 | +5 |
| [Solar surpasses nuclear power globally](https://www.pv-magazine.com/2026/09/29/solar-surpasses-nuclear-power-globally-for-first-time/) | 371 (10-17) | 664 | +293 |
| [Jev meets the Trolley Problem](https://zachlandes.com/trolley-problem/) | 639 (10-17) | 646 | +7 |
| [You could have invented transformers from memory](https://alexwang.ai/posts/associative-memory/) | 444 (10-17) | 616 | +172 |
| [90% of US working hours not covered by AI benchmarks](https://www.mercor.com/research/labor-index/benchmark-map/) | 584 (10-17) | 612 | +28 |
| [AdFection: targeted ads to zero-click spyware](https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/) | 518 (10-17) | 526 | +8 |
| [How the Claude Code team does code review](https://claude.dev/blog/solving-code-review-at-anthropic/) | 447 (10-17) | 468 | +21 |
| [Meta's new commercial terms allow scraping](https://www.niemanlab.org/2026/10/metas-new-commercial-terms-will-allow-the-scraping-of-news-sites-experts-say/) | 461 (10-17) | 466 | +5 |
| [I love software rendering](https://www.jamesfmackenzie.com/2026/10/13/i-love-software-rendering/) | 365 (10-17) | 378 | +13 |
| [Ultramarine 1 Flash](https://www.paperinstruments.com/ultramarine) | 363 (10-17) | 376 | +13 |
| [Llama.cpp on a jailbroken PS5](https://github.com/cobanov/PS5LM) | 361 (10-17) | 371 | +10 |
| [Apple ML Research: Muse Spark Open with MLX](https://machinelearning.apple.com/research/mlx-distributed-inference) | 356 (10-17) | 365 | +9 |
| [Waymo in Toronto](https://waymo.com/blog/2026/10/waymo-in-toronto/) | 325 (10-17) | 326 | +1 |
| [JPEG XL vs. AVIF for web use-cases](https://jakearchibald.com/2026/jpeg-xl-vs-avif/) | 311 (10-17) | 324 | +13 |
| [MapQuest will show you where Flock cameras are](https://www.engadget.com/2288729/mapquest-will-now-show-you-where-flock-cameras-are-in-your-neighborhood/) | 224 (10-17) | 320 | +96 |
| [Show HN: Llmspeed](https://llmspeed.dev/) | 215 (10-17) | 318 | +103 |
| [Anthropic assigned highest junk credit rating in June](https://www.ft.com/content/5a310aee-f555-4266-874c-b1b4db20186d) | 280 (10-17) | 296 | +16 |
| [eBay restricts listings of radio equipment](https://www.arrl.org/arrlletterissue?issue=2026-10-15) | 265 (10-17) | 276 | +11 |
| [Any window from your Mac, on your iPhone](https://github.com/Saffsanity/sill) | 259 (10-17) | 270 | +11 |
| [Invoking functions without parentheses](https://blog.ikaes.de/yet-another-way-to-invoke-functions-without-parentheses/) | 259 (10-17) | 267 | +8 |
| [Show HN: Gemini 4 Argon plays StarCraft](https://starskirmish.com/bench/v0-2/) | 240 (10-17) | 248 | +8 |
| [The Folders Programming Language](https://danieltemkin.com/esolangs/folders) | 215 (10-17) | 217 | +2 |
| [FLUX 3 Image Klein](https://bfl.ai/blog/flux-3-image-klein) | 204 (10-17) | 212 | +8 |

**OpenCode Hacked** 是今天真正的异常值：从 269 飙升至 930（+661），起因是一条确认用户凭据泄露的 Twitter 帖文。一条发在厂商自家社交账号上的安全披露，竟然以 1 点优势压过了一款 763B 模型的发布，这清晰地表明这批读者真正害怕的是什么。**DeepSeek-v4.1** 从 541 升至 929，同一场发布只是晚了一天才找到它的受众。**Solar surpasses nuclear** 增加了 293 点，从 371 来到 664——这篇 9 月份的 pv-magazine 文章已是连续第三天上涨。**You could have invented transformers** 增加了 172 点至 616，而 **Llmspeed** 增加了 103 点至 318，对于一个 Show HN 硬件算力估算工具而言，这种续航力相当惊人。

昨天有五篇报道跌出了本次扫描窗口：Butlerian Jihad（371）、Home Assistant 密钥扫描讨论（246）、Postgres 19 延期（217）、游戏所有权法案最初的 house.gov 投稿（239，已被今天 409 点的文章取代），以及 Gemini 4 Argon 的模型页面（1,463，现已跌出榜单）。跌出该扫描窗口并不等同于从 HN 消失，而且我也不会发布任何未经 API 实际读取到的数字。

## 主线脉络

今天有三篇报道指向同一件事：你如何知道一个系统是否真的在正常工作，以及验证这件事的代价有多高。

Commodore 64 仿真器是最纯粹的例子。它对一台坏掉的 C64 该是什么样子毫无预设——故障是直接从网表计算出来的，只要结果恰好与现实吻合，本身就是证据。爱沙尼亚投票系统则是制度版本：代码公开，于是争论的焦点从“相信我们”转向“自己去看”，而人们真去看时发生的第一件事，就是有评论者直言代码质量低于他的预期。Sphinx 则是个人版本，也是最让人坐立难安的一个：一个要求你解释即将推送的 diff 的 hook，本质上是在测试你究竟有没有看懂自己花钱买来的东西。

这三者全都是“诚实机器”，并且都比它们所替代的方案更便宜。这并非巧合——这是人们愿意采用它们的唯一原因。读代码比出事故便宜；1 µm 打印机比晶圆厂便宜；推代码前答一道题比线上宕机便宜。

第二条线索是适用边界。今天最优秀的每一篇报道都主动公开了自己的局限，而这些局限恰恰成了最值得看的部分：珊瑚实验只对基因完全相同的碎片有效，意味着它是一项苗圃培育技术，而非珊瑚礁尺度的救援方案；Furifont 的作者提醒你读音有时会出错，他自己的演示页里就摆着现成的错例；Pele 直接放出一张兼容性页面，而不是声称完全对等；RepRapMicron 打印出 0.5 mm 的 Benchy 小船，并没有吹嘘能打印计算机；C64 仿真器只能跑到 31% 的速度，并老老实实写进了 README。

把这与另外两篇关于大平台的报道对比一下。面对一个在最重要行动日高频发帖的联盟，Meta 的自动化执法只是按预设逻辑执行了动作；而那句声明的诚实版本——“我们的系统会封禁高频发帖的账号，因为我们负担不起足够的人手去审核”——是不可能写进新闻稿里的。Meta 的新抓取条款也是同一路数：法律专家读完措辞后得出权限并未收紧的结论，而讨论串给出的现实答案是 robots.txt 从来就没管用过。这些系统从不公开自己的失效模式，也正因如此，它们才会一次次让人措手不及。

黄金出口与游戏所有权法案则是同一道理在另一语境下的体现。创纪录的出口数字既可能是央行去美元化，也可能是美国民众典当首饰，原报道挑了更讨巧的那种解读，因为数据本身无法区分两者。一项赋予你游戏所有权的法案，却不赋予你转卖它们的权利，于是我们在向数字化过渡时失去的东西，在这套“修复方案”下依然没找回来。这两者都是标题与底层机制并非同一回事的典型——它们算不上不诚实，只是实际边界比听上去窄得多。

合起来看，今天首页传递出的论点是：清晰可辨的代价已经降到足够低，以至于主动公布自身边界的人正在赢得关注。一块 4 µm 的鸡肉、一台 1 µm 精度的打印机、一款坦承会读错句子的字体，以及一个专门让你故意把东西弄坏的仿真器——这些全都不算宏大叙事。但在一个特定的意义上，它们全都是诚实的作品。而今天引发最大争议的两篇报道，讲的恰恰是那些不肯告诉你边界究竟在哪里的机构。
