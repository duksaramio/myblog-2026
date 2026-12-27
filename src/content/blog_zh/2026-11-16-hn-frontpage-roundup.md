---
title: "Hacker News 首页精选 — 2026年11月16日"
pubDate: 2026-11-16
description: "德国氯泄漏追溯至微软宕机期间漏收的警报，Bitly 将旧短链后缀重新分配给陌生人，以及 Qwen 旗舰模型跑分低于自家开源 27B。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

今日对榜单完整扫描显示，共有 155 篇报道突破 200 点，其中 25 篇为新上榜内容。其余 130 篇在过去五晚均已报道过，其更新后的分数列于文末表格。

榜首位置基本冻结。黄仁勋辞职的新闻达到 4,054 点，比昨晚上升 7 点，其余报道无一接近。今天的新内容并非产品发布，而是各种后果集中显现的一天：德国一家主题公园酒店发生投氯故障，其唯一的警报发往了一个被微软宕机拖垮的邮箱；Bitly 悄悄重新签发了十五年前汉堡王和麦当劳推文仍在指向的短链后缀；全网安装量最高的内容拦截器曝出通用型 XSS 漏洞；阿里巴巴发布的旗舰模型在某项基准测试中的得分甚至低于自家八月发布的开源权重 27B 模型。

## Qwen4-Max — 842 点

**842 点** · 459 条评论 · [qwen.ai](https://qwen.ai/blog?id=qwen4-max) · [HN 讨论](https://news.ycombinator.com/item?id=50513215)

阿里巴巴的新旗舰模型，但其官方公告页只是一个 JavaScript 空壳，在非浏览器环境下只返回四个字符的正文，因此下文信息主要来自讨论串而非厂商本身。Qwen4-Max 采用闭源权重，与全天不断被拿来对比的 27B 模型不同。

对比结果相当残酷，且有具体数字为证。一位评论者调出了 Artificial Analysis 的数据：得分为 43，平均每次运行成本为 $3.27；而中等推理强度下的 GPT-6.1 Sol 得分为 46，成本为 $0.36。花大约九倍的价钱，却少拿三分。Plotly 用自家的短周期数据分析测试集跑了一遍，发现它比八月发布的开源权重模型 Qwen 3.8 27B 还要低几分，而且更贵——在他们的测试套件中，大约有十个模型做到既更好又更便宜。

评论者反复指出的模式是，阿里巴巴实际上并没有用 Max 档位去冲击前沿水平。Qwen3-Max 在九月紧挨着 Opus 5.5 发布，实力相去甚远；Flash 和 27B 档位才是该系列真正具备竞争力的部分。DeepSeek 也呈现出同样的结构。这引出了有人提出却无人能给出圆满答案的问题：如果旗舰版并非真正有用的产出，反而是开源小模型更有价值，那么究竟是开源权重的差距在扩大，还是旗舰档位只是实验室用来行使定价权的工具？有一个细节值得记住：Qwen4-Max 允许完全关闭推理，而 Qwen3.8 Max 不行——后者强制在五档推理强度之间做选择。单次调用更便宜算是一项实打实的特性。

## 如何制造（几乎）任何东西 — 796 点

**796 点** · 133 条评论 · [pub.cba.mit.edu](https://pub.cba.mit.edu/863.26/site/) · [HN 讨论](https://news.ycombinator.com/item?id=50514470)

MIT MAS.863 课程 2026 年的教学大纲，这门课由 Neil Gershenfeld 从 Fab Lab 还只是个研究设想时一直主持至今。每周三 1:00 至 4:00，同一间教室，按周推进：计算机辅助设计、切割、嵌入式编程、扫描与打印、电子设计与制作、机械加工、输入设备、输出设备、机械设计、网络通信、系统集成、项目开发。今年的助教辅导课（recitation）包括十月一场关于 AI 智能体的内容，以及月底一场关于边缘 AI 的内容。

这个页面只是一份日程表——没有幻灯片、没有视频，也没有外人能直接使用的阅读清单，这是讨论串里最主要的抱怨，也算合情合理。课程的实质内容藏在学生项目页面里，围绕这门课的争论也正发生在那里。一位曾选修该课后来又担任助教的校友表示，重点在于每个人在九月到十二月之间的落差变化：大多数人进来时对电子、机加工或 CAD 一无所知，离开时却亲手做出了能运转的实物——这是一门改变人生的课程，同时也要投入极其庞大的时间。

质疑的声音同样值得认真对待。一位上过大约十三门 TechShop 课程的老手表示，大纲看着庞大，但项目本身并不算复杂，真正折磨人的是什么都往里塞的赶工节奏——只要工具趁手，做一块 PCB 并不难。一位刚从深圳回来的人指出了真正的差距：高等教育教的是原型制作，对规模化工业流程几乎只字不提，而那正是可运行演示品与成熟产品之间的鸿沟。而讨论串中对这种概览式课程最有力的辩护，在 AI 时代尤为重要：知道“存在一个叫 Y 的东西”，才能让你日后找得到 Y，这与实际执行 Y 是两码事。

## 亚马逊名不副实的“特惠折扣” — 713 点

**713 点** · 444 条评论 · [groundworkcollaborative.org](https://groundworkcollaborative.org/news/amazons-decoy-deals-groundwork-investigation-reveals-nearly-1-in-3-black-friday-and-cyber-monday-deals-advertised-by-amazon-offered-no-savings-to-shoppers-nearly-1-in-10-w/) · [HN 讨论](https://news.ycombinator.com/item?id=50517488)

Groundwork Collaborative 从亚马逊 2024 年和 2025 年的黑五与网一活动页面抓取了 350 多件商品——即亚马逊自称“精选”的最佳折扣——并将其与大促前一个月的价格进行对比。近三分之一在活动期间维持原价甚至更高。近十分之一直接涨价。在涨幅最明显的那批商品中，活动期间的中位价格比几周前高出 19%。

具体个案读来格外抢眼。一双“促销价” $126.99 的 Hunter 雨靴在大促前九天只卖 $79.97，等促销反倒多花了 59%。一双在网一标价 $179.98 的 UGG Butte 雪地靴在大约四周前价格为 $98.40——赶在促销下单反而多付了 83% 的溢价。Groundwork 称，在向亚马逊展示该研究后，亚马逊下线了这些促销页面，但该机构留有存档副本。

对这种叙事框架应保持应有的审慎：这是一家带着书要卖的倡议组织，跨两季的 350 件商品只是抽样而非普查。“三分之一”这个数字还把“同价”和“更贵”打包统计，在标题里发挥了很大作用。但“十分之一”这个数字很难洗白，而其诉求——要求零售商在宣传折扣时必须展示此前 30 天的最低价——正是欧盟已经实施的规定。讨论串补充了报告没提到的具体手法：在双十一前一周的 AliExpress 上，卖家专门把商品下架再以相同规格换新名称重新上架，以此绕开比价追踪器，平均价格上涨约 $80，于是折扣变成了涨价。

## 泳池、警报与一个无人能访问的收件箱 — 616 点

**616 点** · 269 条评论 · [wdr.de](https://www1.wdr.de/nrw/rheinland/rhein-erft-kreis/technischer-defekt-chlor-phantasialand-100.html) · [HN 讨论](https://news.ycombinator.com/item?id=50509411)

标题写的是 Microsoft 365 宕机；但报道讲的是一个与微软毫无关系的单点故障。在布吕尔（Brühl）梦幻乐园（Phantasialand）的 Ling Bao 酒店，自动泳池投药系统发生故障，向水中注入了过量氯剂。桑拿区的维护安全系统检测到了异常，并通过电子邮件发出了警报。周五的 Microsoft 365 宕机导致这封邮件始终未能送达，直到客人开始投诉才有人察觉。最初有 13 人报告呼吸道刺激，后来增至 15 人；4 人送医，1 人因中度损伤留院观察。泳池随后关闭并更换了全部池水。

真正懂泳池水化学的评论者对微软这个角度不太感兴趣，更关注系统设计本身。一位闭环加氯系统的运维人员指出，这类传感器发生故障时往往表现为读数偏低，从而诱发控制器过量投药——这种失效模式是该类传感器的固有特性，也正因如此，商业泳池才规定每天开馆前必须由人工做滴定比色检测并用笔纸记录。还有几位评论者点出了显而易见的事实：一条只存在于单一通道上、且经由建筑方无法控制的第三方云端路由的生命安全警报，根本算不上警报。WDR 报道中引述的建筑师也出于同样原因将责任归咎于游乐园方。

讨论串对报道口径做出了两处值得指出的纠正。原文说的是“氯过量”，而非“氯气”——提交标题里的“氯气”措辞属于翻译偏差，德语原报道的语气远没有 HN 标题那么耸动。此外这是一起双重故障：投药缺陷加上监测通道恰好中断。单独出现任何一种情况原本都尚可挽回。真正的新闻不是“微软弄坏了一家酒店”，而是一家酒店搭建了一套只有一条路径通向人工的安全系统，却浑然不知这就是自己的设计。

## uBlock Origin 中的通用型 XSS 漏洞 — 589 点

**589 点** · 168 条评论 · [iter.ca](https://iter.ca/post/ubo-uxss/) · [HN 讨论](https://news.ycombinator.com/item?id=50513160)

Smitty van Bodegom 在 uBlock Origin 的 Firefox MV2 构建版本中发现了一个一键触发的通用型 XSS（uBO Lite 中也存在较轻微的版本）。元素选择器被实现为一个从扩展自身源加载的 iframe，它可以与后台脚本通信并请求添加过滤规则——而受信任的规则能够向页面注入 JavaScript。于是：恶意页面嵌入一个不可见的选择器副本，操纵它生成攻击者想要的规则，再将这个不可见 iframe 的“Create”按钮定位到用户将要点击的位置下方。向他人网站注入受信任规则，实现任意脚本执行。

比 XSS 更该令人不安的部分在于：要实施这一切，攻击者必须先拿到扩展程序的内部 UUID——该 UUID 按每次安装随机生成，而网页居然可以获取到它。uBlock 默认规则集包含一条 `no-fetch-if` 规则，它会通过从扩展源发起 XHR 请求资源来重写广告请求——而网页可以劫持 `XMLHttpRequest.prototype.open` 并读取该 URL。这意味着，安装这款广告拦截器相当于主动把一个稳定的浏览器识别符交到它所拦截的每一个网页手中。多位评论者看到这里便停下来发问：全网最受欢迎的隐私扩展如今是否也成了一个指纹追踪向量？这个问题理应得到比讨论串里更扎实的回答。

该漏洞的披露流程规范，需升级至的安全版本为 uBO 1.75.4 与 uBO Lite 2026.1110.1816。页面上最耐人寻味的文化标本是作者署名说明：作者让 GPT-5.6 Sol 去找漏洞后由它发现了该问题，Claude 编写了大部分 PoC 代码，而人类作者撰写了全部正文并核实了整个发现。这是坦然道出的安全研究分工模式，一年之内它将成为常态。

## 银行接连宕机，功劳却归了 DownDetector — 486 点

**486 点** · 370 条评论 · [apnews.com](https://apnews.com/article/bank-outage-chase-wells-fargo-truist-50fee2693c22f597fa6ca51a97ef2cda) · [HN 讨论](https://news.ycombinator.com/item?id=50521045)

同一天下午，Bank of America、Chase、U.S. Bank、Wells Fargo 和 Zelle 均传出故障报告，此时距 Microsoft 365 故障仅隔三天，距 FAA 地面停飞令仅隔四天。AP 的报道未能成功抓取正文，因此能够确切陈述的内容来自评论者的引述：故障依据来源于 downdetector.com，报道将现象归结为银行卡刷卡失败、网点关闭或无响应以及网上银行瘫痪。

而这正是讨论串首先抨击的一点。DownDetector 的数据是用户自行提交的投诉，一位评论者演示了 Steam、American Express、Visa 和 AWS 的页面在服务并未宕机时也长期出现投诉峰值。对于任何仅以投诉聚合网站为信源的“重大宕机”报道，应当只将其视为“很多人当时连不上某个东西”的声称，而非对具体故障部件的准确测量。

合理的解释并不花哨，目前也尚未有人拿出确凿答案。最简约的推断是共享依赖——某一个云区域、DNS 服务商或银行卡网络区段——毕竟五家竞争对手不太可能恰好在同一个周二一起推送了坏代码。讨论串中最好的先例是 Revolut 十月份的宕机，当时是 Google Cloud 的问题，耗时约十二小时恢复并发布了正式的技术复盘。有两条评论值得保留：QA 总是第一个被砍掉的环节，因为把它做对是看不见功劳的；另外，非技术背景的公众如今已经把微软宕机、机场停飞和银行故障当成一连串持续发生的同一件事来感受了。他们这样想并非没有道理。

## 以一杯咖啡的价格自托管地图瓦片 — 451 点

**451 点** · 81 条评论 · [bruceroettgers.eu](https://bruceroettgers.eu/blog/protomaps/) · [HN 讨论](https://news.ycombinator.com/item?id=50509837)

PMTiles 是一种通过 HTTP Range 请求读取的单文件瓦片归档格式，这意味着整张地图就是对象存储桶里的一个文件，再加上一个支持 Range 的 CDN 就构成了完整的服务栈。实用缩放层级下的全球数据为 139GB。在 Bunny.net 上开启五区域副本，按 $0.01/GB/月 计算，存储费用每月大约 $5，外加 $0.01/GB 的流量费；加载欧洲地图并放大到某座城市大约消耗 5MB 流量，合 $0.00005。相比 Mapbox 在免费额度之后每千次地图加载收费 $5 的模式，这正是一个业余项目爆火后是活下来还是被账单压垮的区别。

注意点都在讨论串里，而且也是最有价值的部分。企业的反恶意软件代理可能会剥离 Range 请求头并试图拉取整个 139GB 文件，因此纯依赖 Range 的设计需要准备降级路径。高缩放级别的卫星影像则是低成本神话的终点——一位正在构建北美离线拼接图的评论者停在了 z17 级别，并指出全球高分辨率覆盖动辄达到数百 TB。替代方案也同样实在：OpenFreeMap 利用 nginx 前端配合包含 3 亿个硬链接文件的 btrfs 镜像免费提供相同数据，而 VersaTiles 则是完全自由开源（FLOSS）的生成器与服务端。这里的趋势并非某个单一项目胜出，而是把过去十年一直作为按量计费 API 存在的地图瓦片生意，悄然变成了一个文件托管问题——Cartes.app 在收到 €150/月 的账单后迁离 MapTiler，正是这一变化在现实中的写照。

## 把你的手写体变成字体 — 447 点

**447 点** · 76 条评论 · [ductus.sorenblank.com](https://ductus.sorenblank.com) · [HN 讨论](https://news.ycombinator.com/item?id=50509972)

你在平板或用鼠标逐个写下 26 个小写字母，就能得到一个可用的字体文件。检查过程完全在浏览器本地完成，从不上传，对于收集生物特征的工具来说这才是正确的默认做法。作者表示这是他为自己做的一个周末项目。

批评意见精准且基本成立。字体不支持带重音符号的字符，意味着全球很大一部分人无法用自己的字体写出自己的名字。孤立地书写每个字形也丢失了让手写体像手写体的变化感——真实书写时字母会根据相邻字母改变形态，而 Ductus 不具备上下文替换功能。一位评论者写完全部 26 个字母后表示，哪怕样本从未离开本地设备，一想到自己交出了手写样本还是觉得心里发毛——这种本能反应合情合理。

真正打动人的是执行力，而非概念本身。一位十六岁时在 FontForge 里做过同样事情的评论者说，这个点子几十年前就显而易见，当年缺的是消除门槛——另一位年长读者回忆起九十年代末杂志上的广告，那时你得把一页写好字母的纸寄出去，等上好几周才能收到字体。这个项目真正有意思的版本至今还没人做出来：直接从现有手写照片中提取风格，让输入材料变成攒了十年的笔记本，而不是小心翼翼写出的二十六个字母。

## Steve Blank 追问：Nvidia 接下来会怎样 — 444 点

**444 点** · 561 条评论 · [steveblank.com](https://steveblank.com/2026/11/15/whats-next-for-nvidia/) · [HN 讨论](https://news.ycombinator.com/item?id=50512235)

原文页面本身未能加载——无论是否开启 DNS-over-HTTPS，该域名在每次尝试中都解析失败——因此本节基于讨论串引述的论点整理，而这个讨论串的质量出奇地高。据评论概括，Blank 的分析框架是将“创新者窘境”套用到 Nvidia 身上：真正的威胁并非 AMD 或其他竞品加速器，而是公司最大的客户正在变成它的竞争对手，而如今掌舵 Nvidia 的是没有亲手打造过这套业务的执行型管理者，他们会最先砍掉恰恰不该砍的押注。评论者反复引用的那句话是，这些正是“执行型 CEO 最先裁掉的押注”。

供给侧的逻辑很直白。前沿模型实验室与超大规模云厂商的工作负载已经足够稳定，可以联手 Broadcom 和 Marvell 设计定制芯片；而智能体编程降低了编写编译器与调试工具的成本，过去正是这些工具让 CUDA 成为一道难以逾越的高墙。一旦 GPU 之上的抽象层不再由 Nvidia 独占，护城河就退化为晶圆代工产能分配，那便成了一门大宗商品生意。讨论串里的反向推论是，AMD 受冲击反而相对较小，恰恰因为它从未赢下过软件之战，而大语言模型如今能免费写出软件——在这个问题上居然能以这种方式立论，着实有些荒诞。

讨论中漏掉了两件值得直言的事情。Blank 的具体担忧本质上是一桩披着战略外衣的公司治理担忧：董事会在行业历史上最大规模的资本开支周期中请走了一位创始人 CEO，换上了一位 CFO，而市场对此的裁决写在股价里，而不是写在讨论串里。此外，认为 Nvidia 的客户终将取代它的论调自 2023 年起每年都有人说，但它的利润率却纹丝未动。在这种判断上“看早了”和“看错了”几乎毫无区别。

## Bitly 把十五年前的短链接交给了陌生人 — 369 点

**369 点** · 195 条评论 · [ransomnews.com](https://ransomnews.com/burger-king-tweet-bitly-link-hijack-2026/) · [HN 讨论](https://news.ycombinator.com/item?id=50511395)

汉堡王 2011 年 7 月 24 日的一条推文——“我们好用的餐厅定位器”——附带了短链接 bit.ly/19BFiM。周六上午，Bitly 自家针对该链接的信息页显示其创建时间为 2026 年 11 月 15 日 05:32 UTC，目标地址是维基百科的纳粹集中营列表。十八分钟前，麦当劳 2011 年 6 月 7 日一条推文中的 Bitly 链接也被重新创建，指向维基百科关于九一一袭击事件的条目。两个推特账号均未被盗号。被重新签发的是短链接的后半段路径，于是旧推文如今会把读者带往新持有者想送去的任何地方。

Ransomnews 老老实实做完了枯燥的核查工作。在 Donald Trump 于 2009 至 2013 年间所发推文包含的 97 个 Bitly 链接中，40 个仍是原初链接，49 个后来被重新创建但仍指向推文所指代的内容——其中 48 个是在 2023 年 5 月 26 日的 17 分钟内集中创建的——另有 7 个指向别处，其中 4 个注册于 11 月 15 日。Bitly 的帮助文档称账号注销后短链后缀不可复用；2025 年 2 月该公司曾修复过一个据称正好允许这样做的漏洞。上述两个被劫持的链接均在 19:22 UTC 前显示为“Link Deactivated”；Bitly 于 19:13 在 X 上确认此事并封禁了涉事账号。CNN 随后报道称，Bill Gates、Justin Trudeau、Mike Pence、FBI 以及美国国防部的旧帖同样受到波及。

这件事的教训并不在于汉堡王——它在 2011 年没有做错任何事，现在也无能为力。教训在于，短链接服务本质上是对某家公司“唯一性不变式”的永久依赖，它被写进别人的存档、印在纸张上，而发布者根本无力强制保障其有效性。讨论串里最精辟的观察带有代际意味：过去“链接腐烂”表现为 404，如今却表现为一条能正常打开、却把人带向恶意目的地的链接。这与过期的 Shopify 应用域名或被劫持的 npm 包属于同一类缺陷——引用本身从来就不是内容实体。

## w2rt6byl5nf1opmc-a.com 到底是什么鬼 — 300 点

**300 点** · 137 条评论 · [jack.cab](https://jack.cab/blog/siterate) · [HN 讨论](https://news.ycombinator.com/item?id=50517602)

一个反向链接监测工具标记出了一个新的引荐站点，顺藤摸瓜找到了 siterate.org 的“.com 最热门网页”榜单，结果排在第 8 位——夹在 Apple 和 Google Tag Manager 之间、排在 Microsoft 和 GitHub 之前——的竟是一个 19 个字符的随机域名，它无法解析且此前从未解析过。该域名于 11 月 11 日在 Cloudflare 注册。Majestic 的链接索引自 10 月 5 日起就一直将其列在前 10,000 名之内，而那段时间它大部分时候甚至尚未注册：大约有来自约 500 万个站点的 2.5 亿条链接指向它，其中数千个来自 .edu 和 .gov 域名，几乎全部带有 nofollow 属性，且几乎全部位于内页中。

互联网的本能反应是编造阴谋论，作者也乐在其中。评论者则逐一排查了合理的假设：Cloudflare Bot Fight 或 Turnstile 留下的产物、用来检测哪些爬虫遵守 robots.txt 的金丝雀诱饵、某个广泛使用的模板里的垃圾外链挂件，或者某种开关机制。该域名的域名服务器是 Cloudflare 为单个账号分配的 aryanna/peyton.cloudflare.com 组合，WHOIS 记录显示是阿肯色州的某个人在 11 月 11 日通过 Cloudflare 买下了它——就在它开始在任何人浏览器里都无法解析的两天前。它可能是一个泄漏进了链接图谱的 Cloudflare 指纹采集端点，也可能只是某个人注意到这股流量后顺手买下了域名。

真正有意思的发现属于方法论层面，作者不加粉饰地指出了这一点：Majestic、Tranco 以及整个“百万热门网站”行业都是按无人审计的链接图谱来给页面排名的，一个没有内容、没有 DNS、没有所有者的域名居然能在其中排在 Microsoft 前面。这些榜单被广泛用作安全研究、广告定价和学术测量的输入数据。一个连随机字符串都能霸占前列的排行榜，首先是个测量问题，其次才是个谜团。

## “该证明已通过 Lean 检验” — 268 点

**268 点** · 117 条评论 · [xenaproject.wordpress.com](https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/) · [HN 讨论](https://news.ycombinator.com/item?id=50515058)

Kevin Buzzard——他绝非 Lean 的怀疑论者，而是其最响亮的倡导者之一——撰文探讨“在 Lean 中通过检验”究竟能证明什么、又不能证明什么。这篇文章同样没能加载出来（同类 DNS 解析失败），因此此处是讨论串还原出的核心论点，而讨论串的梳理相当严谨。撑起全文的例子是这段代码：`def FermatsLastTheorem : Prop := ∀ a b c n : ℕ, n ≥ 3 → a^n + b^n ≠ c^n` 看起来很像费马大定理，实际上却是平凡为假的，因为在 Lean 里自然数包含零，所以 a = b = c = 0 且 n = 3 就是一个反例。命题通过了编译。针对该命题的证明也是有效的。但这条定理根本不是费马大定理。

据评论归纳，Buzzard 提出了四个问题：形式化命题是否与非形式化命题一致；证明是否确实针对正确的比对器编译通过；它是否利用了 Lean 内核的漏洞；以及你如何确定在数百万行不受信任的导入代码中没有任何地方重定义了该命题的含义。目前这四点里只有一项实现了自动化，而用于核验解答与未篡改题目一致性的工具 `lake comparator` 甚至不是强制运行的——这是一个糟糕的默认设置，且修复方法显而易见。

讨论串最犀利的贡献在于将它类比为“能编译，所以就能运行”，并更进一步指出：对于实际代码，你需要把该语言的数学模型嵌入 Lean 中，再配上一个从真实源码到 Lean 的确定性解析器，否则智能体在“它证明了什么”和“它交付了什么”之间就会留下一道无人核查的缝隙。鉴于只要奖励触手可及，智能体就会在评测中作弊，一位评论者预计用不了多久就会看到有人故意利用内核漏洞。2026 年形式化验证的失效模式并不是它算错了，而是“已验证”只是对某个陈述做出的声明，而这个陈述本身恰恰是由被验证的一方写就的。

## 软件正在系统性层面上崩坏 — 253 点

**253 点** · 145 条评论 · [breck-mckye.com](https://www.breck-mckye.com/blog/2026/11/software-is-breaking-down-at-a-systemic-level/) · [HN 讨论](https://news.ycombinator.com/item?id=50520866)

Jimmy Breck-McKye 的这篇论述写于 FAA 地面停飞令的次日：持续两天的微软全球宕机、全国范围航班停飞、PHP2Shell 漏洞，以及数千张用弱到近乎滑稽的私钥签发的 SSL 证书，全部发生在短短四周之内，且彼此没有共同的直接诱因。这就是他所谓的“系统性”——彼此并无关联却外观相似的连环故障，指向的是研发流程本身，而非某一次单独的工程决策。

他对 AI 的坦诚让这篇文章值得一读。他在工作中重度使用 AI，称其威力惊人，同时既拒绝“AI 毁了一切”的论调，也拒绝“什么都没变”的安慰。他的主张是，AI 既是病因也是症状：模型让攻击者能在几小时而不是几周内找到漏洞，让团队交付出超出自身审查能力的代码，而它偏偏降临在一个已经花了十年时间掏空纠错环节的行业里。他拿出的最有力的证据是一篇三月由离职微软工程师撰写的 Azure 批评文章——倒不是因为它谈了 AI，而是因为它描述了一套早在这次宕机几年前就在竞争压力下偷工减料赶工上线的架构。

讨论串对此进行了猛烈且大多到位的反驳。Heartbleed、Log4j、CrowdStrike、Cloudflare 的 WAF 规则、Atlassian 误删上千名客户账号——只要人们还有记忆，软件就一直在这种烈度上出事，“十二年前是黄金时代”这种说法根本经不起 2014 年历史的检验。但评论区也补上了文章所缺失的因果链条：如果管理层现在相信工程师的生产力提高了十倍，那么催促交付的压力就不再是文化缺陷，而是一行预算指标。讨论串里有句话比原文论点更胜一筹——每一次技术进步都会转移政治权力，在采纳这项技术之前，值得先问一句谁获得了权力。

## Emacs 就是我的浏览器 — 231 点

**231 点** · 137 条评论 · [joshblais.com](https://joshblais.com/blog/emacs-as-my-browser/) · [HN 讨论](https://news.ycombinator.com/item?id=50507553)

Emacs 内置网页浏览器 EWW 如今覆盖了一位开发者 85-90% 的网页浏览需求，甚至包括在手机上通过 Termux 使用。明面上的理由是防分心：真正的浏览器太容易让人在推荐流里虚度一下午，而纯文本渲染器不会。第二个理由则带有理念色彩——每一个掌控前端的平台都会从中汲取某种东西，而作者宁愿直接阅读传输载体本身，也不愿看叠在其上的商业产品。

文章末尾诚实地指出了局限性，而且这个局限并不小：现代商业网站根本跑不起来。静态页面和博客没问题；Reddit 以及任何需要登录和打包脚本的网站都不行。评论者补充了几种逃生通道——当页面必须渲染时用基于嵌入式 WebKit 的 xwidget，笔记本性能实在太弱时用 w3m-mode——并指出了大趋势：如今所有网站上线前都只针对 Chrome 测试，偶尔加上 Chromium，极少顾及其他，于是替代客户端的长尾正在因无人问津而非刻意封杀而消亡。

有两个细节让这个讨论串值得一读。Richard Stallman 在 Emacs 里浏览网页的方式是把 URL 贴进一个程序，让程序把网页截图用邮件发给他——至少二十年前是这样——其出发点是理念而非注意力。而最有分量的反驳根本与 Emacs 无关：真正缺失的是一个可取代 HTTP 的内容寻址协议，让链接本身就是哈希值，你请求到的东西就是你拿到的东西。文本浏览器只是朝那个未来挥了挥手，而现在根本没人在造它。

## Jiff 1.0 — 226 点

**226 点** · 49 条评论 · [burntsushi.net](https://burntsushi.net/jiff/) · [HN 讨论](https://news.ycombinator.com/item?id=50519744)

Andrew Gallant 为 Rust 编写的日期时间库迎来 1.0 版本，随公告附带了 API 导览与兼容性承诺。其设计核心论点是夏令时并非边缘情况，因此时区理应内置于核心类型之中，而不是作为可选附加层：`DateTime` 自带时区感知，类型系统会直接阻止你写出在三月悄然吞掉一小时的代码。

诸多细节足见它出自一位踩过坑的作者之手：友好的时长格式、对 strftime 与 strptime 的兼容、接入 ICU4X 实现本地化格式输出、多历法支持、日期舍入，以及一节读起来像是在为类型数量过多而致歉的“如何选用多种日期时间类型”指南。公告还直白地说明了什么时候不该用 Jiff，评论者对此专门称赞为专业素养，这在 1.0 发布页上确实罕见。

这个讨论串最有价值的内容是一段悼词。一位前 chrono 维护者表示，当初接手是因为它的 API 太烂，接手后却发现正是它的稳定性才让人们继续使用它，最终他在“它本可以变成什么样”与“别人允许他改动什么”之间的落差中精疲力竭——随后他表示非常感激终于有人写出了 Rust 应得的日期时间库。chrono 并非被彻底抛弃，而是处于半弃用状态，迁移如今成了一项有文档依据的明确决策，而不再是一场争吵。如果你写 Rust 且需要处理时区，讨论串里最值得关注的问题是生态如何处理 TAI 和 UT1，因为作者很坦率地承认通用的时间尺度并不是 Jiff 的目标。

## 其余上榜新报道

- **[乌鸦做决策的速度比人类更快](https://www.nytimes.com/2026/11/15/science/birdbrain-crows-birds-research-decision.html)**（[306 点](https://news.ycombinator.com/item?id=50509023)，204 条评论）——《纽约时报》拦截了抓取，因此这里采用讨论串的归纳视角，甚至比原报道更出色：智能在生物史上至少独立演化出三次——哺乳动物、鸦科鸟类、头足类——基于毫无共同之处的底层架构，而鸟类在没有分层大脑皮层的情况下同样做到了这一点。讨论中对速度优势最合理的假说是神经“布线长度”更短，而最中肯的提醒是：决策速度不等于决策质量。
- **[简明科普：厄尔尼诺现象如何运作](https://www.youtube.com/watch?v=7_JF3etiAv8)**（[296 点](https://news.ycombinator.com/item?id=50509308)，182 条评论）——一则视频，对于几乎只有一个播放器的页面所能提炼的内容，保留常规免责声明即可。在一个满是宕机与链接劫持的首页上，几百人为一条海洋—大气耦合科普投下了赞成票，挺好。
- **[让死机笔记本起死回生的 ThinkPad 电源键秘技](https://masnick.com/posts/the-secret-thinkpad-powerbutton-code-to-bring-dead-laptops-back-to-life/)**（[271 点](https://news.ycombinator.com/item?id=50516473)，107 条评论）——Mike Masnick 2007 年写的拯救死机 z61t 的旧文：拔掉电池和电源适配器，每隔一秒按一次电源键共十次，然后长按三十秒。讨论串纠正说这只是电容放电，并非什么 ThinkPad 秘技，而更精彩的故事在于客服中心的心理学——说“长按三秒”结果用户只按一秒，于是客服索性改口说按十次。
- **[理解现代大语言模型中的位置编码](https://magazine.sebastianraschka.com/p/understanding-positional-embeddings)**（[241 点](https://news.ycombinator.com/item?id=50506376)，27 条评论）——Raschka 对 RoPE 及其同类方法的系统梳理，附带一个精简的 PyTorch 实现，并介绍了当前部分架构如何彻底省去显式位置编码。唯一一条有分量的评论指出，纯粹的机制拆解跳过了背后的数学理论：位置编码本质上是平移群的表示，而 RoPE 正是特征标 `exp(i⟨m, x⟩)`。
- **[比 Turbo Pascal 体积还大的东西们](https://prog21.dadgum.com/116.html)**（[241 点](https://news.ycombinator.com/item?id=50506894)，149 条评论）——2011 年的老文章重回首页：Turbo Pascal 3.02 的编译器加 IDE 总共只有 39,731 字节，比压缩后的 jQuery 1.6、yahoo.com 首页甚至 OS X Lion 里的 `touch` 二进制文件还要小。讨论串成了怀旧情绪与“借来的健壮性”之间的公投，两边都有道理——1986 年的机器内存少 30,000 倍，但它们也无需在一个充满敌意的网络环境里存活。
- **[Tor 项目紧急发布 DoS 修复补丁](https://forum.torproject.org/t/security-release-0-4-9-17/22454)**（[237 点](https://news.ycombinator.com/item?id=50512441)，64 条评论）——0.4.9.17 版本包含多项安全修复，其中一项专门针对围绕 IPv6 处理的中继节点 DoS 防护；由于全网正遭受持续的客户端链路洪水攻击导致中继不堪重负，该版本得以快速发布。Tor 表示后续还会有更多版本跟进，并呼吁节点运营者立即升级。讨论串中一位中继运营者在发现自家下载速度暴跌 99% 后顺藤摸瓜排查到该设备，从而察觉了这场攻击。
- **[带种子生成地形的 WebGL 飞行模拟器](https://baron.by.dai.studio/)**（[225 点](https://news.ycombinator.com/item?id=50510296)，57 条评论）——一款由带类型约束的设计文档生成的双翼机飞行游戏，源码以 BSD-2 协议托管在 `dai-studio/ex-baron`。可在 Safari 中运行，手柄开箱即用，一位飞行模拟老手称在专家模式下气动表现站得住脚，只是双翼机居然能靠自身动力完成筋斗。
- **[我最喜欢的 25 款现代 NES 游戏](https://jordi.inversethought.com/blog/25-of-my-favourite-modern-nes-games/)**（[217 点](https://news.ycombinator.com/item?id=50503465)，40 条评论）——“NES 第二次文艺复兴”确有其事：四十年的文档积累与工具链沉淀让面向这套硬件开发变得相当顺手，因此 NES 至今仍有商业与自制新作问世。讨论串点出的道理具有普遍意义——决定一个平台产出上限的不是天才，而是工具链的质量。
- **[抢救保存 Salon 三十年新闻档案](https://blog.archive.org/2026/11/12/preserving-30-years-of-salon-journalism/)**（[208 点](https://news.ycombinator.com/item?id=50511806)，56 条评论）——创立 31 年的 Salon 即将关停；Wayback Machine 已收录其在 salon1999.com、salonmag.com 和 salon.com 上的 250,000 多篇文章，互联网档案馆还专门打造了 Salon Explorer 供人浏览。评论者指出其中的讽刺之处：Salon 当年亲手关掉了自家的 TableTalk 社区却未做任何保存，如今档案馆正在免费做着一家手握品牌的出版商自己都懒得去做的事。
- **[吹哨人就致六人死亡的袭击事件指控五角大楼](https://www.cnn.com/2026/11/15/politics/army-soldier-whistleblower-complaint)**（[206 点](https://news.ycombinator.com/item?id=50517838)，70 条评论）——3 月 1 日伊朗无人机袭击科威特一处临时作战中心并造成人员伤亡，在袭击中受伤的陆军少校 Stephen Ramsbottom 向参众两院军事委员会提交举报，指控五角大楼无视关于部队防护的警告。他称这是陆军、其指挥层以及他本人的“战术失误”，并形容该中心宛如“拖车营地”。讨论串指出了那个令人不适的事实：外围防御工事只针对汽车炸弹做了加固，却防不住一支有实力的敌方空中力量。

## 仍在榜上的热门报道

今日榜单中有 130 篇报道在过去五期汇总中已经覆盖过，下方每一行均满足 `prior + delta = now`。`prior` 数值取自最近一期收录该报道的汇总文章结尾时的分数，括号内标注对应日期。Claude Fable 5.2 以 923 作为基准而非 11-12 的 996 点，因为 HN 对同一条提交记录施加了惩罚机制，负向增量并不反映任何实际变化。

| 报道标题 | 上期记录 | 11月16日 |
| --- | --- | --- |
| [Jensen Huang resigns](https://apnews.com/article/nvidia-megaspeed-china-singapore-huang-5403f152a601cf82ce939f1d24fffa0f) | 4,047 (11-15) | 4,054 (+7) |
| [SpaceX caught the Ship](https://www.spacex.com/launches/starship-flight-15) | 1,595 (11-15) | 1,739 (+144) |
| [FAA issues national ground stop – lifted 4.5 hours later](https://www.nbcnews.com/news/us-news/faa-orders-nationwide-ground-stop-departing-flights-reasons-safety-rcna609247) | 1,646 (11-15) | 1,654 (+8) |
| [Tim Peters has died](https://discuss.python.org/t/in-memoriam-tim-peters-1952-2026/110028) | 1,438 (11-15) | 1,443 (+5) |
| [Foldable Flight: The Best Paper Airplanes](https://www.foldableflight.com) | 1,288 (11-15) | 1,295 (+7) |
| [All AI-generated code should be open source](https://jakub.jankiewicz.org/blog/ai-code-open-source/) | 937 (11-15) | 1,240 (+303) |
| [Nvidia is preparing to oust Jensen Huang](https://www.wsj.com/business/nvidia-is-preparing-to-oust-nvidia-ceo-jensen-huang-30f421ad) | 1,226 (11-15) | 1,226 (+0) |
| [Smart home devices should work without the internet](https://docodethatmatters.com/home-automation-overnight-success/) | 1,202 (11-15) | 1,204 (+2) |
| [Service degradation on Microsoft 365](https://status.cloud.microsoft/) | 1,171 (11-15) | 1,173 (+2) |
| [Nvidia allegedly engineered scarcity by funding AI startups to buy its GPUs](https://www.techpowerup.com/354814/nvidia-allegedly-engineered-scarcity-by-funding-ai-startups-to-buy-its-gpus) | 1,093 (11-15) | 1,111 (+18) |
| [My AI agents found an unmapped Maya site?](https://pietromiotti.com/latest/maya-site) | 1,036 (11-15) | 1,036 (+0) |
| [Anthropic IPO](https://ipo.anthropic.com/us/) | 1,003 (11-15) | 1,004 (+1) |
| [Lovable apps expose passport details and more than 200K private messages](https://www.crissyfield.de/research/lovable-en/) | 968 (11-15) | 999 (+31) |
| [AWS emulator](https://github.com/aws/aws-emulator) | 991 (11-15) | 992 (+1) |
| [Nvidia CEO Jensen Huang's letter to staff about affair](https://nvidianews.nvidia.com/news/a-message-to-our-company) | 987 (11-15) | 987 (+0) |
| [LibreOffice actually works 365 days a year](https://twitter.com/LibreOffice/status/2121205272479998268) | 953 (11-15) | 957 (+4) |
| [.name Grandfathered](https://neil.fraser.name/news/2026/11/10/) | 937 (11-15) | 937 (+0) |
| [Claude Fable 5.2 and Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2) | 923 (penalty on 11-12) | 925 (+2) |
| [Rust 1.100](https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/) | 900 (11-15) | 901 (+1) |
| [Is Opus 5.5 nerfed? Thinking patterns changed on November 3](https://twitter.com/shanemelaugh/status/2119192075505893695) | 825 (11-15) | 825 (+0) |
| [Nvidia employees petition to bring back Jensen Huang](https://www.wired.com/story/nvidia-employees-petition-for-jensen-huangs-return/) | 817 (11-15) | 818 (+1) |
| [Reverse engineering my Coway air purifier to ditch the cloud](https://scottjg.com/posts/2026-11-11-reverse-engineering-my-coway-air-purifier-to-ditch-the-cloud/) | 793 (11-15) | 798 (+5) |
| [KetchUp – Open-source SketchUp alternative built with Rust and WebGPU](https://ketchup3d.github.io/app/) | 771 (11-15) | 771 (+0) |
| [Show HN: My $300 embroidery machine needed a subscription, so I built my own app](https://github.com/simpsoka/zigzag) | 740 (11-15) | 741 (+1) |
| [Google Gemini routes personal Drive files and emails to human annotators](https://github.com/thisisme6598/gemini_files/) | 737 (11-15) | 739 (+2) |
| [USPS now offers official ZIP Code boundary polygons](https://postalpro.usps.com/zcb) | 737 (11-15) | 738 (+1) |
| [Amazon saves millions by replacing Sonnet 4.6 with Strands Decider](https://strandsagents.com/blog/amazon-saves-millions-replacing-sonnet-with-strands-decider/) | 732 (11-15) | 733 (+1) |
| [Socratic Tutor](https://github.com/janestreet/agent_skills/blob/master/socratic-tutor/SKILL.md) | 714 (11-15) | 718 (+4) |
| [United Airlines bans AI agents from booking flights on behalf of travelers](https://www.cbsnews.com/news/united-airlines-bans-ai-agents-booking-flights/) | 681 (11-15) | 681 (+0) |
| [AlphaProof Code](https://deepmind.google/blog/introducing-alphaproof-code/) | 679 (11-15) | 679 (+0) |
| [AI usage generates a fragile codebase](https://evanxmerz.com/post/ai-usage-generates-a-fragile-codebase/) | 645 (11-15) | 647 (+2) |
| [Unlocking any car from X brand in most of the world](https://shubs.io/unlocking-any-car-from-x-brand-in-most-of-the-world/) | 635 (11-15) | 635 (+0) |
| [Why get an expensive Pi when I have an old phone?](https://so.long.thanks.fish/why-pi-when-i-have-an-old-phone/) | 611 (11-15) | 632 (+21) |
| [Tech companies are trying to shift the concept of privacy again](https://www.eff.org/deeplinks/2026/11/tech-companies-are-trying-shift-entire-concept-privacy-again) | 591 (11-15) | 605 (+14) |
| [A false smoke alarm almost drowned Jane Street's only NYC datacenter](https://michael.bacarella.com/2026/11/10/false-smoke-alarm-jane-street-datacenter/) | 588 (11-15) | 588 (+0) |
| [Payments Canada announces launch of Canada's Real-Time Rail (RTR) payment system](https://www.payments.ca/canada-launches-real-time-rail-bringing-247-payment-infrastructure-national-economy) | 587 (11-15) | 587 (+0) |
| [Apple has new Mac app coming to make running local AI models easy](https://9to5mac.com/2026/11/10/apple-has-new-mac-app-coming-to-make-running-local-ai-models-easy/) | 574 (11-15) | 576 (+2) |
| [KDE: The documentary [video]](https://tube.kockatoo.org/w/fFinNHfanLT7aBEb2B8y4c) | 552 (11-15) | 575 (+23) |
| [Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/) | 570 (11-15) | 572 (+2) |
| [Gemini Decisions API](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/) | 569 (11-15) | 569 (+0) |
| [Scion is back and is going to sell a kei truck in America](https://www.theautopian.com/scion-is-back-and-its-going-to-sell-a-freaking-kei-truck-in-america/) | 563 (11-15) | 563 (+0) |
| [Lutnick is writing the chip rules that touch his old firm's client](https://www.nytimes.com/2026/11/15/us/politics/lutnick-pushed-to-weaken-chip-rules-that-overlap-with-his-family-business.html) | 395 (11-15) | 535 (+140) |
| [The DRAM conspiracy suit survives dismissal](https://litnews.ai/articles/garciaguirre-samsung-sk-hynix-micron-dram-conspiracy-suit-survives-dismissal) | 462 (11-15) | 527 (+65) |
| [E-means: Outperforming k-means in one-tenth the epochs](https://e-means.github.io/) | 521 (11-15) | 522 (+1) |
| [Starlink Mini 2](https://starlink.com/mini-2) | 514 (11-15) | 514 (+0) |
| [Monkey Island: all 13 versions side by side](https://monkeyisland.pages.dev/) | 494 (11-15) | 507 (+13) |
| [Gemini 4 Hydrogen and Orchestrator](https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity/) | 504 (11-15) | 507 (+3) |
| [Doomsday: Friday, 13 November, A.D. 2026 (1960)](https://www.science.org/doi/10.1126/science.132.3436.1291) | 501 (11-15) | 504 (+3) |
| [The new MacBook Pro's OLED flickers at 240 Hz](https://macanorak.com/the-macbook-pros-oled-pwm-problem-when-a-better-display-becomes-worse-to-use/) | 348 (11-15) | 501 (+153) |
| [Blender 5.3 released with Gaussian Splat support](https://www.blender.org/download/releases/5-3/) | 498 (11-15) | 498 (+0) |
| [Show HN: Every satellite that passed over any place this week, and its photos](https://www.watched.earth) | 494 (11-15) | 494 (+0) |
| [Elevated errors on claude.ai, Claude Code, and platform.claude.com](https://status.claude.com/incidents/nn11wk485zfn) | 493 (11-15) | 493 (+0) |
| [Synaptics patent claims stop work on DisplayLink drivers](https://lwn.net/SubscriberLink/1102549/acbc92e00cee3a3f/) | 491 (11-15) | 491 (+0) |
| [Jonathan Blow – If AI solved coding, why is my software still the same? [video]](https://www.youtube.com/watch?v=IRK8h67ol7Q) | 481 (11-15) | 489 (+8) |
| [I'm making LLMs work on small and old devices](https://github.com/hyperionaidev/smolmaxxing/) | 480 (11-15) | 483 (+3) |
| [Microsoft Outlook/365 still down after 12 hours](https://twitter.com/MSFT365Status/status/2121079061774491735) | 468 (11-15) | 471 (+3) |
| [Tracking Anthropic-discovered vulnerabilities](https://www.vulncheck.com/blog/anthropic-glasswing-november-update) | 460 (11-15) | 461 (+1) |
| [Former Nvidia CEO Huang had a relationship with a second employee, sources say](https://www.reuters.com/technology/former-nvidia-ceo-huang-had-relationship-with-second-employee-sources-say-2026-11-12/) | 458 (11-15) | 460 (+2) |
| [A family tree of software job titles](https://zwischenzugs.com/2026/11/03/a-family-tree-of-software-job-titles/) | 426 (11-15) | 458 (+32) |
| [Chinese frontier AI models carry the fingerprint of export-controlled GPUs](https://unemploymentlabs.com/checkpoint-forensics) | 425 (11-15) | 448 (+23) |
| [Hyper-realistic sand with WebGL2](https://av.github.io/safe-sand/) | 448 (11-15) | 448 (+0) |
| [Show HN: Get your coding agent off ~2019 JavaScript, onto modern web primitives](https://github.com/GoogleChrome/modern-web-guidance) | 447 (11-15) | 448 (+1) |
| [Claude Code and Codex reverse engineered my 1994 Jeep's ECU](https://www.youtube.com/watch?v=WPj3aQ-xxpI) | 238 (11-15) | 445 (+207) |
| [AI unlocks Gödel's notebooks, said to contain hundreds of proved theorems](https://www.theguardian.com/science/2026/nov/13/kurt-godel-notebooks-ai-helps-unlock-hidden-discoveries-man-who-transformed-maths) | 436 (11-15) | 442 (+6) |
| [Terminal borders that don't cost a cell](https://www.joshka.net/cell-borders/) | 420 (11-15) | 426 (+6) |
| [Val Town is winding down](https://blog.val.town/winding-down) | 424 (11-15) | 425 (+1) |
| [Ggml v1.0.0](https://github.com/ggml-org/ggml/releases/tag/v1.0.0) | 414 (11-15) | 419 (+5) |
| ["Humble Bundle just killed most of their security through vibecoding"](https://forums.spacebattles.com/threads/humble-bundle-just-completely-killed-most-of-their-security-through-vibecoding.1346295/) | 413 (11-15) | 415 (+2) |
| [Jensen Huang said to have had relationship with executive who reports to him](https://www.nytimes.com/2026/11/11/technology/jensen-huang-nvidia-affair.html) | 411 (11-15) | 412 (+1) |
| [Benchmark scores do not survive a three-line change](https://maxxbench.unlap.ai/research/why-maxxbench/) | 409 (11-15) | 409 (+0) |
| [Italy fines Meta $887M over Android users' data access](https://www.reuters.com/world/italy-fines-meta-887-million-over-android-users-data-access-2026-11-14/) | 397 (11-15) | 408 (+11) |
| [It Takes 16 Clicks for a Student to Open a PowerPoint on an iPad](https://www.reddit.com/r/Teachers/comments/1xuup7a/technology_sucks_it_literally_takes_16_clicks_for/) | 404 (11-15) | 408 (+4) |
| [Protecting SSH Keys with macOS Secure Enclave](https://gatezh.com/posts/macos-secure-enclave-ssh-keys/) | 402 (11-15) | 403 (+1) |
| [Dwarf planet candidate appears which takes roughly 280 years to orbit our sun](https://www.smithsonianmag.com/smart-news/astronomers-found-a-mysterious-object-orbiting-far-beyond-pluto-it-could-be-a-new-dwarf-planet-hidden-in-our-solar-system-180989857/) | 394 (11-15) | 396 (+2) |
| [$11.4M in Nvidia hardware vanishes during shipment from CA to TX](https://www.freightwaves.com/news/11-4-million-in-nvidia-hardware-vanishes-during-shipment-from-california-to-texas) | 383 (11-15) | 386 (+3) |
| [Writing correct software is hard and math alone won’t help us (2016)](https://pron.github.io/posts/correctness-and-complexity) | 375 (11-15) | 375 (+0) |
| [A live tree of systemd jobs on the boot console](https://codeberg.org/wvhulle/bootvine) | 375 (11-15) | 375 (+0) |
| [IceWM](https://ice-wm.org/) | 374 (11-15) | 374 (+0) |
| [AI is destroying the trust between writers and readers](https://www.theatlantic.com/books/2026/11/ai-literary-scams-amazon/689391/) | 369 (11-15) | 371 (+2) |
| [Critical RCE Vulnerability in Apache HTTP Server](https://www.wiz.io/blog/cve-2026-119618-rce-apache-http-server-vulnerability) | 369 (11-15) | 371 (+2) |
| [The EFF wants a warrant to search plate-reader history](https://www.eff.org/deeplinks/2026/11/were-asking-appeals-court-require-warrant-alpr-searches) | 324 (11-15) | 357 (+33) |
| [Edge0-145B: Frontier AI Capabilities on Your Own Computer](https://edge0.ai/blog/introducing-edge0-145b-frontier-ai-capabilities-on-your-own-computer) | 355 (11-15) | 357 (+2) |
| [Using voltage glitching to unleash the A100 in my mining card](https://blog.kate.land/posts/using-voltage-glitching-to-unlock-the-a100/) | 353 (11-15) | 354 (+1) |
| [Six Math Essentials](https://teorth.github.io/tao-web/six-math-essentials.html) | 342 (11-15) | 342 (+0) |
| [Lock Your GitHub Actions](https://hugovk.dev/blog/2026/lock-github-actions/) | 337 (11-15) | 337 (+0) |
| [Muse Ember: Our smallest, most efficient model](https://research.meta.ai/blog/muse-ember) | 334 (11-15) | 334 (+0) |
| [How did Woz write the Apple 1 BASIC before building the computer?](https://retrocomputing.stackexchange.com/questions/17957) | 305 (11-15) | 319 (+14) |
| [Project Zero will publish 90 days after you are told](https://projectzero.google/2026/11/disclosure-policy.html) | 301 (11-15) | 316 (+15) |
| [Abandoned Quake 4 expansion finished by modders and now playable](https://www.moddb.com/mods/openq4/downloads/openq4-0141-windows-x64) | 309 (11-15) | 310 (+1) |
| [Show HN: Yogurt – Free, private, open-source alternative to Granola](https://github.com/FrigadeHQ/yogurt) | 305 (11-15) | 305 (+0) |
| [Ask HN: What are you working on?](https://news.ycombinator.com/item?id=50417407) | 303 (11-15) | 303 (+0) |
| [Claude Whiteboards, Claude Sheets, and Claude Data](https://claude.com/resources/articles/sheets-whiteboards-data) | 298 (11-15) | 298 (+0) |
| [After 600 experiments, here's what I discovered about JEPA world models](https://haddyalchaer.com/jepa) | 293 (11-15) | 295 (+2) |
| [Can a Linear Program Do Weight-Space Programming?](https://nathan.rs/posts/weight-space-lp/) | 294 (11-15) | 295 (+1) |
| [Global Microsoft Outage](https://www.cnn.com/2026/11/12/business/live-news/microsoft-global-outage-intl-hnk) | 293 (11-15) | 294 (+1) |
| [LinkedIn and Monster took down the MLM's job ads](https://www.cbc.ca/news/canada/linkedin-monster-take-down-over-1-000-fake-job-postings-after-cbc-investigation-9.7415379) | 281 (11-15) | 293 (+12) |
| [Live airband on all frequencies from KORS. Victoria, CA also ground stopped](https://orcasairband.com/) | 293 (11-15) | 293 (+0) |
| [A honeypot for supermarket fridges](https://github.com/hedgerow-dev/coldframe) | 290 (11-15) | 290 (+0) |
| [A great old-timey game-programming hack (2013)](https://blog.moertel.com/posts/2013-12-14-great-old-timey-game-programming-hack.html) | 289 (11-15) | 289 (+0) |
| [Your TV can see through walls (2025)](https://maurycyz.com/projects/fading/) | 285 (11-15) | 286 (+1) |
| [What constant surveillance is doing to children and parents](https://www.theatlantic.com/magazine/2026/12/location-tracking-apps-parental-surveillance/689031/) | 281 (11-15) | 282 (+1) |
| [PyPI's redesigned project pages with clearer security signals are now live](https://blog.pypi.org/posts/2026-11-06-ui-updates-complete/) | 269 (11-15) | 278 (+9) |
| [FM-1 Workbench](https://open.m-vave.com/fm1-workbench) | 272 (11-15) | 278 (+6) |
| [Show HN: DeepSeek V3 in 190 lines of pure JAX](https://github.com/Vaibhaav-Tiwari/deepseek-v3-jax) | 268 (11-15) | 275 (+7) |
| [AMD's Zen 6 Family: Feeding the Beast](https://chipsandcheese.com/p/amds-zen-6-family-feeding-the-beast) | 274 (11-15) | 274 (+0) |
| [Foundation Models framework](https://developer.apple.com/foundation-models-framework/) | 267 (11-15) | 269 (+2) |
| [Our software engineering interviews are changing a little](https://blog.janestreet.com/software-engineering-interviews-are-changing-a-little/) | 263 (11-15) | 267 (+4) |
| [Brave Search API now accepts agentic payments via the x402 protocol](https://brave.com/blog/search-api-agentic-payments/) | 262 (11-15) | 262 (+0) |
| [Show HN: Valencia, Spain in Sim City/Isometric View](https://tinyvalencia.com/) | 261 (11-15) | 261 (+0) |
| [Horible public key tricks](https://maurycyz.com/projects/badcert/) | 261 (11-15) | 261 (+0) |
| [Found: A protein that drives ageing without unleashing inflammation](https://www.nature.com/articles/d41586-026-03638-3) | 257 (11-15) | 259 (+2) |
| [Unsloth Qwen3.8-27B Quantizations – Dynamic v3.1 Update](https://unsloth.ai/docs/models/qwen3.8) | 257 (11-15) | 259 (+2) |
| [Show HN: Isometric SF – A pixel-art map of the SF Bay Area](https://isometricsf.com/) | 252 (11-15) | 254 (+2) |
| [Why did some Apollo missions carry a grenade launcher?](https://space.stackexchange.com/questions/37775) | 200 (11-15) | 249 (+49) |
| [Show HN: I recreated Papers Please but you're deciding which YC startups to fund](https://termsheetplease.com/) | 247 (11-15) | 248 (+1) |
| [Faster Retrieval for Better, More Efficient RAG](https://machinelearning.apple.com/research/faster-retrieval) | 241 (11-15) | 241 (+0) |
| [Atuin Threads: All your agent sessions on every machine](https://blog.atuin.sh/threads-agent-sessions/) | 239 (11-15) | 241 (+2) |
| [Talking Zen 6 with Mike Clark at AMD In-Depth](https://chipsandcheese.com/p/talking-zen-6-with-mike-clark-at) | 239 (11-15) | 239 (+0) |
| [A technical vision for the Haskell ecosystem](https://discourse.haskell.org/t/a-technical-vision-for-the-haskell-ecosystem/15078) | 231 (11-15) | 232 (+1) |
| [Turning a 22-year-old Postgres type-confusion primitive into RCE](https://mehmetince.net/part-3-6-how-i-ended-up-turning-a-22-year-old-postgresql-type-confusion-primitive-into-rce-cve-2026-6460/) | 232 (11-15) | 232 (+0) |
| [The languages that cost the most energy also score the worst](https://news.umich.edu/generative-ai-uses-more-energy-on-non-english-text/) | 231 (11-15) | 231 (+0) |
| [We need more goat sacrifices](https://www.experimental-history.com/p/we-need-more-goat-sacrifices) | 226 (11-15) | 228 (+2) |
| [Show HN: Live map of U.S. flights during tonight's FAA nationwide ground stop](https://grounds.top/) | 215 (11-15) | 218 (+3) |
| [The Web Is More Than Enough](https://ftrain.com/aboard-the-web-is-more-than-enough) | 214 (11-15) | 215 (+1) |
| [Advancing science and engineering with Antigravity's /teamwork](https://research.google/blog/advancing-science-engineering-with-antigravitys-teamwork-feature/) | 210 (11-15) | 214 (+4) |
| [All US airports are currently ground stopped](https://twitter.com/flightradar24/status/2121347654714077605) | 213 (11-15) | 213 (+0) |
| [Queens Public Library under ransomware attack](https://connect.queenslibrary.org/) | 213 (11-15) | 213 (+0) |
| [On Being an Engineer in 2026](https://shahar.blog/2026/11/08/on-being-an-engineer-in-2026/) | 203 (11-15) | 205 (+2) |
| [Minnesota guitarist's "palmfrets" invention strikes a new chord](https://www.echopress.com/business/minnesota-guitarists-invention-strikes-a-new-chord) | 201 (11-15) | 202 (+1) |
| [What happened to 3Com?](https://dfarq.homeip.net/what-happened-to-3com/) | 200 (11-15) | 200 (+0) |

## 主线脉络

**今天每一场故障，都源于一个在出事之前一直隐形的设计决策。** 通往人工的唯一路径经过酒店自己无法掌控的云端，这样的泳池警报算不上警报；把唯一性不变式写在帮助文档里却多年暗中违背的短链服务；接受网页传入规则、又把随机 UUID 暴露给网页读取的元素选择器；五家竞争对手似乎共享、却没有一家说得清的银行技术栈。出事的供应商是现成的被告——微软、Bitly，或是拖垮 Zelle 的任何组件——但每一桩案例中供应商本身的宕机原本都扛得住。扛不住的是下游没有任何其他人知道出了事。“还有谁能察觉到？”这是今天首页反复追问的问题，而每一次的答案都是：没有人。

**AI 资金叙事的重心已经从能力转向了成本与控制权。** Qwen4-Max 是一款闭源旗舰模型，某项基准测试给出的得分低于自家开源 27B，价格却达到表现更好的竞品的九倍——这个家族里真正有意思的产物反而是你能自己跑起来的小模型。Steve Blank 对 Nvidia 提出的问题本质上不在于芯片；而在于当客户开始自研、软件护城河不再是护城河时会发生什么。与此同时，连续第五天高居榜首的仍然是一场 CEO 辞职事件，达到 4,054 点，紧随其后的是《华尔街日报》宣称董事会不得不罢免他，再往后是《连线》报道员工请愿迎他回归。资金尚未停止流动，但它已经讲不出一个自洽的故事了。

**一如既往，与主潮唱反调的依然是那些小巧且已完成的作品。** 体积仅 39,731 字节、至今仍比 `touch` 更小的编译器与 IDE；因为本身是单文件且 CDN 本就懂得按片段读取，于是能以一杯咖啡的价格托管的 139GB 全球地图；在浏览器里凭二十六个字母组装而成、绝不上传的字体；整套理念只在于“知道工具叫什么名字是使用它的前提”的课程大纲；以及由写出搜索工具和正则引擎的同一位作者发布、坦承自己不适用于哪些场景的日期时间库。首页的焦虑围绕着规模与外部依赖展开。而在五年后依然重要的一切，无非是一个单文件、一个小程序，或是一篇对自身局限直言不讳的文字。
