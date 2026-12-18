---
title: "机器人能完成哪些工作？"
lang: zh
source: "https://www.anthropic.com/research/what-work-can-robots-do"
published: 2026-09-30
updated: 2026-11-13T17:02:43.430Z
categories: ["economics"]
tags: ["Robotics", "Labor market", "Economic Futures", "Measurement and mitigation"]
---

# 机器人能完成哪些工作？

> 发布时间：2026-09-30 ｜ 分类：经济学

**摘要：** 我们建立了一个指数，用于衡量当今机器人完成美国工作任务的能力。机器人已经能够完成四分之三的体力任务，但大多只能在有限的环境中操作，而在仅0.3%的任务上才具有成本竞争力。

> 原文：[https://www.anthropic.com/research/what-work-can-robots-do](https://www.anthropic.com/research/what-work-can-robots-do)

## **主要发现**

- 我们提出了一种基于机器人当今完成工作任务能力的机器人暴露指数。
- 我们定义的机器人是能够感知和行动的自主物理机器，它们可以在美国完成四分之三的体力任务，占工作时间的34%，但大多只在有限环境中进行。接触机器人的工人更可能是男性、教育程度较低且工资较低。例如，驾驶和仓库工作高度依赖现有机器人；而护理和一般维修工作则不是，因为当前机器人即使在严格控制的环境中也几乎无法完成这些工作。
- 总体而言，大约80%的工作任务在工作时间上涉及机器人或大型语言模型。机器人可以完成大型语言模型无法完成的任务。其余未被机器人替代的工作则具有高度人际互动性，或者需要身体技能，而现代机器人不具备这些能力。
- 虽然机器人今天可以完成大多数体力工作，但它们的成本远高于人类劳动力。只有0.3%的工作任务使得机器人具有成本竞争力。如果机器人价格按照过去趋势下降，需要40年才能使这一比例达到10%。除了价格因素外，能力、偏好和法规等因素也进一步阻碍了机器人自动化。
- 在过去的50年里，更依赖机器人的工作岗位的工资和就业率下降幅度比其他岗位更大。同时，受机器人影响的岗位数量也在增加：每年，机器人能够完成约2%的以前无法完成的体力工作。

## **引言**

大型语言模型的进步使得自动化大量工作成为可能。但许多工作属于体力劳动。人工智能对经济的影响部分取决于机器人技术。¹

预测机器人发展的速度很困难，但今天列举其能力，我们认为可以为我们提供对未来几年的洞察。我们开发了一种衡量岗位受机器人影响的指标，使用Claude来评估当前机器人执行工作任务的水平。当机器人在更不受控制的环境中能完成更多任务时，该岗位就更容易受到影响。当机器人能以比人类工人更低的成本完成相同任务时，其成本竞争力就强。

我们发现，在美国，机器人已经能够执行74%的体力劳动任务，占工作时间的34%。机器人与大型语言模型共同影响了除五分之一之外的所有就业领域。

但我们也发现了采用的重大障碍: 大多数机器人需要高度结构化的环境，并且在0.3% 的工作中与人相比具有成本竞争力。如果机器人价格跟随过去的趋势下降，那么这一份额将需要40年才能达到10% %。成本之后，主要障碍是能力，例如解开电线所需的灵活性。人类的偏好和规定进一步限制了机器人在很大一部分任务中的采用。

我们的核心观点是，当机器人能够立即完成工作时，就业机会更有可能受到影响。对50年的历史数据进行回测验证了这一观点：从1977年到现在，那些更容易受到现有机器人影响的职业在后来几十年中经历了工资和就业下降。

如果以过去为指导，出租车司机和仓库包装工将比护士和机械师更快地看到变化。我们预计，在今天机器人站稳脚跟的地方，体力劳动将首先实现自动化。

## **今天的与未来的机器人**

如今大多数机器人在如工厂这样的受控环境中运行。机器人通常需要被编程以与物理世界互动，而人类则能够适应其工作环境。这一直是实现商业可行机器人发展的主要障碍。² 但人工智能帮助机器人理解和响应周围环境，使得仓库机器人和自动驾驶汽车能够与人类一起工作。³

许多观察人士预计人工智能将迅速提升机器人的能力。⁴ 尽管对机器人的投资仍约占美国设备投资总量的1%，但商业调查表明美国机器人的应用可能在三年内几乎翻倍。⁵ 企业正在投入数十亿美元来开发具备人类身体能力的智能机器人。⁶

很难准确预测这些努力将如何影响就业和生产力。根据当前机器人任务覆盖范围的职业排名，可以推测影响将首先出现在哪些领域。机器人应首先影响那些它们已经能够完成的工作，而不是那些仅通过新技术才能完成的工作，在某些情况下还需考虑相关法规的影响。当前的能力是具体且可测量的，而对未来能力的预测则取决于哪些技术会取得成功。⁷ 仍在开发阶段的机器人支持我们关注当前的应用情况：企业正在汽车工厂和仓库中测试人形机器人，这些地方是机器人已经普遍存在的结构化环境。⁸

## **测量暴露程度**

我们的分析使用了O*NET的数据，该数据库包含约900种职业，以及约19,000项工作任务的描述。我们识别出一些物理性工作任务，认为没有机器人就无法实现自动化。为此，我们利用Claude对任务描述进行评分，评分标准涵盖物理、认知和人际工作要求。任务“挖掘沟渠”属于物理性工作；而“教授舞蹈课程”也属于物理性工作，尽管它也需要认知和人际技能。虽然打字员使用手来“使用加法机或计算器计算并验证报告表、请购单或账单上的总数”，但这一任务并不被计入。附录A提供了详细内容，附录F则列出了我们的提示词。

我们针对任务级别的机器人应用程度评估问题是：如今的机器人能否完成该任务，如果可以的话，又需要在什么情况下才能做到？我们所说的机器人指的是能够感知并执行动作的自主物理机器，这包括扫描车辆以调整喷头的汽车清洗机，但不包括完全由外科医生控制的远程操作手术机器。¹⁰我们通过机器人执行任务所需的工作环境类型来衡量其应用程度。¹¹

具体来说，我们将任务分为四层，通过机器人可以执行每个任务来增加曝光率:

- E0：机器人无法执行任务。
- E1：机器人可以在专门设计的机器人工作环境中执行任务，比如工厂装配线。
- E2：机器人可以在类似物流仓库这样的结构化人类工作场所中执行任务。
- E3: 机器人可以在非结构化环境中执行任务，例如城市道路。

图1也显示了这个标准。

![**图1：任务机器人暴露评估标准 **被认定为物理任务的作业任务将依据此机器人暴露评估标准进行评分。例如，如果仓库中有能够完成该任务的仓库机器人，则从仓库卸货任务将被评定为E2等级。](../../media/c956f5d3d7a1.webp)

***图1：任务机器人暴露评估标准
**被认定为物理任务的作业任务将依据此机器人暴露评估标准进行评分。例如，如果仓库中有能够完成该任务的仓库机器人，则从仓库卸货任务将被评定为E2等级。*

我们认为环境控制是衡量近期自动化风险的一个良好指标。由于机器人难以适应不可预测的环境，大多数部署的机器人都在设计好的环境中工作，比如装配线上用于喷漆汽车的场景。虽然这些困难在过去曾导致物理自动化放缓，但由人工智能驱动的机器人可以更好地适应其环境。¹²

为了确定暴露程度，我们指示Claude搜索与每个任务相关的特定机器人，并评估它们的能力及操作环境，同时直接引用来源。我们询问机器人是否能够在该任务典型工作环境的不同版本中执行任务，这些环境或多或少具有结构性。让机器人完成如洗碗机装载这样的看似简单的任务需要许多复杂的身体技能，因此只有被证明有效的机器人能力才被计入。机器人还必须能够像人类一样很好地完成任务，这涉及到可靠性、错误率和速度等因素。

例如，在2010年代初，自动驾驶汽车无法在真实的道路上“驾驶出租车或私人车辆运送乘客”。但它们确实在为测试而建造的模拟城镇中行驶，这是迈向当前自动驾驶汽车的一步。¹⁴ 当时的评估标准会将运送乘客的行为评为E1级别（机器人在专门设计的机器人工作环境中能够完成任务），而今天的评级则为E3级别（在非结构化环境中）。¹⁵

这个评分标准需要大量判断。O*NET的任务描述通常较为简略，省略了人类容易但机器人难以理解的细节。¹⁶为了更具体地描述工作，我们收集了当前任务执行的详细示例以及这些任务的出现频率。然后，Claude通过网络搜索对这些示例进行评分，以评估机器人的能力。引用的来源必须显示机器人的应用、商业销售或演示情况，如果我们忽略基于演示的评分，结果则相似。任务暴露程度由多数规则确定：即机器人至少能完成任务一半示例的最不结构化环境，按时间加权计算。¹⁷

考虑“挖沟”任务。我们首先让Claude提供示例，说明如今工人如何执行这项任务以及频率如何。例如，Claude估计有25%的时间需要“在开阔地挖掘线性沟渠”；另外20%的时间则需要“手动仔细挖掘埋藏的管道、流线、电缆和导管”。这些活动需要不同的身体能力，如导航和力量（挖掘线性沟渠）与精细动作灵活性及感知能力（手动挖掘管道）不同。

Claude将第一个示例评定为暴露等级E3，因为存在一种控制系统可以将液压挖掘机改造为能够自主挖掘沟渠。¹⁸ 如今的机器人无法仔细挖掘埋藏的管道，因此第二个示例在E0等级下未被评估。更多“挖沟”示例更类似于手动挖掘，而非线性沟渠挖掘，因此我们在评分中未将这项任务纳入。

图2给出了任务评级的示例，以及来自我们的暴露提示的每个暴露层的更完整描述，以及为支持每个评级而引用的机器人。我们还计算了每个层次中物理任务的份额: 在这里和整个过程中，每个任务都由完成任务的工人数量以及他们花费的工作时间所占的比例加权，这是我们用Claude估算的。

![**图2：示例任务暴露评分** 机器人暴露水平如我们用于评估Claude的暴露情况的提示所描述。对于被归类为物理任务的7,594种工作任务进行评分。在第二列中，物理任务根据职业中每项任务所花费的时间比例（由Claude估算）以及该职业的就业情况（BLS，2025年）来分配权重。例如，RelayRx机器人在医院内运送药品。医院是结构化的人类工作场所，因此“将药物或药品供应品送到患者、护理站或手术室”这一任务被评定为E2等级。按工作时间计算，E2等级的任务占物理任务的22%。](../../media/85c4c9c2fc80.webp)

***图2：示例任务暴露评分**
机器人暴露水平如我们用于评估Claude的暴露情况的提示所描述。对于被归类为物理任务的7,594种工作任务进行评分。在第二列中，物理任务根据职业中每项任务所花费的时间比例（由Claude估算）以及该职业的就业情况（BLS，2025年）来分配权重。例如，RelayRx机器人在医院内运送药品。医院是结构化的人类工作场所，因此“将药物或药品供应品送到患者、护理站或手术室”这一任务被评定为E2等级。按工作时间计算，E2等级的任务占物理任务的22%。*

机器人无法完成的任务（E0）占实际任务时间的大约四分之一。这些任务需要机器人难以具备的体力技能，例如“使用涂抹器或刷子对头发进行漂白、染色或上色”所需的精细动作灵活性，以及“搭建地面以上的结构用的脚手架或梯子”所需的力量、平衡和移动能力。

在专门设计的环境中，机器人可以完成一半的实际任务，但在更广泛的环境中则无法做到（E1）。食品准备机器人可以在传送带上包装即食食品，而配备人工智能的新型号能够适应不同的食材、份量和托盘，因此“根据患者的饮食要求组装餐盘”这一任务被评定为E1等级。

另有22%的体力劳动可在结构化的人类工作场所由机器人完成（E2）。例如，医院配送机器人“可将药品或医疗耗材送至患者、护理站或手术室”。目前，机器人在非结构化环境中仅能完成2%的体力任务（E3）。这些通常涉及驾驶，由自动驾驶汽车、拖拉机及其他车辆完成。²⁰

我们的配套数据发布中包含了Claude对所有评估任务的推理过程及引用的来源。例如，Claude将“在平面、垂直或上方位置焊接部件”这一任务评定为E1等级，并引用了一篇关于人工智能驱动机器人焊机的文章：“Path Robotics表示其两个焊接设备能够自主焊接钢件，并已部署在美国和加拿大的制造工厂中。”²¹

我们为工作定义了一个机器人暴露指数，该指数以0-3的等级平均了工作的任务暴露评分。这个指数随着被暴露的任务比例以及这些任务中机器人的能力提升而上升，且任务权重根据估计的工作时间确定。

一个理想的暴露指数能够完美预测未来几年的机器人自动化情况。由于我们无法预知未来，我们试图利用关于工作和任务描述的历史数据来验证我们的指标。我们从1977年开始对几年内的机器人暴露程度进行评分，并将暴露程度与工资和就业变化联系起来。当某个工作更容易受到机器人影响时，即使考虑到行业趋势和其他潜在混杂因素，其工资和就业在后续几十年里也会下降。附录B中详细列出的这些结果让我们对我们的指标能够预测未来的工作中断有一定的信心。

## **机器人能做什么工作？**

图3总结了美国经济中所有工作任务中的机器人暴露情况，根据职业和该职业的就业情况，按每个任务所花费的时间的估计比例对任务进行加权。认知与人际互动类工作占总工作时间的54%。剩余的46%的任务是体力劳动。作为所有任务的一部分，今天的机器人无法完成12% 左右 (E0)，23% 机器人可以在特殊构建的环境中完成 (E1)，10% 在结构化的人类工作场所 (E2)，1% 在非结构化环境中 (E3)。在某些情况下，可以由机器人计算任何暴露水平，体力劳动的74% 或所有工作的34%。

![**图3：机器人作业任务与机器人使用时间的关系** 所有作业任务均被包含在内。任务的权重取决于某个职业在每项任务上花费的时间比例以及该职业的就业情况。对于被认定为体力劳动的任务，会进行机器人使用时间的评估。例如，23%的工人时间用于机器人可以在专用环境中完成的任务。按类别划分的示例任务包括：教授课程、设计系统（认知与人际关系方面）；拘留人员、提供急救服务（E0）；分发药物、组装电子设备（E1）；清洁地面、搬运仓库货物（E2）；管理田间灌溉、空中检查财产以及驾驶，这些任务由机器人在非结构化环境中完成（E3）。就业数据来自BLS（2025年数据），我们使用Claude来估算职业在任务上的时间投入。](../../media/8d349124875f.webp)

***图3：机器人作业任务与机器人使用时间的关系**
所有作业任务均被包含在内。任务的权重取决于某个职业在每项任务上花费的时间比例以及该职业的就业情况。对于被认定为体力劳动的任务，会进行机器人使用时间的评估。例如，23%的工人时间用于机器人可以在专用环境中完成的任务。按类别划分的示例任务包括：教授课程、设计系统（认知与人际关系方面）；拘留人员、提供急救服务（E0）；分发药物、组装电子设备（E1）；清洁地面、搬运仓库货物（E2）；管理田间灌溉、空中检查财产以及驾驶，这些任务由机器人在非结构化环境中完成（E3）。就业数据来自BLS（2025年数据），我们使用Claude来估算职业在任务上的时间投入。*

机器人可以在经济的许多领域执行物理任务。自主移动仓库机器人会前往装载区及拖车内部。它们利用吸盘抓取包裹，并将它们装载到移动输送带上。由于这些机器人能够在有组织的人类工作场所中移动，许多仓储任务被评定为E2等级，例如“手动或使用卡车、拖拉机或其他设备将货物、库存或其他材料移动至存储或生产区域、装载区、运输车辆、船舶或集装箱”。导航和搬运技术的进步使得这类机器人在物流和运输领域变得常见。

图4展示了根据我们的机器人暴露指数排名的前10种最暴露的职业。在这10种职业中，有9种是车辆操作员。被提及从事驾驶工作的机器人包括自动驾驶汽车、拖拉机、卡车和铺路机。出租车司机拥有最高的暴露指数，为2.2。由于驾驶占大部分工作内容，他们的平均任务在工作时间上的暴露指数为E3，而诸如“清洁汽车内部和外部”等辅助任务虽然可由机器人完成，但需要在更有序的环境中进行，而非在开放道路上。自动驾驶汽车尚未大规模取代驾驶工作，但其能力表明这些工作比其他工作更容易被自动化取代。

![**图4：最热门的职业** 曝光程度从0（没有任务可由机器人完成）到3（在非结构化环境中所有任务均可由机器人完成）。职业曝光度平均了任务曝光度，按每个任务所花费的时间进行加权。每个职业下列出了高度曝光的任务以及能够执行该任务的机器人。显示的是10个曝光度最高的职业，这些职业至少有20,000个工作岗位。例如， shuttle司机和司机的平均任务曝光度得分为3分中的2.0分。Claude指出Waymo自动驾驶车辆可以执行其中的一些任务。BLS（2025年）的就业数据有时会合并多个O*NET职业名称；我们将其就业人数平均分配，如回收和再利用工人一样。我们使用Claude来估算任务时间要求。](../../media/d038623832be.webp)

***图4：最热门的职业**
曝光程度从0（没有任务可由机器人完成）到3（在非结构化环境中所有任务均可由机器人完成）。职业曝光度平均了任务曝光度，按每个任务所花费的时间进行加权。每个职业下列出了高度曝光的任务以及能够执行该任务的机器人。显示的是10个曝光度最高的职业，这些职业至少有20,000个工作岗位。例如， shuttle司机和司机的平均任务曝光度得分为3分中的2.0分。Claude指出Waymo自动驾驶车辆可以执行其中的一些任务。BLS（2025年）的就业数据有时会合并多个O*NET职业名称；我们将其就业人数平均分配，如回收和再利用工人一样。我们使用Claude来估算任务时间要求。*

职业可以涵盖多种工作环境。在美国，机器人可能仅能在某些环境中运行，而国外的机器人则有时能覆盖所有环境。例如，库存员和订单填充员在零售店和仓库中负责“将新商品或转交的商品摆放在货架、架位、箱子和托盘上”的任务。在美国的仓库中，带有触摸传感器的AI驱动机器人负责拣选和存放商品。在美国零售业中，移动机器人会扫描空置的货架，但必须提醒人类进行补货。日本便利店中的机器人可以自行补充冰箱商品。由于库存员机器人需要将物品靠近它们，这项任务被评定为E1等级。我们估计，库存员有70%的时间用于此类E1等级的任务，另外16%的时间用于E2等级的任务。总体来看，他们在机器人暴露指数上的得分为1.0。

如果许多工作任务处于中等暴露程度，或者一些耗时最多的任务处于高暴露程度，那么人工岗位就可能被机器人取代。以完成石膏板工作的工人为例，其暴露指数为1.6；而负责回收和再利用工作的工人则负责分类回收物，其暴露指数为1.7。

锥度的任务分为未曝光和高度曝光。建造内墙的工人使用纸带和称为泥浆的糊状物来抚平干墙板上的接缝，接缝和螺钉。泥浆和胶带是杂乱的材料，因此机器人无法执行 “将纸带压在接头上，以将胶带嵌入密封化合物中并密封接头” 的任务。在第一个胶带涂层干燥后，工人 “施加额外的涂层以填充孔并使表面光滑。” 此任务的等级为E3: 自动干墙机器人使用AI扫描墙壁，喷涂额外的密封剂涂层，并在干燥后对墙壁进行打磨。总体而言，到工作时间为止，41% 的tapers任务都暴露在E3上，而机器人则无法执行其他26%。

相比之下，对于回收和再利用工人来说，机器人可以在E2级别的工作时间内完成超过四分之三的任务。他们只有8%的工作时间不受暴露影响。例如，具备计算机视觉和吸盘抓握装置的机器人可以执行“将金属、玻璃、木材、纸张或塑料等材料分类放入适当的回收容器”的任务。这些机器人替代了从输送带取回回收物的工人，因此这类任务及其他任务均被评定为E2级别。

机器人在特定任务上具有高度能力，而对于回收工人而言，暴露范围更广，但机器人的适应性较低。对于回收工人来说，杂乱的任务可能会阻碍自动化进程。也有可能较大的回收设施早期就采用机器人，而较小的设施则稍后才引入。无论如何，如果机器人得到广泛应用，这两种职业都可能发生变化。

## **暴露工作的特征**

确定了我们的风险敞口度量后，我们现在来思考这种风险敞口对劳动力市场可能意味着什么。

图5比较了机器人暴露指数处于最高五分位数的工人与未暴露于机器人的工人，后者占约20%的工作岗位。2020-2024年美国社区调查的数据表明，高度暴露于机器人的工人女性比例低20个百分点，西班牙裔比例高16个百分点。这些工人拥有学士学位或更高学历的概率低55个百分点，每小时收入低约30美元，失业率则高出两倍以上。³¹

劳工统计局编制的职业需求统计数据显示，接触机器人的工作更有可能需要承担重物、在极端高温或有害污染物附近工作。这种暴露模式在许多方面与大型语言模型的情况截然不同。³²

![**图5：机器人暴露程度下的职业特征*** *那些暴露在最高水平的机器人环境中的工人属于机器人暴露指数前五分之一群体；未暴露的工人完全没有暴露，约占职业总数的约20%。人口统计、教育背景和劳动力市场数据来自2020-2024年美国社区调查，工会成员资格和执照情况除外。工会成员资格数据来自Hirsch等人（2026年）为2020-2024年当前人口调查编制的统计数据。执照信息来自2025年BLS职业需求调查，物理需求和工作环境变量也是如此（对于某些职业，这些数据来自2023年调查）。统计数据已按就业人数加权。](../../media/42dcba92f391.webp)

***图5：机器人暴露程度下的职业特征***
*那些暴露在最高水平的机器人环境中的工人属于机器人暴露指数前五分之一群体；未暴露的工人完全没有暴露，约占职业总数的约20%。人口统计、教育背景和劳动力市场数据来自2020-2024年美国社区调查，工会成员资格和执照情况除外。工会成员资格数据来自Hirsch等人（2026年）为2020-2024年当前人口调查编制的统计数据。执照信息来自2025年BLS职业需求调查，物理需求和工作环境变量也是如此（对于某些职业，这些数据来自2023年调查）。统计数据已按就业人数加权。*

## **机器人和大语言模型的暴露情况**

接下来我们分析机器人是否扩大了职业中断风险，而不仅仅是来自大语言模型的风险。参考Eloundou等人（2024年）和Massenkoff与McCrory（2026年）的研究，我们比较了两种职业暴露指标：

- LLM应用率：那些可以通过使用LLM将所需时间减少一半的工作任务比例（我们在[之前的研究中称为理论能力）](https://www.anthropic.com/research/labor-market-impacts)。
- LLM与机器人应用率：被LLM或机器人应用于的工作任务比例，取每个任务中LLM应用率和E1+机器人应用率中的较高值。

机器人与LLM应用率指标衡量的是不同的概念，但两者都表明技术能够完成特定任务的大部分工作。虽然在实际工作中整合LLM和机器人可能会带来新的挑战或实现新的能力，但这些指标提供了基于当前能力的就业应用初步洞察。

图6绘制了仅对llm (蓝色) 以及llm和机器人 (橙色) 的工作暴露，按广泛的职业类别分组。机器人比LLMs单独暴露更多不同种类的工作。虽然只有不到15% 的运输和移动任务仅暴露于LLMs，但这些任务中约有90% 暴露于机器人。同样，机器人将办公室和管理支持工作的曝光率提高到近100% %，这些工作主要涉及计算机工作和轻物理任务。总体而言，大约一半的工作仅暴露于llm，但在考虑机器人时，这一数量上升到81%。

![**图6：不同职业群体的LLM和机器人暴露情况** LLM暴露率是指Eloundou等人（2024年）中被评定为暴露的任务比例（正值𝛽）。职业群体对LLM和机器人的暴露包括那些被评定为E1或更高等级的机器人暴露任务。职业群体采用两位数的SOC代码表示，其权重根据任务时间占比和就业情况确定。例如，在保护服务职业中，31%的工作任务受到LLM的影响，而61%的任务同时受到LLM和机器人的影响。就业数据来自BLS（2025年）。我们使用Claude来估算任务时间占比。](../../media/d03a19ff8149.webp)

***图6：不同职业群体的LLM和机器人暴露情况**
LLM暴露率是指Eloundou等人（2024年）中被评定为暴露的任务比例（正值𝛽）。职业群体对LLM和机器人的暴露包括那些被评定为E1或更高等级的机器人暴露任务。职业群体采用两位数的SOC代码表示，其权重根据任务时间占比和就业情况确定。例如，在保护服务职业中，31%的工作任务受到LLM的影响，而61%的任务同时受到LLM和机器人的影响。就业数据来自BLS（2025年）。我们使用Claude来估算任务时间占比。*

目前，大型语言模型和机器人无法完成哪些工作？以个人护理与服务行业为例，大约40%的工作任务需要与人直接互动。对于这些工作来说，面对大型语言模型和机器人都难以处理的面对面社交互动和身体接触非常重要。这个例子表明，高度人际互动的工作，或需要精细操作的工作，可能不太容易受到短期自动化技术的冲击。安装与维修、医疗支持以及社区与社会服务等职业群体也符合这一模式，其面临的风险相对较低。虽然目前大型语言模型和机器人无法执行这些任务，但总体而言，没有任何职业群体的风险低于40%。随着技术的进步，未来可能会出现新的自动化形式。

未被暴露的任务也有助于说明哪些工作难以实现自动化。我们将具有相似文本的未暴露任务描述进行分组，并让Claude对这些任务进行描述（附录C.1）。目前未被大型语言模型或机器人处理的任务往往涉及手动操作和面对面交流，并且有时还受到规范约束。医疗任务通常包含这些特征，例如“向患者给药并监测患者的反应或副作用”。

在附录C.2中，我们研究了哪些障碍最可能阻碍物理任务的自动化。我们询问Claude，如果这些障碍得不到解决，如今哪些障碍会阻碍机器人完成大部分物理任务，无论这些任务是否公开。我们将这些障碍分为四类：能力限制、人类偏好、监管因素和成本。对于受能力限制的任务，我们让Claude选出在操作、规划与推理、移动与力量以及感知方面最重要的缺失技能。

我们发现能力与成本是机器人普及的最大障碍。大约70%的实体任务因能力限制而无法实现自动化。操控能力尤为关键：除非机器人能更好地触摸和处理物体，否则一半的实体任务无法大规模实现自动化。规划与推理能力的不足，而AI似乎最有可能改善这些方面，使得8%的实体任务无法实现机器人自动化。对于几乎所有任务而言，成本也需要下降。

我们的估计表明，今天的法规不允许机器人执行14% 物理任务。监管对医疗保健、防护服务和教育方面的任务很重要，但对食品准备、清洁、生产、建筑、维修和材料搬运方面的任务就不那么重要了，这些工作约占体力劳动的一半。人类的偏好阻碍了机器人完成四分之一的任务。这可能是因为人们不信任机器人 (“给孩子穿衣服和换尿布”)，或者因为他们重视社交互动 (“迎接客人，护送他们到座位上，并向他们提供菜单和酒单”)。

如果机器人能力发展迅速，这些结果意味着什么？大约30%的物理任务受到偏好或法规的限制。如果机器人能够具备能力且成本合理，那么大部分物理工作将面临挑战，尽管其余部分可能成为拖慢整体生产力提升的薄弱环节。能力发展的不平衡也可能减缓采用速度，因为如果机器人变得更智能，却仍无法处理像人类一样的物体。不过，更好的机器人也可以减少对自动化的抵触情绪，例如通过消除安全担忧来降低阻力。接下来我们讨论机器人的成本，这是这些估计中最常见的障碍。

## **机器人成本与应用情况**

尽管机器人如今能够完成大多数体力工作，但让它们这样做可能并不经济。使用昂贵硬件制造的机器人不像软件或大语言模型那样容易复制和分发。与评估能力而非成本的大语言模型指标相比，区分那些需要使用成本竞争力强的机器人来完成的任务尤为重要。³⁴

对于每一个被暴露的任务，我们根据任务暴露指标中提到的特定机器人，估算机器人执行该任务的年度成本。我们提示Claude通过网络搜索以及每个任务所提到的机器人列表来估算成本。自动化E1级别的任务可能需要重新设计工作场所以适应机器人，而执行E3级别任务的机器人则可能需要使用昂贵的传感器来在非结构化环境中导航。

估算涵盖了部署机器人执行每项任务的全部成本。为了使机器人与人工成本具有可比性，我们首先让Claude估算一名人类工人一年内完成某项任务通常能产出多少产品。例如，负责“揉面、整形、切割或塑造面团”的面包师，每年大约能生产180,000个成型产品。然后Claude估算出机器人产生相同产量所需的成本。由于面包师在不同的环境中进行这项工作，Claude对零售、中等规模和工业面包店的机器人部署成本进行了平均计算。固定成本已按年度计算，以反映硬件使用寿命和货币的时间价值。

按照这种计算方式，机器人完成任务的成本可以与工人薪酬进行比较。如果机器人的成本低于其劳动成本，我们说该任务具有与成本竞争力相当的机器人替代可能性，其中劳动成本是根据BLS数据中的总薪酬乘以从事该任务的时间比例来计算的。标准经济模型预测这些任务将会被自动化，不过考虑到采用障碍和成本不确定性，这一衡量标准更具提示性。详情及机器人任务成本的示例见附录D.1。

机器人通常执行多种任务，但我们对某一职业中的各项任务成本进行估算。简单地将任务成本相加可能会使机器人的数量被重复计算，或者在实际部署中低估了协调成本。我们按职业进行汇总，向Claude提供任务成本估算，并请求总成本——扣除冗余和新增加的成本后。我们说某个职业面临成本竞争力强的机器人时，如果总机器人成本低于其总薪酬乘以机器人能够完成任务所花费的时间比例。³⁸

图7展示了五种高度体力劳动工作以及机器人执行这些任务的成本估算。包装工是受成本竞争力强的机器人影响最大的职业。完成包装工的工作需要多台机器人，包括包装容器、在仓库内移动物料、目视检查商品、搭建纸板箱、打印和贴标签以及封包等任务。³⁹这些机器人的购买和安装费用估计超过200万美元，但可以替代约14名工人的年度工作。固定成本在大约10年的服务期内按8%的资本成本分摊。运营费用，如维护、兼职人工监管和能源成本，使得每年更换一名人工工人的成本约为45,000美元。由于包装工97%的时间都用于机器人可以完成的任务，且相关成本约为49,000美元，因此机器人每年执行这些工作的成本大约少2,500美元。

![**图7：物理作业中的机器人成本** 就业和总薪酬数据来自BLS（OEWS 2025，ECEC 2026）。暴露任务是指处于E1–E3级别下的该职业任务比例，按每项任务预计工作时间加权计算。Claude估算了每个职业进行这些暴露任务的机器人年度成本。成本包括年化的固定成本和可变成本。最后一列列出了每个成本估算中使用的机器人及其预计购买价格。](../../media/f727ab5c4885.webp)

***图7：物理作业中的机器人成本**
就业和总薪酬数据来自BLS（OEWS 2025，ECEC 2026）。暴露任务是指处于E1–E3级别下的该职业任务比例，按每项任务预计工作时间加权计算。Claude估算了每个职业进行这些暴露任务的机器人年度成本。成本包括年化的固定成本和可变成本。最后一列列出了每个成本估算中使用的机器人及其预计购买价格。*

美国目前雇用约560,000名包装工和包装工。公司面临采用摩擦，如监管或借款限制，这些成本估计是近似的。例如，据估计，机器人出租车的成本仅比出租车司机高7,000美元左右，但面临监管障碍。包装工和包装工的就业人数下降了22% 2015年。BLS预计，这一职业将在所有职业2035年中裁掉第11大工作，仅次于惩教人员和9个销售和办公室职业。

在图7中所示的其他工作中，尽管机器人可以完成大部分工作，但其成本却远高于人类。在金属加工领域，配备摄像头和人工智能的机器人能够自主进行焊接。但人类焊工还需完成许多有助于焊接的任务，如定位大型金属部件、爬上梯子以焊接难以触及的接头、检查质量以及打磨和精加工材料。要自动化这些工作，需要使用成本约为人类焊工五倍的机器人。

洗碗机以及看门人和清洁工的工资比焊工低25,000至30,000美元。但是他们的机器人类似物仍然贵几倍。清洁很难标准化和简化，机器人清洁工通常比人类慢，并且仅限于特定任务。

图8通过绘制在假设的，机器人成本均匀下降的情况下对具有成本竞争力的机器人的敞口来总结机器人成本。例如，如果今天机器人的成本降低20%，那么对于280万工人所做的体力劳动来说，它们将具有成本竞争力。这些工人平均将42% 的时间花在接触机器人的工作上，占经济中所有工作时间的0.8%。行业和政府数据显示，自20世纪90年代以来，机器人价格每年下降约3% %。按照这种速度，大约需要7年时间才能达到20% 的成本下降。附录E更详细地讨论了历史机器人价格数据。

虽然理论上机器人可以完成占所有工作时间34%的任务，但如今它们的成本竞争力仅达到0.3%。不过，这包括了大约30万名工人，对于他们来说，机器人可以完成95%的工作任务。如图7所示，目前机器人在包装工和出租车司机等职业中具有或接近成本竞争力，但在大多数其他工作中则远远达不到这一水平。

要使机器人能够在目前人类工作的10%领域具有成本竞争力，成本需要下降约70%。如果每年下降3%，大约需要40年时间才能实现。不过，新的、更强大的机器人如人形机器人或新的制造工艺可能会降低成本，从而实现人类工作的自动化。报告表明，如果对人形机器人和其他机器人的需求强烈，全球生产可以迅速扩大。⁴⁵

![**图8：假设机器人成本下降下的工作范围** 通过比较机器人成本和人工成本计算得出。人工成本等于从事的工作时间比例乘以职业总薪酬。在机器人成本下降的情况下，该曲线展示了所有工作中机器人成本低于人工成本的任务比例。这些任务按照预计时间需求及职业就业人数进行加权。在工人薪酬分布中的六个点对机器人和人工成本进行了比较；详情见附录D.2。那些机器人成本低于其中位数人工成本的职业被标出。例如，机器人完成了邮政服务邮件投递员工作的94%。如果用机器人替代工人一年内的工作，成本将为166,000美元。邮政服务邮件投递员的中位数总薪酬为82,000美元，因此如果成本下降54%（166,000美元×46% < 82,000美元×94%），机器人就会具有成本竞争力。 总薪酬是根据BLS的数据计算的（OEWS 2025，ECEC 2026）。](../../media/a9b981be60f7.webp)

***图8：假设机器人成本下降下的工作范围**
通过比较机器人成本和人工成本计算得出。人工成本等于从事的工作时间比例乘以职业总薪酬。在机器人成本下降的情况下，该曲线展示了所有工作中机器人成本低于人工成本的任务比例。这些任务按照预计时间需求及职业就业人数进行加权。在工人薪酬分布中的六个点对机器人和人工成本进行了比较；详情见附录D.2。那些机器人成本低于其中位数人工成本的职业被标出。例如，机器人完成了邮政服务邮件投递员工作的94%。如果用机器人替代工人一年内的工作，成本将为166,000美元。邮政服务邮件投递员的中位数总薪酬为82,000美元，因此如果成本下降54%（166,000美元×46% < 82,000美元×94%），机器人就会具有成本竞争力。 总薪酬是根据BLS的数据计算的（OEWS 2025，ECEC 2026）。*

人类与机器人之间的成本平价并不一定意味着高失业率或快速经济增长。劳动者仍从事的任务可能会成为瓶颈，而这些机器人的成本估算通常包含了人类的监督、异常处理或维修工作。正如Acemoglu和Restrepo（2019）以及Jones和Tonetti（2026）所指出的，自动化只有在机器比人类便宜得多时才能提升生产力，而非在成本平价的条件下。

我们在两个扩展中应用这些成本估算。附录D.2计算了一种替代的职业暴露度量指标，该指标考虑了机器人能做什么以及它们能以多便宜的方式做这些事情。考虑成本因素后，职业排名与我们以能力为中心的度量指标非常相似，相关系数达0.95。

附录E还提出了如果机器人变得更便宜且更高效，其应用的各种假设情景。这些情景基于自20世纪90年代以来工业机器人的创新与应用案例，以及关于人形机器人的分析师预测。我们固定了任务和工资水平，并探讨历史上的成本下降和能力提升速度将在多久后使机器人具有成本竞争力。

为了模拟机器人随时间承担新工作的情况，我们使用今天的机器人对1977年的工作任务进行了评估，并与1977年的机器人情况进行了比较。在1977年，机器人无法完成62%的体力任务。今天的机器人可以完成除了24%之外的所有这些任务。随着时间的推移，这意味着每年机器人能够完成的任务量增加了2%（见附录B.4）。

加上每年3% 次的成本下降，机器人在今天2085年一半的体力劳动中没有成本竞争力。但是机器人技术的快速发展可能会加快这些时间表。在快速采用的情况下，质量调整后的成本下降速度提高了四倍，机器人能够以两倍的速度完成新任务，机器人在一半的物理工作2050年中具有成本竞争力。如今，90% 体力劳动的自动化仍需要53年。

需要注意的是，我们的场景将相同的成本下降或能力提升应用于所有任务，因此在这些成本与工人薪酬的对比排名下，任务具有成本竞争力。这种排名反映了广泛的经济激励因素，但机器人公司可能出于其他原因首先专注于某些特定能力。例如，人形机器人演示有时展示家务劳动，而机器人制造商则可能优先选择对自身运营有益的工厂工作，就像人工智能公司优先开发编码代理一样。⁴⁶

总体而言，机器人要在未来数十年内持续保持创纪录的降价速度和质量提升幅度，才能推动实体自动化实现快速普及。即便如此，基于这些成本预测，就业影响仍存在较大不确定性，因为该预测未考虑偏好、监管等因素，也未纳入工资下降等反馈效应。

## **讨论**

我们引入了一种衡量工作岗位受机器人影响程度的新指标。当机器人能够执行某项任务时，该工作岗位就受到影响。与人类相似的工作岗位比那些需要重建工作场所的工作岗位（如工厂机器人）对机器人影响的贡献更大。

我们发现，由于自动驾驶汽车的出现，驾驶类工作最为受影响。目前大多数机器人并不像无人驾驶汽车那样，仅能在受控环境中运行。但机器人能够在某种程度上完成大部分体力工作，尽管它们完成相同工作的成本是人类的几倍。受机器人影响的岗位与受大语言模型影响的岗位有很大不同。这些岗位的薪酬较低，且对身体的要求更高。

我们希望这些指标能帮助在人工智能扩大机器人能力范围内分析物理自动化现象。当前的影响模式可能有助于预测未来哪些工作岗位会被更强大的机器人取代。定期更新这项研究也可以追踪机器人的能力变化。

我们的曝光规模是基于这样的想法，即当今天的机器人已经在某些环境中完成工作时，工作将面临更大的风险。我们发现，这种评估机器人的方式可以预测历史劳动力市场的影响。但人工智能驱动的机器人可以超越我们的规模，完成他们今天无法完成的工作，例如通过学习爬梯子或更熟练地使用他们的手臂和抓手。

关于机器人和人工智能将如何重塑经济，仍有许多不确定性。关于人工智能的增长预测往往假定，那些本可通过机器人缓解的物理瓶颈，将会拖累认知型工作自动化的收益。我们也没有考虑人工智能在没有机器人的情况下如何影响体力劳动，例如通过更准确地预测工厂设备何时需要维护。在近期，追踪人工智能影响的努力可以关注那些容易受到影响的职业，比如司机和仓库打包员，以寻找disruption的早期迹象。更进一步而言，一个关键问题在于工作本身将如何演变，随着机器人和人工智能的不断进步，工作或许会变得更加注重社交与人际互动。

## **附录**

可在[此处](https://assets.claude.com/d27288375b0ac486cb9da0a30a94423b36ff0443.pdf)查看。

#### 数据可获取性

该报告的数据可以在[这里](https://huggingface.co/datasets/Anthropic/EconomicIndex)获取。

## **参考文献**

亚伯拉罕、凯瑟琳·G. 和詹姆斯·R. 斯普莱策，“新岗位是好岗位吗？”，载于凯瑟琳·G. 亚伯拉罕、詹姆斯·R. 斯普莱策和迈克尔·J. 哈珀主编：《新经济中的劳动》，芝加哥大学出版社，2010年，第101–143页。

阿塞莫格鲁、达龙和戴维·奥托尔，《技能、任务与技术：对就业和收入的影响》，载于《劳动经济学手册》第4B卷，Elsevier，2011年，第1043-1171页。

阿塞莫格鲁、达龙、大卫·奥特、大卫·多恩、戈登·H·汉森和布伦丹·普赖斯，“进口竞争与2000年代美国就业的大幅下滑”，《劳动经济学杂志》，2016年，第34卷（增刊），S141-S198。

阿塞莫格鲁、达龙、安德烈亚·马内拉和帕斯夸尔·雷斯特雷波，“美国税法是否有利于自动化？”，《布鲁金斯经济活动论文》，2020年春季，第231–300页。

阿塞莫格鲁，达龙和帕斯夸尔·雷斯特雷波，“人与机器的竞赛：技术对经济增长、要素份额与就业的影响”，《美国经济评论》，2018年，第108卷第6期，第1488-1542页。

阿西莫格鲁、达龙和帕斯夸尔·雷斯特雷波，《自动化与新任务：技术如何取代与重塑劳动力》，《经济展望杂志》，2019年，33卷（2期），3-30页。

阿塞莫格鲁，达龙和帕斯夸尔·雷斯特雷波，“机器人与就业：来自美国劳动力市场的证据”，《政治经济学杂志》，2020年，第128卷第6期，第2188–2244页。

阿塞莫格鲁、达龙与帕斯夸尔·雷斯特雷波，“任务、自动化与美国工资不平等的加剧”，《计量经济学》，2022年，第90卷第5期，第1973–2016页。

Agaskar、Ameya、Sriram Siva、William Pickering、Kyle O&#39;Brien、Charles Kekeh、Alexandre Ormiga Galvao Barbosa、Ang Li、Brianna Gallo Sarker、Alicia Chua、Mayur Nemade、Charun Thattai、Jiaming Di、Isaac Iyengar、Ramya Dharoor、Dino Kirouani、Jimmy Erskine、Tamir Hegazy、Scott Niekum、Usman A. Khan、Federico Pecora和Joseph W. Durham，“DeepFleet：面向移动机器人的多智能体基础模型”，arXiv:2508.08574，2025年。

阿吉翁、菲利普，本杰明·F·琼斯，以及查尔斯·I·琼斯，“人工智能与经济增长”，载于阿贾伊·阿格拉瓦尔、约书亚·甘斯和阿维·戈德法布主编的《人工智能经济学：议程》，芝加哥大学出版社，2019年，第237–282页。

空客，“空客完成全自主飞行测试，结束ATTOL项目”，新闻稿，2020年6月29日。[https://www.airbus.com/en/newsroom/press-releases/2020-06-airbus-concludes-attol-with-fully-autonomous-flight-tests](https://www.airbus.com/en/newsroom/press-releases/2020-06-airbus-concludes-attol-with-fully-autonomous-flight-tests)

空中客车公司，“空中客车测试新技术以提升飞行员辅助功能”，新闻稿，2023年1月12日。[https://www.airbus.com/en/newsroom/press-releases/2023-01-airbus-tests-new-technologies-to-enhance-pilot-assistance](https://www.airbus.com/en/newsroom/press-releases/2023-01-airbus-tests-new-technologies-to-enhance-pilot-assistance)

亚马逊，“介绍Vulcan：亚马逊首款具有触觉感知的机器人”，关于亚马逊新闻，2025年5月7日。[https://www.aboutamazon.com/news/operations/amazon-vulcan-robot-pick-stow-touch](https://www.aboutamazon.com/news/operations/amazon-vulcan-robot-pick-stow-touch)

Andreassen, Dag，“来自Jæren的机器人成就”，挪威科技博物馆，2024年9月3日。[https://www.tekniskmuseum.no/en/stories/a-robotic-success-from-the-fighter](https://www.tekniskmuseum.no/en/stories/a-robotic-success-from-the-fighter)

Andrychowicz, Marcin, Bowen Baker, Maciek Chociej, Rafal Józefowicz, Bob McGrew, Jakub Pachocki, Arthur Petron, Matthias Plappert, Glenn Powell, Alex Ray, Jonas Schneider, Szymon Sidor, Josh Tobin, Peter Welinder, Lilian Weng, 和 Wojciech Zaremba，“学习灵巧的手部操作”，*国际机器人研究杂志*，2020年，39卷（1期），3-20页。

阿兰特斯，安娜·P.，纳德雅·布雷桑，卢迪米拉·R. 博尔赫斯，以及克里斯·A. 麦吉本，“一种用于卒中后机器人辅助上肢康复的新型实时自适应按需辅助控制器的评估”，《公共科学图书馆—综合》，2023年，18卷（10期），e0292627。

阿塔莱、恩京、派·蓬提英塔姆、塞巴斯蒂安·索特洛和丹尼尔·坦嫩鲍姆，“美国劳动形态的演变”，《美国经济期刊：应用经济学》，2020年第12卷第2期，第1-34页。

作者：大卫·H.，《为什么就业岗位仍然如此之多？工作场所自动化的历史与未来》，《经济展望杂志》，2015年，第29卷第3期，第3–30页。

作者：大卫、卡罗琳·钦、安娜·萨洛蒙斯和布莱恩·西格米勒，《新前沿：1940—2018年新工作的起源与内容》，《经济学季刊》，2024年第139卷第3期，第1399—1465页。

作者：大卫·H·奥尔特和大卫·多恩，《低技能服务岗位的增长与美国劳动力市场的两极分化》，《美国经济评论》，2013年，第103卷第5期，第1553-1597页。

作者：大卫·H·奥托、大卫·多恩和戈登·H·汉森，《中国效应：进口竞争对美国本地劳动市场的影响》，《美国经济评论》，2013年，第103卷（6期），2121-2168页。

大卫·H·奥托尔、劳伦斯·F·卡茨和艾伦·B·克鲁格，“计算不平等：计算机改变了劳动力市场吗？”，《经济学季刊》，1998年，第113卷（第4期），1169-1213页。

作者：大卫·H·奥托、弗兰克·莱维和理查德·J·默南，“近期技术变革的技能含量：一项实证研究”，《经济学季刊》，2003年，第118卷第4期，第1279–1333页。

作者：大卫、大卫·明德尔和伊丽莎白·雷诺兹，《未来的工作：在智能机器时代打造更优质的工作》，麻省理工学院“未来工作”特别工作组，2020年。

大卫·H·奥托尔和尼尔·汤普森，《专业知识》，《欧洲经济协会杂志》，2025年，第23卷（第4期），1203-1271页。

Badger Technologies，“Badger Technologies与Stop & Shop商店在300多个地点升级机器人Marty以改善顾客购物体验”，新闻稿，2023年9月18日。[https://www.badger-technologies.com/news/press-releases/stop-and-shop-upgrade-marty-the-robot.html](https://www.badger-technologies.com/news/press-releases/stop-and-shop-upgrade-marty-the-robot.html)

美国银行，“人形机器人入门”，美国银行全球研究部，2025年4月29日。

日本银行，“2020年基期生产者价格指数：机器人 [PRCG20_2201350029]”，时间序列数据搜索，2026年。[https://www.stat-search.boj.or.jp/](https://www.stat-search.boj.or.jp/)

Baptista, Eduardo, Ju-min Park, 和 Laurie Chen，“机器人即将迎来‘ChatGPT时刻’，Unitree首席执行官表示”，路透社，2026年8月20日。[https://www.reuters.com/world/asia-pacific/robots-poised-chatgpt-moment-unitree-ceo-says-2026-08-20/](https://www.reuters.com/world/asia-pacific/robots-poised-chatgpt-moment-unitree-ceo-says-2026-08-20/)

Billard, Aude和Danica Kragic，“机器人操控的趋势与挑战”，*科学*，2019年，364卷（6446期），eaat8414。

Binder, Damon，“AGI将引发工业爆炸”，《AI前沿》，2026年8月11日。[https://ai-frontiers.org/articles/agi-will-set-off-an-industrial-explosion](https://ai-frontiers.org/articles/agi-will-set-off-an-industrial-explosion)

Bishop, Todd，“亚马逊拥有超过100万台机器人：它们都在做些什么”，*GeekWire*，2025年7月1日。[https://www.geekwire.com/2025/amazons-robot-workforce-hits-1-million-heres-what-they-all-do/](https://www.geekwire.com/2025/amazons-robot-workforce-hits-1-million-heres-what-they-all-do/)

宝马集团，“宝马集团通过斯帕坦堡的Figure 03项目推进物理人工智能在生产中的应用”，新闻稿，2026年6月25日。[https://www.press.bmwgroup.com/global/article/detail/T0458778EN/bmw-group-advances-the-use-of-physical-ai-in-production-with-figure-03-project-in-spartanburg?language=en](https://www.press.bmwgroup.com/global/article/detail/T0458778EN/bmw-group-advances-the-use-of-physical-ai-in-production-with-figure-03-project-in-spartanburg?language=en)

波士顿咨询集团，《机器人技术革命：制造业的下一个重大飞跃》，报告，2015年9月。[https://www.bcg.com/publications/2015/lean-manufacturing-innovation-robotics-revolution-next-great-leap-manufacturing](https://www.bcg.com/publications/2015/lean-manufacturing-innovation-robotics-revolution-next-great-leap-manufacturing)

波士顿动力公司，“Stretch”产品页面，2026年。[https://bostondynamics.com/products/stretch/](https://bostondynamics.com/products/stretch/)

Brooks, Rodney，“为什么今天的类人生物不会学习灵巧性”，rodneybrooks.com，2025年9月26日。[https://rodneybrooks.com/why-todays-humanoids-wont-learn-dexterity/](https://rodneybrooks.com/why-todays-humanoids-wont-learn-dexterity/)

Built Robotics，“世界上首个完全自主挖沟解决方案”，Exosystem产品页面，2026年。[https://www.builtrobotics.com/solutions/trenching](https://www.builtrobotics.com/solutions/trenching)

Canvas，“干墙装饰机器人”，产品页面，JLG Industries，2026年。[https://www.jlg.com/en/canvas](https://www.jlg.com/en/canvas)

卡扎尼加、毛罗、弗洛伦斯·若莫特、李龙吉、乔瓦尼·梅利纳、奥古斯塔斯·J·潘顿、卡洛·皮齐内利、艾玛·J·罗卡尔和玛丽娜·门德斯·塔瓦雷斯，《Gen-AI：人工智能与工作的未来》，国际货币基金组织工作人员讨论说明SDN/2024/001，2024年。

Chaparro-Rico, Betsy D. M.，Daniele Cafolla，Paolo Tortola和Giuseppe Galardi，“利用Lokomat工具评估脑卒中亚急性期偏瘫与非偏瘫下肢的僵硬度、关节扭矩及关节活动度”，《应用科学》，2020年，第10卷第18期，第6168页。

陈嘉峰和乔纳森·罗斯特，“带有零值的日志？一些问题与解决方案”，《经济季刊》，2024年，第139卷（第2期），891-936页。

克利夫兰诊所，“达芬奇机器人手术”，健康图书馆，最后更新于2025年4月29日。[https://my.clevelandclinic.org/health/treatments/16908-da-vinci-surgery](https://my.clevelandclinic.org/health/treatments/16908-da-vinci-surgery)

科克本，伊恩·M.，丽贝卡·亨德森和斯科特·斯特恩，“人工智能对创新的影响：一项探索性分析”，载于阿杰·阿格拉瓦尔、约书亚·甘斯和阿维·戈尔德法布编，《人工智能经济学：议程》，芝加哥大学出版社，2019年，115-146页。

联邦法规汇编，“飞行机组人员组成”，14 CFR 121.385，获取于2026年9月21日。[https://www.ecfr.gov/current/title-14/section-121.385](https://www.ecfr.gov/current/title-14/section-121.385)

CORDIS，“减少浪费/免费赠送、处理时间、人工参与和污染风险的鲜肉包装自动化系统（AUTOMEATIC）”，欧洲委员会，资助协议号775913，定期报告摘要，2018年。[https://cordis.europa.eu/project/id/775913](https://cordis.europa.eu/project/id/775913)

Counterpoint Research，“2026年上半年的全球人形机器人出货量同比增长近300%，主要由商业应用推动”，2026年8月20日。[https://counterpointresearch.com/en/insights/global-humanoid-robot-shipments-soar-nearly-300-percent-yoy-in-h1-2026](https://counterpointresearch.com/en/insights/global-humanoid-robot-shipments-soar-nearly-300-percent-yoy-in-h1-2026)

Davidson, Tom 和 Rose Hadshar，《工业爆炸》，Forethought Research，2025年5月。[https://www.forethought.org/research/the-industrial-explosion](https://www.forethought.org/research/the-industrial-explosion)

戴维森，汤姆；巴兹尔·哈尔珀林，托马斯·霍尔德恩，安东·科里内克，“自动化研究何时能带来爆发式增长？”，EconTAI工作论文，2026年1月。[https://www.econtai.org/research/AutomatingAIResearch.pdf](https://www.econtai.org/research/AutomatingAIResearch.pdf)

德明，大卫·J.，“社会技能在劳动力市场中的重要性日益凸显”，《经济学季刊》，2017年第132卷第4期，第1593–1640页。

Denain, Jean-Stanislas和Yann Rivière，“机器人生产能多快扩大规模？”，Epoch AI，2026年4月。[https://epoch.ai/publications/how-fast-could-robot-production-scale-up](https://epoch.ai/publications/how-fast-could-robot-production-scale-up)

Drankhan, Holly，“机器人乳头喷雾器的发展降低了成本和劳动力成本”，《进步乳业》，2016年9月30日。[https://www.agproud.com/articles/28362-developments-in-robotic-teat-sprayers-cut-costs-and-labor](https://www.agproud.com/articles/28362-developments-in-robotic-teat-sprayers-cut-costs-and-labor)

Dürr集团，《使用x-light和x-wheel完美观察与驾驶》，Durrmore杂志，2018年11月13日。[https://www.durr-group.com/en/duerrmore/2019/autonomous-driving/x-light-and-x-wheel](https://www.durr-group.com/en/duerrmore/2019/autonomous-driving/x-light-and-x-wheel)

埃隆杜、蒂娜、萨姆·曼宁、帕梅拉·米什金和丹尼尔·洛克，“GPT即GPT：大语言模型的劳动力市场影响潜力”，《科学》，2024年第384卷第6702期，第1306–1308页。

Epiroc，《自主物料搬运：迈向未来矿山的关键步骤》，客户案例，2024年4月17日。[https://www.epiroc.com/en-me/customer-stories/2024/autonomous-material-handling-a-crucial-step-toward-the-mine-of-the-future](https://www.epiroc.com/en-me/customer-stories/2024/autonomous-material-handling-a-crucial-step-toward-the-mine-of-the-future)

尤因，杰克，“会行走和说话的机器人即将进入汽车工厂”，*纽约时报*，2026年8月11日。[https://www.nytimes.com/2026/08/11/business/humanoid-robots-car-factories.html](https://www.nytimes.com/2026/08/11/business/humanoid-robots-car-factories.html)

Fabrico，《维护成本占RAV的百分比：打破借口的关键基准》，博客，2026年6月26日。[https://www.fabrico.io/blog/maintenance-cost-as-percent-of-rav/](https://www.fabrico.io/blog/maintenance-cost-as-percent-of-rav/)

联邦航空管理局（FAA），《飞机自动化安全框架》，2025年9月。[https://www.faa.gov/aircraft/air_cert/step/safety_framework_aircraft_automation](https://www.faa.gov/aircraft/air_cert/step/safety_framework_aircraft_automation)

好吧，西德尼·A.，《工人职能的结构》，《人事与指导杂志》，1955年，第34卷（第2期），第66-73页。

费恩，西德尼·A. 和韦丽莎·W. 威利，《职能工作分析导论》，密歇根州卡拉马祖：W.E. 阿普约翰就业研究所，1971年。

Firoozi, Roya，Johnathan Tucker，Stephen Tian，Anirudha Majumdar，Jiankai Sun，Weiyu Liu，Yuke Zhu，Shuran Song，Ashish Kapoor，Karol Hausman，Brian Ichter，Danny Driess，Jiajun Wu，Cewu Lu和Mac Schwager，“机器人领域的基础模型：应用、挑战与未来”，《国际机器人研究杂志》，2025年，第44卷第5期，第701–739页。

Fori Automation，“Toe Tool Systems”产品页面，2025年。[https://foriauto.com/our-products/end-of-line/alignment-systems/wheel-alignment-systems/toe-tool-systems](https://foriauto.com/our-products/end-of-line/alignment-systems/wheel-alignment-systems/toe-tool-systems)

弗雷，卡尔·本尼迪克特和迈克尔·A·奥斯本，“就业的未来：工作在多大程度上容易被计算机化取代？”，《技术预测与社会变革》，2017年，第114卷，第254-280页。

Friedel, William C., Jr.，Thomas S. Bettencourt和Daniel L. Freeman，“使用电子分类的番茄收获技术”，美国专利4,033,099，于1977年7月5日授予。[https://patents.google.com/patent/US4033099A/en](https://patents.google.com/patent/US4033099A/en)

弗里德尔，威廉·C.，小和查尔斯·F.迪茨，“番茄收获分类系统”，美国专利4,118,311，于1978年10月3日授权。[https://patents.google.com/patent/US4118311A/en](https://patents.google.com/patent/US4118311A/en)

戈德曼，莎伦，“一年前，英伟达的詹森·黄说机器人领域的‘ChatGPT时刻’即将到来。现在他说它‘已经临近了’。但真的是这样吗？”《财富》杂志，2026年1月6日。[https://fortune.com/2026/01/06/nvidia-jensen-huang-chatgpt-moment-for-robotics/](https://fortune.com/2026/01/06/nvidia-jensen-huang-chatgpt-moment-for-robotics/)

冈萨雷斯·瓦尔特、哈维尔，迈特·奥尔蒂斯·德·萨拉特，以及艾托尔·伊巴尔古伦，“面向航空领域线束制造的基于CAD的机器人编程解决方案”，《机器人学》，2023年，第12卷第5期，第130页。

格拉茨、乔治和盖伊·迈克尔斯，“机器人在工作中”，《经济与统计评论》，2018年，第100卷第5期，第753–768页。

Gridwise，博客文章《机器人出租车如何影响自动驾驶城市中的司机薪酬？》，2025年8月。[https://gridwise.io/blog/how-are-robotaxis-affecting-driver-pay-in-av-cities](https://gridwise.io/blog/how-are-robotaxis-affecting-driver-pay-in-av-cities)

Hirsch, Barry T., David A. Macpherson, 和 William E. Even，“工会会员资格、覆盖范围和CPS收入”[数据集]，Unionstats.com，2026年。[https://unionstats.com/](https://unionstats.com/)

Honerkamp, Paxton，“在 Uber-Waymo 分拆之后，关于自动驾驶车辆的关键劳工争论正在国家首都展开”，CNBC，2026年8月1日。[https://www.cnbc.com/2026/08/01/uber-waymo-autonomous-vehicle-regulation.html](https://www.cnbc.com/2026/08/01/uber-waymo-autonomous-vehicle-regulation.html)

Huffman, Wallace E.，“美国水果和蔬菜采摘中节省劳动力机械化现状”，*Choices*，2012年，第27卷（第2期）。[https://www.choicesmagazine.org/choices-magazine/theme-articles/immigration-and-agriculture/the-status-of-labor-saving-mechanization-in-us-fruit-and-vegetable-harvesting](https://www.choicesmagazine.org/choices-magazine/theme-articles/immigration-and-agriculture/the-status-of-labor-saving-mechanization-in-us-fruit-and-vegetable-harvesting)

Humlum，Anders，《机器人采用与劳动力市场动态》，洛克伍尔基金会研究部研究论文第175号，2021年。

黄志菁、徐润生、林浩德、洪伟智、季静薇、崔克里斯蒂、黄迪、何彤、科文顿、萨普、周寅、郭詹姆斯、安格洛夫和谭明兴，“EMMA：面向自动驾驶的端到端多模态模型”，《机器学习研究汇刊》，2025年。

伊巴尔兹、朱利安、谭杰、切尔西·芬恩、米里纳尔·卡拉克里希南、彼得·帕斯托尔和谢尔盖·莱文，“如何利用深度强化学习训练你的机器人：我们汲取的经验教训”，《国际机器人研究杂志》，2021年，第40卷第4-5期，第698–721页。

Ingenia，《摘果机器人》，第93期，2022年12月。[https://www.ingenia.org.uk/articles/fruit-picking-robots/](https://www.ingenia.org.uk/articles/fruit-picking-robots/)

国际标准化组织（ISO），“机器人技术——术语”，ISO 8373:2021，日内瓦，2021年。

Jarrett, Cosette，“关于帮助配送亚马逊包裹的人工智能机器人的12个有趣事实”，Amazon官方博客，2023年12月11日。[https://www.aboutamazon.com/news/operations/amazon-robotics-cool-facts](https://www.aboutamazon.com/news/operations/amazon-robotics-cool-facts)

琼斯，查尔斯·I.和克里斯托弗·托内蒂，《过去的自动化与未来的人工智能：薄弱环节如何控制增长激增》，工作论文，斯坦福大学，2026年。[https://web.stanford.edu/~chadj/JonesTonetti_Automation.pdf](https://web.stanford.edu/~chadj/JonesTonetti_Automation.pdf)

Jurkat, Anne, Rainer Klump和Florian Schneider，“追踪机器人的兴起：IFR数据库及其应用综述”，MPRA论文111812，慕尼黑个人经济学术库，2021年10月。[https://mpra.ub.uni-muenchen.de/111812/](https://mpra.ub.uni-muenchen.de/111812/)

卡茨，劳伦斯·F. 和凯文·M. 墨菲，“1963—1987年相对工资的变化：供给与需求因素”，《经济学季刊》，1992年，第107卷第1期，第35—78页。

川崎机器人公司，“FRP自动化领域的前沿：KADO × IEC开创的喷涂与切割工艺创新”，案例研究，2026年。[https://kawasakirobotics.com/case-studies/at-the-forefront-of-frp-automation-spray-up-and-cutting-process-innovations-pioneered-by-kado-x-iec/](https://kawasakirobotics.com/case-studies/at-the-forefront-of-frp-automation-spray-up-and-cutting-process-innovations-pioneered-by-kado-x-iec/)

Kemp, Charles C., Aaron Edsinger和Eduardo Torres-Jara，“人类环境中机器人操作面临的挑战”，*IEEE机器人与自动化杂志*，2007年，第14卷（1期），第20-29页。

金武镇、卡尔·佩尔奇、西达尔特·卡拉姆切蒂、泰德·肖、阿什温·巴拉克里希纳、苏拉杰·奈尔、拉斐尔·拉法伊洛夫、伊森·P·福斯特、潘纳格·R·桑凯蒂、权·王、托马斯·科拉尔、本杰明·伯奇菲尔、拉斯·泰德拉克、多尔萨·萨迪格、谢尔盖·列文、珀西·梁和切尔西·芬，“OpenVLA：一种开源视觉-语言-动作模型”，载于《第八届机器人学习会议（CoRL 2024）论文集》，机器学习研究论文集，2025年，第270卷，第2679–2713页。

Kober，Jens；J. Andrew Bagnell；Jan Peters，“机器人领域的强化学习：综述”，《国际机器人研究杂志》，2013年，第32卷第11期，第1238–1274页。

科甘，列奥尼德，迪米特里斯·帕帕尼科劳，劳伦斯·D·W.施密特与布莱恩·西格米勒，“技术与劳动力替代：基于专利数据与劳动者层面数据匹配的证据”，NBER工作论文第31846号，2023年。

克罗默、奥利弗、斯科特·尼库姆和乔治·科尼达里斯，“面向操作的机器人学习综述：挑战、表征与算法”，《机器学习研究期刊》，2021年，第22卷第30期，第1–82页。

Link, Albert N., Zachary T. Oliver和Alan C. O'Connor，《先进制造技术基础设施需求的经济分析：高级机器人技术与自动化》，NIST GCR 16-005，美国国家标准与技术研究院，2016年8月。[https://doi.org/10.6028/NIST.GCR.16-005](https://doi.org/10.6028/NIST.GCR.16-005)

Lise、Jeremy和Fabien Postel-Vinay，“多维技能、筛选与人力资本积累”，《美国经济评论》，2020年，第110卷第8期，第2328–2376页。

路德维希、延斯、森迪尔·穆莱纳桑和阿谢什·兰巴昌，“大型语言模型：一种应用计量经济学框架”，NBER工作论文第33344号，2025年。

Lung, Natalie，“纽约机器人出租车计划对Waymo扩张造成阻碍”，彭博新闻，2026年2月19日。[https://www.bloomberg.com/news/articles/2026-02-19/new-york-s-robotaxi-plan-pulled-in-setback-to-waymo-expansion](https://www.bloomberg.com/news/articles/2026-02-19/new-york-s-robotaxi-plan-pulled-in-setback-to-waymo-expansion)

马德利加尔，亚历克西斯·C.，“Waymo用于训练自动驾驶汽车的秘密世界内部”，《大西洋月刊》，2017年8月23日。[https://www.theatlantic.com/technology/archive/2017/08/inside-waymos-secret-testing-and-simulation-facilities/537648/](https://www.theatlantic.com/technology/archive/2017/08/inside-waymos-secret-testing-and-simulation-facilities/537648/)

梅森，马修·T.，《迈向机器人操作》，《控制、机器人与自主系统年度评论》，2018年，第1卷，第1-28页。

Massenkoff、Maxim和Peter McCrory，《人工智能对劳动市场的影响：一种新的衡量标准与早期证据》，Anthropic，2026年3月5日。[https://www.anthropic.com/research/labor-market-impacts](https://www.anthropic.com/research/labor-market-impacts)

Mayekawa，《去骨机》，产品页面，2026a。[https://mayekawa.com/products/deboning_machines/](https://mayekawa.com/products/deboning_machines/)

Mayekawa，“利用可靠的去骨技术减少工作量并稳定生产以满足猪肉市场需求”，与Mayekawa合著，2026b（无日期；检索于2026年9月29日）。[https://mayekawa.com/with/stories/hamdas/](https://mayekawa.com/with/stories/hamdas/)

麦肯锡公司，《机器人的未来：智能、适应性强，且融入您的团队》，《下一个正常状态》，2026年。[https://www.mckinsey.com/featured-insights/the-next-normal/robotics](https://www.mckinsey.com/featured-insights/the-next-normal/robotics)

梅茨格、让-Claude，奥利维耶·朗贝尔西，安东内拉·卡利菲，达里娅·迪纳奇，克劳迪奥·佩特里洛，保罗·罗西，法比奥·M·孔蒂，以及罗杰·加塞尔，“基于评估的机器人辅助治疗中运动难度的选择与调整：一项采用手部康复机器人的pilot研究”，《神经工程与康复杂志》，2014年，第11卷，第154页。

莫拉维克，汉斯，《心灵之子：机器人与人类智能的未来》，马萨诸塞州剑桥：哈佛大学出版社，1988年。

摩根士丹利，“人形机器人市场预计在2050年达到5万亿美元，”2025年5月14日。[https://www.morganstanley.com/insights/articles/humanoid-robot-market-5-trillion-by-2050](https://www.morganstanley.com/insights/articles/humanoid-robot-market-5-trillion-by-2050)

摩根士丹利研究部，《人形机器人：具身人工智能的投资影响》，报告，2024年6月26日。

纳瓦斯-雷亚斯科斯，加布里埃尔·E.，大卫·罗梅罗，约翰·斯塔赫雷，以及阿尔贝托·卡瓦列罗-鲁伊斯，“协作机器人支持下的线束装配工艺：文献综述与研发呼吁”，《机器人学》，2022年，第11卷第3期，第65页。

《日经新闻》，“前川制作所推出猪肉去骨机器人“HAMDAS””[Mayekawa推出HAMDAS猪肉去骨机器人]，*日本经济新闻*，1998年9月14日。[https://news.nissyoku.co.jp/news/nss-8423-0032](https://news.nissyoku.co.jp/news/nss-8423-0032)

Oitzman, Mike，“药物机器人推动自动化奶牛医疗保健的发展”，*The Robot Report*，2025年7月13日。[https://www.therobotreport.com/pharm-robotics-advances-automated-dairy-cow-healthcare/](https://www.therobotreport.com/pharm-robotics-advances-automated-dairy-cow-healthcare/)

Oxmaint，《食品制造维护预算：规划、基准与成本控制》，2026年3月28日。[https://oxmaint.com/industries/food-manufacturing/food-manufacturing-maintenance-budgeting-benchmarks-cost-control](https://oxmaint.com/industries/food-manufacturing/food-manufacturing-maintenance-budgeting-benchmarks-cost-control)

帕洛蒂诺，露西亚，“面向仓储与物流的机器人技术：技术、挑战与未来发展方向”，《控制、机器人与自主系统年度评论》，2026年，第9卷，第377–401页。

波兰尼，迈克尔，《隐性维度》，纽约花园城：道布尔戴出版社，1966年。

Pumacay、Wilbert、Ishika Singh、Jiafei Duan、Ranjay Krishna、Jesse Thomason和Dieter Fox，“THE COLOSSEUM：用于评估机器人操作泛化能力的基准”，arXiv:2402.08191，2024年。

路透社，“了解SwagBot：利用人工智能的机器人牧羊机，防止土壤退化”，Rappler，2024年12月12日。[https://www.rappler.com/technology/innovations/swagbot-artificial-intelligence-powered-robot-cattle-herder/](https://www.rappler.com/technology/innovations/swagbot-artificial-intelligence-powered-robot-cattle-herder/)

Rivière, Yann和Jean-Stanislas Denain，“自主性的应用：评估2026年机器人的能力”，Epoch AI，2026年。[https://epoch.ai/publications/where-autonomy-works-evaluating-robot-capabilities-in-2026](https://epoch.ai/publications/where-autonomy-works-evaluating-robot-capabilities-in-2026)

Robbins, Jacob，“Apptronik筹集5.2亿美元作为人形机器人融资，业务增长300%”，PitchBook新闻，2026年2月11日。[https://pitchbook.com/news/articles/apptronik-raises-520m-as-vc-funding-for-humanoid-robotics-explodes-300](https://pitchbook.com/news/articles/apptronik-raises-520m-as-vc-funding-for-humanoid-robotics-explodes-300)

《机器人报告》，“Path Robotics筹集1亿美元用于自动化焊接”，2024年10月28日。[https://www.therobotreport.com/path-robotics-raises-100m-to-automate-welding/](https://www.therobotreport.com/path-robotics-raises-100m-to-automate-welding/)

《机器人报告》，标题为“奥基博在新泽西设立总部并在美国市场推出EG7机器人”，2025年4月11日。[https://www.therobotreport.com/okibo-opens-new-jersey-hq-and-launches-eg7-robot-in-u-s-market/](https://www.therobotreport.com/okibo-opens-new-jersey-hq-and-launches-eg7-robot-in-u-s-market/)

罗森，C.A.，“机器视觉与机器人技术：工业需求”，载于乔治·G·多德与洛塔尔·罗斯索尔主编的《计算机视觉与基于传感器的机器人》，施普林格出版社，1979年，第3–22页。

SAE国际组织，《道路机动车辆驾驶自动化系统相关术语的分类与定义》，SAE推荐实践J3016_202104，2021年4月。

Sandvik，“Sandvik推出AutoMine AutoLoad 2.0以提升自主铲斗装载能力”，新闻稿，2023年6月14日。[https://www.mining.sandvik/en/news-and-media/news-archive/2023/06/sandvik-introduces-automine-autoload-2.0-for-improved-autonomous-bucket-loading](https://www.mining.sandvik/en/news-and-media/news-archive/2023/06/sandvik-introduces-automine-autoload-2.0-for-improved-autonomous-bucket-loading)

Schenck RoTec，《轮毂装配线：单独及完整解决方案》，产品页面，2025年。[https://www.schenck-rotec.com/en-us/product/wheel-assembly-lines/](https://www.schenck-rotec.com/en-us/product/wheel-assembly-lines/)

Scoop报道：“Scott Technology与Silver Fern Farms的‘黄金机会’”，Scott Technology公告，2022年9月14日。[https://www.scoop.co.nz/stories/BU2209/S00201/golden-opportunity-for-scott-technology-with-silver-fern-farms.htm](https://www.scoop.co.nz/stories/BU2209/S00201/golden-opportunity-for-scott-technology-with-silver-fern-farms.htm)

Simbe Robotics，“Tally”产品页面，2026年。[https://www.simberobotics.com/store-intelligence/tally](https://www.simberobotics.com/store-intelligence/tally)

Statista，"1970年至2025年美国工业消费者平均零售电力价格"，2026年4月28日。[https://www.statista.com/statistics/190680/us-industrial-consumer-price-estimates-for-retail-electricity-since-1970/](https://www.statista.com/statistics/190680/us-industrial-consumer-price-estimates-for-retail-electricity-since-1970/)

Suresh、Sudharshan、Qi Haozhi、Wu Tingfan、Fan Taosha、Luis Pineda、Lambeta Mike、Malik Jitendra、Kalakrishnan Mrinal、Calandra Roberto、Kaess Michael、Ortiz Joseph和Mukadam Mustafa，“基于神经场的NeuralFeels：用于手持操作的视觉触觉感知”，《科学机器人学》，2024年，第9卷第96期，eadl0628。

Svanberg, Maja, Wensu Li, Martin Fleming, Brian Goehring和Neil Thompson，“超越AI暴露：哪些任务可以通过计算机视觉实现高效自动化？”，MIT FutureTech工作论文，2024年1月。[https://futuretech.mit.edu/publication/beyond-ai-exposure-which-tasks-are-cost-effective-to-automate-with-computer-vision](https://futuretech.mit.edu/publication/beyond-ai-exposure-which-tasks-are-cost-effective-to-automate-with-computer-vision)

Tamkin、Alex、Miles McCain、Kunal Handa、Esin Durmus、Liane Lovitt、Ankur Rathi、Saffron Huang、Alfred Mountfield、Jerry Hong、Stuart Ritchie、Michael Stern、Brian Clarke、Landon Goldberg、Theodore R. Sumers、Jared Mueller、William McEachen、Wes Mitchell、Shan Carter、Jack Clark、Jared Kaplan和Deep Ganguli，“Clio：面向现实世界AI应用的隐私保护洞察”，arXiv:2412.13678，2024。

Tamkin, Alex和Peter McCrory，“通过Claude对话估算人工智能生产力提升”，Anthropic，2025年。[https://www.anthropic.com/research/estimating-productivity-gains](https://www.anthropic.com/research/estimating-productivity-gains)

Tedrake, Russ，《机器人操作：感知、规划与控制》，MIT 6.421课程讲义，2026年。[http://manipulation.mit.edu](http://manipulation.mit.edu)

Telexistence，新闻稿，2022年8月10日。“Telexistence将在300家FamilyMart商店安装人工智能机器人‘TX SCARA’”，[https://tx-inc.com/en/blog/2022/08/10/11737/](https://tx-inc.com/en/blog/2022/08/10/11737/)

托马斯，夏洛特，《机器人的崛起》，METSTRADE，2023年10月23日。[https://www.metstrade.com/news/superyacht/rise-of-the-robots](https://www.metstrade.com/news/superyacht/rise-of-the-robots)

特拉梅尔、菲利普和安东·科里内克，“变革性人工智能条件下的经济增长”，《经济学年鉴》，2026年，第18卷，第589–611页。

转型中心线束，“机器人挑战赛 2026”，2026年。[https://www.leitungssatz-hub.de/en/robotik-challenge/robotik-challenge-2026/](https://www.leitungssatz-hub.de/en/robotik-challenge/robotik-challenge-2026/)

瑞银集团，《世界准备好迎接10亿台机器人了吗？》，瑞银全球研究Q系列，2025年6月17日。

密歇根大学，《密歇根大学开放Mcity测试环境用于互联与无人驾驶车辆》，密歇根工程新闻，2015年7月20日。[https://news.engin.umich.edu/2015/07/u-m-opens-mcity-test-environment-for-connected-and-driverless-vehicles/](https://news.engin.umich.edu/2015/07/u-m-opens-mcity-test-environment-for-connected-and-driverless-vehicles/)

美国经济分析局（BEA），“按类型划分的私人设备固定投资价格指数：计算机及外围设备[B935RG3A086NBEA]”，NIPA表5.5.4，摘自FRED，圣路易斯联邦储备银行，2026年。[https://fred.stlouisfed.org/series/B935RG3A086NBEA](https://fred.stlouisfed.org/series/B935RG3A086NBEA)

美国劳工统计局（BLS），“用于估算美国劳动生产力工作小时数的新方法”，生产力与技术办公室技术说明，2022年11月3日。[https://www.bls.gov/productivity/technical-notes/labor-productivity-hours-worked-method-using-ces-all-employee-hours-nov-2022.htm](https://www.bls.gov/productivity/technical-notes/labor-productivity-hours-worked-method-using-ces-all-employee-hours-nov-2022.htm)

美国劳工统计局（BLS），“职业就业和工资统计（OEWS）：2025年5月全国职业就业和工资估算”，2025年。[https://www.bls.gov/oes/tables.htm](https://www.bls.gov/oes/tables.htm)

美国劳工统计局（BLS），“所有城市消费者的消费者价格指数：新车辆，美国城市平均价格，未进行季节性调整 [CUUR0000SETA01]”，2026a。[https://www.bls.gov/cpi/](https://www.bls.gov/cpi/)

美国劳工统计局（BLS），“农业及相关行业的就业水平[LNS12034560]及就业水平[CE16OV]”，当前人口调查，源自圣路易斯联邦储备银行FRED数据库，2026年b版。[https://fred.stlouisfed.org/series/LNS12034560](https://fred.stlouisfed.org/series/LNS12034560)

美国劳工统计局（BLS），“职业就业和工资统计：常见问题解答”，2026c年版本，检索于2026年9月21日。[https://www.bls.gov/oes/oes_ques.htm](https://www.bls.gov/oes/oes_ques.htm)

美国人口普查局，《年度资本支出调查：机器人设备支出，2019-2022年》，2024年。[https://www.census.gov/programs-surveys/aces.html](https://www.census.gov/programs-surveys/aces.html)

美国交通部监察长办公室，《加强FAA监管可能减少飞行甲板自动化设备使用增加带来的风险》，审计报告AV-2016-013，2016年1月7日。[https://www.oig.dot.gov/sites/default/files/FAA%20Flight%20Decek%20Automation_Final%20Report%5E1-7-16.pdf](https://www.oig.dot.gov/sites/default/files/FAA%20Flight%20Decek%20Automation_Final%20Report%5E1-7-16.pdf)

Vitiello, V., K.-W. Kwok, 和 G.-Z. Yang，“机器人辅助微创手术简介”，载于Paula Gomes编，《医疗机器人：微创手术》，Woodhead Publishing，2012年，第1-40页。

Wallace, Neal，《肉商机器人按 carcase 数以美元计酬》，《农民周刊》（新西兰），2022年9月30日。[https://www.farmersweekly.co.nz/technology/butcher-bot-pays-off-in-dollars-per-carcase/](https://www.farmersweekly.co.nz/technology/butcher-bot-pays-off-in-dollars-per-carcase/)

华莱士，尼尔，“机器人肉类工厂的一次巨大飞跃”，《农民周刊》（新西兰），2024年4月22日。[https://www.farmersweekly.co.nz/technology/one-giant-leap-for-robo-meatworks/](https://www.farmersweekly.co.nz/technology/one-giant-leap-for-robo-meatworks/)

王汉臣、傅天凡、杜元启、高文浩、黄可欣、刘子明、Payal Chandak、刘盛超、Peter Van Katwyk、Andreea Deac、Anima Anandkumar、Karianne Bergen、Carla P. Gomes、Shirley Ho、Pushmeet Kohli、Joan Lasenby、Jure Leskovec、刘铁岩、Arjun Manrai、Debora Marks、Bharath Ramsundar、Le Song、孙季文、唐剑、Petar Veličković、Max Welling、张林峰、Connor W. Coley、Yoshua Bengio和Marinka Zitnik，“人工智能时代的科学发现”，《自然》杂志，2023年，第620期，第47–60页。

Waste360，2023年11月，《问答：AMP的Matanya Horowitz谈将AI引入回收领域以及该技术如何发展》，[https://www.waste360.com/waste-recycling/q-a-amp-s-matanya-horowitz-on-bringing-ai-to-the-recycling-and-how-the-tech-is-advancing](https://www.waste360.com/waste-recycling/q-a-amp-s-matanya-horowitz-on-bringing-ai-to-the-recycling-and-how-the-tech-is-advancing)

WATTAgNet，《新一代自动化去骨机》，2018年10月1日。[https://www.wattagnet.com/broilers-turkeys/processing-slaughter/article/15526256/the-new-generation-of-automated-deboning-machines-wattagnet](https://www.wattagnet.com/broilers-turkeys/processing-slaughter/article/15526256/the-new-generation-of-automated-deboning-machines-wattagnet)

韦布，迈克尔，《人工智能对劳动力市场的影响》，工作论文，斯坦福大学，2020年。

Wessling, Brianna，“有了新资金，大型计划将建筑机器人引入美国”，*机器人报告*，2026年7月17日。[https://www.therobotreport.com/with-new-funding-monumental-plans-bring-construction-robots-u-s/](https://www.therobotreport.com/with-new-funding-monumental-plans-bring-construction-robots-u-s/)

Wishart-Smith, Heather，“Built Robotics推出自主堆桩机器人，加速太阳能项目推广”，*Forbes*，2023年3月20日。[https://www.forbes.com/sites/heatherwishartsmith/2023/03/20/built-robotics-unveils-autonomous-pile-driving-robot-expediting-solar-rollout/](https://www.forbes.com/sites/heatherwishartsmith/2023/03/20/built-robotics-unveils-autonomous-pile-driving-robot-expediting-solar-rollout/)

Yotzov, Ivan, Jose Maria Barrero, Nicholas Bloom, Philip Bunn, Steven J. Davis, Kevin M. Foster, Aaron Jalca, Brent H. Meyer, Paul Mizen, Michael A. Navarrete, Pawel Smietanka, Gregory Thwaites, 和 Ben Zhe Wang，《人工智能的公司数据》，NBER工作论文34836，2026年。[https://doi.org/10.3386/w34836](https://doi.org/10.3386/w34836)

Yu, Zhen、Jingyu Wang、Ting Zuo、James Alm、Xun Li和Xue Li，“Robotaxis降低出租车司机收入”，《人文与社会科学传播》，2026年，第13卷，文章编号629。

泽伊拉，约瑟夫，“工人、机器与经济增长”，《经济学季刊》，1998年，第113卷第4期，第1091–1117页。

Ziemerink, Jan，“如何成功管理自动牛犊喂食器”，Förster-Technik北美报告会，Vita Plus，2018年。[https://www.vitaplus.com/wp-content/uploads/2018/06/Successfull-Calfraising_with-Auto-feeders2018_2.pdf](https://www.vitaplus.com/wp-content/uploads/2018/06/Successfull-Calfraising_with-Auto-feeders2018_2.pdf)

## **数据来源**

Althobaiti, Shahad, Ahmad Alabdulkareem, Judy Hanwen Shen, Iyad Rahwan, Morgan Frank, Esteban Moro和Alex Rutherford。“标题词典”[数据集]。哈佛数据verse，2022年。[https://doi.org/10.7910/DVN/DQW8IP](https://doi.org/10.7910/DVN/DQW8IP)

作者：David Autor、Caroline Chin、Anna Salomons和Bryan Seegmiller。“新前沿：1940-2018年新工作的起源与内容”的复制数据。哈佛数据库，V1.1版，2024年。[https://doi.org/10.7910/DVN/7RYD2E](https://doi.org/10.7910/DVN/7RYD2E)，检索于2026年7月30-31日。

作者：David H. Autor和David Dorn。2013年。《低技能服务职业的增长与美国劳动力市场的两极分化》。《美国经济评论》103卷（第5期）：1553-1597页。职业交叉分析（occ1990dd）和离岸能力度量：[https://www.ddorn.net/data.htm](https://www.ddorn.net/data.htm)。

日本银行。生产者价格指数，2020年基准：机器人 [PRCG20_2201350029]。时间序列数据搜索，检索于2026年9月16日。[https://www.stat-search.boj.or.jp/](https://www.stat-search.boj.or.jp/)

Eloundou, Tyna, Sam Manning, Pamela Mishkin和Daniel Rock. 2024. “GPTs就是GPTs：LLM在劳动力市场中的影响潜力.” 科学 384 (6702): 1306-1308. 任务级别暴露标签：[https://github.com/openai/GPTs-are-GPTs](https://github.com/openai/GPTs-are-GPTs).

Hirsch, Barry T.、David A. Macpherson和William E. Even。《CPS数据集中的工会会员数、覆盖率和收入》。Unionstats.com，2026年。[https://unionstats.com/](https://unionstats.com/)。载于Hirsch, Barry T.和David A. Macpherson著，2003年，《当前人口调查中的工会会员数和覆盖率数据库：注记》。《工业与劳工关系评论》第56卷（第2期）：349-354页。

美国国家科学院职业分类与分析委员会。《职业头衔词典》（DOT）：第一部分——1971年4月当前人口调查，补充了DOT特征；第二部分——1970年人口普查类别的DOT评分第四版词典。密歇根州安阿伯：政治与社会研究大学联盟[发行方]，2006年9月6日。[https://doi.org/10.3886/ICPSR07845.v2](https://doi.org/10.3886/ICPSR07845.v2)

国家O*NET发展中心。O*NET数据库，版本29.3（2025年）、13.0（2008年）和4.0（2002年）；O*NET-SOC分类交叉对照表；以及DOT到O*NET-SOC 2019交叉对照表。华盛顿特区：美国劳工、就业和培训部。[https://www.onetcenter.org/database.html](https://www.onetcenter.org/database.html); [https://www.onetcenter.org/taxonomy.html](https://www.onetcenter.org/taxonomy.html); [https://www.onetcenter.org/crosswalks/dot/](https://www.onetcenter.org/crosswalks/dot/)

Ruggles, Steven, Sarah Flood, Matthew Sobek, Daniel Backman, Grace Cooper, Julia A. Rivera Drew, Stephanie Richards, Renae Rodgers, Jonathan Schroeder, 和 Kari C.W. Williams. IPUMS USA：版本16.0 [数据集]。明尼苏达州明尼阿波利斯：IPUMS，2025年。[https://doi.org/10.18128/D010.V16.0](https://doi.org/10.18128/D010.V16.0)

美国经济分析局（BEA）。个人消费支出：连锁型价格指数[PCEPI]，数据来源：圣路易斯联邦储备银行FRED。[https://fred.stlouisfed.org/series/PCEPI](https://fred.stlouisfed.org/series/PCEPI)，2026年9月21日。

美国经济分析局（BEA）。表5.5.4。按类型划分的私人设备固定投资价格指数：计算机及外围设备[B935RG3A086NBEA]，数据来自圣路易斯联邦储备银行FRED数据库。[https://fred.stlouisfed.org/series/B935RG3A086NBEA](https://fred.stlouisfed.org/series/B935RG3A086NBEA)，2026年9月16日。

美国劳工统计局（BLS）。所有城市消费者消费价格指数，美国城市平均水平，未进行季节性调整：新汽车[CUUR0000SETA01]。华盛顿特区：美国劳工部。获取日期：2026年9月16日。[https://www.bls.gov/cpi/](https://www.bls.gov/cpi/)

美国劳工统计局（BLS）。员工薪酬雇主成本（ECEC），2004-2023年及2026年3月。华盛顿特区：美国劳工部。[https://www.bls.gov/ecec/](https://www.bls.gov/ecec/)

美国劳工统计局（BLS）。2025-35年就业预测：表1.6，职业就业减少最严重的职业。华盛顿特区：美国劳工部，2026年8月27日。[https://www.bls.gov/emp/tables/occupations-largest-job-declines.htm](https://www.bls.gov/emp/tables/occupations-largest-job-declines.htm)

美国劳工统计局（BLS）。职业就业和工资统计（OEWS）：2002年、2008年5月、2015年5月和2025年5月全国职业就业和工资估算。华盛顿特区：美国劳工部。[https://www.bls.gov/oes/tables.htm](https://www.bls.gov/oes/tables.htm)

美国劳工统计局（BLS）。职业需求调查（ORS），2023年和2025年。华盛顿特区：美国劳工部。[https://www.bls.gov/ors/](https://www.bls.gov/ors/)

美国人口普查局。2018 年人口普查职业代码清单与 Crosswalk，以及 2018 年 ACS PUMS 和 2018 年 SIPP 公共使用职业代码清单 [datasets],2018 年。<a href=“https://www2.census.gov/programs-surveys/demo/guidance/industry-occupation/2018-occupation-code-list-and-crosswalk.xlsx”>https://www2.census.gov/programms-surveys/demo/guidanance/industry-occupation/2018——occupation-code-list-and-crosswalk. xlsx</a>;<a href=“https://www2·census.gov/programs-surveys /demo/guidance/industry- occupation/2018-occupation-code-list—and-crosswalk.xlsx</a>;<a href=” https://www2.census.gov/projects-surveys/demo/guidanse/industry-occupation/2018—occupation-code-list—and-crosswalk. xlsx</a>”;<a href=“https://www2。census.gov/programs-surveys://demo/guidance/industry-职业/2018—ACS-PUMS—and—2018—SIPP—公共使用—职业—code-List-xlsx”>https://www2.cinsus.gov/programs—surveys/demo/guidance/ingdustry-occupation/2018—ACS-PUMS-and—2018—SIPP—公众使用—职业—代码-List.xlsx</a>

美国人口普查局。年度资本支出调查：结构和设备资本支出，表格1a和1b，2019-2022年数据发布。[https://www.census.gov/data/tables/2022/econ/aces/2022-aces-summary.html](https://www.census.gov/data/tables/2022/econ/aces/2022-aces-summary.html)

美国劳工部就业与培训管理局。职业名称辞典（第四版）。华盛顿特区：美国政府印刷局，1977年。

美国劳工部、美国就业服务局和北卡罗来纳州职业分析实地中心。《职业名称词典》（DOT）：修订第四版，1991年。密歇根州安阿伯：政治与社会研究大学联盟[发行方]，2026年2月19日。[https://doi.org/10.3886/ICPSR06100.v2](https://doi.org/10.3886/ICPSR06100.v2)。劳工部行政法律法官办公室DOT页面及[https://occupationalinfo.org](https://occupationalinfo.org)中的缺失文本。

Webb, Michael. 2020. “人工智能对劳动力市场的影响。”斯坦福大学工作论文。机器人暴露比例和2010年劳动力供应权重：[https://web.stanford.edu/~mww/](https://web.stanford.edu/~mww/)，检索于2026年7月18日；现位于[https://www.michaelwebb.co/](https://www.michaelwebb.co/)。
---

## 注释

<sup>1</sup>例如，Aghion等人（2019）、Davidson等人（2026）以及Jones和Tonetti（2026）探讨了弱联系与互补性在快速经济增长情境中的作用。通常认为人工智能对数字工作的影响大于对实体工作的影响；例如，可参考Cazzaniga等人（2024）的研究。

例如，参见 Autor (2015) 关于“环境控制”作为物理自动化障碍的研究。另请参阅 Link 等 (2016) 第6节的内容。我们在“测量暴露”一文中对此进行了更详细的讨论。

<sup>3</sup>参见Firoozi等（2025）关于机器人AI基础模型的研究。Rivière和Denain（2026）讨论了AI赋予机器人的能力。另见Agaskar等（2025）和Hwang等（2025）关于仓储和驾驶领域AI驱动机器人的研究。AI还可以加速机器人技术的创新步伐；参见Cockburn等（2019）、Wang等（2023）和Davidson等（2026）。

<sup>4</sup>参见Baptista等人（2026年）和Goldman（2026年）关于机器人领域可能出现的“ChatGPT时刻”的研究。另可参考摩根士丹利研究部门（2024年）及麦肯锡公司（2026年）的预测。

<sup>5</sup>机器人投资数据来自2022年年度资本支出调查（美国人口普查局，2024年）。Yotzov等人（2026年）在2025年11月对美国企业高管进行的调查显示，13%的企业目前正在使用机器人技术，而22%的企业预计在调查后的三年内将使用，按就业人数加权计算。英国、德国和澳大利亚的预期使用情况大致相同。

<sup>6</sup>参见Robbins（2026）关于人形机器人初创企业投资的研究，以及Ewing（2026）关于大型汽车制造商使用人形机器人的努力。

<sup>7</sup>例如，有些机器人仅使用摄像头，而另一些则使用触摸传感器。可以参考Brooks (2025)关于这些方法的研究，以及Andrychowicz等人（2020）和Suresh等人（2024）关于视觉和触觉机器人的研究。

<sup>8</sup>有关人形机器人市场概况，请参阅Counterpoint Research (2026)；目前大多数人形机器人用于娱乐和数据收集。关于人形机器人在汽车工厂的应用，请参阅BMW集团 (2026)。

<sup>9</sup>我们的分类体系基于劳动经济学和职业分析领域的悠久传统。O*NET的前身《职业名称词典》通过“数据/人员/物品”来分类工作。可参考Fine（1955）、Fine和Wiley（1971）、Autor等人（2003）、Acemoglu和Autor（2011）以及Deming（2017）。

<sup>10</sup>机器人的精确定义各不相同。我们在暴露提示符 (附录 F.3) 中描述了机器人，并依赖Claude来判断哪些机器符合这一标准。国际标准化组织将机器人定义为 “一种程序化的驱动机制，具有一定程度的自主性来执行运动、操作或定位”，自主性是 “基于当前状态和感知执行预期任务的能力，无需人为干预”(ISO 2021)。

<sup>11</sup>我们关注当今机器人能做什么，与Eloundou等人（2024）的研究类似，他们通过2023年大语言模型能够加速的任务来衡量人工智能的暴露程度。其他关于人工智能暴露程度的测量方法则见于Massenkoff和McCrory（2026）的研究。

<sup>12</sup>参见Autor (2015)关于“环境控制”作为自动化瓶颈的研究，以及Autor等人（2020）关于集成程度如何减缓机器人应用的研究。美国国家标准与技术研究院关于机器人技术的经济影响的报告强调了机器人在非结构化环境中的能力；详见Link等人（2016）第6节。Kober等人（2013）、Ibarz等人（2021）和Kim等人（2025）讨论了机器人性能如何适用于新任务和环境。参见Firoozi等人（2025）关于机器人基础模型与专业机器人控制系统之间的比较研究。关于机器人操作进展的调查，请参阅Kemp等人（2007）和Kroemer等人（2021）。有关操作基准的更多信息，请参考Pumacay等人（2024）的研究。关于复杂环境中机器人能力的清单，请参阅Rivière和Denain（2026）的研究。

例如，Mason（2018）和Tedrake（2026）探讨了机器人操控物体所需具备的复杂技能。

例如，Madrigal（2017）研究了前空军基地的一个模拟小镇，密歇根大学（2015）则研究了类似设施——Mcity。

<sup>15</sup>我们的评分确实将今天的任务E3以及版本为2008年数据的任务E1纳入了评估中（见附录B）。与我们的评分标准一样，非结构化环境中的表现也影响自动驾驶汽车的性能标准；参见SAE国际公司（2021年）的研究。

<sup>16</sup>莫拉韦克（1988）特别强调了这一点。另见波拉尼（1966），该观点在奥托尔（2015）关于自动化的研究中也有应用。

<sup>17</sup>附录A.4展示了我们暴露度测量方法的各种变体；这些变体产生的职位按暴露度排序结果相似。

<sup>18</sup>参见Built Robotics Exosystem（2026年）。

<sup>19</sup>根据2020–2024年美国社区调查中的常规每周工作小时数对不同职业进行加权后，结果仍然相似。

<sup>20</sup>人类也在受控环境中工作：诸如“将药物或药品供应品送达患者、护理站或手术室”等任务在医院和诊所进行。在附录A.4中，我们通过机器人可以执行任务的位置与人类执行任务的位置之间的差距来衡量机器人的暴露程度。这产生了几乎相同的职业暴露排名。

<sup>21</sup>《机器人报告》（2024年）。

<sup>22</sup>参见波士顿动力公司的Stretch产品。

<sup>23</sup>参见Pallottino（2026）。

图4中的就业数据来自BLS OEWS，因此共享出行服务中的独立承包商未被计入出租车司机就业统计中。

<sup>25</sup>早期证据表明，接触自动驾驶拼车服务的司机工资有所下降。参见Gridwise (2025)和Yu等人(2026)的研究。

<sup>26</sup>参见亚马逊的Vulcan机器人。

<sup>27</sup>参见Badger Marty和Simbe Tally。

<sup>28</sup>请参阅Telexistence TX SCARA。

<sup>29</sup>参见Canvas干墙机器人。

<sup>30</sup>参见AMP Cortex（Waste360，2023年）。

<sup>31</sup>限制在体力工作（至少一半工作时间为体力工作）的工人，薪酬仍然较低，教育程度较低，女性比例较低，西班牙裔比例较高，失业比例较高，尽管大多数差距相对较小。

<sup>32</sup>例如参见Massenkoff和McCrory（2026）。

<sup>33</sup>Deming (2017)和Frey与Osborne (2017)。

<sup>34</sup>过去几十年来对自动化和劳动力市场的分析通常更关注计算机与软件技术而非实体自动化。例如，Autor等人（2003）研究了计算机化对就业的影响，而Acemoglu和Restrepo（2020）则指出到目前为止机器人对美国就业的总影响有限。Svanberg等人（2024）则估算了实现计算机视觉任务自动化的成本。

<sup>35</sup>我们指示Claude包含机器人本身的成本、配件、集成与安装、维护与服务、软件、能源及其他运营成本、监督与操作、保险以及生命周期结束后的退役费用，以及其他任何成本。Claude以估计的资本成本对固定成本进行年度化计算。

我们通过将BLS职业工资乘以BLS员工薪酬成本调查中各职业群体薪酬与工资加带薪休假总和的比例来估算总薪酬。总薪酬包括带薪休假、补充薪酬、保险、退休和储蓄，以及法律要求的雇主支付款项，如FICA和失业保险。

<sup>37</sup>关于任务模型中的自动化问题，可以参考Zeira（1998）、Acemoglu和Autor（2011）以及Acemoglu和Restrepo（2018）的研究。

<sup>38</sup>在这些比较中，机器人可能比人工成本更低，但只能完成少数任务。例如，档案管理员需要完成两项物理工作；唯一与机器人相关的任务就是“保存记录、文件和物品，根据需要将记录复制成电影、录像带、音频磁带、磁盘或计算机格式”。我们估计机器人每年完成这项任务的成本为5,500美元。档案管理员大约8%的时间用于这项工作，其平均总薪酬为85,000美元，因此这项工作的劳动力成本每年为6,800美元。对于这项任务而言，机器人具有成本竞争力，但自动化一项任务不太可能取代档案管理员的工作。

<sup>39</sup>被引用的机器人和系统包括道格拉斯顶装箱包装机（包装）、波士顿动态公司的Stretch以及阿吉利特机器人公司的Digit（物料搬运）、机器视觉检测站（检测）、康比机器人随机箱立放机（纸箱组装）、打印贴标机（贴标）以及3M-Matic随机箱封口机（封口）。

例如参见Honerkamp（2026）和Lung（2026）。

BLS就业预测项目2025-35年预测数据，2026年8月第41项。包装工人和包装包装工在职业流失中排名第11位，低于狱警和监狱看守以及9种销售和办公职业（SOC“高级汇总”是指第41项和第43项群体）。BLS OEWS的2015年和2025年就业数据。

<sup>42</sup>例如可以看看 Path Robotics AW-3自主焊接设备。

<sup>43</sup>尽管清洁机器人可以工作更长时间，但其速度却比人类慢10倍。参见Rivière和Denain（2026）的研究。

<sup>44</sup>这一数字包括轮胎制造工和包装工。在这些职业中，至少95%的工作时间任务都由机器人完成，而机器人的成本低于工人所获得的总报酬。

<sup>45</sup>参见Davidson和Hadshar（2025）以及Denain和Rivière（2026）。

<sup>46</sup>对比 Eloundou等人（2024年）对计算机程序员和诗人、歌词作者及创意作家进行的大型语言模型接触情况：程序员在第25位被人类评估者提及，在大型语言模型评估者中排第6位；而诗人、歌词作者及创意作家则分别在第11位和第14位被人类提及，在大型语言模型评估者中同样如此。这两种职业的接触程度相当，但人工智能开发者将更多精力投入到编码工作，而非创意写作。
---

## 致谢

詹姆斯·阿克尔、泰丝·科特、肖尔托·道格拉斯、亚当·法里纳、梅根·贾科贝蒂、瑞安·赫勒、约翰内斯·赫尔姆勒、佐伊·希齐格、本·琼斯、查德·琼斯、安东·科里内克、扬·莱克、伊娃·柳比奇、彼得·麦克罗里、凯莉·珀森、萨拉·波拉克、桑提·鲁伊斯、西蒙·萨赫尔、莫妮卡·图霍夫斯卡、王正东、希瑟·惠特尼、内森·威尔默斯、金·威西。

## 引用

```
@online{legateyang2026robots,
 author = {Legate-Yang, Russell and Massenkoff, Maxim},
 title = {What work can robots do?},
 date = {2026-09-30},
 year = {2026},
 url = {https://www.anthropic.com/research/what-work-can-robots-do}
}
```
