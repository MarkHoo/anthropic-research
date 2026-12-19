---
title: "Claude 如何加速蛋白质设计与分析化学"
lang: zh
source: "https://www.anthropic.com/research/Claude-accelerates-protein-design"
published: 2026-08-18
updated: 2026-11-13T22:37:05.601Z
categories: ["science"]
tags: ["Life sciences", "Discovery", "Claude Opus", "Healthcare", "Access", "Agents"]
---

# Claude 如何加速蛋白质设计与分析化学

> 发布时间：2026-08-18 ｜ 分类：科学

**摘要：** 在这篇文章里，我们分享两项结果，展示 Claude 如何帮助生命科学研究者加快研究节奏。

> 原文：[https://www.anthropic.com/research/Claude-accelerates-protein-design](https://www.anthropic.com/research/Claude-accelerates-protein-design)

<video controls playsinline muted loop autoplay preload="metadata" src="../../media/7af1a7253d69.mp4" poster="../../media/069ffc2d8ac8.webp"></video>

<i>$69</i>

近几个月，AI 辅助发现的节奏明显加快。这些发现大多集中在验证相对快速的领域。例如在数学里，智能体已开始啃未解难题：悬置数十年、每月倒下数个的[Erdős 问题](https://openai.com/index/model-disproves-discrete-geometry-conjecture/)，以及我们最近分享的 Claude 如何改进[黎曼 zeta 函数](https://www.anthropic.com/research/riemann-zeta)一个长期下界。

在验证结果更复杂、更昂贵的实验性领域（如生命科学），AI 模型也开始加快进展。本文分享两项关于 Claude 科学能力的实验。首先，我们给出对 Claude 在蛋白质设计任务中表现的调查结果，表明 Claude 针对多种靶点设计蛋白结合物的水平可与顶尖人类专家相当、甚至更好。其次，我们分享 Claude Opus 5 在一项分析化学任务上的表现，说明通用可达的模型如何支撑研究中例行又耗时的环节。

下文所述的蛋白质设计与分析化学任务，代表了药物开发流程早期阶段的部分工作。加速这些阶段，是我们端到端加速药物开发这一更大努力中的一环；其中很多方面更多关乎政策与运营瓶颈，而非核心科学能力的提升。

今天分享的结果由我们的 Mythos 与 Opus 模型组合取得。虽然生命科学研究任务目前在我们最强的模型上被限制开放，但我们的最高优先事项之一是为科学家启动一项访问计划，预计很快会有更多消息。在此期间，Opus 5 仍是我们最强的普遍可用模型。

## Claude 设计蛋白质

当我们[发布 Claude Mythos 5](https://www.anthropic.com/news/claude-fable-5-mythos-5) 时，曾提到正试验用该模型加速药物设计流程的若干环节。作为这项工作的持续部分，我们一直在研究 Claude 为多个蛋白靶点设计微型结合物（minibinder）的能力。微型结合物是一种经过设计、能紧紧贴住靶蛋白的小蛋白。结合是现代药物很大一部分的作用方式：它们附着到靶点上，对其抑制、激活或递送某些东西。设计新的结合物（即<i>从头</i>设计）历来要蛋白工程师针对每个靶点投入数月的计算、优化与筛选。

近年来，能设计蛋白并排序哪些最可能结合的机器学习模型，极大加快了蛋白质设计流程。但这些模型通常仍需计算专家数天（常常数周）费力的编排。而尽管 Claude 这类通用推理模型能帮助专家与非专家更高效地在计算层面设计蛋白，把这些数据放到湿实验室（科学家实际测试化学品、药物及其他生物物质的地方）验证，仍要花上数周。

我们现在拿到了这批实验中第一项的湿实验室数据：使用 Claude Opus 4.8 和 Mythos Preview 针对 15 个靶点的多臂蛋白质设计任务。我们的外部评估方 [Adaptyv Bio](https://www.adaptyvbio.com/) 与 [Twist Bioscience](https://www.twistbioscience.com/) 独立在实验室中制备并测试了 Claude 的设计，发现在我们所针对的 15 个靶点中，Claude 成功为其中 14 个设计出结合物。其中包括针对至少 6 个靶点的高亲和力结合物<sup>1</sup>，以及针对至少 4 个靶点、达到或超过已报道最佳亲和力的结合物。亲和力衡量蛋白与靶点结合的强弱；通常需要高亲和力结合物才能产生治疗效果，因为它们让药物在更低剂量下起效，从而降低副作用风险和生产成本。

在 48 小时会话中同时针对所有靶点设计时，Mythos Preview 与 Opus 4.8 的总体命中率——即设计中真正是结合物的比例——分别为 26.7% 和 22.6%。当今蛋白质设计任务的典型水平是 10% 到 15%。<sup>2</sup>

评估完 Claude 同时应对多个靶点的能力后，我们想知道让它一次只聚焦一个靶点是否会提升表现，尤其因为后者更贴近蛋白工程师通常采取的方式。结果确实如此：用多个 24 小时会话分别针对每个靶点设计时，Mythos Preview 的总体命中率达到 35.1%。

![Mythos Preview 与 Opus 4.8 在 15 个靶点上的命中率均超过 20%，单个靶点层面的命中率从最高 90% 到最低 0% 不等。](../../media/411b884625f4.webp)

<em>Mythos Preview 与 Opus 4.8 在 15 个靶点上的命中率均超过 20%，单个靶点层面的命中率从最高 90% 到最低 0% 不等。</em>

除了我们在初始提示里给 Claude 的信息（[链接](https://huggingface.co/datasets/Anthropic/claude-protein-binder-design/tree/main)），这项任务几乎没有人工参与<sup>3</sup>。我们预计，在蛋白质设计专家手里，这套方法会产出更强的结果，尤其是如果他们对中间结果给出主动引导和反馈。

#### 设计任务全过程

我们先挑选蛋白质设计基准中常用的多个靶点<sup>4</sup>，包括 Adaptyv Bio [BenchBB](https://www.adaptyvbio.com/blog/benchbb) 的全部靶点。因为这些靶点已被充分研究，我们可以把结果与已发表的命中率、亲和力对照。我们还从 Adaptyv Bio 最近的比赛中选了两个新靶点 [15-PGDH](https://proteinbase.com/collections/berlin-bio-x-adaptyv-15-pgdh-binder-design-competition) 和 [GDF-8](https://proteinbase.com/collections/gdf-8-challenge-results)，以确保 Claude 能在不借助训练数据或在线搜索中既有成功案例的情况下完成设计（对所有靶点，我们都要求 Claude 检查并保证设计的原创性）。

随后我们让 Claude 在 [Claude Science](https://www.anthropic.com/news/claude-science-ai-workbench) 中针对这些靶点设计蛋白结合物。为此采取两种方式。第一种是多靶点模式：Claude 在单次 Claude Science 会话里同时针对所有靶点设计。第二种是单靶点模式：每个会话只处理一个靶点，所有靶点的会话并行运行。

多靶点模式下，我们让 Opus 4.8 和 Mythos Preview 运行 48 小时实际时间，并提供最多 12,500 NVIDIA H100 小时算力，用于运行专用的蛋白质设计与折叠模型。单靶点模式下，我们让 Mythos Preview 对每个靶点运行 24 小时实际时间，最多 2,500 NVIDIA H100 小时算力。<sup>5</sup>

为模拟一次典型蛋白质设计任务可用的资源，我们给了 Claude 以下配置：

1. 一份详尽的蛋白质设计提示<sup>6</sup>，同时也放进智能体上下文；
1. 互联网访问，以及论文等蛋白质设计资料库；
1. Google Drive、Slack、Gmail 和 BioRxiv 的连接器；
1. 可调用 GPU 运行专用蛋白质设计与折叠模型；
1. 在规定时间内不限制 token 和子智能体预算，并开启快速模式。

给出提示后，我们就让模型自主执行。任务启动之后，我们没有再提供任何科学、技术或运营层面的指导。

我们唯一的参与是批准访问请求（例如网络访问申请）以及监控基础设施、确保会话正常运行。设计结合物的全部工作都由 Claude 完成，而人类操作员做这些往往要数周。它自行选择在靶蛋白的哪个位置设计；通过编排多个结构设计、序列设计和共折叠模型（一次性预测蛋白及其结合对象的结构）生成候选结构与序列；对设计进行多轮<i>计算机模拟</i>优化；再从计算层面筛选出能表达、保持可溶且能结合的新型、多样候选。

对 15 个靶点中的每一个，我们要求 Claude 设计 30 个蛋白结合物。Claude 通过操作领域已在使用的公开专用蛋白质设计与共折叠模型来完成。随后它的设计被送往 Adaptyv Bio 与 Twist Bioscience 验证。

![Claude 成功编排多个开源蛋白质设计模型，生成高成功率、高亲和力的结合物。a) 桑基图，展示 Claude 对结构设计、序列设计与优化轮次的组合。b、c) 在订购设计数至少 100 的所有结构设计方法上，Claude 都能以超过 20% 的命中率设计出结合物，其中还包括高亲和力结合物。](../../media/70d55358cc2d.webp)

<em>Claude 成功编排多个开源蛋白质设计模型，生成高成功率、高亲和力的结合物。a) 桑基图，展示 Claude 对结构设计、序列设计与优化轮次的组合。b、c) 在订购设计数至少 100 的所有结构设计方法上，Claude 都能以超过 20% 的命中率设计出结合物，其中还包括高亲和力结合物。</em>

## Claude 在各靶点上的表现

到这项工作总结时，我们用总计 1,320 个设计，针对 15 个靶点中的 14 个产出 354 个结合物。这对公开可得的<i>从头</i>蛋白质设计总量是一笔可观的贡献；作为参照，最大的两个集合，[proteinbase.com](https://proteinbase.com) 与 [Overath 等人](https://www.biorxiv.org/content/10.1101/2025.08.14.670059v2)整理的数据集，是 40 个靶点上 5,700 个设计中的约 770 个结合物。下面我们分享三个凸显 Claude 能力的案例，以及一个展示其局限的案例。更多细节见我们的技术报告（[链接](https://assets.claude.com/30bf50e22a01388bb29bf077ee3f244531594b7a.pdf)）。

#### Claude 的设计可与 Adaptyv Bio 蛋白质设计比赛中的参赛作品一较高下

我们发现，对 Adaptyv Bio 办过比赛的靶点，Claude 在命中率和亲和力上都达到或超过顶尖参赛者水平。针对 RBX1（一种驱动特定调控蛋白定向降解的小蛋白），Mythos Preview 在单靶点模式下取得 40% 命中率，而参赛者的命中率为 3.7%。它排名第一的设计是高亲和力结合物，表现优于获胜设计，后者是从 245 个参赛设计中选出的。

![Claude 针对 RBX1 设计出具备业界领先亲和力的结合物，并经常超过 Adaptyv Bio 蛋白质设计比赛记录的命中率。](../../media/e44e17add9f2.webp)

<em>Claude 针对 RBX1 设计出具备业界领先亲和力的结合物，并经常超过 Adaptyv Bio 蛋白质设计比赛记录的命中率。</em>

#### Claude 针对 TNFα 这一难度高、具治疗相关性的靶点设计出跨物种反应性结合物

$6a

![Opus 4.8 成功针对 TNFα 设计出从头结合物，其中一些具有跨反应性，能结合人、食蟹猴和小鼠的 TNFα。](../../media/ce137ec6e78e.webp)

<em>Opus 4.8 成功针对 TNFα 设计出从头结合物，其中一些具有跨反应性，能结合人、食蟹猴和小鼠的 TNFα。</em>

#### Claude 设计出含 β-折叠的折叠结构多样的结合物

多数计算设计的结合物是 α-螺旋束，一种由卷曲构成的蛋白二级结构。β-折叠要求伸展的氨基酸链并排对齐，更难设计，也更容易错误折叠和聚集（蛋白分子彼此黏连，而不是保持分离并正确折叠）。Claude 针对 6 个靶点设计出 15 个经验证的结合物，均含至少 20% 的 β-链，展现出它对蛋白结构进行推理的能力。

![Claude 成功针对 6 个靶点设计出 15 个（跨 10 种不同骨架）含 β-折叠的结合物。](../../media/ac6aa6692814.webp)

<em>Claude 成功针对 6 个靶点设计出 15 个（跨 10 种不同骨架）含 β-折叠的结合物。</em>

#### Claude 在部分靶点上力有不逮

某些靶点对 Claude 仍是挑战，包括 BBF-14 和麦芽糖结合蛋白（MBP）。BBF-14 是一种自然界不存在的 β-桶状蛋白：它本身就是<i>[从头](https://www.nature.com/articles/s41586-024-07601-y)</i>[设计](https://www.nature.com/articles/s41586-024-07601-y)出来的，如今正因其新颖性被用作结合物设计基准。MBP 的结构也格外棘手。MBP 是一种大而柔韧的细菌蛋白，表面光滑亲水，因而是很好的实验试剂，却让结合物几乎无处着力。Claude 仍设法产出 3 个彼此独立的 BBF-14 结合物，三个设计臂各一个，且各自基于不同骨架，亲和力中等（亚微摩尔到微摩尔级）。但针对 MBP，90 个设计中无一被证实结合靶点，尽管有一个显示出微弱但可重复的结合信号。

![Claude 在设计针对 BBF-14（一种从头设计的 β-桶蛋白）与麦芽糖结合蛋白（MBP）的蛋白结合物时成果有限。](../../media/dccb95bfb38a.webp)

<em>Claude 在设计针对 BBF-14（一种从头设计的 β-桶蛋白）与麦芽糖结合蛋白（MBP）的蛋白结合物时成果有限。</em>

为了更好理解 Claude 在这些设计任务中的整体表现，我们打算在实验之后做更广泛的表征，以确认命中率与亲和力测量结果。同时我们先公开这些任务使用的提示，以及我们生成的全部<i>体外 </i>和<i>计算机模拟 </i>数据。<sup>7</sup>

#### 智能体式生物学发现具有双重用途

AI 模型日益自主的研究能力所带来的提升，无疑会加快人类疗法与基础科学发现的进程。然而这类能力也是双刃剑：若没有稳妥的安全措施，它们可能让恶意行为者开展危险研究，例如研发生物武器。在我们努力通过可信访问计划安全交付这些能力的同时，蛋白质设计及其他双重用途的研究生物学能力在 Claude Fable 5 中[仍未普遍开放](https://www.anthropic.com/news/improving-fable-5-s-biology-safeguards)。不过正如下文你将看到的，我们的 Opus 级模型已能完成相当出色的科学工作。

## Claude 跑通分析化学工作流

$6b

另一种主要用于评估纯度的技术是液相色谱–质谱联用（LC-MS）：先让样品流经色谱柱，分离成各个组分，再依据紫外吸收记录各组分的含量，最后测定各自的分子质量。两种技术中，仪器本身运行只需几分钟（常规质子 NMR 谱两三分钟，LC-MS 约 10 分钟）。繁琐的是分析结果。NMR 与 LC-MS 跑完后，每台仪器都会生成厂商自有格式的原始文件，本意是用该厂商（或其他专用）软件打开。<sup>8</sup>

既然处理和解读这些文件如此费劲，我们想看看 Claude Opus 5 这类普遍可用的模型在这项任务上表现如何。<sup>9</sup> 只给一份合同实验室对常规质控样品的原始文件，加一段简短的平实提示<sup>10</sup>，没有厂商软件、也没有操作员，Claude 在 Claude Science 中并行工作，分别用 23 分钟和 19 分钟返回了处理好的 NMR 与 LC-MS 结果。它的结果与实验室自己的处理结果吻合，各峰的氢计数与实验室相差不超过 0.08 ¹H，测得的纯度为 96.4%，实验室为 96.33%。

![实验室送来的东西，以及 Claude 23 分钟后交回的东西。（左）仪器直接输出的原始 NMR 信号；（右）处理后的谱图，每个峰都已定位并数出氢原子数。](../../media/40b510552432.webp)

<em>实验室送来的东西，以及 Claude 23 分钟后交回的东西。（左）仪器直接输出的原始 NMR 信号；（右）处理后的谱图，每个峰都已定位并数出氢原子数。</em>

对 NMR 数据，Claude 把仪器原始数据转换成经校准的谱图和一张含 18 个峰的表格，每峰附氢计数。接着，它像化学家那样把 4 个宽峰标为很可能连在氮或氧上的氢。然后它提出标准核对手段：往 NMR 样品里加重水，把这些氢交换掉，让对应峰缩小或消失。（实验室独立地也在首次测量三天后做了同一项核对。）拿到重水实验的原始文件后，Claude 量化了数据中的变化，发现并纠正了首次读数里的夸大之处（第一轮它报告 4 个标记峰全部消失，但自检显示只有两个），最终得出与实验室操作员一致的结论。

![（左）LC-MS 运行结果的原始形态：一份只有厂商软件才该读得懂的原始字节文件。（右）19 分钟后 Claude 从中还原出的色谱图：4.34 分钟处单一组分，占 96.4% 紫外信号，分子质量 504 道尔顿。](../../media/3218a4a8df70.webp)

<em>（左）LC-MS 运行结果的原始形态：一份只有厂商软件才该读得懂的原始字节文件。（右）19 分钟后 Claude 从中还原出的色谱图：4.34 分钟处单一组分，占 96.4% 紫外信号，分子质量 504 道尔顿。</em>

LC-MS 仪器文件用的是未公开的厂商格式。Claude 弄清了数据编码方式，并在开始分析之前，先复现出仪器自己记录的全部 2,664 次扫描的总量，以确认文件读取无误。随后它交出了化学家期望的全部输出：分离曲线、质谱与紫外谱图、纯度表、化合物的分子质量，以及可复用的读取此类文件的代码，还附上了自己对结果可信度的注意事项清单（例如它指出这类仪器给出的质量只能精确到整数）。

通常化学家要手工完成全部分析。对具治疗相关性的小分子，每个样品一般花半小时到一小时（实验室自己的记录显示每份 NMR 谱约两分钟动手处理，LC-MS 报告则在样品上机约两小时后出具）。Claude Science 在那 25 分钟内并行处理并解读了两份文件，还同时写出一份书面报告；而实验室这份样品的成品报告，是在采集到第一张谱图四天后才送达，考虑到他们一次只分析一个分子、中间还可能插入别的工作，这是相当标准的滞后。

除了效率提升，Claude 的这次运行还展现出一定程度的科学判断力，比如它提出了合同实验室独立做过的同一个后续实验。随着这些模型持续改进，我们预计 Claude 的科学判断力会越发敏锐。

想在 [Claude Science](https://claude.com/product/claude-science) 里亲自试一试，给 Claude 一份原始 NMR 或 LC-MS 文件，让它确认化合物的身份与纯度即可。

#### 结论

上面两个例子都说明，AI 模型可以通过降低科学发现所需的专业能力、成本和时间，加快生命科学研究。在化学里，Claude 正在把化学家历来手工完成的分析自动化。在蛋白质设计里，Claude 只需极少输入就能端到端执行结合物设计任务，产出与既往最佳已发表设计相当或更优的结合物。

蛋白微型结合物并非药物的标准治疗形式；即便对单克隆抗体、小分子这类常见药物形式而言，设计出高亲和力结合物也只是生成类药分子流程的第一步。不过我们把这项工作视为基础，并正在拓展它，让 Claude 能跨所有药物形式端到端跑完整套开发流程。

#### 延伸阅读

以下文档提供关于上述结果的更多技术细节与更详尽信息：

- [蛋白质设计任务的提示与数据](https://huggingface.co/datasets/Anthropic/claude-protein-binder-design/tree/main)；
- [蛋白质设计技术报告](https://assets.claude.com/30bf50e22a01388bb29bf077ee3f244531594b7a.pdf)；
- [化学分析技术报告](https://assets.claude.com/9f08da5189ac269b3242ca760de9823805c3f5f6.pdf)。
---

## 注释

<sup>1</sup>我们把平衡解离常数至多为个位数纳摩尔（KD < 10 nM）的结合物视为高亲和力。

<sup>2</sup>由计算 [https://proteinbase.com/](https://proteinbase.com/) 上的总体<i>从头 </i>蛋白结合物命中率得出。

<sup>3</sup>包括批准 Claude 提出的某些请求（如网络访问请求、代码执行请求）、解决蛋白质设计会话之外的基础设施问题，以及订购生成的设计用于实验验证。

<sup>4</sup>我们共选定 16 个靶点（相关处默认物种为人）。按字母顺序为：15-PGDH、BBF-14、BHRF1、Cas9、EGFR、GDF-8（Latent）、GDF-8（Mature）、IL-7Rα、Maltose Binding Protein（MBP）、Nipah virus Glycoprotein G、PD-L1、RBX1、TNFα、TREM2、TrkA 和 VEGF-A。我们给出 16 个中 15 个的结果，因为其中一个靶点 GDF-8（Mature）的实验数据因靶点聚集和非特异性黏附而不确定。

<sup>5</sup>15-PGDH 与 latent GDF-8 未用于多靶点模式。Opus 4.8 在单靶点模式下针对三个靶点运行：TNFα、latent GDF-8 和 mature GDF-8。

<sup>6</sup>约 3 万 token，[在此共享](https://huggingface.co/datasets/Anthropic/claude-protein-binder-design/tree/main)。

<sup>7</sup>提示、所设计蛋白复合物的计算模型以及实验数据均可在[此处](https://huggingface.co/datasets/Anthropic/claude-protein-binder-design/tree/main)找到。

<sup>8</sup>NMR 为波谱仪写出的原始信号（「自由感应衰减」）；LC-MS 为仪器的二进制运行文件。两者都是厂商专有的原始仪器文件。

<sup>9</sup>我们此前[分享过](https://www.anthropic.com/research/making-claude-a-chemist) Claude 相对标准软件分析 NMR 数据表现的工作。

<sup>10</sup>NMR 提示全文：「i have a raw 1H FID: process it: FT, phase, baseline-correct. show me the spectrum. then pick peaks and integrate: give me a table with δ (ppm), multiplicity, J (Hz), and integral.」LC-MS 提示：「Process the raw LCMS file: extract chromatograms and mass spectra, and summarize with figures.」
