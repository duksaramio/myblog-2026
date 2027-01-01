---
bookId: "build-a-large-language-model-from-scratch"
title: "Build a Large Language Model (From Scratch) — Study Guide"
description: "A structured reading companion to Sebastian Raschka's hands-on PyTorch guide to designing, pretraining, and fine-tuning a GPT-style decoder-only large language model from raw text to instruction-following assistant."
updatedDate: 2027-01-01
lang: "en"
---

## 1. The Big Picture

*Build a Large Language Model (From Scratch)* (Manning Publications, 2024; 368 pages; ISBN-13: 978-1633437166) strips away high-level framework abstractions to teach how modern decoder-only large language models (LLMs) actually work at the tensor level. Sebastian Raschka's central thesis is straightforward: you do not truly understand an LLM by calling an API or wrapping `AutoModelForCausalLM`—you understand it by writing the tokenizer pipeline, causal multi-head attention, transformer block, pretraining loop, and fine-tuning adaptations yourself in pure PyTorch.

**Why it matters now:** As frontier models shift toward closed APIs, reasoning loops, and sprawling distributed training stacks, practitioners increasingly debug failures (context drift, hallucination, poor instruction following, unstable fine-tuning) without having ever touched the underlying mechanics. Raschka bridges that gap using the GPT-2 architecture (specifically the 124M-parameter baseline, scaling up to 355M, 774M, and 1,558M variants for weight loading) as a transparent glass box small enough to inspect and run on consumer hardware or a single GPU.

**Who gets the most out of it:** Software engineers, ML practitioners, and graduate students who already know Python and basic neural networks (or are willing to spend an evening with Appendix A's PyTorch primer). It is less suited for readers seeking prompt-engineering tips, RAG deployment playbooks, or distributed multi-node infrastructure recipes.

**Place in the canon:** It sits squarely between theoretical transformer papers (Vaswani et al.'s *"Attention Is All You Need"*, Radford et al.'s GPT-2 paper) and production systems engineering. Its closest pedagogical peer is Andrej Karpathy's *"Neural Networks: Zero to Hero"* video series, with Raschka offering a more linear, thoroughly diagrammed, print-first progression that carries you all the way through classification fine-tuning, instruction tuning, evaluation, and LoRA.

## 2. Chapter & Part Map

The table below reflects the exact chapter and appendix structure of the 2024 Manning edition (also mirrored in the companion repository `rasbt/LLMs-from-scratch`).

| Section / Chapters | Core Focus | Key Takeaway |
| :--- | :--- | :--- |
| Ch 1: Understanding large language models | Conceptual map of LLMs, decoder-only transformers, and the two-stage training pipeline (pretraining vs. fine-tuning) | LLMs solve next-token prediction during pretraining, which unlocks general language capabilities that specialized fine-tuning later steers. |
| Ch 2: Working with text data | Tokenization, vocabulary mapping, special context tokens, Byte Pair Encoding (BPE), sliding-window sampling, and positional embeddings | Raw text becomes 3D input tensors `(batch, seq_len, emb_dim)` by summing token embeddings with position embeddings over shifted input-target pairs. |
| Ch 3: Coding attention mechanisms | Progression from simplified self-attention to trainable scaled dot-product attention, causal masking, dropout, and multi-head attention | Attention lets every token dynamically mix information from preceding tokens only, using parallel projection heads that capture distinct relationships. |
| Ch 4: Implementing a GPT model from scratch to generate text | Layer normalization, GELU activation, feed-forward blocks, residual shortcut connections, full GPT-2 skeleton, and greedy decoding | Assembling stacked pre-norm transformer blocks yields an end-to-end text generator, even before training changes its random weights. |
| Ch 5: Pretraining on unlabeled data | Cross-entropy loss, perplexity intuition, training loops on *The Verdict*, temperature/top-k decoding, checkpointing, and loading OpenAI GPT-2 weights | The exact same PyTorch loop turns gibberish into fluent text; loading official GPT-2 weights proves architectural equivalence and skips million-dollar compute. |
| Ch 6: Fine-tuning for classification | Preparing the SMS Spam Collection dataset, replacing the language-modeling head with a binary linear head, and selective layer unfreezing | A generative decoder becomes a strong classifier by reading the final token's hidden state, because causal masking forces it to summarize the whole prompt. |
| Ch 7: Fine-tuning to follow instructions | Alpaca-style prompt formatting, custom collate functions with padding/ignore masks, instruction tuning, and automated evaluation via Ollama/Llama 3 | Instruction following emerges from supervised next-token prediction on formatted prompt-response pairs, where loss is masked on padding tokens. |
| Appendix A: Introduction to PyTorch | Tensors, `autograd`, `nn.Module`, `Dataset`/`DataLoader`, training loops, and CPU/GPU device placement | Provides the minimum PyTorch fluency required to execute Chapters 2–7 without prior deep-learning framework experience. |
| Appendix B: References and further reading | Curated academic papers, original transformer and GPT literature, and background resources | Maps every implementation shortcut in the book back to its canonical research origin. |
| Appendix C: Exercise solutions | Worked solutions to chapter-end coding and conceptual exercises | Reinforces subtle tensor-shape, masking, and hyperparameter choices introduced in each chapter. |
| Appendix D: Adding bells and whistles to the training loop | Learning-rate warmup, cosine decay, and gradient clipping | Stabilizes optimization during early steps and prevents exploding gradients in deeper or noisier pretraining runs. |
| Appendix E: Parameter-efficient fine-tuning with LoRA | Low-Rank Adaptation (`LoRA`) theory and custom PyTorch `LinearWithLoRA` layer replacement | Freezes massive base weights and trains tiny rank-decomposed adapter matrices, cutting memory and compute while matching full fine-tuning on many tasks. |

## 3. Key Concepts & Mental Models

1. **Autoregressive Shift as Free Supervision (Ch 2 & Ch 5):** Rather than requiring human labels, pretraining turns any raw text into a massive supervised dataset by shifting a sliding window forward by one token. Every position in a sequence of length `T` simultaneously becomes a training example predicting token `t + 1` from tokens `1..t`.

2. **Tokens + Positions = Meaning in Context (Ch 2):** BPE (via `tiktoken`) avoids out-of-vocabulary failures by breaking rare words into reusable subword pieces. Because self-attention is inherently permutation-invariant, adding learned absolute positional embeddings is what lets the model distinguish *"dog bites man"* from *"man bites dog."*

3. **Scaled Dot-Product Causal Attention (Ch 3):** Each token projects into Query (`Q`), Key (`K`), and Value (`V`) vectors. Dividing dot products by `√d_k` prevents large embedding dimensions from pushing softmax into flat, vanishing-gradient regions. Applying an upper-triangular `-∞` mask before softmax enforces causality so future tokens contribute exactly zero weight:

$$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^{\top}}{\sqrt{d_k}} + M_{\text{causal}}\right) V$$

4. **Multi-Head Parallelism Without Extra Loop Cost (Ch 3):** Rather than running `h` separate attention modules in Python, a single large projection matrix is reshaped and transposed into `(batch, num_heads, seq_len, head_dim)`. Batched matrix multiplication lets all heads attend to different linguistic subspaces in parallel.

5. **Pre-Norm Residual Highways (Ch 4):** Raschka implements GPT-2's pre-LayerNorm layout: normalize *before* attention and feed-forward sublayers, then add the unnormalized residual shortcut back (`x + Sublayer(LN(x))`). Shortcut connections keep gradients flowing across 12 to 48 stacked blocks, while GELU and a `4×` hidden-dimension expansion in the feed-forward network provide non-linear capacity.

6. **Cross-Entropy Loss Over Next-Token Distributions (Ch 5):** Training minimizes the negative log-probability assigned to the true next token across the vocabulary, averaged across batch and sequence positions. Flattening logits from `(B, T, V)` to `(B×T, V)` aligns naturally with PyTorch's `cross_entropy`:

$$\mathcal{L} = -\frac{1}{N} \sum_{i=1}^{N} \log \frac{\exp(z_{i, y_i})}{\sum_{v=1}^{V} \exp(z_{i, v})}$$

7. **Temperature and Top-k Decoding (Ch 5):** Greedy argmax decoding produces repetitive, sterile prose. Dividing logits by temperature `T` sharpens (`T < 1`) or flattens (`T > 1`) the sampling distribution, while top-k filtering truncates the long tail of implausible vocabulary tokens before multinomial sampling.

8. **Task Adaptation via Head Swap vs. Masked Prompt Tuning vs. LoRA (Ch 6, Ch 7, Appendix E):** Classification discards the 50,257-token vocabulary head and inspects only the final token's embedding. Instruction tuning keeps the language-modeling head and trains on formatted responses while ignoring padding tokens (`ignore_index=-100`). LoRA leaves original weights `W` frozen and injects a low-rank update `BA` (where `r ≪ d`), turning full fine-tuning into lightweight modular adapters.

```mermaid
flowchart LR
    subgraph SG1["Data & Architecture (Ch 2-4)"]
        A["Raw Text Corpus"] --> B["BPE Tokenizer &<br/>Sliding Window"]
        B --> C["Token + Position<br/>Embeddings"]
        C --> D["Stacked GPT Blocks<br/>(Causal MHA + FFN)"]
    end

    subgraph SG2["Pretraining (Ch 5 & App D)"]
        D --> E["Pretraining Loop<br/>(Cross-Entropy Loss)"]
        E --> F["Base Foundation Model<br/>(or Loaded GPT-2 Weights)"]
    end

    subgraph SG3["Post-Training Adaptation (Ch 6-7 & App E)"]
        F --> G["Classification Head<br/>(SMS Spam)"]
        F --> H["Instruction Fine-Tuning<br/>(Prompt-Response Pairs)"]
        F --> I["LoRA Adapters<br/>(Frozen Base + B*A)"]
    end

    H --> J["Sampling & Eval<br/>(Temp/Top-k + Ollama Judge)"]
```

## 4. Critical Questions & Self-Test Prompts

1. **Causal Mask Ordering (Active Recall):** Why must the upper-triangular causal mask replace future scores with `-∞` *before* calling softmax, rather than multiplying future attention weights by `0` *after* softmax? What happens to normalization and gradient flow if you mask after softmax?
2. **Last-Token Classification Bottleneck:** In Chapter 6, classification reads only the final token's output vector. Why does this work in a causal decoder model, and why would reading the *first* token fail badly compared to an encoder model like BERT?
3. **Byte Pair Encoding Blind Spots:** Where does subword BPE tokenization degrade performance? Think about character-level arithmetic, spelling tasks, non-English scripts with higher token-per-word ratios, and fixed context windows (`1,024` tokens in GPT-2).
4. **The Overfitting Toy Corpus Illusion:** In Chapter 5, training on Edith Wharton's short story *The Verdict* (~20,000 characters) drops training loss sharply while validation loss climbs. What does that teach about data scale versus parameter count (124M parameters), and which regularizers fail to rescue a tiny corpus?
5. **What Modern Frontier Models Changed Since GPT-2:** Raschka deliberately teaches GPT-2 (2019) for pedagogical clarity. Which architectural defaults would you swap to build a Llama-3-class model today (e.g., RMSNorm instead of LayerNorm, RoPE instead of learned absolute positional embeddings, SwiGLU instead of GELU FFN, Grouped-Query Attention instead of standard MHA)?
6. **Evaluation Rigor & LLM-as-a-Judge Bias:** Chapter 7 scores instruction-tuned outputs using Llama 3 via Ollama. What failure modes does LLM-as-a-judge introduce (verbosity bias, self-preference, sensitivity to prompt ordering, inability to verify factual accuracy), and how would you complement it with deterministic checks?
7. **Unstated Assumption — Missing Alignment Stage:** The book stops at supervised fine-tuning (SFT) and omits preference optimization (RLHF, DPO, GRPO). Which behaviors—refusal calibration, hallucination reduction, multi-step reasoning—remain fragile after SFT alone?

## 5. Practical Takeaways & Reading Strategy

**How to read it efficiently:**
- **Read line by line (do not skim):** Chapters 2, 3, and 4. Hand-trace tensor shapes on paper or print them in Python after every `view`, `transpose`, and `matmul`. Once the shape choreography clicks, modern transformer papers become dramatically easier to read.
- **Run interactively and break things deliberately:** Chapters 5, 6, and 7. Load the official `124M` GPT-2 weights in Chapter 5 to verify your scratch code matches OpenAI's outputs—that moment of exact parity is the single best confidence builder in the book.
- **Reference on demand:** Skim Appendix A if you already know PyTorch, read Appendix D right alongside Chapter 5 when you want clean learning-rate scheduling, and treat Appendix E (LoRA) as mandatory reading before attempting any real fine-tuning job on limited VRAM.

**High-leverage hands-on exercises:**
1. **Architecture upgrade challenge:** After finishing Chapter 4, fork your `gpt.py` and replace LayerNorm with RMSNorm, learned positional embeddings with RoPE, and GELU with SwiGLU. Confirm the parameter count and loss behavior shift as expected.
2. **LoRA rank sweep:** Combine Chapter 6 or 7 with Appendix E by sweeping rank `r ∈ {2, 4, 8, 16}` and logging trainable parameter percentage, peak GPU memory, and validation loss.
3. **Diagnostic error log:** Inspect 15 misclassified SMS messages in Chapter 6 and 15 weak responses in Chapter 7. Separate tokenization artifacts, truncation issues, label noise, and genuine reasoning errors.

**Complementary resources:**
- **Official Companion Repository (`rasbt/LLMs-from-scratch`):** Beyond the core chapters, its bonus directories walk through modern extensions including Llama 3, Mixture-of-Experts (MoE), Multi-Head Latent Attention (MLA), and preference optimization (DPO).
- ***"Attention Is All You Need"* (Vaswani et al., 2017) & *"Language Models are Unsupervised Multitask Learners"* (Radford et al., 2019):** Read both immediately after Chapter 5; Raschka's code turns every dense equation in those papers into readable PyTorch.
- ***"AI Engineering"* by Chip Huyen:** The natural next book once you understand model internals and want to move up the stack to RAG, evaluation pipelines, latency/cost trade-offs, and production system design.
