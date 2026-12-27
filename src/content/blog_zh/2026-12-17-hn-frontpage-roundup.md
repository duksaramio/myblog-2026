---
title: "Hacker News 首页精选 — 2026年12月17日"
pubDate: 2026-12-17
description: "加拿大《合法访问法案》通过促使 Windscribe 迁离，一篇痛斥 Claude 输出内容的帖子突破 1,700 点，iOS 相机权限绕过漏洞曝光，Dirty Wrap 波及自 2018 年以来的所有内核，以及 Google 将一家两人公司锁在自家项目之外。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

截至 13:00 PST，在 500 个上榜 ID 中有 162 篇突破 200 点，高于昨日的 145 篇。其中 33 篇为新归档条目，其余 129 篇为前一日留存；留存条目中仅 20 篇波动达到或超过 20 点，且大部分涨幅由 Anna's Archive 贡献。新上榜内容同样分量十足：一项法案获批，一个项目被中止，一处内核漏洞的受影响时间线被追溯拉长至八年，而系统相机竟向已被拒绝权限的应用输出了画面帧。

## Tell HN：加拿大刚刚通过法案，允许政府下令在任何服务中内置监控功能 — 2,407 点

**2,407 点** · 980 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=50927980) · [HN 讨论](https://news.ycombinator.com/item?id=50927980)

即 Bill C-22，《合法访问法案》（Lawful Access Act）。这篇 Tell HN 帖子总结了 CCLA 的解读：政府可以绕过司法授权，下令任何数字服务——包括即时通讯、智能家居、笔记本电脑和手机——在其产品中内置监控能力，并要求服务提供商将用户的位置、联系人和应用使用元数据保留长达六个月。此类命令可秘密签发，且提供商不得告知用户。所有反对党均投了反对票。OpenMedia 的报道（[1,014 点](https://openmedia.org/press/item/bill-c-22s-passage-is-a-generational-mistake)）披露了立法细节：下议院于 12 月 9 日通过该法案，否决了参议院保留的几项保障条款——包括明确禁止下令削弱加密、必要性与相称性要求以及年度公开报告——仅保留了一项允许提供商尝试拒绝会危及自身安全之命令的参议院修正案。此前参议院已否决了力度更强的加密保护条款。Windscribe 的公告（[836 点](https://windscribe.com/blog/windscribe-is-leaving-canada/)）称，C-22 已于 12 月 16 日正式成为法律，公司正将总部迁出加拿大；该公司表示，自 2018 年以来共收到 671 次执法部门数据请求，每一次的回复都是“我们不存储此类数据”。

评论区最值得借鉴的是工程视角的分析：强制预留访问接口本身就是攻击面。有评论者指出，Salt Typhoon 正是通过法律强制运营商建设的 CALEA 监听系统潜入了 AT&T 和 Verizon。另一位评论者提到，加拿大最高法院此前已将元数据视为受隐私保护的信息——2014 年的 R v Spencer 案涉及用户身份信息，2024 年的 R v Bykovets 案涉及 IP 地址——因此针对该法案发起《宪章》（Charter）违宪挑战几乎已成定局。

反对意见也值得一并列出，因为确实存在不同声音：一位自称通读了法案的评论者认为，该法案规范的是搜查令的签发程序，CCLA 和 Windscribe 是在夸大其词，并附上了法案文本链接——评论区并未就此争论得出定论，而这一分歧正是未来法庭上《宪章》挑战的焦点。此外，“他们真的会离开吗”也是一个现实问题——评论区点名了 1Password、Tailscale、Shopify 以及所有在加拿大设有子公司的美国企业，目前只有一家发布了搬迁公告。整件事直到今天才打破加拿大媒体近乎集体的沉默，正如 Windscribe 的 Yegor 在高赞评论中所言：这项法案早在今年 3 月就已提交议会。

## 我不想看你的 Claude 输出 — 1,776 点

**1,776 点** · 790 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=50927814) · [HN 讨论](https://news.ycombinator.com/item?id=50927814)

一篇没有外链的纯文本帖，通篇几乎是作者的怒吼：不断有人向他轰炸大段大段的 Claude 输出内容，问他“这合理吗？”以及“里面有什么需要我们采取行动的吗？”，他认为如果你连模型写的东西都无法为之辩护，就不该参与讨论。帖子最后以“我们正在朝错误的方向滑落”收尾。1,776 点的票数说明读者早已深有同感。

评论区把这番吐槽升华成了更有价值的讨论。最犀利的定性是“精力不对称”：如果发送者只花 30 秒生成，接收者却得花 30 分钟核实，那模型根本没有分担工作，只是把工作量转移了。多个职场案例描述了同样的滑坡——接入 Slack 的代理会在你 @ 某个同事时抢先回复，一位评论者称这让整个组织都陷入了寒蝉效应。其他人则分享了应对惯例：AI 仅用于起草初稿，发送前必须经人工编辑；团队约定“发输出可以，但会由我的模型来读，而不是我本人”；或者对任何机器生成的内容加上明确标记。当然，也有一条难以轻易驳倒的反论：LLM 的输出并非毫无事实基础的产物——它承载着所消耗 token 的算力价值，就像编译器或测试运行器的输出一样，人们之所以反感，只是因为它看起来像人类写的散文，因而也被按人类文字的标准来评判。

## 掌控你的手机 — 1,690 点

**1,690 点** · 481 条评论 · [ownyourphone.org](https://www.ownyourphone.org/) · [HN 讨论](https://news.ycombinator.com/item?id=50925154)

这是一个提出具体立法诉求的倡议网站，而非泛泛而谈的宣言。该组织正在起草一项欧盟公民倡议（European Citizens' Initiative），推动具有约束力的欧盟立法，要求实现三件事：无条件允许使用自定义密钥解锁和重新锁定 bootloader（无需制造商许可，且不丧失保修）；禁止 Play Integrity 等会封杀第三方 ROM 的封闭硬件证明机制；以及确保设备能够脱离厂商独立维护和更新。网站的论点在于，银行、政府身份认证和支付应用如今越来越依赖硬件证明，一部被锁定的手机实际上成了日常生活的准入门槛。网站列出的支持方包括 KDE Eco、Murena、E Foundation 和 Repair Café。接下来的流程是提交欧盟委员会审查，随后需征集一百万个签名。

评论区指出了两个该网站未能解决的实际难题。首先，支持硬件证明的安全理由并非虚构：一位网络安全工程师表示，他无法将这项倡议与“必须确保员工使用的设备未被篡改”这一需求调和，并追问是否存在不沦为企业把关工具的替代方案。其次，人们已经在各种细节上遭遇锁定——一位评论者的英国银行应用因为手机安装了 FUTO 输入法而停止工作，另一位则指出苹果的 Measure 应用根本无法被拒绝相机权限（见下文 CVE 部分）。此外，该网站自身的注册接口在 HN 流量冲击下返回了 HTTP 500，这要么是种讽刺，要么恰好成了某种概念验证。

## 网友 — 1,067 点

**1,067 点** · 227 条评论 · [xkcd.com](https://xkcd.com/3338/) · [HN 讨论](https://news.ycombinator.com/item?id=50924121)

xkcd 3338《Internet Friends》——篇幅一反常态地长，按评论区的共识，也是直击人心的一期。一篇回应文章（[297 点](https://www.standingpad.org/posts/2026/12/reflections-on-xkcd-s-internet-friends/)）出自一位成长于围墙花园时代的人之手，他形容自己正在怀念一个自己从未亲身使用过的互联网：不需要注册账号就能阅读的论坛和 IRC，天生面向小众群体，且可被搜索引擎索引，以至于十年后依然能搜到当年的答案。

记忆都沉淀在评论区里。一位《Fallout 3》论坛管理员回忆起论坛里从 11 岁到 67 岁的成员、同人小说、桌面跑团、周边商品，以及一对相识并最终结婚的会员——而到了《Fallout 4》时期，这些人都没有再回来。其他人则剖析了取代这一切的平台机制：算法奖赏抢先回复的人，导致你在头十分钟之后发出的任何内容都石沉大海；Reddit 的结构或许还在，但真正的对话已经消失。这固然带着怀旧情绪，但抱怨背后指向一个具体的工程特性：旧时代的网页讨论是持久存续、可寻址且不受信息流算法支配的。

## 再见 Electron：基于 Rune 的原生桌面端与 Web 端 — 676 点

**676 点** · 373 条评论 · [opencode.ai](https://opencode.ai/changelog/v2.6.0) · [HN 讨论](https://news.ycombinator.com/item?id=50936753)

OpenCode 2.6.0 更新日志开篇即是一次重写：弃用 Electron，转而采用基于 Rune 的 Rust 实现，“速度最高提升 100×，Windows 任务管理器中内存占用低至 40 MB CPU / 90 MB GPU，安装包体积缩小最高达 40%”。启动时不再加载 Chromium，同一套应用亦可直接运行在浏览器中，支持从 v2.5.1 自动迁移。

有评论者去深究“100×”的出处，在两个 PR 中找到了底层数据：首次绘制时间从 Electron 的 556 ms 降至 38.1 ms，可编辑/输入就绪时间从 597 ms 降至 40.0 ms——大约是 15×，而非 100×。所谓“100×”大概指的是其他某项指标，只是更新日志没有说明具体是哪一项。这是在真实成果之上掺的一点小水分。真正切中要害的质疑在于无障碍支持：抛弃 Chromium 意味着同时丢掉了无障碍树以及十余年积累的边缘情况处理；而另一条追问——“如果你本来就要让 LLM 来写原生软件，为什么不直接写原生软件”（SwiftUI、WinUI）——对于这个部分靠“年轻轻装”才跑得快的 Rust-Rune GUI 层来说，确实问到了点子上。还有一层没人明说的背景：今年内存价格上涨，“40 MB 而不是 300 MB”又重新开始听起来像是一项正经特性。

## Tell HN：询问华为 GPU 与本地模型时触发了 Opus 5.5 安全护栏 — 642 点

**642 点** · 299 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=50933107) · [HN 讨论](https://news.ycombinator.com/item?id=50933107)

原帖提问的是一个硬件问题：两张华为 Atlas300i 加速卡、192 GB 显存，该用什么 Linux 驱动、跑出什么速度。结果请求被标记为“Frontier AI”并路由到了 Opus 5，其他评论者也报告同一触发机制会将其静默降级到 Opus 4.8。有评论者复现了这一现象，发现只要略微改写措辞就能绕过——例如询问“availability of Atlas300i for purchase”（Atlas300i 的购买渠道）即可通过——这说明底层只是一个近似关键词匹配的分类器，而非真正的能力评估。

不管底层机制是什么，评论区已经成了一份跨行业误伤清单：一名渗透测试人员使用记忆功能时导致 Opus 5.5 将其降级为 4.8；一个癌症免疫疗法项目收到了“safety flag reason: [bio]”；一次 Kindle Fire 越狱请求成功了，紧接着第二次完全相同的请求却被以 `[CYBER]` 拒之门外；一个模糊测试补丁顺利生成了，随后描述该补丁的 pull request 却遭到拒绝。不少人表示自己按年付费，如今深感后悔。还有一位评论者指出，被标记的对话会被保留两年。技术层面的批评并非“安全机制不好”——而是如果一个按 token 计费的工具可以根据话题静默把你路由到更弱的模型，它的基准测试分数就失去了可验证性；而由一个不透明、无申诉渠道的分类器来执行策略，在用户视角看来与蓄意破坏几乎没有区别。

## 波及 v4.20 起所有 Linux 内核的提权漏洞（Dirty Wrap） — 625 点

**625 点** · 268 条评论 · [seclists.org](https://seclists.org/oss-sec/2026/q4/1214) · [HN 讨论](https://news.ycombinator.com/item?id=50928210)

CVE-2026-145930，代号“Dirty Wrap”，位于 kTLS 子系统。任何非特权用户都可以覆写其拥有读权限的任意文件的页缓存，一旦目标指向 `/bin/su`，即可立即完成 root 提权。该漏洞由 v4.20（2018 年 12 月）中的提交 d829e9c4112b 引入，已在 v7.4-rc6 修复，稳定版修复合入 6.1.195、6.6.165、6.12.122、6.18.68 和 7.3.9。RHEL 8.10 搭载的 4.18 内核反向移植了相关代码，因此同样落在受影响范围内。该漏洞在主线 6.5+ 内核上可稳定利用，在此之前的内核中则是一个一秒内即可胜出的竞争条件。

漏洞成因是 kTLS 记录构建过程中的一个记账游标错误：`splice()` 会将页缓存页面零拷贝地拼接到记录环中，而当一次 `send()` 的内存起始位置恰好紧接上一条目的末尾时，内核会扩展现有条目，导致游标停留在空槽位上，使下一次拷贝回绕并写入被拼接文件的页缓存。容器逃逸场景尤为棘手：AWS 上的 Ubuntu 22.04、24.04 以及 SLES 16.1 会在开机或登录时加载 `tls` 模块，因此容器内部也可触达该路径——而且仅靠拉黑模块并不足够，缓解措施需要配置 `install tls /bin/false` 并执行 `modprobe -r bonding tls`。评论区还附带提到了补丁合入的经过：致谢名单列出了三位发现者，其中 Niccolini 负责编写修复与利用代码，Zeng 提交了首个公开补丁——这正是漏洞由专职挖洞的人发现时的典型走向。

## 点击“不允许”未能阻止 iOS 应用访问相机 — 565 点

**565 点** · 160 条评论 · [dbg.re](https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/) · [HN 讨论](https://news.ycombinator.com/item?id=50924548)

CVE-2026-86990：一个没有任何特殊权限声明（entitlements）且相机权限已被拒绝的沙盒应用，依然能够获取实时相机画面帧。根据原帖及评论者的总结，其机制出在令牌校验上：私有框架 CMCapture 中的 `FigCaptureSourceServerCopySourceForToken` 会在设备上所有应用共享的全局相机源列表中查找 `sourceToken`，直接返回首个匹配项，却从不校验调用方是否拥有该相机源。因此，攻击应用只需先申请自己的源（该类型无需相机权限），再打开苹果的 Measure 应用——后者会占用相机源并获得同一单调递增区间内的令牌——随后切回原应用，继续申请下一个令牌，并遍历该区间直到某个令牌开始返回画面帧。守护进程随后会直接沿用绑定在该 *source* 上的权限，也就是 Measure 的权限。

苹果已于 2026 年 10 月 26 日修复该漏洞（iOS/iPadOS 27.2、26.7.2、18.7.11，macOS 27.2 与 26.7.2，visionOS 27.2），而这篇披露文章发布于 12 月——它是一份漏洞细节公开报告，并非在野利用。需要留意的限制条件：该攻击要求用户切回攻击应用，应用无法自行拉起至前台，也无法在后台捕获画面。评论区的抱怨集中在权限指示灯上：一位前 FaceTime 团队成员表示绿点原本受应用自身进程控制，另有评论者指出硬件强制的指示灯仅存在于最新款机型上。此外，还有人发现 Measure 应用根本没有相机权限开关——这正是同一种设计假设在“友军”方向上的体现。

## Ask HN：Google 毫无征兆地停用了我公司的账单邮箱 — 528 点

**528 点** · 205 条评论 · [news.ycombinator.com](https://news.ycombinator.com/item?id=50936177) · [HN 讨论](https://news.ycombinator.com/item?id=50936177)

一家公司的账单邮箱——所有订阅服务与发票都发往此地址——被 Google 停用。辅助恢复手机在短信验证环节陷入死循环导致无法完成，进而连申诉表单都打不开；通过恢复邮箱联系 Google One 客服毫无进展；向 BBB 投诉也只换来复制粘贴的模板回复。依赖 OAuth 登录的外部账号全部无法访问，高额订阅仍在持续扣费，且该账号同时持有 Gemini 订阅。发帖人坦言把免费邮箱当成公司业务地址确实愚蠢，并主动承认了这一点。

评论区拿出的有效方案寥寥无几，共鸣案例却比比皆是。目前已知可行的两条升级渠道：联系 Google Workspace 的 X 账号，以及一位专门征集 Gemini 相关封号线索的 Google 员工。系统性的抱怨集中在两点：Gemini 促销注册一直误杀那些并非新用户的账号；而且正如多位评论者指出的，付费版 Workspace 账号同样会遭到封禁，只是走流程更慢一些。大家给出的实操建议高度一致：购买独立域名、把邮件托管在自有域名下、通过 Takeout 定期导出数据，并把 Gmail 视为一个你并不真正掌控的登录提供商。值得记在日历上的时间点：加利福尼亚州要求大型企业提供电话人工客服的新法将于 2027 年 1 月 1 日生效。

## Mistral 5 Nano 与 Flash — 457 点

**457 点** · 167 条评论 · [mistral.ai](https://mistral.ai/news/mistral-5/) · [HN 讨论](https://news.ycombinator.com/item?id=50940325)

Mistral 5 Nano（95B 参数，7B 激活参数）与 Flash（422B 参数，24B 激活参数）发布预览版，由 Mistral 与 NVIDIA 的 Nemotron 团队在 Nemotron Coalition 平台上联合训练，并由 Mistral 完成后续训练。其核心卖点是单位美元性价比：Nano 可运行在单张 Hopper GPU 上；Flash 在 Artificial Analysis Intelligence Index 上拿到 40.4 分，对比 Kimi K3.1 Pro 的 46.5 分与 DeepSeek V4.1 Flash 的 40.4 分。定价方面：Flash 为每百万 token 输入 $0.21 / 输出 $0.60，Nano 为 $0.105 / $0.30。

穿透营销话术有三个要点需要看清。首先是许可协议——“Mistral Ecosystem Open-Weight 5”被描述为修改版 MIT 协议，“除非你靠它们赚了很多钱，否则免费”，这附带了营收限制条款，并非 OSI 认证的开源协议，真正关键的是条款细则。其次，安全网络（cyber）章节与其说是基准测试结果，不如说是面向企业的推销：模型在网络安全任务上的拒答率达 97.7%–100%，而通过 KYC 审核的合作伙伴在经过审查后即可解除这些护栏。最后，“最高拒答率”正在被当作一项功能来兜售，而就在同一周，HN 的热门讨论都在吐槽模型会在硬件问题和免疫疗法研究上误触发拒答。这两件事并不矛盾——每家实验室都在一边把墙砌高，一边售卖钥匙——但把这套商业模式挑明了来说仍有必要。

## Redis 确认遭遇数据泄露：26 个客户数据库共 8.4 MB 备份被窃取 — 419 点

**419 点** · 104 条评论 · [redis.io](https://redis.io/blog/security-incident-redis-development-systems-122026/) · [HN 讨论](https://news.ycombinator.com/item?id=50923985)

事件时间线如下：12 月 13 日，攻击者入侵了 Redis 用于管理测试结果的一项服务；同日，一枚泄露的访问密钥被用来读取存储的凭证；12 月 14 日，攻击者利用 GitHub Actions 在 Redis 的构建与测试系统上运行了未授权代码。内部仓库中的恶意工作流通过作业日志及临时分支中的文件暴露了凭证。9 个公开仓库被植入了恶意工作流文件，其中包括支撑 Redis 8 与 Stack 中 Redis Search、RedisJSON 及 Redis Time Series 的仓库——也就是说，负责交付扩展组件的仓库已被触及。Redis 随即在事件排查清单内的 208 个仓库中禁用了 Actions，吊销了相关令牌，轮换了三枚 GitHub App 密钥，并正在核查云密钥、AI 服务凭证以及 `jsonpath_rs` 的 crates.io 令牌。

更新公告对软件本体的表态十分谨慎，算不上令人完全放心：在攻击者具备读取权限的分发存储中尚未确认存在写入或删除操作，Docker Hub 日志中未发现确认的攻击者活动，软件包签名密钥已完成轮换（APT 与 RPM 使用独立密钥，且签名改在 AWS KMS 中而非 GitHub Actions 内完成），而 12 月 14 日发布的 Redis Cloud Terraform provider 2.21.0 目前仍处于“等待与构建记录核验”状态。被窃取的 8.4 MB 备份来自通过第三方服务购买的 26 个入门级数据库，并非付费版层级。需要执行的操作指引很明确：如果你从 packages.redis.io 安装软件包，请在下次安装或更新前移除旧签名密钥并配置新密钥。测试基础设施沦为渗透 CI 的网络跳板——这种攻击路径并非 Redis 独有，只是这次轮到了 Redis。

## 希伯来语维基百科对巴勒斯坦人的抹除 — 408 点

**408 点** · 103 条评论 · [tandfonline.com](https://www.tandfonline.com/doi/full/10.1080/14623528.2026.2774869) · [HN 讨论](https://news.ycombinator.com/item?id=50923220)

这是查普曼大学（Chapman University）Shira Klein 发表于《Journal of Genocide Research》的一篇论文，12 月 13 日在线发布，采用 CC BY-NC-ND 协议。原文链接因 Cloudflare 质询拦截未能加载；根据搜索结果中的摘要，作者认为希伯来语维基百科“已成为抹除巴勒斯坦人与否认国际法的工具”，并梳理出一个“以百科全书事实面貌示人的庞大信息——或者更准确地说是虚假信息——体系”，该体系抹除巴勒斯坦历史、淡化种族清洗、将定居点扩张合法化并否认 Israel(a)——摘要片段至此截断。这是一篇基于条目语料库而非访谈撰写的知识史论文。

评论区一方面延续了惯常的维基百科之争，另一方面也出现了一些更有意思的插曲：多条评论被标记隐藏，这个话题在榜上徘徊了一整天，评论者对此颇有微词。实质性讨论集中在不同语种维基百科的横向对比——同一词条在英语、阿拉伯语、波斯语、乌尔都语维基百科上究竟是什么样——以及一位评论者提出的方法论质疑：他指出作者反对他人以政治立场质疑 Walid Khalidi 的研究，却以意识形态动机为由全盘否定以色列历史学家和考古学家；如果偏见足以否定某个信源，那这条标准必须双向适用。对于此类论文而言，这是一个中肯的批评，不过它并未回应语料库本身呈现的证据。与其读这 26 页论文，不如直接把希伯来语条目与英语条目并排对照阅读。

## 即将发布的 PHP 严重安全更新 — 369 点

**369 点** · 232 条评论 · [php.net](https://www.php.net/archive/2026.php) · [HN 讨论](https://news.ycombinator.com/item?id=50925121)

PHP 安全团队宣布将于 12 月 17 日 14:00–14:30 UTC 发布计划外安全版本，最高严重级别评定为 CRITICAL。更新随后如期上线：PHP 8.2.37、8.3.38、8.4.29、8.5.14 与 8.6.1。公告中的限定词值得细读——严重漏洞“需要非默认配置或非常见部署方式才会触发”——但这属于标准免责措辞，并不是拖延升级的理由。另一份单独提交的安全通告（[200 点](https://github.com/php/php-src/security/advisories/GHSA-8w5p-3fr7-83xp)）披露了 CVE-2026-128988，一处旧版字符集处理中的 Shell 转义绕过漏洞，最终可导致命令注入。

评论区的抱怨集中在发布流程上：只发预告不给细节的安全更新意味着运维只能盲目打补丁，而短短四周周期内已经连续出现好几次这种情况。反方观点则是：在 CRITICAL 级别更新发布前提前公布细节，无异于在窗口期内主动招致利用。双方都有道理；实际层面值得注意的是，8.2 分支仍在接收安全修复，这意味着仍在运行旧代码的团队依然没有脱离升级跑步机的出口。

## Gemini Live 1 与 Gemini Live Duplex 1 — 356 点

**356 点** · 140 条评论 · [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-live-duplex-1/) · [HN 讨论](https://news.ycombinator.com/item?id=50925298)

此次推出两款模型：Gemini Live 1 对生产环境的音频模型进行了升级，而 Gemini Live Duplex 1 则是一款全双工模型——可同时说、听并通过摄像头观察画面，且支持无需等待轮次边界的即时插话（barge-in）。两款模型均已上线 AI Studio，Live 1 也已进入 Gemini 应用。以下数字来自评论区实测而非官方公告：Duplex 在实际使用中每小时成本约为 $6，而 Live 1 在开启缓存后定价与 Gemini 4 Live 相当，因此属于原位升级而非另起高价档位。

演示效果不错，而需要注意的问题主要来自实际试用者的反馈：有评论者报告 AI Studio 中的音频比屏幕转录文本滞后好几句话，导致对话体验支离破碎（尚不清楚是 UI 缺陷还是模型问题）；还有人复现了经典的外放循环，让 Gemini 自己跟自己聊了起来。商业层面的问题在于成本——$6/小时拿来做演示尚可，但对任何常驻环境后台的应用而言都行不通；设计层面的问题则是，据一位评论者称，如果它的打断处理反而不如 GPT 的实时模型，全双工本身究竟还有多大意义。评论区还有相当一部分篇幅在讨论这是否适合伴随儿童成长——这算不上技术论战，但 Google 如今早该料到会有这种反应。

## Google 因怀疑违反 Gemini 条款而暂停了我们整个 GCP 项目 — 354 点

**354 点** · 169 条评论 · [canarics.com](https://canarics.com/blog/google-suspended-our-gcp-project) · [HN 讨论](https://news.ycombinator.com/item?id=50938539)

里加的一家两人公司运营着为停车场和车库接听电话的语音代理服务；司机在关闭的道闸前拨打电话，语音代理便会抬杆放行。12 月 14 日凌晨 1:57，Google 发来邮件称该 GCP 项目涉嫌违反 AI/ML 服务条款第 17 条——即开发竞品或对服务进行逆向工程——随后直接暂停了整个项目，而不仅仅是 Gemini API。所有服务一律返回 `CONSUMER_SUSPENDED`：Cloud Run、Firestore、Firebase Auth 与 Hosting、Cloud Storage、Vertex AI、Scheduler 以及 Secret Manager。长达六个小时里，没有车主被困在道闸前。

灾后重建仓促而迅速：08:12 时一个容器已在 Azure 上跑通，Firestore 模拟器被临时顶上生产环境，道闸通行名单靠客户此前发来的 Excel 表格拼凑恢复，而过去一年里保存的 AI 编程助手会话日志竟然成了导入脚本的唯一备份。Firebase Auth 无法导出，登录方式只好重写为邮件验证码。账单记录则是从收件箱里翻出来重建的。彻底丢失的数据包括：数月来的通话记录、联系人以及日历集成数据。有评论者指出自己读过的第 17 条文本确实涉及竞品开发与逆向工程，但包括作者在内，至今没人能查出究竟哪里触发了红线；帖子登上 HN 两小时后，一位 Google 工作人员来信恢复了该项目。文章最后印在页面上的那句教训，堪称今日所有报道中最精辟的一句：同一个账号里的备份只能防住你自己的失误，防不住服务商本身。

## Claude 猜想集 — 335 点

**335 点** · 184 条评论 · [anthropic.com](https://www.anthropic.com/conjectures) · [HN 讨论](https://news.ycombinator.com/item?id=50938868)

Anthropic 表示，其分子生物学团队连续两个月指挥多组 Claude 代理遍历公开的基因组学与蛋白质数据，产出了数以万计的候选发现，现将其中数百项作为开放目录“猜想集（conjectures）”公开发布——即已有证据支撑但尚未经实验证实的论断——并设立最高 1 亿美元资助经费供科研人员进行实验验证（评论区援引单项资助金额为 $120,000）。具体示例包括：以八个字母而非三个字母为单位读取的遗传密码、一个此前被忽略的人脑活跃基因、天然存在的基因编辑工具、一种可能与病毒感染后自身免疫疾病相关的 RNA 剪接模式，以及一类新的鲨鱼嗅觉受体家族。Anthropic 称内部初步实验证据已支持其中四项发现，包括一种困扰学界 50 年的细菌酶。

评论区的质疑切中肯綮。“数据中心里的天才”做不了生物学——真正的瓶颈在于湿实验室，而 2026 年取得进展的恰恰是那些不依赖物理基础设施的领域（代码、安全、数学）。一位前实验台科研人员表示，对于这一级别的实验而言，单笔资助金额过小，而审稿人的审核负担又过重。另一位评论者则直指背后的激励结构：拿出 1 亿美元去验证谁能提出切实可行的生物学设想，这笔钱花在证明模型价值上，并非慈善之举，况且随附论文中也提到了专利申请。这些都不代表那份清单有错，但确实意味着该目录的含金量将取决于未中标的失败案例是否也会一并公开，而官方文章对此只字未提。

## 2027 是素数年 — 311 点

**311 点** · 84 条评论 · [community.wolfram.com](https://community.wolfram.com/t/2027-is-prime-year/28811) · [HN 讨论](https://news.ycombinator.com/item?id=50877720)

Anton Antonov 在 Wolfram Community 发布的一则笔记指出，2027 不仅是素数，性质还相当漂亮：它是一个安全素数（2 × 1013 + 1，且 1013 同为素数），与 2029 构成孪生素数（下一对为 2081/2083），是第 307 个素数且 307 本身也是素数，同时还是连续 15 个素数之和以及连续 25 个素数之和；而且由于 2027 ≡ 3 mod 4，它无法表示为两个平方数之和。评论区顺手补全了其余冷知识：2025 是我们大多数人一生中唯一会经历的完全平方数年（45²，同时也是前九个自然数的立方和）；本世纪的素数年依次为 2003、2011、2017、2027、2029、2039……；直到 2017 年之前，有整整 13 年都没出现过素数年；还有一位评论者点出了这件事最有趣的应用场景：奥赛出题人向来偏爱当年的年份数字，因此“圆周上排列着 2027 个球”很快就要派上用场了。

## 谴责 Alpöge 与 Anthropic 的反科学行为 — 296 点

**296 点** · 317 条评论 · [proofsandprompts.com](https://proofsandprompts.com/2026/12/16/condemn-alpoge-and-anthropics-anti-scientific-behavior/) · [HN 讨论](https://news.ycombinator.com/item?id=50930674)

一篇博客文章外加附带视频指责 Levent Alpöge 与 Anthropic 在其声称的黎曼猜想证明一事上表现得反科学：先是甩出 1,700 万行 Lean 代码输出（后来被其他人精简到约 7 万行），急于抢发原始转储文件而非先做化简，随后指责 OpenAI 窃取了“他的”成果，并在发布前执行了一轮程序化重命名——博文将此解读为 Anthropic 在幕后操控输出内容。评论区的火力同时朝两个方向倾泻：一方认为作者是在对一位受制于企业约束且正遭受死亡威胁的研究者发起猎巫；另一方则认为，把证明包装成一堆 1,700 万行的代码堆砌，根本算不上任何人能够核验的证明。

深层分歧在于一年前还根本不存在的学术规范：当证明由模型生成时功劳归谁、带时间戳的公开转储能否确立优先权、1,700 万行文件里的隐藏文本如何才能剥离干净，以及谁有资格署名为作者。评论区很大一部分篇幅围绕言行举止展开——死亡诅咒、网络围攻——其余人则就“带时间戳的 1,700 万行 Lean 代码究竟算不算学界可用的成果”针锋相对。至于博文提出的核心实质指控——为了抢占优先权而跳过了验证环节——并未得到正面回应，只在争吵中被不断绕过。不妨把这篇和《Claude 猜想集》放在一起读：同一家公司，同一周，截然相反的方法论，但两者都在要求数学界接受一种前所未有的新形态产物。

## 是什么占用了我 iOS 上的全部系统数据？ — 292 点

**292 点** · 89 条评论 · [sebastian.io](https://sebastian.io/blog/tracking-ios-storage-system-data) · [HN 讨论](https://news.ycombinator.com/item?id=50921498)

在一台停留在 iOS 18 的 iPhone 14 Pro 上，系统数据（System Data）每四个月就会从约 10 GB 膨胀到约 50 GB，而此前唯一的解决手段就是备份、抹掉所有内容并恢复。文章给出了真正查明占用去向的方法：从开发者 Feedback Assistant 页面下载安装苹果的“Disk Space Diagnostics (FSMetadata)”日志描述文件（任意 Apple ID 即可，无需 $99），在设置 > 隐私与安全性 > 分析与改进中触发快照采集，随后使用 `pymobiledevice3 crash pull -m 'FilesystemMeta*'` 拉取日志并读取 `.fslisting` 文件。严格来说这算不上任何文档化的开发者工具，只是一个用来记录文件系统清单的描述文件；作者表示，他问过的每一个 LLM 都坚称这件事无法做到。

评论区补充了最有实用价值的信息：有评论者查出是 Instagram 囤积了数十 GB 的 Reels 缓存，而 iOS 将其全部归入了系统数据；另一位指出 APFS 快照原本就让“可用空间”成了一个模糊概念；还有人补充，通过 Feedback 应用直接生成的版本虽然能跑出报告，却不允许用户导出分享。在全行业毛利率最高的设备上，竟然要靠一个未公开文档的描述文件才能回答“究竟是谁占用了我的存储空间”——这本身就是整件事的全部重点。

## Spotify 震惊地发现竟有别人在不付钱给艺人的情况下分发音乐 — 241 点

**241 点** · 122 条评论 · [bloatberg.com](https://bloatberg.com/2026/12/17/spotify-shocked-to-learn-someone-else-distributing-music-without-paying-artists) · [HN 讨论](https://news.ycombinator.com/item?id=50937717)

一家讽刺新闻网站（Bloatberg）以《洋葱新闻》式的笔法调侃 Spotify：“不付钱给艺人也有正确的方式和错误的方式……正确的方式包括签订授权协议、公开上市，以及设定每首歌每年 1,000 次播放量的版税门槛，低于这一门槛的艺人用‘曝光度’来支付报酬。Anna's Archive 跳过了以上每一步。”文章的露馅之处在于署名栏写着“布鲁塞尔政策记者”，而分享按钮的说明文字则是：“任何人都能读到这篇文章。一直都能读到。这里没有付费墙。只是觉得放个按钮很合适。”

评论区明显分裂，而这正是耐人寻味的地方：一位月听众约 10 万的职业音乐人表示，对独立音乐人而言，“Spotify 不付钱”的说法并不准确，真正的盘剥发生在唱片公司合约里；另一位评论者引用了 Spotify 将约 70% 营收支付给版权方的说法；还有不少人压根没看出这是讽刺文章，在下面一本正经地反驳起来。讽刺文章能登上首页，通常是对读者既有观念的一次试金石，而这一篇高分过关。巧合的是，它偏偏出现在 Anna's Archive 宕机、且另一条讨论帖将 Spotify 曲库列为诱因的次日——这要么是巧合，要么是一个绝佳的冷笑话。

## 其余上榜新报道

- **[PgBouncer 1.26.2 修复 10 个 CVE，包括使用密码“MD5”登录的漏洞](https://www.pgbouncer.org/changelog.html#pgbouncer-126x)** · 286 点 · 87 条评论 · [pgbouncer.org](https://www.pgbouncer.org/changelog.html#pgbouncer-126x) — 领衔漏洞：当 `auth_query` 返回 NULL 密码时，PgBouncer 1.6.0 至 1.26.1 会将字符串 `md5` 存作该用户的密码，随后允许以 `md5` 作为有效密码登录；在默认查询下，这会波及密码已过期的角色。此外还有九项修复：复制连接的 HBA 规则混淆、空密码 SCRAM 登录、`Parse` 期间发生 OOM 时的双重释放、跨连接池数据包泄露、超长 SCRAM nonce 导致的 45 字节栈溢出，以及 `KILL` 后的释放后使用漏洞。
- **[FreeBSD 15.2](https://www.freebsd.org/releases/15.2R/relnotes/)** · 246 点 · 68 条评论 · [freebsd.org](https://www.freebsd.org/releases/15.2R/relnotes/) — 发布说明：内核现默认启用 `-fstack-protector-strong` 编译，引导加载程序可识别 ELF 构造函数段，新增 `rge(4)` 驱动，以及常规的安全与勘误汇总。
- **[将 Unix 动态链接器与 C 标准库解耦](https://arxiv.org/abs/2612.23815)** · 240 点 · 93 条评论 · [arxiv.org](https://arxiv.org/abs/2612.23815) — Rui Ueyama 与 Takahiro Shinagawa 在加载器与 libc 之间定义了一套精简接口——加载器负责内存映射、符号解析与 TLS，libc 负责其余部分——在不破坏 ABI 的前提下据此重组了 glibc、musl 与 FreeBSD libc，并构建了一个同时兼容三者的新加载器，且支持在加载时进行全程序分析以实现控制流保护。
- **[新版 DeepSeek Flash 在我们的编程基准测试中击败 Sonnet 5.5 与 GPT-6 Astra](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)** · 233 点 · 96 条评论 · [requesty.ai](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark) — 基于 Requesty 自有 Go 后端的 129 项隐藏测试任务：DeepSeek V4.1 Flash 1214 解决了 113 项（87.6%），在 36 个模型中与 Sonnet 5.5 和 GPT-6 Astra 并列第四，全套跑完仅花费 $14.86，平均每解决一项任务成本 $0.13，而排在它前面的三个模型成本是它的 7.7–30×。Requesty 主营模型路由，不过各模型的测试框架完全一致，这一点颇为公允。
- **[Muse Ember 1.1](https://dev.meta.ai/models/muse-ember)** · 224 点 · 91 条评论 · [dev.meta.ai](https://dev.meta.ai/models/muse-ember) — Meta 体量最小的多模态模型，定位高频智能体子任务，页面用 Box 与 Cline 的客户背书替代了基准测试数据。
- **[月租 $799 的热水器用两张 RTX 4090 为你的淋浴加热并运行 AI](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html)** · 218 点 · 225 条评论 · [techspot.com](https://www.techspot.com/news/114988-799-month-water-heater-uses-two-rtx-4090s.html) — Superheat 的 I2C 设备：将两张水冷 4090、一颗 9950X3D、128 GB DDR5 和 6.5 TB NVMe 塞进一个温度上限 140°F 的 50 加仑水箱中；公司预计每月可产生最高 $600 的 GPU 租赁收入以抵扣 $799 的月租，另需缴纳 $4,000 可退押金。设备配备了备用加热器，以防推理算力需求枯竭。
- **[《新世纪福音战士》的字体排版（2019）](https://fontsinuse.com/uses/28760/neon-genesis-evangelion)** · 204 点 · 35 条评论 · [fontsinuse.com](https://fontsinuse.com/uses/28760/neon-genesis-evangelion) — Peiran Tan 发表在 Fonts In Use 上的文章，剖析 NGE 的标题卡及其源自 Matisse 字体的排版风格；一篇 2019 年旧文再度翻红。
- **[Xorg-Server 26.1.0](https://lists.x.org/archives/xorg-announce/2026-December/003775.html)** · 202 点 · 161 条评论 · [lists.x.org](https://lists.x.org/archives/xorg-announce/2026-December/003775.html) — 不含 Xwayland 的传统 X 服务器版本，打包了 xorg、Xephyr、Xnest、Xvfb、Xwin 与 Xquartz；评论区主要在讨论如今究竟还有谁在分发它。
- **[Show HN：AMDA – 无需 ROCm 在 AMD GPU 上运行 CUDA 二进制程序](https://github.com/cleett/amda)** · 200 点 · 59 条评论 · [github.com](https://github.com/cleett/amda) — 一个仅依赖 `std` 的 Rust 洁净室实现 GPU 运行时与编译器；只需将 `LD_LIBRARY_PATH` 指向它或用 `amda-run` 包装命令，未经修改的 CUDA、cuBLAS、NCCL 与 NVML 二进制程序即可直接经由 `/dev/kfd` 运行。作者已在 CDNA3（MI300X/MI325X）上验证通过，测试者则在 RDNA3/3.5 上完成验证。

## 仍在榜上的热门报道

超过 200 点的报道中有 129 篇此前已在归档中。其中仅 20 篇波动达到或超过 20 点，且没有任何一篇掉分。以下为全部留存条目，按点数变化排序：

| 报道标题 | 上期记录 | 12月17日 |
| --- | --- | --- |
| [The end of Anna's Archive](https://annas-archive.gl/) | 1,051 (12-16) | 3,827 (+2,776) |
| [AI undermines decades of research on effective problem solving](https://www.fast.ai/posts/2026-12-09-problem-finding/) | 221 (12-16) | 605 (+384) |
| [Opensky – Open-source alternative to OpenAI Skydive](https://github.com/saadkamal/opensky) | 315 (12-16) | 588 (+273) |
| [Allstate has been attacked almost continuously by AI tools](https://www.allstate.com/serviceupdate) | 325 (12-16) | 548 (+223) |
| [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) | 549 (12-16) | 735 (+186) |
| [Micron and Apple expand partnership with American-made memory](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) | 343 (12-16) | 516 (+173) |
| [Google to pay $1B, let schools opt out of AI mode in FTC settlement](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/) | 458 (12-16) | 617 (+159) |
| [We call upon Congress to protect open source and open-weight A.I.](https://openintelligence.foundation/protect-open-models/) | 1,140 (12-16) | 1,217 (+77) |
| [Volumetric clouds in WebGL 2, rendered in real time in the browser](https://cloud-lab-lovis.vercel.app) | 413 (12-16) | 484 (+71) |
| [I figured out how to handle cell phones in my classroom](https://jaywamsted.substack.com/p/i-dont-want-to-brag-but-i-solved) | 609 (12-16) | 661 (+52) |
| [Ubiquiti Introduces UniFi Remote and Hardware KVM](https://blog.ui.com/article/introducing-unifi-remote) | 250 (12-16) | 302 (+52) |
| [Researcher releases iOS zero-day after no response from Apple](https://github.com/lostfnm/hotd0g) | 2,465 (12-16) | 2,506 (+41) |
| [Rtings discovers TV firmware mentioning their name, used to cheat during testing [video]](https://www.youtube.com/watch?v=1Lka-hNXP74) | 980 (12-16) | 1,021 (+41) |
| [Elliptic Curve Discrete Logarithms in L[1/2] Time](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026) | 252 (12-16) | 290 (+38) |
| [openpilot 1.0](https://blog.comma.ai/openpilot1.0/) | 1,085 (12-16) | 1,121 (+36) |
| [Lutnick Demanded a 15% Stake in Samsung Before Last Year's U.S.-S.Korea Summit](https://www.ft.com/content/7113f4f7-7e41-493f-be6a-20a53878bc6b) | 388 (12-16) | 424 (+36) |
| [AI attack tools are making margin calls on tech debt](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/) | 484 (12-16) | 516 (+32) |
| [AI was cheap until we couldn't work without it](https://www.thepricer.org/ai-was-cheap-until-we-couldnt-work-without-it/) | 371 (12-16) | 402 (+31) |
| [Myths of Maths: The Golden Ratio](https://plus.maths.org/myths-maths-golden-ratio) | 212 (12-16) | 239 (+27) |
| [North Korea behind 83% of global crypto theft in 2026, report says](https://www.upi.com/Top_News/World-News/2026/12/16/North-Korea-crypto-theft-2026-83-percent-hacking-Binance/8841797409775/) | 310 (12-16) | 336 (+26) |
| [Go Contributions in the LLM Era](https://go.dev/blog/llm-era) | 507 (12-16) | 526 (+19) |
| [Ask HN: How do I stop getting dumber](https://news.ycombinator.com/item?id=50906074) | 650 (12-16) | 668 (+18) |
| [Ask HN: Are you using your co-workers vibecoded tools?](https://news.ycombinator.com/item?id=50908326) | 408 (12-16) | 424 (+16) |
| [Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) | 601 (12-16) | 613 (+12) |
| [Hospital closures cut patient mortality by shifting patients to better hospitals](https://www.aeaweb.org/articles?id=10.1257/aer.20231366) | 209 (12-16) | 220 (+11) |
| [DeepSeek-v4.1-Flash-1214](https://api-docs.deepseek.com/zh-cn/updates/) | 2,356 (12-16) | 2,366 (+10) |
| [Skydive](https://openai.com/index/meet-skydive/) | 1,688 (12-16) | 1,697 (+9) |
| [GPT-6.3 Astra is a beast at video creation and 3D modeling](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) | 939 (12-16) | 948 (+9) |
| [Privacy and Security Notice: Health100 Personal Health Records Privacy Policy](https://www.health100.com/phr_privacy_policy) | 402 (12-16) | 410 (+8) |
| [ZRuby: A Ruby Implementation in Zig](https://github.com/tenderlove/zruby) | 292 (12-16) | 300 (+8) |
| [How Diplomats See the World](https://asteriskmag.com/issues/15/how-diplomats-see-the-world) | 968 (12-16) | 974 (+6) |
| [Ask HN: How do you deal with AI anxiety?](https://news.ycombinator.com/item?id=50890747) | 676 (12-16) | 682 (+6) |
| [Principles of Loop Engineering](https://jonathannen.com/principles-of-loop-engineering/) | 579 (12-16) | 585 (+6) |
| [Ask HN: Is Hacker News getting slower?](https://news.ycombinator.com/item?id=50910683) | 280 (12-16) | 286 (+6) |
| [The Anthropic and OpenAI SDKs blew up my Go binary size by 75 MB](https://jo3-l.dev/posts/chonky-sdk/) | 243 (12-16) | 249 (+6) |
| [No home](https://ethanmarcotte.com/wrote/no-home/) | 548 (12-16) | 553 (+5) |
| [Evangelion UI](https://www.ff.bio/ui/evangelion) | 1,087 (12-16) | 1,091 (+4) |
| [MacBooks can feel what you type: read keystrokes from the built-in motion sensor](https://github.com/ds-kimi/keytremor) | 467 (12-16) | 471 (+4) |
| [The tech industry is discarding fifty years of software engineering wisdom](https://slissner.com/posts/has-the-tech-industry-just-gone-mad/) | 208 (12-16) | 212 (+4) |
| [Tell Congress: No ID Checks for Open Models](https://osaidefense.org/campaigns/stop-the-trace-act/) | 560 (12-16) | 563 (+3) |
| [Ask HN: What are your favorite niche books?](https://news.ycombinator.com/item?id=50865757) | 496 (12-16) | 499 (+3) |
| [Disappearing White Christmas](https://www.adriankrebs.ch/blog/white-christmas/) | 481 (12-16) | 484 (+3) |
| [Ask HN: Best podcasts of 2026?](https://news.ycombinator.com/item?id=50876124) | 474 (12-16) | 477 (+3) |
| [I got hacked and now treat local security with more care](https://mrlokans.work/posts/towards-a-more-secure-local-environment/) | 430 (12-16) | 433 (+3) |
| [Ask HN: What are you working on? (December 2026)](https://news.ycombinator.com/item?id=50880426) | 379 (12-16) | 382 (+3) |
| [Wait till AI turns its attention to papers in the humanities and social sciences](https://twitter.com/paulg/status/2132515722815316160) | 334 (12-16) | 337 (+3) |
| [NIH director says "Havana syndrome" research was manipulated, unethical](https://arstechnica.com/health/2026/12/nih-director-says-havana-syndrome-research-was-manipulated-unethical/) | 264 (12-16) | 267 (+3) |
| [Simulating iOS and Android](https://peachsim.com/why) | 257 (12-16) | 260 (+3) |
| [Show HN: Grad – open-source post-training stack for developers](https://github.com/gradiated/grad) | 228 (12-16) | 231 (+3) |
| [Algorithmic wage experiments destabilize nursing](https://ainowinstitute.org/publications/research/same-gig-different-pay) | 227 (12-16) | 230 (+3) |
| [Spanish court has ordered Proton to comply with LaLiga's request and block sites](https://twitter.com/ProtonVPN/status/2132843995231666445) | 219 (12-16) | 222 (+3) |
| [Kill Your Darlings: Your Network Edge Needs to Go](https://taggart-tech.com/edge/) | 215 (12-16) | 218 (+3) |
| [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | 1,777 (12-16) | 1,779 (+2) |
| [Is your son an open source AI hacker?](https://trustmebrocertificateauthority.com/doc/cs/security/2026-12-10-treginaldgibbons-isyoursonanopensourceaihacker.html) | 1,166 (12-16) | 1,168 (+2) |
| [Stop the STOP CSAM Act](https://blog.cryptographyengineering.com/2026/12/11/stop-the-stop-csam-act/) | 1,039 (12-16) | 1,041 (+2) |
| [Permission received from Arm to keep running this site](https://arm.jonpalmisc.com/?date=20261214) | 950 (12-16) | 952 (+2) |
| [Ask HN: What are you optimistic about?](https://news.ycombinator.com/item?id=50872798) | 705 (12-16) | 707 (+2) |
| [Linux for M4 Macs with Vulkan 1.4; M5 Launch Imminent; Gravity Linux Release](https://gravitylinux.org/blog/m4-release/) | 665 (12-16) | 667 (+2) |
| [Gemini Agent](https://gemini.google/overview/agent/) | 632 (12-16) | 634 (+2) |
| [Young viewers are losing interest in AI-made content](https://kidscreen.com/2026/05/04/report-young-viewers-are-rapidly-losing-interest-in-ai-made-content/) | 585 (12-16) | 587 (+2) |
| [Technical Review at Oxide](https://rfd.shared.oxide.computer/rfd/0801) | 511 (12-16) | 513 (+2) |
| [I cut GTA Online loading times by 70% (2021)](https://nee.lv/2021/02/28/How-I-cut-GTA-Online-loading-times-by-70/) | 415 (12-16) | 417 (+2) |
| [Engineered fabric cools skin by up to 12°C in extreme heat](https://www.kaust.edu.sa/en/news/engineered-fabric-cools-skin-by-up-to-12-degrees-celsius-in-extreme-heat) | 317 (12-16) | 319 (+2) |
| [How to get P-384 certificates from Let's Encrypt](https://sslboard.com/blog/p384-certificates-lets-encrypt.md/) | 271 (12-16) | 273 (+2) |
| [GPUI Kit 1.0](https://github.com/longbridge/gpui-kit/releases/tag/v1.0.0) | 252 (12-16) | 254 (+2) |
| [GitHub Sponsors is still not paying thousands of dollars to open source devs](https://tadhglewis.dev/github-sponsors-not-paid/) | 1,775 (12-16) | 1,776 (+1) |
| [OpenFace – A permanent archive for open-source AI models](https://openface.co/) | 1,011 (12-16) | 1,012 (+1) |
| [Search smuggling: AI rigs its research to prove its point](https://www.danshapiro.com/blog/2026/12/search-smuggling/) | 789 (12-16) | 790 (+1) |
| [I found re-used images in Alzheimer's papers](https://science.caseyhandmer.com/alzheimers/) | 772 (12-16) | 773 (+1) |
| [Qwen-SVG](https://github.com/QwenLM/Qwen-SVG) | 767 (12-16) | 768 (+1) |
| [HashiCorp HCP Terraform is still down after the weekend](https://status.hashicorp.com) | 720 (12-16) | 721 (+1) |
| [AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors](https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/) | 704 (12-16) | 705 (+1) |
| [First steps on a new server](https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/) | 639 (12-16) | 640 (+1) |
| [I’m leaving Canonical and planning to support open source software in Namibia](https://vurt.org/articles/leaving-canonical/) | 622 (12-16) | 623 (+1) |
| [Google Antigravity CLI: 287 GB written in ~3.5h for a 25 MB background task log](https://github.com/google-antigravity/antigravity-cli/issues/1641) | 548 (12-16) | 549 (+1) |
| [GPT-6.3 Astra is 1 point behind Claude Fable 5.2 at ~4x lower cost per task](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) | 530 (12-16) | 531 (+1) |
| [TableTop-Beamer: Atmospheric projection mapping for tabletop board games](https://github.com/McFredward/TableTop-Beamer) | 416 (12-16) | 417 (+1) |
| [Show HN: I built a retro game console for my kids](https://simedw.com/2026/12/10/skiva-retro-console/) | 413 (12-16) | 414 (+1) |
| [MediaTek AP driver: WPA2/WPA3 auth bypass, SAE key recovery, pre-auth DoS, more](https://www.openwall.com/lists/oss-security/2026/12/12/5) | 402 (12-16) | 403 (+1) |
| [Apple's password reset was offline with error 503](https://iforgot.apple.com/) | 394 (12-16) | 395 (+1) |
| [Ask HN: Technical books for learning AI?](https://news.ycombinator.com/item?id=50854831) | 376 (12-16) | 377 (+1) |
| [Notes on the TRACE Act](https://neilmacintyre.com/posts/trace-act/) | 353 (12-16) | 354 (+1) |
| [CVE-2026-146431: Dropbear SSH Timing Leak Allows Extraction of Ecdsa Private Key](https://nvd.nist.gov/vuln/detail/cve-2026-146431) | 333 (12-16) | 334 (+1) |
| [Deterministic BitTorrent Infohashes for Open-Weight Models](https://github.com/pirateface/pirateface_cli/blob/main/docs/PACKING_SPEC.md) | 324 (12-16) | 325 (+1) |
| [Unauthorized access to the information system of France's Ministry of Finance](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/) | 310 (12-16) | 311 (+1) |
| [US cybersecurity firm Kryptos Logic provided code which powered Predator spyware](https://www.lighthousereports.com/investigation/hidden-exploits/) | 300 (12-16) | 301 (+1) |
| [Acorn Computers co-founder Chris Curry dies aged 80](https://www.bbc.co.uk/news/articles/cw62p1pevy79o) | 289 (12-16) | 290 (+1) |
| [Google Fi adds Verizon as a second 5G network](https://blog.google/products-and-platforms/products/google-fi-wireless/super-network/) | 278 (12-16) | 279 (+1) |
| [Lean is cool, but have you heard of Dafny?](https://gavinray97.github.io/blog/lean-is-cool-but-have-you-heard-of-dafny) | 271 (12-16) | 272 (+1) |
| [Crush v1.0](https://github.com/charmbracelet/crush/releases/tag/v1.0.0) | 265 (12-16) | 266 (+1) |
| [Evolution strategies at scale: LLM fine-tuning beyond reinforcement learning](https://arxiv.org/abs/2509.24372) | 231 (12-16) | 232 (+1) |
| [Show HN: No Slop UI](https://no-slop-ui.dev/) | 219 (12-16) | 220 (+1) |
| [Artex: AI autonomous penetration testing system](https://github.com/BaaRai/ARTEX) | 217 (12-16) | 218 (+1) |
| [Where we live, and where we don't](https://wherewelive.bogachev.fr/) | 215 (12-16) | 216 (+1) |
| [US govt and frontier AI labs plotting to kill off open-weight AI models?](https://twitter.com/franzbruckhoff/status/2130839147124519241) | 987 (12-16) | 987 (+0) |
| [Attention really is all you need](https://nickalexander.org/attention-really-is-all-you-need.html) | 851 (12-16) | 851 (+0) |
| [GitLab pushes a prompt injection to every instance](https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/) | 784 (12-16) | 784 (+0) |
| [MSNightmare, researcher who disclosed 14 Windows zero days, reportedly dead](https://blog.projectnightcrawler.dev/posts/2026-12-10-yes-he-is-indeed-gone-and-it-is-difficult-to-process/) | 648 (12-16) | 648 (+0) |
| [The abc conjecture [pdf]](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) | 634 (12-16) | 634 (+0) |
| [Bring back netbooks please](https://jetgirl.art/bring-back-netbooks-please/) | 606 (12-16) | 606 (+0) |
| [Gemini Transcribe 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/) | 591 (12-16) | 591 (+0) |
| [A Statement from Cryptography Researchers](https://cryptography-letter.ai) | 581 (12-16) | 581 (+0) |
| [Portable Markdown – A PDF Alternative](https://portablemarkdown.com) | 580 (12-16) | 580 (+0) |
| [Cat Petting Simulator](https://pet-the-cat.pages.dev/) | 551 (12-16) | 551 (+0) |
| [Claude suspected I was removing DRM from Kindle books I own and shut itself down](https://twitter.com/jcenters/status/2131159012800626885) | 532 (12-16) | 532 (+0) |
| [Detecting unreported random number generation in scientific papers](https://moreisdifferent.blog/p/detecting-random-number-generator) | 530 (12-16) | 530 (+0) |
| [Compromising Global Passport, Visa and Immigration Systems](https://eaton-works.com/2026/12/10/god-mode-at-the-border/) | 520 (12-16) | 520 (+0) |
| [Apple Store subscription trial sign-ups](https://consumerrights.wiki/w/Apple_Store_subscription_trial_sign-ups) | 493 (12-16) | 493 (+0) |
| [The extended Riemann hypothesis](https://math.mit.edu/~drew/erh/) | 489 (12-16) | 489 (+0) |
| [Jank is being renamed to ClojureNative](https://jank-lang.org/blog/2026-12-11-clojurenative/) | 467 (12-16) | 467 (+0) |
| [The SØPHIA Android app can spot undercover cop cars using WiFi and Bluetooth](https://www.thedrive.com/news/your-phone-can-spot-undercover-cop-cars-for-you-using-wifi-and-bluetooth) | 453 (12-16) | 453 (+0) |
| [AI is writing the equivalent of the public internet every 15 days](https://www.sid.ai/research/llm-output-vs-human-text) | 452 (12-16) | 452 (+0) |
| [I turned my hometown into a 144 km² open world by talking to an old Echo Dot](https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/) | 420 (12-16) | 420 (+0) |
| [Cosmopolitan v5.0](https://github.com/jart/cosmopolitan/releases/tag/5.0.0) | 412 (12-16) | 412 (+0) |
| [The vulnerability flood is 40 years of technical debt [pdf]](https://spaf.cerias.purdue.edu/pers/Spafford-DontBlameTheAuditor-preprint.pdf) | 410 (12-16) | 410 (+0) |
| [Memory safe C and C++, checked at compile time](https://safe-c-project.github.io/) | 354 (12-16) | 354 (+0) |
| [Installing PWA just became way easier](https://blogs.windows.com/msedgedev/2026/12/10/making-the-web-a-better-place-to-discover-and-install-apps/) | 335 (12-16) | 335 (+0) |
| [Service Degradation on Microsoft 365](https://status.cloud.microsoft/#2026-12-14) | 322 (12-16) | 322 (+0) |
| [Opus and Sonnet keep breaking written rules in skills](https://ajaychavda.com/blog/turn-off-superpowers-frontier-models) | 309 (12-16) | 309 (+0) |
| [Don McLean has died](https://apnews.com/article/don-mclean-dead-american-pie-095dd9178ebf867f1994e44b65100dfa) | 300 (12-16) | 300 (+0) |
| [Seagate has sold out all of next years HDD supply, raising prices to test demand](https://www.tomshardware.com/pc-components/hdds/seagate-has-sold-out-all-of-next-years-hdd-supply-keeps-raising-prices-to-test-demand-and-still-hasnt-hit-a-price-ceiling-margins-surge-from-20-percent-to-60-percent-amid-14-quarter-shortage) | 294 (12-16) | 294 (+0) |
| [Critical security update in Home Assistant 2026.12.2](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/) | 286 (12-16) | 286 (+0) |
| [Global Azure Outage](https://azure.status.microsoft/en-us/status) | 270 (12-16) | 270 (+0) |
| [Rust Needs to Decentralize](https://jyn.dev/rust-needs-to-decentralize/) | 263 (12-16) | 263 (+0) |
| [Ancient DNA shows no sign of modern dog breeds until the Middle Ages](https://arstechnica.com/science/2026/12/europes-dog-breeds-can-be-traced-back-to-the-middle-ages/) | 230 (12-16) | 230 (+0) |
| [Native macOS on OnePlus Pad 2 Pro](https://github.com/yzddmr6/onepluspad-2pro-macos/blob/main/README.en.md) | 222 (12-16) | 222 (+0) |
| [Extracting Smart Home Device Firmware with Electromagnetic Fault Injection](https://github.com/vegantransistor/BoschSmartHome/blob/main/P2/README.md) | 211 (12-16) | 211 (+0) |
| [Programming Vehicles in Games](https://wassimulator.com/blog/programming-vehicles-in-games) | 211 (12-16) | 211 (+0) |
| [A guide through civil court for people who show up alone](https://free.law/justice-initiatives/litigant-portal/) | 210 (12-16) | 210 (+0) |

## 主线脉络

今天的首页几乎全在讲“被锁在门外”，而且没有一起是因为真出了什么故障。加拿大一项新法允许部长命令企业在产品中内置监控能力，并禁止企业对外披露。一款前沿模型仅仅因为付费用户的提示词里出现了华为 GPU 的型号，就静默将请求降级到更弱的模型。Google 在半夜因*怀疑*违反服务条款，直接暂停了客户的整个项目——数据库、登录系统、密钥、网站无一幸免——而申诉入口只是一个文本框。某个应用的相机权限明明显示为 `denied`，系统相机守护进程却照样把画面帧递了过去，因为它去另一个对象上校验权限了。一个账单邮箱突然被封，申诉流程却陷进了短信验证的死循环。而《掌控你的手机》则是这一问题的普遍写照：一家银行的应用程序仅仅因为你安装了一款第三方输入法就拒绝运行。每一次的失效模式如出一辙——决定由系统自动做出，却没有任何具体的人对这个决定负责。那家 GCP 公司在把帖子发上 HN 两小时后拿回了自己的项目。那不叫客服渠道，那叫带排行榜的抽奖。

第二条脉络，是这种封锁与把关的代价，以及谁正在绕开它搞建设。DeepSeek V4.1 Flash 发布仅仅四天后，Requesty 的基准测试显示它已与 Sonnet 5.5 和 GPT-6 Astra 打成平手，而每解决一项任务的成本只有后两者的七分之一到三十分之一；Mistral 紧接着放出两款开放权重模型，号称以极小比例的参数量达到同等价位水平；Meta 则推出了另一款面向子任务的小型多模态模型。与此同时，桌面端用户正按 GB 计算着上涨的内存价格，opencode 弃用 Chromium 改写 Rust 版（顺便把 15× 的启动提速吹成了 100×），还有人把两张 4090 当成热水器往外租。经济学规律正在向小型化、本地化和低成本收敛——而这恰恰会让实验室那套“关键词过滤 + KYC 审查”的守门机制对各方而言都变得越来越昂贵。在 Opus 5.5 那条讨论串里，癌症免疫疗法、模糊测试和 Kindle 越狱被并列在一起。这些用户不会就此停止提问；他们只会去买那个肯回答问题的模型。

第三条脉络，在于究竟由谁来承担核验责任。《我不想看你的 Claude 输出》要求生成文本的人自己先读过并为其负责，而评论者提出的框架——接收方最终被迫支付验证成本——同样适用于 Anthropic 本周发布的数百项“猜想”与那份 1,700 万行 Lean 代码转储。同一家公司在同一周交出了两份截然不同的答卷：一份是附带 $120,000 研究资助、老实标明“尚未经实验证实”的开放目录；另一份则是顶着优先权压力仓促放出的杂乱代码堆，被外界直斥为反科学。这两件产物之间的鸿沟，正是“主张”与“事实”之间的鸿沟，而今年人们只能靠公开论战来维持这条边界。与此同时，那位里加的开发者在 AI 编程助手的会话日志里找回了自己的灾备脚本——这大概是今天所有人关于这些工具究竟有何用处最诚实的一句话。
