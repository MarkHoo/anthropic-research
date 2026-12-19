---
title: "Early progress on accelerating drug development with Claude"
lang: en
source: "https://www.anthropic.com/research/early-progress-drug-development"
published: 2026-10-27
updated: 2026-11-13T22:37:05.582Z
categories: ["science"]
tags: ["Life sciences", "Partnerships", "Healthcare", "Discovery", "Beneficial Deployments"]
---

# Early progress on accelerating drug development with Claude

> Published: 2026-10-27 | Categories: Science

**Summary:** We're at the start of a major effort to speed up drug development with Claude. Over the past several months, our scientists have engaged in deep research partnerships with six organizations developing new medicines.

> Source: [https://www.anthropic.com/research/early-progress-drug-development](https://www.anthropic.com/research/early-progress-drug-development)

<i>Anthropic’s </i><i>[life sciences team](https://www.anthropic.com/science)</i><i> is working to accelerate curing disease. Over the past several months, our scientists have engaged in deep research partnerships with six organizations developing new medicines: </i><i>[BigHat Biosciences](https://www.bighatbio.com/)</i><i>, </i><i>[Bristol Myers Squibb](https://www.bms.com/)</i><i>, </i><i>[Divergence Labs](https://divergencelabs.com/)</i><i>, </i><i>[Enveda](https://enveda.com/)</i><i>, </i><i>[Generate Biomedicines](https://generatebiomedicines.com/)</i><i>, and </i><i>[The Column Group](https://www.thecolumngroup.com/)</i><i>. We've also begun drug discovery efforts of our own. In doing so, we've learned a lot about how Claude can support drug development, and how we’ll need to improve Claude further to realize AI's potential in medicine. We plan to scale this work up substantially from here</i>.

There are many opportunities to speed up drug development, even beyond the most commonly discussed applications of AI, like [proposing initial designs](https://www.anthropic.com/research/Claude-accelerates-protein-design) for new molecules. Developing a drug involves many varied tasks: doing early research to identify a target for a drug and the right type of drug to engage it, designing a molecule with the right properties, optimizing it to be manufactured reliably at scale, drafting the regulatory filings needed to run clinical trials, designing and administering those trials, and much more.

Our strategy to realize AI’s medical benefits is based on having AI increasingly involved in all of these tasks. There is no single problem to solve; the bottlenecks are distributed all throughout the drug development process. The best way to identify and work through these bottlenecks is to get deeply involved in real drug programs, across many different disease areas and stages of development.

So, over the past several months, we’ve partnered with six organizations to do so. We’ve also started drug discovery efforts of our own, including programs for rare childhood forms of muscular dystrophy, where Claude handles much of the scientific and operational work.

This work serves our goals in three ways. First, it lets us better understand the strengths and limitations of our models in relation to a much wider range of drug development tasks (we’ve already prioritized specific improvements to our models based on what we’ve learned so far). Second, these programs can serve as case studies for the wider life sciences community. If Claude is to significantly increase the rate of new cures, we need to work with many more biotechnology firms and integrate Claude more deeply into their development processes. Third, these projects should, if their positive trajectories continue, have direct impact themselves. We’re optimistic that some may result in effective new medicines for the diseases they target, including food allergies, rare childhood diseases, and several forms of cancer.

In this post, we provide an update on our progress with our partners, along with technical reports that describe our thought process, methods, and early results in more detail. We then briefly outline where our work is headed next.

## Case studies

<b>Generate Biomedicines: modality engineering.</b> Generate Biomedicines has been working on increasing the usefulness of a cancer treatment known as CAR T-cell therapy. This therapy has historically helped treat blood cell cancers; Generate aims to reengineer it so that it can treat solid tumor cancers too. To do this, they’re aiming to shorten one part of the therapy’s genetic instructions, which would create room for additional instructions suited to other kinds of cancer. Six Generate scientists used Claude Code to propose new designs for this part. One design was about 70% shorter than the standard version, and in lab tests it was more effective: it allowed immune cells to make roughly 10 times as many receptors (the proteins they use to spot cancer cells), it killed tumor cells more efficiently, and the immune cells remained active for longer. Read more, and see [Generate’s technical report](https://generatebiomedicines.com/publications/refactored-intracellular-domains-enhance-car-expression-and-function/).

<b>Divergence Labs: hit generation.</b>$69Read more, and see [Divergence’s technical report](https://divergencelabs.com/publications/ige-preprint.pdf).

<b>BigHat Biosciences: lead optimization.</b>$6aRead more, and see [BigHat’s technical report](https://www.bighatbio.com/bighat-anthropic-collaboration-report-10-27-2026).

<b>Enveda: manufacturing and filings.</b> To conduct clinical trials, companies need records showing that each batch of a new drug has been made to strict quality standards, and to submit an application to regulators, among other requirements. At Enveda, manufacturing chemists spent up to 75% of their time on paperwork. To ease the load, Enveda built a system that connects all of its manufacturing documents to Claude, then lets Claude flag any possible issues. Over tests on 1,061 pages of documentation, Claude caught all 11 issues that human reviewers had spotted—and flagged seven they’d missed. In the process, this method reduced human review time by 89%, from over 25 hours to less than three. Separately, Claude wrote the first drafts of two important regulatory documents. One took four hours, compared to about three months by hand. For the other, Enveda’s standard human review process found one minor error. Read more, and see [Enveda’s technical report](https://enveda.com/CMC-Document-Processor/).

<b>The Column Group (TCG): company creation.</b>$6bRead more.

More recently, we’ve also begun working with [Bristol Myers Squibb](https://www.bms.com/) (BMS) to find and address bottlenecks in clinical trial planning. BMS is using Claude to assess plans of an early-stage drug in clinical trials, and to estimate the likelihood of those trials succeeding. Together, we plan to expand this work in 2027 to understand its potential for increasing the probability of success in early development.

> <i>“We use Claude at the clinical trial stage to analyze proprietary data, create a clinical study plan, and weigh the study’s chance of success. From a single prompt, Claude generated a robust initial analysis that helped inform our assessment of different development options, which would otherwise take days to complete. We did all of this while ensuring the security of our highly sensitive data. We look forward to expanding this work across our pipeline to support portfolio-level decisions.”</i>

<i><b>Michael Pourdehnad, MD</b></i><i>, Senior Vice President, Head of Early Clinical Development, Hematology, Oncology and Cell Therapy.</i>

In addition to our work with these partners, we’ve begun to run some research programs ourselves. We’ve acquired Mithril Medicine, a one-person company that has been developing treatments for two rare forms of muscular dystrophy. Its founder, Cody Tranbarger, used Claude to organize contracts, logistics, and experiments with 11 external labs, and delegated many other aspects of Mithril’s operations to Claude. As a result, Mithril took a possible treatment for one form of muscular dystrophy from an idea to promising results in mice in less than 18 months. Now at Anthropic, Cody is continuing this research, and plans to start several new programs. If his drug candidates continue to hold up, we expect a drug to be ready to start clinical trials in humans as soon as late 2028. Read more and see [our technical report](https://assets.claude.com/52e1f5d50c47ca3818f56704c27cf19e59b62e77.pdf).

## Extending our work in the life sciences

All of this research is still at an early stage. In particular, so far it is mostly <i>preclinical—</i>that is, for the most part, it isn’t yet at the stage where the drugs are being tested in humans. We plan to continue extending Claude’s role into clinical trials as these drug programs advance, and as we partner with more organizations whose drug development programs are already at the clinical stage.

This research is only one part of our efforts to accelerate drug discovery. Ultimately, we want to share our models with as many drug development researchers as possible. To that end, we’ve rolled out [Claude Science](https://www.anthropic.com/news/claude-science-ai-workbench), our AI workbench for researchers, and we’re providing [Claude credits for life scientists](https://www.anthropic.com/news/ai-for-science-program). We’ve also created the [Life Sciences Verification Program](https://www.anthropic.com/news/life-sciences-verification-program) to allow trusted organizations to use our most powerful models with more permissive versions of our safeguards, which are necessary to prevent misuse but which can impede legitimate biological research. We’ve also recently launched an [open call for guest investigators](https://www.anthropic.com/news/open-call-guest-investigators-life-sciences) in the life sciences; we’re seeking proposals from research groups who want to use Claude to investigate key questions in drug discovery and other areas.

We’re looking forward to working with many more organizations as we expand our life sciences research. If you work at an organization focused on drug discovery and are interested in collaborating with us, you can get in touch below.

<b>Get in touch with us</b>

If you work at an organization focused on drug development and would like to get in touch, complete the following form.
