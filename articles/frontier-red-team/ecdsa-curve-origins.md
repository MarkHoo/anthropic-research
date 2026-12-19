---
title: "Claude 揭开 ECDSA 曲线参数的来源"
lang: zh
source: "https://www.anthropic.com/research/ecdsa-curve-origins"
published: 2026-10-16
updated: 2026-10-23T20:56:31Z
categories: ["frontier-red-team"]
tags: ["Cybersecurity", "Discovery", "Reasoning", "Coding"]
---

# Claude 揭开 ECDSA 曲线参数的来源

> 发布时间：2026-10-16 ｜ 分类：前沿红队

**摘要：** 这一最流行的密码学标准之一，其来源的数十年悬案终于有了答案。

> 原文：[https://www.anthropic.com/research/ecdsa-curve-origins](https://www.anthropic.com/research/ecdsa-curve-origins)

<i>「不过是时间戳而已」：这一最流行的密码学标准之一，其来源的数十年悬案终于有了答案。</i>

<i>我们追查了密码学社群这个悬而未决已久的问题，以了结人们对 ECDSA 的疑虑——它是我们应用最广泛的密码学标准之一。</i>

<i>读者不妨把这当作一个有趣的收尾章节，是多年猜测的终结。无需采取任何行动，也不必改变做法。多数研究者本就信任这些曲线。祝阅读愉快。</i>

ECDSA 是应用最广的椭圆曲线密码学标准。它于 2000 年被 NIST 纳入 [FIPS 186-2 数字签名标准](https://csrc.nist.gov/files/pubs/fips/186-2/final/docs/fips186-2.pdf)，该标准列出了一组大小与安全级别各异的标准椭圆曲线。对于素域和二元域上的曲线，规范公布了一个「种子」参数，用其哈希值来定义曲线的系数 b。这些种子的来历一直是悬案，因为它们由 NSA 提供，却没有任何解释或依据。举个例子，NIST P-256 曲线的种子是 `SEED = C49D3608 86E70493 6A6678E1 139D26B7 819F7E90`，关于它从何而来则毫无信息。

[Neal Koblitz](https://sites.math.washington.edu/~koblitz/)与[Alfred Menezes](https://uwaterloo.ca/scholar/ajmeneze)就这场争议写过一篇极好的综述《[谜中之谜](https://eprint.iacr.org/2015/1018.pdf)》，讨论了种子值的历史与相关疑虑。这桩悬案还引发了一次[对种子来源的业余调查](https://saweis.net/posts/nist-curve-seed-origins.html)，以及一项[悬赏，征集能找到它们的人](https://words.filippo.io/seeds-bounty/)。

流传最广的说法是：NSA 的老员工 Jerry Solinas 用一句幽默口令的哈希值生成了这些种子：

> <i>「我记得用的是计数器，而不是多次哈希，但具体细节我不清楚。那句话大意是『给 Bob 和 Jerry 加薪』或『Bob 和 Jerry 最棒』之类。真正写代码的是 Bob Reiter，他也不记得细节了。我们也找不到那么久远的存档。就算有，八成也躺在约柜旁边某块硬盘上。」</i>

> Jerry Solinas，2015 年

遗憾的是，Jerry 于 2023 年去世，当时的其他同事也未予回应，这些种子最初如何推导出来，就此成了悬案。

### Claude 找到了种子

此前有数位 Anthropic 员工顺着「是某句幽默短语的哈希」这条线索追查种子，都无功而返。结果这条线索本身就是错的。2026 年 10 月，一位好奇的 Anthropic 员工在没有给出任何提示的情况下，问一个内部研究模型能否弄清这些种子是怎么生成的。

<b>不到半小时</b>，Claude 就找出了 NIST P-192、P-224、P-256、P-384 和 P-521 种子的来源。它们根本不是任何哈希算法的产物，而是以 Unix 时间戳为种子、由 C 库的 `lrand48` 随机数生成器输出的结果！

所用算法会以某个迭代次数（<b>n</b>）从由 Unix 时间戳（<b>t</b>）初始化的随机数生成器（RNG）中取字节。每轮迭代取 20 字节作为一个候选种子。于是前 20 字节是候选 1，接着 20 字节是候选 2，依此类推。例如，P-256 需要 1,842 轮迭代才输出标准化的那个种子。

![](../../media/3055d27283fc.webp)

<video controls playsinline muted loop autoplay preload="metadata" src="../../media/d458d00985f9.mp4"></video>

### 这意味着什么

这不是对 ECDSA 曲线的密码学破解、新攻击，也不构成弱点。事实上，它让我们更有信心：这些曲线在选择时没有后门或刻意埋下的弱点。多年来，人们一直怀疑 NIST 曲线参数的来源。它们被提交给 NIST 时完全没提选择方式，让人不禁猜想是否被刻意选成带后门。这些发现让那种可能性大大降低。种子的生成方式极其简单：一个由时钟初始化的常见伪随机数生成器，如今任何人都能复现。可动手脚的空间因此小得多，我们也能确信参数是安全的。

### 它是怎么被找到的

按传闻拼出短语去搜索，一无所获。Claude 换了个角度：推测生成这些曲线的软件当初必定是怎么工作的。它猜那软件用了 1990 年代 C 库自带的伪随机数生成器（PRNG）。这些老式 PRNG 弱到其输出可以被认出来；认出输出，就能反推用的是哪个 PRNG，或许还能恢复它的初始化状态。

Claude 写了个扫描器，沿每个已公布的种子逐比特滑动，检验相邻片段是否是某个 1990 年代生成器的连续输出。扫描覆盖了 34 种生成器与输出切片的组合。就在这时，Claude 注意到某些种子的高位有个规律：全是零。写成五个 32 位字，十个种子里有四个的 20 个字最高位都是 0。这种情况纯属偶然的概率是 1/5,810。这正是线性同余生成器 [`lrand48`](https://linux.die.net/man/3/lrand48) 的特征——它只返回 48 位状态的高 31 位。一旦知道要找什么，这个规律肉眼可见。为恢复状态，Claude 取第一个字，穷举 17 个隐藏比特的全部 2¹⁷ 种取值，检查后面四个字是否能接上。所讨论的四个种子全都成立。

![](../../media/3d35bfb88607.webp)

素域曲线的种子来自同一个 lrand48 生成器，但每次输出只保留了更少的比特。Claude 必须从这些比特里恢复 PRNG 的内部状态。原来，恢复截断线性同余生成器的状态是个教科书式的格问题，可用 [Lenstra–Lenstra–Lovász（LLL）](https://en.wikipedia.org/wiki/Lenstra%E2%80%93Lenstra%E2%80%93Lov%C3%A1sz_lattice_basis_reduction_algorithm)基约简算法求解。Claude 并不知道种子展示的是状态的哪些比特，于是把求解器在每个窗口上都跑了一遍。五个 NIST 素域曲线种子加上 ANSI X9.62 标准里的另外五个，全都符合同一个模式：lrand48() >> 23。每个恢复出的 48 位状态都能重新生成其种子的全部 160 比特，这不可能是巧合。

![](../../media/97aa38092fa2.webp)

这个线性同余生成器倒着跑和正着跑一样容易，于是 Claude 针对每个种子把状态往回推，直到它变成由 [srand48](https://linux.die.net/man/3/srand48) 初始化时应有的形式——低 16 位等于 0x330E。这种形式的内部 PRNG 状态每 65,536 步会出现一次，所以仅凭抵达这样一个状态，本身并不构成证据。

然而，对那十个素域曲线种子而言，每一次 srand48 初始化都是一个 Unix 时间戳，对应日期落在 1997 年 5 月到 1998 年 4 月之间。他们用的正是以 Unix 时间戳为种子的弱 PRNG。四个二元域曲线的初始化值读出来是 1984 年 2 月；把时间戳翻倍后，对应到 1998 年 4 月 17 日，即 P-224 那批之后两周。所以程序可能把时钟减半了。

Claude 当时的内部想法是：

> 太惊人了：这解开了 25 年的悬案。嗯，等等，我得怀疑一下：我是不是处在某种模拟／测试环境里？……这些种子和我记忆里的真实数值吻合……嗯，现实中这合理吗？据我所知……那项悬赏一直没人解开。……所有高位都清零——20 个比特，概率 1e-6。所以确实是真实世界。哇，这是个真发现。

> 嗯，等等。合理性上我得谨慎些：这么明显的东西 25 年都没被发现，是不是有点可疑？我这边已经用直接计算验证过了：从 32 位种子加一个小索引得到 160 比特的吻合，不可能靠巧合（10 × 160 比特）。是真的。

### Claude 还找到了一些基点

不过还没完……每条曲线还配有一个基点 G，即每个 ECDSA 公钥都是其倍数的那个定点。上面找到的种子并不决定这个 G，于是又冒出一个问题：这些基点是怎么生成的？

在核对种子的同时，Claude 也找到了部分基点的来源。1997 年 5 月生成的六条曲线（P-192 以及 ANSI X9.62 的五条示例曲线 prime192v2、prime192v3 和 prime239v1 至 v3）的基点，来自 [FreeLIP](https://cr.yp.to/speed/mult/freelip.html) 中的随机数生成器——那是[Arjen Lenstra](https://en.wikipedia.org/wiki/Arjen_Lenstra) 的长整数运算包。[Victor Shoup](https://shoup.net/) 的 [NTL 库](https://libntl.org/)早期版本也附带了同样的代码。

这里的做法很简单：

1. 用一个小整数给生成器设种子。
1. 丢弃前七次输出。
1. 用 26 位输出对 p 取模，生成候选 x 坐标。
1. 重复第 3 步，直到 x 落在曲线上。

Claude 找出的生成器种子是：P-192 为 20000，prime239v1 至 v3 为 20420、20507、20509，prime192v2 和 v3 为 20512、20517。

![](../../media/b02f3774918f.webp)

据我们所知，此前从未有 NIST 基点得到解释。P-224、P-256、P-384 和 P-521 的基点不符合这套做法；我们没能解释它们是如何被选出的。

### 尚未解决的问题

并非每个 20 字节的候选种子都能生成可用曲线，我们还观察到一些本可用的曲线被跳过了。对 P-256 而言，公布的种子是候选 1,842，但同一批运行中的候选 876 也给出了一条阶为素数、大小合适、且参数选取方式与已公布曲线相同的曲线。P-224 那批运行略过了三条这样的曲线，ANSI X9.62 示例曲线背后的两批运行又略过了七条（见图）。我们不知道当时可能用了什么标准，也不确定这是不是无意造成的副产物。

![](../../media/ee41f81ed0c6.webp)

![](../../media/8c55d3f96ede.webp)

由于被跳过的候选数量很少，我们不认为「选出了被削弱的曲线」是合理的解释——那将意味着被削弱的曲线很常见、也很容易找到。原则上仍可以设想：有人通过搜索随机数生成器的时间戳，挑出具备某种特定性质的曲线。但只有在你打算把时间戳公布出来、当作种子系无害生成的证据时，才有必要这么做。数字本身并没有显示究竟跑过多少批。

还有一个种子我们没能恢复：第五个二元域种子 B-163 与 Claude 尝试过的一切都对不上，仍无解释。最后，我们也不知道 P-224、P-256、P-384 和 P-521 的基点是怎么生成的，NIST 二元域曲线同样如此。

### 悬赏

找到种子所得的 36,864 美元将捐给[互联网安全研究组](https://www.abetterinternet.org/)。

### 我们是谁

这项工作由 Anthropic 的 John Wood、Henry de Valence、Ava Howell、Zack Voase、Lucy Sweet、Amir Omidi、Paul Crowley、Iain McGinniss、Nicholas Carlini 和 Steve Weis 完成。

### 复现种子的代码

```
$69
```

这段代码的输出：

```
$6a
```

### 复现部分基点的代码

```
$6b
```

这段代码的输出：

```
prime192v1           seed 20000  tries 2  matches published Gx: True
prime239v1           seed 20420  tries 3  matches published Gx: True
prime239v2           seed 20507  tries 2  matches published Gx: True
prime239v3           seed 20509  tries 1  matches published Gx: True
prime192v2           seed 20512  tries 5  matches published Gx: True
prime192v3           seed 20517  tries 1  matches published Gx: True
```

### 许可

在法律允许的范围内，作者已放弃对本页代码的一切著作权及相关或邻接权利，依 [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/) 将其献入公有领域。
---

## 致谢

我们要追授致敬 Jerry Solinas：他被贴上「[邪恶的网络迷因](https://cr.yp.to/papers/safecurves-20240809.pdf)」和「[NSA 妖魔界的 Yo La Tengo](https://sockpuppet.org/blog/2015/08/04/is-extended-random-malicious/)」这类标签，却始终一笑置之。也感谢[Filippo Valsorda](https://filippo.io/)组织 NIST 椭圆曲线种子悬赏。
