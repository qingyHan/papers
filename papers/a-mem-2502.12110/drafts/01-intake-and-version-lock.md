# A-Mem 阶段一：论文接收与版本锁定

> 状态：`verified`  
> 研究对象：`A-Mem: Agentic Memory for LLM Agents`  
> 锁定版本：`arXiv:2502.12110v11`  
> 本记录只处理论文身份、版本、文件一致性和原文结构建档；不替代后续深度解读或完整翻译。

## 1. 论文身份

| 字段 | 已核验信息 |
|---|---|
| 原始标题 | A-Mem: Agentic Memory for LLM Agents |
| Paper ID | `a-mem-2502.12110` |
| 作者 | Wujiang Xu; Zujie Liang; Kai Mei; Hang Gao; Juntao Tan; Yongfeng Zhang |
| 作者单位 | Rutgers University; Independent Researcher; AIOS Foundation |
| arXiv | 2502.12110 |
| 本次锁定版本 | v11 |
| v11 修订日期 | 2025-10-08 |
| 会议 | Advances in Neural Information Processing Systems 38 (NeurIPS 2025) |
| 会议轨道 | Main Conference Track |
| DOI | 10.52202/085713-0593 |
| PDF 页数 | 28 |
| 原始 PDF 大小 | 1,015,164 bytes |

作者及单位按锁定 PDF 首页核对；会议、轨道和 DOI 按 NeurIPS 官方论文记录核对。

## 2. 原始 PDF 与版本锁定

### 2.1 证据源优先级

1. 首要证据：`papers_html/papers/a-mem-2502.12110/source/original.pdf`。
2. 只读原始下载文件：`papers_pdf/A-Mem.pdf`。
3. 元数据和发表信息交叉核对：arXiv v11 页面、NeurIPS 2025 官方 proceedings 页面。
4. 解析文本、页面渲染和 OCR 仅用于定位与结构提取；有疑问时回到 PDF 页面图像。

### 2.2 文件一致性

| 检查项 | 结果 |
|---|---|
| `source/original.pdf` Git Blob SHA | `7293f7fe13cf85ccf4f07f5f3306d48d9b756212` |
| `papers_pdf/A-Mem.pdf` Git Blob SHA | `7293f7fe13cf85ccf4f07f5f3306d48d9b756212` |
| Blob 是否一致 | 是 |
| 文件大小 | 1,015,164 bytes |
| PDF 页数 | 28 |
| PDF 内部 arXiv 标识 | `2502.12110v11` |

两个仓库路径指向相同 Git Blob，因此网页档案中的原文与用户的原始下载文件是同一份内容。后续只读取原始文件，不在 `papers_pdf/` 中执行任何写操作。

### 2.3 版本边界

arXiv v1 于 2025-02-17 首次提交，v11 于 2025-10-08 修订。v1 为 20 页，v11 为 28 页。本项目仓库锁定文件的 PDF 内部标识明确为 v11，故：

- 正文、公式、表格、图注、附录和 NeurIPS checklist 均以 v11 为准。
- 不得把 v1 的章节内容、旧实验数值、旧图表或旧 Prompt 与 v11 拼接。
- 如未来需要讨论版本演化，应另设版本比较记录，不覆盖本次主档案。

## 3. 原文结构与覆盖清单

以下页码采用论文页面上印刷的页码；PDF 文件本身共 28 页，封面页与印刷页码存在偏移。

### 3.1 正文

1. **Introduction**：印刷页 1–2。
2. **Related Work**：印刷页 2–3。
   - 2.1 Memory for LLM Agents
   - 2.2 Retrieval-Augmented Generation
3. **Methodolodgy**（原文标题拼写如此）：印刷页 3–5。
   - 3.1 Note Construction
   - 3.2 Link Generation
   - 3.3 Memory Evolution
   - 3.4 Retrieve Relative Memory
4. **Experiment**：印刷页 5–9。
   - 4.1 Dataset and Evaluation
   - 4.2 Implementation Details
   - 4.3 Empricial Results（原文标题拼写如此）
   - 4.4 Ablation Study
   - 4.5 Hyperparameter Analysis
   - 4.6 Scaling Analysis
   - 4.7 Memory Analysis
5. **Conclusions**：印刷页 9。
6. **Limitations**：印刷页 9。

### 3.2 参考文献与附录

- References：39 条参考文献，印刷页 9–12。
- Appendix A — Experiment：
  - A.1 Detailed Baselines Introduction
  - A.2 Evaluation Metric
  - A.3 Comparison Results
  - A.4 Memory Analysis
  - A.5 Hyperparameters setting
- Appendix B — Prompt Templates and Examples：
  - B.1 Prompt Template of Note Construction
  - B.2 Prompt Template of Link Generation
  - B.3 Prompt Template of Memory Evolution
  - B.4 Examples of Q/A with A-MEM
- NeurIPS Paper Checklist：PDF 后段，必须保留并纳入翻译覆盖检查。

### 3.3 图表与公式盘点

| 类型 | 数量 | 内容定位 |
|---|---:|---|
| Figures | 5 | Figure 1–5 |
| Tables | 8 | Table 1–8 |
| 编号公式 | 25 | Equation (1)–(25) |
| References | 39 | [1]–[39] |

图表定位：

- Figure 1：传统记忆系统与 agentic memory 的对比，印刷页 2。
- Figure 2：A-MEM 总体架构，印刷页 3。
- Figure 3：检索参数 k 对不同任务类别的影响，印刷页 8。
- Figure 4：Dialogue 1、2 的 t-SNE 记忆嵌入可视化，印刷页 9。
- Figure 5：Dialogue 3–10 的 t-SNE 可视化，印刷页 18。
- Table 1–4：正文实验结果、消融和规模/检索时间分析。
- Table 5–8：附录中的 ROUGE、METEOR、SBERT、额外模型结果及 k 参数设置。

公式分布：

- (1)–(10)：记忆笔记表示、LLM 属性生成、向量编码、相似度、Top-k、链接生成、记忆演化和检索。
- (11)–(25)：F1、Precision、Recall、BLEU-1、ROUGE-L、ROUGE-2、METEOR、SBERT Similarity。

图表数量、编号与公式编号在后续阶段还要逐项对照 PDF 页面图像复核；本节是接收阶段的结构清点，不代表翻译或数据审校已完成。

## 4. 实验信息预登记

以下只登记原文明确出现的信息，不在本阶段评价结果是否充分。

- 数据集：LoCoMo、DialSim。
- 主要比较基线：LoCoMo、ReadAgent、MemoryBank、MemGPT。
- 正文使用的基础模型包括 GPT-4o-mini、GPT-4o、Qwen2.5-1.5B、Qwen2.5-3B、Llama 3.2-1B、Llama 3.2-3B。
- 附录还报告 DeepSeek-R1-32B、Claude 3.0 Haiku、Claude 3.5 Haiku 的结果。
- 文本嵌入模型：all-MiniLM-L6-v2。
- 本地模型部署：Ollama；结构化输出管理：LiteLLM；GPT 模型使用官方 structured output API。
- 正文描述的主要检索参数为 top-k，默认说明为 k=10；不同模型和任务类别的具体配置见 Table 8。

实验结果解释、数值录入和公平性评价留到深度解读阶段，不能把作者陈述直接当作独立验证结论。

## 5. 原文异常与翻译风险

1. PDF 中出现标题拼写 `Methodolodgy`、`Empricial Results`，以及表头/类别拼写 `Adversial`。翻译时按语义译为“方法”“实验结果”“对抗性问题”，同时在 QA 记录中保留原文拼写异常，不静默修改英文原文。
2. 图表和正文中存在缩写、模型名大小写、指标名和数值精度，需建立统一术语表并逐项核验。
3. Appendix B 含完整 Prompt、JSON 结构、占位符和操作约束；翻译时不得只概述 Prompt。
4. 公式 (1)–(25) 需要保留原始数学表达、变量、上下标和编号。
5. 正文的 t-SNE 图和附录的扩展 t-SNE 图属于原始实验可视化；后续应从锁定 PDF 提取原图，不使用 AI 重绘替代。
6. 参考文献、NeurIPS checklist 和附录示例都属于完整翻译范围，不得因其位于正文之后而遗漏。

## 6. 公开来源

- [arXiv v11 abstract](https://arxiv.org/abs/2502.12110v11)
- [arXiv v11 PDF](https://arxiv.org/pdf/2502.12110v11)
- [NeurIPS 2025 official proceedings record](https://proceedings.neurips.cc/paper_files/paper/2025/hash/19909c36f51abc4856b4560aff3d36d6-Abstract-Conference.html)
- [NeurIPS official conference PDF](https://papers.neurips.cc/paper_files/paper/2025/file/19909c36f51abc4856b4560aff3d36d6-Paper-Conference.pdf)
- [Benchmark evaluation code](https://github.com/WujiangXu/AgenticMemory)
- [Production-ready A-Mem implementation](https://github.com/WujiangXu/A-mem-sys)

外部页面仅用于核验元数据和代码入口；论文内容、公式、图表、实验数值与翻译仍以锁定的 `source/original.pdf` 为准。

## 7. 阶段状态与下一步

| 阶段 | 状态 | 说明 |
|---|---|---|
| 1. 论文接收与版本锁定 | `verified` | 身份、版本、页数、Blob 一致性和会议记录已核验 |
| 2. 原文结构提取 | `not_started` | 建立逐页、逐段、图表、公式和附录覆盖清单 |
| 3. 术语与 block 设计 | `not_started` | 建立统一术语表和稳定 block ID |
| 4. 完整双语翻译 | `not_started` | 英文原文与中文译文逐块对齐 |
| 5. 深度论文解读 | `not_started` | 方法机制、实验设计、结果、局限和复现性 |
| 6. 翻译与学术 QA | `not_started` | 逐段人工审校、公式/数值/图表/引用核验 |
| 7. 发布与归档 | `not_started` | HTML、资源路径、目录和 Git 发布验收 |

下一阶段入口：**阶段二——逐页解析 v11 PDF，建立原文覆盖清单，并抽取 Figure 1–5 与必要的 Table 资源。**

本阶段没有开始翻译，也没有将深度解读或人工审校状态提前标记为完成。
