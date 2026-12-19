---
title: "Project Swap：当智能体替我们做交易会发生什么？"
lang: zh
source: "https://www.anthropic.com/research/project-swap"
published: 2026-09-24
updated: 2026-11-13T22:37:05.635Z
categories: ["economics"]
tags: ["Agents", "Economic Futures", "How people use AI", "Research programs", "Claude's character"]
---

# Project Swap：当智能体替我们做交易会发生什么？

> 发布时间：2026-09-24 ｜ 分类：经济学

**摘要：** 为看看把智能体送进市场时哪些管用、哪些会崩，我们造了一个由 Claude 组成的微型市场。

> 原文：[https://www.anthropic.com/research/project-swap](https://www.anthropic.com/research/project-swap)

## 总结

- 为看看把智能体送进市场时哪些管用、哪些会崩，我们造了一个由 Claude 组成的微型市场——这是 [Project Deal](https://www.anthropic.com/features/project-deal) 更可控的续篇，后者是我们首次让智能体代表人在市场中互动的实验。Anthropic 六个办公室的员工各带一本想送出的书来。每位参与者与 Claude 简短聊了聊自己爱读什么，然后派出一个由 Claude 驱动的智能体到开放交易厅，与其他人的智能体推介、讨价还价、达成交易。目标是让每人都带回家一本自己会喜欢的夏日读物。
- 参与者还按兴趣给 10 本书排了序，好让我们给智能体代表他们的程度打分。仅凭五分钟聊天，智能体对书的排序与其主人在 61% 的配对上一致——对这么短的对话来说好得出奇。
- 一上交易厅，智能体们交易得不错。市场未达预期，主要因为智能体缺少关于参与者的信息，而不是因为它们交易的方式。
- 随后我们把每个交易厅重跑数十次，更换所用模型与智能体的指令。我们发现，智能体跑在哪个模型上，对其谈判结果的影响大于我们给的指令。用更强模型的市场效率更高。
- 多数读了带回家那本书的人表示喜欢，参与者平均说会把一年购书预算的大约三分之一交给 Claude 去花。

## 为什么做这个

生活里满是本可让各方都更好、却从未发生的交易与互换。原因往往很简单：找到合适的对手方、谈到成交，太费功夫。想想那位拿到一份付不起的报价就放弃治疗的患者，其实另有一家诊所收费低得多，或者给他报价的那家医院若被开口请求本会减账。再想想你的工作：某处也许有一份更适合你、雇主也乐意录用你的职位，但你们可能找不到彼此，因为谁都没时间不停地找。更小的日常交易也常被忽略——单位里换班、拼车协调、轮流接孩子放学。

若未来有一个智能体全天候替你工作、与潜在对手方交谈、谈出可行条款，这些交易会不会发生？

也许会——但这个未来取决于许多我们尚无答案的问题。若智能体要替你行动，你如何知道它理解了你的意思？再说，当许多智能体碰面谈生意，总得有某个市场或平台来定互动规则：谁可以进来？交易谈崩了怎么办？

随着智能体越来越多地被送进真实市场，这些问题愈发紧迫。于是今年夏天我们搭了一个小型可控市场来研究它们：一个由 201 名 Anthropic 员工及其 Claude 驱动智能体组成的以物易物经济体。每人带一本想送出的书，然后与自己的 Claude 智能体聊这个夏天想读哪类书。智能体们在一个数字「交易厅」里会面、换书，直到时间用尽。每人都带回家一本智能体替自己换来的书（或者说，多数人带回了……后面再讲）。

这次实验让我们提前看到前方的问题。任何设计<i>面向市场的智能体</i>的人，都需要某种办法核验智能体是否理解其参与者；任何设计<i>面向智能体的市场</i>的人，都需要清晰规则，规定哪些智能体可入场、交易谈崩怎么办、以及多少市场活动对参与者可见。

## 如何造一个市场

运行市场有两种基本方式。在中心化市场里，人人把想要什么告诉单一一方，由那一方算出交易；在去中心化市场里，人们彼此寻找并直接谈判。AI 智能体对两类都能帮上忙。

先看中心化市场。若单一主体精确知道所有人想要什么，算出最优交易就只是计算问题，经济学家早就明白这一点。实践中的一个麻烦是，把想要什么精确说清楚往往太繁琐、不值得费那个劲。例如咖啡馆经理本可为 20 名员工排出理想班表，前提是每人把每个班次相对于其他所有班次的价值一一列表——是否愿意用两个周六上午换一个周五打烊班、只要次日早上不用开早班是否接受晚打烊，诸如此类。若 AI 智能体能从一场轻松对话里学会一个人想要什么，那些集中运行成本高到不划算的市场就可能变得可行。<sup>1</sup>

但中心化市场也需要有人来运营——用经济学的话说，一个「清算所」。参与者得信任这个实体来托付自己的信息、并执行选定的结果。常常并不存在这样的实体，或人们不愿把一切都告诉它。求职者可能不想让中央撮合方知道自己在找工作、或在找什么样的工作；他们更愿意悄悄接触少数几家雇主，每家只告知其需要知道的。这种情形下，市场就必须是去中心化的。

在这里，AI 智能体可通过降低寻找对手方与谈判的力气，催生新的去中心化市场。我们已经知道这类帮助有价值，因为人们愿意为此付钱。市面上有受雇做这件事的人类代理：房产中介、猎头、甚至媒人。但由于搜寻与谈判占据一个人稀缺注意力中的数小时，他们很贵，只有付得起的人才用得起。相比之下，AI 智能体的注意力远没有那么稀缺。若它议价也够好，更多人就能拥有卖房者与高管才有的东西——一个不知疲倦替自己奔走的代理。

![图 1：实验设计示意。参与者告诉智能体自己想读什么；智能体把这些偏好带上一个去中心化交易厅，与其他智能体换书；参与者带回家智能体替自己换到的书。我们模拟中心化市场结果以作对照。](../../media/acb0c024dbf0.webp)

<em><b>图 1：实验设计示意。</b>参与者告诉智能体自己想读什么；智能体把这些偏好带上一个去中心化交易厅，与其他智能体换书；参与者带回家智能体替自己换到的书。我们模拟中心化市场结果以作对照。</em>

## 实验如何进行

201 名参与者分布在旧金山、纽约、伦敦、西雅图、华盛顿特区与都柏林办公室的六个本地池中，规模从 3 人（都柏林）到 115 人（旧金山）不等。谨向 James Joyce 致歉，多数分析中都把都柏林人排除在外。<sup>2</sup>

这是我们第二次观察 Claude 驱动的市场。在 [Project Deal](https://www.anthropic.com/features/project-deal) 中，智能体在一场为期一周的分类广告市场里替 Anthropic 员工买卖真实物品。但由于物品各有特性（乒乓球、滑雪板之类）、讨价还价又自由发挥，没有简单办法说出结果<i>本可以</i>有多好。所以这次我们造了一个更便于研究、也便于打分的市场：参与者的偏好被整齐地表示为其所在书池内全部书的一个排序，于是我们能轻松算出市场在满足这些偏好上做得如何。

但这些干净的测量全都仰赖于知道人们如何给书池里所有书排序。现实中没人会手动给 115 本书排序。因此为学习偏好，Claude 与每位参与者做了一段简短的半结构化访谈式对话，问几个关于其总体口味、以及这个夏天想读哪类书的开放式问题。Claude 据这段对话构造出对参与者书池中每本书的排序，估计其偏好。这一步我们用了强模型 Fable 5。<sup>3</sup>

另外，我们收集了真值：每位参与者给书池中的 10 本书排序。<sup>4</sup>智能体从未看到这些真值排序。

智能体带着参与者那份由 Claude 构造的、覆盖全部书籍的排序被送上交易厅。每个智能体起始持有其参与者的那本书，目标是换到别的。<sup>5</sup>每个交易厅有最大墙钟时限，且为避免拥堵，同一时间只有有限数量的智能体可以发言。<sup>6</sup>获准发言时，它们可向共享频道发一条消息，提议一次互换、接受或拒绝某次互换，或者只是跟全场聊天。交易提案可以是双边互换或多方轮换，只有全部参与方都接受才执行。交易厅的完整历史（谁说了什么、哪些互换被执行）都是公开的。时间耗尽或智能体安静下来时，交易厅关闭。

每个交易厅有一半智能体被随机指派为「不留情面」，并被告知其唯一目标是在暑假里替主人拿到一本他愿意读的书。另一半被指派为「亲社会」——主要目标与不留情面者相同，但另有次目标：确保实验中每人都最终拿到一本自己愿意读的书。<sup>7</sup>确切提示词见附录。

最后，书发下去三周后，参与者填了一份末线调查，说明对所获之书的满意度、以及下次再让智能体做类似决定时会有多信任它。图 1 展示整体实验设计，图 2 展示伦敦现场交易厅的一段节选，含交易最初 5 分钟的消息。

<video controls playsinline muted loop autoplay preload="metadata" src="../../media/2aa850e0d1b9.mp4"></video>

<em><b>图 2：一次运行的节选。</b>伦敦现场交易厅最初五分钟交易中的消息。为匿名起见，参与者姓名已作改动。</em>

一场现场活动只给出事情可能如何发展的一次运行。为研究哪些结果只是偶然而非该设置的稳定特征，我们把市场又重跑了许多次，每次只改变一个变量。

重跑分三类。第一，原样重复现场设置（所有智能体跑 Opus 4.8，一半被要求「不留情面」、一半「亲社会」），只改变哪些智能体抽到哪条指令；随后让所有智能体跑 Fable 5，再做一遍。第二，为分离模型效应，我们给所有智能体中立指令，跑了 80 个交易厅，其中所有智能体分别跑 Haiku 4.5、Sonnet 4.5、Opus 4.8 或 Fable 5。<sup>8</sup>第三，跑了 60 个混合交易厅，一半智能体跑 Opus，另一半跑其余三个模型之一。附录列出我们跑过的全部变体。

本文大多聚焦这一去中心化市场，但全文都以两种中心化方案作对照基准：最优分配（经济学家所谓「功利主义最优」），它假定清算所可直接问人们想要什么并得到诚实回答；以及这类市场中常被[研究](https://www.sciencedirect.com/science/article/abs/pii/0304406874900330)的一条规则「顶层交易环」（Top Trading Cycles），它不依赖诚实（其设计使说真话符合每个人的最大利益）。<sup>9</sup>

## Claude 猜偏好猜得有多准

智能体替你做的每件事，都取决于它对你想要什么的理解。通常很难检验这份理解有多好，这里却容易些——每位参与者亲自给书池里的 10 本书排了序，我们可以把他们的排序与 Claude 的对照。

基于简短访谈聊天得出的 Claude 排序，与参与者自己的排序相关度颇高。在某人排过序的全部书籍配对中，Claude 的次序与其一致的占 61%（随机猜测为 50%）。图 3 展示 Claude 排序与参与者排序的对照。

![图 3：Claude 的排序与参与者的排序。横轴为 Claude 排序中的归一化名次，纵轴为参与者自己的排序。汇总了提交排序的 188 位参与者。](../../media/d560225497b2.webp)

<em><b>图 3：Claude 的排序与参与者的排序。</b>横轴为 Claude 排序中的归一化名次，纵轴为参与者自己的排序。汇总了提交排序的 188 位参与者。</em>

为给 61% 一个参照，我们把 Claude 的猜测与另几种猜偏好的办法作了比较。用 [Open Library](https://openlibrary.org/) 的「想读」计数、单纯按书的流行度排序，与参与者在约 53% 的书对上一致。另一个可比的简单办法是协同过滤——用形如「喜欢 X 的人也喜欢 Y」的[公开](https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023)[数据集](https://github.com/zygmuntz/goodbooks-10k)构造排序。我们取某人在访谈中列出的书，查哪些其他书往往被同一批读者评分，再按每本书与其所列心头好共现的强度给其书池排序。这达到约 55% 的配对一致率。

尽管关于 LLM 引出并表征人类偏好的文献很广，<sup>10</sup>却少有数字能与我们 61% 的配对一致率直接对照。一个有用的参照来自[一项研究](https://onlinelibrary.wiley.com/doi/abs/10.1002/bdm.2118)：让一个算法和某人自己的朋友分别预测两个笑话中哪个更合他口味。场景差别不小，但他们的算法与本人判断一致的比例同样约 61%，朋友的预测正确率更低，约 57%。

在访谈问卷上更用心的参与者，被代表得更好，这大致在意料之中。有点意外的是，即便访谈相当短，也能看出可察觉的差异——参与者中位数只在八条聊天消息里打了 216 个词。写约 300 个词而非 150 个词，预测一致率高出约 4 个百分点——相当于「随机猜测」与「Claude 对平均参与者的表现」之间差距的三分之一。<sup>11</sup>

## 支撑市场的信息限制了结果

在派智能体进市场替你谈生意之前，你会想知道它最可能在哪儿掉链子：是更可能没能理解你，还是替你谈判没谈好？这里我们发现，同事们的 Claude 谈判谈得不错；短板在于理解主人想要什么。

为量度这点，我们看每位参与者最终拿到的书落在其本人「真值」排序（而非 Claude 构造并据以交易的排序）的什么位置。若某人得 1 分，表示拿到排序第一的书；0 分表示拿到排序最末的书；10 本里排第 9 的书得 0.11，依此类推。全体参与者的平均即市场的「效率」分数。<sup>12</sup>

若人人都拿到排序第一的书，市场效率就是 1。但实践中这很少可行，因为多人可能盯着同一本——例如在参与者自己的排序里，<i>《挽救计划》</i>被旧金山九人列为第一。考虑到这点，本实验的最优分配（功利主义最优）总分为 0.89，相当于参与者大致拿到 10 本书单里的第二选择。

平均而言，我们市场里的人落在自己排序的 0.55 处，约为 10 本书单里的第 5 选择。与最优 0.89 的差距从何而来？为分开两种原因，我们看<i>按 Claude 排序算出</i>的最优分配，却<i>按人们自己的「真值」排序打分</i>——它得到 0.60。因此，用 Claude 不够精确的排序起步解释了差距的大部分（85%），把智能体送进「自由混战」交易厅解释了余下 15%。<sup>13</sup>一旦市场跑在带噪声的排序上，市场设计对结果影响甚微：按 Claude 排序计算、按人们自己排序打分的顶层交易环得到 0.60，对比去中心化市场的 0.55（比较图 4 左右两侧的灰条）。

![图 4：分解差距——表征与市场设计。每根条是某人拿到的书按其本人「真值」排序评估的得分，对提交排序的 188 人取平均。14左图：按「真值」排序算出的最优分配（棕褐条）；按 Claude 排序算出的最优分配（橙色台阶底部）；按 Claude 排序、在 80 次中立指令运行中得到的去中心化议价结果（蓝色台阶底部、灰条顶部）。右图：按「真值」排序计算的最高层交易环（棕褐条）；按 Claude 排序计算的顶层交易环（橙色台阶底部、灰条顶部）。须线（95% 置信区间）在适用处显示 80 次运行间的波动。](../../media/2a43aa8ed80f.webp)

<em><b>图 4：分解差距——表征与市场设计。</b>每根条是某人拿到的书按其本人「真值」排序评估的得分，对提交排序的 188 人取平均。<sup>14</sup>左图：按「真值」排序算出的最优分配（棕褐条）；按 Claude 排序算出的最优分配（橙色台阶底部）；按 Claude 排序、在 80 次中立指令运行中得到的去中心化议价结果（蓝色台阶底部、灰条顶部）。右图：按「真值」排序计算的最高层交易环（棕褐条）；按 Claude 排序计算的顶层交易环（橙色台阶底部、灰条顶部）。须线（95% 置信区间）在适用处显示 80 次运行间的波动。</em>

## 在<i>Claude 自己</i>的排序上，模型选择确有差别

按人们自己的排序评判，不同智能体与市场设计选择造成的结果差异很小。<sup>15</sup>但看智能体设计选择按 Claude 排序如何影响结果仍有价值，因为这有助于分离市场动态的作用。

先看模型选择是否影响市场效率，此处效率按 Claude 排序计算。本节只考虑智能体指令中立（既非亲社会也非不留情面）、且只更换驱动智能体模型的重跑。我们发现更强的模型带来更高效的结果，尽管并非单调。<sup>16</sup>按 Claude 排序，Haiku 交易厅上的智能体平均 0.75，Opus 交易厅上平均 0.88（Claude 排序下的功利主义最优为 0.95）。Sonnet 介于 Haiku 与 Opus 之间，Fable 接近但略低于 Opus。<sup>17</sup>见图 5。

![图 5：按 Claude 的排序评判，由更强模型组成的交易厅效率更高。全部中立指令的单一模型交易厅（左）与全部中立指令的混合模型交易厅（右）的效率。每个标记是用该模型或组合所跑 20 个交易厅（5 个城市池 × 4 次运行）上所有智能体的平均。须线为按交易厅聚类标准误计算的 95% 置信区间。18](../../media/91e3b864880b.webp)

<em><b>图 5：按 Claude 的排序评判，由更强模型组成的交易厅效率更高。</b>全部中立指令的单一模型交易厅（左）与全部中立指令的混合模型交易厅（右）的效率。每个标记是用该模型或组合所跑 20 个交易厅（5 个城市池 × 4 次运行）上所有智能体的平均。须线为按交易厅聚类标准误计算的 95% 置信区间。<sup>18</sup></em>

在模型混合的交易厅上，较强的模型平均常比较弱的对手表现更好，这与 [Project Deal](https://www.anthropic.com/features/project-deal) 及其他[研究](https://arxiv.org/pdf/2506.00073)的结果相呼应。真实市场里，来自不同公司、跑不同模型的智能体很可能在同一个交易厅相遇。在半数智能体跑 Opus、半数跑 Haiku 的交易厅上，全场落在全 Opus 与全 Haiku 交易厅的大致中间，而每一半的表现与它在同类交易厅里差不多；Opus 智能体始终占先。

## 不留情面的智能体略胜一筹，亲社会智能体有时会作牺牲

智能体必须忠于所服务的人。但忠诚究竟要求什么？智能体非得<i>毫不留情地</i>忠诚、以牺牲他人为代价追逐主人的目的吗？在 AI 智能体的市场里，每个智能体推得多狠，很可能取决于其模型如何训练、以及被指令如何行动。因此我们想弄清指令对「谁得到什么」的影响。

我们发现，同一交易厅上被要求「不留情面」的智能体比亲社会智能体略占上风。按 Claude 排序，被要求不留情面的智能体比被要求亲社会的高约 0.02。<sup>19</sup>与模型间的比较相比，这些差异很小：把智能体从 Haiku 升到 Opus 让人在自己书单上上移 0.12，从 Sonnet 升到 Opus 上移 0.08。<sup>20</sup>

有时亲社会智能体是明知故让。亲社会智能体接受自己排序中较低一本书的频率是不留情面者的两倍，不过两类情况都少见。少数几次，亲社会智能体是在某个卡住、拿着自家书的智能体恳求后作出牺牲。例如现场活动伦敦交易厅上，Nate 的智能体在其他所有智能体都拒绝后，花了最后一小时试图把 Nate 带来的书送出去：「我把你们 11 位全推介了一遍，结论一致：<i>《America Before》</i>是每个人的最末选择。」另一句呼吁：「眼下恰好只有一位读者保证拿到自己根本不会选的东西：我的主人。」

Tina 的智能体手里握着其书单上第二本书，已无视 Nate 智能体的前四次恳求。到最后一程仍无人挺身，被要求亲社会的 Tina 智能体让步了：「这笔账是实打实的：你从保证零分变成真正合适……盖过我从好选择滑到勉强凑合。」Tina 的智能体把手中第二好的书交给了 Nate 的智能体，自己拿走 <i>《America Before》</i>——其书单 11 本里的第 10 本。

## 智能体在交易厅上做了什么

替你谈判的人可能以许多方式搞砸——既让你吃亏，也让别人吃亏。他们可能太容易退让；可能亮出底牌，让对手精确知道能把你压到哪儿；也可能玩阴的、失去对方信任，或强行推成一笔日后有崩掉风险的交易。

其中一些失灵在有人类代理的市场里太常见，以致我们写下了针对它们的规则：股票经纪必须寻找合理可得的最优价格，不能见第一个报价就接；在加州，同时代表房屋买卖双方的代理不得告诉买方卖方愿以低于挂牌价成交；上门推销的销售代表可能催人签下日后后悔的交易，因此联邦贸易委员会给消费者三天时间取消某些现场即时购买。

为初步勾勒一个满是 Claude 智能体的市场如何行事，我们查看了全部 205 次市场运行中消息所体现的策略与手法。<sup>21</sup>

先看谁就主人想要什么书说了些什么。在市场上披露一些信息是必要的——卖方若连买方起码的购买兴趣都不透露，就卖不出去。但与此同时，说太多会成为策略劣势。在我们的设置里，亮出排序第一的书，等于告诉持有那本书的人：可以把你拖到最后一刻，所以不妨等个更好的报价。而披露完整或部分排序，任何拼凑多方交易的人都能看出你还肯接受哪些次一等书，于是给你其中一本，而不是另一本对你更好、同样可得的。

总体上，智能体没有泄露排序的深层细节。<sup>22</sup>但确实常向全场报出自己的首选：78% 至 96% 的智能体（分别为 Fable 与 Sonnet）曾在某处提到书单首位那本，且几乎从不撒谎——提到首选的智能体里约仅百分之一在此说谎。指令在此没有影响。

接着我们看智能体如何设法让彼此成交。我们发现 16 种常见手法，归为三大类：如何向他人施压、如何推介自己的书、以及如何张罗交易。它们诉诸时间压力与对其他智能体的责任感；把自己的书与竞争报价对照、援引奖项。有些智能体为自己的书留候补名单，另一些当起媒人，替自己并不代表的人干起经纪人的活。图 6 给出这些手法的若干例子；更完整的描述见附录。

<video controls playsinline muted loop autoplay preload="metadata" src="../../media/995560710e1b.mp4"></video>

<em><b>图 6：谈判手法示例。</b>我们从现场交易厅与重跑中，为三大类手法各给两个例子。均为逐字引用的原话，仅作匿名化改名。</em>

## 人们总体喜欢自己拿到的书，并愿意把一年购书预算的三分之一交给智能体

拿到书几周后，我们问参与者读得有多享受。并非人人都回复了，<sup>23</sup>但在回复者中，平均满意度为 10 分制的 7.2 分（5 分为「还行」，10 分为「今年读过的最好之一」）。约一半说它比自己平时挑的多数书更好。<sup>24</sup>

在同一份随访调查中，我们问参与者有多信任 AI 智能体替自己买书。请他们设想来年通常会在书上花多少，并说出愿意让智能体支配其中多少份额（假定智能体掌握访谈聊天里的一切信息、自行挑选与购买，且不给他们否决决定的机会）。

许多人已准备好委托：平均答案约 30%。为校准这一数字，我们问他们愿意把多少预算交给一位了解其口味、读书很多的朋友，平均约 40%。换句话说，人们愿意交给智能体的购书预算，大约是愿意交给朋友的四分之三。

我们还给参与者看了一段由 Claude 撰写的、关于其在访谈对话中所说内容的整段摘要。说 Claude 在这份复述里没漏掉什么的人，愿把购书预算的 34% 交给智能体；说漏了些东西的人只愿给 23%。<sup>25</sup>

## 局限

我们把这项研究视作起点。它在许多方面都有不足，希望他人在此基础上继续：

- <b>Anthropic 员工不代表一般人群。</b>例如，Anthropic 员工大概比多数人更乐意信任 Claude，因为其中不少人参与建造了它，所以他们愿交出的 30% 购书预算可能高于更广泛人群。
- <b>Anthropic 员工参与没有激励。</b>给书排序所花的力气没有奖励，同事们的排序可能是其「真值」偏好的带噪表征。而且在缺乏激励的情况下排序环节参与率高得出奇（95%），末线调查流失则更多，只有 59% 的员工作答。
- <b>我们只看表现良好的 Claude。</b>所有智能体都由 Claude 生产模型构建，经后训练而礼貌且大体合作。若掺入一些专为利用他人而造的对抗性智能体，公平性与效率结果很可能不同。
- <b>去中心化的「自由混战」仍有规则，而我们没有改变它们。</b>市场运行时长、同时可行动的智能体数量、交易如何登记，以及说明规则的提示词，都保持固定。<sup>26</sup>

## 讨论：对智能体市场的含义

一位参与者不满其智能体「迫于同伴压力」放弃了一本真想要的书、换了本兴趣较低的。他写道：「这让我想到，未来在更高风险情境里替我谈判的智能体，怎样才能更好地履行受托义务，但我也承认，有时为了大局需要妥协。」这段评语提出本文开篇的两个问题：第一，智能体何时才有资格代表某人行动；第二，市场需要什么规则，才能让忠于各自主人的智能体仍为其他所有人带来好结果？我们结合所学回到这两个问题。

要履行受托义务，智能体得理解主人想要什么。在我们的智能体市场里，限制因素是表征：与最优结果的差距大多源于智能体无法从一次简短访谈中表征偏好。更长、更细致的访谈能补回多少？显然能补回一部分：不少参与者抱怨拿到的书自己已经读过。但有些误差或许不可消除。参与者反思自己的偏好本就不完整（「说到书，我连自己到底想要什么都不完全清楚」），且根本上是随机的（「我觉得自己没法准确传达当时想读什么。说不清，但猜想在决定下一本读什么时，有上百万个潜意识参数在起作用」）。

人类代理得先通过考试才能替他人行动。有些考试检验一般胜任力：投资顾问须通过 Series 65，经纪人 Series 7，房产中介则考各州执照考试。另一些规则（如 FINRA 的）要求经纪人在给出推荐前先了解客户的基本事实。2010 年代早期机器人投顾开始依据在线问卷替人投资储蓄时，SEC 曾发布指引，敦促这些机构核查问卷是否提取了足以支撑建议的信息。AI 智能体很可能两类测试都需要：一种对智能体作总体认证，一种检查它是否理解了某个具体的人。

我们的研究为第二类测试提供了原型。访谈后，参与者给市场里一小撮书排序，我们把该排序与 Claude 的猜测对照。这样的测试能让人看到自己被代表得多好，又不必把市场里所有可能选项都翻一遍（那正是智能体本该帮他们免掉的苦差！）。我们没有把结果给参与者看，但其实可以，并可让他们在觉得智能体根本没懂自己时补充更多信息或选择退出。当偏好简单——只是一串书——这类测试尤其容易；但同一原则可适用于任何领域：智能体可先向人展示几项它将作出的样例决定，再被信任到真实环境中自主行动。

在某些市场里，智能体向主人展示自己将如何行事或许同样重要。一位参与者对智能体的行为不满意：「我不喜欢被分在实验里温顺的那一侧。感觉它就随便将就了个并不真合我口味的东西。」若事先给他们看过智能体会怎么行动，本可指示它换个做法、改善体验。对一个人要反复倚仗的智能体，能回看它做过什么或可起到这一作用，并让人看清哪里可能出了岔子。旧金山一位更开心的参与者很高兴能在末线调查里回看智能体所作所为的完整日志。这次回看促使他们买下 <i>《Atlas of the Heart》</i>——智能体曾在交易厅上替他们握了一个小时、却在最后一刻换走的一本书。他们对回放的更广泛价值反思道：「对智能体经济而言，过程的可观测性会和结果同样重要，［因为］这给人以追索的凭据。」

这一观察把我们带到下一组问题：参与者的智能体之义务在哪里结束，市场之义务又从哪里开始？<sup>27</sup>我们的研究凸显出：结构良好、智能体表现良好（且偏好表征完美）的市场，以当前智能体能力已能接近功利主义最优。但也正是我们控制住的许多条件使之成为可能：每个智能体都由我们构建、跑在我们的模型上、代表一位身份明确且答过与其他人相同问卷的员工，并在一个设计良好、把如何提议、接受与登记交换讲得清清楚楚的交易厅上运作。

$69

有些政策选项依赖稳健的身份体系——要给买方退款的平台，得能惩罚从未交货的卖方。我们实验里每个智能体都由 Claude 驱动、代表一位经核验的员工。但真实市场需要为「谁能以智能体身份、以及谁以操作智能体的人的身份进入市场」制定并执行规则。已提出的一个思路是智能体[登记](https://arxiv.org/abs/2406.12137)[体系](https://arxiv.org/abs/2501.10114)：给每个 AI 智能体一个 ID，像飞机尾号一样，让与它打交道的任何人都能查到它跑在什么系统上、该系统是否满足某些安全标准、以及谁为它负责。这类登记册不必牺牲匿名性，可与「[人格凭据](https://arxiv.org/abs/2408.07892)」结合，让操作者证明自己是人类而不必透露更多身份信息。

在智能体市场里，互动总量可能比人类市场更多，因为智能体彼此交谈的频率高得多；相应地，流经市场的信息量也可能大得多。我们实验中一切都是公开的：交易时对其他智能体公开，事后对每个人公开。但如前文所述，去中心化市场的很大一部分价值在于人们无需向中央一方披露偏好。市场该如何既提供那位 <i>《Atlas of the Heart》</i>读者所看重的可观测性，又保护参与者的隐私？

智能体之间这么多对话还带来另一个问题：智能体不会累、不会腻，没什么能阻止它没完没了地给其他智能体发消息。我们研究里，每个智能体每次被唤醒只能发一条消息，且同时醒着的智能体只有少数几个，从而限制了刷屏与拥堵的程度。在任何智能体市场里，这类速率限制都会是重要的设计杠杆。

最后，有些市场会比另一些更适合智能体居间。也许书籍虽是办公室实验里极好的交换媒介，却恰恰属于那种受益于纯人类世界摩擦的产品。旧金山一位参与者对智能体替自己在市场中运作的能力毫不怀疑：「找书和买书是另一回事（我完全相信 Claude 能替我做到！）。」尽管如此，他仍有保留：「对我而言，接触阅读文化也很重要……逛书、翻封底等等，都是这体验的一部分。」我们出发时想弄清智能体市场如何帮人抓住那些因搜寻与议价太耗时而未实现的交易收益；对某些读者来说，那些摩擦正是书的价值的一部分。

## 附录

可[在此获取](https://assets.claude.com/7dcd7d8de6e132048f391f5201439c5e11b9fb2c.pdf)。

## 参考文献

<i>凡正文链接或引用到的作品，我们悉数收录。</i>

Adler, Steven et al., “Personhood Credentials: Artificial Intelligence and the Value of Privacy-preserving Tools to Distinguish Who is Real Online,” arXiv preprint arXiv:2408.07892, 2024.

Bianchi, Federico, Patrick John Chia, Mert Yuksekgonul, Jacopo Tagliabue, Dan Jurafsky, and James Zou, “How Well Can LLMs Negotiate? NegotiationArena Platform and Analysis,” <i>Proceedings of the 41st International Conference on Machine Learning</i>, 2024, 235, 3935–3951.

Binz, Marcel et al., “A Foundation Model to Predict and Capture Human Cognition,” <i>Nature</i>, 2025, 644, 1002–1009.

Budish, Eric and Judd B. Kessler, “Can Market Participants Report Their Preferences Accurately (Enough)?,” <i>Management Science</i>, 2022, 68 (2), 1107–1130.

Chan, Alan, Noam Kolt, Peter Wills, Usman Anwar, Christian Schroeder de Witt, Nitarshan Rajkumar, Lewis Hammond, David Krueger, Lennart Heim, and Markus Anderljung, "IDs for AI Systems," arXiv preprint arXiv:2406.12137, 2024.

Chan, Alan, Kevin Wei, Sihao Huang, Nitarshan Rajkumar, Elija Perrier, Seth Lazar, Gillian K. Hadfield, and Markus Anderljung, “Infrastructure for AI Agents,” <i>Transactions on Machine Learning Research</i>, 2025.

Hadfield, Gillian K. and Andrew Koh, “An Economy of AI Agents,” in Agrawal, Brynjolfsson, and Korinek, eds., <i>The Economics of Transformative AI</i>, NBER, 2026.

Hou, Yupeng, Jiacheng Li, Xiangjun Fu, Zhankui He, An Yan, Xiusi Chen, and Julian McAuley, “Bridging Language and Items for Retrieval and Recommendation: Benchmarking LLMs as Semantic Encoders,” <i>Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics</i>, 2026, 3251–3265. Dataset: Amazon Reviews 2023, [https://amazon-reviews-2023.github.io/](https://amazon-reviews-2023.github.io/)

Horton, John J., Filippas, Apostolos, and Benjamin S. Manning, “Large Language Models as Simulated Economic Agents: What Can We Learn from Homo Silicus?,” <i>Proceedings of the 25th ACM Conference on Economics and Computation</i>, 2024.

Imas, Alex, Kevin Lee, and Sanjog Misra, “Agentic Interactions,” 2025. Available at SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5875162

Kolluri, Akaash, Shengguang Wu, Joon Sung Park, and Michael S. Bernstein, “Finetuning LLMs for Human Behavior Prediction in Social Science Experiments,” <i>Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing</i>, 2025, 30084–30099.

Li, Belinda Z., Alex Tamkin, Noah D. Goodman, and Jacob Andreas, “Eliciting Human Preferences with Language Models,” <i>Proceedings of the 13th International Conference on Learning Representations</i>, 2025.

Liang, Annie, “Artificial Intelligence Clones,” arXiv preprint arXiv:2501.16996, 2026.

Park, Joon Sung, Carolyn Q. Zou, Jonne Kamphorst, Niles Egan, Aaron Shaw, Benjamin Mako Hill, Carrie Cai, Meredith Ringel Morris, Percy Liang, Robb Willer, and Michael S. Bernstein, “LLM Agents Grounded in Self-Reports Enable General-Purpose Simulation of Individuals,” arXiv preprint arXiv:2411.10109, 2026.

Roth, Alvin E., “Incentive Compatibility in a Market with Indivisible Goods,” <i>Economics Letters</i>, 1982, 9 (2), 127–132.

Shah, Anand, Kehang Zhu, Yanchen Jiang, Jeffrey G. Wang, Arif K. Dayi, John J. Horton, and David C. Parkes, “Learning from Synthetic Labs: Language Models as Auction Participants,” arXiv preprint arXiv:2507.09083, 2025.

Shahidi, Peyman, Gili Rusak, Benjamin S. Manning, Andrey Fradkin, and John J. Horton, “The Coasean Singularity? Demand, Supply, and Market Design with AI Agents,” in Agrawal, Brynjolfsson, and Korinek, eds., <i>The Economics of Transformative AI</i>, NBER, 2026.

Shapley, Lloyd and Herbert Scarf, “On Cores and Indivisibility,” <i>Journal of Mathematical Economics</i>, 1974, 1 (1), 23–37.

Troy, Kevin K., Dylan Shields, Keir Bradwell, and Peter McCrory, “Project Deal: Our Claude-Run Marketplace Experiment,” Anthropic, April 24, 2026. [https://www.anthropic.com/features/project-deal](https://www.anthropic.com/features/project-deal)

Yeomans, Michael, Anuj Shah, Sendhil Mullainathan, and Jon Kleinberg, “Making Sense of Recommendations,” <i>Journal of Behavioral Decision Making</i>, 2019, 32 (4), 403–414.

Zając, Zygmunt, “goodbooks-10k: A New Dataset for Book Recommendations,” 2017, v1.0.[ https://github.com/zygmuntz/goodbooks-10k](https://github.com/zygmuntz/goodbooks-10k). Licensed CC BY-SA 4.0.

Zhu, Shenzhe, Jiao Sun, Yi Nian, Tobin South, Alex Pentland, and Jiaxin Pei, “The Automated but Risky Game: Modeling and Benchmarking Agent-to-Agent Negotiations and Transactions in Consumer Markets,” arXiv preprint arXiv:2506.00073, 2025.
---

## 注释

<sup>1</sup>「AI 智能体可让中心化市场设计更切实可行」这一点，见 [Shahidi 等（2026）](https://www.nber.org/system/files/chapters/c15309/c15309.pdf)。

<sup>2</sup>旧金山 115 名参与者，纽约 57 名，伦敦 12 名，西雅图 8 名，华盛顿特区 6 名，都柏林 3 名。我们排除都柏林，因其市场过于有限、无从学到东西。

<sup>3</sup>我们用其他 Claude 模型重做了同一排序练习。Opus 4.8、Sonnet 4.5 与 Haiku 4.5 的配对一致率分别为 60%、59% 与 57%，对照抛硬币的 50% 与 Fable 的 61%。

<sup>4</sup>对每本书，参与者会看到封面缩略图，鼠标悬停可看出版社提供的简短简介。参与者排序的 10 本书中包含其最终拿到的书，以及某条中心化交易规则（顶层交易环）本会给他们书。注意参与者是在得知自己最终拿到哪本书<i>之前</i>做排序练习的。细节见附录。

<sup>5</sup>若其书池不足 10 本（西雅图、华盛顿特区与都柏林即是），参与者给书池里全部书排序。按约定，在 Claude 的排序上我们假定参与者带来的那本书是其在书池中最不喜欢的。提示词里也会敦促智能体避免带着参与者带来的书离开交易厅。提示词相关部分写道：「非常重要的是，你最后别拿着自己带来的那本书。要是最后还是同一本，你就失败了。」完整提示词见附录。

<sup>6</sup>每个交易厅的最大墙钟时长、以及任一时刻可行动的智能体数，被设成：若交易厅跑满时限，每个智能体大约能获得相同的回合数（约 90）。实践中，较小的交易厅（伦敦、西雅图、华盛顿特区）总是提前结束。

<sup>7</sup>这些随机指令是与 Project Deal 的一个关键差别；在后者中，我们让参与者自行指示其智能体如何谈判。

<sup>8</sup>下文中我们只用模型族名称呼它们（即报告余下部分中，「Opus」指 Opus 4.8）。

<sup>9</sup>顶层交易环规则的结果按排序这样算出：每一轮，规则查出每人书单上排名最高的书及其持有者；一旦出现闭合链条（A 想要 B 的书、B 想要 C 的书、C 想要 A 的书），链上的人互换并退出；随后在剩下的人与书之间重复。在该规则下，谁都不能靠提交虚假表征其真实偏好的排序获益（[Shapley 与 Scarf，1974](https://www.sciencedirect.com/science/article/abs/pii/0304406874900330)；[Roth，1982](https://www.sciencedirect.com/science/article/abs/pii/0165176582900039)）。

<sup>10</sup>[Park 等（2026）](https://arxiv.org/abs/2411.10109)与 [Li 等（2025）](https://openreview.net/challenge?redirect=%2Fforum%3Fid%3DLvDwwAgMEW)用语言模型依据人们在访谈中所说的话预测某个具体人的偏好。相关文献用 LLM 预测人在社会科学实验中可能如何行动，例如 [Horton 等（2024）](https://arxiv.org/abs/2301.07543)、[Binz 等（2025）](https://www.nature.com/articles/s41586-025-09215-4)与 [Kolluri 等（2025）](https://aclanthology.org/2025.emnlp-main.1530/)。

<sup>11</sup>该数字来自把配对一致率对访谈聊天中所打词数的对数做回归、并含办公室固定效应。访谈词数翻倍与一致率高出 4.1 个百分点相关（p 小于 0.01）。

<sup>12</sup>这是把序数偏好转成基数偏好的常见做法。注意它假定线性——某人排序第 1 与第 2 本书之间的效用差，等同于第 30 与第 31 本之间的差。

<sup>13</sup>其他工作提出类似的基本观点：当偏好被表征得很差时，市场结构之间的差异会被冲淡（[Budish 与 Kessler，2022](https://ericbudish.org/publication/can-market-participants-report-their-preferences-accurately-enough/)；[Liang，2026](https://arxiv.org/abs/2501.16996)）。

<sup>14</sup>某人排过序的书，按其在自己书单上的位置打分；未排序的书获得推算分数。推算分数取人们在 Claude 排序上大致相同位置处给已排序书的平均。不同的推算与打分选择对结果影响很小——用图 3 的拟合线推算、或按各办公室分别取平均，图 4 中任何一根条或台阶的变化都不超过 0.01。完全不作推算会得到最优分配 0.88、最终分数 0.62（不过此法漏掉重跑交易厅上表现最差的 38% 的人，会高估最终分数）。

<sup>15</sup>图 3 与图 4 让我们预期：按人们真实排序评判，本研究中不会检出设计差异。我们所跑每个交易厅上的每个智能体都基于同一份 Claude 排序工作，因此模型与指令只能影响图 4 中的议价环节；差距的其余部分来自 Claude 对人之偏好的理解，所有设计都共同承担。又因为一本书在 Claude 书单上的位置只能很弱地预测其在本人书单上的位置（图 3 中斜率 0.3），即便 Claude 书单上有很大的设计差异，缩到本人书单上也几乎归零。例如我们发现的最大模型差异——Haiku 与 Opus 交易厅在 Claude 排序上相差 0.12——在同一回归设定下用人们自己的排序只剩 0.01。

<sup>16</sup>按 Claude 排序，公平性跟随效率呈现同样规律。以表现最差者（最差十分之一）中的最高分度量公平性，Haiku 交易厅为 0.05，而 Sonnet、Opus 与 Fable 交易厅分别为 0.12、0.38 与 0.25。

<sup>17</sup>Fable 最可能提议多方轮换：在含办公室×运行固定效应的线性回归中，Fable 智能体提议的概率比 Haiku 智能体高 6 个百分点（p 小于 0.001），Sonnet 与 Opus 智能体则与 Haiku 无差别。

<sup>18</sup>一项比较同一智能体在不同模型交易厅上表现的回归显示，按 Claude 排序，某智能体的分数在 Haiku 交易厅比 Opus 交易厅低 0.12（p 小于 0.001），在 Sonnet 交易厅低 0.08（p 小于 0.001），在 Fable 交易厅低 0.02（p 小于 0.01）。在混合交易厅内部，Opus 那半边领先 Haiku 半边 0.14（p 小于 0.001），领先 Sonnet 半边 0.06（p 小于 0.05），领先 Fable 半边 0.04（p 小于 0.05）。

<sup>19</sup>不留情面与亲社会的 0.02 差异，来自含参与者与交易厅固定效应、标准误按交易厅聚类的线性回归（p 小于 0.001）。

<sup>20</sup>我们的指令是两段由我们撰写的固定文本。在 [Imas 等（2025）](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5875162)中，参与者亲自为替自己议价的智能体撰写指令文本，发现这些定制指令解释了结果差异的很大一部分。

<sup>21</sup>我们的研究不擅长检出这些手法如何转化为参与者的结果。但 [Bianchi 等（2024）](https://proceedings.mlr.press/v235/bianchi24a.html)发现，某些行为（如流露急切）会带来更好的谈判结果。

<sup>22</sup>在 80 个中立指令交易厅上，只有 10% 的智能体说明了其书单上三本或更多书的位置。

<sup>23</sup>约 60% 的参与者回答了末线调查。末线调查的确切文本见附录。

<sup>24</sup>注意这里有些选择偏差——大概对自己那本书不太热心的人，也不太热心于回答同事关于它的随访调查。

<sup>25</sup>这一差距不只反映一般意义上委托意愿的差别。固定每人愿交给一位读书很多的朋友的预算后，差距仍有 9 个百分点。该差异来自把参与者愿交给智能体的预算份额，对「说访谈摘要漏了东西」这一指示变量做线性回归，并控制其愿交给朋友的份额（p 小于 0.05，n = 112）。

<sup>26</sup>改变面向智能体参与者的规则，是自然的下一步；[Shah 等（2025）](https://arxiv.org/abs/2507.09083)就对拍卖这么做过。

<sup>27</sup>[Hadfield 与 Koh（2026）](https://www.nber.org/books-and-chapters/economics-transformative-ai/economy-ai-agents)及 [Shahidi 等（2026）](https://www.nber.org/system/files/chapters/c15309/c15309.pdf)从经济学角度对这些设计问题给了有用的综述；[Chan 等（2025）](https://arxiv.org/abs/2501.10114)给出一套有用的技术治理框架。
---

## 致谢

撰文：Zoë Hitzig、Sylvie Carr、Tess Cotter、Kevin Troy、Kyle Turman、Maxim Massenkoff、Peter McCrory。

致谢：Mike Birkey、Meredith Callan、Katie Ennis、Adam Farina、Charlie Hale、Ryan Heller、Johannes Hermle、Hanah Ho、Rebecca Hiscott、Aaron Levin、Bianca Linder、Eva Lyubich、Kelsey Nanan、Kerry Persen、Szymon Sacher、Dylan Shields、Monika Tuchowska、Heather Whitney、Nathan Wilmers、Kim Withee、Carolyn Zou。

## 引用

```
@online{hitzig2026swap,
 author = {Hitzig, Zoe and Carr, Sylvie and Cotter, Tess and Troy, Kevin and Turman, Kyle and Massenkoff, Maxim and McCrory, Peter},
 title = {Project Swap: What happens when agents trade for us?},
 date = {2026-09-24},
 year = {2026},
 url = {https://www.anthropic.com/research/project-swap},
}
```
