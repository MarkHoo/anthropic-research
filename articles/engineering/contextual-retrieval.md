---
title: "推出上下文检索"
lang: zh
source: "https://www.anthropic.com/research/contextual-retrieval"
published: 2024-09-19
updated: 2026-10-18T21:28:11Z
categories: ["engineering"]
tags: ["Context engineering", "Claude Developer Platform", "Benchmarks"]
---

# 推出上下文检索

> 发布时间：2024-09-19 ｜ 分类：工程

> 原文：[https://www.anthropic.com/research/contextual-retrieval](https://www.anthropic.com/research/contextual-retrieval)

要让 AI 模型在具体情境中有用，它往往需要访问背景知识。例如客服聊天机器人需要了解所服务的具体业务，法律分析机器人需要知道大量过往判例。

开发者通常用检索增强生成（RAG）来扩充 AI 模型的知识。RAG 是一种从知识库检索相关信息、追加到用户提示词的方法，能显著提升模型回应质量。问题在于，传统 RAG 方案在编码信息时会剥掉上下文，常导致系统无法从知识库检索到相关信息。

本文概述一种大幅改进 RAG 中检索步骤的方法。它叫「上下文检索」，用两项子技术：上下文嵌入与上下文 BM25。该方法可把检索失败数减少 49%，与重排结合时减少 67%。这代表检索精度的显著提升，直接转化为下游任务中更好的表现。

你可以借助[我们的手册](https://platform.claude.com/cookbook/capabilities-contextual-embeddings-guide)，用 Claude 轻松部署自己的上下文检索方案。

### 关于干脆用更长提示词的说明

有时最简单的方案就是最好的。若你的知识库小于 20 万令牌（约 500 页材料），直接把整个知识库放进给模型的提示词即可，无需 RAG 或类似方法。

几周前，我们为 Claude 发布了[提示词缓存](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)，让这一做法明显更快、更划算。开发者如今可在多次 API 调用间缓存常用提示词，把延迟降低 > 2 倍、成本最多降低 90%（读我们的[提示词缓存手册](https://platform.claude.com/cookbook/misc-prompt-caching)可见其原理）。

不过，随着知识库增长，你会需要更可扩展的方案。上下文检索正是为此而来。

## RAG 入门：扩展到更大的知识库

对放不进上下文窗口的较大知识库，RAG 是典型方案。RAG 通过以下步骤预处理知识库：

1. 把知识库（文档的「语料」）拆成较小的文本块，通常不超过几百个令牌；
1. 用嵌入模型把这些块转成编码语义的向量嵌入；
1. 把这些嵌入存入可按语义相似度检索的向量数据库。

运行时，用户向模型输入查询，向量数据库据与查询的语义相似度找出最相关的块，再把最相关的块加进送生成模型的提示词。

嵌入模型擅长捕捉语义关系，却可能漏掉关键的精确匹配。所幸有一项更老的技术能在这种情形下帮忙。BM25（Best Matching 25）是一种排序函数，用词汇匹配找出精确的词或短语匹配。它对含唯一标识符或技术术语的查询尤其有效。

BM25 建立在 TF-IDF（词频—逆文档频率）概念之上。TF-IDF 衡量一个词对集合中某篇文档有多重要。BM25 通过考虑文档长度、并对词频施加饱和函数来改进它，有助于防止常见词主导结果。

下面是 BM25 能在语义嵌入失灵处奏效的例子：假设用户在技术支持数据库中查询「错误代码 TS-999」。嵌入模型可能找到泛泛谈错误代码的内容，却漏掉精确的「TS-999」匹配。BM25 则寻找这一特定文本串，以定位相关文档。

RAG 方案可把嵌入与 BM25 两项技术按以下步骤结合，更准确地检索出最适用的块：

1. 把知识库（文档的「语料」）拆成较小的文本块，通常不超过几百个令牌；
1. 为这些块创建 TF-IDF 编码与语义嵌入；
1. 用 BM25 依精确匹配找出靠前的块；
1. 用嵌入依语义相似度找出靠前的块；
1. 用排序融合技术合并 (3) 与 (4) 的结果并去重；
1. 把前 K 个块加进提示词以生成回应。

通过同时利用 BM25 与嵌入模型，传统 RAG 系统能给出更全面、更准确的结果，在精确的术语匹配与更宽广的语义理解之间取得平衡。

![一个标准检索增强生成（RAG）系统，同时用嵌入与 Best Match 25（BM25）检索信息。TF-IDF（词频—逆文档频率）衡量词的重要性，并构成 BM25 的基础。](../../media/0467896b2f07.webp)

<em>一个标准检索增强生成（RAG）系统，同时用嵌入与 Best Match 25（BM25）检索信息。TF-IDF（词频—逆文档频率）衡量词的重要性，并构成 BM25 的基础。</em>

这一取径让你以划算的方式扩展到远超单条提示词容量的庞大知识库。但传统 RAG 系统有一处重大局限：它们常摧毁上下文。

### 传统 RAG 中的上下文难题

在传统 RAG 中，文档通常被拆成较小块以便高效检索。这一做法对许多应用有效，但当单个块缺少足够上下文时便会出问题。

例如，设想你的知识库里嵌入了一批财务信息（比如美国 SEC 备案文件），你收到这样一个问题：<i>「ACME 公司 2023 年第二季度的营收增长是多少？」</i>

一个相关块可能含这样的文本：<i>「公司营收较上一季度增长 3%。」</i>然而这个块本身并不指明说的是哪家公司、或相关时间段，使得检索到正确信息、或有效使用该信息都很困难。

## 推出上下文检索

上下文检索通过在嵌入前（「上下文嵌入」）与创建 BM25 索引前（「上下文 BM25」），给每个块前置一份针对该块、解释性的上下文来解决这一问题。

回到 SEC 备案文件集的例子。下面是一个块可能被如何改写的示例：

```plaintext
original_chunk = "The company's revenue grew by 3% over the previous quarter."

contextualized_chunk = "This chunk is from an SEC filing on ACME corp's performance in Q2 2023; the previous quarter's revenue was $314 million. The company's revenue grew by 3% over the previous quarter."
```

值得指出的是，过去也有人提出过用上下文改进检索的其他取径。其他提案包括：[给块加通用文档摘要](https://aclanthology.org/W02-0405.pdf)（我们试过，收益极有限）、[假设性文档嵌入](https://arxiv.org/abs/2212.10496)，以及[基于摘要的索引](https://www.llamaindex.ai/blog/a-new-document-summary-index-for-llm-powered-qa-systems-9a32ece2f9ec)（我们评估后发现表现不佳）。这些方法都不同于本文所提出的。

### 实现上下文检索

当然，手工标注知识库中成千上万乃至数百万个块，工作量大得离谱。为实现上下文检索，我们求助于 Claude。我们写了一条提示词，指示模型用整篇文档的语境，给出简洁、针对该块、解释该块的上下文。我们用下面这条 Claude 3 Haiku 提示词为每个块生成上下文：

```plaintext
<document> 
{{WHOLE_DOCUMENT}} 
</document> 
Here is the chunk we want to situate within the whole document 
<chunk> 
{{CHUNK_CONTENT}} 
</chunk> 
Please give a short succinct context to situate this chunk within the overall document for the purposes of improving search retrieval of the chunk. Answer only with the succinct context and nothing else. 
```

所得上下文化文本通常 50-100 个令牌，在嵌入该块之前、以及创建 BM25 索引之前，前置到该块上。

实际中的预处理流程长这样：

![上下文检索是一项提升检索精度的预处理技术。](../../media/f4a862e23c05.webp)

<em><i>上下文检索是一项提升检索精度的预处理技术。</i></em>

若你有兴趣使用上下文检索，可从[我们的手册](https://platform.claude.com/cookbook/capabilities-contextual-embeddings-guide)入手。

### 用提示词缓存降低上下文检索的成本

得益于上文提到的特殊提示词缓存功能，上下文检索唯有在 Claude 上才能低成本实现。有了提示词缓存，你无需为每个块都把参考文档传进去。你只需把文档装进缓存一次，随后引用此前缓存的内容。按 800 令牌的块、8k 令牌的文档、50 令牌的上下文指令、每块 100 令牌上下文估算，<b>生成上下文化块的一次性成本为每百万文档令牌 $1.02</b>。

#### 方法

我们在多种知识领域（代码库、小说、ArXiv 论文、科学论文）、嵌入模型、检索策略与评测指标上做了实验。[附录 II](https://assets.anthropic.com/m/1632cded0a125333/original/Contextual-Retrieval-Appendix-2.pdf) 中给出了各领域所用问答的若干示例。

下图展示表现最佳的嵌入配置（Gemini Text 004）与检索前 20 块时，所有知识领域的平均表现。我们用 1 减去 recall@20 作为评测指标，它衡量未能在前 20 块内被检索到的相关文档百分比。完整结果见附录——在我们评估的每一种「嵌入—来源」组合中，上下文化都提升了表现。

#### 性能提升

我们的实验表明：

- <b>上下文嵌入把前 20 块检索失败率降低了 35%</b>（5.7% → 3.7%）。
- <b>把上下文嵌入与上下文 BM25 结合，把前 20 块检索失败率降低了 49%</b>（5.7% → 2.9%）。

![把上下文嵌入与上下文 BM25 结合，使前 20 块检索失败率降低 49%。](../../media/f52f08a29cf5.webp)

<em><i>把上下文嵌入与上下文 BM25 结合，使前 20 块检索失败率降低 49%。</i></em>

#### 实现考量

实现上下文检索时，有几点需要记住：

1. <b>块边界：</b>考虑你如何把文档切成块。块大小、块边界与块重叠的选择都可能影响检索表现<sup>1</sup>。
1. <b>嵌入模型：</b>尽管上下文检索在我们测试的所有嵌入模型上都提升了表现，有些模型获益可能更多。我们发现 [Gemini](https://ai.google.dev/gemini-api/docs/embeddings) 与 [Voyage](https://www.voyageai.com/) 的嵌入尤其有效。
1. <b>定制上下文化提示词：</b>我们给出的通用提示词效果不错，但用贴合你具体领域或用例的提示词（例如附上一份关键术语表，而这些术语可能只在知识库其他文档里定义），或许能拿到更好结果。
1. <b>块的数量：</b>往上下文窗口里塞更多块，会提高含入相关信息的概率。但更多信息对模型也可能是干扰，因此有个限度。我们试过送 5、10、20 块，发现用 20 块在这些选项中表现最好（对比见附录），但值得在你的用例上试一试。

<b>始终跑评测： </b>把上下文化块传给模型、并区分何为上下文何为块，可能改善回应生成。

## 用重排进一步提升表现

最后一步，我们可以把上下文检索与另一项技术结合，拿到更大的性能提升。在传统 RAG 中，AI 系统搜索知识库，找出潜在相关的信息块。知识库大时，这次初始检索常返回很多块——有时上百——相关性与重要性参差不齐。

重排是一种常用的过滤技术，确保只把最相关的块传给模型。重排带来更好回应，也降低成本与延迟，因为模型处理的信息更少。关键步骤是：

1. 做初始检索，取靠前的潜在相关块（我们取前 150）；
1. 把前 N 块连同用户查询一起送进重排模型；
1. 用重排模型按各块与提示词的相关性和重要性打分，再选出前 K 块（我们取前 20）；
1. 把前 K 块作为上下文送进模型，生成最终结果。

![把上下文检索与重排结合，以最大化检索精度。](../../media/29fde2620098.webp)

<em><i>把上下文检索与重排结合，以最大化检索精度。</i></em>

### 性能提升

市面上有若干重排模型。我们用 [Cohere 重排器](https://cohere.com/rerank)跑测试。Voyage[也提供重排器](https://docs.voyageai.com/docs/reranker)，只是我们没来得及测。实验显示，在多个领域中，加重排一步进一步优化了检索。

具体而言，我们发现重排后的上下文嵌入与上下文 BM25，把前 20 块检索失败率降低了 67%（5.7% → 1.9%）。

![重排后的上下文嵌入与上下文 BM25 使前 20 块检索失败率降低 67%。](../../media/bb59a74a89da.webp)

<em><i>重排后的上下文嵌入与上下文 BM25 使前 20 块检索失败率降低 67%。</i></em>

#### 成本与延迟考量

重排有一处重要考量：对延迟与成本的影响，尤其在重排大量块时。由于重排在运行时多出一步，即便重排器并行给所有块打分，也必然添一点延迟。重排更多块以换更好表现，与重排更少块以换更低延迟和成本之间，存在固有折衷。我们建议在你的具体用例上试不同设置，找到合适平衡。

## 结论

我们跑了大量测试，在多种不同数据集类型上比较上述所有技术的不同组合（嵌入模型、是否用 BM25、是否用上下文检索、是否用重排器、以及检索的前 K 结果总数）。以下是我们发现的小结：

1. 嵌入 + BM25 优于单用嵌入；
1. 在我们测试的嵌入中，Voyage 与 Gemini 最好；
1. 把前 20 块传给模型比只传前 10 或前 5 更有效；
1. 给块加上下文大幅提升检索精度；
1. 重排优于不重排；
1. <b>所有这些收益可叠加</b>：为最大化性能提升，可把上下文嵌入（来自 Voyage 或 Gemini）与上下文 BM25、再加一步重排结合，并把 20 个块加进提示词。

我们鼓励所有与知识库打交道的开发者，用[我们的手册](https://platform.claude.com/cookbook/capabilities-contextual-embeddings-guide)试验这些取径，解锁新的性能层级。

## 附录 I

下面按数据集、嵌入提供方、除嵌入外是否用 BM25、是否用上下文检索、是否用重排，分解 Retrievals @ 20 的结果。

Retrievals @ 10 与 @ 5 的分解，以及各数据集的示例问答，见[附录 II](https://assets.anthropic.com/m/1632cded0a125333/original/Contextual-Retrieval-Appendix-2.pdf)。

![各数据集与嵌入提供方的「1 减去 recall @ 20」结果。](../../media/285958172cec.webp)

<em><i>各数据集与嵌入提供方的「1 减去 recall @ 20」结果。</i></em>
---

## 致谢

研究与撰写：Daniel Ford。感谢 Orowa Sikder、Gautam Mittal 与 Kenneth Lien 的关键反馈，Samuel Flamini 实现手册，Lauren Polansky 负责项目协调，以及 Alex Albert、Susan Payne、Stuart Ritchie 与 Brad Abrams 对本文的打磨。
