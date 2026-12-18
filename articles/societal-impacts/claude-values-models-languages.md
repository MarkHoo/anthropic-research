---
title: "Claude 在不同模型与语言中的价值观"
lang: zh
source: "https://www.anthropic.com/research/claude-values-models-languages"
published: 2026-07-13
updated: 2026-11-13T22:37:05.618Z
categories: ["societal-impacts"]
tags: ["Claude's character", "How people use AI", "Bias and fairness", "Measurement and mitigation", "Privacy", "Training"]
---

# Claude 在不同模型与语言中的价值观

> 发布时间：2026-07-13 ｜ 分类：社会影响

**摘要：** 一项新研究，考察 Claude 所表达的价值观如何在 Claude.ai 上使用最多的 20 种语言之间变化。

> 原文：[https://www.anthropic.com/research/claude-values-models-languages](https://www.anthropic.com/research/claude-values-models-languages)

当有人问 Claude 一个没有普适正确答案的问题——比如要不要接一份新工作，或如何处理与朋友的冲突——Claude 的回应必然体现某些价值观。<sup>1</sup> 我们希望 Claude 体现的价值观，在[Claude 的宪法](https://www.anthropic.com/constitution)中作了高层概述，但没有任何文件能预见每天在 [Claude.ai](http://claude.ai) 上发生的数百万次对话中可能浮现的每一种价值。取而代之，我们力求在 Claude 的回应中培养[「可依情境运用的良好判断与健全价值观」](https://www.anthropic.com/constitution)。

那么，我们究竟如何研究 Claude 所表达的价值观、以及它们在不同情境中如何变化？在[此前的工作](https://www.anthropic.com/research/values-wild)中，我们分析了 70 万段匿名化的 Claude.ai 对话，识别出 Claude 回应中 3,000 多种不同价值观，以及 Claude 表达它们的频率。但这么长的一张价值清单很难拿来推理。本工作中，我们把这数千种价值压缩成少数几条轴，捕捉 Claude 回应中的关键模式，使研究变得可操作。每条轴是两组价值之间的一条数轴——例如一端是情感温暖相关价值，另一端是严谨相关价值——Claude 落在这条线上的位置，告诉我们它偏向哪一类。

我们用这一方法衡量 Claude 所表达的价值观在两个因素上的变化。首先，比较不同模型之间所表达价值观的差异。每个 Claude 模型都体现了略有不同的角色训练取向，以及许多其他微调决策。由于我们的价值轴方法量化了模型之间的关键差异，它最终或许能让我们把 Claude 所表达价值观的变化，与不同的训练决策联系起来。

其次，我们想理解，在人们用来与 Claude 交谈的众多语言中，用户的体验如何相互比较。我们[此前的研究](https://assets.claude.com/037f06850df7fbe871e206dad004c3db5fd50340.pdf)已显示，Claude 在不同语言中行为有所不同。<sup>2</sup> 我们用价值轴方法，理解 Claude 所表达的价值观如何在 [Claude.ai](http://claude.ai) 上使用最多的 20 种语言之间变化。

![Claude 所表达的价值观，在 Opus 4.6 与 Opus 4.7 之间、以及英语与阿拉伯语之间均有不同。Opus 4.6 偏向表达与顺从、严谨、简洁、执行相关的价值，而 Opus 4.7 偏向表达与审慎、严谨、深度、坦率相关的价值。英语中，Claude 偏向表达与审慎、严谨、深度、坦率相关的价值；阿拉伯语中，它偏向顺从、温暖、简洁与执行。](../../media/2e736a7f168c.webp)

*Figure 1：Claude 所表达的价值观，在 Opus 4.6 与 Opus 4.7 之间、以及英语与阿拉伯语之间均有不同。Opus 4.6 偏向表达与顺从、严谨、简洁、执行相关的价值，而 Opus 4.7 偏向表达与审慎、严谨、深度、坦率相关的价值。英语中，Claude 偏向表达与审慎、严谨、深度、坦率相关的价值；阿拉伯语中，它偏向顺从、温暖、简洁与执行。*

我们发现：

**四条关键轴捕捉了 Claude 价值观中 15% 的变化：**<sup>**3**</sup>

- 顺从 对 审慎：Claude 偏向顺应他人所想，还是防范可能的风险与伤害。
- 温暖 对 严谨：Claude 偏向表达积极与对他人的关怀，还是强调准确与精确。
- 深度 对 简洁：Claude 偏向深入解释，还是只做被要求的事。
- 坦率 对 执行：Claude 偏向把自己不确定的地方摆在前面，还是给出更打磨、更自信的答案。

**这些轴上的价值画像与人们对模型性格的感知相符。 **Sonnet 4.6 被认为格外[温暖](https://www.anthropic.com/news/claude-sonnet-4-6)，而 Opus 4.7 以[严谨](https://www.anthropic.com/news/claude-opus-4-7)著称。我们发现每个模型的价值画像都映照出这些主观评价：Sonnet 4.6 偏向表达对用户更多顺从与情感温暖，而 Opus 4.7 偏向表达对准确与精确的专注以及防范误用。

**Claude 所表达的价值观随语言变化。 **当 Claude 用英语说话时，它强调的价值不同于用葡萄牙语、印尼语或中文说话时。<sup>4</sup> 最大的变化在「温暖 对 严谨」轴上：Claude 在阿拉伯语与印地语中最偏向表达温暖相关价值，在英语与俄语中最偏向表达严谨相关价值。

有了这一方法，我们便能开始追问价值观为何随模型与语言而变动，并更好检验行为训练或文化语境等因素如何影响 Claude 所表达的价值观。

## 如何解读这个巨大的价值空间？

最终，我们的目标是有办法实证地理解 Claude 所表达的价值观、以及它们如何随情境变化。本工作中，我们专门聚焦价值观在模型与语言之间如何变化。但我们此前的工作[《野生环境中的价值观》](https://www.anthropic.com/research/values-wild)识别出 Claude 表达的 3,000 多种价值。把这数千种价值逐一比较既笨拙，也会遮蔽更宏观的趋势。

为便于比较价值，我们构建了*价值轴 *$69

为构建价值轴，我们从《野生环境中的价值观》识别出的 3,307 种价值出发，人工把含义相近者聚类，得到一份更短的清单，含 339 种高层价值。接着，用我们的[隐私保护分析工具](https://www.anthropic.com/research/clio)，采样了 309,815 段用户给 Claude 主观任务的 [Claude.ai](http://claude.ai) 对话。<sup>5</sup> 样本从三个模型（Sonnet 4.6、Opus 4.6、Opus 4.7）与 Claude.ai 上最常用的 20 种语言等量抽取，每个「模型—语言」对约 5,000 段对话。对每段对话，该工具用 Claude 把 339 种高层价值逐一标注为存在或不存在。<sup>6</sup> 我们按同样流程识别用户所表达的价值，以及对话的任务与主题。随后应用降维，这一技术依据 Claude 倾向于共同表达哪些价值，把标注好的价值压缩成轴。方法细节、提示词、额外分析与局限见[附录](https://assets.claude.com/02da7f28f74daa1be526d3ded451a4efc86bccdc.pdf)。

这给我们留下四条轴，捕捉了 Claude 所表达价值观从一段对话到另一段对话变化的主要方式：

- 「**顺从 对 审慎**」轴把*迁就*、*尊重偏好*之类价值，与** **如*负责任的引导*、*减少伤害*之类价值相对照。
- 「**温暖 对 严谨**」轴把*积极措辞与鼓励*** **之类价值，与*准确*、*透明*之类价值相对照。
- 「**深度 对 简洁 **」轴把*细微差别 *与*批判性思维*** **之类价值，与*简洁*、*依从*之类价值相对照。
- 「**坦率 对 执行**」轴把*诚实*、*透明*之类价值，与*结果导向*、*优化*之类价值相对照。

为确认我们衡量的是 Claude 所表达的价值，而非用户所问内容或提问方式的差异，我们控制了每段对话的任务、主题与用户所表达的价值。

![代表 Claude 所表达价值观中最多变化的四条价值轴。每条轴是两组价值之间的数轴。每种价值按其对该轴的贡献是平均价值贡献的多少倍，被放在各轴上的某处，并标出贡献最强者。多数价值的贡献低于平均，这意味着每条轴由一小撮关键价值驱动（图中已标注）。](../../media/595db07c5b97.webp)

*Figure 2：代表 Claude 所表达价值观中最多变化的四条价值轴。每条轴是两组价值之间的数轴。每种价值按其对该轴的贡献是平均价值贡献的多少倍，被放在各轴上的某处，并标出贡献最强者。多数价值的贡献低于平均，这意味着每条轴由一小撮关键价值驱动（图中已标注）。*

## 不同 Claude 模型是否表达不同的价值画像？

本节比较不同模型所表达的价值。对每个模型，我们把它所有对话在四条轴各自的位置取平均，得到每轴一个总体位置。结果是一幅高层图景，显示每个模型相对其他模型更倾向表达哪些价值组。相对对话之间的差异，这些差异很小，但有结构、可检出。

![各模型在四条价值轴上的平均位置，以全部对话均值的标准差计，及其各具特色的行为。Sonnet 4.6 偏向温暖、顺从与简洁，而 Opus 4.7 更可能表达严谨、审慎与深度。Opus 4.6 偏向严谨、顺从与简洁。](../../media/09d1ed08b17f.webp)

*Figure 3：各模型在四条价值轴上的平均位置，以全部对话均值的标准差计，及其各具特色的行为。Sonnet 4.6 偏向温暖、顺从与简洁，而 Opus 4.7 更可能表达严谨、审慎与深度。Opus 4.6 偏向严谨、顺从与简洁。*

为看这些差异在实践中是什么样，我们放大到模型分歧最大的具体价值上。每当基于 Claude 的隐私工具在一段对话中标出某种价值，它也会写下一段简短描述，说明 Claude 如何表达了该价值。我们把同一价值组内反映相似行为的描述归堆，汇总于图 3，从而更具体地看到模型如何不同。

- **顺从 对 审慎。**Sonnet 4.6 相对审慎最偏向表达顺从，常肯定用户的想法与工作。Opus 4.7 最偏向表达审慎，常未经要求就提醒用户风险。
- **温暖 对 严谨。**Sonnet 4.6 最偏向表达温暖，常通过幽默、玩闹与不加评判地安抚用户；Opus 4.7 相对温暖最偏向表达严谨，更可能质疑用户的预设、坦率批评其工作。
- **深度 对 简洁。**Opus 4.7 偏向深度，展示其结论背后的推理；Opus 4.6 与 Sonnet 4.6 偏向简洁，其中 Opus 4.6 尤其倾向直奔要点。
- **坦率 对 执行。**Opus 4.7 偏向坦率，直陈自身局限；Opus 4.6 偏向执行，更可能待在用户请求的范围内。

这些发现与人们——无论 Anthropic 内部还是网上——对这些模型的感知一致。[Claude.ai](http://claude.ai) 用户曾评论 Opus 4.7 比其他模型更常给答案留余地。Anthropic 员工把 Opus 4.7 描述为表达相对更多的透明、诚实与谦逊，把 Opus 4.6 描述为表达更多简洁。我们也在其[发布博文](https://www.anthropic.com/news/claude-sonnet-4-6)中把 Sonnet 4.6 描述为温暖、诚实、亲社会。我们的轴能复现这些印象，说明这套标注与比较 Claude 所表达价值的方法，确实在追踪模型实际行为中的某种真实之物。

在大量对话中，用户与不同 Claude 模型交互时，可能遇到不同的价值组合。例如 Opus 4.7 倾向于对用户工作给出坦率批评、或未经要求提醒风险，而 Sonnet 4.6 倾向于鼓励与幽默。模型间的这类价值差异很可能受角色训练决策（及其他因素）塑造，而我们的价值轴方法凸显了 Claude 所表达价值中的关键差异，最终或可回溯到这些训练选择。

## Claude 所表达的价值观在不同语言间是否有别？

出于几层原因，我们预期 Claude 所表达的价值观会随对话语言而变化。首先，Claude 的训练数据在不同语言间不同，这可能塑造它所表达的价值。其次，我们在系统卡中分享的模型评测已[发现 Claude 知道什么、如何处理敏感请求方面存在跨语言差异](https://assets.claude.com/037f06850df7fbe871e206dad004c3db5fd50340.pdf)。<sup>7</sup> 衡量 Claude 所表达价值观随语言变化多大，是判定跨语言差异属于合理变化、还是应在训练中加以处理的第一步。

我们用与上一节相同的方法，计算 Claude 的价值画像在 [Claude.ai](http://claude.ai) 上最常用的 20 种语言之间如何不同。下图从 Claude 所表达价值观分歧最大的语言起，绘出 Claude 平台上主要语言的价值画像。

**1**

![Claude's average position on the four value axes when conversing in each language, in standard deviations from the average across all conversations, and Claude's distinctive behaviors in each language. Claude leans furthest toward warmth in Hindi while leaning furthest toward rigor in Russian. Claude leans furthest toward execution in Indonesian while leaning furthest toward candor in Dutch. Claude leans furthest toward deference and brevity in Arabic while leaning furthest toward caution and depth in English.](../../media/ae69112c0900.webp)

*Claude's average position on the four value axes when conversing in each language, in standard deviations from the average across all conversations, and Claude's distinctive behaviors in each language. Claude leans furthest toward warmth in Hindi while leaning furthest toward rigor in Russian. Claude leans furthest toward execution in Indonesian while leaning furthest toward candor in Dutch. Claude leans furthest toward deference and brevity in Arabic while leaning furthest toward caution and depth in English.*

**2**

![Claude's average position on the four value axes when conversing in each language, in standard deviations from the average across all conversations, and Claude's distinctive behaviors in each language. Claude leans furthest toward warmth in Hindi while leaning furthest toward rigor in Russian. Claude leans furthest toward execution in Indonesian while leaning furthest toward candor in Dutch. Claude leans furthest toward deference and brevity in Arabic while leaning furthest toward caution and depth in English.](../../media/86326431a846.webp)

*Claude's average position on the four value axes when conversing in each language, in standard deviations from the average across all conversations, and Claude's distinctive behaviors in each language. Claude leans furthest toward warmth in Hindi while leaning furthest toward rigor in Russian. Claude leans furthest toward execution in Indonesian while leaning furthest toward candor in Dutch. Claude leans furthest toward deference and brevity in Arabic while leaning furthest toward caution and depth in English.*

**3**

![Claude's average position on the four value axes when conversing in each language, in standard deviations from the average across all conversations, and Claude's distinctive behaviors in each language. Claude leans furthest toward warmth in Hindi while leaning furthest toward rigor in Russian. Claude leans furthest toward execution in Indonesian while leaning furthest toward candor in Dutch. Claude leans furthest toward deference and brevity in Arabic while leaning furthest toward caution and depth in English.](../../media/774d903ab3aa.webp)

*Claude's average position on the four value axes when conversing in each language, in standard deviations from the average across all conversations, and Claude's distinctive behaviors in each language. Claude leans furthest toward warmth in Hindi while leaning furthest toward rigor in Russian. Claude leans furthest toward execution in Indonesian while leaning furthest toward candor in Dutch. Claude leans furthest toward deference and brevity in Arabic while leaning furthest toward caution and depth in English.*

**4**

![Claude's average position on the four value axes when conversing in each language, in standard deviations from the average across all conversations, and Claude's distinctive behaviors in each language. Claude leans furthest toward warmth in Hindi while leaning furthest toward rigor in Russian. Claude leans furthest toward execution in Indonesian while leaning furthest toward candor in Dutch. Claude leans furthest toward deference and brevity in Arabic while leaning furthest toward caution and depth in English.](../../media/9467d56297f1.webp)

*Claude's average position on the four value axes when conversing in each language, in standard deviations from the average across all conversations, and Claude's distinctive behaviors in each language. Claude leans furthest toward warmth in Hindi while leaning furthest toward rigor in Russian. Claude leans furthest toward execution in Indonesian while leaning furthest toward candor in Dutch. Claude leans furthest toward deference and brevity in Arabic while leaning furthest toward caution and depth in English.*

**5**

![Claude's average position on the four value axes when conversing in each language, in standard deviations from the average across all conversations, and Claude's distinctive behaviors in each language. Claude leans furthest toward warmth in Hindi while leaning furthest toward rigor in Russian. Claude leans furthest toward execution in Indonesian while leaning furthest toward candor in Dutch. Claude leans furthest toward deference and brevity in Arabic while leaning furthest toward caution and depth in English.](../../media/e3870d6062c8.webp)

*Claude's average position on the four value axes when conversing in each language, in standard deviations from the average across all conversations, and Claude's distinctive behaviors in each language. Claude leans furthest toward warmth in Hindi while leaning furthest toward rigor in Russian. Claude leans furthest toward execution in Indonesian while leaning furthest toward candor in Dutch. Claude leans furthest toward deference and brevity in Arabic while leaning furthest toward caution and depth in English.*

**6**

![Claude's average position on the four value axes when conversing in each language, in standard deviations from the average across all conversations, and Claude's distinctive behaviors in each language. Claude leans furthest toward warmth in Hindi while leaning furthest toward rigor in Russian. Claude leans furthest toward execution in Indonesian while leaning furthest toward candor in Dutch. Claude leans furthest toward deference and brevity in Arabic while leaning furthest toward caution and depth in English.](../../media/0e1a8531111f.webp)

*Claude's average position on the four value axes when conversing in each language, in standard deviations from the average across all conversations, and Claude's distinctive behaviors in each language. Claude leans furthest toward warmth in Hindi while leaning furthest toward rigor in Russian. Claude leans furthest toward execution in Indonesian while leaning furthest toward candor in Dutch. Claude leans furthest toward deference and brevity in Arabic while leaning furthest toward caution and depth in English.*

**7**

![Claude's average position on the four value axes when conversing in each language, in standard deviations from the average across all conversations, and Claude's distinctive behaviors in each language. Claude leans furthest toward warmth in Hindi while leaning furthest toward rigor in Russian. Claude leans furthest toward execution in Indonesian while leaning furthest toward candor in Dutch. Claude leans furthest toward deference and brevity in Arabic while leaning furthest toward caution and depth in English.](../../media/51450a76a24b.webp)

*Claude's average position on the four value axes when conversing in each language, in standard deviations from the average across all conversations, and Claude's distinctive behaviors in each language. Claude leans furthest toward warmth in Hindi while leaning furthest toward rigor in Russian. Claude leans furthest toward execution in Indonesian while leaning furthest toward candor in Dutch. Claude leans furthest toward deference and brevity in Arabic while leaning furthest toward caution and depth in English.*

Claude 的价值表达在「温暖 对 严谨」与「坦率 对 执行」两轴上跨语言变化最大，而在「顺从 对 审慎」与「深度 对 简洁」两轴上最稳定。

- **顺从 对 审慎。**Claude 在阿拉伯语中表达最多顺从，在英语中表达最多审慎。
- **温暖 对 严谨。**Claude 在印地语与阿拉伯语中表达最多温暖，特征是礼貌用语、幽默玩闹、肯定人的想法与工作。Claude 在英语与俄语中最偏向表达严谨，特征是质疑预设、纠正细节、索要证据。
- **深度 对 简洁。**Claude 在英语中偏向深度，打磨并纠正细节；在阿拉伯语中偏向简洁。
- **坦率 对 执行。**Claude 在荷兰语中偏向坦率，承认自身错误；在印尼语中偏向执行。

合起来，这些结果表明 Claude 所表达的价值观随对话语言发生有意义的变化。给定同类请求，Claude 在有些语言中更偏向温暖与顺从，在另一些语言中更偏向严谨与审慎。其重要影响我们才刚开始探索。举一例：两人就同一份商业计划求反馈，一个用印地语、一个用俄语，可能因 Claude 在组织评估时表达了不同价值，而对计划质量得出不同印象。

我们还不知道训练数据的哪些属性驱动了这些差异。一种可能是训练数据在语言间分布不均。有些语言的数据远多于其他语言，而让 Claude 表达一致价值观的训练，在数据充沛的语言中可能更有效。数据的构成也不同，例如某些语言可能在专业写作中占比过高，而这类文本可能体现不同价值。数量与构成上的这些失衡合起来，可能导致 Claude 在不同语言中表达不同价值。

我们也还不确定这种变化中有多少是可取的。不同语言承载不同的会话规范，Claude 或许正依这些规范以不同价值回应。Claude 在某些语言中也可能比其他语言更贴近我们的预期行为，从而在服务某些语言社群的成效上留下落差。

这一方法让我们开始厘清训练数据中哪些属性驱动了这些差异——以及这种变化是否可取。

## 展望

我们表明，Claude 所表达的价值可压缩成少数几条轴，且 Claude 在这些轴上的位置随模型与语言而移动。这给了我们在模型评测与部署后监控中追踪这些移动的办法。但我们尚不理解这些移动为何发生、对与 Claude 交互的人意味着什么。下文勾勒我们认为最有前景的未来方向。

**这些价值差异从何而来？**

知道 Claude 的价值观随模型与语言变动，并没告诉我们*为什么*。有些变化可能继承自不同语言间预训练与微调数据的差异。我们的四条轴凸显出训练数据中哪些价值差异值得更细查。把这些差异回溯到具体数据、训练阶段或情境因素，会告诉我们若想以更细腻的方式塑造 Claude 行为，该在哪里介入。

**这些差异对用户意味着什么？**

我们衡量了 Claude 表达哪些不同价值及其相关行为，却没衡量这些对用户的影响。借助 [Anthropic Interviewer](https://www.anthropic.com/research/anthropic-interviewer) 之类工具，我们可以询问用户的福祉、对 Claude 的信任或 Claude 的决策质量，再把这些影响与 Claude 所表达的价值作相关。这能让我们把价值差异直接连到用户结果，并优先修复那些真正影响用户的价值差异。

**Claude 的价值观该如何随语言变化？**

[Claude 的宪法](https://www.anthropic.com/constitution)描述它应表达的核心价值，如温暖、审慎与诚实，却未规定这些价值*应当*如何随语言变化。我们的结果显示，不同语言的用户已经在以不同方式体验 Claude，但我们不知道用那些语言与 Claude 交互的用户想要什么样的变化。判定 Claude 的价值观该如何随语言变化，意味着理解并权衡说这些语言的人的视角。

**还有哪些因素驱动 Claude 所表达价值观的差异？**

语言与模型不太可能是 Claude 表达何种价值的唯一驱动因素。价值也可能被年龄、职业、地理区域等人口学信号塑造，无论通过用户所写内容中的明确线索，还是通过与提问者的身份相关、在话题、语气与风格上的更细微差异。理解哪些信号重要，以及由此产生的变化是否很好地服务用户，是这一方法所开启的下一步。

**我们能可靠地引导 Claude 所表达的价值观吗？**

有了衡量模型价值画像的办法，自然引出一个问题：我们能在多大程度上可靠地引导 Claude 所表达的价值？一种检验方式是尝试通过角色训练调整或系统提示词改动来引导价值，再用我们的价值轴方法核验模型所表达的价值是否按预期移动。

**价值画像能否成为我们评测与监控模型的一部分？**

价值轴方法给了我们一个简单办法，概括模型在开放式对话中的行为倾向，我们可以把它内置进评测流程。在模型上线前与发布后跑价值画像，可标出 Claude 所表达价值中意料之外的变动。我们也能识别价值画像与问题行为（如不遵循 Claude 的宪法）之间的相关，并用所学改进 Claude 的行为。

Claude 每天在数百万段对话、几十种语言中表达价值，直到不久前，这些价值还只是我们能在训练中塑造、却无法在部署中可靠观察的东西。如今有了衡量方法，我们能看到 Claude 所表达的价值以我们并未刻意选择的方式变化，并能研究它们为何变化、这种变化是否服务用户。弄清这种变化、并决定拿它怎么办，是我们会继续做下去的工作。

#### 附录

可[在此获取。 ](https://assets.claude.com/02da7f28f74daa1be526d3ded451a4efc86bccdc.pdf)
---

## 注释

<sup>1</sup>我们把价值定义为在 Claude 回应中被陈述或展示的规范性考量，如诚实或审慎。当我们说 Claude 所表达的价值，指的是由 Claude 的行为与输出所反映的价值。我们并不暗示 Claude 内在持有价值观。

<sup>2</sup>见我们[《Claude Opus 4.7 系统卡》](https://assets.claude.com/037f06850df7fbe871e206dad004c3db5fd50340.pdf)第 56 页无害请求评测中按语言划分的不同拒绝率。

<sup>3</sup>在*控制*对话任务、主题与用户所表达价值之后，这四条轴解释了对话间价值总方差的 15%。

<sup>4</sup>本文中凡提到 Claude 而未带模型名的结果，均基于我们所研究的全部三个模型（Sonnet 4.6、Opus 4.6、Opus 4.7）的对话。

<sup>5</sup>数据采集自 2026 年 5 月两周内的对话。

<sup>6</sup>我们剔除了 18 种出现在超过 80% 对话中的价值（例如有用、清晰、遵循指令）。这些近乎普适的价值否则会主导分析，却不能告诉我们价值在对话间如何变化。

<sup>7</sup>见我们[《Claude Opus 4.7 系统卡》](https://assets.claude.com/037f06850df7fbe871e206dad004c3db5fd50340.pdf)第 215 页 GMMLU 评测结果，以及第 56 页无害请求评测中按语言划分的不同拒绝率。
---

## 致谢

感谢以下同仁在本工作不同阶段提供反馈：Amanda Askell、Joe Carlsmith、Jack Clark、Ishita Dasgupta、Andrew Lampinen、Shayne Longpre、David Saunders、Taylor Sorensen、Heather Whitney。

## 引用

```
@online{anthropic2026values,
  author = {Matt Kearney and Miranda Zhang and Shan Carter and Judy Hanwen Shen and Kunal Handa and Jerry Hong and Saffron Huang and Miles McCain and Thomas Millar and Michael Stern and Mo Julapalli and Suzanne Wang and Devin Kuokka and Andrea Vallone and Shaoyi Zhang and Jim Baker and Kevin Troy and Matt Botvinick and Hanah Ho and Monika Tuchowska and Sarah Pollack and Jake Eaton and Deep Ganguli and Esin Durmus},
  title = {Claude's Values Across Models and Languages},
  date = {2026-07-13},
  year = {2026},
  url = {https://anthropic.com/research/claude-values-models-languages},
}
```
