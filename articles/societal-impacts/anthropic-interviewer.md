---
title: "推出 Anthropic Interviewer：1,250 位专业人士讲述他们与 AI 协作的体验"
lang: zh
source: "https://www.anthropic.com/research/anthropic-interviewer"
published: 2025-12-04
updated: 2026-10-23T20:56:20Z
categories: ["societal-impacts"]
tags: ["How people use AI", "Labor market", "Discovery", "Economic Futures", "Productivity"]
---

# 推出 Anthropic Interviewer：1,250 位专业人士讲述他们与 AI 协作的体验

> 发布时间：2025-12-04 ｜ 分类：社会影响

**摘要：** 我们推出一款新工具 Anthropic Interviewer，用于帮助理解人们对 AI 的看法。本文介绍该工具，描述其在专业人士样本上的一次测试，并讨论我们的初步发现

> 原文：[https://www.anthropic.com/research/anthropic-interviewer](https://www.anthropic.com/research/anthropic-interviewer)

*我们推出一款新工具 Anthropic Interviewer，用于帮助理解人们对 AI 的看法。在这篇研究文章中，我们介绍该工具，描述其在专业人士样本上的一次测试，并讨论我们的初步发现。我们还讨论了随着该工具的开发以及通过与创作者、科学家和教师建立合作，如今可以沿这一方向探索的后续工作。*

## 引言

如今每天都有数百万人使用 AI。作为一家开发 AI 系统的公司，我们想知道人们如何使用、为何使用，以及这对他们有何影响。部分原因是我们希望借助用户反馈开发更好的产品——但同样因为，理解人与 AI 的交互是我们这个时代重大的社会学问题之一。

我们近期设计了[一款工具](https://www.anthropic.com/research/clio)，用于在保护用户隐私的前提下研究 AI 使用模式。它使我们得以分析[横跨各经济领域](https://www.anthropic.com/economic-index)不断变化的 AI 使用模式。但该工具只让我们理解与 Claude 对话之内发生的事。对话之后呢？人们实际上如何*使用* Claude 的输出？他们对此感受如何？他们设想 AI 在自己未来扮演什么角色？如果我们想全面把握 AI 在人们生活中角色的变化，并在模型开发中以人为中心，就需要*直接询问人们*。

这样的项目需要开展数百场访谈。在这里，我们借助 AI 来完成。我们构建了一个名为 Anthropic Interviewer 的访谈工具。由 Claude 驱动，Anthropic Interviewer 以前所未有的规模自动开展细致访谈，并把结果反馈给人类研究者分析。这是理解用户诉求与需求、以及为分析 AI 的社会与经济影响收集数据迈出的新一步。

为测试 Anthropic Interviewer，我们让它对专业人士开展了 1,250 场访谈——一般劳动者（N=1,000）、科学家（N=125）与创作者（N=125）——询问他们对 AI 的看法。我们正[公开发布](https://huggingface.co/datasets/Anthropic/AnthropicInterviewer)此次初步测试的全部访谈数据（经参与者同意），供研究者探索；下文给出我们自己的分析。简言之，以下是我们发现的一些例子：

- **在我们的样本中，人们对 AI 在工作中扮演的角色持乐观态度。**所讨论的大多数话题以正面情绪为主。不过，教育融合、艺术家被替代、安全顾虑等少数话题伴随更悲观的看法。
- **一般劳动者希望保留界定其职业身份的任务，同时把例行工作委派给 AI。**他们设想的未来是例行任务被自动化，而自身角色转向监督 AI 系统。
- **创作者尽管面临同行的评判和对未来的焦虑，仍在用 AI 提升生产力。**他们既要应对创作社群中使用 AI 的直接污名，也要面对经济替代与人类创作身份被侵蚀的更深担忧。
- **科学家希望与 AI 结为伙伴，但尚不能把核心研究托付给它。**科学家一致表达了能生成假设、设计实验的 AI 的愿望。但目前，他们把实际使用限于撰写稿件或调试分析代码等其他任务。

**一般劳动者**

![The different topics people discussed in their interviews with Anthropic Interviewer. Across all three samples we studied—the general workforce, scientists, and creatives—participants expressed predominantly positive sentiments about AI’s impact on their professional activities. Certain topics did introduce pause, particularly around questions of personal control, job displacement, and autonomy. In this diagram, topics are roughly ordered from more pessimistic to more optimistic.](../../media/5e29d3c99d1d.webp)

*The different topics people discussed in their interviews with Anthropic Interviewer. Across all three samples we studied—the general workforce, scientists, and creatives—participants expressed predominantly positive sentiments about AI’s impact on their professional activities. Certain topics did introduce pause, particularly around questions of personal control, job displacement, and autonomy. In this diagram, topics are roughly ordered from more pessimistic to more optimistic.*

**创作者**

![The different topics people discussed in their interviews with Anthropic Interviewer. Across all three samples we studied—the general workforce, scientists, and creatives—participants expressed predominantly positive sentiments about AI’s impact on their professional activities. Certain topics did introduce pause, particularly around questions of personal control, job displacement, and autonomy. In this diagram, topics are roughly ordered from more pessimistic to more optimistic.](../../media/47bb1574835c.webp)

*The different topics people discussed in their interviews with Anthropic Interviewer. Across all three samples we studied—the general workforce, scientists, and creatives—participants expressed predominantly positive sentiments about AI’s impact on their professional activities. Certain topics did introduce pause, particularly around questions of personal control, job displacement, and autonomy. In this diagram, topics are roughly ordered from more pessimistic to more optimistic.*

**科学家**

![The different topics people discussed in their interviews with Anthropic Interviewer. Across all three samples we studied—the general workforce, scientists, and creatives—participants expressed predominantly positive sentiments about AI’s impact on their professional activities. Certain topics did introduce pause, particularly around questions of personal control, job displacement, and autonomy. In this diagram, topics are roughly ordered from more pessimistic to more optimistic.](../../media/dcbfc3d41d26.webp)

*The different topics people discussed in their interviews with Anthropic Interviewer. Across all three samples we studied—the general workforce, scientists, and creatives—participants expressed predominantly positive sentiments about AI’s impact on their professional activities. Certain topics did introduce pause, particularly around questions of personal control, job displacement, and autonomy. In this diagram, topics are roughly ordered from more pessimistic to more optimistic.*

**一般劳动者**

| Pessmistic | Optimistic |
|---|---|
| **Career adaptation. **Trucking dispatcher: “I'm always trying to figure out things that humans offer to the industry that can't be automated and really hone in on that aspect like the personalized human interactions. However, that is not something that I think will be necessary in the long run. I'm still trying to figure out what skills would be good to work on that AI can't ‘take over.’” | **Societal perspectives**. Office assistant: “It's a tool to me like a computer was, or a type writer was in the day—computers didn't get rid of mathematicians, they just made them able to do more and that is where I see AI going in the best possible future.” |
| **Writing independence. **Salesperson: “I hear from colleagues that they can tell when email correspondence is AI generated and they have a slightly negative regard for the sender. They feel slighted that the sender is ‘too lazy’ to send them a personal note and push it onto AI to do it.” | **Educational integration. **Special education teacher: “I am hoping that AI will be a more collaborative partner that will help me better manage my time and help me expand creatively so I can offer my students a wide variety of activities and assignments that I may not have been able to come up with on my own.” |

*一般劳动者的示例引语，按主题整理。本研究既旨在拆解乐观情绪，也旨在梳理其背后的焦虑，以更好理解 AI 实际上如何在不同职业情境中重塑工作。*

**创作者**

| Pessimistic | Optimistic |
|---|---|
| **Control boundaries. **Gamebook writer: “During these storytelling sessions, I would say that there's only the illusion of collaboration for the most part… there’s rarely a point where I’ve really felt like the AI is driving the creative decision-making.” | **Workflow automation.** Social media manager: “I’m less stressed, honestly. It has created a ton of efficiency for me so I can focus on my favorite aspects of the job (filming and editing)”. |
| **Writer displacement. **Creative fiction writer: “A novel written by AI might have a great plot and be technically brilliant. But it won’t have the deeper nuances that only a human can weave throughout the story.” | **Music production. **Music producer: “Sometimes, when it comes time to add lyrics, I’ll ask ChatGPT or Claude for lists of interesting word pairings. Just getting a long list to try out over the instrumental often leads to finding a hook or at least a seed for a song idea.” |

*创作者的示例引语，按主题整理。*

**科学家**

| Pessimistic | Optimistic |
|---|---|
| **Security concerns. **Medical scientist: “Our confidence in AI just isn’t high enough at the moment to trust it with our data. We’re also a commercial entity so there’s a bit of concern over confidentially with data that we might share with an AI system.” | **Research assistance. **Molecular biologist: “If AI could integrate and normalize all this data in a single repository, it could be a very exciting thing for biological discovery. You could see how expression dynamics change across cell models, tissue types, disease states, and more.” |
| **Content verification. **Economist:** **“What I would really like from an AI would be the ability to accurately grab information, summarise it and use it to write the core of a funding application. AI generally writes well; the problem now is that I just can’t rely on it not hallucinating, or to put it bluntly, lying.” | **Code development. **Food scientist:** “**Honestly I wouldn’t have known how to help my student with her code if something was off without AI tools.” |

*科学家的示例引语，按主题整理。*

## 方法

此次初步测试探究劳动者如何把 AI 融入职业实践，以及他们对其在未来所扮演角色的感受。我们开展访谈以产出质性数据，并辅以问卷的量化数据，参与者在问卷中回答有关其行为与职业背景的问题。我们还让[另一款 AI 分析工具](https://www.anthropic.com/research/clio)阅读访谈逐字稿，把非结构化数据中浮现的 总体性主题聚类——例如统计在访谈中提及某一特定话题或表达某一特定观点的参与者比例。

### 参与者

我们用 Anthropic Interviewer 对 1,250 位专业人士开展了访谈。我们设想该工具面向一般[Claude.ai](http://claude.ai)用户进行访谈，但此次初步测试中，我们寻求跨越多种职业的参与者，并通过众包工作平台招募（所有参与者的主业均非众包工作）。

其中 1,000 位参与者从一般职业样本中招募（即未按特定岗位挑选参与者）。该组中最大的子群来自教育教学（17%）、计算机与数学类职业（16%），以及艺术、设计、娱乐与媒体（14%）。

我们还招募了两个各 125 人的专门样本。第一个来自创作类职业：以作家与作者为主（占样本 48%），以及视觉艺术家（21%），另有较小规模的电影人、设计师、音乐人与手工艺者。第二个来自科学领域，包括物理学家（9%）、化学家（9%）、化学工程师（7%）与数据科学家（6%），并覆盖 50 多个其他不同科学学科。

我们选择增设这两个专门子群，是因为它们代表的职业领域中 AI 的角色仍存争议且快速演变。我们假设创作者与科学家会呈现不同的 AI 采用模式与职业关切。

所有参与者均提供了知情同意，允许我们为研究目的分析其访谈数据并公开发布逐字稿。

### Anthropic Interviewer 如何工作

Anthropic Interviewer 分三个阶段运行：规划、访谈与分析。下文依次介绍各阶段。

![Anthropic Interviewer 流程的三个阶段。](../../media/d5e9fa7c9d79.webp)

*Anthropic Interviewer 流程的三个阶段。*

#### 规划

在这一阶段，Anthropic Interviewer 会生成一份访谈提纲，使其能在数百乃至数千场访谈中始终聚焦同一组总体研究问题，同时又有足够弹性容纳个别访谈中可能出现的偏离与枝节。

我们开发了一个系统提示——即关于 AI 模型应如何工作的一组总体指令——用以赋予 Anthropic Interviewer 其方法论。就在这里，我们写入了针对各样本的假设，以及制定访谈计划的最佳实践（后者与我们的用户研究团队合作确立）。

系统提示就位后，Anthropic Interviewer 利用其对研究目标（见下文）的了解生成具体问题与预设的对话流程。随后有一个复核阶段，由人类研究者与 Anthropic Interviewer 协作做出必要修改以定稿。

#### 访谈

随后 Anthropic Interviewer 依其访谈计划开展实时、自适应的访谈。在这一阶段，我们加入系统提示，指导 Anthropic Interviewer 如何运用访谈最佳实践。

由 Anthropic Interviewer 开展的访谈出现在 Claude.ai 上，每位参与者约持续 10 至 15 分钟。

![访谈在 [claude.ai)(http://claude.ai) 上类似这样的界面中进行（上图为现已向用户上线的模块）。](../../media/4594e5faaf81.webp)

*访谈在 [claude.ai](http://claude.ai) 上类似这样的界面中进行（上图为现已向用户上线的模块）。*

#### 分析

访谈完成后，人类研究者与 Anthropic Interviewer 协作分析逐字稿。Anthropic Interviewer 的分析步骤以最初的访谈计划为输入，输出对研究问题的回答并附上例证引语。在这一阶段，我们还使用[自动化 AI 分析工具](https://www.anthropic.com/research/clio)识别浮现的主题，并量化其在参与者中的普遍程度。

### 研究目标

如上所述，Anthropic Interviewer 通过系统提示获知研究目标，并以此方式开展访谈以回应这些目标。需注意，在此次初步研究中，我们的主要意图是对 Anthropic Interviewer 做一次实操测试；不过下列目标仍提供了有趣的数据，我们在下文中加以分析。

以下是各子样本的主要研究目标：

- **一般劳动者。**“理解个体如何把 AI 工具融入职业工作流，探究使用模式、任务偏好与交互风格，以洞察职场情境中人与 AI 关系的演变。”
- **创作者。**“理解创作类专业人士目前如何把 AI 融入创作流程、他们对 AI 影响自身工作的体验，以及他们对 AI 与人类创造力未来关系的愿景。”
- **科学家。**“理解 AI 系统如何融入科学家的日常研究工作流，考察其当前使用模式、感知价值、信任水平，以及科学流程不同阶段中采用的障碍。”

## 结果

下文讨论我们在访谈中的发现，并给出问卷与主题分析的量化数据。

### AI 对一般劳动者的影响

总体上，我们一般专业人士样本中的成员把 AI 描述为对自身生产力的提升。问卷中，86% 的专业人士表示 AI 为他们节省时间，65% 表示对 AI 在工作中扮演的角色感到满意。

浮现的一个主题是职场动态如何影响 AI 的采用。69% 的专业人士提到在工作中使用 AI 工具可能带来的社会污名——一位事实核查员告诉 Anthropic Interviewer：“最近有位同事说他们讨厌 AI，我什么也没说。我不告诉任何人我的工作方式，因为我知道很多人对 AI 是什么感受。”

41% 的受访者表示对自己的工作有安全感、相信人类技能不可替代，而 55% 对 AI 影响其未来表达焦虑。表达焦虑的群体中，25% 说他们为 AI 使用划定了边界（例如一位教育工作者始终坚持亲自编写教案），另有 25% 调整了自己的职场角色，承担额外职责或转向更专门化的任务。

使用 AI 的方式差异很大。一位数据质量经理刻意选择学习而非自动化：“我试着把它当学一门外语——只用翻译 app 不会教给你任何东西，但有个能回答问题、按你需求量身调整的导师，就真的很有帮助。”一位营销人员采取灵活策略：“我在努力多元化的同时保持一个强势的细分定位。”一位口译员已在准备彻底离开这个行业：“我相信 AI 最终会取代大多数口译员……所以我已在准备转行，可能会去拿个文凭、进入另一个行当。”值得注意的是，只有 8% 的专业人士表达焦虑却没有任何明确的应对计划。

**教育与图书馆**

![Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—surfaced during interviews with professionals in the general workforce from six major occupational categories from the O*NET database. Each axis represents one emotion, with distance from the center indicating the percentage of interviews in which participants expressed that emotion; points farther from the center reflect higher prevalence. We analyzed these emotions across the six most prominent occupational categories in our sample.](../../media/905a502bdbd7.webp)

*Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—surfaced during interviews with professionals in the general workforce from six major occupational categories from the O*NET database. Each axis represents one emotion, with distance from the center indicating the percentage of interviews in which participants expressed that emotion; points farther from the center reflect higher prevalence. We analyzed these emotions across the six most prominent occupational categories in our sample.*

**计算机与数学**

![Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—surfaced during interviews with professionals in the general workforce from six major occupational categories from the O*NET database. Each axis represents one emotion, with distance from the center indicating the percentage of interviews in which participants expressed that emotion; points farther from the center reflect higher prevalence. We analyzed these emotions across the six most prominent occupational categories in our sample.](../../media/0f0b1ab883fc.webp)

*Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—surfaced during interviews with professionals in the general workforce from six major occupational categories from the O*NET database. Each axis represents one emotion, with distance from the center indicating the percentage of interviews in which participants expressed that emotion; points farther from the center reflect higher prevalence. We analyzed these emotions across the six most prominent occupational categories in our sample.*

**艺术、设计与媒体**

![Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—surfaced during interviews with professionals in the general workforce from six major occupational categories from the O*NET database. Each axis represents one emotion, with distance from the center indicating the percentage of interviews in which participants expressed that emotion; points farther from the center reflect higher prevalence. We analyzed these emotions across the six most prominent occupational categories in our sample.](../../media/5d5fd2d6bb4b.webp)

*Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—surfaced during interviews with professionals in the general workforce from six major occupational categories from the O*NET database. Each axis represents one emotion, with distance from the center indicating the percentage of interviews in which participants expressed that emotion; points farther from the center reflect higher prevalence. We analyzed these emotions across the six most prominent occupational categories in our sample.*

**商业与金融**

![Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—surfaced during interviews with professionals in the general workforce from six major occupational categories from the O*NET database. Each axis represents one emotion, with distance from the center indicating the percentage of interviews in which participants expressed that emotion; points farther from the center reflect higher prevalence. We analyzed these emotions across the six most prominent occupational categories in our sample.](../../media/acc348af957f.webp)

*Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—surfaced during interviews with professionals in the general workforce from six major occupational categories from the O*NET database. Each axis represents one emotion, with distance from the center indicating the percentage of interviews in which participants expressed that emotion; points farther from the center reflect higher prevalence. We analyzed these emotions across the six most prominent occupational categories in our sample.*

**办公室与行政**

![Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—surfaced during interviews with professionals in the general workforce from six major occupational categories from the O*NET database. Each axis represents one emotion, with distance from the center indicating the percentage of interviews in which participants expressed that emotion; points farther from the center reflect higher prevalence. We analyzed these emotions across the six most prominent occupational categories in our sample.](../../media/97b878a5f851.webp)

*Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—surfaced during interviews with professionals in the general workforce from six major occupational categories from the O*NET database. Each axis represents one emotion, with distance from the center indicating the percentage of interviews in which participants expressed that emotion; points farther from the center reflect higher prevalence. We analyzed these emotions across the six most prominent occupational categories in our sample.*

**销售**

![Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—surfaced during interviews with professionals in the general workforce from six major occupational categories from the O*NET database. Each axis represents one emotion, with distance from the center indicating the percentage of interviews in which participants expressed that emotion; points farther from the center reflect higher prevalence. We analyzed these emotions across the six most prominent occupational categories in our sample.](../../media/e7864e917a2d.webp)

*Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—surfaced during interviews with professionals in the general workforce from six major occupational categories from the O*NET database. Each axis represents one emotion, with distance from the center indicating the percentage of interviews in which participants expressed that emotion; points farther from the center reflect higher prevalence. We analyzed these emotions across the six most prominent occupational categories in our sample.*

我们还对专业人士访谈中展现的不同情绪强度作了分类（见上图）。不同职业呈现出高度一致、以高满意度为特征的情绪画像。不过，满意度同时伴随挫败感，说明专业人士既觉得 AI 有用，也遇到显著的落地难题。

### 增强与自动化

![专业人士向 Anthropic Interviewer 自述的增强与自动化比例，与 Anthropic 经济指数中观测到的 Claude 实际使用对比。专业人士把自己的 AI 使用描述为 65% 增强、35% 自动化，而实际 Claude 对话显示 47% 增强、49% 自动化。经济指数百分比加总不为 100%，因为部分交互未被归类。](../../media/c26117949c84.webp)

*专业人士向 Anthropic Interviewer 自述的增强与自动化比例，与 Anthropic 经济指数中观测到的 Claude 实际使用对比。专业人士把自己的 AI 使用描述为 65% 增强、35% 自动化，而实际 Claude 对话显示 47% 增强、49% 自动化。经济指数百分比加总不为 100%，因为部分交互未被归类。*

在[此前一项分析](https://arxiv.org/pdf/2503.04761)中，我们把 AI 用途分为*增强*（AI 与用户协作完成任务）或*自动化*（AI 直接执行任务）。在 Anthropic Interviewer 数据中，65% 的参与者把 AI 的主要角色描述为增强型，35% 描述为自动化型。值得注意的是，这与我们对人们如何使用 Claude 的[最新分析](https://www.anthropic.com/research/economic-index-geography)不同，后者显示的比例要均衡得多：47% 的任务涉及增强，49% 为自动化。对这一差异有多种可能解释：

- Anthropic Interviewer 研究的受访者与我们此前研究中的用户可能存在样本差异；
- 人们在 Claude 上的对话可能*看起来*比实际更偏自动化——用户或许会在对话结束后再润色或改写 Claude 的输出；
- 参与者可能针对不同任务使用不同的 AI 服务商；
- 自述的交互风格可能与真实使用情况存在偏差；
- 专业人士对自己 AI 使用的协作性认知，可能高于其 Claude 对话模式所显示的程度。

专业人士设想的是一个增强与自动化并存的未来——例行行政任务被自动化，同时保留人类监督。48% 的受访者考虑把职业转向以管理和监督 AI 系统为主、而非直接从事技术工作的岗位。

> ……如果我用 AI 并借它提升技能，它能在行政事务上替我省下大量时间，让我腾出空来和人待在一起。

一位牧师说：“……如果我用 AI 并借它提升技能，它能在行政事务上替我省下大量时间，让我腾出空来和人待在一起”。他们还强调“良好边界”的重要，以及避免变得“如此依赖 AI，以至于没有[它]就活不下去、或做不了我被召唤去做的事”。

一位传播专业人士说：“我相信我工作的大头总有一天会被 AI 接手。我想我的角色最终会围绕提示、监督、训练和质量控制模型，而不是自己实际干活”。目前在工作中被禁止使用 AI 的专业人士——例如部分律师、会计与医疗工作者——预期未来政策会变化，使他们能自动化许多任务。

### AI 对创作类职业的影响

我们的创作类专业人士样本同样报告 AI 让他们更高效。97% 表示 AI 为他们节省时间，68% 表示它提升了作品质量。一位小说家解释说“我觉得自己能写得更快，因为查资料没那么令人生畏了”，而一位网络内容撰稿人说他们“从每天能产出 2,000 词打磨过的专业内容，变成远超 5,000 词”。一位摄影师提到 AI 如何处理例行修图任务——把交付周期从“12 周缩短到约 3 周”——使他们得以“有意识地做些以前可能漏掉、或没时间做的编辑与微调”。

与一般样本类似，70% 的创作者提到要设法应对围绕 AI 使用的同行评判。一位地图艺术家说：“我不希望我的品牌和商业形象与 AI 以及围绕它的污名绑得这么紧。”

> 配音的某些细分领域已因 AI 兴起而基本消失。

经济焦虑贯穿创作者的访谈。一位配音演员说：“配音的某些细分领域已因 AI 兴起而基本消失，比如工业配音。”一位作曲者担忧某些平台可能“把 AI 技术与自家曲库结合，[用来]无限量生成新音乐”，让市场充斥人类音乐的廉价替代品。另一位艺术家表达了类似担忧：“现实点说，我担心自己得一直用生成式 AI，甚至开始卖生成内容，才能跟得上市场、维持生计。”一位创意总监说：“我完全明白，我之所得即另一位创作者之所失。那个我以前每天得付 2,000 美元的产品摄影师，现在接不到我的活了。”（注意 Claude 不生成图像、视频或音乐——因此参与者表达的焦虑针对的是 AI 整体，而非特指 Claude）。

全部 125 位参与者都提到希望保有对创作产出的掌控。然而这条边界在实践中并不稳固：许多参与者承认存在由 AI 主导创作决策的时刻。一位艺术家坦言：“概念有相当一部分是 AI 在驱动；我只是试着引导它……60% AI，40% 我的想法”。一位音乐人说：“我不太愿意承认，但用这个的时候，插件掌握着大部分控制权。”

**作家**

![Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—reported during interviews with creative professionals. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent creative disciplines in our sample.](../../media/5967660fd4a8.webp)

*Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—reported during interviews with creative professionals. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent creative disciplines in our sample.*

**视觉艺术家**

![Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—reported during interviews with creative professionals. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent creative disciplines in our sample.](../../media/d6747036ecd6.webp)

*Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—reported during interviews with creative professionals. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent creative disciplines in our sample.*

**手工艺者**

![Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—reported during interviews with creative professionals. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent creative disciplines in our sample.](../../media/c38dcd8f2276.webp)

*Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—reported during interviews with creative professionals. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent creative disciplines in our sample.*

**设计师**

![Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—reported during interviews with creative professionals. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent creative disciplines in our sample.](../../media/a1f7f2546e9c.webp)

*Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—reported during interviews with creative professionals. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent creative disciplines in our sample.*

**电影人**

![Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—reported during interviews with creative professionals. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent creative disciplines in our sample.](../../media/539d15bb8046.webp)

*Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—reported during interviews with creative professionals. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent creative disciplines in our sample.*

**游戏开发者**

![Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—reported during interviews with creative professionals. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent creative disciplines in our sample.](../../media/2d8489478b96.webp)

*Intensity of the top six emotions—hope, worry, satisfaction, frustration, relief, and trust—reported during interviews with creative professionals. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent creative disciplines in our sample.*

如上图所示，各学科呈现出不同的情绪画像：游戏开发者与视觉艺术家报告高满意度，却反常地伴随偏高的担忧。设计师呈相反模式，以挫败感为主、满意度明显偏低。所有学科中信任度始终偏低，说明对 AI 给创作工作带来的长期影响存在共同的不确定。满意度与担忧之间的张力，或许凸显了创作类专业人士的处境：一边拥抱 AI 工具，一边纠结于人类创造力的未来。情绪谱系上的广泛分散印证了不同创作职业以极不相同的情绪透镜经历 AI 融合。

### AI 对科学工作的影响

我们对化学、物理、生物与计算领域研究者的访谈发现，在许多情形下 AI 尚无法处理其研究的核心环节，如假设生成与实验。科学家主要报告把 AI 用于文献综述、编程与写作等其他任务。[包括 Anthropic 在内](https://www.anthropic.com/news/claude-for-life-sciences)的 AI 公司正在努力改进工具与能力，这正是其中一个方向。

信任与可靠性顾虑是 79% 访谈中的首要障碍；当前 AI 系统的技术局限出现在 27% 的访谈中。一位信息安全研究者指出：“如果我得逐条复核、确认 [AI] 智能体给我的每个细节以确保没有错误，那一开始让智能体做这活的意义也就没了。”一位数学家呼应了这种挫败：“等我花时间验证完 AI 的输出，基本上耗的时间一样[多]。”一位化学工程师提到对谄媚的担忧，解释说：“AI 往往迎合[用户]的感受，并随他们提问措辞而改变答案。这种不一致让我对 AI 的回答存疑。”

**化学家**

![Intensity of the top six emotions—hope, satisfaction, frustration, worry, doubt, and trust—reported during interviews with scientists. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent scientific disciplines in our sample.](../../media/5f92938b1339.webp)

*Intensity of the top six emotions—hope, satisfaction, frustration, worry, doubt, and trust—reported during interviews with scientists. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent scientific disciplines in our sample.*

**物理学家**

![Intensity of the top six emotions—hope, satisfaction, frustration, worry, doubt, and trust—reported during interviews with scientists. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent scientific disciplines in our sample.](../../media/2f7d4e4c79ed.webp)

*Intensity of the top six emotions—hope, satisfaction, frustration, worry, doubt, and trust—reported during interviews with scientists. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent scientific disciplines in our sample.*

**化学工程师**

![Intensity of the top six emotions—hope, satisfaction, frustration, worry, doubt, and trust—reported during interviews with scientists. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent scientific disciplines in our sample.](../../media/f7cd17f2b3b8.webp)

*Intensity of the top six emotions—hope, satisfaction, frustration, worry, doubt, and trust—reported during interviews with scientists. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent scientific disciplines in our sample.*

**数据科学家**

![Intensity of the top six emotions—hope, satisfaction, frustration, worry, doubt, and trust—reported during interviews with scientists. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent scientific disciplines in our sample.](../../media/b7c0b4b242ba.webp)

*Intensity of the top six emotions—hope, satisfaction, frustration, worry, doubt, and trust—reported during interviews with scientists. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent scientific disciplines in our sample.*

**机械工程师**

![Intensity of the top six emotions—hope, satisfaction, frustration, worry, doubt, and trust—reported during interviews with scientists. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent scientific disciplines in our sample.](../../media/55f75de7d409.webp)

*Intensity of the top six emotions—hope, satisfaction, frustration, worry, doubt, and trust—reported during interviews with scientists. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent scientific disciplines in our sample.*

**天文学家**

![Intensity of the top six emotions—hope, satisfaction, frustration, worry, doubt, and trust—reported during interviews with scientists. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent scientific disciplines in our sample.](../../media/057186124d6d.webp)

*Intensity of the top six emotions—hope, satisfaction, frustration, worry, doubt, and trust—reported during interviews with scientists. The axis denotes the percentage of interviews in which the participant expressed the given emotion. We analyzed these emotions across the six most prominent scientific disciplines in our sample.*

多数科学领域报告高满意度，但挫败感模式各异：物理学家与数据科学家挫败感更高，而化学与机械工程师挫败感极低。这可能反映计算型与实验型领域在把 AI 融入核心研究工作流时尝试方式的差异：工作需与现实世界互动的科学家，或许尚未尝试把 AI 用于核心科学实验。所有领域的信任度都相对偏低，表明无论学科，可靠性顾虑普遍存在。与对 AI 影响表达高度担忧的创作者不同，科学家显示的担忧水平相对较低。这与其对 AI 完成假设生成与实验任务能力所述的挫败感相吻合。

总体而言，科学家并不担心 AI 导致岗位替代。有人指出难以数字化的隐性知识，一位微生物学家解释：“我做过一株细菌，得在细胞长到特定颜色时启动各个步骤。颜色的差别必须亲眼见过才能理解，[操作说明]很少会写下来。”另一些人强调研究决策本质上属人的性质，一位生物工程师说：“实验与研究……本质上由我定”，并指出“研究流程中某些部分不幸就是与 AI 不兼容，尽管它们恰是最方便自动化的部分，比如跑实验”。

外部约束也构成 AI 替代的障碍——在涉密环境工作的研究者指出“有很多‘该做与不该做’，还得先落实大量面向安全的流程，机构才可能允许我们使用智能体框架，甚至大语言模型”。一位资源有限的机械工程师解释说，尽管“AI 善于想出实验设计”，但现实中“我的研究大多有预算／时间／样本限制，所以‘理想’设计并不总是可行”。不过，合规约束、对技能萎缩的顾虑与成本障碍各自在不到 10% 的访谈中被提及。

> 我很想要一个能让人觉得是有价值研究伙伴的 AI……能带来新东西的那种。

91% 的科学家表达了在研究中获得更多 AI 协助的愿望，即便他们觉得当今产品尚不合用。约三分之一设想主要是写作任务上的协助，但多数人希望覆盖研究的全流程：评议实验设计、访问科学数据库、运行分析。一种普遍愿望是能产出新科学想法的 AI。一位医学科学家说：“我希望 AI 能……帮助生成或支持假设，或寻找对人类并非一目了然的新交互／关系”。另一位表达了同样的想法：“我很想要一个能让人觉得是有价值研究伙伴的 AI……能带来新东西的那种。”

## 展望

此次初步测试表明，Anthropic Interviewer 在规模化上有前景——我们得以对各类专业人士开展 1,250 场访谈，了解他们对工作中 AI 的感受。用传统“人工”访谈方法做这么大规模的参与者研究，本会既昂贵又耗时。

但 Anthropic Interviewer 的意义不止于方法论：它从根本上改变了我们就 AI 在社会中的角色能够提出并回答哪些问题，也改变了任何主题的访谈如何能在这一新规模上开展。我们用 Anthropic Interviewer 开展有意义的大规模研究，才刚刚起步。此前，我们只能洞察人们在聊天窗口内如何使用 Claude。我们不知道人们使用 AI 时*感受*如何、*希望改变*与这项技术交互的什么，以及他们如何*设想 AI 未来的角色*在自己生活中。

这次初步调查的发现，在我们经济指数工作之外，为理解人们如何在职场使用 AI 提供了新的洞察。我们正把这些初步发现分享给[经济顾问委员会](https://www.anthropic.com/news/introducing-the-anthropic-economic-advisory-council)与[高等教育顾问委员会](https://www.anthropic.com/news/anthropic-higher-education-initiatives)讨论。** **随着研究继续，我们将公开分享试点结果，以及这些发现如何影响我们的后续工作。

Anthropic Interviewer 是我们在 AI 模型开发的讨论中以人的声音为中心所迈出的最新一步——这一方向始于我们的[集体宪法式 AI](https://www.anthropic.com/research/collective-constitutional-ai-aligning-a-language-model-with-public-input)工作，它收集公众观点以塑造 Claude 的行为。这些对话既能帮助我们改进 Claude 本身的品格与训练流程，也能为 Anthropic 倡导和采纳的未来政策提供依据。以下是我们为探索与特定社群合作、从而借助其专长开发 AI 而采取的一些实际步骤：

- **创作者。**我们正支持展览、工作坊与活动的开发，以理解 AI 如何增强创造力。我们与包括[LAS Art Foundation](https://www.las-art.foundation/programme/pierre-huyghe)、[森美术馆](https://www.mori.art.museum/jp/index.html)与[泰特](https://www.tate.org.uk/whats-on/tate-modern/electric-dreams)在内的领先文化机构，以及[Rhizome](https://rhizome.org/events/rhizome-presents-vibe-shift/)、[Socratica](https://www.socratica.info/)等创作社群建立了合作。此外，我们正与热门创作工具背后的公司协作，探索 Claude 如何通过[模型上下文协议](https://www.anthropic.com/news/model-context-protocol)增强创作者的工作。
- **科学家。**我们正与[AI for Science 项目受资助者](https://www.anthropic.com/news/ai-for-science-program)合作，理解 AI 如何最好地服务他们的研究。借助 Anthropic Interviewer，我们收集科学家对 AI 的观点及对该项目的期望（我们也会用保护隐私的分析工具评估其 Claude 对话是否与这些期望一致）。结合量化与质性数据，将帮助我们既为科学家改进 Claude，也衡量资助项目的影响。
- **教师。**我们[近期与](https://www.aft.org/press-release/aft-launch-national-academy-ai-instruction-microsoft-openai-anthropic-and-united)美国教师联合会（AFT）合作，在 AI 能力日益增强的时代重塑教师培训。该项目旨在为 400,000 名教师提供 AI 教育支持，并把他们的视角引入 AI 系统开发。此外，我们预览了 Anthropic Interviewer 关于 AI 如何改变 Anthropic 内部软件工程的部分发现。分享关于我们自身职场转型的质性故事，让我们发现软件工程师与教师之间有诸多共通之处，把大家聚到同一张桌上，共同头脑风暴我们真正想要的、由 AI 引发的工作转型是什么样子。

借助 Anthropic Interviewer，我们可以开展为具体政策提供依据的定向研究、让不同社群参与 AI 对话的参与式研究，以及追踪人与 AI 关系演变的定期研究。

### 参与其中

我们正继续用 Anthropic Interviewer 更好理解人们如何设想 AI 在自身生活与工作中的角色。为此，我们启动一次公开试点访谈，探究是哪些经历、价值与需求驱动着人们对 AI 未来自身生活中角色的愿景。

**愿意分享你的看法吗？**你可以在[此链接](http://claude.ai/interviewer)参加一场 10 至 15 分钟的访谈，参与本研究。我们计划把该研究的匿名洞察作为社会影响研究的一部分加以分析，并发布一份基于这些数据的洞察报告。有关本研究的更多信息，请参阅下方常见问题。

## 结论与局限

我们对 1,250 位专业人士的访谈显示，一支正在主动与 AI 协商自身关系的劳动者队伍。参与者普遍保留对其职业身份核心的任务，同时把例行工作委派出去以换取生产力收益。创作者尽管面临同行污名与经济焦虑，仍拥抱 AI 的效率；科学家则对把哪些研究任务托付给 AI 保持选择态度。

我们开展这项研究，是为了理解 AI 对人们生活在聊天窗口之外的影响。与所有质性分析一样，我们对这些访谈的解读反映了我们选择提出的问题，以及我们在数据中寻找的模式。通过公开这一大规模访谈逐字稿数据集，我们希望推进对人与 AI 关系如何演变的共同理解。而通过大规模部署 Anthropic Interviewer，我们能在人们使用 AI 的体验与我们开发 AI 的方式之间建立反馈闭环——目标是构建反映公众观点与需求的 AI 系统。

### 局限

我们初次使用 Anthropic Interviewer 有若干重要局限，影响结论的适用范围与可推广性。我们的发现应被解读为 AI 影响工作的早期信号，而非关于其对职业实践与身份长期影响的定论。

- *选择偏差。*由于参与者通过众包工作平台招募，其经历可能与一般劳动者显著不同，使回答偏向对该主题更正面或更有经验的观点。
- *要求特征。*参与者知道自己正被一个 AI 系统就其 AI 使用情况访谈，这可能改变他们参与的意愿，或使其回答不同于面对人类访谈时的回答。
- *静态分析。*我们捕捉到的是专业人士当前 AI 使用与态度的快照，但凭这些数据无法追踪这些关系如何随时间演变，也无法追踪最初的热情会否随长期使用而改变。
- *情绪分析。*由于 Anthropic Interview 仅支持文字，读不到语气、面部表情或肢体语言，它可能漏掉影响受访者表述含义的情绪线索。
- *自述与客观测量。*我们在上文指出，参与者对其 AI 使用的描述可能与实际做法不同（[智能手机使用](https://www.sciencedirect.com/science/article/pii/S277250302300021X)已被发现[存在这种情形](https://www.sciencedirect.com/science/article/pii/S2451958824002021)）。这可能源于社会赞许偏差、记忆不完美，或围绕 AI 披露不断演变的职场规范。
  - 事实上，与真实使用数据相比，我们的访谈数据揭示出关键出入。感知与实践之间的这一落差强化了自述固有的模糊性：例如，访谈回答可能捕捉的是理想化的使用或社会赞许效应。理解这些出入，对解读此类研究的发现至关重要。
- *研究者解读。*与所有质性研究一样，我们的分析反映了研究者自身的兴趣与视角。尽管我们用系统方法识别模式，不同研究者可能强调这些访谈的不同侧面，或得出不同结论。
- *全球可推广性*。我们的样本主要反映以西方为基地的劳动者，而对 AI 的文化态度、职场动态与职业身份在全球情境中很可能差异显著。
- *非实验性研究。*尽管许多参与者报告生产力提升与质量改善，我们无法确定 AI 使用是否直接*导致*这些结果，也无法确定其他因素在多大程度上有所贡献。

## 贡献与致谢

Kunal Handa 领导项目、设计并原型化 Anthropic Interviewer、执行问卷、访谈与数据分析、绘制图表并撰写博文。Michael Stern 领导 Anthropic Interviewer 在[Claude.ai](http://claude.ai)内的实现、管理项目时间线并全程提供反馈。Saffron Huang 领导 Anthropic Interviewer 的公开试点。Jerry Hong 领导 Anthropic Interviewer 的视觉设计并参与技术图表。Esin Durmus 参与实验设计并提供关键反馈。Miles McCain 共同领导 Anthropic Interviewer 原型底层技术基础设施的实现。Grace Yun、AJ Alt 与 Thomas Millar 在[Claude.ai](http://claude.ai)内实现 Anthropic Interviewer，并提供公开试点所需的技术基础设施。Alex Tamkin 对项目早期迭代提供关键反馈。Jane Leibrock 参与 Anthropic Interviewer 的全部方法论。Stuart Ritchie 参与博文的框架与写作。Deep Ganguli 提供重要的研究指导、反馈与组织支持。全体作者全程提供细致指导与反馈。

此外，我们感谢 Sally Aldous、Drew Bent、Shan Carter、Jack Clark、Miriam Chaum、Jake Eaton、Matt Galivan、Savina Hawkins、Sarah Heck、Hanah Ho、Mo Julapalli、** **Matthew Kearney、Mike Krieger、Chelsea Larsson、Joel Lewenstein、Jennifer Martinez、Wes Mitchell、Jared Mueller、Christopher Nulty、Adam Pearce、Sarah Pollack、Ankur Rathi、Drew Roper、David Saunders、Kevin Troy、Molly Villagra、Brett Wittmershaus 与 Casey Yamaguma 提供的有益想法、讨论、反馈与支持。我们也感谢 Matthew Conlen、Deb Roy 与 Diyi Yang 的评论、讨论与反馈。

## 附录

### 参与者对 Anthropic Interviewer 的体验

访谈结束后，我们就访谈体验对参与者做了问卷。我们询问：（1）*你对这次对话有多满意？*，（2）*这次对话在多大程度上捕捉到了你对{该领域}的想法？*（两者均为 1–7 李克特量表），以及（3）*你会向他人推荐这种访谈形式吗？*（是／否）。

我们发现参与者对 Anthropic Interviewer 极为正面。97.6% 的参与者把满意度评为 5 分及以上，49.6% 给出最高分。类似地，96.96% 认为对话很好地捕捉了自己的想法（5–7 分）。99.12% 的参与者表示会向他人推荐这种访谈形式。

## 分享你的看法：常见问题

**1. 我们如何参与这项研究？**

从今天起，如果你是在两周前之前注册的 Claude.ai 免费版、专业版或旗舰版订阅用户，可能会在 Claude.ai 中看到一个邀请你参与的弹窗。你可以在此访问：[https://claude.ai/interviewer](https://claude.ai/interviewer)。研究将开放一周。

**2. 这项研究会问我什么？**

我们会用 Anthropic Interviewer 询问你对 AI 在你生活中角色的愿景、是哪些经历、价值与需求塑造了它，以及什么可能促成或阻碍这一愿景。

**3. 你们会如何使用数据？**

我们会把本研究的洞察作为社会影响研究的一部分加以分析、发表发现，并以反映所学内容的方式改进模型与服务。通过本研究收集的数据将被视为反馈，并依我们的[隐私政策](https://www.anthropic.com/legal/privacy)处理。我们也可能在已发表的发现中收录匿名回答。[**了解更多。**](https://privacy.claude.com/en/articles/12996960-how-does-anthropic-interviewer-collect-and-use-my-data)

**4. 为什么我在 ****[Claude.ai](http://claude.ai)****中看不到 Anthropic Interviewer 的邀请？**

该访谈仅向注册满 2 周以上的现有[Claude.ai](http://claude.ai)免费版、专业版与旗舰版用户开放。

*如有疑问，请通过我们 **[帮助中心](https://links.email.claude.com/s/c/cGkT1SXSNgcdo1m1Jg5ubLKEl9K6sdfmpEYqg1hKZUyGgcl4dwPfeO18GyKSSqXjh6VJYoL1jUZK6AD2BWJz4p6OxoEug7KO9W2Yl7UuTqBou7dHkuDUR9lSrGIwoWBHBu-wkEktomJDbUAT2u8a6E6foGoE2H3RIurvO9epWQ7AJsKe_0FNVxLk4ygbQL3j7y1jjTEiC2qM5p0y1YCjCVAFED8I6wYqldfi9BKBYq993W-nOs45JbAMQkT6sZUFTHhEwJTV__gENvsItJqLkEOWFL9lrz48UJTC33i6n3SqYgI6stnpAsjLF66P_qtdOX888L-0h2qzKpxlrtGvrvuqEtl5pLNkPQUulHsITd7MyVL3tf-Ubi3dJVc1h9rB7v04z5j16n5-Kbp-iwCpz3RIbNot86fAZNPdfMqyBxFRDZlAUH-iEQ7h8wY1x6k8mnegW7y77GhLsqTJiZxqIi9o511wHl1Ltu-XLpeOVd80/ql5MQfX8py3XUgI4Usb8PWvj6gyGGxly/16)**右下角的消息图标联系我们。*
---

## 致谢

此外，我们感谢 Sally Aldous、Drew Bent、Shan Carter、Jack Clark、Miriam Chaum、Jake Eaton、Matt Galivan、Savina Hawkins、Sarah Heck、Hanah Ho、Mo Julapalli、** **Matthew Kearney、Mike Krieger、Chelsea Larsson、Joel Lewenstein、Jennifer Martinez、Wes Mitchell、Jared Mueller、Christopher Nulty、Adam Pearce、Sarah Pollack、Ankur Rathi、Drew Roper、David Saunders、Kevin Troy、Molly Villagra、Brett Wittmershaus 与 Casey Yamaguma 提供的有益想法、讨论、反馈与支持。我们也感谢 Matthew Conlen、Deb Roy 与 Diyi Yang 的评论、讨论与反馈。

## 引用

```
@online{handa2025interviewer,
author = {Kunal Handa and Michael Stern and Saffron Huang and Jerry Hong and Esin Durmus and Miles McCain and Grace Yun and AJ Alt and Thomas Millar and Alex Tamkin and Jane Leibrock and Stuart Ritchie and Deep Ganguli},
title = {Introducing Anthropic Interviewer: What 1,250 professionals told us about working with AI},
date = {2025-12-04},
year = {2025},
url = {https://anthropic.com/research/anthropic-interviewer},
}
```
