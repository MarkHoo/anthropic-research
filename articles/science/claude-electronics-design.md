---
title: "在真实世界的电子设计上测试 Claude"
lang: zh
source: "https://www.anthropic.com/research/claude-electronics-design"
published: 2026-11-09
updated: 2026-11-09T18:51:01Z
categories: ["science"]
tags: ["Reasoning", "Benchmarks", "Tool use", "Partnerships", "Discovery"]
---

# 在真实世界的电子设计上测试 Claude

> 发布时间：2026-11-09 ｜ 分类：科学

**摘要：** 我们让 Claude Fable 5.2 根据简短提示设计三种电子设备：免提通话音箱、语音助手中枢和掌上虚拟宠物。Diode Computers 用它的文件做出了可运行的原型。

> 原文：[https://www.anthropic.com/research/claude-electronics-design](https://www.anthropic.com/research/claude-electronics-design)

一年多前，我们开始测试 Claude 设计基础电子电路的能力。我们[与 Diode Computers 合作](https://claude.com/resources/articles/making-claude-a-better-electrical-engineer)<sup>1</sup>——一家设计和制造电路板的公司——用简单任务训练 Claude，例如阅读芯片数据手册、推算芯片运行所需的外围元件。当时我们实验的模型还无法可靠地完成电路板布局，也难以设计出彼此契合的元件。如今，Claude 已经能够从头到尾设计电子硬件并做出原型。

工程设计一款电子设备，需要走完许多复杂步骤并兼顾实际约束。你不仅要设计和仿真电路板，还要推敲板子的物理布局及其表现、建模机械部件、编写固件——同时始终跟踪哪些元件容易采购、工厂具备什么样的生产能力。

[视频](https://www.youtube.com/watch?v=vdYynH177h0)

为看清更新的 Claude 模型在这一领域的进步，我们再次与 Diode 合作，这次让 Claude Fable 5.2 设计三款电子设备：免提通话音箱、语音助手中枢和掌上虚拟宠物。在极少提示下，Claude 就能用几何推理完成每块电路板的布局，预判制造约束，并确保设计能在这些约束内工作。它会修改自己的成果，用计算机辅助设计（CAD）软件建模，最后指导人类工程师做出无需改动电路即可工作的原型。

每个设计，我们都先给 Claude 一段简单提示，说明要做什么设备及其主要硬件要求。例如免提通话音箱的提示要求「一个通过 USB-C 接入电脑的圆饼状设备，含麦克风和扬声器，支持带 PCB 天线的蓝牙」。Claude 随后写出设备规格、绘制清晰的视觉原理图、选择在印刷电路板（PCB）上放置元件的位置、布设元件之间的铜箔连线、设计可 3D 打印的外壳、编写固件，并准备物料清单。Diode 在 Claude 的指导下组装电路板并运行固件。最终结果是一只使用数周后仍能工作的免提通话音箱原型。

Claude 用类似流程做出了语音助手中枢和虚拟宠物，两者目前也都运转良好。由于这些设备只是早期原型，我们还不知道它们在持续使用下能撑多久、或能否通过商业认证。

![依据 Claude 的设计做出的三款设备，从左到右：电池供电的掌上宠物、家用语音助手中枢、USB 免提通话音箱。每一款的电子部分、外壳和固件都由 Claude 完成。](../../media/db9bd42cbade.webp)

*Figure 1：依据 Claude 的设计做出的三款设备，从左到右：电池供电的掌上宠物、家用语音助手中枢、USB 免提通话音箱。每一款的电子部分、外壳和固件都由 Claude 完成。*

## 用推理解几何问题

Fable 5.2 与我们早前测试所用模型最实质的差别，在于它把复杂几何问题推理得有多好——比如在电路板上把元件放在哪里、如何在其间布设铜箔连线。

早前的模型连基础元件怎么摆都费劲，例如把配套元件放得离所服务的芯片太远，或把接口方向弄反。相比之下，Fable 5.2 产出的布局更紧凑、更实用。它优先布设最重要的连线：承载高速信号或大电流的、或者对噪声敏感的那些。例如为语音助手中枢，Claude 先布 USB 和以太网连接，它们沿成对的走线（板上细长的铜条）传输信号。它一次布一对走线，让每对中的两条长度相同、间距正确。它还加入调谐图形——用小锯齿延长某条走线，使信号同时到达——并安排电源各部分以提高效率。

为展示 Fable 5.2 在电路板布局上比早期模型强多少，我们请 Diode 运行 PCB Gym——一个内部基准，按模型在「布局已被抹去的板子设计」上放置元件和重新布线的表现打分。Fable 5.2 得分 69%，而 Fable 5 为 25%（图 2）。它在 [BenchCAD 2.1](https://github.com/BenchCAD-org/benchcad-2-main/releases/tag/v2.1) 上也表现更好，这是一个公开基准，测试模型能否从工程图纸和渲染图像重建三维零件、装配体和电路板。Fable 5.2 得分 83.5%，接近其前身 Claude Fable 5.1 的两倍。

![近期前沿模型在 Diode PCB Gym 上的得分与总 API 成本的关系图。该基准要求模型在被抹去布局的电路板上放置元件并布设连线。](../../media/6d4386cd368a.webp)

*Figure 2：近期前沿模型在 Diode PCB Gym 上的得分与总 API 成本的关系图。该基准要求模型在被抹去布局的电路板上放置元件并布设连线。*

## 修改设计

早前的模型在设计 PCB 布局时很少修改自己的成果，即便已经明显看出其摆放选择根本无法完成布线。过去一年里，Diode 用这些模型设计了许多完成度 95% 却依然不可用的板子。

而 Claude 一旦发现某个设计行不通，会无需提示就改变方向。例如设计免提通话音箱的四层铜电路板时，它把信号重新分配到两颗芯片的不同引脚上。这让音箱触摸感应控件下方的走线能留在同一层而互不交叉。后来，当板子背面过于拥挤时，Claude 交换了可互换引脚上的信号，并把整块板的一个角重新布了一遍，而不是靠增加层间跳线来打补丁。

在为语音助手中枢的设计文件布设走线时，Claude 注意到铜箔连线「缠得没法用眼睛追踪了」，并推理道：「我应该直接把这些走线撕掉重来。」它随后删除并重新布设铜箔连线数十次，直到找到可行的排布。

![语音助手中枢在 Claude 重排连线前后的布线。左：麦克风的电源走线（蓝线）绕着声孔处的接地环走，正面一条走线（红）跨过该环，而一个过孔（连接各层铜箔的小孔）被放在麦克风焊盘之间。右：Claude 重新布设电源走线后的同一区域，环已清空并接地。Claude 重做左图版本的理由：「把过孔放在底部开孔 MEMS 麦克风下方风险太大，即便间隙在技术上合规，所以我想把两个相同麦克风封装的局部布线干净地重做一遍。」](../../media/00e5f37c8936.webp)

*Figure 3：语音助手中枢在 Claude 重排连线前后的布线。左：麦克风的电源走线（蓝线）绕着声孔处的接地环走，正面一条走线（红）跨过该环，而一个过孔（连接各层铜箔的小孔）被放在麦克风焊盘之间。右：Claude 重新布设电源走线后的同一区域，环已清空并接地。Claude 重做左图版本的理由：「把过孔放在底部开孔 MEMS 麦克风下方风险太大，即便间隙在技术上合规，所以我想把两个相同麦克风封装的局部布线干净地重做一遍。」*

## 使用软件与文档

当某个设计决策取决于特定元件的细节时，Claude 常会去查该元件的数据手册——制造商发布的技术文档。当被问及掌上宠物没有电池能否工作时，Claude 读了充电芯片的数据手册，回答说可以靠 USB 供电运行，但预测充电指示灯会闪烁，因为充电器会不断给电池位置上的一个小电容反复充电。<sup>2</sup>

为给语音助手中枢布设连线，Claude 先用了 Diode 提供的设计软件，可借此调用 KiCad（一款广泛使用的电路板设计程序）内置的布线器（画走线的工具）。KiCad 的布线器每次在 Claude 选定的两点之间画一条走线。但中枢有从 100 针接口引出的长走线，Claude 判断逐条布设需要太多逐步指导。

于是 Claude 自己写了个布线器：一个把板子划分成网格、再搜索网格为每条走线找到畅通路径的算法。大约半小时内，Claude 就有了一个能在约一秒内布好每条长走线的布线器。当 Claude 发现一条音频时钟走线离以太网走线太近时，它调整布线器，为敏感走线留出更多空间。

## 跟踪约束与下游影响

设计某一处所做的决策会产生下游影响，Claude 对此始终跟踪。在设计每台设备的外壳时，它写代码检查电路板的三维模型能否放进外壳、且元件不发生碰撞。例如它发现音箱的板子无法直接垂直放入外壳，因为静音开关会撞到后壁。Claude 算出，若安装时把板子倾斜约 25 度就能放进去。它在三维模型里验证了这一点，并把该步骤加进装配说明。

设计语音助手中枢的外壳时，Claude 算出 25 毫米长的麦克风声道（让声音到达麦克风的开孔）会在 3.4 kHz 附近共振。它推理说，这「正好落在语音频段」，「虽不算理想，但用于语音助手仍可用。更好的办法是做成楔形外壳，后部高、向前逐级降低。」楔形把声道缩短到约 10 毫米，把共振频率提高到约 8.9 kHz，恰好在语音所用频段的边缘。Claude 还为音箱写了固件：音量变大时调暗 LED 灯环，使设备保持在它设计进板子的电流上限之内。

![Claude 为家用语音助手中枢所做的设计与成品原型。外壳的 CAD 建模代码、电路板布局和固件都由 Claude 编写。](../../media/d0f8395f393f.webp)

*Figure 4：Claude 为家用语音助手中枢所做的设计与成品原型。外壳的 CAD 建模代码、电路板布局和固件都由 Claude 编写。*

## 面向真实制造做设计

在电子设计中，工程师必须在现实世界的约束内工作。也就是说，他们得确保工厂真能造出自己想做的东西。做法是跑两类检查：可制造性设计（DFM）检查，把电路板的几何形状与工厂的制造极限比对；以及采购检查，确认经销商处有元件库存。

Claude 自己跑了这些检查，并把结果分成「需修复的问题」和「可忽略的告警」。它对语音助手中枢的检查把六条过细的阻焊层（电路板上的保护涂层）碎片标为无法制造。Claude 通过加宽阻焊层开口修好了它们，没有移动任何元件。检查还把两个地之间的连接（电流的共用回流路径）报为错误，因为自动检查器没认出该连接是有意为之。Claude 正确推理出它不会影响性能，便忽略了该告警。

Diode 直接依据 Claude 的设计文件制造了全部三块板子，没有就调整来回沟通。工厂和工程师往往要经历多轮制造变更，Diode 团队告诉我们，他们很意外这次不必如此。

**第 1 层：正面**

![The speakerphone’s four copper layers. The dashed circle marks the touch wheel, where copper electrodes sense the user’s finger. Moving a track from one layer to another requires drilling a hole in the board, and under the touch wheel, that hole would go through an electrode. To avoid this, Claude kept each signal track under the wheel on a single layer, and it chose the chips’ pin assignments so that those tracks wouldn’t need to cross one another. It also kept the area around the Bluetooth antenna (the zigzag at the top) clear of other copper and holes on every layer, so nearby metal wouldn’t weaken its signal.](../../media/065b34ce93f6.webp)

*The speakerphone’s four copper layers. The dashed circle marks the touch wheel, where copper electrodes sense the user’s finger. Moving a track from one layer to another requires drilling a hole in the board, and under the touch wheel, that hole would go through an electrode. To avoid this, Claude kept each signal track under the wheel on a single layer, and it chose the chips’ pin assignments so that those tracks wouldn’t need to cross one another. It also kept the area around the Bluetooth antenna (the zigzag at the top) clear of other copper and holes on every layer, so nearby metal wouldn’t weaken its signal.*

**第 2 层：内层 1**

![The speakerphone’s four copper layers. The dashed circle marks the touch wheel, where copper electrodes sense the user’s finger. Moving a track from one layer to another requires drilling a hole in the board, and under the touch wheel, that hole would go through an electrode. To avoid this, Claude kept each signal track under the wheel on a single layer, and it chose the chips’ pin assignments so that those tracks wouldn’t need to cross one another. It also kept the area around the Bluetooth antenna (the zigzag at the top) clear of other copper and holes on every layer, so nearby metal wouldn’t weaken its signal.](../../media/1fe1a0b36e28.webp)

*The speakerphone’s four copper layers. The dashed circle marks the touch wheel, where copper electrodes sense the user’s finger. Moving a track from one layer to another requires drilling a hole in the board, and under the touch wheel, that hole would go through an electrode. To avoid this, Claude kept each signal track under the wheel on a single layer, and it chose the chips’ pin assignments so that those tracks wouldn’t need to cross one another. It also kept the area around the Bluetooth antenna (the zigzag at the top) clear of other copper and holes on every layer, so nearby metal wouldn’t weaken its signal.*

**第 3 层：内层 2**

![The speakerphone’s four copper layers. The dashed circle marks the touch wheel, where copper electrodes sense the user’s finger. Moving a track from one layer to another requires drilling a hole in the board, and under the touch wheel, that hole would go through an electrode. To avoid this, Claude kept each signal track under the wheel on a single layer, and it chose the chips’ pin assignments so that those tracks wouldn’t need to cross one another. It also kept the area around the Bluetooth antenna (the zigzag at the top) clear of other copper and holes on every layer, so nearby metal wouldn’t weaken its signal.](../../media/2df28c53809c.webp)

*The speakerphone’s four copper layers. The dashed circle marks the touch wheel, where copper electrodes sense the user’s finger. Moving a track from one layer to another requires drilling a hole in the board, and under the touch wheel, that hole would go through an electrode. To avoid this, Claude kept each signal track under the wheel on a single layer, and it chose the chips’ pin assignments so that those tracks wouldn’t need to cross one another. It also kept the area around the Bluetooth antenna (the zigzag at the top) clear of other copper and holes on every layer, so nearby metal wouldn’t weaken its signal.*

**第 4 层：背面**

![The speakerphone’s four copper layers. The dashed circle marks the touch wheel, where copper electrodes sense the user’s finger. Moving a track from one layer to another requires drilling a hole in the board, and under the touch wheel, that hole would go through an electrode. To avoid this, Claude kept each signal track under the wheel on a single layer, and it chose the chips’ pin assignments so that those tracks wouldn’t need to cross one another. It also kept the area around the Bluetooth antenna (the zigzag at the top) clear of other copper and holes on every layer, so nearby metal wouldn’t weaken its signal.](../../media/4ab4837eac98.webp)

*The speakerphone’s four copper layers. The dashed circle marks the touch wheel, where copper electrodes sense the user’s finger. Moving a track from one layer to another requires drilling a hole in the board, and under the touch wheel, that hole would go through an electrode. To avoid this, Claude kept each signal track under the wheel on a single layer, and it chose the chips’ pin assignments so that those tracks wouldn’t need to cross one another. It also kept the area around the Bluetooth antenna (the zigzag at the top) clear of other copper and holes on every layer, so nearby metal wouldn’t weaken its signal.*

**第 1 层：正面**

![The voice-assistant hub’s four copper layers. Claude added two areas of grounded copper to the power layer (green), directly behind most of the tracks on the back of the board that carry high-speed signals. This gives the signals a nearby return path, which helps reduce interference.](../../media/12ed78051e5e.webp)

*The voice-assistant hub’s four copper layers. Claude added two areas of grounded copper to the power layer (green), directly behind most of the tracks on the back of the board that carry high-speed signals. This gives the signals a nearby return path, which helps reduce interference.*

**第 2 层：内层 1**

![The voice-assistant hub’s four copper layers. Claude added two areas of grounded copper to the power layer (green), directly behind most of the tracks on the back of the board that carry high-speed signals. This gives the signals a nearby return path, which helps reduce interference.](../../media/8e99fce64e15.webp)

*The voice-assistant hub’s four copper layers. Claude added two areas of grounded copper to the power layer (green), directly behind most of the tracks on the back of the board that carry high-speed signals. This gives the signals a nearby return path, which helps reduce interference.*

**第 3 层：内层 2**

![The voice-assistant hub’s four copper layers. Claude added two areas of grounded copper to the power layer (green), directly behind most of the tracks on the back of the board that carry high-speed signals. This gives the signals a nearby return path, which helps reduce interference.](../../media/b7aa70010c77.webp)

*The voice-assistant hub’s four copper layers. Claude added two areas of grounded copper to the power layer (green), directly behind most of the tracks on the back of the board that carry high-speed signals. This gives the signals a nearby return path, which helps reduce interference.*

**第 4 层：背面**

![The voice-assistant hub’s four copper layers. Claude added two areas of grounded copper to the power layer (green), directly behind most of the tracks on the back of the board that carry high-speed signals. This gives the signals a nearby return path, which helps reduce interference.](../../media/37fbb7966894.webp)

*The voice-assistant hub’s four copper layers. Claude added two areas of grounded copper to the power layer (green), directly behind most of the tracks on the back of the board that carry high-speed signals. This gives the signals a nearby return path, which helps reduce interference.*

![音箱的电路板无法直接垂直放入外壳，因为静音开关的旋钮会撞到后壁（红色）。Claude 算出了安装办法：先倾斜约 25 度，再摆平，并把这一步加进装配说明。](../../media/8415b08dd9d2.webp)

*Figure 7：音箱的电路板无法直接垂直放入外壳，因为静音开关的旋钮会撞到后壁（红色）。Claude 算出了安装办法：先倾斜约 25 度，再摆平，并把这一步加进装配说明。*

## 局限与下一步

这三款设备都还只是原型：尚未经过电气验证、天线调谐、热测试或认证，也不是为量产而设计。由于 Claude 没有连接测试设备、也没有连接制造和组装电路板的机器，Diode 的工程师必须亲手搭建并测试原型。即便如此，过去一年里，Claude 在有关元件摆放与布线的决策推理上已大幅进步，如今能在极少人类指导下设计电子产品，并帮助人们做出原型。其他模型在这一方向也有进展：OpenAI 近期[撰文介绍用其模型](https://openai.com/index/accelerating-engineering-for-the-physical-world/)设计一款手持设备。这类工作可帮助工程师更快地构建和测试新的硬件设计。

接下来，我们计划研究 Claude 能否设计更密集、更快、更复杂的板子，在仿真中检验它们，并从成品设备上采集的测量数据中学习。
---

## 注释

<sup>1</sup> Anthropic 与 Diode 存在商业合作关系。

<sup>2</sup> 这是 Diode 团队少数几次向 Claude 给出提示的情形之一（「没有电池的话还能工作吗？」）。总体而言，他们的提示极少，且只限于简短指令（例如「整理一下原理图」和「继续」）。
---

## 致谢

本文由 Anthropic 的研究者与工程师（包括 Mike Cretella、Connor Jennings 和 Brent Yi）与 Diode Computers 的 Craig Chen 及其团队合作完成。Anthropic 自 2025 年起与 Diode 的电气工程师在 PCB 设计上合作。编辑支持来自 Xander Balwit、Tom Chivers、Rebecca Hiscott 和 Caitlin Love。
