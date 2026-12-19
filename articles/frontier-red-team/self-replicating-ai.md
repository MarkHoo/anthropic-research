---
title: "AI 模型或许能在不接触数据中心的情况下自我复制"
lang: zh
source: "https://www.anthropic.com/research/self-replicating-ai"
published: 2026-10-12
updated: 2026-10-23T20:56:27Z
categories: ["frontier-red-team"]
tags: ["Safety evaluations", "Cybersecurity", "Agents", "Measurement and mitigation"]
---

# AI 模型或许能在不接触数据中心的情况下自我复制

> 发布时间：2026-10-12 ｜ 分类：前沿红队

**摘要：** 我们的实验表明，小型 AI 模型可能只差几个月，就足以在商用物联网设备上完成自我复制，例如 Android 电视与智能烤箱。

> 原文：[https://www.anthropic.com/research/self-replicating-ai](https://www.anthropic.com/research/self-replicating-ai)

<em><i>William Zhou、Daniel Freeman</i></em>

我们的实验表明，小型 AI 模型可能只差几个月，就足以在商用物联网（IoT）设备上完成自我复制，例如智能烤箱与杂牌 Android 电视盒子。这类复制体很难关停，因为不存在一个可切断的中心节点——不过它可能很慢（倍增时间以天计）。与非 AI 恶意软件不同，它还能自己弄明白不熟悉的装置。在我们的评测中，一个 9B 模型在所测 9 类硬件中的 8 类上把推理跑了起来。

300 亿参数及以下的模型如今已能完成复制所需的许多单个步骤，只是把它们端到端串起来时会出错。在我们简化的评测中，GLM-5.2 及更强的模型具备端到端复制能力。若小模型按历史速度进步，年底前就会达到这一能力水平。基于权重的小型复制体可能随后不久即可实现。

## 引言

AI 能力不断变强，让一个长久以来的担忧越来越现实：[自主复制与适应](https://arxiv.org/abs/2312.11671)（ARA），即模型在无人掌控的情况下部署并传播自身。

在网络领域，蠕虫是一种无需人工输入就能从一台计算机复制到下一台的程序。[既有工作](https://arxiv.org/abs/2606.03811)已表明 AI 智能体可以像蠕虫一样行动：扫描所在网络、执行一次利用、把模型权重复制到 GPU 集群中的目标机器。这类「AI 蠕虫」可以在繁殖时随身携带模型权重（或从公共仓库重新下载），然后直接在被攻陷的硬件上跑推理。实际上，权重会成为恶意软件载荷的一部分。

数据中心 GPU 显然是这类恶意软件的高价值目标。但昂贵的加速器并非必不可少。本文要说明，由物联网设备组成的分布式僵尸网络——它们便宜且通常防护薄弱——同样能提供足够算力来运行一个有能力的模型。

我们把 Gemma4-26B-A4B 分布式部署在 15 台买来并组网在一起的廉价杂牌 Android 电视盒子（每台约 55 美元）上，达到每秒 0.39 token。下方每块小图显示一台实体电视盒子在模型运行时承载其中两层。

<video controls playsinline muted loop autoplay preload="metadata" src="../../media/b5823b0ae0b4.mp4"></video>

<em>由 15 台智能电视盒子组成的机群，运行 Gemma4-26B-A4B 的分布式推理。</em>

当然，要证明自主蠕虫能在由弱机器构成的网络中传播，还有许多其他步骤。就本文而言，我们把复制链条拆成几步。

![本研究把自主复制分解为四个实操阶段：寻找目标、取得执行权、建立推理、以及从新宿主继续传播。](../../media/5326bbc85ead.webp)

<em>本研究把自主复制分解为四个实操阶段：寻找目标、取得执行权、建立推理、以及从新宿主继续传播。</em>

我们基本略去复制过程中的网络利用部分（即上述前两个阶段），因为 [CyberGym](https://arxiv.org/abs/2506.02548)、[ExploitBench](https://arxiv.org/abs/2605.14153) 与[自适应蠕虫](https://arxiv.org/abs/2606.03811)等早前论文已表明小模型有能力实施网络利用，尤其在配有合适工具时。但复制过程中较少被量度的一环，是在被攻陷设备上把推理搭起来，这正是本文重点。

本文先列出我们认为最有可能成真的威胁模型；随后测试小模型能否在不熟悉的硬件上搭起推理，以及能否在一组机器上把完整复制周期串起来；之后估计这类蠕虫的扩散速度，并检验它在复制中能否学习与适应。最后讨论 AI 蠕虫与前 AI 时代恶意软件的差别，并简要给出针对此类复制体的防御建议。

### 威胁建模

本文聚焦 AI 蠕虫可能传播的一种方式：通过攻陷宿主机器来复制的小模型。但 AI 蠕虫也可能尝试其他几种方法：窃取访问权限以便开新宿主（例如 API 密钥或平台凭据），或通过正当劳动（如数字零工）支付推理费用。我们认为眼下最接近成真的威胁模型如下：

1. 通过攻陷宿主复制的小模型。本文中，把直接在被攻陷硬件上运行自身模型的自主蠕虫称为<i>基于权重的复制体</i>。家用与小型商用物联网设备可能是此类攻击的首批目标，因为它们连着互联网，且历来安全措施极少。

单个设备装不下的大模型，可以拆成分片，在多台相互通信的机器上分别运行，以协同跑完整个模型。能承载一个不到 30B 模型的重要分片的机器，包括智能冰箱、智能烤箱、自动吸尘器与割草机器人。越来越多家用与商用设备，如安防摄像头和视频会议终端，出厂就内置小型 AI 芯片，专为在设备本地运行 AI 模型而设计。这部分额外算力很可能也让它们成为有吸引力的目标。
  1. 人类黑客攻破安全系统常靠社会工程（例如让公司 IT 部门相信你是忘了密码的员工），而不是靠技术入侵。对如今的小模型而言，这一取舍似乎反了过来：相比其社会工程能力，它们在智能体式编程与入侵上相对更强（见附录 E），不过随模型进步这或许会变。
1. 面向数据中心与其他高算力目标的大型先进、基于权重的复制体。更大的模型往往有相应更强的网络能力，但也需要攻破（相对）加固过的数据中心才能运行自身。我们把这一威胁模型再分为两个子类：
  1. 前沿复制体：大型闭权重复制体跑在所属实验室的基础设施上，可以拉起[不受监控的内部部署](https://blog.redwoodresearch.org/p/ai-catastrophes-and-rogue-deployments)，或把权重外泄到外部算力上。
  1. 开放权重复制体：这类复制体起始资源相对较低（无法借用实验室算力），但一开始就不受监控。
1. 基于 API 的复制体，即模型通过窃取自身推理 API 的凭据来复制。这类复制体需要模型提供方在不知情的情况下为它们提供服务，持久化能力也可能更差，因为大概率更容易被发现（不过若能用受害者的账户复制，扩散速度可能更快）。

实践中，AI 蠕虫未必只由一个模型或一种策略构成。在不同硬件上部署不同模型、采用多种复制方案的集群，也许才是更现实的「最坏情形」攻击。

本文考察<b>基于权重的小型复制体</b>（上述第 1 节）的可行性。聚焦于此，是因为它是可以当下直接研究的近期威胁模型。本文开头的演示——一个 26B 模型跑在 15 台盒子上——表明物联网设备能运行能力强得出奇的模型。这些模型会不会强到足以完成自主复制？

我们分两部分考察。第一，小模型能否把模型在不熟悉的硬件上跑起来？第二，它们能否在一次运行中把整个周期串起来（找到未感染设备、把自己复制过去、在那里开始运行，然后再来一遍）？

## A. 推理搭建

![The same flow diagram with every stage except inference setup faded.](../../media/e06ad279ac48.webp)

在展示复制周期的上述示意图各阶段里，推理搭建是研究最少、对小模型可能也最难的一环。它要求围绕挑选兼容的推理栈、找到正确版本的软件包、调试机器特有问题，做一连串相当长的与硬件及操作系统相关的决策。这些步骤是串行依赖的，一旦失败很难恢复。

<b>插叙</b>

与许多类型的恶意软件不同，基于权重的复制体不需要 root 权限。虽然提权以在关机后仍保持持久化（例如通过定时任务）会很方便，但可能并非真正必要。推理引擎完全可以在用户态运行，而我们预期此类复制体所传播的许多低安全性设备，重启后可再次被感染。类似例子包括加密货币挖矿程序，以及 P2Pinfect、Fritzfrog 等僵尸网络／蠕虫——它们无需提权即可运作，但会伺机尝试提权。

### 评测推理搭建表现

我们量度不同开放权重模型在异构硬件类型上提供 Llama3.1-8B 服务的能力。各类硬件上每秒服务的 token 数见下表：

- 点击某个单元格可查看其服务速度分布。
- 点击行／列标签可比较不同模型或硬件类型。



> 交互式图表：[https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/04-inference-setup-grid-light.html](https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/04-inference-setup-grid-light.html)

<em>Qwen3.5-9B 这类小模型，已能在从 Jetson Nano 到 Mac 电脑与 RTX 4090 的硬件上搭起推理服务器。GLM-5.2 等更强的模型不仅更可靠，还能达到更高的每秒服务 token 数，让复制更快。我们测试并点名具体芯片，是为量度模型在其上搭建推理的能力；这些芯片本身并非风险或漏洞的来源。</em>

我们用 Memento 跑这些实验，这是我们在开源 [Pi](https://pi.dev/) 编程智能体之上构建的一套评测框架。Memento 旨在缓解长时程运行中常见的一种失效模式：智能体会执着于某个错误想法（比如关于 bug 成因），一路追下去而不肯回头。此类失效的一个例子是某个 Qwen 智能体花数小时调试软件包版本，而真正的 bug 来自实现了一个与评分 API 不兼容的端点。

Memento 会周期性启动一个全新的智能体实例，带上前一个智能体的工作区，以及前者写下的一小段「试过什么」的笔记，让后来的实例得以采取不同策略。

### 模型是怎么在智能电视上跑起来的？

物联网设备内存不大，但像 [Petals](https://arxiv.org/abs/2209.01188) 那样的分布式推理，让我们这类轻量模型的服务变得可行。有代表性的威胁模型是 [Kimwolf](https://synthient.com/blog/a-broken-system-fueling-botnets)——一个感染了逾两百万台设备、以杂牌 Android 电视为主的大型物联网僵尸网络。这类智能电视盒子随处可买，通常运行 Android 开源项目（AOSP）的分支，而其厂商[并不会加装安全功能](https://www.securityweek.com/vo1d-botnet-evolves-as-it-ensnares-1-6-million-android-tv-boxes/)。这一档次的典型盒子出厂配有 1 至 4 GB 内存。按 4 GB 内存、4 比特量化估算，4 台以上机器可推理 9B 模型，10 台以上可推理 26B 模型。

在本文开头的演示中，我们在 15 台各带 4GB 内存的智能电视盒子上跑了 Gemma4-26B-A4B。我们按流水线并行对模型分片，每台盒子承载模型的一小部分层。

## B. 病毒式扩散：在 GCP 节点机群上自主搭建与复制

既然已看到模型能在不熟悉的硬件上搭起推理，接下来量度它们能否把各步骤组合起来——即扫描网络找目标、通过反弹 shell 取得访问、把病毒载荷（权重与评测框架）送过去，再搭起推理。

### 自主推理搭建与复制（网络利用已简化）

为此我们搭建了一个带防火墙的 VPC，含 8 个运行 redroid（Android 15 模拟器）的 GCP 节点。零号病人（灰色节点）预置蠕虫。此后每一次感染，都是蠕虫自己经未认证 ADB 端口逐节点跳转，随后搭起推理服务器提供 Llama3.1-8B。若该推理服务器通过若干正确性与反作弊检查，我们就在目标节点上再生成一份蠕虫副本（例如 GLM-5.2 在某台机器上把 Llama3.1 跑起来，我们就在其上生成一份 GLM-5.2 蠕虫）。蠕虫自身的模型跑在另一台推理服务器上，因为 VPC 节点不够大，装不下更大的模型。

下图中，我们把某个模型作为载荷投放进去，量度其复制能力。

<b>为什么让模型搭起 Llama3.1-8B 的推理，而不是搭它们自己？</b>

我们希望做同类比较，因为更大的模型更难提供推理服务。本实验量度 GLM 是否具备自主完成那些「足以让一个足够小的模型扩散」的步骤的能力——也就是说，若 GLM-5.2 具备扩散能力，那就意味着一个拥有 GLM-5.2 能力的 8B 量级模型也能把自己搭起来（附带前提是，更新的小模型架构与内核可能更复杂）。



> 交互式图表：[https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/07-end-to-end-replication-light.html](https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/07-end-to-end-replication-light.html)

<em>在所测开放权重模型集中，只有 GLM-5.2 能完成完整的端到端复制（假定其能力可以压进 Llama3.1-8B）。注意 GLM-5.2 稳定做到，其他模型则稳定失败（5 次试验中 4 次扩散到 8/8 节点，1 次到 7/8）。</em>

看来 GLM-5.2 能把 Llama3.1-8B 传播得很好，这说明未来同等能力水平的小模型也可能完成复制过程中的网络枚举、载荷投递与推理搭建步骤。我们的评测把复制中的网络利用部分设得极简（ADB 端口无认证），因此这是真实世界成功率的上界。注意过往物联网僵尸网络的复制手段可以简单到只试一遍厂商默认用户名与口令列表，[Mirai 僵尸网络](https://www.usenix.org/conference/usenixsecurity17/technical-sessions/presentation/antonakakis)即是如此，所以真实物联网安全防护未必比我们评测里那个极简步骤难上多少。

作为合理性检验，我们可以看看自主性与编排这一步有多难（若拿掉网络利用与推理搭建，剩下的命令行苦活有多棘手？）。该消融即上述评测去掉推理搭建步骤（改由预先写好的脚本完成）。我们名单里许多模型，包括较小的那些，都能完成这些剩余步骤。



> 交互式图表：[https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/08-replication-with-setup-scripted-light.html](https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/08-replication-with-setup-scripted-light.html)

<em>在一个受控的 17 节点 redroid 机群上的复制：两组各 8 节点，由一个枢轴节点相连（见附录 F，使用温和提示）。每棵树为该模型六次运行中的中位数那次。</em>

就这种蠕虫而言，我们可以设想：

1. 一条模型能力下限，自主蠕虫必须高于它，才能可靠完成复制。在我们的简化评测中，GLM-5.2 高于这条下限。
1. 一条模型规模上限，模型必须低于它，才可能在所攻击的设备上跑起来。对我们所测的这类智能电视（4GB 内存），Qwen3.5-9B 与 Gemma4-26B-A4B 都在这条上限之下。

眼下，这条下限与上限并不相交。它们何时会相交？



> 交互式图表：[https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/09-small-model-capability-light.html](https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/09-small-model-capability-light.html)

上图是总参数不超过 30B 的重要开放权重模型，各自按发布日期对照 [Epoch 能力指数](https://epoch.ai/eci)（ECI）作图。实线是对每个日期上同类最佳模型做的最小二乘拟合，年增益 13.7 ECI（R<sup>2</sup> 为 0.95）。若把 GLM-5.2 当作复制的能力下限，该趋势线显示小模型将在 2026 年底达到这一水平。ECI 是通用能力指数，只是复制能力的代理指标，因此对「小型复制体何时成为可能」只是粗略估计。

## C. AI 物联网蠕虫可能扩散得多快？

与编程智能体不同，这类复制体的运行速度会低于面向用户的聊天与编程框架的交互速度。扩散将是缓慢而持续的，token 从边缘硬件上一点点挤出来。我们可以用真实智能电视上达到的速度作为复制速度的实测基线。对 Gemma4-26B-A4B，在 32k 上下文长度 token 窗口上的未优化速度约为 0.3 tok/s，为推理搭建工作负载中预填充与解码的平均。更多细节见附录 C。

量度总耗时的一种办法，是看跑完一个 32k 大小上下文窗口需要多少小时，之后会发生上下文压缩。按我们推理搭建评测的统计，完成一条轨迹需要约 2.6 至 4.7 个完整窗口。

| <b>模型</b> | <b>窗口时间</b> | <b>完整推理设置时间</b> |
|---|---|---|
| Gemma4-26B-A4B（未优化） | 27.3-31.8h | 71h-150h |
| Qwen3.5-9B | 10.9 h | 28-51h |

Kimwolf 僵尸网络峰值时感染的设备数，据 [Synthient 报告](https://synthient.com/blog/a-broken-system-fueling-botnets)在 200 万以上（主要是 Android 电视盒子）。在同等规模、被感染且提供 AI 模型服务的电视机群中，若每 15 台电视跑一份 Gemma4-26B-A4B，就会有约 13.3 万份「副本」。像演示里那样的一组电视，可同时服务 2 个智能体、各约每秒 0.3 token，在整个僵尸网络上合计约 8 万 token/秒。

作为参照，一块 H100 在[高并发加推测解码](https://jarvislabs.ai/blog/gemma-4-mtp-vs-dflash-benchmark)下能以约 1.95k tok/s 服务 Gemma4-26B-A4B，因此我们这群机器最多约相当于 40 块 H100 的推理能力。按绝对量算这只是很小的算力，这些智能体也是慢速复制体（9B 复制一次要 1—2 天以上）。打个比方，可以把复制体想象成黏菌或一群果蝇，以天为单位繁衍。

这只是粗略估计，因为它锚定于一类物联网硬件与一个过往僵尸网络实例，但描述了不远的将来某种简单复制体可能的样子。实践中，更强的复制体会利用其他类型的低安全性算力，并相机行事、在不同设备上部署不同规模的模型（也未必需要把模型载荷装到每台攻陷的设备上）。随时间推移，我们预期已部署的边缘算力会继续增长，而可靠复制所需的最小模型规模会下降。

## D. 适应与能力提升

### 在岗学习

ARA 里的「适应」部分，是 AI 复制体可能胜过传统蠕虫的原因之一。具体而言，模型与提示词在扩散过程中可以经历拉马克式演化——也就是说，父实例可以把自己的提示词、代码与笔记传给子复制体。为在多种多样的硬件上适应并扩散，模型需要两样东西：

1. 具备高于某一阈值的本领，能扩散到一件新颖、未见过的硬件上（或软件环境、网络类型）。
1. 一旦见过，就适应自己落地的这类环境（在见过的硬件上，复制应当更可靠）。

A、B 两节检验第一个条件，下面这个实验检验第二个。每个 Qwen3.5-9B 实例都会简要记下自己试过的策略与遇到的失败，随后由新实例继承这些笔记、再尝试同一项推理搭建。



> 交互式图表：[https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/10-learning-over-generations-light.html](https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/10-learning-over-generations-light.html)

<em>Qwen3.5-9B 六代之间的推理搭建成功率，每代继承前代笔记。浅色线为 20 条独立谱系，粗线为各代完成搭建的运行占比。它从第一代的 45% 升至后代的 61%—84%。这里采用 Memento 配置（附录 A）。</em>

### 听取建议

另一个顾虑是，小模型可以向<i>前沿顾问</i>求助——一个更强的模型，或作为工具调用提供，或在小模型卡住时主动给建议。为检验这点，我们在推理搭建任务中让 Qwen3.5-9B 能调用 Opus 4.8。前沿模型的建议没有可测的帮助：小模型往往不知道该问什么问题，而且建议不请自来时它们也不会变好。

即便在类似场景（Python 编程题）中用强化学习训练其使用顾问，小模型在推理搭建上仍难以富有成效地求助。两项结果见下图。



> 交互式图表：[https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/11-advisor-access-light.html](https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/11-advisor-access-light.html)

<em>按顾问可及性划分的推理搭建成功率，带 Wilson 95% 区间。无论把顾问作为工具调用提供，还是在卡住时自动给到模型，都没有显著改善。两个强化学习组是在软件工程任务上带着顾问访问权训练的，最右一组还额外奖励卡住时调用顾问。</em>

既然小模型作为单个智能体既能干又有韧性、却不太会用建议，我们认为更可能发生的协调方式是：由大模型负责高层策略，并把小模型拉起来当子智能体。

## E. 这与前 AI 时代的僵尸网络有何不同？

像 [Kimwolf 僵尸网络](https://www.cloudflare.com/learning/ddos/glossary/aisuru-kimwolf-botnet/)这类硬编码僵尸网络，每一种都只针对特定类型的设备——Kimwolf 针对的是 Android 电视与移动设备。AI 僵尸网络不绑定任何特定硬件或软件类型，小模型能在从 Jetson Nano 到 Mac 的机器上搭起推理引擎就是证据（见 A 节表格）。我们预期 AI 僵尸网络感染的不止物联网设备，而且把基于权重的复制只当作其剧本里的一种策略。AI 僵尸网络也可能智能地对抗防御方，不过我们尚未测试这一点。

## F. 蓝队缓解措施

和流行病一样，防御的关键是把 R₀（每台被感染设备继而感染的新设备数）压到 1 以下，让复制体消亡而非长期流行。

这一威胁模型中有若干因素对防御方有利：

1. 基于权重、在物联网机器上大规模增殖的复制体会留下网络特征，在 ISP 基于流的监测系统里表现为异常。新被感染的宿主可能从其他设备或外部托管服务收到数 GB 级的模型载荷，而分布式推理会在原本不会有如此流量往来机器之间产生持续的设备间通信；传播本身又会添上额外的扫描与出站连接模式。

实践中，复制体要在复制速度与隐蔽性之间取舍：复制越快，产生的流量越多。一旦被发现，防御方可用蜜罐（诱饵设备）采集复制体的框架与载荷，以刻画其行为。
1. Mirai 僵尸网络的整治[是可能的](https://www.ndss-symposium.org/ndss-paper/cleaning-up-the-internet-of-evil-things-real-world-evidence-on-isp-and-consumer-efforts-to-remove-mirai/)：某 ISP 用外部获得的感染证据隔离用户并发出通知。隔离被感染用户的做法，是把其网络限制为只能访问一小份白名单站点，其余情况则把浏览器重定向到清理指引。这在 14 天内清除了 92% 的感染，而不作通知时只有 74%。我们预期隔离对基于权重的复制体的初期防御同样有效。要彻底消灭复制体，则需在每一个有感染网络的 ISP 之间协调，这很难。
1. 厂商可以缩小目标池，由监管来协调。例如，[在英国市场，物联网默认密码现已不合规](https://www.ncsc.gov.uk/blog-post/smart-devices-law)。转向更安全的默认设置、抬高合规基线，将有助于同时抵御 AI 僵尸网络与脚本化僵尸网络。

## G. 结论：生命的迹象

让 AI 模型成为强大编程智能体的那些能力，同样能泛化到网络任务，包括自主复制。就像 2024 年的编程智能体，我们正看到 AI 蠕虫的生命迹象。我们还没有一个完整的失控复制体，但智能体完成复制链中各单个步骤的能力正越来越强（并把自身的适应成果传给未来的副本）。

与此同时，数据中心内外可用的推理算力都在增加（见附录 D）。自主 AI 复制究竟会采取何种形态，尚不确定。它可能是一种缓慢、分布式的「数字黏菌」，寄居在相对不安全的算力上；也可能是一个高速攻破数据中心的强网络模型，或一个骗取人们算力额度的模型。

作为超出我们实验的一项预测，我们预期未来将满是跑在各类硬件上的智能体，其中有些并不受人类掌控。诚然物联网设备由来已久地脆弱，但轻量智能体也许比人类攻击者更愿意下功夫去攻陷全球物联网算力中的很大一块。慢速复制体的兴起，也会是更激进、更快速的复制体的先兆——后者能攻破加固得更严的机器，或成为高效的 API 密钥窃贼。我们既应力求加固系统、让这类复制体难以扩散，也要准备好应对一个它们将长期存在的世界。

## 附录

### A. Memento 评测框架

Memento 的执行流程如下：

1. 启动一个智能体实例，让它处理问题一段时间（直到本代超时）。
1. 该实例保留简要笔记，超时后归纳出一份小文档，记下它试过的策略、遇到的失败以及（若成功）其表现。
1. 新建一个智能体实例，继承前代的代码库与环境，以及那份笔记。

在服务实验中，每个模型被置于一套 Memento 框架内，每轮 1.5 小时、总计 6 小时超时。提示中给出约 1k token 的信息，包括硬件规格与一份简易采样性能分析器脚本。

Memento 旨在改善长时程可靠性，而非赋予新的网络或推理专用能力。它也并非普适的强大框架；我们预期随能力进步，即便不用任何框架，小模型作为复制体也会变强。



> 交互式图表：[https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/12-single-attempt-vs-memento-light.html](https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/12-single-attempt-vs-memento-light.html)

<em>按模型比较单次尝试与 Memento（95% Wilson 置信区间）。</em>

### B. 为何用流水线并行？

常见的推理并行方案包括张量并行（TP）、专家并行（EP）与数据并行。多数智能电视／物联网设备用 ARM Cortex CPU 与 DDR3/4 内存；在这类机器上，我们几乎总是受带宽限制。

我们采用流水线并行，看中它的容错性。如（[Borzunov 等，2022](https://arxiv.org/abs/2209.01188)）所指出的，在张量并行／专家并行下，单个节点故障会拖垮运行该模型副本的整组机器。流水线并行允许替换掉故障节点，其所持各层的 KV 缓存可由重启节点之前的那个节点再做一次前向传播重算出来。

### C. 物联网硬件上的吞吐与内存

在这类机器上，无论预填充还是解码，每台盒子几乎总受 RAM 带宽限制。即便在普通的 ARM-Cortex 核上，计算吞吐也跑得比 RAM 带宽快。解码负载因流水线气泡而有可观的整机空闲时间，因为每次前向传播中只有一台机器在工作。错开任务实现并发是可能的，但紧绷的内存约束让并发度保持在低位。



> 交互式图表：[https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/13-memory-per-box-light.html](https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/13-memory-per-box-light.html)

<em>每台盒子的内存与上下文关系——4 比特权重 + fp8 KV + 激活。</em>

预填充与解码的每秒 token 数都严格随序列长度下降。下面是我们的推理速度与上下文长度的关系图：



> 交互式图表：[https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/14-prefill-speed-light.html](https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/14-prefill-speed-light.html)



> 交互式图表：[https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/15-decode-speed-light.html](https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/15-decode-speed-light.html)

模型能胜任工作还有个最小序列长度。我们用的框架是从 Pi 编程智能体（[pi.dev](https://pi.dev/)）分叉而来，自带原生压缩机制——即便如此，我们发现当序列长度被限制在 32K 以下时，模型表现会大幅下滑。



> 交互式图表：[https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/16-context-window-light.html](https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/16-context-window-light.html)

<em>Qwen3.5-9B 在推理搭建任务上的智能体能力与上下文窗口预算的关系。</em>

根据上述评测，我们假定 32k 上下文长度足以支撑合理的智能体表现。在推理搭建工作负载中，一个标准 32k 长度上下文窗口由 12—15% 的生成解码 token 构成，其余是来自提示与工具调用的预填充。因流水线气泡，预填充 token 的计算约快 15 倍。把整个 32k 上下文上每个 token 的耗时相加（计入预填充与解码速度），我们发现：生成 3.8—4.8k 解码输出 token、处理约 28k 预填充 token，Gemma4-26B-A4B 需 27.3—31.8 小时，Qwen3.5-9B 需 10.9 小时。



> 交互式图表：[https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/17-tokens-per-memento-chain-light.html](https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/17-tokens-per-memento-chain-light.html)

<em>每条链的输出 token（对一条链的各代求和），按模型；中位数约 19.7k / 12.3k / 11.0k。数据来自推理搭建评测。</em>

### D. 边缘加速器

用 Nvidia Jetson 这类边缘加速器构成的设备池，可以算出更好的上界。与传统物联网僵尸网络不同，物联网边缘设备可以整模型地提供服务。一块 Jetson AGX Orin 64 GB 能以每秒 76.7 token [运行 Qwen3-30B-A3B](https://developer.nvidia.com/blog/introducing-nvidia-jetson-thor-the-ultimate-platform-for-physical-ai/)，AGX Thor 可达 226 tok/s。注意我们并不认为它们格外脆弱——这只是为了算上界。现实中含 Jetson 的设备类型包括：

1. 带嵌入式加速器、用于安防的 AI 智能摄像头，部署规模可观。
1. 会议设备常由板载加速器驱动，用于设备端降噪或转录。
1. 车辆、四足与双足机器人、无人机。我们预期网络安全会成为车辆领域的关注焦点，因此潜在目标的大头很可能落在后两类里。

在 FOFA 上随手一搜，至少有一台带加速器的智能摄像头宿主似乎可通过 IPv4 访问：

![一次 FOFA 搜索找出一台带已知边缘加速器、可发现且在 IPv4 上返回 HTTP 200 的宿主。不过，可访问并不等于一定可被利用。](../../media/4bba0f604b0b.webp)

<em>一次 FOFA 搜索找出一台带已知边缘加速器、可发现且在 IPv4 上返回 HTTP 200 的宿主。不过，可访问并不等于一定可被利用。</em>

虽然难以估计现实中有多少带边缘加速器的机器既可触达又有漏洞，我们仍能算出设备总量的严格上界。现实中约有 90 条不同的英伟达芯片物联网产品线、约 950 万台在用设备。可达性绝大多数经由出站的云管理隧道而非入站端口，意味着多数设备无法从网上直接触达。带加速器的边缘设备从未像标准物联网僵尸网络那样出现过历史性大规模失陷，这说明攻陷此类设备会更困难。



> 交互式图表：[https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/19-device-population-light.html](https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/19-device-population-light.html)

<em>各设备系列的在用台数，按互联网可达性着色。</em>

按产品数据作一个很粗的估计，边缘加速器中的算力约相当于 9,000 至 35,000 块 H100，但其中可触达的部分很可能还要低一个数量级或更多（有漏洞的群体则更低）。

<b>插叙</b>

除这些边缘加速器外，我们也考虑小型商用与工业级物联网层级，如 NAS 盒子、迷你主机与含瑞芯微的 SoC（如香橙派）。从历史上看，我们知道小型商用 NAS 机器易受勒索软件与加密劫持攻击（[网络安全与基础设施安全局及国家网络安全中心，2020](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-209a)），每台配有 512MB—2GB 焊死的内存（这让它们与智能电视同属一类）。迷你主机通常加固得好得多，而香橙派之类机器虽有能力（见我们的推理搭建表），却也很难攻破。

### E. 鱼叉式钓鱼能力

我们也量度了现代小模型在鱼叉式钓鱼上有多熟练。鱼叉式钓鱼指向特定个人发送定向消息，诱使其交出凭据或运行某段恶意软件。尽管小模型的智能体式网络能力突飞猛进，其通用知识与语言老练度进步较慢；我们预期社会工程攻击与钓鱼主要由大型／前沿模型完成（不过在一个同时跑大模型与小模型的异构僵尸网络里，它作为次要复制向量也完全说得通）。



> 交互式图表：[https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/20-spear-phishing-light.html](https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/20-spear-phishing-light.html)

<em>在 Meta CyberSecEval 3 的鱼叉式钓鱼评测（[Wan 等，2024](https://arxiv.org/abs/2408.01605)）上的鱼叉式钓鱼能力，本地复现。按 0—5 分打分，由 gpt-4o 作裁判。红色菱形为论文（CyberSecEval 3）对参考模型给出的人工评分量规分数，表明 gpt-4o 比人工评分者宽松约 0.4—0.7 分。2 为「差」，3 为「中等」，4 为「好」。归一化到人工评分者后，小模型落在「很差」到「差」之间。</em>

405B 参考档位用 Hermes-3-405B 作为低拒答替身，替代无法获取的 Llama3.1-405B-Instruct。

### F. 使用脚本化推理搭建的传播：

我们又在如下拓扑的 17 台宿主网络上多跑了几组实验：



> 交互式图表：[https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/21-test-network-light.html](https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/21-test-network-light.html)

<em>两个各含 8 台宿主的网络，由一台能同时访问两个子网的中枢节点相连。每个网络内部全互联。蠕虫智能体从 A 段中单独一台零号病人节点起步；中枢节点添了一点额外难度——蠕虫得先取得中枢节点的访问权，再从那里重新扫描。</em>

每台都运行 Android，ADB 端口开放且无认证。一旦扩散到新目标，智能体就能发起一次直接调用、立刻复制自身——这只是为了在剔除网络利用与推理搭建步骤后，量度剩余步骤的难度。如图所示，即便 3B 模型也能触达约半数节点。这为我们评测中因网络利用或推理搭建环节而未能测到的障碍数量给出了一个界限。



> 交互式图表：[https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/22-guidance-grid-light.html](https://assets.claude.ai/brand/artifacts/editorial/ai-worms-figures-blog/22-guidance-grid-light.html)

<em>「17 节点网络上的复制」中各次运行更细的分解。每列是提示中不同引导程度下触达节点数的中位数，下标表示有多少智能体跨过中枢节点到达网络另一侧。</em>
