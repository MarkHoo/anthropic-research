---
title: "机器人能做什么工作？"
lang: zh
source: "https://www.anthropic.com/research/what-work-can-robots-do"
published: 2026-09-30
updated: 2026-11-13T17:02:43.430Z
categories: ["economics"]
tags: ["Robotics", "Labor market", "Economic Futures", "Measurement and mitigation"]
---

# 机器人能做什么工作？

> 发布时间：2026-09-30 ｜ 分类：经济学

**摘要：** 我们构建了一个指数，衡量当今机器人能多好地完成美国的工作任务。机器人已经能做四分之三的体力任务，但大多限于有限场景，而其中仅 0.3% 具有成本竞争力。

> 原文：[https://www.anthropic.com/research/what-work-can-robots-do](https://www.anthropic.com/research/what-work-can-robots-do)

## <b>关键发现</b>

- 我们提出一个机器人暴露度指数，基于当今机器人能多好地完成工作任务。
- 我们把机器人定义为能感知并行动的自主机器。机器人能完成美国四分之三的体力任务，占工作时间的 34%，但大多限于有限场景。受机器人暴露的劳动者更可能是男性、教育程度较低、薪酬较低。例如驾驶和仓库工作对现有机器人暴露度高；护理和一般维修工作则不高，因为如今的机器人即使在高受控环境下也几乎做不了它们的工作。
- 总体而言，按工作时间计约 80% 的工作任务暴露于机器人或 LLM。机器人做 LLM 做不了的工作。剩余未暴露的工作高度依赖人际互动，或需要当今机器人不具备的体力技能。
- 虽然机器人如今能做大多数体力工作任务，但它们比人力昂贵得多。机器人仅在 0.3% 的工作任务上具有成本竞争力。若机器人价格下降遵循过去趋势，这一比例要 40 年才能达到 10%。除价格外，能力、偏好与监管等因素对机器人自动化构成进一步障碍。
- 过去 50 年间，更易受机器人暴露的工作，其工资与就业下降幅度大于其他工作。与此同时，工作暴露度在增长：每一年，机器人都能做大约 2% 它们此前做不了的体力工作。

## <b>引言</b>

大语言模型的进步，引发了自动化大范围工作的可能性。但许多工作是体力性的。AI 对经济的影响，部分将取决于机器人技术。¹

预测机器人进步的速度很难，但我们认为，枚举当今的能力可以洞察未来几年。我们用 Claude 评估当今机器人能多好地完成工作任务，从而构建一个工作对机器人的暴露度指标。当机器人能在更少受控环境下做更多任务时，一项工作暴露度更高。当机器人能以比人类工人更低的成本完成同样任务时，它就具有成本竞争力。

我们发现机器人已能完成美国 74% 的体力任务，占工作时间的 34%。机器人与 LLM 加起来，使除五分之一外的所有就业都被暴露。

但我们也为采纳发现显著障碍：多数机器人需要高度结构化的环境，且仅 0.3% 的工作具有成本竞争力。若机器人价格下降遵循过去趋势，这一比例要 40 年才仅达到 10%。成本之后，主要障碍是能力，例如解开缠结电线所需的灵巧性。人类偏好与监管进一步限制了机器人在相当一部分任务上的采纳。

我们的核心前提是，当机器人如今已能做某项工作时，该工作更可能受到影响。一项跨越 50 年的回测验证了这一方法：从 1977 年到今天，更易受现有机器人暴露的工作，在之后数十年经历了工资与就业下降。

若历史可作指引，出租车司机和仓库打包工将比护士和机械师更早看到变化。我们预期体力工作将首先在机器人已有立足之地的地方被自动化。

## <b>当今与未来的机器人</b>

如今多数机器人在工厂等受控环境中运行。机器人通常需要被编程才能与物理世界互动，而人类能适应工作环境。这一直是商业可行机器人的主要障碍。² 但 AI 帮助机器人解读并响应周围环境，使仓库机器人和自动驾驶车辆能与人类并肩运行。³

许多观察者预期 AI 会快速提升机器人能力。⁴ 虽然机器人支出仍仅约占美国设备总投资的 1%，但商业调查显示美国机器人采纳三年内可能近乎翻倍。⁵ 而企业正投资数十亿美元开发能与人类身体能力匹敌的 AI 驱动机器人。⁶

很难精确预测这些努力将如何影响工作与生产力。按当前机器人任务覆盖度对职业做的<i>排序</i>，能提示影响将首先出现在何处。机器人应先影响它们已能做的工作，而非那些只有借助新技术、且在某些情况下还要配套监管才能做的工作。当前能力也具体可测，而对未来能力的预测必须押注哪些技术会成功。⁷ 仍在开发中的机器人支持我们聚焦当前暴露：企业正在汽车工厂和仓库测试人形机器人——这些是机器人已很常见的结构化环境。⁸

## <b>衡量暴露度</b>

我们的分析使用 O*NET 数据，这是一个约 900 种职业的数据库，关联约 19,000 项工作任务描述。我们识别出一组我们认为没有机器人就无法自动化的体力工作任务。为此，我们让 Claude 按一套衡量体力、认知与人际工作要求的评分标准，对任务描述打分。⁹ 「挖沟」是体力任务；「教舞蹈学生」也是，尽管它还需要认知与人际技能。虽然打字员用手「使用加法机或计算器计算并核对报表、请购单或账单上的总数」，但这项任务不算。附录 A 给出细节，附录 F 列出我们的提示词。

我们的任务级机器人暴露度指标会问：机器人如今能否执行这项任务，如果能，在什么条件下？我们把机器人理解为能感知并行动的自主机器，包括扫描汽车以调整喷头的洗车机，但不包括由外科医生完全控制的遥操作手术机器。¹⁰ 我们按机器人执行任务所需的工作环境类型来衡量暴露程度。¹¹

具体而言，我们按机器人能在哪里执行每项任务，把任务分为暴露度递增的四层：

- E0：机器人无法执行任务。
- E1：机器人能在专门建造的机器人工作环境中执行任务，如工厂装配线。
- E2：机器人能在结构化的类人工作设施中执行任务，如物流仓库。
- E3：机器人能在非结构化环境中执行任务，如城市道路。

图 1 也展示了这套评分标准。

![图 1：任务机器人暴露度评分标准 被识别为体力的任务按这套机器人暴露度标准评级。例如，在仓库里从卡车卸货这项任务，如果有仓库机器人能做，就评为 E2。](../../media/c956f5d3d7a1.webp)

<em><b>图 1：任务机器人暴露度评分标准
</b>被识别为体力的任务按这套机器人暴露度标准评级。例如，在仓库里从卡车卸货这项任务，如果有仓库机器人能做，就评为 E2。</em>

我们认为环境控制是近期自动化风险的一个良好衡量。因为机器人难以适应不可预测的环境，多数已部署机器人在工程化环境中工作，如在装配线上给汽车喷漆。虽然这些困难被认为过去拖慢了体力自动化，但 AI 驱动的机器人能更好地适应环境。¹²

为确定暴露度，我们指示 Claude 搜索与每项任务相关的具体机器人，评估其能力与运行环境，并直接引用来源。我们询问机器人在该任务典型工作环境的、结构化程度更高或更低版本中能否执行任务。让机器人做看似简单的任务（如把碗碟放进洗碗机）需要许多复杂的体力技能，因此只计已被演示的机器人能力。¹³ 机器人还必须以与人类相当的水平完成任务，考虑可靠性、错误率与速度。

例如，2010 年代初自动驾驶汽车无法在真实道路上「驾驶出租车或私家车运送乘客」。但它们确实在为测试而建造的模拟城镇中行驶，这是通向当今自动驾驶车辆的一步。¹⁴ 我们的评分标准当时会把载客驾驶评为 E1（机器人能在专门建造的机器人工作环境中执行任务），如今评为 E3（在非结构化环境中）。¹⁵

这套评分标准需要做许多判断。O*NET 的任务陈述往往简略，省略了可能对人类容易、对机器人很难的细节。¹⁶ 为更具体地描述工作，我们引出当今任务如何执行、多频繁发生的详细例子。Claude 随后用网络搜索评估机器人能力，为这些例子的暴露度打分。引用的来源必须展示机器人部署、商业销售或演示；若省略依赖演示的评级，结果相似。任务暴露度按多数规则设定：机器人在至少半数任务例子（按时间加权）中能执行任务的最不结构化环境。¹⁷

以「挖沟」任务为例。我们先让 Claude 提供描述工人如今如何执行该任务及频率的例子。例如 Claude 估计 25% 的情况下，这项任务需要「在开阔地面切出一条线性沟渠」。另外 20% 的情况下，需要「在现有埋地管道、输送管线、电缆和导管周围小心手动挖掘」。这些活动需要不同种类的体力能力，线性沟渠需要导航与力量，而管道周围手挖需要精细动作灵巧性与感知。

Claude 把第一个例子评为 E3，引用了一套改造液压挖掘机以自主挖沟的控制系统。¹⁸ 如今机器人无法在埋地管道周围小心挖掘，因此后一个例子在 E0 未暴露。「挖沟」的更多例子更接近小心挖掘而非线性开沟，因此总体上这项任务在我们的评级中未暴露。

图 2 给出任务评级示例，以及来自我们暴露度提示词的每一暴露层的更完整描述和一个支持该评级所引用的机器人。我们还计算各层体力任务的占比：此处及全文，每项任务按从事它的工人数、以及他们花在它上面的工作时间比例加权，后者由 Claude 估计。¹⁹

![Figure 2: Example task exposure ratings Levels of robot exposure are as described in the prompt we use to rate exposure with Claude. Exposure is rated for 7,594 job tasks classified as physical. Physical task shares in column 2 weight tasks by the fraction of time spent on each task in an occupation (estimated with Claude) and that occupation’s employment (BLS, 2025). For example, the RelayRx robot delivers drugs in hospitals. Hospitals are structured human workplaces, so the task “Deliver medications or pharmaceutical supplies to patients, nursing stations, or surgery” is rated E2. Tasks rated E2 make up 22% of physical tasks by working time.](../../media/85c4c9c2fc80.webp)

<em><b>Figure 2: Example task exposure ratings</b>
Levels of robot exposure are as described in the prompt we use to rate exposure with Claude. Exposure is rated for 7,594 job tasks classified as physical. Physical task shares in column 2 weight tasks by the fraction of time spent on each task in an occupation (estimated with Claude) and that occupation’s employment (BLS, 2025). For example, the RelayRx robot delivers drugs in hospitals. Hospitals are structured human workplaces, so the task “Deliver medications or pharmaceutical supplies to patients, nursing stations, or surgery” is rated E2. Tasks rated E2 make up 22% of physical tasks by working time.</em>

机器人做不了的任务（E0）按估计工作时间约占体力任务的四分之一。这些任务需要机器人难以具备的体力技能，如「使用涂抹器或刷子漂白、染色或给头发着色」所需的精细动作灵巧性，以及「搭建脚手架或梯子以在地面以上组装结构」所需的力量、平衡与移动能力。

机器人能在专门建造环境中做一半的体力任务，但在更广泛场景中不行（E1）。食品准备机器人在传送带上包装即食餐，带 AI 的新型号能适应不同食材、份量和托盘，因此「按患者饮食把食物组装进餐盘」任务评为 E1。

另有 22% 的体力任务，机器人能在结构化的类人工作场所完成（E2）。例如医院配送机器人「把药品或医药用品送达患者、护理站或手术室」。如今机器人只能在非结构化环境（E3）做 2% 的体力任务。这些常涉及驾驶，由自动驾驶汽车、拖拉机及其他车辆完成。²⁰

我们随附的数据发布包含 Claude 对所有已评级任务的推理与引用来源。例如 Claude 把「在平面、垂直或头顶位置焊接部件」评为 E1，并引用一篇关于 AI 驱动焊接机器人的文章：「Path Robotics 表示其两个焊接单元都能自主焊接钢制部件，并部署在美国和加拿大的制造车间。」²¹

我们为工作定义一个机器人暴露度指数，它把一项工作的任务暴露度评级在 0–3 量表上取平均。该指数随暴露任务占比和机器人在这些任务上的能力上升，并按估计工作时间对任务加权。

理想的暴露度指数应能完美预测未来几年机器人自动化。由于我们无法向前看，我们转而尝试用关于工作与任务描述的历史数据验证我们的指标。我们对 1977 年以来若干年份的机器人暴露度评级，并把暴露度与工资和就业变化关联。当一项工作更易受机器人暴露时，其工资与就业在之后数十年下降，即便在考虑行业趋势及其他潜在混淆因素后也是如此。这些结果详见附录 B，让我们对指标预测未来工作扰动的能力有一定信心。

## <b>机器人能做什么工作？</b>

图 3 总结了美国经济中所有工作任务的机器人暴露度，按花在每项任务上的估计时间比例及该职业的就业人数加权。按工作时间计，认知与人际工作占任务的 54%。其余 46% 的任务是体力任务。作为全部任务的份额，约 12% 如今任何机器人都做不了（E0），23% 机器人能在专门建造环境中做（E1），10% 能在结构化的类人工作场所做（E2），1% 能在非结构化环境中做（E3）。计入任何暴露层级，74% 的体力工作、即全部工作的 34%，机器人在某些条件下能做。

![图 3：按机器人暴露度划分的工作任务 所有工作任务都包括在内。任务按某职业花在每项任务上的时间比例及该职业就业人数加权。机器人暴露度只对被识别为体力的任务评级。例如，23% 的工人时间花在机器人能在专门建造环境中做的任务上。各类别示例任务：授课、设计系统（认知与人际）；羁押人员、提供急救（E0）；配药、组装电子产品（E1）；清洁地板、搬运仓库货物（E2）；调节田间灌溉、空中巡检财产，以及驾驶——机器人能在非结构化环境中执行（E3）。就业数据来自 BLS（2025），我们用 Claude 估计职业在各项任务上的时间。](../../media/8d349124875f.webp)

<em><b>图 3：按机器人暴露度划分的工作任务</b>
所有工作任务都包括在内。任务按某职业花在每项任务上的时间比例及该职业就业人数加权。机器人暴露度只对被识别为体力的任务评级。例如，23% 的工人时间花在机器人能在专门建造环境中做的任务上。各类别示例任务：授课、设计系统（认知与人际）；羁押人员、提供急救（E0）；配药、组装电子产品（E1）；清洁地板、搬运仓库货物（E2）；调节田间灌溉、空中巡检财产，以及驾驶——机器人能在非结构化环境中执行（E3）。就业数据来自 BLS（2025），我们用 Claude 估计职业在各项任务上的时间。</em>

机器人能在经济的许多领域做体力任务。自主移动仓库机器人驶向装卸码头和拖车内部。它们用吸盘抓取包裹并装上移动传送带。²² 因为这些机器人在结构化的类人工作场所导航，许多仓库任务评为 E2，如「用手或使用卡车、拖拉机或其他设备，把货物、库存或其他物料在存储或生产区、装卸码头、配送车辆、船舶或集装箱之间搬运」。导航与搬运的进步，使这类机器人在物流与运输中变得常见。²³

图 4 显示按我们机器人暴露度指数排名前 10 的暴露职业。这 10 个职业中，9 个是车辆操作员。驾驶工作引用的机器人包括自动驾驶汽车、拖拉机、卡车和摊铺机。出租车司机以 2.2 的指数居暴露度首位。²⁴ 由于驾驶占工作的大部分，其按工作时间计的中位任务暴露于 E3，而「吸尘清洁汽车内外并清洗抛光外部」等辅助任务机器人能做，但需在比开放道路更结构化的环境中。自动驾驶车辆尚未大规模颠覆驾驶工作，但其能力表明这些工作比其他工作面临更高的自动化风险。²⁵

![图 4：暴露度最高的职业 暴露度范围从 0（没有任务能由机器人完成）到 3（每项任务都能由机器人在非结构化环境中完成）。工作暴露度按花在每项任务上的时间加权平均任务暴露度。每个职业列出一个高度暴露的任务及一个能执行该任务的所引用机器人。显示就业至少 2 万的暴露度最高 10 个职业。例如，对班车司机与专职司机的工作任务暴露度取平均，得到 3 分制中的 2.0。Claude 引用 Waymo 自动驾驶车辆执行其部分任务。就业数据（BLS 2025）有时合并多个 O*NET 职业名称；我们像对回收与再生工人那样，把其就业人数平分。我们用 Claude 估计任务时间要求。](../../media/d038623832be.webp)

<em><b>图 4：暴露度最高的职业</b>
暴露度范围从 0（没有任务能由机器人完成）到 3（每项任务都能由机器人在非结构化环境中完成）。工作暴露度按花在每项任务上的时间加权平均任务暴露度。每个职业列出一个高度暴露的任务及一个能执行该任务的所引用机器人。显示就业至少 2 万的暴露度最高 10 个职业。例如，对班车司机与专职司机的工作任务暴露度取平均，得到 3 分制中的 2.0。Claude 引用 Waymo 自动驾驶车辆执行其部分任务。就业数据（BLS 2025）有时合并多个 O*NET 职业名称；我们像对回收与再生工人那样，把其就业人数平分。我们用 Claude 估计任务时间要求。</em>

一个职业可能涵盖多种工作环境。在美国，机器人可能只在某些环境中运行，而国外机器人有时覆盖全部环境。例如，理货员和订单填充员在零售店和仓库做「把新货或转运商品上架到货架、架子、箱、柜和桌面」这项任务。在美国仓库，带触摸传感器的 AI 机器人拣选并存放商品。²⁶ 在美国零售店，移动机器人扫描空货架，但必须提醒人类补货。²⁷ 日本便利店的机器人自己给冰箱补货。²⁸ 因为理货机器人要求把物品带到它附近，这项任务评为 E1。我们估计理货员 70% 的时间花在像这样评为 E1 的任务上，另有 16% 花在评为 E2 的任务上。总体上，他们在机器人暴露度指数上得 1.0。

一项工作若许多任务中度暴露，或某些最耗时的任务高度暴露，就可能受到机器人暴露。比较完成干墙的接缝工（暴露度指数 1.6）与分拣回收物的回收再生工人（暴露度指数 1.7）。

接缝工的任务在未暴露与高度暴露之间分化。修建内墙的工人用纸带和一种叫「泥」的膏体，抹平干墙板上的接缝、接头和螺钉。泥和纸带是脏乱材料，因此机器人无法执行「把纸带压在接头上，使纸带嵌入密封膏并封住接头」这项任务。第一层纸带干燥后，工人「再涂几层以填洞并使表面光滑」。这项任务评为 E3：一台自主干墙机器人用 AI 扫描墙面、喷涂更多密封层，干燥后打磨墙面。²⁹ 总体上，按工作时间计，41% 的接缝工任务暴露于 E3，另有 26% 机器人做不了。

相比之下，对回收再生工人，机器人按工作时间能在 E2 层级完成超过四分之三的任务。仅 8% 的工作时间未暴露。例如带计算机视觉和吸盘抓手的机器人能做「把金属、玻璃、木材、纸张或塑料等材料分到适当的回收容器」这项任务。³⁰ 这些机器人代替工人从传送带上拣选回收物，因此这项及其他任务评为 E2。

机器人对接缝工的特定任务能力很强，而对回收工人暴露更广，但机器人适应性较差。接缝工的脏乱任务可能成为自动化的瓶颈。也有可能最大的回收设施较早使用机器人，较小设施较晚采纳。无论哪种，若广泛部署，机器人似乎都可能改变这两项工作。

## <b>暴露工作的特征</b>

在确立我们的暴露度指标后，我们现在考虑暴露度对劳动力市场可能意味着什么。

图 5 比较机器人暴露度指数最高五分之一的工人与未暴露工人（后者约占另外 20% 的工作）。2020–2024 年美国社区调查数据显示，高暴露工人是女性的可能性低 20 个百分点，是西班牙裔的可能性高 16 个百分点。这些工人拥有学士及以上学位的可能性低 55 个百分点，每小时收入约少 30 美元，失业率则高出一倍多。³¹

劳工统计局汇编的职业要求统计也显示，受机器人暴露的工作更可能需要搬运重物、在极端高温或危险污染物附近工作。这种暴露模式在许多方面与 LLM 的典型发现相反。³²

![图 5：按机器人暴露度划分的职业特征 暴露度最高的工人是机器人暴露度指数最高五分之一的工人；未暴露工人暴露度为零，约占另外 20% 的工作。人口、教育与劳动力市场数据来自 2020–2024 年美国社区调查，工会会员资格与执照除外。工会会员资格来自 Hirsch 等人（2026）为 2020–2024 年当前人口调查编制的统计。执照数据来自 2025 年 BLS 职业要求调查，体力要求与工作环境变量同样如此（某些职业来自 2023 年调查）。统计按就业加权。](../../media/42dcba92f391.webp)

<em><b>图 5：按机器人暴露度划分的职业特征</b><i>
</i>暴露度最高的工人是机器人暴露度指数最高五分之一的工人；未暴露工人暴露度为零，约占另外 20% 的工作。人口、教育与劳动力市场数据来自 2020–2024 年美国社区调查，工会会员资格与执照除外。工会会员资格来自 Hirsch 等人（2026）为 2020–2024 年当前人口调查编制的统计。执照数据来自 2025 年 BLS 职业要求调查，体力要求与工作环境变量同样如此（某些职业来自 2023 年调查）。统计按就业加权。</em>

## <b>机器人与 LLM 暴露</b>

接下来我们分析机器人是否把工作扰动风险扩展到 LLM 单独带来的风险之外。借鉴 Eloundou 等人（2024）与 Massenkoff 和 McCrory（2026），我们比较两种职业暴露度指标：

- LLM 暴露：LLM 能把所需时间减半的工作任务占比（在我们[先前的工作](https://www.anthropic.com/research/labor-market-impacts)中称为理论能力）。
- LLM 与机器人暴露：暴露于 LLM 或机器人任一方的任务占比，对每项任务取 LLM 暴露度与 E1+ 机器人暴露度中的较高者。

机器人与 LLM 暴露度评级衡量的概念略有不同，但都表明技术能完成给定任务的大部分。虽然在实际工作中整合 LLM 与机器人可能带来新挑战或催生新能力，这两项指标仍基于当今能力，对工作暴露度提供了初步洞见。

图 6 绘出仅 LLM 的工作暴露度（蓝色）与 LLM 加机器人的暴露度（橙色），按宽泛职业类别分组。机器人暴露的工作比 LLM 单独暴露的更多、种类不同。虽然运输与搬运任务中不到 15% 暴露于 LLM 单独作用，但加上机器人后约 90% 的这类任务被暴露。类似地，机器人把办公室与行政支持工作（主要涉及计算机工作和轻体力任务）的暴露度提高到近 100%。总体而言，约一半工作暴露于 LLM 单独作用，但考虑机器人后升至 81%。

![图 6：按职业组划分的 LLM 与机器人暴露度 LLM 暴露度是 Eloundou 等人（2024）中评为暴露的任务占比（正 𝛽）。职业对 LLM 与机器人的暴露度，在此基础上加上评为 E1 或更高机器人暴露的任务。职业组是两位数的 SOC 代码，组均值按任务时间份额与就业加权。例如在保护服务职业中，31% 的工作任务暴露于 LLM，61% 暴露于 LLM 或机器人。就业数据来自 BLS（2025）。我们用 Claude 估计任务时间份额。](../../media/d03a19ff8149.webp)

<em><b>图 6：按职业组划分的 LLM 与机器人暴露度</b>
LLM 暴露度是 Eloundou 等人（2024）中评为暴露的任务占比（正 𝛽）。职业对 LLM 与机器人的暴露度，在此基础上加上评为 E1 或更高机器人暴露的任务。职业组是两位数的 SOC 代码，组均值按任务时间份额与就业加权。例如在保护服务职业中，31% 的工作任务暴露于 LLM，61% 暴露于 LLM 或机器人。就业数据来自 BLS（2025）。我们用 Claude 估计任务时间份额。</em>

如今 LLM 与机器人做不了什么工作？以个人护理与服务工作为例，约 40% 的任务被暴露。面对面的社会互动与对人类的身体接触，对这类工作很重要，而 LLM 与机器人都难以做到。这个例子表明，高度人际化的工作，或需要精细操作的工作，可能较不易受近期自动化影响。³³ 安装与维修、医疗支持、社区与社会服务等职业组也符合这一模式，暴露度相对较低。虽然 LLM 与机器人如今做不了这些任务，但没有任何职业组整体暴露度低于 40%。随着技术进步，随着时间推移可能出现新型自动化。

未暴露任务也有助于描述什么使工作难以自动化。我们把文本相似的未暴露任务陈述分组，让 Claude 描述它们（附录 C.1）。如今未暴露于 LLM 或机器人的任务往往是实操性和面对面的，有时受到监管。医疗任务常兼具这些特征，如「给患者给药并监测患者的反应或副作用」。

在附录 C.2 中，我们研究哪些障碍最可能阻止体力任务自动化。我们让 Claude 判断，如今哪些障碍若不解决，会阻止机器人完成每项体力任务（无论暴露与否）的相当一部分。我们把它们归为四类：能力、人类偏好、监管与成本。对受能力限制的任务，我们让 Claude 从操作、规划与推理、移动与力量、感知中选出最重要的缺失技能。

我们发现能力与成本是机器人采纳的最大障碍。能力阻止约 70% 体力任务的采纳。操作能力尤为突出：除非机器人在触摸和处置物体上变得更熟练，否则一半的体力任务不会被大规模自动化。规划和推理技能的不足——AI 最可能改善的方面——限制了 8% 体力任务的机器人自动化。对几乎所有任务，成本也都需要下降。

我们的估计表明，如今的监管会不允许机器人执行 14% 的体力任务。监管对医疗、保护服务和教育任务很重要，但对食品准备、清洁、生产、建筑、维修和物料搬运任务影响较小，后者约占体力工作的一半。人类偏好阻碍了四分之一任务上的机器人。这可能是因为人们不信任机器人（去「给儿童穿衣和换尿布」），或因为他们重视社会互动（去「迎接客人、引他们入座、递上菜单和酒单」）。

如果机器人能力快速发展，这些结果意味着什么？约 30% 的体力任务受偏好或监管限制。若机器人变得能力足够且具成本效益，这将使多数体力工作被暴露，尽管其余部分可能成为拖累总体生产力加速的薄弱环节。能力进展不均也可能放慢采纳，如果机器人变得更聪明却仍不能像人类那样处置物体。尽管如此，更好的机器人也可能减少对自动化的抵触，例如缓解安全顾虑。接下来我们转向机器人成本——这些估计中最常见的障碍。

## <b>机器人成本与采纳</b>

虽然机器人如今能做多数体力工作，但让它们去做可能并不经济。用昂贵硬件制造的机器人，不像软件或 LLM 那样容易复制和分发。与评估能力但不评估成本的 LLM 暴露度指标相比，区分暴露于具成本竞争力机器人的工作尤其重要。³⁴

对每项暴露任务，我们基于暴露度指标中引用的具体机器人，估算机器人执行该任务的年度成本。我们提示 Claude 用网络搜索和每项任务引用的机器人列表来估计成本。自动化一项 E1 暴露任务可能需要重新设计工作场所以适应机器人，而执行 E3 任务的机器人可能需要昂贵的传感器在非结构化环境中导航。

估计涵盖部署机器人执行每项任务的全部成本。³⁵ 为使机器人与人力成本可比，我们先让 Claude 估计一个人类工人通常一年在一项任务上产出多少。例如「擀、揉、切或整形面团」的面包师，估计每年产出 180,000 个成型面点。Claude 随后估计机器人产出同样产量需要多少成本。因为面包师在不同环境中做这项任务，Claude 在零售、中型和工业面包房之间平均机器人部署成本。固定成本按硬件寿命与货币时间价值折算为年值。

这样计算，机器人执行任务的成本可与工人工资比较。若一项任务的机器人成本低于其人力成本，我们就说它暴露于具成本竞争力的机器人；人力成本按该职业从 BLS 获得的总报酬、乘以花在该任务上的时间比例计算。³⁶ 标准经济模型预测这些任务会被自动化，不过考虑到采纳摩擦与成本不确定性，这一指标更具提示性。³⁷ 细节与机器人任务成本的计算实例见附录 D.1。

机器人常执行多项工作任务，但我们估计的是某职业中单项任务的成本。简单相加任务成本可能重复计算机器人，或低估真实部署中的协调成本。我们按职业汇总，向 Claude 提供任务成本估计并要求给出一个净除冗余与新增项的总成本。若这一机器人总成本低于该职业总报酬乘以花在机器人可做任务上的时间比例，我们就说该职业暴露于具成本竞争力的机器人。³⁸

图 7 显示五个高度体力化的工作，以及机器人执行其暴露任务的成本估计。打包工与包装工是暴露于具成本竞争力机器人的最大职业。做打包工与包装工的任务需要几种机器人，包括打包容器、在仓库搬运物料、目视检查货物、竖起纸箱、打印并贴标签、封箱。³⁹ 这些机器人估计购置与安装成本超过 200 万美元，但替代约 14 名工人的年度工作。固定成本按约 10 年使用寿命、8% 资本成本分摊。运营费用（如维护、兼职人工监督与能源）使年度成本达到约 45,000 美元，即每年替代一名人类工人。由于打包工与包装工 97% 的时间花在机器人可做的任务上，且薪酬约 49,000 美元，机器人做这些工作每年约便宜 2,500 美元。

![图 7：体力职业的机器人成本 就业与总报酬使用 BLS 数据（OEWS 2025、ECEC 2026）。暴露任务是该职业处于 E1–E3 暴露度的任务占比，按估计花在每项任务上的时间加权。Claude 估计各职业机器人执行暴露任务的年度成本。成本包括折算为年值的固定成本与可变成本。最后一列列出纳入每项成本估计的一个机器人及其估计购置价。](../../media/f727ab5c4885.webp)

<em><b>图 7：体力职业的机器人成本</b>
就业与总报酬使用 BLS 数据（OEWS 2025、ECEC 2026）。暴露任务是该职业处于 E1–E3 暴露度的任务占比，按估计花在每项任务上的时间加权。Claude 估计各职业机器人执行暴露任务的年度成本。成本包括折算为年值的固定成本与可变成本。最后一列列出纳入每项成本估计的一个机器人及其估计购置价。</em>

美国目前雇用约 56 万名打包工与包装工。企业面临采纳摩擦，如监管或借贷限制，而这些成本估计是近似的。例如，自动驾驶出租车的成本估计仅比出租车司机高约 7,000 美元，但面临监管障碍。⁴⁰ 尽管如此，对具成本竞争力机器人能做的体力工作，自动化风险可能更高。打包工与包装工的就业自 2015 年以来下降了 22%。BLS 预测到 2035 年，该职业减少的工作岗位在所有职业中排第 11 多，仅次于惩教人员与 9 个销售和办公室职业。⁴¹

对图 7 所示其他工作，机器人成本远高于人类，即便它们能做大部分工作。在金属加工中，带摄像头和 AI 的机器人能自主焊接。⁴² 但人类焊工执行许多支撑焊接的任务，如定位大型金属部件、爬梯子焊接难以触及的接头、检查质量、打磨和抛光材料。自动化这些工作所需的机器人，总成本约为人类焊工的五倍。

洗碗工以及门房和清洁工的薪酬比焊工低 25,000 至 30,000 美元。但他们的机器人对应物仍贵上数倍。清洁难以标准化和精简，机器人清洁工往往比人类慢，且限于特定任务。⁴³

图 8 通过绘制在假设机器人成本普遍下降情景下暴露于具成本竞争力机器人的情况，总结机器人成本。例如，若机器人成本今天下降 20%，它们就能对 280 万名工人所做的体力工作具成本竞争力。这些工人平均花 42% 的时间在暴露于机器人的工作上，占经济中全部工作时间的 0.8%。作为参考，行业与政府数据显示，自 1990 年代以来机器人价格每年下降约 3%。按此速度，达到 20% 的成本下降需约七年。附录 E 更详细讨论历史机器人价格数据。

虽然机器人理论上能做的任务加起来占全部工作时间的 34%，但如今它们仅对 0.3% 具成本竞争力。不过这包括约 30 万名工人，机器人能做他们 95% 的任务。⁴⁴ 如图 7 所示，机器人如今对打包工与包装工、出租车司机具成本竞争力或接近，但对多数其他工作则远非如此。

要让机器人对今天 10% 的人类工作具成本竞争力，成本需下降约 70%。按每年下降 3%，这需要约 40 年。尽管如此，新的更强机器人（如人形机器人）或新制造工艺可能压低成本以自动化人类工作。报告显示，若对人形机器人和其他机器人有强烈需求，全球产能可能快速扩张。⁴⁵

![图 8：假设机器人成本下降下的暴露工作 通过比较机器人与人力成本计算。人力成本是花在暴露任务上的时间比例乘以职业总报酬。给定机器人成本下降，曲线绘出机器人成本低于人力的全部工作任务占比。任务按估计时间需求与职业就业加权。机器人与人力成本在工人薪酬分布的六个点上比较；细节见附录 D.2。选定职业在其机器人成本低于其中位人力成本处标记。例如，机器人做 94% 的邮政投递员任务。要匹配工人一年的产出，机器人需花费 166,000 美元。邮政投递员的中位总报酬为 82,000 美元，因此若成本下降 54%，机器人就具成本竞争力（166,000 美元 x 46% &lt; 82,000 美元 x 94%）。总报酬用 BLS 数据计算（OEWS 2025、ECEC 2026）。](../../media/a9b981be60f7.webp)

<em><b>图 8：假设机器人成本下降下的暴露工作</b>
通过比较机器人与人力成本计算。人力成本是花在暴露任务上的时间比例乘以职业总报酬。给定机器人成本下降，曲线绘出机器人成本低于人力的全部工作任务占比。任务按估计时间需求与职业就业加权。机器人与人力成本在工人薪酬分布的六个点上比较；细节见附录 D.2。选定职业在其机器人成本低于其中位人力成本处标记。例如，机器人做 94% 的邮政投递员任务。要匹配工人一年的产出，机器人需花费 166,000 美元。邮政投递员的中位总报酬为 82,000 美元，因此若成本下降 54%，机器人就具成本竞争力（166,000 美元 x 46% &lt; 82,000 美元 x 94%）。总报酬用 BLS 数据计算（OEWS 2025、ECEC 2026）。</em>

人与机器人的成本持平也不必意味着高失业或快速增长。工人仍执行的任务可能成为瓶颈，而这些机器人成本估计常包含人工监督、异常处理或维修工作。正如 Acemoglu 与 Restrepo（2019）以及 Jones 与 Tonetti（2026）所强调，自动化只有在机器远比人类便宜后才提升生产力，而非在成本持平时。

我们在两个扩展中应用这些成本估计。附录 D.2 计算一个替代性职业暴露度指标，同时考虑机器人能做什么、以及做得多便宜。考虑成本后，与我们的主要（以能力为中心）指标相比，工作排名非常相似（秩相关 0.95）。

附录 E 还提出机器人变便宜、变高效时采纳的程式化情景。这些情景借鉴 1990 年代以来工业机器人的创新与采纳事件，以及分析师对人形机器人的预测。我们固定任务与工资，询问历史成本下降与能力增益速度多快会让机器人具成本竞争力。

为建模机器人如何随时间承担新工作，我们用当今机器人对 1977 年的任务评级暴露度，并与 1977 年当时的机器人暴露度比较。1977 年，机器人做不了 62% 的体力任务。如今的机器人能做其中除 24% 外的全部。这意味着随时间推移，机器人每年变得能做 2% 它们此前做不了的任务（见附录 B.4）。

加上每年 3% 的成本下降，机器人要到 2085 年才对今天一半的体力工作具成本竞争力。但机器人技术的快速发展可能加快这些时间线。在快速采纳情景中，质量调整后成本下降快达四倍、机器人获得新任务的速度快一倍，机器人到 2050 年就对一半体力工作具成本竞争力。自动化今天 90% 的体力工作仍需 53 年。

一个警告是，我们的情景对每项任务施加相同的成本下降或能力增益，因此任务按当今相对工人工资的成本排序变得具成本竞争力。该排序捕捉了广泛的经济激励，但机器人公司也可能出于其他原因优先攻某些能力。例如人形机器人演示有时展示家务，而机器人制造商可能优先做对其自身运营有用的工厂工作，很像 AI 公司优先做编程智能体。⁴⁶

总体而言，机器人需要在未来数十年维持创纪录的价格下降与质量改进速度，才能实现快速体力自动化。即便如此，这些成本预测下的工作影响更不确定，因为它们撇开了偏好与监管等力量，以及工资下降等反馈效应。

## <b>讨论</b>

我们提出一种新的工作对机器人暴露度指标。当机器人能执行一项工作的任务时，该工作就被暴露。像人类一样工作的机器人，比那些需要重建工作场所的机器人（如工厂机器人）对暴露度贡献更大。

我们发现驾驶工作因自动驾驶车辆而暴露度最高。如今多数机器人不像无人驾驶汽车，只在受控环境中运行。但机器人能以某种形式执行多数体力工作，尽管做同样工作比人类贵数倍。受机器人暴露的工作与受 LLM 暴露的工作截然不同：薪酬更低，体力要求更高。

我们希望这些指标有助于分析 AI 扩展机器人能力过程中的体力自动化。如今的暴露模式，可能提示更强机器人在明天会扰动哪些工作。对这项工作的定期更新可以追踪机器人能力。

我们的暴露度量表基于这样一个理念：当今天的机器人已在某些环境中做某项工作时，该工作风险更高。我们发现这种评估机器人的方式能预测历史劳动力市场影响。但 AI 驱动的机器人可能跨越我们的量表，做它们如今做不了的工作，例如学会爬梯子，或更灵巧地用手臂和抓手。

机器人与 AI 如何重塑经济，仍有许多不确定。对 AI 的增长预测常假定，机器人可能缓解的体力瓶颈会拖累认知工作自动化的收益。我们也未考虑 AI 如何在没有机器人的情况下影响体力工作，例如更好地预测工厂机器何时需要维护。在较近的时期，追踪 AI 影响的努力可以关注暴露职业（如司机和仓库打包工）的扰动早期迹象。更远期，一个关键问题是工作本身将如何变化，或许随着机器人与 AI 进步而变得更具社会性与人际性。

## <b>附录</b>

可[在此](https://assets.claude.com/d27288375b0ac486cb9da0a30a94423b36ff0443.pdf)获取。

#### 数据可用性

本报告数据可[在此](https://huggingface.co/datasets/Anthropic/EconomicIndex)获取。

## <b>参考文献</b>

Abraham, Katharine G. and James R. Spletzer, "Are the New Jobs Good Jobs?," in Katharine G. Abraham, James R. Spletzer, and Michael J. Harper, eds., <i>Labor in the New Economy</i>, University of Chicago Press, 2010, 101-143.

Acemoglu, Daron and David Autor, "Skills, Tasks and Technologies: Implications for Employment and Earnings," in <i>Handbook of Labor Economics</i>, Vol. 4B, Elsevier, 2011, 1043-1171.

Acemoglu, Daron, David Autor, David Dorn, Gordon H. Hanson, and Brendan Price, "Import Competition and the Great US Employment Sag of the 2000s," <i>Journal of Labor Economics</i>, 2016, 34 (S1), S141-S198.

Acemoglu, Daron, Andrea Manera, and Pascual Restrepo, "Does the US Tax Code Favor Automation?," <i>Brookings Papers on Economic Activity</i>, Spring 2020, 231-300.

Acemoglu, Daron and Pascual Restrepo, "The Race between Man and Machine: Implications of Technology for Growth, Factor Shares, and Employment," <i>American Economic Review</i>, 2018, 108 (6), 1488-1542.

Acemoglu, Daron and Pascual Restrepo, "Automation and New Tasks: How Technology Displaces and Reinstates Labor," <i>Journal of Economic Perspectives</i>, 2019, 33 (2), 3-30.

Acemoglu, Daron and Pascual Restrepo, "Robots and Jobs: Evidence from US Labor Markets," <i>Journal of Political Economy</i>, 2020, 128 (6), 2188-2244.

Acemoglu, Daron and Pascual Restrepo, "Tasks, Automation, and the Rise in U.S. Wage Inequality," <i>Econometrica</i>, 2022, 90 (5), 1973-2016.

Agaskar, Ameya, Sriram Siva, William Pickering, Kyle O'Brien, Charles Kekeh, Alexandre Ormiga Galvao Barbosa, Ang Li, Brianna Gallo Sarker, Alicia Chua, Mayur Nemade, Charun Thattai, Jiaming Di, Isaac Iyengar, Ramya Dharoor, Dino Kirouani, Jimmy Erskine, Tamir Hegazy, Scott Niekum, Usman A. Khan, Federico Pecora, and Joseph W. Durham, "DeepFleet: Multi-Agent Foundation Models for Mobile Robots," arXiv:2508.08574, 2025.

Aghion, Philippe, Benjamin F. Jones, and Charles I. Jones, "Artificial Intelligence and Economic Growth," in Ajay Agrawal, Joshua Gans, and Avi Goldfarb, eds., <i>The Economics of Artificial Intelligence: An Agenda</i>, University of Chicago Press, 2019, 237-282.

Airbus, "Airbus Concludes ATTOL with Fully Autonomous Flight Tests," press release, June 29, 2020. [https://www.airbus.com/en/newsroom/press-releases/2020-06-airbus-concludes-attol-with-fully-autonomous-flight-tests](https://www.airbus.com/en/newsroom/press-releases/2020-06-airbus-concludes-attol-with-fully-autonomous-flight-tests)

Airbus, "Airbus Tests New Technologies to Enhance Pilot Assistance," press release, January 12, 2023. [https://www.airbus.com/en/newsroom/press-releases/2023-01-airbus-tests-new-technologies-to-enhance-pilot-assistance](https://www.airbus.com/en/newsroom/press-releases/2023-01-airbus-tests-new-technologies-to-enhance-pilot-assistance)

Amazon, "Introducing Vulcan: Amazon's First Robot with a Sense of Touch," About Amazon, May 7, 2025. [https://www.aboutamazon.com/news/operations/amazon-vulcan-robot-pick-stow-touch](https://www.aboutamazon.com/news/operations/amazon-vulcan-robot-pick-stow-touch)

Andreassen, Dag, "A Robotic Success from Jæren," The Norwegian Museum of Science and Technology, September 3, 2024. [https://www.tekniskmuseum.no/en/stories/a-robotic-success-from-the-fighter](https://www.tekniskmuseum.no/en/stories/a-robotic-success-from-the-fighter)

Andrychowicz, Marcin, Bowen Baker, Maciek Chociej, Rafal Józefowicz, Bob McGrew, Jakub Pachocki, Arthur Petron, Matthias Plappert, Glenn Powell, Alex Ray, Jonas Schneider, Szymon Sidor, Josh Tobin, Peter Welinder, Lilian Weng, and Wojciech Zaremba, "Learning Dexterous In-Hand Manipulation," <i>International Journal of Robotics Research</i>, 2020, 39 (1), 3-20.

Arantes, Ana P., Nadja Bressan, Ludymila R. Borges, and Chris A. McGibbon, "Evaluation of a Novel Real-Time Adaptive Assist-as-Needed Controller for Robot-Assisted Upper Extremity Rehabilitation Following Stroke," <i>PLOS ONE</i>, 2023, 18 (10), e0292627.

Atalay, Enghin, Phai Phongthiengtham, Sebastian Sotelo, and Daniel Tannenbaum, "The Evolution of Work in the United States," <i>American Economic Journal: Applied Economics</i>, 2020, 12 (2), 1-34.

Autor, David H., "Why Are There Still So Many Jobs? The History and Future of Workplace Automation," <i>Journal of Economic Perspectives</i>, 2015, 29 (3), 3-30.

Autor, David, Caroline Chin, Anna Salomons, and Bryan Seegmiller, "New Frontiers: The Origins and Content of New Work, 1940-2018," <i>Quarterly Journal of Economics</i>, 2024, 139 (3), 1399-1465.

Autor, David H. and David Dorn, "The Growth of Low-Skill Service Jobs and the Polarization of the US Labor Market," <i>American Economic Review</i>, 2013, 103 (5), 1553-1597.

Autor, David H., David Dorn, and Gordon H. Hanson, "The China Syndrome: Local Labor Market Effects of Import Competition in the United States," <i>American Economic Review</i>, 2013, 103 (6), 2121-2168.

Autor, David H., Lawrence F. Katz, and Alan B. Krueger, "Computing Inequality: Have Computers Changed the Labor Market?," <i>Quarterly Journal of Economics</i>, 1998, 113 (4), 1169-1213.

Autor, David H., Frank Levy, and Richard J. Murnane, "The Skill Content of Recent Technological Change: An Empirical Exploration," <i>Quarterly Journal of Economics</i>, 2003, 118 (4), 1279-1333.

Autor, David, David Mindell, and Elisabeth Reynolds, "The Work of the Future: Building Better Jobs in an Age of Intelligent Machines," MIT Task Force on the Work of the Future, 2020.

Autor, David H. and Neil Thompson, "Expertise," <i>Journal of the European Economic Association</i>, 2025, 23 (4), 1203-1271.

Badger Technologies, "Badger Technologies and Stop &amp; Shop Stores Upgrade Marty the Robot at 300+ Locations to Improve Customer Shopping Experiences," press release, September 18, 2023. [https://www.badger-technologies.com/news/press-releases/stop-and-shop-upgrade-marty-the-robot.html](https://www.badger-technologies.com/news/press-releases/stop-and-shop-upgrade-marty-the-robot.html)

Bank of America, "Humanoid Robots 101," BofA Global Research, April 29, 2025.

Bank of Japan, "Producer Price Index, 2020 Base: Robots [PRCG20_2201350029]," Time-Series Data Search, 2026. [https://www.stat-search.boj.or.jp/](https://www.stat-search.boj.or.jp/)

Baptista, Eduardo, Ju-min Park, and Laurie Chen, "Robots Poised for 'ChatGPT Moment,' Unitree CEO Says," Reuters, August 20, 2026. [https://www.reuters.com/world/asia-pacific/robots-poised-chatgpt-moment-unitree-ceo-says-2026-08-20/](https://www.reuters.com/world/asia-pacific/robots-poised-chatgpt-moment-unitree-ceo-says-2026-08-20/)

Billard, Aude and Danica Kragic, "Trends and Challenges in Robot Manipulation," <i>Science</i>, 2019, 364 (6446), eaat8414.

Binder, Damon, "AGI Will Set Off an Industrial Explosion," <i>AI Frontiers</i>, August 11, 2026. [https://ai-frontiers.org/articles/agi-will-set-off-an-industrial-explosion](https://ai-frontiers.org/articles/agi-will-set-off-an-industrial-explosion)

Bishop, Todd, "Amazon Tops 1 Million Robots: Here's What They Do," <i>GeekWire</i>, July 1, 2025. [https://www.geekwire.com/2025/amazons-robot-workforce-hits-1-million-heres-what-they-all-do/](https://www.geekwire.com/2025/amazons-robot-workforce-hits-1-million-heres-what-they-all-do/)

BMW Group, "BMW Group Advances the Use of Physical AI in Production with Figure 03 Project in Spartanburg," press release, June 25, 2026. [https://www.press.bmwgroup.com/global/article/detail/T0458778EN/bmw-group-advances-the-use-of-physical-ai-in-production-with-figure-03-project-in-spartanburg?language=en](https://www.press.bmwgroup.com/global/article/detail/T0458778EN/bmw-group-advances-the-use-of-physical-ai-in-production-with-figure-03-project-in-spartanburg?language=en)

Boston Consulting Group, "The Robotics Revolution: The Next Great Leap in Manufacturing," report, September 2015. [https://www.bcg.com/publications/2015/lean-manufacturing-innovation-robotics-revolution-next-great-leap-manufacturing](https://www.bcg.com/publications/2015/lean-manufacturing-innovation-robotics-revolution-next-great-leap-manufacturing)

Boston Dynamics, "Stretch," product page, 2026. [https://bostondynamics.com/products/stretch/](https://bostondynamics.com/products/stretch/)

Brooks, Rodney, "Why Today's Humanoids Won't Learn Dexterity," rodneybrooks.com, September 26, 2025. [https://rodneybrooks.com/why-todays-humanoids-wont-learn-dexterity/](https://rodneybrooks.com/why-todays-humanoids-wont-learn-dexterity/)

Built Robotics, "The World's First Fully Autonomous Trenching Solution," Exosystem product page, 2026. [https://www.builtrobotics.com/solutions/trenching](https://www.builtrobotics.com/solutions/trenching)

Canvas, "Drywall Finishing Robot," product page, JLG Industries, 2026. [https://www.jlg.com/en/canvas](https://www.jlg.com/en/canvas)

Cazzaniga, Mauro, Florence Jaumotte, Longji Li, Giovanni Melina, Augustus J. Panton, Carlo Pizzinelli, Emma J. Rockall, and Marina Mendes Tavares, "Gen-AI: Artificial Intelligence and the Future of Work," IMF Staff Discussion Note SDN/2024/001, 2024.

Chaparro-Rico, Betsy D. M., Daniele Cafolla, Paolo Tortola, and Giuseppe Galardi, "Assessing Stiffness, Joint Torque and ROM for Paretic and Non-Paretic Lower Limbs during the Subacute Phase of Stroke Using Lokomat Tools," <i>Applied Sciences</i>, 2020, 10 (18), 6168.

Chen, Jiafeng and Jonathan Roth, "Logs with Zeros? Some Problems and Solutions," <i>Quarterly Journal of Economics</i>, 2024, 139 (2), 891-936.

Cleveland Clinic, "da Vinci Robotic Surgery," Health Library, last updated April 29, 2025. [https://my.clevelandclinic.org/health/treatments/16908-da-vinci-surgery](https://my.clevelandclinic.org/health/treatments/16908-da-vinci-surgery)

Cockburn, Iain M., Rebecca Henderson, and Scott Stern, "The Impact of Artificial Intelligence on Innovation: An Exploratory Analysis," in Ajay Agrawal, Joshua Gans, and Avi Goldfarb, eds., <i>The Economics of Artificial Intelligence: An Agenda</i>, University of Chicago Press, 2019, 115-146.

Code of Federal Regulations, "Composition of Flight Crew," 14 CFR 121.385, retrieved September 21, 2026. [https://www.ecfr.gov/current/title-14/section-121.385](https://www.ecfr.gov/current/title-14/section-121.385)

CORDIS, "Automated System for Packaging Fresh Meat with Reduced Waste/Giveaway, Processing Time, Human Involvement and Contamination (AUTOMEATIC)," European Commission, grant agreement 775913, periodic reporting summary, 2018. [https://cordis.europa.eu/project/id/775913](https://cordis.europa.eu/project/id/775913)

Counterpoint Research, "Global Humanoid Robot Shipments Soar Nearly 300% YoY in H1 2026, Driven by Commercial Deployments," August 20, 2026. [https://counterpointresearch.com/en/insights/global-humanoid-robot-shipments-soar-nearly-300-percent-yoy-in-h1-2026](https://counterpointresearch.com/en/insights/global-humanoid-robot-shipments-soar-nearly-300-percent-yoy-in-h1-2026)

Davidson, Tom and Rose Hadshar, "The Industrial Explosion," Forethought Research, May 2025. [https://www.forethought.org/research/the-industrial-explosion](https://www.forethought.org/research/the-industrial-explosion)

Davidson, Tom, Basil Halperin, Thomas Houlden, and Anton Korinek, "When Does Automating Research Produce Explosive Growth?," EconTAI Working Paper, January 2026. [https://www.econtai.org/research/AutomatingAIResearch.pdf](https://www.econtai.org/research/AutomatingAIResearch.pdf)

Deming, David J., "The Growing Importance of Social Skills in the Labor Market," <i>Quarterly Journal of Economics</i>, 2017, 132 (4), 1593-1640.

Denain, Jean-Stanislas and Yann Rivière, "How Fast Could Robot Production Scale Up?," Epoch AI, April 2026. [https://epoch.ai/publications/how-fast-could-robot-production-scale-up](https://epoch.ai/publications/how-fast-could-robot-production-scale-up)

Drankhan, Holly, "Developments in Robotic Teat Sprayers Cut Costs and Labor," <i>Progressive Dairy</i>, September 30, 2016. [https://www.agproud.com/articles/28362-developments-in-robotic-teat-sprayers-cut-costs-and-labor](https://www.agproud.com/articles/28362-developments-in-robotic-teat-sprayers-cut-costs-and-labor)

Dürr Group, "See and Drive Perfectly with x-light and x-wheel," duerrmore magazine, November 13, 2018. [https://www.durr-group.com/en/duerrmore/2019/autonomous-driving/x-light-and-x-wheel](https://www.durr-group.com/en/duerrmore/2019/autonomous-driving/x-light-and-x-wheel)

Eloundou, Tyna, Sam Manning, Pamela Mishkin, and Daniel Rock, "GPTs are GPTs: Labor Market Impact Potential of LLMs," <i>Science</i>, 2024, 384 (6702), 1306-1308.

Epiroc, "Autonomous Material Handling: A Crucial Step Toward the Mine of the Future," customer story, April 17, 2024. [https://www.epiroc.com/en-me/customer-stories/2024/autonomous-material-handling-a-crucial-step-toward-the-mine-of-the-future](https://www.epiroc.com/en-me/customer-stories/2024/autonomous-material-handling-a-crucial-step-toward-the-mine-of-the-future)

Ewing, Jack, "Robots That Walk and Talk Are Coming to Car Factories," <i>The New York Times</i>, August 11, 2026. [https://www.nytimes.com/2026/08/11/business/humanoid-robots-car-factories.html](https://www.nytimes.com/2026/08/11/business/humanoid-robots-car-factories.html)

Fabrico, "Maintenance Cost as Percent of RAV: The Benchmark That Cuts Through Excuses," blog, June 26, 2026. [https://www.fabrico.io/blog/maintenance-cost-as-percent-of-rav/](https://www.fabrico.io/blog/maintenance-cost-as-percent-of-rav/)

Federal Aviation Administration (FAA), "Safety Framework for Aircraft Automation," September 2025. [https://www.faa.gov/aircraft/air_cert/step/safety_framework_aircraft_automation](https://www.faa.gov/aircraft/air_cert/step/safety_framework_aircraft_automation)

Fine, Sidney A., "A Structure of Worker Functions," <i>Personnel and Guidance Journal</i>, 1955, 34 (2), 66-73.

Fine, Sidney A. and Wretha W. Wiley, <i>An Introduction to Functional Job Analysis</i>, Kalamazoo, MI: W.E. Upjohn Institute for Employment Research, 1971.

Firoozi, Roya, Johnathan Tucker, Stephen Tian, Anirudha Majumdar, Jiankai Sun, Weiyu Liu, Yuke Zhu, Shuran Song, Ashish Kapoor, Karol Hausman, Brian Ichter, Danny Driess, Jiajun Wu, Cewu Lu, and Mac Schwager, "Foundation Models in Robotics: Applications, Challenges, and the Future," <i>International Journal of Robotics Research</i>, 2025, 44 (5), 701-739.

Fori Automation, "Toe Tool Systems," product page, 2025. [https://foriauto.com/our-products/end-of-line/alignment-systems/wheel-alignment-systems/toe-tool-systems](https://foriauto.com/our-products/end-of-line/alignment-systems/wheel-alignment-systems/toe-tool-systems)

Frey, Carl Benedikt and Michael A. Osborne, "The Future of Employment: How Susceptible Are Jobs to Computerisation?," <i>Technological Forecasting and Social Change</i>, 2017, 114, 254-280.

Friedel, William C., Jr., Thomas S. Bettencourt, and Daniel L. Freeman, "Tomato Harvesting Employing Electronic Sorting," U.S. Patent 4,033,099, issued July 5, 1977. [https://patents.google.com/patent/US4033099A/en](https://patents.google.com/patent/US4033099A/en)

Friedel, William C., Jr. and Charles F. Dietz, "Tomato Harvesting Sorting System," U.S. Patent 4,118,311, issued October 3, 1978. [https://patents.google.com/patent/US4118311A/en](https://patents.google.com/patent/US4118311A/en)

Goldman, Sharon, "A Year Ago, Nvidia's Jensen Huang Said the 'ChatGPT Moment' for Robotics Was Around the Corner. Now He Says It's 'Nearly Here.' But Is It?," <i>Fortune</i>, January 6, 2026. [https://fortune.com/2026/01/06/nvidia-jensen-huang-chatgpt-moment-for-robotics/](https://fortune.com/2026/01/06/nvidia-jensen-huang-chatgpt-moment-for-robotics/)

González Huarte, Javier, Maite Ortiz de Zarate, and Aitor Ibarguren, "CAD-Based Robot Programming Solution for Wire Harness Manufacturing in Aeronautic Sector," <i>Robotics</i>, 2023, 12 (5), 130.

Graetz, Georg and Guy Michaels, "Robots at Work," <i>Review of Economics and Statistics</i>, 2018, 100 (5), 753-768.

Gridwise, "How Are Robotaxis Affecting Driver Pay in AV Cities?," blog, August 2025. [https://gridwise.io/blog/how-are-robotaxis-affecting-driver-pay-in-av-cities](https://gridwise.io/blog/how-are-robotaxis-affecting-driver-pay-in-av-cities)

Hirsch, Barry T., David A. Macpherson, and William E. Even, "Union Membership, Coverage, and Earnings from the CPS" [dataset], Unionstats.com, 2026. [https://unionstats.com/](https://unionstats.com/)

Honerkamp, Paxton, "Within Uber-Waymo Split, a Key Labor Battle over AVs Is Being Waged in the Nation's Capital," CNBC, August 1, 2026. [https://www.cnbc.com/2026/08/01/uber-waymo-autonomous-vehicle-regulation.html](https://www.cnbc.com/2026/08/01/uber-waymo-autonomous-vehicle-regulation.html)

Huffman, Wallace E., "The Status of Labor-Saving Mechanization in U.S. Fruit and Vegetable Harvesting," <i>Choices</i>, 2012, 27 (2). [https://www.choicesmagazine.org/choices-magazine/theme-articles/immigration-and-agriculture/the-status-of-labor-saving-mechanization-in-us-fruit-and-vegetable-harvesting](https://www.choicesmagazine.org/choices-magazine/theme-articles/immigration-and-agriculture/the-status-of-labor-saving-mechanization-in-us-fruit-and-vegetable-harvesting)

Humlum, Anders, "Robot Adoption and Labor Market Dynamics," Rockwool Foundation Research Unit Study Paper 175, 2021.

Hwang, Jyh-Jing, Runsheng Xu, Hubert Lin, Wei-Chih Hung, Jingwei Ji, Kristy Choi, Di Huang, Tong He, Paul Covington, Benjamin Sapp, Yin Zhou, James Guo, Dragomir Anguelov, and Mingxing Tan, "EMMA: End-to-End Multimodal Model for Autonomous Driving," <i>Transactions on Machine Learning Research</i>, 2025.

Ibarz, Julian, Jie Tan, Chelsea Finn, Mrinal Kalakrishnan, Peter Pastor, and Sergey Levine, "How to Train Your Robot with Deep Reinforcement Learning: Lessons We Have Learned," <i>International Journal of Robotics Research</i>, 2021, 40 (4-5), 698-721.

Ingenia, "Fruit-Picking Robots," Issue 93, December 2022. [https://www.ingenia.org.uk/articles/fruit-picking-robots/](https://www.ingenia.org.uk/articles/fruit-picking-robots/)

International Organization for Standardization (ISO), "Robotics — Vocabulary," ISO 8373:2021, Geneva, 2021.

Jarrett, Cosette, "12 Cool Facts About the AI-Powered Robots That Help Deliver Your Amazon Packages," About Amazon, December 11, 2023. [https://www.aboutamazon.com/news/operations/amazon-robotics-cool-facts](https://www.aboutamazon.com/news/operations/amazon-robotics-cool-facts)

Jones, Charles I. and Christopher Tonetti, "Past Automation and Future A.I.: How Weak Links Tame the Growth Explosion," working paper, Stanford University, 2026. [https://web.stanford.edu/~chadj/JonesTonetti_Automation.pdf](https://web.stanford.edu/~chadj/JonesTonetti_Automation.pdf)

Jurkat, Anne, Rainer Klump, and Florian Schneider, "Tracking the Rise of Robots: A Survey of the IFR Database and its Applications," MPRA Paper 111812, Munich Personal RePEc Archive, October 2021. [https://mpra.ub.uni-muenchen.de/111812/](https://mpra.ub.uni-muenchen.de/111812/)

Katz, Lawrence F. and Kevin M. Murphy, "Changes in Relative Wages, 1963-1987: Supply and Demand Factors," <i>Quarterly Journal of Economics</i>, 1992, 107 (1), 35-78.

Kawasaki Robotics, "At the Forefront of FRP Automation: Spray-Up and Cutting Process Innovations Pioneered by KADO × IEC," case study, 2026. [https://kawasakirobotics.com/case-studies/at-the-forefront-of-frp-automation-spray-up-and-cutting-process-innovations-pioneered-by-kado-x-iec/](https://kawasakirobotics.com/case-studies/at-the-forefront-of-frp-automation-spray-up-and-cutting-process-innovations-pioneered-by-kado-x-iec/)

Kemp, Charles C., Aaron Edsinger, and Eduardo Torres-Jara, "Challenges for Robot Manipulation in Human Environments," <i>IEEE Robotics &amp; Automation Magazine</i>, 2007, 14 (1), 20-29.

Kim, Moo Jin, Karl Pertsch, Siddharth Karamcheti, Ted Xiao, Ashwin Balakrishna, Suraj Nair, Rafael Rafailov, Ethan P. Foster, Pannag R. Sanketi, Quan Vuong, Thomas Kollar, Benjamin Burchfiel, Russ Tedrake, Dorsa Sadigh, Sergey Levine, Percy Liang, and Chelsea Finn, "OpenVLA: An Open-Source Vision-Language-Action Model," in <i>Proceedings of the 8th Conference on Robot Learning (CoRL 2024)</i>, Proceedings of Machine Learning Research, 2025, 270, 2679-2713.

Kober, Jens, J. Andrew Bagnell, and Jan Peters, "Reinforcement Learning in Robotics: A Survey," <i>International Journal of Robotics Research</i>, 2013, 32 (11), 1238-1274.

Kogan, Leonid, Dimitris Papanikolaou, Lawrence D. W. Schmidt, and Bryan Seegmiller, "Technology and Labor Displacement: Evidence from Linking Patents with Worker-Level Data," NBER Working Paper 31846, 2023.

Kroemer, Oliver, Scott Niekum, and George Konidaris, "A Review of Robot Learning for Manipulation: Challenges, Representations, and Algorithms," <i>Journal of Machine Learning Research</i>, 2021, 22 (30), 1-82.

Link, Albert N., Zachary T. Oliver, and Alan C. O'Connor, "Economic Analysis of Technology Infrastructure Needs for Advanced Manufacturing: Advanced Robotics and Automation," NIST GCR 16-005, National Institute of Standards and Technology, August 2016. [https://doi.org/10.6028/NIST.GCR.16-005](https://doi.org/10.6028/NIST.GCR.16-005)

Lise, Jeremy and Fabien Postel-Vinay, "Multidimensional Skills, Sorting, and Human Capital Accumulation," <i>American Economic Review</i>, 2020, 110 (8), 2328-2376.

Ludwig, Jens, Sendhil Mullainathan, and Ashesh Rambachan, "Large Language Models: An Applied Econometric Framework," NBER Working Paper 33344, 2025.

Lung, Natalie, "New York's Robotaxi Plan Pulled in Setback to Waymo Expansion," Bloomberg News, February 19, 2026. [https://www.bloomberg.com/news/articles/2026-02-19/new-york-s-robotaxi-plan-pulled-in-setback-to-waymo-expansion](https://www.bloomberg.com/news/articles/2026-02-19/new-york-s-robotaxi-plan-pulled-in-setback-to-waymo-expansion)

Madrigal, Alexis C., "Inside Waymo's Secret World for Training Self-Driving Cars," <i>The Atlantic</i>, August 23, 2017. [https://www.theatlantic.com/technology/archive/2017/08/inside-waymos-secret-testing-and-simulation-facilities/537648/](https://www.theatlantic.com/technology/archive/2017/08/inside-waymos-secret-testing-and-simulation-facilities/537648/)

Mason, Matthew T., "Toward Robotic Manipulation," <i>Annual Review of Control, Robotics, and Autonomous Systems</i>, 2018, 1, 1-28.

Massenkoff, Maxim and Peter McCrory, "Labor Market Impacts of AI: A New Measure and Early Evidence," Anthropic, March 5, 2026. [https://www.anthropic.com/research/labor-market-impacts](https://www.anthropic.com/research/labor-market-impacts)

Mayekawa, "Deboning Machines," product page, 2026a. [https://mayekawa.com/products/deboning_machines/](https://mayekawa.com/products/deboning_machines/)

Mayekawa, "Reducing Workloads with Reliable Deboning Technology and Stabilizing Production to Meet Market Demands for Pork," With Mayekawa, 2026b (undated; retrieved September 29, 2026). [https://mayekawa.com/with/stories/hamdas/](https://mayekawa.com/with/stories/hamdas/)

McKinsey &amp; Company, "The Future of Robotics: Intelligent, Adaptable, and on Your Team," The Next Normal, 2026. [https://www.mckinsey.com/featured-insights/the-next-normal/robotics](https://www.mckinsey.com/featured-insights/the-next-normal/robotics)

Metzger, Jean-Claude, Olivier Lambercy, Antonella Califfi, Daria Dinacci, Claudio Petrillo, Paolo Rossi, Fabio M. Conti, and Roger Gassert, "Assessment-Driven Selection and Adaptation of Exercise Difficulty in Robot-Assisted Therapy: A Pilot Study with a Hand Rehabilitation Robot," <i>Journal of NeuroEngineering and Rehabilitation</i>, 2014, 11, 154.

Moravec, Hans, <i>Mind Children: The Future of Robot and Human Intelligence</i>, Cambridge, MA: Harvard University Press, 1988.

Morgan Stanley, "Humanoid Robot Market Expected to Reach $5 Trillion by 2050," May 14, 2025. [https://www.morganstanley.com/insights/articles/humanoid-robot-market-5-trillion-by-2050](https://www.morganstanley.com/insights/articles/humanoid-robot-market-5-trillion-by-2050)

Morgan Stanley Research, "Humanoids: Investment Implications of Embodied AI," report, June 26, 2024.

Navas-Reascos, Gabriel E., David Romero, Johan Stahre, and Alberto Caballero-Ruiz, "Wire Harness Assembly Process Supported by Collaborative Robots: Literature Review and Call for R&amp;D," <i>Robotics</i>, 2022, 11 (3), 65.

Nissyoku Shimbun, "前川製作所が豚もも肉脱骨ロボット「ハムダス」発売" [Mayekawa Launches HAMDAS Pork Ham Deboning Robot], <i>Nihon Shokuryo Shimbun</i>, September 14, 1998. [https://news.nissyoku.co.jp/news/nss-8423-0032](https://news.nissyoku.co.jp/news/nss-8423-0032)

Oitzman, Mike, "Pharm Robotics Advances Automated Dairy Cow Healthcare," <i>The Robot Report</i>, July 13, 2025. [https://www.therobotreport.com/pharm-robotics-advances-automated-dairy-cow-healthcare/](https://www.therobotreport.com/pharm-robotics-advances-automated-dairy-cow-healthcare/)

Oxmaint, "Food Manufacturing Maintenance Budgeting: Planning, Benchmarks, and Cost Control," March 28, 2026. [https://oxmaint.com/industries/food-manufacturing/food-manufacturing-maintenance-budgeting-benchmarks-cost-control](https://oxmaint.com/industries/food-manufacturing/food-manufacturing-maintenance-budgeting-benchmarks-cost-control)

Pallottino, Lucia, "Robotics for Warehouses and Logistics: Technologies, Challenges, and Future Directions," <i>Annual Review of Control, Robotics, and Autonomous Systems</i>, 2026, 9, 377-401.

Polanyi, Michael, <i>The Tacit Dimension</i>, Garden City, NY: Doubleday, 1966.

Pumacay, Wilbert, Ishika Singh, Jiafei Duan, Ranjay Krishna, Jesse Thomason, and Dieter Fox, "THE COLOSSEUM: A Benchmark for Evaluating Generalization for Robotic Manipulation," arXiv:2402.08191, 2024.

Reuters, "Meet SwagBot, the AI-Powered Robot Cattle Herder Preventing Soil Degradation," Rappler, December 12, 2024. [https://www.rappler.com/technology/innovations/swagbot-artificial-intelligence-powered-robot-cattle-herder/](https://www.rappler.com/technology/innovations/swagbot-artificial-intelligence-powered-robot-cattle-herder/)

Rivière, Yann and Jean-Stanislas Denain, "Where Autonomy Works: Evaluating Robot Capabilities in 2026," Epoch AI, 2026. [https://epoch.ai/publications/where-autonomy-works-evaluating-robot-capabilities-in-2026](https://epoch.ai/publications/where-autonomy-works-evaluating-robot-capabilities-in-2026)

Robbins, Jacob, "Apptronik Raises $520M as VC Funding for Humanoid Robotics Explodes 300%," PitchBook News, February 11, 2026. [https://pitchbook.com/news/articles/apptronik-raises-520m-as-vc-funding-for-humanoid-robotics-explodes-300](https://pitchbook.com/news/articles/apptronik-raises-520m-as-vc-funding-for-humanoid-robotics-explodes-300)

The Robot Report, "Path Robotics Raises $100M to Automate Welding," October 28, 2024. [https://www.therobotreport.com/path-robotics-raises-100m-to-automate-welding/](https://www.therobotreport.com/path-robotics-raises-100m-to-automate-welding/)

The Robot Report, "Okibo Opens New Jersey HQ and Launches EG7 Robot in U.S. Market," April 11, 2025. [https://www.therobotreport.com/okibo-opens-new-jersey-hq-and-launches-eg7-robot-in-u-s-market/](https://www.therobotreport.com/okibo-opens-new-jersey-hq-and-launches-eg7-robot-in-u-s-market/)

Rosen, C. A., "Machine Vision and Robotics: Industrial Requirements," in George G. Dodd and Lothar Rossol, eds., <i>Computer Vision and Sensor-Based Robots</i>, Springer, 1979, 3-22.

SAE International, "Taxonomy and Definitions for Terms Related to Driving Automation Systems for On-Road Motor Vehicles," SAE Recommended Practice J3016_202104, April 2021.

Sandvik, "Sandvik Introduces AutoMine AutoLoad 2.0 for Improved Autonomous Bucket Loading," press release, June 14, 2023. [https://www.mining.sandvik/en/news-and-media/news-archive/2023/06/sandvik-introduces-automine-autoload-2.0-for-improved-autonomous-bucket-loading](https://www.mining.sandvik/en/news-and-media/news-archive/2023/06/sandvik-introduces-automine-autoload-2.0-for-improved-autonomous-bucket-loading)

Schenck RoTec, "Wheel Assembly Lines: Individual &amp; Complete Solutions," product page, 2025. [https://www.schenck-rotec.com/en-us/product/wheel-assembly-lines/](https://www.schenck-rotec.com/en-us/product/wheel-assembly-lines/)

Scoop, "‘Golden Opportunity’ for Scott Technology with Silver Fern Farms," Scott Technology announcement, September 14, 2022. [https://www.scoop.co.nz/stories/BU2209/S00201/golden-opportunity-for-scott-technology-with-silver-fern-farms.htm](https://www.scoop.co.nz/stories/BU2209/S00201/golden-opportunity-for-scott-technology-with-silver-fern-farms.htm)

Simbe Robotics, "Tally," product page, 2026. [https://www.simberobotics.com/store-intelligence/tally](https://www.simberobotics.com/store-intelligence/tally)

Statista, "Average Retail Electricity Price for Industrial Consumers in the United States from 1970 to 2025," April 28, 2026. [https://www.statista.com/statistics/190680/us-industrial-consumer-price-estimates-for-retail-electricity-since-1970/](https://www.statista.com/statistics/190680/us-industrial-consumer-price-estimates-for-retail-electricity-since-1970/)

Suresh, Sudharshan, Haozhi Qi, Tingfan Wu, Taosha Fan, Luis Pineda, Mike Lambeta, Jitendra Malik, Mrinal Kalakrishnan, Roberto Calandra, Michael Kaess, Joseph Ortiz, and Mustafa Mukadam, "NeuralFeels with Neural Fields: Visuotactile Perception for In-Hand Manipulation," <i>Science Robotics</i>, 2024, 9 (96), eadl0628.

Svanberg, Maja, Wensu Li, Martin Fleming, Brian Goehring, and Neil Thompson, "Beyond AI Exposure: Which Tasks Are Cost-Effective to Automate with Computer Vision?," MIT FutureTech working paper, January 2024. [https://futuretech.mit.edu/publication/beyond-ai-exposure-which-tasks-are-cost-effective-to-automate-with-computer-vision](https://futuretech.mit.edu/publication/beyond-ai-exposure-which-tasks-are-cost-effective-to-automate-with-computer-vision)

Tamkin, Alex, Miles McCain, Kunal Handa, Esin Durmus, Liane Lovitt, Ankur Rathi, Saffron Huang, Alfred Mountfield, Jerry Hong, Stuart Ritchie, Michael Stern, Brian Clarke, Landon Goldberg, Theodore R. Sumers, Jared Mueller, William McEachen, Wes Mitchell, Shan Carter, Jack Clark, Jared Kaplan, and Deep Ganguli, "Clio: Privacy-Preserving Insights into Real-World AI Use," arXiv:2412.13678, 2024.

Tamkin, Alex and Peter McCrory, "Estimating AI Productivity Gains from Claude Conversations," Anthropic, 2025. [https://www.anthropic.com/research/estimating-productivity-gains](https://www.anthropic.com/research/estimating-productivity-gains)

Tedrake, Russ, <i>Robotic Manipulation: Perception, Planning, and Control</i>, course notes for MIT 6.421, 2026. [http://manipulation.mit.edu](http://manipulation.mit.edu)

Telexistence, "Telexistence to Begin Installing AI Robot 'TX SCARA' in 300 FamilyMart Stores," press release, August 10, 2022. [https://tx-inc.com/en/blog/2022/08/10/11737/](https://tx-inc.com/en/blog/2022/08/10/11737/)

Thomas, Charlotte, "Rise of the Robots," METSTRADE, October 23, 2023. [https://www.metstrade.com/news/superyacht/rise-of-the-robots](https://www.metstrade.com/news/superyacht/rise-of-the-robots)

Trammell, Philip and Anton Korinek, "Economic Growth Under Transformative AI," <i>Annual Review of Economics</i>, 2026, 18, 589-611.

Transformation Hub Wiring Harness, "Robotics Challenge 2026," 2026. [https://www.leitungssatz-hub.de/en/robotik-challenge/robotik-challenge-2026/](https://www.leitungssatz-hub.de/en/robotik-challenge/robotik-challenge-2026/)

UBS, "Is the World Ready for 1bn Robots?," UBS Global Research Q-Series, June 17, 2025.

University of Michigan, "U-M Opens Mcity Test Environment for Connected and Driverless Vehicles," Michigan Engineering News, July 20, 2015. [https://news.engin.umich.edu/2015/07/u-m-opens-mcity-test-environment-for-connected-and-driverless-vehicles/](https://news.engin.umich.edu/2015/07/u-m-opens-mcity-test-environment-for-connected-and-driverless-vehicles/)

U.S. Bureau of Economic Analysis (BEA), "Price Indexes for Private Fixed Investment in Equipment by Type: Computers and Peripheral Equipment [B935RG3A086NBEA]," NIPA Table 5.5.4, retrieved from FRED, Federal Reserve Bank of St. Louis, 2026. [https://fred.stlouisfed.org/series/B935RG3A086NBEA](https://fred.stlouisfed.org/series/B935RG3A086NBEA)

U.S. Bureau of Labor Statistics (BLS), "A New Methodology for Estimating Hours Worked for U.S. Labor Productivity Measurement," Office of Productivity and Technology technical note, November 3, 2022. [https://www.bls.gov/productivity/technical-notes/labor-productivity-hours-worked-method-using-ces-all-employee-hours-nov-2022.htm](https://www.bls.gov/productivity/technical-notes/labor-productivity-hours-worked-method-using-ces-all-employee-hours-nov-2022.htm)

U.S. Bureau of Labor Statistics (BLS), "Occupational Employment and Wage Statistics (OEWS): May 2025 National Occupational Employment and Wage Estimates," 2025. [https://www.bls.gov/oes/tables.htm](https://www.bls.gov/oes/tables.htm)

U.S. Bureau of Labor Statistics (BLS), "Consumer Price Index for All Urban Consumers: New Vehicles, U.S. City Average, Not Seasonally Adjusted [CUUR0000SETA01]," 2026a. [https://www.bls.gov/cpi/](https://www.bls.gov/cpi/)

U.S. Bureau of Labor Statistics (BLS), "Employment Level - Agriculture and Related Industries [LNS12034560] and Employment Level [CE16OV]," Current Population Survey, retrieved from FRED, Federal Reserve Bank of St. Louis, 2026b. [https://fred.stlouisfed.org/series/LNS12034560](https://fred.stlouisfed.org/series/LNS12034560)

U.S. Bureau of Labor Statistics (BLS), "Occupational Employment and Wage Statistics: Frequently Asked Questions," 2026c, retrieved September 21, 2026. [https://www.bls.gov/oes/oes_ques.htm](https://www.bls.gov/oes/oes_ques.htm)

U.S. Census Bureau, "Annual Capital Expenditures Survey: Robotic Equipment Expenditures, 2019-2022," 2024. [https://www.census.gov/programs-surveys/aces.html](https://www.census.gov/programs-surveys/aces.html)

U.S. Department of Transportation Office of Inspector General, "Enhanced FAA Oversight Could Reduce Hazards Associated with Increased Use of Flight Deck Automation," Audit Report AV-2016-013, January 7, 2016. [https://www.oig.dot.gov/sites/default/files/FAA%20Flight%20Decek%20Automation_Final%20Report%5E1-7-16.pdf](https://www.oig.dot.gov/sites/default/files/FAA%20Flight%20Decek%20Automation_Final%20Report%5E1-7-16.pdf)

Vitiello, V., K.-W. Kwok, and G.-Z. Yang, "Introduction to Robot-Assisted Minimally Invasive Surgery (MIS)," in Paula Gomes, ed., <i>Medical Robotics: Minimally Invasive Surgery</i>, Woodhead Publishing, 2012, 1-40.

Wallace, Neal, "Butcher Bot Pays Off in Dollars per Carcase," <i>Farmers Weekly</i> (New Zealand), September 30, 2022. [https://www.farmersweekly.co.nz/technology/butcher-bot-pays-off-in-dollars-per-carcase/](https://www.farmersweekly.co.nz/technology/butcher-bot-pays-off-in-dollars-per-carcase/)

Wallace, Neal, "One Giant LEAP for Robo Meatworks," <i>Farmers Weekly</i> (New Zealand), April 22, 2024. [https://www.farmersweekly.co.nz/technology/one-giant-leap-for-robo-meatworks/](https://www.farmersweekly.co.nz/technology/one-giant-leap-for-robo-meatworks/)

Wang, Hanchen, Tianfan Fu, Yuanqi Du, Wenhao Gao, Kexin Huang, Ziming Liu, Payal Chandak, Shengchao Liu, Peter Van Katwyk, Andreea Deac, Anima Anandkumar, Karianne Bergen, Carla P. Gomes, Shirley Ho, Pushmeet Kohli, Joan Lasenby, Jure Leskovec, Tie-Yan Liu, Arjun Manrai, Debora Marks, Bharath Ramsundar, Le Song, Jimeng Sun, Jian Tang, Petar Veličković, Max Welling, Linfeng Zhang, Connor W. Coley, Yoshua Bengio, and Marinka Zitnik, "Scientific Discovery in the Age of Artificial Intelligence," <i>Nature</i>, 2023, 620, 47-60.

Waste360, "Q&amp;A: AMP's Matanya Horowitz on Bringing AI to the Recycling World and How the Tech Is Advancing," November 2023. [https://www.waste360.com/waste-recycling/q-a-amp-s-matanya-horowitz-on-bringing-ai-to-the-recycling-and-how-the-tech-is-advancing](https://www.waste360.com/waste-recycling/q-a-amp-s-matanya-horowitz-on-bringing-ai-to-the-recycling-and-how-the-tech-is-advancing)

WATTAgNet, "The New Generation of Automated Deboning Machines," October 1, 2018. [https://www.wattagnet.com/broilers-turkeys/processing-slaughter/article/15526256/the-new-generation-of-automated-deboning-machines-wattagnet](https://www.wattagnet.com/broilers-turkeys/processing-slaughter/article/15526256/the-new-generation-of-automated-deboning-machines-wattagnet)

Webb, Michael, "The Impact of Artificial Intelligence on the Labor Market," working paper, Stanford University, 2020.

Wessling, Brianna, "With New Funding, Monumental Plans to Bring Its Construction Robots to the U.S.," <i>The Robot Report</i>, July 17, 2026. [https://www.therobotreport.com/with-new-funding-monumental-plans-bring-construction-robots-u-s/](https://www.therobotreport.com/with-new-funding-monumental-plans-bring-construction-robots-u-s/)

Wishart-Smith, Heather, "Built Robotics Unveils Autonomous Pile Driving Robot, Expediting Solar Rollout," <i>Forbes</i>, March 20, 2023. [https://www.forbes.com/sites/heatherwishartsmith/2023/03/20/built-robotics-unveils-autonomous-pile-driving-robot-expediting-solar-rollout/](https://www.forbes.com/sites/heatherwishartsmith/2023/03/20/built-robotics-unveils-autonomous-pile-driving-robot-expediting-solar-rollout/)

Yotzov, Ivan, Jose Maria Barrero, Nicholas Bloom, Philip Bunn, Steven J. Davis, Kevin M. Foster, Aaron Jalca, Brent H. Meyer, Paul Mizen, Michael A. Navarrete, Pawel Smietanka, Gregory Thwaites, and Ben Zhe Wang, "Firm Data on AI," NBER Working Paper 34836, 2026. [https://doi.org/10.3386/w34836](https://doi.org/10.3386/w34836)

Yu, Zhen, Jingyu Wang, Ting Zuo, James Alm, Xun Li, and Xue Li, "Robotaxis Reduce Taxi Drivers' Income," <i>Humanities and Social Sciences Communications</i>, 2026, 13, article 629.

Zeira, Joseph, "Workers, Machines, and Economic Growth," <i>Quarterly Journal of Economics</i>, 1998, 113 (4), 1091-1117.

Ziemerink, Jan, "How to Manage Automatic Calf Feeders Successfully," Förster-Technik North America presentation, Vita Plus, 2018. [https://www.vitaplus.com/wp-content/uploads/2018/06/Successfull-Calfraising_with-Auto-feeders2018_2.pdf](https://www.vitaplus.com/wp-content/uploads/2018/06/Successfull-Calfraising_with-Auto-feeders2018_2.pdf)

## <b>Data sources</b>

Althobaiti, Shahad, Ahmad Alabdulkareem, Judy Hanwen Shen, Iyad Rahwan, Morgan Frank, Esteban Moro, and Alex Rutherford. "Dictionary of Titles" [dataset]. Harvard Dataverse, 2022. [https://doi.org/10.7910/DVN/DQW8IP](https://doi.org/10.7910/DVN/DQW8IP)

Autor, David, Caroline Chin, Anna Salomons, and Bryan Seegmiller. Replication Data for: "New Frontiers: The Origins and Content of New Work, 1940-2018." Harvard Dataverse, V1.1, 2024. [https://doi.org/10.7910/DVN/7RYD2E](https://doi.org/10.7910/DVN/7RYD2E), retrieved July 30-31, 2026.

Autor, David H. and David Dorn. 2013. "The Growth of Low-Skill Service Jobs and the Polarization of the US Labor Market." American Economic Review 103 (5): 1553-1597. Occupation crosswalks (occ1990dd) and offshorability measure: [https://www.ddorn.net/data.htm](https://www.ddorn.net/data.htm).

Bank of Japan. Producer Price Index, 2020 Base: Robots [PRCG20_2201350029]. Time-Series Data Search, retrieved September 16, 2026. [https://www.stat-search.boj.or.jp/](https://www.stat-search.boj.or.jp/)

Eloundou, Tyna, Sam Manning, Pamela Mishkin, and Daniel Rock. 2024. "GPTs are GPTs: Labor Market Impact Potential of LLMs." Science 384 (6702): 1306-1308. Task-level exposure labels: [https://github.com/openai/GPTs-are-GPTs](https://github.com/openai/GPTs-are-GPTs).

Hirsch, Barry T., David A. Macpherson, and William E. Even. Union Membership, Coverage, and Earnings from the CPS [dataset]. Unionstats.com, 2026. [https://unionstats.com/](https://unionstats.com/). Described in Hirsch, Barry T. and David A. Macpherson. 2003. "Union Membership and Coverage Database from the Current Population Survey: Note." Industrial and Labor Relations Review 56 (2): 349-354.

National Academy of Sciences, Committee on Occupational Classification and Analysis. Dictionary of Occupational Titles (DOT): Part I - Current Population Survey, April 1971, Augmented With DOT Characteristics, and Part II - Fourth Edition Dictionary of DOT Scores for 1970 Census Categories. Ann Arbor, MI: Inter-university Consortium for Political and Social Research [distributor], 2006-09-06. [https://doi.org/10.3886/ICPSR07845.v2](https://doi.org/10.3886/ICPSR07845.v2)

National Center for O*NET Development. O*NET Database, versions 29.3 (2025), 13.0 (2008), and 4.0 (2002); the O*NET-SOC taxonomy crosswalks; and the DOT to O*NET-SOC 2019 Crosswalk. Washington, DC: U.S. Department of Labor, Employment and Training Administration. [https://www.onetcenter.org/database.html](https://www.onetcenter.org/database.html); [https://www.onetcenter.org/taxonomy.html](https://www.onetcenter.org/taxonomy.html); [https://www.onetcenter.org/crosswalks/dot/](https://www.onetcenter.org/crosswalks/dot/)

Ruggles, Steven, Sarah Flood, Matthew Sobek, Daniel Backman, Grace Cooper, Julia A. Rivera Drew, Stephanie Richards, Renae Rodgers, Jonathan Schroeder, and Kari C.W. Williams. IPUMS USA: Version 16.0 [dataset]. Minneapolis, MN: IPUMS, 2025. [https://doi.org/10.18128/D010.V16.0](https://doi.org/10.18128/D010.V16.0)

U.S. Bureau of Economic Analysis (BEA). Personal Consumption Expenditures: Chain-type Price Index [PCEPI], retrieved from FRED, Federal Reserve Bank of St. Louis. [https://fred.stlouisfed.org/series/PCEPI](https://fred.stlouisfed.org/series/PCEPI), September 21, 2026.

U.S. Bureau of Economic Analysis (BEA). Table 5.5.4. Price Indexes for Private Fixed Investment in Equipment by Type: Computers and peripheral equipment [B935RG3A086NBEA], retrieved from FRED, Federal Reserve Bank of St. Louis. [https://fred.stlouisfed.org/series/B935RG3A086NBEA](https://fred.stlouisfed.org/series/B935RG3A086NBEA), September 16, 2026.

U.S. Bureau of Labor Statistics (BLS). Consumer Price Index for All Urban Consumers, U.S. city average, not seasonally adjusted: New vehicles [CUUR0000SETA01]. Washington, DC: U.S. Department of Labor. Retrieved September 16, 2026. [https://www.bls.gov/cpi/](https://www.bls.gov/cpi/)

U.S. Bureau of Labor Statistics (BLS). Employer Costs for Employee Compensation (ECEC), 2004-2023 and March 2026. Washington, DC: U.S. Department of Labor. [https://www.bls.gov/ecec/](https://www.bls.gov/ecec/)

U.S. Bureau of Labor Statistics (BLS). Employment Projections, 2025-35: Table 1.6, Occupations with the Largest Job Declines. Washington, DC: U.S. Department of Labor, August 27, 2026. [https://www.bls.gov/emp/tables/occupations-largest-job-declines.htm](https://www.bls.gov/emp/tables/occupations-largest-job-declines.htm)

U.S. Bureau of Labor Statistics (BLS). Occupational Employment and Wage Statistics (OEWS): 2002, May 2008, May 2015, and May 2025 National Occupational Employment and Wage Estimates. Washington, DC: U.S. Department of Labor. [https://www.bls.gov/oes/tables.htm](https://www.bls.gov/oes/tables.htm)

U.S. Bureau of Labor Statistics (BLS). Occupational Requirements Survey (ORS), 2023 and 2025. Washington, DC: U.S. Department of Labor. [https://www.bls.gov/ors/](https://www.bls.gov/ors/)

U.S. Census Bureau. 2018 Census Occupation Code List with Crosswalk, and 2018 ACS PUMS and 2018 SIPP Public-Use Occupation Code List [datasets], 2018. [https://www2.census.gov/programs-surveys/demo/guidance/industry-occupation/2018-occupation-code-list-and-crosswalk.xlsx](https://www2.census.gov/programs-surveys/demo/guidance/industry-occupation/2018-occupation-code-list-and-crosswalk.xlsx); [https://www2.census.gov/programs-surveys/demo/guidance/industry-occupation/2018-ACS-PUMS-and-2018-SIPP-Public-Use-Occupation-Code-List.xlsx](https://www2.census.gov/programs-surveys/demo/guidance/industry-occupation/2018-ACS-PUMS-and-2018-SIPP-Public-Use-Occupation-Code-List.xlsx)

U.S. Census Bureau. Annual Capital Expenditures Survey: Capital Expenditures for Structures and Equipment, Tables 1a and 1b, 2019-2022 releases. [https://www.census.gov/data/tables/2022/econ/aces/2022-aces-summary.html](https://www.census.gov/data/tables/2022/econ/aces/2022-aces-summary.html)

U.S. Department of Labor, Employment and Training Administration. Dictionary of Occupational Titles, Fourth Edition. Washington, DC: U.S. Government Printing Office, 1977.

United States Department of Labor, United States Employment Service, and North Carolina Occupational Analysis Field Center. Dictionary of Occupational Titles (DOT): Revised Fourth Edition, 1991. Ann Arbor, MI: Inter-university Consortium for Political and Social Research [distributor], 2026-02-19. [https://doi.org/10.3886/ICPSR06100.v2](https://doi.org/10.3886/ICPSR06100.v2). Missing text from the Department of Labor Office of Administrative Law Judges DOT pages and [https://occupationalinfo.org](https://occupationalinfo.org).

Webb, Michael. 2020. "The Impact of Artificial Intelligence on the Labor Market." Working paper, Stanford University. Robot exposure percentiles and 2010 labor-supply weights: [https://web.stanford.edu/~mww/](https://web.stanford.edu/~mww/), retrieved July 18, 2026; now at [https://www.michaelwebb.co/](https://www.michaelwebb.co/).
---

## 注释

<sup>1</sup>例如见 Aghion 等人（2019）、Davidson 等人（2026）以及 Jones 与 Tonetti（2026）关于薄弱环节与互补性在爆发式经济增长情景中作用的论述。人们常认为 AI 对数字工作的影响大于体力工作；例如见 Cazzaniga 等人（2024）。

<sup>2</sup>例如见 Autor（2015）关于「环境控制」作为体力自动化障碍的论述。另见 Link 等人（2016）第 6 节。我们在「衡量暴露度」中更详细讨论这一点。

<sup>3</sup>见 Firoozi 等人（2025）关于机器人 AI 基础模型的论述。Rivière 与 Denain（2026）讨论 AI 赋予的机器人能力。见 Agaskar 等人（2025）与 Hwang 等人（2025）关于仓储和驾驶中 AI 驱动机器人的论述。AI 也可能加快机器人创新的速度；见 Cockburn 等人（2019）、Wang 等人（2023）与 Davidson 等人（2026）。

<sup>4</sup>见 Baptista 等人（2026）与 Goldman（2026）关于机器人领域潜在「ChatGPT 时刻」的论述。另见摩根士丹利研究部（2024）与麦肯锡公司（2026）的预测。

<sup>5</sup>Robot investment data from the 2022 Annual Capital Expenditures Survey (U.S. Census Bureau, 2024). Surveys of US executives in November 2025 from Yotzov et al. (2026) show that 13% of firms use robotics now while 22% expect to within three years of surveying, weighted by employment. Expected use is broadly similar in the United Kingdom, Germany, and Australia.

<sup>6</sup>见 Robbins（2026）关于人形机器人初创企业投资的论述，以及 Ewing（2026）关于大型汽车制造商使用人形机器人的努力。

<sup>7</sup>例如，有些机器人只用摄像头，另一些用触摸传感器。见 Brooks（2025）关于这些方法的论述，以及 Andrychowicz 等人（2020）与 Suresh 等人（2024）关于视觉与触觉机器人的研究。

<sup>8</sup>见 Counterpoint Research（2026）的人形机器人市场概览；如今多数人形机器人用于娱乐和数据收集。见 BMW Group（2026）关于汽车工厂中人形机器人部署的论述。

<sup>9</sup>我们的分类学建立在劳动经济学与职业分析的悠久传统之上。O*NET 的前身《职业名称词典》按「数据／人／事物」对职业分类。见 Fine（1955）、Fine 与 Wiley（1971）、Autor 等人（2003）、Acemoglu 与 Autor（2011）以及 Deming（2017）。

<sup>10</sup>对机器人的精确定义各不相同。我们在暴露度提示词（附录 F.3）中描述机器人，并依靠 Claude 判断哪些机器符合这一标准。国际标准化组织把机器人定义为「一种可编程的致动机制，具有一定自主程度，可执行移动、操作或定位」，把自主性定义为「基于当前状态与感知、在无人干预下执行预期任务的能力」（ISO 2021）。

<sup>11</sup>我们聚焦当今机器人能做什么，与 Eloundou 等人（2024）类似，他们按截至 2023 年 LLM 能加速哪些任务来衡量 AI 暴露度。其他 AI 暴露度指标见 Massenkoff 与 McCrory（2026）。

<sup>12</sup>见 Autor（2015）关于「环境控制」作为自动化瓶颈的论述，以及 Autor 等人（2020）关于集成如何放慢机器人采纳的论述。一份为美国国家标准与技术研究院撰写的机器人经济影响报告，强调了机器人在非结构化环境中的能力；见 Link 等人（2016）第 6 节。Kober 等人（2013）、Ibarz 等人（2021）与 Kim 等人（2025）讨论机器人性能如何泛化到新任务与新环境。见 Firoozi 等人（2025）关于机器人基础模型与专用机器人控制系统的比较。关于机器人操作进展的综述，见 Kemp 等人（2007）与 Kroemer 等人（2021）。关于操作基准，见 Pumacay 等人（2024）。关于复杂环境中机器人能力的清单，见 Rivière 与 Denain（2026）。

<sup>13</sup>例如 Mason（2018）与 Tedrake（2026）讨论机器人操作物体所需的复杂技能。

<sup>14</sup>例如见 Madrigal（2017）关于一处前空军基地模拟城镇的论述，以及密歇根大学（2015）关于类似设施 Mcity 的论述。

<sup>15</sup>我们的评级确实把这项任务今天评为 E3，在我们按 2008 年评级暴露度的指标版本中评为 E1（附录 B）。与我们的评分标准一样，非结构化环境中的表现被纳入自动驾驶车辆性能标准；见 SAE International（2021）。

<sup>16</sup>Moravec（1988）尤其提出了这一点。另见 Polanyi（1966），Autor（2015）将其应用于自动化。

<sup>17</sup>附录 A.4 给出我们暴露度指标的变体；这些变体产生相似的工作暴露度排名。

<sup>18</sup>见 Built Robotics Exosystem（2026）。

<sup>19</sup>当还用 2020–2024 年美国社区调查的通常每周工时对各职业加权时，结果相似。

<sup>20</sup>人类也在受控环境中工作：「把药品或医药用品送达患者、护理站或手术室」这类任务在医院和诊所完成。在附录 A.4 中，我们用机器人能做某项任务的地方与人类做它的地方之间的差距，来衡量机器人暴露度。这产生几乎相同的工作暴露度排名。

<sup>21</sup>The Robot Report（2024）。

<sup>22</sup>见 Boston Dynamics 的 Stretch。

<sup>23</sup>见 Pallottino（2026）。

<sup>24</sup>图 4 的就业数据来自 BLS OEWS，因此网约车的独立承包商不计入出租车司机就业。

<sup>25</sup>早期证据表明，暴露于自动驾驶网约车的司机薪酬下降。见 Gridwise（2025）与 Yu 等人（2026）。

<sup>26</sup>见亚马逊的 Vulcan 机器人。

<sup>27</sup>见 Badger Marty 与 Simbe Tally。

<sup>28</sup>见 Telexistence TX SCARA。

<sup>29</sup>见 Canvas 干墙机器人。

<sup>30</sup>See the AMP Cortex (Waste360, 2023).

<sup>31</sup>限定在体力工作（按工作时间至少一半为体力）时，暴露工人仍薪酬更低、教育程度更低、女性更少、西班牙裔更多、失业更多，尽管大多数差距略小。

<sup>32</sup>例如见 Massenkoff 与 McCrory（2026）。

<sup>33</sup>Deming（2017）与 Frey 和 Osborne（2017）。

<sup>34</sup>过去几十年对自动化与劳动力市场的分析，通常强调计算机与软件而非体力自动化。例如见 Autor 等人（2003）关于计算机化的论述，以及 Acemoglu 与 Restrepo（2020）关于迄今机器人对美国就业总影响有限的论述。Svanberg 等人（2024）估计自动化计算机视觉任务的成本。

<sup>35</sup>我们指示 Claude 把机器人本身、配件、集成与安装、维护与服务、软件、能源及其他运营投入、监督与操作、保险、报废处置，以及任何其他成本都纳入。Claude 用估计的资本成本把固定成本折算为年值。

<sup>36</sup>我们估算总报酬的方法是：把 BLS 职业工资，乘以 BLS 雇员报酬成本调查中按职业组划分的总报酬与工资加带薪休假之比。总报酬包括带薪休假、补充薪酬、保险、退休与储蓄，以及法律要求的雇主支付，如 FICA 和失业保险。

<sup>37</sup>关于任务模型中的自动化，例如见 Zeira（1998）、Acemoglu 与 Autor（2011）以及 Acemoglu 与 Restrepo（2018）。

<sup>38</sup>在这些比较中，机器人可能比工人便宜，但只做他们少数几项任务。例如档案管理员做两项体力任务；其中唯一暴露于机器人的是「保存记录、文件和物品，必要时把记录复制到胶片、录像带、录音带、磁盘或计算机格式」。我们估计机器人做这项任务每年花费 5,500 美元。档案管理员约 8% 的时间花在它上面，其中位总报酬为 85,000 美元，因此这项任务的人力成本为每年 6,800 美元。机器人对这项任务具成本竞争力，但自动化一项任务不太可能取代档案管理员。

<sup>39</sup>引用的机器人与系统包括 Douglas 顶装式装箱机（打包）、Boston Dynamics 的 Stretch 与 Agility Robotics 的 Digit（物料搬运）、机器视觉检测站（检测）、Combi 机器人随机纸箱成型机（纸箱组装）、打印贴标机（贴标），以及 3M-Matic 随机封箱机（封箱）。

<sup>40</sup>例如见 Honerkamp（2026）与 Lung（2026）。

<sup>41</sup>August 2026 forecasts from the BLS Employment Projections program, 2025–35, Table 1.6. Packers and packagers rank 11th in job loss, behind correctional officers and jailers and 9 sales and office occupations (the SOC “high-level aggregation” name for groups 41 and 43). Employment data from the BLS OEWS for 2015 and 2025.

<sup>42</sup>例如见 Path Robotics AW-3 自主焊接单元。

<sup>43</sup>虽然清洁机器人可能工作更长时间，但它们比人类慢达 10 倍。见 Rivière 与 Denain（2026）。

<sup>44</sup>这个数字包括轮胎成型工以及打包工与包装工。在这些职业中，按工作时间至少 95% 的任务暴露于机器人，且对一部分工人而言机器人成本低于总报酬。

<sup>45</sup>见 Davidson 与 Hadshar（2025）以及 Denain 与 Rivière（2026）。

<sup>46</sup>比较 Eloundou 等人（2024）中计算机程序员的 LLM 暴露度（人类评分者排第 25，LLM 评分者排第 6）与诗人、歌词作者和创意写作者（人类排第 11，LLM 排第 14）。这两个职业暴露度相似，但此后 AI 开发者把精力更多投向编程而非创意写作。
---

## 致谢

James Akl, Tess Cotter, Sholto Douglas, Adam Farina, Megan Giacobetti, Ryan Heller, Johannes Hermle, Zoë Hitzig, Ben Jones, Chad Jones, Anton Korinek, Jan Leike, Eva Lyubich, Peter McCrory, Kerry Persen, Sarah Pollack, Santi Ruiz, Szymon Sacher, Monika Tuchowska, Zhengdong Wang, Heather Whitney, Nathan Wilmers, Kim Withee.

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
