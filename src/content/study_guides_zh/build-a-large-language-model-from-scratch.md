---
bookId: "build-a-large-language-model-from-scratch"
title: "从零构建大语言模型 (From Scratch) — 学习指南"
description: "塞巴斯蒂安·拉施卡（Sebastian Raschka）纯 PyTorch 实战指南的结构化伴读笔记：从分词、因果注意力、预训练到分类微调、指令微调与 LoRA，完整拆解 GPT 类大语言模型的底层机制。"
updatedDate: 2027-01-01
lang: "zh"
---

## 1. 全局概览

《从零构建大语言模型》（*Build a Large Language Model (From Scratch)*，Manning Publications，2024 年出版；368 页；ISBN-13：978-1633437166）刻意剥离高层框架封装，带读者在张量层面亲手实现一个仅解码器（decoder-only）架构的大语言模型（LLM）。作者塞巴斯蒂安·拉施卡（Sebastian Raschka）的核心主张十分鲜明：仅仅调用 API 或套用 `AutoModelForCausalLM` 无法真正理解 LLM；只有用纯 PyTorch 亲自写出分词流水线、因果多头注意力（causal multi-head attention）、Transformer 块、预训练循环以及微调适配逻辑，模型的内部运作才会变得彻底透明。

**为何此刻尤为重要：** 随着前沿模型越来越隐匿于闭源 API、复杂推理循环与庞大分布式训练栈背后，许多工程师不得不排查上下文漂移、幻觉、指令遵循不佳或微调不稳定等故障，却从未真正触碰过底层机制。本书选取足够精简、可在消费级硬件或单卡 GPU 上检视与运行的 GPT-2 架构（以 1.24 亿参数为基准，加载权重时可扩展至 355M、774M 与 1,558M）作为"透明玻璃箱"，恰到好处地补上了这一认知断层。

**最适合的读者：** 已掌握 Python 与基础神经网络概念的软件工程师、机器学习从业者和研究生（即使对 PyTorch 不熟，也可先用附录 A 快速补齐）。如果你主要想找提示词技巧、RAG 生产部署手册或多机多卡分布式训练配方，本书并非最佳选择。

**在领域阅读谱系中的位置：** 它精准连接了奠基性论文（Vaswani 等人的《Attention Is All You Need》、Radford 等人的 GPT-2 论文）与生产级系统工程。在教学气质上，它与 Andrej Karpathy 的 *Neural Networks: Zero to Hero* 视频系列最为接近，但本书以更线性的纸质阅读节奏、清晰的张量示意和完整代码路径，一气呵成地覆盖了分类微调、指令微调、自动评测与 LoRA。

## 2. 章节与结构地图

下表严格对应 2024 年 Manning 英文版（及官方配套仓库 `rasbt/LLMs-from-scratch`）的真实章节与附录结构。

| 章节 / 附录 | 核心内容 | 核心收获 |
| :--- | :--- | :--- |
| Ch 1: Understanding large language models | LLM 概念全景、仅解码器 Transformer 结构与两阶段训练管线（预训练与微调） | 预训练通过"预测下一个词元（token）"赋予模型通用语言能力，后续微调则将这种能力引导至特定任务。 |
| Ch 2: Working with text data | 分词、词表映射、特殊上下文词元、字节对编码（BPE）、滑动窗口采样与位置嵌入 | 原始文本在错位输入-目标对上叠加词元嵌入与位置嵌入，转化为 `(batch, seq_len, emb_dim)` 三维张量。 |
| Ch 3: Coding attention mechanisms | 从简化自注意力递进至可训练缩放点积注意力、因果掩码、Dropout 与多头注意力 | 注意力通过并行投影头让每个词元在不偷看未来的前提下，动态聚合前置词元的信息。 |
| Ch 4: Implementing a GPT model from scratch to generate text | 层归一化（LayerNorm）、GELU 激活、前馈网络、残差直连、完整 GPT-2 骨架与贪心解码 | 堆叠 Pre-Norm Transformer 块后，即便权重仍是随机的，也能跑通端到端的文本生成流程。 |
| Ch 5: Pretraining on unlabeled data | 交叉熵损失、困惑度直觉、短篇小说 *The Verdict* 训练循环、温度/top-k 采样、权重存取与加载 OpenAI GPT-2 官方权重 | 同一套 PyTorch 循环能将乱码训练成连贯句子；加载官方 GPT-2 权重则验证了架构等价性，并省去高昂算力成本。 |
| Ch 6: Fine-tuning for classification | SMS 垃圾短信数据集处理、将语言建模头替换为二分类线性头、选择性解冻层 | 由于因果掩码迫使最后一个词元的隐藏状态汇总整段输入，生成式解码器可轻松改造为高精度分类器。 |
| Ch 7: Fine-tuning to follow instructions | Alpaca 风格提示词排版、带填充与忽略掩码的自定义 collate 函数、指令微调及 Ollama/Llama 3 自动评测 | 在格式化提示-回复对上屏蔽填充词元损失并继续做下一个词元预测，即可涌现出指令遵循与对话能力。 |
| Appendix A: Introduction to PyTorch | 张量、`autograd`、`nn.Module`、`Dataset`/`DataLoader`、训练循环与 CPU/GPU 设备管理 | 为没有框架经验的读者提供运行第 2 至第 7 章代码所需的最小 PyTorch 能力集。 |
| Appendix B: References and further reading | 精选学术论文、Transformer 与 GPT 原始文献及扩展阅读清单 | 将书中的每一个工程简化都溯源回对应的原始研究。 |
| Appendix C: Exercise solutions | 各章课后编程与概念练习题的完整解答 | 巩固张量形状变换、掩码位置与超参数选择等易错细节。 |
| Appendix D: Adding bells and whistles to the training loop | 学习率预热（warmup）、余弦衰减（cosine decay）与梯度裁剪 | 稳定训练初期的优化动态，并防止深层或高噪声预训练中的梯度爆炸。 |
| Appendix E: Parameter-efficient fine-tuning with LoRA | 低秩自适应（LoRA）原理与自定义 `LinearWithLoRA` 模块替换 | 冻结庞大的基础权重，仅训练极小的低秩分解矩阵，大幅降低显存与计算开销却能逼近全量微调效果。 |

## 3. 核心概念与思维模型

1. **自回归错位带来的"免费监督"（Ch 2 & Ch 5）：** 预训练不需要人工标注。只需将滑动窗口向右错开一个词元，长度为 `T` 的序列中的每一个位置都会同步成为"用 `1..t` 预测 `t + 1`"的训练样本。

2. **词元 + 位置 = 上下文语义（Ch 2）：** BPE 分词（借助 `tiktoken`）将生僻词拆解为可复用的子词片段，彻底避免未登录词（OOV）失效。由于自注意力本身对顺序不敏感，必须加上可学习的绝对位置嵌入，模型才能区分"狗咬人"与"人咬狗"。

3. **缩放点积因果注意力（Ch 3）：** 每个词元被投影为查询（`Q`）、键（`K`）与值（`V`）向量。点积除以 `√d_k` 可防止维度过大把 softmax 推入平坦的梯度消失区；在 softmax **之前**叠加右上三角 `-∞` 掩码，才能保证未来词元的权重严格为零：

$$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^{\top}}{\sqrt{d_k}} + M_{\text{causal}}\right) V$$

4. **无需 Python 循环的多头并行（Ch 3）：** 工程上并不会创建 `h` 个独立注意力模块并逐个循环，而是将一次大矩阵投影重塑并转置为 `(batch, num_heads, seq_len, head_dim)`，借助批量矩阵乘法让所有头同时关注不同的语言子空间。

5. **Pre-Norm 残差高速路（Ch 4）：** 本书实现的是 GPT-2 的前置层归一化结构：先归一化，再进入注意力或前馈子层，最后加回未经归一化的残差直连（`x + Sublayer(LN(x))`）。直连通道确保梯度能顺利穿透 12 到 48 层堆叠块，而 GELU 与 4 倍隐藏维度扩展的前馈网络提供非线性拟合容量。

6. **词表分布上的交叉熵损失（Ch 5）：** 训练目标是最小化正确下一词元所获负对数概率在批次与序列上的均值。将输出 logits 从 `(B, T, V)` 展平为 `(B×T, V)` 后，恰好与 PyTorch 的 `cross_entropy` 无缝衔接：

$$\mathcal{L} = -\frac{1}{N} \sum_{i=1}^{N} \log \frac{\exp(z_{i, y_i})}{\sum_{v=1}^{V} \exp(z_{i, v})}$$

7. **温度与 Top-k 解码采样（Ch 5）：** 贪心取最大值（argmax）往往产生重复且枯燥的文本。用温度 `T` 缩放 logits 可以让分布更尖锐（`T < 1`）或更平滑（`T > 1`），再用 top-k 截断长尾低概率词元后进行多项采样，即可在连贯性与多样性间取得平衡。

8. **换头、屏蔽式指令微调与 LoRA（Ch 6、Ch 7、Appendix E）：** 分类任务丢弃 50,257 维词表输出头，仅读取末位词元向量；指令微调保留语言建模头，并通过 `ignore_index=-100` 忽略填充词元损失；LoRA 冻结原始权重 `W`，仅注入低秩增量 `BA`（满足 `r ≪ d`），将昂贵的全量微调转化为轻量可插拔的适配器。

```mermaid
flowchart LR
    subgraph SG1["数据与架构 (Ch 2-4)"]
        A["原始文本语料"] --> B["BPE 分词器与<br/>滑动窗口"]
        B --> C["词元 + 位置<br/>嵌入向量"]
        C --> D["堆叠 GPT 块<br/>(因果 MHA + FFN)"]
    end

    subgraph SG2["预训练 (Ch 5 与 App D)"]
        D --> E["预训练循环<br/>(交叉熵损失)"]
        E --> F["基座语言模型<br/>(或加载 GPT-2 权重)"]
    end

    subgraph SG3["后训练适配 (Ch 6-7 与 App E)"]
        F --> G["替换分类头<br/>(SMS 垃圾短信)"]
        F --> H["指令微调<br/>(提示-回复数据对)"]
        F --> I["LoRA 适配器<br/>(冻结基座 + B*A)"]
    end

    H --> J["采样与评测<br/>(Temp/Top-k + Ollama 裁判)"]
```

## 4. 批判性思考与自测问题

1. **因果掩码的先后顺序（主动回忆）：** 为什么必须在 softmax **之前**用 `-∞` 遮蔽未来位置分数，而不能在 softmax **之后**再把未来权重乘以 `0`？若在之后置零，概率归一化和反向传播梯度分别会出现什么问题？
2. **末位词元分类的瓶颈：** 第 6 章只抽取最后一个词元的输出向量做分类。这在因果解码器里为何成立？相比 BERT 等双向编码器，为什么若改取**第一个**词元就会彻底失效？
3. **BPE 分词的盲区：** 子词 BPE 在哪些任务上明显吃亏？试结合字符级算术、拼写检查、中文等单位信息所需词元数更高的语言，以及 GPT-2 固定 `1,024` 词元上下文窗口加以分析。
4. **微型语料过拟合的错觉：** 第 5 章用伊迪丝·沃顿的短篇小说 *The Verdict*（约 2 万字符）训练时，训练损失骤降而验证损失攀升。这揭示了数据规模与 1.24 亿参数量之间的什么矛盾？有哪些正则化手段即便加上也无法挽救过小的语料？
5. **从 GPT-2 到现代前沿架构的演进：** 拉施卡出于教学清晰度选择了 2019 年的 GPT-2。如果今天你要从头搭建 Llama 3 级模型，会把哪些默认组件替换掉？（例如 LayerNorm → RMSNorm、绝对位置嵌入 → RoPE、GELU FFN → SwiGLU、标准 MHA → Grouped-Query Attention）
6. **LLM 当裁判（LLM-as-a-Judge）的偏差：** 第 7 章调用 Ollama 运行 Llama 3 为指令微调结果打分。这种评测方式容易引入哪些偏差（偏爱啰嗦回答、自我偏好、对候选顺序敏感、难以核查事实真伪）？你会补充哪些确定性评测指标？
7. **未明说的假设——缺失对齐阶段：** 本书止步于监督微调（SFT），没有涵盖偏好优化（RLHF、DPO、GRPO）。在拒答边界校准、减少幻觉以及多步推理这几类能力中，哪些在仅做 SFT 后依然脆弱？

## 5. 实践启发与阅读策略

**高效阅读路径：**
- **逐行精读（切勿略读）：** 第 2、3、4 章。在纸上或终端里手动追踪每一次 `view`、`transpose` 与 `matmul` 之后的张量形状。只要形状变换彻底打通，以后读任何现代 Transformer 论文都会顺畅得多。
- **边跑边改、刻意制造故障：** 第 5、6、7 章。第 5 章务必加载 OpenAI 官方 `124M` GPT-2 权重并核对生成结果——当你的自写代码与官方输出完全一致时，会获得极强的掌控感。
- **按需查阅：** 若熟悉 PyTorch 可快速跳过附录 A；在第 5 章需要更平稳的学习率策略时顺手结合附录 D；在显存有限的设备上动手做任何真实微调前，建议必读附录 E（LoRA）。

**高回报动手练习：**
1. **架构升级挑战：** 读完第 4 章后复制一份 `gpt.py`，尝试将 LayerNorm 替换为 RMSNorm、绝对位置嵌入替换为 RoPE、GELU 替换为 SwiGLU，观察参数量与损失曲线的变化。
2. **LoRA 秩扫描实验：** 将第 6 或第 7 章与附录 E 结合，对 `r ∈ {2, 4, 8, 16}` 做对比实验，记录可训练参数占比、峰值显存占用与验证集损失。
3. **错例诊断日志：** 人工抽查第 6 章的 15 条误判短信和第 7 章的 15 条劣质回复，将其归类为分词瑕疵、长度截断、标注噪声还是模型真正的推理缺陷。

**延伸互补资源：**
- **官方配套仓库（`rasbt/LLMs-from-scratch`）：** 除正文代码外，其 bonus 目录持续补充了 Llama 3、混合专家（MoE）、多头潜在注意力（MLA）与偏好优化（DPO）等进阶实现。
- **《Attention Is All You Need》（Vaswani 等，2017）与《Language Models are Unsupervised Multitask Learners》（Radford 等，2019）：** 读完第 5 章后立刻对照这两篇原文，书里的 PyTorch 代码会把论文里抽象的公式一一具象化。
- **《AI Engineering》（Chip Huyen 著）：** 吃透模型底层后，如果想向上拓展至 RAG、评测管线、延迟/成本权衡与生产系统设计，这是最自然的下一本书。
