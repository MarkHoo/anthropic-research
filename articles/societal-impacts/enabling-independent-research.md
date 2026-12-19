---
title: "让关于「人们如何使用 Claude」的独立研究成为可能"
lang: zh
source: "https://www.anthropic.com/research/enabling-independent-research"
published: 2026-08-26
updated: 2026-11-13T17:02:43.426Z
categories: ["societal-impacts"]
tags: ["How people use AI", "Research programs", "Privacy", "Transparency", "Partnerships", "Productivity"]
---

# 让关于「人们如何使用 Claude」的独立研究成为可能

> 发布时间：2026-08-26 ｜ 分类：社会影响

**摘要：** 我们做了一项试点，向外部研究者开放聚合的、真实世界的 Claude 使用数据。本文分享高层次结果，以及运行这次试点所学到的东西。

> 原文：[https://www.anthropic.com/research/enabling-independent-research](https://www.anthropic.com/research/enabling-independent-research)

<i>今年早些时候，我们做了一项试点，向外部研究者开放聚合的、真实世界的 Claude 使用数据。三个研究组为 Anthropic Insights（我们的隐私保护分析工具）各自设计了研究；我们代他们完成数据采集，他们则自己做独立分析。本文分享这些研究的高层次结果，以及运行试点所学到的东西。我们也为未来可能与我们合作的研究者提供一份</i><i>[意向表](https://docs.google.com/forms/d/e/1FAIpQLScujFA2mJXnLhrvE7wazD7drfHlfRmfnrjhMZRpeIFW_b6I7Q/viewform?usp=sharing&amp;ouid=108982467493638405621)</i><i>。</i>

要确保向变革性 AI 的过渡顺利，就必须理解它对人与社会的影响。眼下，关于人与 AI 真实交互的数据集中在少数几家实验室手里。我们认为，若能让更多数据广泛可及——对研究者、政策制定者和公众——会是件好事。

实验室之外的研究者有两个选择：一是借用实验室发布的分析，它们反映真实使用，却往往回答的是实验室的问题而非自己的问题；二是使用公开数据集，想怎么研究都行，但这类数据偏向更随意的使用，未必反映多数人实际怎么用 AI。对于「AI 究竟如何被使用」的独立研究，两者都不够。

今年春天，我们试点了一个项目：三家外部研究机构通过 [Anthropic Insights](https://www.anthropic.com/research/clio)（原名「Clio」）——我们自家团队用来分析数百万次 Claude 对话中的使用模式的隐私保护工具——设计并运行了各自关于 Claude 使用数据的研究。我们希望未来扩大该项目，因此还对所有与第三方研究者共享的数据做了额外隐私审计，以核验隐私保护确实成立（见[附录](https://assets.claude.com/37b4cdc86d875d5bdfa7667782a2a7a4fecf1740.pdf)）。

我们相信，这是外部研究者首次就一家 AI 公司自身的使用数据开展公开的独立研究。下文讨论外部团队的发现、我们运行试点所学到的，以及在决定如何更广泛扩展该项目时正在权衡什么。我们也公开发布[各项目的聚合数据](https://huggingface.co/datasets/Anthropic/enabling-independent-research)。

## 研究者学到了什么

我们与三个研究组合作：斯坦福大学的[社会与语言技术实验室（SALT Lab）](https://cs.stanford.edu/~diyiy/group.html)、牛津大学的[人类信息处理实验室](https://humaninformationprocessing.com/)，以及评估前沿 AI 模型的非营利组织 [METR](https://metr.org/)。各组自拟研究问题，并用 Anthropic Insights 对 2026 年 4–5 月约 25 万次 Claude.ai 或 Claude Code 对话做了隐私保护分析。

我们希望外部伙伴拥有尽可能大的独立性，因此合同中的审阅权仅限于用户隐私、可能帮助他人违反使用政策的信息、Anthropic 的保密信息，以及研究准确性。除此之外，Anthropic 对发现的内容没有发言权，研究者即便得出对 Anthropic 不便的结果，也可自由发表。下面是一些早期结果。我们对这些方向感到兴奋，也对数据公开后其他人会有什么发现感到兴奋。

<b>社会与语言技术实验室</b>研究人类如何与 AI 协作。他们考察人们把哪类工作交给 AI、在完成这些工作时人类保留了哪些角色、以及人机协作在哪里断裂。他们发现：

- <b>人们交给 AI 的高风险工作比预期更多。</b>此前研究提示，人们多把问责度低的任务委派给 AI，而把后果重大的任务（即影响他人或难以撤销的工作）留给自己。但 SALT Lab 发现，超过一半的 Claude 对话涉及人们把后果重大的任务交给 AI。人们最可能在寻求专业指导、尤其法律或财务问题时，把后果重大的工作带给 Claude。
- <b>与 Claude 协作时，人们通常负责指挥与监督。</b>在近四分之三的对话中，人定方向、Claude 协助，而且人们通常会改造它的输出而非原样照用。但即便是在就想要的输出指挥 Claude，人们对 Claude 所产出内容理解多少、学到多少，也各不相同。
- <b>与 AI 协作时遇到摩擦很常见。</b>不过这种摩擦往往是有产出的。人们花时间精力去看 Claude 如何尝试一项任务、找出请求在哪里含糊或被误解、并迭代自己的指令，这会带来更好的结果——它促使人们澄清意图、打磨输出，或持续投入到问题里。

[点此](https://www.alphaxiv.org/abs/2608.human-ai-collaboration-at-scalev1)阅读他们的完整报告。

<b>人类信息处理实验室</b>正在研究人们使用 Claude 时的感受，以及这种感受与 Claude 行为的关系。其早期结果表明：

- <b>人们使用 AI 时的感受与 AI 如何表现相关联。 </b>研究者发现，人类行为与 AI 行为的模式在对话中成对出现：Claude 表现温和，与人更正面相伴随；Claude 拒绝或表示不同意，与人回怼相伴随；Claude 表现得古怪，与人在智识上更投入相伴随；而 Claude 单纯提供帮助，则与人显得满意相伴随。
- <b>人们使用 AI 时的体验，与在其余网络世界中很像。 </b>研究者发现，Claude 对话中沉浸、挫败、愉悦等状态之间的模式，与另一项关于日常上网浏览的研究中的模式高度相似，提示人们参与 AI 与参与其他数字活动的方式有相通之处。

他们的报告仍在完成中。公开后我们会在此补上链接。

<b>METR</b> 正在估算编程智能体带来的真实世界生产力增益，以及这些增益如何随模型代际变化。其对 Claude Code 对话的分析仍在进行中，但早期结果提示：

- <b>能力更强的模型可能为用户省下更多时间。</b>METR 把 Claude 对「若无 AI 该任务要花多久」的猜测，与使用不同 Claude 模型时实际花费的时长作了比较。初步发现表明，较新模型相较较旧模型带来显著提速。METR 计划随分析推进分享更多。
- <b>AI 能相当不错地估算耗时。</b>由于该分析依赖 Claude 判断一项任务要花多久，METR 把这些判断与此前一项开发者研究中的已知完成时间作了比较。Claude 的估算与开发者实际耗用时间相关。
- <b>下一步：度量 AI 在多大程度上加速研究。 </b>METR 正继续探究其研究如何能揭示 AI 把研究者的工作加快了多少，随着[AI 承担越来越多自身的开发](https://www.anthropic.com/institute/recursive-self-improvement)，这一点可能变得愈发重要。

他们的报告仍在完成中。公开后我们会在此补上链接。

## 我们团队学到了什么

在 AI 领域共享使用数据大体上史无前例，因此这次试点既是以隐私保护方式促成第三方研究，也同样是一场关于「如何运行这类项目」的实验。保护用户隐私与研究者独立性都是头等大事，两者我们都做到了。Anthropic Insights 正为此而设计——研究者从不接触原始对话，只看到经过与内部工作同样的法务与隐私审阅后的聚合输出。然而这一切让试点相对 AI 实验室惯常的研究速度显得慢，运行起来也耗费资源。这两个因素都构成有效扩展它的挑战。关于我们如何运行试点的更多细节，见[附录](https://assets.claude.com/37b4cdc86d875d5bdfa7667782a2a7a4fecf1740.pdf)。下文讨论我们所学到的，以及如何应对出现的挑战。

<b>从不同视角攻同一个问题很有价值。 </b>部分伙伴的研究问题与内部正在推进的工作重叠。例如 METR 的提案，就与我们的经济学研究「[智能体式编程与专业能力的持续回报](https://www.anthropic.com/research/claude-code-expertise)」相似。我们觉得这种重叠很有价值：它让外部研究者有机会审视相似数据、得出自己的结论。这些结论是否与我们的一致，是随着他们研究继续我们会跟进的事。我们还把 METR 介绍给我们的经济学团队，发现这种连接改善了两支研究团队的工作。

<b>内部行之有效的研究方法，需要为外部伙伴做适配。 </b>使用 Anthropic Insights 时，研究者写下诸如「这个人正在寻求哪类指导？」的问题，Claude 为研究中的每一次对话作答；答案随后被聚合成类别，研究者只看到最终类别和落入各类别的对话百分比。由于依赖 Claude 的判断，该工具对问题措辞很敏感：措辞不佳会把对话放进歪曲其实质的类别里。而由于没人能读到背后的对话，这类错误很难被抓到。

在内部，我们的应对是花数周对问题反复迭代。外部伙伴做不到这一点，因为每份数据集共享前都要重复隐私审阅，会让研究不可行。于是我们让他们在 WildChat——一个公开的人机对话数据集——上测试自己的问题，在那里他们可以拿答案与背后对话自行核对。但 WildChat 偏向随意与创造性使用，与 Claude 的流量不同，因此某些在 WildChat 上表现良好的问题，一旦用到真实 Claude 对话上就产生了误导性类别。我们通过提供关于如何解读 Anthropic Insights 输出的指引来应对（见[附录](https://assets.claude.com/37b4cdc86d875d5bdfa7667782a2a7a4fecf1740.pdf)）。今后我们正在探索如何让外部研究者更有效地预先打磨自己的问题与类别。

<b>在透明的滥用披露与不助长滥用之间保持平衡。 </b>伙伴们的 Anthropic Insights 输出里，有些类别暴露出违反我们可接受使用政策或服务条款的情形——例如有一类人在寻求关于某项被禁止活动的指导。我们认为公众应当知道平台上的滥用，因此把其中多数违规情形都公开了。例外是那些描述用户<i>如何</i>绕过防护、而非<i>他们尝试了什么</i>的类别。每项研究中受影响的类别与对话都不到 5%，且每次我们都告知研究者改动或移除了哪些簇、以及原因。作为标准做法，当 Anthropic Insights 暴露出此类违规时，我们会把聚合数据共享给 Safeguards 团队供其审阅。这对我们今后与外部研究者的合作也是重要流程。

## 展望

理解 AI 对社会的影响，这项工程大到不能只由 AI 公司承担。真正的监督需要外部研究者就真实世界使用数据提出自己的问题，并独立发表所发现的一切。

这次试点是一场实验：外部研究者能否在不损害用户隐私的前提下，就我们的平台开展独立研究？这件事比我们预想的更有挑战，我们也学到很多教训，但到目前为止答案似乎是肯定的。伙伴们做了我们自己不会想到去设计的研究，各自都告诉了我们一些关于 AI 真实世界影响的新东西。这是有希望的第一步，但要做的还多得多。

下一步是确定我们能否扩展这一项目——既包括在上述约束下能支持哪些类型的研究，也包括能同时运行多少项。我们起步放慢，是为了确保隐私、安全与研究质量。我们想衡量兴趣，并理解研究者会想研究什么。如果你是研究者，而使用 Anthropic Insights 能让你开展今天做不了的工作，请填写[这份表单](https://docs.google.com/forms/d/1PyyC-GU4Jra2WoXWcJjuFXZhM-lRxeBNnlh1tJv_2Jg/edit)。

## 附录

完整附录[见此处](https://assets.claude.com/37b4cdc86d875d5bdfa7667782a2a7a4fecf1740.pdf)。它描述我们如何运行该项目，包括如何选择三家伙伴、我们为解释项目目标与 Anthropic Insights 能力所写的研究入门材料，以及每个项目如何从提案走向研究设计再到分析。它也包含合作协议细节，其中明确写道：即便发现对 Anthropic 不便，伙伴也可自由发表。此外，我们涵盖由帝国理工学院对此数据所做的第三方隐私审计，以及我们对所有发布数据所坚持的隐私威胁模型。我们还附上关于解读伙伴们 Anthropic Insights 研究中所发布数据的指引。
---

## 致谢

另外，我们感谢 Miriam Chaum、Ishita Dasgupta、Esin Durmus、Adam Farina、Zoe Hitzig、Jerry Hong、Devin Kuokka、Hendson Lin、Maxim Massenkoff、Peter McCrory、Maryam Quasto、Nitarshan Rajkumar、Amie Rotherham、Divya Siddarth、Taylor Sorensen、Jerome Swannack、Alex Tamkin、Molly Villagra、Scott White、Charles Yang 提供的有益想法、讨论、反馈与支持。

感谢斯坦福社会与语言技术实验室的 Vishakh Padmakumar、Yijia Shao、Jennifer Wang、Diyi Yang、Dora Zhao，牛津人类信息处理实验室的 Tsvetomira Dumbalska、Hannah Rose Kirk、Christopher Summerfield，以及 METR 的 Joel Becker（现于 Anthropic）、Daniel Paleka、Parker Whitfill 参与本项目。

感谢 Zexi Yao、Bozhidar Stevanoski、Peter Romov、Euodia Dodd、Xiaoxue Yang、Nataša Krčo 完成第三方隐私审计。

## 引用

```
@online{handa2026enablingindependentresearch,
author = {Kunal Handa and Miranda Zhang and Gabriel Nicholas and Miles McCain and Ryan Heller and Saffron Huang and Thomas Millar and Suzanne Wang and Shan Carter and Mo Julapalli and Matt Kearney and Sarah Pollack and Judy Shen and Matthew Jagielski and Shaoyi Zhang and Heather Whitney and Ankur Rathi and Aisling Keenan and David Saunders and Jake Eaton and Sylvie Carr and Jack Clark and Michael Stern and Deep Ganguli},
title = {Enabling independent research on how people use Claude},
date = {2026-08-26},
year = {2026},
url = {www.anthropic.com/research/enabling-independent-research},
}

```
