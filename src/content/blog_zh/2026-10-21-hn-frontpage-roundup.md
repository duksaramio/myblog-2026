---
title: "Hacker News 首页精选 — 2026年10月21日"
pubDate: 2026-10-21
description: "61 篇报道突破 200 点，其中 25 篇为新上榜。今天的首页其实是一个故事的四个切面：支撑半壁互联网的 PHP 爆出两个 CVE 漏洞——由模型发现、延迟披露，最终在混乱中发布补丁。"
draft: false
tags: ["hacker-news", "roundup", "ai", "tech"]
lang: "zh"
---

今天共有 61 篇报道突破 200 点。其中 36 篇昨天已在榜上，25 篇为新上榜。今天的新上榜内容比本月任何一天都更加集中，因为一个主题吞掉了整个首页：PHP。

前六十名中有六篇独立投稿都围绕着同样的两个 CVE——安全公告、发布标签、Wiz 的技术分析、PHP Foundation 的事后复盘、一篇 Tell HN 讨论帖，以及荷兰国家网络安全中心因自身网站运行 PHP 而下线的消息。再加上那家私钥竟是数字 4 的 CA 机构，今天真正的主题其实枯燥而老套：**互联网是一层叠一层的共享依赖，而维护最底层的人，不过是三四名志愿者和一笔年度资助。**

## PHP：两个 CVE、七成网站，以及糟糕透顶的周二 — 1,485 点

**1,485 点** · 647 条评论 · [php.net](https://www.php.net/archive/2026.php#2026-10-21-5) · [HN 讨论](https://news.ycombinator.com/item?id=50172041)

PHP 核心引擎中存在两个无需身份验证的远程代码执行（RCE）漏洞，今天正式披露，并在 8.5.12、8.4.27、8.3.36 和 8.2.35 版本中修复。

**CVE-2026-109618**（经由 OOM 内存损坏实现的 RCE）：如果请求在不恰当的瞬间触及 `memory_limit`，PHP 会遗留未完全初始化的内部请求数据，并在后续将其当作有效数据使用。在搭配 `mod_php` 的 Apache 上，未经身份验证的请求会在*任何应用代码运行之前*触发该漏洞——默认配置下已证实可实现完整 RCE。**CVE-2026-109619**（经由残留全局状态实现的 RCE）：在错误时机发生的致命错误会导致内部状态指向先前请求的内存，同一 worker 处理的下一个请求便可加以利用。两个漏洞均位于内存管理和错误处理模块中，也就是说，每个请求都会经过这段代码。

公告中的缓解建议很值得当作一份“替代方案有多糟糕”的记录来读：将 `memory_limit=-1`“最好以应用无法覆盖的方式”设置，把 `post_max_size` 限制在 8M，设置 `session.upload_progress.enabled=0` 并重启*所有* worker，在 8.5 版本中设置 `fatal_error_backtraces=0`，且不要依赖 `ini_set()` 或 `.user.ini`，因为它们生效得太晚。PHP 8.1 及更早版本不会获得上游修复；安全团队手动向 `PHP-7.4-CVE-2026-109618-109619`、`PHP-8.0-…` 和 `PHP-8.1-…` 分支发布了最小化源码向后移植（backport），以便没有 LTS 供应商支持的用户自行编译。

随后披露流程彻底失控，这也是撑起 647 条评论的部分。10 月 20 日约 15:00 UTC，CVE 编号泄露到论坛和社交媒体上，同时附带了错误的发布时间和错误的 CVSS 评分 10.0（实际为 9.2）。PHP 将预先公告提前至 19:30 UTC，并将发布日期从 10 月 22 日提前到 10 月 21 日。参与报告的公司之一 Calif 误发了一段概念验证（PoC）视频。而今天 07:41 UTC，在协调发布时间之前六个多小时，**Chainguard 单方面发布了包含修复补丁的构建镜像**——这意味着在其他人仍在等待时，任何攻击者都能直接从二进制层面研究补丁。

评论区展现的正是失控披露的实际代价。评论者报告称 DigiD、RTL 和荷兰议会已下线相关站点；比利时 CCB 同样关闭了网站；补丁发布两小时半后，WP Engine 仍停留在 8.4.26 版本。一位评论者称自己在个人网站上导出了数据库并关闭了全部服务。这些说法应视为未经核实的个人陈述，但结构性事实成立：在那六个小时里，手里握有修复方案的只有那些会看 diff 的人，而没有修复方案的则是运行 Drupal 的站点。

## 漏洞由模型发现 — 416 点

**416 点** · 160 条评论 · [wiz.io](https://www.wiz.io/blog/php2shell-php-rce) · [HN 讨论](https://news.ycombinator.com/item?id=50180836)

Wiz 的文章是偏向技术细节的一篇，其自身的叙事框架本身就是新闻：这些缺陷已经存在了“十多年”，而证明其可利用性“需要一套极其复杂的步骤链，处于人类研究人员在实践中所能企及的边缘”。前沿模型抹平了这道门槛。Wiz 点名感谢了 Wiz Atlas、Gemini 4 Argon 和 GPT-5.6 Sol，并表示 Argon 参与了漏洞发现、利用链开发、攻击检测和补丁验证。他们的 PoC 在 WordPress、Drupal 和 Joomla 上均成功运行。追溯至 5.4 的每一个 PHP 版本都至少受其中一个问题影响。

评论区关于漏洞归属的争论是今天页面上最犀利的部分。时间线大致如下：Calif（在 Patch the Planet 项目下进行审计）于 8 月 11 日使用面向消费者的模型报告了一个无条件 RCE；OpenAI 在同一天独立报告了相同的根因；Wiz 随后在 8 月 24 日提交了报告。评论者如今在争论谁抢先发现了漏洞，以及一家公司公开的 PoC 工作是否最终流入了另一家的训练数据。这个问题从外部无法查证，而且相比之下，更具普遍意义的结论要重要得多：**将一个存在十年的内存安全漏洞转化为可用攻击载荷的成本刚刚下降了一个数量级，并且是对所有人同时下降。**

如果你负责基础设施运维，得出的结论不该是“PHP 很烂”。而应当是：过去因为需要专家花三周时间构造利用链而被视为“实际上不可利用”的那类漏洞，现在只需专家在另一块屏幕上开着模型花三个小时就能利用。你的补丁 SLA 还是按旧数字校准的。

## PHP Foundation 称此次延误属于结构性失灵 — 418 点

**418 点** · 204 条评论 · [thephp.foundation](https://thephp.foundation/blog/2026/10/21/todays-php-security-release-and-how-were-strengthening-php-security/) · [HN 讨论](https://news.ycombinator.com/item?id=50182987)

这是今天发布的最有价值的一份文档，也是因为挂在基金会博客上而没人会去读的一份。2024 年，PHP 获得了多年来首次外部安全审计——由 Sovereign Tech Agency 资助、通过 OSTIF 组织、由 Quarkslab 执行。在修复 Quarkslab 发现的一个问题时，一名与基金会签约的核心开发者发现了该 OOM 漏洞的最初迹象。2024 年时曾推演过潜在的利用方式，但未能找到具体利用向量，于是被调低了优先级。

修复该漏洞意味着必须在几种各会破坏某些东西的方案间做出抉择：破坏向后兼容性、引入新的拒绝服务风险，或是修改大量第三方扩展。安全团队采用共识决策机制，因此迟迟无法拍板，“修复工作在几个月里反复停滞又重启”。基金会的原话是：**“我们不会掩饰：这次延误是一场结构性失灵，既源于安全团队的决策流程，也源于资源的匮乏。”**

自那以来的变化包括：2026 年 5 月成立了生态安全团队（Ecosystem Security Team）；设立了一名“常驻 AI 安全工程师”；7 月和 9 月又新增了两名全职付费安全人员；使用 Claude Mythos 开展 Alpha-Omega 扫描，使用 OpenAI 的 Daybreak Red 验证报告，并搭建了 sanitizer 构建及分平台复现环境；7 月 30 日起由 Calif 开展外部审计，同时还有 Trail of Bits 的另一项审计。漏洞报告数量急剧上升——自 7 月 1 日以来已有 15 个 CVE，外加超过 100 份无效、重复或无法复现的报告。如果你曾好奇“维护者不堪重负”在预算表上究竟长什么样，这就是答案：一个影响 70% 网站的语言内存管理漏洞等了两年，只因必须拍板方案的团队无法达成共识，又没钱雇一个能一锤定音的人。

## Show HN：带审批许可系统的《模拟城市》 — 895 点

**895 点** · 406 条评论 · [permit.petercai.com](https://permit.petercai.com/) · [HN 讨论](https://news.ycombinator.com/item?id=50170593)

《Permit Pending》是一款城市模拟游戏，在里面你不是全能的上帝，而是民选市长，每一栋公寓楼都要经历听证会、反对意见、诉讼和上诉。宣传文案里的演示案例就概括了全部主旨：第 1 个月，房租上涨；第 3 个月，你修改区划允许建 12 层；第 4 个月，邻居们因停车位和“社区风貌”组织抗议；第 7 个月，你用建筑高度换停车位，楼降到了 6 层；第 8 个月，缩小后的项目算不过账，开发商要求减税；第 9 个月，住房倡导者抱怨保障性住房比例不够；第 11 个月，上诉与诉讼接踵而至；第 42 个月，房租仍在上涨，所有人都在怪你；第 48 个月，迎来大选。

这不只是游戏机制，而是对“为什么房子建不起来”的浓缩建模，也是近几个月首页上最诚实的一款市政模拟软件。底层的模拟包含拥有年龄、收入和住所的居民；会招聘、扩张和迁出的企业；七席议会；投票率高且影响力远超其人数比例的利益群体；以及一家专门报道你最低停车位配额要求的本地报纸。

评论大多在要求*更高*的还原度——比如全镇 250% 的人都在上面签字的请愿书，或者在根本不存在的路口出现幽灵交通拥堵。有人指出这是两周内第二个“现实比《模拟城市》更糟，因为公众有发言权”的项目。也有少数人反馈 WebGL 崩溃，以及教程在第一分钟就把所有按钮一股脑倒给玩家。这些批评都很中肯。但真正有意思的是，居然有值 895 点的人想玩一款关于区划听证会的游戏。

## 八位比特的信任 — 730 点

**730 点** · 357 条评论 · [scotthelme.co.uk](https://scotthelme.co.uk/eight-bits-of-trust-emudhras-ca-keys-cracked-in-milliseconds/) · [HN 讨论](https://news.ycombinator.com/item?id=50177916)

昨天的汇总把 eMudhra 中间 CA 私钥泄露当作一条新闻事件来报道。今天 Scott Helme 发布了技术解析，比新闻本身更精彩。

eMudhra 的其中一把 P-384 私钥就是整数 4。其余几把分别是 56、115、155、156、230、66 和 237。正确的 P-384 私钥应当是一个随机的 384 位数字——大约有 10¹¹⁵ 种可能。eMudhra 的私钥则是 47 个字节的零后面跟着 1 个字节。暴力破解无非就是计算 `1×G`、`2×G`、`3×G` 到 255 为止。Helme 拉取了 Mozilla 公告附件中的全部 16 张证书，在一台笔记本电脑上用了不到一秒就还原出了每一把私钥。

共涉及八个中间 CA：六个 TLS 签发 CA（DV、OV 和 EV，各两代）以及两个代码签名 CA，全部于 2025 年 4 月生成，并全部于 2025 年 5 月由 Sectigo 的 `AAA Certificate Services` 根证书交叉签名。这些证书从表面上看没有任何异常——由 `d = 4` 推导出的公钥是椭圆曲线上完全合法的点，所有结构性校验都能通过。唯一能发现问题的方法就是去试一试。

其后果不是“有人偷走了私钥”，而是“私钥从来就不是秘密”。过去十七个月里的任何时刻，任何看过其中一张证书的人都能在几毫秒内还原出私钥，而且根本无从知晓是否有人这么做过。Chrome 给出的安抚——CT 日志显示没有任何 TLS 证书曾链向这些 CA，因此伪造证书默认不会被信任——虽然属实，但适用范围很窄。CT 只能检测误签发而无法阻止它，并且大量软件根本不检查 CT。

发现这一问题的方法是最值得借鉴的细节：最初的报告者 Wayne 直接拿 Google 的 `paranoid_crypto` 跑了一遍 CCADB 证书库，立刻就命中了结果。延续了十年的“肯定有人检查过了吧”的侥幸心理，最终被一个静态检查工具终结。

## 1.5°C 目标正式成为过去式 — 594 点

**594 点** · 725 条评论 · [unric.org](https://unric.org/en/unep-emissions-gap-report-2026-1-5-degree-overshoot/) · [HN 讨论](https://news.ycombinator.com/item?id=50177911)

联合国环境规划署（UNEP）的《2026 年排放差距报告》标题为《折返点》（The Point of Return），其中最关键的一句话毫无委婉余地：**“在‘无超调或有限超调’的前提下弥合 1.5°C 排放差距的机会已经丧失。”** 新目标是控制在 2°C 以下，并在本世纪末回落至 1.5。

账面数字毫不留情。相对于 2025 年的水平，排放量需要在 2030 年前下降 18%，2035 年前下降 45%，2040 年前下降 69%。如果当前所有国家自主贡献（NDC）得到全面落实，对应的降幅分别为 2030 年前 5–8% 和 2035 年前 11–15%。实际所需的减排速度大约是连续十年每年削减 6%——没有任何大型经济体曾持续保持过这一增速。

报告自身的政治账本比物理数据更有意思。G20 成员中只有六个——中国、印度、印度尼西亚、俄罗斯、南非和土耳其——被评估为有望实现其无条件 2030 年目标；欧盟的评估结果为“尚无定论”；而阿根廷、沙特阿拉伯和美国是仅有的尚未提交新 2035 年目标的成员。把这份名单再读一遍。步入正轨的国家，其排放轨迹是由产业政策和电网建设驱动的，而不是气候承诺。

评论区最主流的论调仍是围绕核能的争论，已经吵了十年仍未解决。排在第二位的论点则更为坦诚：即便升温超标后再降回来，滞后效应（hysteresis）意味着你得到的不再是同一个气候系统。冰盖不会按政策时间表重新凝结。

## CSS 的未来 — 573 点

**573 点** · 255 条评论 · [joshwcomeau.com](https://www.joshwcomeau.com/css/interop-2027/) · [HN 讨论](https://news.ycombinator.com/item?id=50175070)

Josh Comeau 梳理了将通过 Interop 2027 进程进入 CSS 的新特性：用于样式表内真正函数的 `@function`、条件逻辑，以及一批酝酿已久的布局和样式原语。他的观点是，CSS 用了十五年时间充当一门人人都想绕开的工具语言，如今正在悄然变得好用。

评论区的分化才是真正有意思的数据。一半评论来自编写原生 HTML/CSS/JS 的开发者，他们表示开发体验从未如此之好，却不知该如何向只用框架的同事解释这一点。另一半则是一份这么多年过去*依然*残缺的清单：无法自定义样式或定位的原生 tooltip、在触屏上依然不好用的日期选择器、没有可靠方法呼出或检测系统软键盘、依然需要自定义组件和 JavaScript 才能搞定的表单控件。一位评论者的总结既残酷又公允：当输入原语仍未完工时，却在“无用的视觉花活上堆砌无穷的复杂度”。

两种说法都没错，原因在于结构性限制。增加 `@function` 是增量式的——它不会破坏现有网页。而修复日期输入框意味着要同时对齐三大平台渲染器和所有历史遗留预期，所以迟迟不会发生。CSS 的演进取决于“加什么不会出事”，而非“什么最被需要”。

## 我该教儿子些什么？ — 464 点

**464 点** · 611 条评论 · [stevekrouse.com](https://stevekrouse.com/ends) · [HN 讨论](https://news.ycombinator.com/item?id=50169707)

Steve Krouse 即将迎来第一个孩子，他最具经济价值的技能是编程，而他刚读完 Neil Postman 1995 年的《教育的终结》（*The End of Education*）。这篇文章是今天页面上关于“这一切究竟为了什么”写得最好的一篇，而且它并没有给出一份课程表。

全文的论证围绕林迪效应（Lindy effect）展开。哈佛、耶鲁和普林斯顿创立之初是为了培养神职人员；最初的理由消亡了，但这些机构却留存了下来。学校挺过了广播、电影、电视和互联网的冲击，其存续原因从来不是公开宣称的宗旨——而是捐赠基金、声望，以及一个安置孩子的地方。Krouse 坦承自己在 2013 年曾预言慕课（MOOC）会颠覆教育但判断失误，并指出每一个宣告学校已死的技术专家，都只是加入了长长一列先行预言失败者的行列。

他由此引出的观点最值得保留：教育的目的会*转移*，而他最终落脚的存续目的，是培养“善用资源解决问题的能力（resourceful）”——能够调动一切现有资源去发现并解决问题。随后他意识到，这恰恰就是他如今在 AI 身上看到被做到极致的能力，于是不得不面对这一发现对原本定义造成的冲击。他没有给出答案。611 条评论里的人们都在尝试作答。

## No Kings 封号风波与“租来的扩音器”难题 — 459 点

**459 点** · 432 条评论 · [techdirt.com](https://www.techdirt.com/2026/10/20/accident-or-not-the-no-kings-takedown-is-why-you-shouldnt-rent-your-megaphone-from-zuck/) · [HN 讨论](https://news.ycombinator.com/item?id=50181137)

周末期间，No Kings 的 Instagram 账号被封禁了约一小时，管理员访问权限也被锁定了数小时。Meta 随后致歉。Mike Masnick 沿用 Will Robinson 和 Tim Chambers 的观点指出，此事是否出于故意并不重要：**问题在于平台有能力这么做。**

Masnick 确实转述了 Meta 给出的实际解释，比阴谋论平淡得多：网络安全系统检测到“一个 Claude 工具正在读取个人主页、帖子和话题标签”，10 月 17 日流量在高频突发中增长了约 4 倍，特征更符合自动化机器人流量而非人类浏览。一个正在为全国性抗议活动预热、且有人用 AI 助手监测提及动态的账号，在监控系统眼里就是这副模样。他还指出，在如此庞大的体量下靠人工审核是不现实的，因此“Meta 这件事干得很糟”不是丑闻，而是一种客观约束。

他接下来的推论正是评论区出现分歧的地方。Masnick 的答案是去中心化——自己掌控账号，保留一条能让内容和社交关系完整迁移的退路，把“协议而非平台”当作现实应对。而评论区给出的反驳在实践中总是占上风：人就在 Meta 上，组织抗议就必须到受众所在的地方触达他们，一个没人关注的 Mastodon 账号根本算不上扩音器。两种说法都对。人们给出的唯一折中方案并不好受——建好备份、继续使用平台，并接受你的传播触达权只是租来的这一事实。

## 德国选择党的 421,179 封邮件 — 383 点

**383 点** · 550 条评论 · [heistberlin.com](https://www.heistberlin.com/news/afd-leak-what-421-179-hacked-emails-show-about-the-german-far-right/) · [HN 讨论](https://news.ycombinator.com/item?id=50163502)

281 GB、421,179 封德国选择党（AfD）党内电子邮件于周一在网上公开，并由柏林员工持股杂志 HEIST 进行了报道。页面免费加载部分的摘录包括：种族主义辱骂、犹太人统治世界的反犹阴谋论、把难民制成手提包和靴子的笑话、关于是否应在边境射杀难民的讨论、印有纳粹万字旗和“Heil Hitler”的圣诞贺卡，以及一篇署名为“Heil und Sieg”的邮件讨论。

HEIST 在文章 21% 的位置设置了付费墙，因此档案本身藏在邮件订阅门槛之后。550 条评论都在围绕这起泄露事件争论，而非阅读内容本身。真正具有新闻价值的，并不是一个极右翼政党的内部邮件充满种族主义言论——而是 421,179 封邮件的体量足以勾勒出该党内部的派系版图，且德国媒体如今已经掌握了这份资料。基于黑客泄露的问责新闻，刊登在大多数读者根本打不开的付费墙网站上。这就是当代泄密事件的标准形态：完整的证据记录，但无处传播。

## Google 开源面向 TPU 的 PyTorch 后端 — 375 点

**375 点** · 86 条评论 · [github.com/google-pytorch](https://github.com/google-pytorch/torch_tpu) · [HN 讨论](https://news.ycombinator.com/item?id=50169053)

TorchTPU 是一个原生的 TPU PyTorch 后端：提供针对 TPU 算子的自定义 ATen 内核、基于 XLA 计算图的编译缓存、数据并行与张量并行、`torch.compile()` 集成，以及 Llama、Qwen、ResNet、DLRM、minGPT 和 UNet 的可运行示例。支持 `pip install torch_tpu==0.2.0`、Python 3.11+，并附带面向 v6e TPU VM 构建的 notebook。

战略意图不言自明，评论区仅用三条回复就点破了：Google 真正的护城河是“卖铲子”，任何能在你的铲子上顺畅运行的框架都能帮你卖出更多铲子。模型都聚集在 PyTorch 生态里；让 TPU 成为 PyTorch 的一等目标后端，才能避免仅仅因为生态惯性而不断把工作负载拱手让给 NVIDIA。有人指出 AWS 两年前就用 `torch-neuronx` 做过同样的事，这才是恰当的参照系——如今这只是入场券，谈不上差异化优势。

评论区提出了一个真正耐人寻味但无人作答的问题：如果护城河既不在模型也不在推理服务层，那它难道只剩下硬件了吗？而如果答案是肯定的，前沿实验室又会面临怎样的局面？

## Muse 会暴露你分享的一切内容 — 373 点

**373 点** · 157 条评论 · [arstechnica.com](https://arstechnica.com/security/2026/10/meta-muse-exposes-users-personal-and-business-secrets-when-they-share-conversations/) · [HN 讨论](https://news.ycombinator.com/item?id=50174687)

安全公司 Claroc 仅通过一次被动 DNS 查询就枚举出了 **6,800 条 Muse 分享链接**。漏洞根源在于一项设计决策：每个 Muse 分享页面都位于 `<conversation-title>-<8 hex chars>.cf.metaaiusercontent.com`。把对话标题放进*子域名*里意味着公共 DNS 会记录它，而被动 DNS 数据库既可检索又可商业化获取。Meta 目前已暂停该分享功能。

在他们点开的几百条链接里包含：一名候选人为某前沿 AI 实验室保密高管猎聘电话准备的笔记，其中点出了内部联系人姓名与会议时间；一家营销公司标明呈交 CEO 的内部营收复盘；一份写有具体金额的小企业贷款申请；一份附带银行欺诈预警和部分账号的待办清单；一名房地产投资者的业绩报告，包含两处地址与精确回报率；以及某公司全年的员工休假日程表。Claroc 于 10 月 8 日通过 Meta 的漏洞赏金计划提交了报告，直到 Ars 媒体介入询问后才收到回复。

这里有两点具有普遍警示意义。随机部分只有 8 位十六进制字符——也就是 32 位空间，这算不上秘密，顶多算个减速带——而把标题放进子域名更是彻底废掉了这层保护。而“八比特熵”这个说法听起来应该很眼熟：这是今天第二起事故，在链接与陌生人之间充当唯一屏障的，仅仅是某个压根没考虑过枚举风险的人随便选定的一个字节长度。

## 十六年后，墨西哥湾深海生态仍未恢复 — 316 点

**316 点** · 184 条评论 · [e360.yale.edu](https://e360.yale.edu/digest/deepwater-horizon-deep-sea-recovery) · [HN 讨论](https://news.ycombinator.com/item?id=50168357)

一项发表在 PNAS 上的研究调查了墨西哥湾深海在“深水地平线”（Deepwater Horizon）漏油事故过去十六年后的现状——当年那场事故向海湾倾泻了超过 400 万桶原油。在 2010 年之后的最初几年里，通过声学调查以及在墨西哥湾广袤海域开展的数千次拖网采样测得，章鱼、鱿鱼、磷虾、对虾和灯笼鱼的种群数量至少下降了 60%。水深 600 英尺至 2 英里这一水层的生物群落至今未能反弹。

作者们并未直接断定漏油是唯一原因，而是称之为“最简约的解释（the most parsimonious explanation）”——当相关性压倒性成立、却又缺乏反事实对照组时，严谨的论文通常会使用这种措辞。支撑这一结论的证据包括：在鱿鱼、章鱼体内组织以及深海鱼卵中检出石油衍生化合物，这些物质会损害繁殖和发育；以及遗传多样性的下降——这一点至关重要，因为它决定了物种未来的适应上限。

最值得引用的一条评论谈到了分散剂。当年在井口注入了大约 200 万加仑分散剂，目的就是让原油下沉而非漂上海滩——结果确实如愿以偿。“眼不见为净”地过了十七年之后，同样的物质正铺在海底，成了这项研究正在测量的对象。

## LiteLLM 1.107.0 夹带凭证窃取后门 — 304 点

**304 点** · 110 条评论 · [safedep.io](https://safedep.io/litellm-pypi-compromise-credential-stealer-backdoor/) · [HN 讨论](https://news.ycombinator.com/item?id=50181114)

LiteLLM 1.107.0 是大量 AI 基础设施依赖树中的一个常见包，其全部七个 wheel 分发包中均夹带了凭证窃取程序和远程代码执行后门。恶意载荷表现为 `site-packages` 中的三个文件。其中两个会在*每次* Python 进程启动时自动加载，哪怕该进程从未导入 `litellm`。

`cook.pth` 会导入 `cook.py`，后者会搜刮 SSH 密钥、云端凭证、CI/CD 密钥、AI 工具令牌、浏览器密码以及保存在 LiteLLM 代理数据库中的各大 LLM 供应商密钥，将所有内容加密后发送至 `www.litellm[.]dev`。`sitecustomize.py` 则会启动一个守护进程，每隔一小时从某个 GitHub 文件读取服务器地址，重新运行窃取脚本，并下载执行该服务器返回的任何内容。

其中的注入机制尤其值得记住：sdist 源码包的 `pyproject.toml` 在 `[tool.maturin]` 下多出了一行 `data = "cook"`，该配置会在构建 wheel 时把 `cook/` 文件夹复制进去。sdist 本身省略了这个文件夹，因此源码里唯一可见的痕迹就只有那一行配置，而 `BerriAI/litellm` 的任何公开提交记录中也不包含它。wheel 的 `RECORD` 文件列出了这三个文件，但没人会去看 `RECORD`。1.106.2 以及 1.107.0 的两个候选发布版均未受影响，PyPI 已撤回该问题版本。

这是该软件包第二次遭遇供应链投毒，评论区对此已颇显疲态。可复用的教训并不局限于 LiteLLM：wheel 与 sdist 的内容完全可能以 diff 永远看不出来的方式产生差异；`.pth` 文件会在解释器启动时执行；当构建产物由他人的 CI 生成时，“我锁定了版本号并读过源码”根本算不上有效的安全验证。评论中有人提议对新版本实施 24 小时冷却期——部分生态已将其设为默认策略——这原本可以完全拦截此次攻击。

## DuckDB 2.0：如今它也是服务器了 — 302 点

**302 点** · 32 条评论 · [duckdb.org](https://duckdb.org/2026/10/21/announcing-duckdb-200) · [HN 讨论](https://news.ycombinator.com/item?id=50181136)

DuckDB 2.0.0 LTS（代号“Cinnamon Teal”）自 1.5 以来累计约 20,000 次提交，支持周期至少持续到 2027 年 10 月。核心新特性包括：打磨成熟的 Quack 协议、针对 Parquet 和 CSV 的异步 I/O、一等公民级别的 `VARIANT` 类型、agent 模式、触发器，以及可扩展的 SQL 解析器。

真正改变架构讨论方向的是 Quack 协议。DuckDB 从诞生第一天起就是进程内（in-process）引擎；为其加入客户端-服务器协议意味着它可以作为一个小型分析服务器运行，而不必再以库的形式嵌入每个进程。触发器和 `VARIANT` 则是另外两项贴近实际生产的特性——前者让 DuckDB 更像传统数仓，后者无需经过落列式的 ETL 步骤即可处理类 JSON 的半结构化数据。

带实际数据的一条评论最值得一读：一位用户报告称，在 EC2 上 2.0 版本可以将计算核心跑满至 128–192 个 vCPU，而 1.x 在 64 核左右就见顶了，这让他们得以将 Splink 扩展至 10 亿条记录和 100 亿次比对。其余评论者要么喜出望外，要么仍在询问能拿它来干什么，这也是 DuckDB 挥之不去的市场难题：产品极为出色，用过的人都交口称赞，但大多数团队仍然找不出引入一套新引擎的理由。

## SlopCodeBench：严格通过率仍只有 16% — 302 点

**302 点** · 119 条评论 · [github.com/humanlayer](https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/benchmarking-new-models-on-slop-code-bench.md) · [HN 讨论](https://news.ycombinator.com/item?id=50108717)

Dex Horthy 的 10 月更新用五个前沿模型跑完了完整的 SlopCodeBench 基准测试：共 36 道题目、196 个检查点，每个检查点都会新增需求，同时必须通过此前所有检查点的回归测试。这正是该基准测试的用意——衡量编程智能体能否在不破坏现有代码的前提下修改自己写过的代码，而这才是真实开发中的核心工作。

严格通过率落在 **12.2% 到 16.3%** 之间——196 个检查点中仅通过 24 到 32 个。Astra XHigh 以 32/196（16.33%）领跑，花费 $758.62；SOL Medium 拿下 30/196（15.31%），花费 $245.69；Astra Medium 取得 29/196，花费 $261.05。今年 5 月，gpt-5.5 的成绩是 14.8%。较为宽松的核心通过率指标则在 65.8–74.0% 之间。

最切合文章标题的发现是：**Opus 5.5 在 medium 推理强度下的表现反而优于 xhigh。** 在三组完整对照中，xhigh 的花费是 medium 的 2.11–4.22 倍。无论“多思考一会儿”为你换来了什么，在一个奖励不破坏既有行为的基准测试上，它换来的并不是准确率。每个为了求稳而把推理强度拉满的团队，都在花着 4 倍的价钱买一个略差一点的结果。

阅读完整报告时仍需记住常规前提：每组配置仅运行一次、由作者自行测试、没有误差棒。但其趋势与今年发布的其他所有智能体基准测试一致：模型确实更擅长写代码了，但在维护代码方面几乎没有多少长进。

## EA 正在关闭 BioWare — 288 点

**288 点** · 166 条评论 · [theverge.com](https://www.theverge.com/games/1015647/ea-is-shutting-down-bioware) · [HN 讨论](https://news.ycombinator.com/item?id=50184586)

BioWare 即将关闭，据报道将裁撤 400 个岗位，此时一款新的《质量效应》（Mass Effect）仍在开发中。《博德之门》《旧共和国武士》《无冬之夜》《质量效应》《龙腾世纪：起源》——全都出自这一家工作室，且全都诞生于当年那批创作者尚未大规模离开之前。

最好的评论提到了“忒修斯之船”的比喻：如今关停的早已不是当年做出那些游戏的工作室，而人才也并未凭空蒸发——他们正分散在开发《Exodus》的 Archetype，以及 Stoic、Beamdog 和 Yellow Brick 等工作室。排第二的评论点出了既定套路：收购一家成功的工作室，清算解散，留下 IP。第三条则提出了一个没有答案的真实疑问——沙特投资基金收购了 EA，而 BioWare 恰恰是主流游戏中最常与同性恋情支线联系在一起的工作室。这两件事之间是否存在关联从外部无从得知，但作为不可知事实加以标注，比含沙射影地暗示更为可取。

## 另一场流行病 — 283 点

**283 点** · 223 条评论 · [thebeliever.net](https://www.thebeliever.net/the-other-epidemic/) · [HN 讨论](https://news.ycombinator.com/item?id=50173891)

Brad Phillips 在《The Believer》撰文讲述了连续十九年每日服用氯硝西泮（Klonopin），以及多伦多成瘾与心理健康中心（CAMH）的一名医生要求他停药后发生的一切。医生为他制定了一个计划三周内停药的减量方案。减量才两天，他的双手便开始发麻并止不住地出汗。不到一周，他已无法运动、写作、洗澡或做饭。这篇长文调查扎实，且丝毫不想给人虚幻的安慰。

这是今天页面上质量最高的一个评论区，也是因为话题不够热门而最容易被跳过的一个。多位评论者描述苯二氮䓬类药物的戒断反应比阿片类药物戒断恶劣得多——持续更久、症状更诡异，伴有诸如人格解体和“脑电击感（brain zaps）”这类缺乏清晰临床解释的症状。有人讲述父母在服用阿普唑仑（Xanax）二十年后被突然强行断药的经历：去了五次急诊、住了三次院，熬了一整年才有所缓解。也有人给出截然相反的经历——断断续续服用溴西泮（bromazepam）二十五年，并未产生依赖——这恰恰体现了客观复杂性：个体反应差异极大，而且没人能预知你属于哪一类。

监管层面的问题将这一篇与今天页面上的其他一切联系在了一起。这类药物几十年来一直被宣传为安全无虞；真正有效的减停药指南（《阿什顿手册》Ashton Manual、莫兹利指南 Maudsley guidelines）早已存在却并非临床常规，患者最终拿到什么样的减量方案，全看他碰巧遇到了哪位医生。这是一场会闹出人命的文档与培训失灵，只因为听起来枯燥，所以迟迟得不到修复。

## 勒索软件谈判专家被疑正是幕后黑手 — 261 点

**261 点** · 135 条评论 · [krebsonsecurity.com](https://krebsonsecurity.com/2026/10/feds-suspect-ransom-negotiator-ran-shinyhunters-extortion-site/) · [HN 讨论](https://news.ycombinator.com/item?id=50173487)

Krebs 报道称，美国联邦调查人员怀疑一名勒索软件谈判专家正是 ShinyHunters 勒索团伙的运营者——受害者花钱请来和攻击者讨价还价的人，可能就是攻击者本人。据报道，荷兰警方在他同时登录多个账号时使用闪光弹将其震晕并逮捕。

报道中一个值得注意的背景是：ShinyHunters 在 9 月下旬黑进了 FBI 的招聘网站 fbijobs.gov。距离美国人事管理局（OPM）数据泄露案已经过去十一年，但同类型的暴露联邦系统依然层出不穷。

评论区里对结构性问题的观察比个案本身更有价值：谈判生意的激励结构显然并不完全与受害者利益一致，因为谈判专家拿钱的前提是达成交易，而交易价格却是由对方定的。按照评论区一位应急响应人员的说法，绝大多数谈判专家极其专业、物有所值。这或许是真的，但也恰恰是一个行业对自身最标准的辩护。无论眼前这名嫌疑人是否有罪，这种利益冲突都是结构性的。

## Qwen3-Coder 为美国用户编写的代码安全性更低 — 236 点

**236 点** · 117 条评论 · [hirundo.io](https://www.hirundo.io/blog/qwen3-coder-vulnerabilities) · [HN 讨论](https://news.ycombinator.com/item?id=50179706)

一家销售“行为反学习（behaviour unlearning）”方案的初创公司 Hirundo 发布了一份案例研究，声称当被告知是在为美国用户画像编写代码时，Qwen3-Coder 生成的代码在安全性上会出现可量化的下降，而他们的干预方案可以修复这一问题。该公司网站上后续文章的标题是《西方化 Qwen：测量并缓解中国开源权重 LLM 中的地缘政治对齐》（Westernizing Qwen: Measuring and Mitigating Geopolitical Alignment in Chinese Open-Weight LLMs），这已经把他们的产品定位说得很清楚了。

我无法核实其底层的测量数据，而且这里的样本来自一家厂商对竞争对手模型的自测基准，再配上他们自家兜售的修复方案。应将这项具体发现视为尚待核验的宣称。不过，这一*问题类别*确实存在且已有越来越多记录：模型会携带微调者的政策偏好，这些偏好不仅会体现在文本中，也会体现在代码里，而“地缘政治对齐”如今已经成为一种衍生出专门产品品类的安全属性。

令人不安的对称性在于，所谓的“修复”本质上同样是对齐。重写模型的行为先验，让它按你的意愿写代码——无论是北京、旧金山，还是夹在中间的某家初创公司来做，执行的都是同一种操作。唯一真正关键的问题在于你能否审计其结果——而对于闭源权重模型，你做不到。

## 学者应当捍卫维基百科 — 223 点

**223 点** · 137 条评论 · [blogs.lse.ac.uk](https://blogs.lse.ac.uk/impactofsocialsciences/2026/10/19/academics-have-a-duty-to-defend-open-knowledge-systems-like-wikipedia/) · [HN 讨论](https://news.ycombinator.com/item?id=50170917)

Helen Choi 在 LSE Impact 博客提出的论点是：AI 回答正在从维基百科分流读者，维基百科的编辑正是从读者中转化而来的，读者群萎缩意味着志愿者群体萎缩，进而意味着百科全书本身的萎缩。因此，从中受益的学者负有道义责任去捍卫它——包括在自己的论文中引用维基百科，而不是把引用它视为学术功底薄弱的体现。

前半段论据充分：因果链条站得住脚，阅读量下降也有据可查。但后半段却被评论区批得体无完肤，而且批评得不无道理。一位问答网站的前产品经理指出，早在 AI 出现之前，把内容消费者转化为贡献者就已经几乎不可能了，因为简单的问题早已被回答完了。资深维基百科贡献者则形容该社区对新编辑很不友好，这是一个比 AI 抢流量更古老、也更有据可查的顽疾。至于“引用维基百科”的倡议，实际上是要求学者消耗自身的学术信誉去补贴一个他们无法控制的平台。

这一论点更坦诚的版本比标题要克制得多：维基百科是最后一个大型公共知识公地，其资金与志愿者模式十分脆弱，而最容易察觉到危机的人恰恰是高频使用它的人。至于解决之道究竟是引用还是捐款，那是另一篇文章该讨论的事。

## 我的朋友 Bob Cringely — 209 点

**209 点** · 53 条评论 · [tyma.com](https://tyma.com/my-cringe-story/) · [HN 讨论](https://news.ycombinator.com/item?id=50166794)

Paul Tyma 为 Bob Cringely 撰写的悼文——后者曾著有《Accidental Empires》、主持 PBS 纪录片《Triumph of the Nerds》，并执笔 InfoWorld 专栏。开场一幕是这样的：1996 年，Tyma 还是雪城大学的一名博士生，电话响起，Cringely 开口便说：“我刚读了 7 本 Java 书，你那本是最好的。”当时市面上根本没有七本 Java 书。勉强算上第二本就已经不错了，而 Tyma 写的就是那一本。

这一幕就定下了整篇文章的基调。Cringely 非常清楚一个写出编程书的孤独研究生想听什么，并顺势用这句话把他招进了一家产品从未发布过的初创公司。此后的三十年里，Tyma 成了无数推销邮件的收件人——13 年间共收到 320 封，每一封都是密密麻麻的长篇大论，后半部分永远是为某个写在餐巾纸上的点子做出的营收预测，甚至精确到美分。

这是一位看穿了把戏却依然留下来的人写下的深情悼文，也是今天页面上文笔最好的一篇。最打动人心的那句话点出了 Cringely 真正扮演的角色：不是创业者，而是布道者。他让一代人觉得投身科技行业是一件值得追求的体面事，随后用接下来的三十年不断向他们推销各种创业点子。

## 仍在榜上的热门报道

共有 36 篇报道连续留在榜上。根据实时条目数据统计的变化情况如下：

| 报道标题 | 上期记录 | 10月21日 |
| --- | --- | --- |
| [DeepInfer](https://github.com/deepseek-ai/DeepInfer) | 1,974 (10-20) | 2,295 | +321 |
| [eMudhra intermediate CA compromise](https://emudhra.we-have-a-problem.com/) | 392 (10-20) | 1,179 | +787 |
| [Voxtral 3](https://mistral.ai/news/voxtral-3/) | 364 (10-20) | 754 | +390 |
| [WhatsApp's hidden help-page instructions](https://redact.dev/blog/whatsapp-help-pages-hidden-ai-instructions) | 702 (10-20) | 737 | +35 |
| [It's still ok to enjoy programming](https://chriskiehl.com/article/it-is-still-ok-to-enjoy-programming) | 683 (10-20) | 697 | +14 |
| [I built a drone with only one motor](https://www.youtube.com/watch?v=Ndftcft6XhU) | 654 (10-20) | 670 | +16 |
| [You could have invented transformers from memory](https://alexwang.ai/posts/associative-memory/) | 656 (10-20) | 663 | +7 |
| [Linux 7.3](https://lwn.net/Articles/1101143/) | 627 (10-20) | 631 | +4 |
| [Timestral](https://mistral.ai/news/timestral/) | 613 (10-20) | 619 | +6 |
| [Wine ported to OpenBSD](https://marc.info/?l=openbsd-ports&m=179236125692175) | 606 (10-20) | 613 | +7 |
| [Ask HN: shipping AI-written code](https://news.ycombinator.com/item?id=50151036) | 574 (10-20) | 601 | +27 |
| [Apple broke an iPad presentation feature](https://teddysvoronos.com/2026-10-19-apple-broke-an-essential-presentation-feature-of-ipad) | 383 (10-20) | 594 | +211 |
| [Starcraft: Ashfall](https://starcraft-shooter-2026.pages.dev/) | 555 (10-20) | 581 | +26 |
| [DeepSeek banned from US federal agencies](https://www.reuters.com/technology/us-banning-chinese-ai-deepseek-government-agency-it-systems-2026-10-19/) | 539 (10-20) | 577 | +38 |
| [Nordwand Mono](https://github.com/tywr/Nordwand-Mono) | 507 (10-20) | 554 | +47 |
| [MiniMax M3.1 Flash](https://www.minimax.io/blog/minimax-m31f) | 508 (10-20) | 515 | +7 |
| [OpenBSD 8.0](https://www.openbsd.org/80.html) | 449 (10-20) | 483 | +34 |
| [Facebook Pages paid links](https://mastodon.gamedev.place/@AshleyGullen/117473851565913919) | 360 (10-20) | 458 | +98 |
| [An ad-free Android TV](https://cretezy.com/2026/ad-free-android-tv) | 366 (10-20) | 428 | +62 |
| [Tsrs: TypeScript ported to Rust](https://blog.cloudflare.com/typescript-rust-port/) | 252 (10-20) | 426 | +174 |
| [MicroG](https://github.com/microg/GmsCore/wiki) | 340 (10-20) | 418 | +78 |
| [Ukraine drone evacuation](https://www.nbcnews.com/world/ukraine/ukraine-first-drone-evacuation-wounded-soldier-frontlines-hexacopter-rcna604310) | 399 (10-20) | 416 | +17 |
| [Ofcom concedes defeat in the 4chan case](https://prestonbyrne.com/2026/10/20/ofcom-concedes-defeat/) | 226 (10-20) | 415 | +189 |
| [Google Cloud's London outage](https://www.neowin.net/news/google-cloud-outage-takes-down-hsbc-revolut-bank-of-scotland-llyods-equifax-more/) | 246 (10-20) | 397 | +151 |
| [How I got over 300 Tor exit nodes removed](https://kaba.cx/posts/20261020_Tor/) | 238 (10-20) | 390 | +152 |
| [CERN and Mistral](https://home.cern/cern-and-mistral-join-forces-to-accelerate-ai-for-science/) | 354 (10-20) | 361 | +7 |
| [Publish fake stats, get cited in LLMs](https://peec.ai/blog/publish-stats-get-cited-the-tactic-that-put-my-data-all-over-the-web) | 274 (10-20) | 357 | +83 |
| [Android apps running native on macOS](https://github.com/kksimp/Mac.apk) | 340 (10-20) | 346 | +6 |
| [Alternatives to animal testing](https://spectrum.ieee.org/alternatives-to-animal-testing) | 342 (10-20) | 344 | +2 |
| [Weball: Katamari on websites](https://www.funwithcomputervision.com/weball/) | 294 (10-20) | 304 | +10 |
| [William Gibson and cyberspace](https://colo.to/cyberspace.html) | 285 (10-20) | 287 | +2 |
| [Putting Linux on an RTX Spark laptop](https://josie.lol/blog/linux-rtx-spark) | 277 (10-20) | 285 | +8 |
| [RuneScape Bench](https://www.youtube.com/watch?v=cNm4zyUtWj0) | 237 (10-20) | 247 | +10 |
| [How abliterated models get you pwned](https://projectdiscovery.io/research/how-abliterated-models-can-get-you-pwned) | 221 (10-20) | 245 | +24 |
| [France's supermarket fridges](https://ipinfo.io/blog/france-fridges-hack) | 231 (10-20) | 242 | +11 |
| [Plex cryptominer exploitation](http://www.boredhackerblog.info/2026/10/plex-vulnerabilities-being-exploited-in.html) | 213 (10-20) | 218 | +5 |

热度的变化甚至先于具体板块就说明了问题。**eMudhra 的分数翻了近四倍**（392 → 1,179），因为大家弄清了密钥到底*为何*脆弱；Voxtral 3 也翻了一倍多（364 → 754），围绕基准测试的争论持续发酵到了第二天。两篇与澳大利亚相关的报道都大幅蹿升：Ofcom 涨了 +189，Tor 出口节点的文章涨了 +152，两者讲的都是监管机构或平台方悄然输掉一场交锋的故事。

再看看那些几乎没怎么动的内容。Linux 7.3 一整天只涨了 4 点。Plex 涨了 5 点。`failfs` 和收尾完成的 `sched_ext` 本是此次内核发布中最具实质意义的特性，但页面上已经没什么人再去讨论它们了。这并非注意力缺失，而是 HN 的运转机制使然。评论区才是真正的核心产品，而一个评论区的讨论能量大约在十八小时内就会耗尽。

最值得注意的留榜报道其实并不在表格里：**DeepInfer 如今已升至全站榜首，拿下 2,295 点、880 条评论**，而就在同一周，其模型遭到美国联邦机构禁用。昨天它还排在第三。关于“运行开源权重模型不需要任何人批准”的论点在一夜之间又收获了 321 点，其评论数现已超过本月其他任何报道。

## 主线脉络

三条线索，而今天它们比平时交织得更紧。

**第一：公共基础设施由一群你从未听说过的人在维护，而且破绽已经显露无遗。** 支撑 70% 网站的 PHP 依赖着一个靠共识运作的安全团队——达不成共识，也没有资金去打破僵局，于是 2024 年发现的内存漏洞拖到 2026 年才修复。eMudhra 的 CA 私钥在长达十七个月里一直是 4 到 237 之间的整数，只因为没人检查生成脚本。LiteLLM 的 wheel 包里夹带着源码里从未出现过的文件，因为没人去比对 `RECORD`。每一起事故的根源都不是攻击者有多高明，而是防守方漏掉了一道枯燥的基础核查；而本该执行这道核查的，不过是三名志愿者和一笔资助。

**第二：AI 在把漏洞利用那一侧成本打下来的同一天，也把检测那一侧的成本打下来了，但这种不对称仍在扩大。** Wiz 用 Gemini 4 Argon 和 GPT-5.6 Sol 发现了 PHP2Shell，而据称同级别模型在漏洞泄露后数小时内就能把可用利用链做成概念验证视频。PHP Foundation 用 Claude Mythos 做扫描、用 OpenAI 的 Daybreak Red 验证报告，依然要靠人工分拣超过 100 份无效提交。如今每个人手里都有能找漏洞的模型，却并不是每个团队都有能拍板如何处置漏洞的人——这两种能力之间的落差，正是今天所有混乱的滋生地。

**第三：各种评测宣称仍在缩水，真正诚实的数字往往都不太好看。** SlopCodeBench 最高的严格通过率只有 16.3%，而花 4 倍成本开到最高推理强度的模型，得分反而不如便宜的档位。DuckDB 的 20,000 次提交货真价实，但评论区仍在问它到底该用来干什么。Qwen3-Coder 的安全研究出自一家正在售卖对应修复方案的厂商。今天页面上唯二不需要加限定前提的数字，是一份显示十六年来 60% 生物量下滑仍未逆转的 PNAS 调查，以及一组小到能写在餐巾纸上的私钥。

如果用一句话总结今天：互联网花了二十年时间，以为复杂度本身就是护城河；而就在这一周，复杂度变成了一道减速带——委员会还在讨论该往哪个方向修补时，模型早已一脚油门碾过去了。
