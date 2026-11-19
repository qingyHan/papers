# MemGPT 深度解读证据核验报告

- 论文：MemGPT: Towards LLMs as Operating Systems
- 版本：arXiv:2310.08560v2（2024-02-12），13 页
- 锁定文件：`source/original.pdf`
- SHA-256：`9f674bcff69c86f11c813dcfad613d8841f5f8ed17979e3c4df06a91df7762e0`
- 文件大小：663,708 字节
- 核验日期：2026-11-19
- 核验对象：`analysis/index.html`（深度解读报告）
- 核验性质：AI 辅助的逐项原文对照（desk check），不是独立人工学术审校，也不是实验复现

## 1. 范围与方法

以锁定 PDF 为唯一证据，按以下方式核对报告中的高风险事实：

1. 从 PDF 提取带页码的正文，定位 Abstract、第 1–5 节、参考文献与 Appendix。
2. 逐项比对报告中的模型端点、上下文窗口、数据规模、阈值示例与三张表格数值。
3. 对照 Figure 1–8 的原页裁切图，核对图号、页码、坐标轴与图注结论。
4. 核对报告自述的“Not Reported”与“图文口径差异”是否与原文一致。
5. 检查报告是否把独立推导冒充作者原公式，是否把图示读数冒充精确表格数据。

未覆盖：外部代码仓库、数据集下载与运行、API 行为、图表像素级取数、独立人工签字。

## 2. 核验结果

| 检查项 | 报告表述 | 原文位置 | 结果 |
|---|---|---|---|
| 身份与版本 | arXiv 2310.08560v2，2024-02-12，13 页 | PDF 首页与文件元数据 | 一致 |
| 作者与机构 | Packer、Wooders、Lin、Fang、Patil、Stoica、Gonzalez；UC Berkeley | PDF 首页 | 一致 |
| 章节覆盖 | 摘要、1–5 节、参考文献、Appendix 6.1.1–6.1.6 | 全文 | 一致 |
| 模型端点 | GPT-4 `gpt-4-0613` / 8,192；GPT-4 Turbo `gpt-4-1106-preview` / 128,000；GPT-3.5 Turbo `gpt-3.5-turbo-1106` / 16,385 | §3 Implementation details，p.5 | 一致 |
| Embedding 与存储 | `text-embedding-ada-002`；PostgreSQL + pgvector + HNSW；cosine | §3.2，p.6 | 一致 |
| 队列阈值 | warning ≈ 70%、flush ≈ 100%、evict ≈ 50%，均为原文示例值 | §2.3，p.3 | 一致 |
| MSC 设置 | 5 个原始 session，每个约十余条消息；新增第 6 个 session | §3.1 Dataset，p.4–5 | 一致 |
| 文档 QA 规模 | NaturalQuestions-Open 抽样 50 题；late-2018 Wikipedia dump；20M 文章 embedding | §3.2，p.6；§5，p.8 | 一致 |
| Nested KV 设置 | 140 对 128-bit UUID，约 8k tokens；0–4 层；30 种排序配置 | §3.3，p.7 | 一致 |
| Table 1 | 10 个模型/API 的窗口与消息数 | p.4 | 逐项一致 |
| Table 2 | GPT-3.5 38.7/0.394→66.9/0.629；GPT-4 32.1/0.296→92.5/0.814；GPT-4 Turbo 35.3/0.359→93.4/0.827 | p.5 | 逐项一致 |
| Table 2 派生值 | +28.2/+60.4/+58.1 pp；ROUGE +0.235/+0.518/+0.468；相对提升 +72.9%/+188.2%/+164.6% | 由原表计算 | 计算复核一致 |
| Table 3 | Human 0.800/0.800/1.000；GPT-3.5 0.830/0.812/0.817；GPT-4 0.868/0.843/0.773；GPT-4 Turbo 0.857/0.828/0.767 | p.5 | 逐项一致 |
| Figure 1–8 页码 | 1–2 p.2、3 p.3、4 p.4、5–6 p.6、7–8 p.7 | 原页裁切图 | 一致 |
| Figure 5 横轴 | Documents Retrieved 0–200；MemGPT GPT-4/4T 约 0.7，GPT-3.5 约 0.4 | p.6 图 | 一致 |
| Figure 7 横轴 | Nesting Level 仅 0–3；GPT-4 + MemGPT 保持 1.0 | p.7 图 | 一致 |
| Figure 7 图文差异 | 正文称 0–4 层（最多 4 次 lookup），图只画 0–3 | 正文 p.8；图 p.7 | 报告已如实并列，未擅自补点 |
| 参考文献 | 35 条，覆盖 PDF 第 9–10 页 | References | 数量与条目一致 |
| 公式标注 | 容量公式标明“独立形式化”，Accuracy/ROUGE-L 标明“标准表达，非论文原式” | §2.2、§5.7 | 标注正确 |
| 未报告项 | 温度、top-p、最大调用次数、随机种子、硬件与成本等标为 Not Reported | 全文 | 未发现把缺失信息补造成事实 |
| 图表取数 | 明确不从折线图像素估算精确数值 | §5.8 | 一致 |

## 3. 发现与处理

本轮未发现需要修改正文的事实性错误。以下两处是原文自身的不一致或边界，报告已按原样保留并说明，不构成报告错误：

1. **Nested KV 层级范围**：正文写 0–4，Figure 7 横轴只到 3。报告同时标注两者，未推断缺失数据点。
2. **GPT-4 Turbo + MemGPT 的表现**：图注明确其弱于 GPT-4 + MemGPT；报告按此表述，没有把 GPT-4 Turbo 的基线优势误写成 MemGPT 版本优势。

报告中的 `C_s + C_w + C_q ≤ C_max`、Accuracy、ROUGE-L 均标明为独立形式化或标准定义，不是论文编号公式，符合事实分层要求。

## 4. 结论与边界

在本次核验范围内，报告的身份信息、结构覆盖、三张表格、模型端点、数据配置、阈值示例、图表页码与坐标轴、参考文献数量均与锁定 PDF 一致；未发现需要更正的数值或结论性事实错误。

据此把 `workflow_status.analysis.evidence_review` 记为 `cross_checked`，范围限于本报告第 1 节所列检查项。该状态**不代表**：

- 独立人工学术审校已完成；
- 论文实验已被复现；
- 外部代码仓库、数据集或 API 当前可用；
- 图中曲线已被逐点数字化核对。

独立人工签字与实验复现仍分别记录为 `pending_independent_signoff` / `partial` 与 `not_run`。
