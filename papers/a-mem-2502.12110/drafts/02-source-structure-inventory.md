# A-Mem 阶段二：原文结构与资源覆盖清单

> 状态：`structure_inventory_completed`；`figure_asset_extraction_completed`；`table_reconstruction_and_cell_QA_completed`；`equation_QA_completed`  
> 依据：锁定原件 `source/original.pdf`（arXiv:2502.12110v11，28 页）。  
> 本文件是翻译和深度解读的覆盖控制表，不是完整原文转录，也不代表译文或实验数据已完成校验。

## 1. 页码与章节映射

下表使用 PDF 印刷页码（与 PDF 文件页序一致）。

| PDF 页 | 内容 | 必须覆盖的内容类型 |
|---:|---|---|
| 1 | 标题、作者、摘要；Introduction 开始 | 题名、作者单位、摘要、正文 |
| 2 | Introduction；Figure 1；Related Work 开始 | 正文、Figure 1(a)(b)、图注 |
| 3 | Related Work；Figure 2；Methodology 开始 | 正文、Figure 2、图注 |
| 4 | 3.1 Note Construction；3.2 Link Generation；3.3 Memory Evolution | 正文、公式 (1)–(7)、变量解释 |
| 5 | 3.4 Retrieve Relative Memory；Experiment；4.1 Dataset and Evaluation | 正文、公式 (8)–(10)、数据集定义 |
| 6 | 4.2 Implementation Details；Table 1；4.3 Empricial Results | 正文、Table 1、表注、模型与实现信息 |
| 7 | Table 2；Table 3；成本分析；4.4 Ablation Study；4.5 Hyperparameter Analysis | 正文、Table 2–3、表注、消融结果 |
| 8 | Figure 3；Table 4；4.6 Scaling Analysis | Figure 3、Table 4、图注、表注、规模实验 |
| 9 | Figure 4；4.7 Memory Analysis；Conclusions；Limitations | Figure 4、图注、结论、局限 |
| 10–12 | References [1]–[39] | 39 条完整书目信息 |
| 13 | Contents | 目录标题和层级（如交付策略选择保留目录页内容） |
| 14 | Appendix A；A.1 Detailed Baselines Introduction；A.2 Evaluation Metric | 基线介绍、公式 (11)–(16) |
| 15 | A.2 Evaluation Metric 续；A.3 Comparison Results 开始 | 公式 (17)–(25)、指标说明 |
| 16 | Table 5；A.3 Comparison Results 讨论；A.4 Memory Analysis 开始 | Table 5、表注、实验讨论 |
| 17 | Table 6；Table 7；A.5 Hyperparameters setting 开始 | Table 6–7、表注、附录结果 |
| 18 | Figure 5；Table 8；Appendix B 开始 | Figure 5、图注、Table 8、表注 |
| 19 | B.1 Prompt Template of Note Construction；B.2 Prompt Template of Link Generation | 完整 Prompt、JSON schema、占位符 |
| 20 | B.3 Prompt Template of Memory Evolution | 完整 Prompt、操作动作、JSON 输出格式 |
| 21 | B.4 Examples of Q/A with A-MEM | 完整示例、时间戳、预测、参考答案、记忆属性 |
| 22–28 | NeurIPS Paper Checklist | 全部问题、回答、理由、指南和 checklist 说明 |

注意：PDF 第 13 页是目录页，出现在参考文献之后、附录之前；不能因其位置特殊而误判为附录缺页。

## 2. Figure 清单

| Figure | 页码 | 内容 | 资源状态 |
|---|---:|---|---|
| Figure 1(a) | 2 | Traditional memory system | <code>assets/figures/figure-01a-traditional-memory.jpg</code> |
| Figure 1(b) | 2 | Proposed agentic memory | <code>assets/figures/figure-01b-agentic-memory.jpg</code> |
| Figure 2 | 3 | A-MEM architecture | <code>assets/figures/figure-02-framework.jpg</code> |
| Figure 3 | 8 | 不同任务类别下检索参数 k 的影响 | 已从锁定 PDF 直接裁切，300 DPI，manifest 已核验 |
| Figure 4 | 9 | Dialogue 1、2 的 t-SNE memory embedding | 已从锁定 PDF 直接裁切，300 DPI，manifest 已核验 |
| Figure 5 | 18 | Dialogue 3–10 的 t-SNE memory embedding | 已从锁定 PDF 直接裁切，300 DPI，manifest 已核验 |

Figure 1(a)、1(b)、2 已从作者维护的公开代码仓库 `WujiangXu/A-mem` 的 `Figure/` 目录复制到本论文的 `assets/figures/`。文件名、图示内容和 arXiv v11 HTML 中的图注对应。资源来源和 Git Blob 信息见 `assets/figures/README.md`。

Figure 3–5 已从锁定 PDF 对应页面直接裁切并归档为 300 DPI PNG。提取来源、页码、裁切矩形、像素尺寸及 SHA-256 均记录在 `assets/figures/extraction-manifest.json`；不使用 AI 重绘。

## 3. Table 清单

| Table | 页码 | 数据内容 | 后续核验重点 |
|---|---:|---|---|
| Table 1 | 6 | LoCoMo 五类 QA 任务；六种基础模型；F1、BLEU-1、平均排名与 Token Length | 多级表头、模型分组、五类任务、平均值、token 数 |
| Table 2 | 7 | DialSim 上 LoCoMo、MemGPT、A-Mem 对比；F1、BLEU-1、ROUGE-L、ROUGE-2、METEOR、SBERT Similarity | 指标顺序、百分数/量纲、表注 |
| Table 3 | 7 | Link Generation（LG）与 Memory Evolution（ME）消融 | w/o LG & ME、w/o ME、A-Mem 三行及五类任务 |
| Table 4 | 8 | 1,000 至 1,000,000 条记忆规模下的内存占用和检索时间 | MB、µs、均值与标准差 |
| Table 5 | 16 | 六种基础模型在 LoCoMo 五类任务上的 ROUGE-2、ROUGE-L | 模型分组、任务类别、两项指标 |
| Table 6 | 17 | 六种基础模型在 LoCoMo 五类任务上的 METEOR、SBERT Similarity | 指标缩写 ME、SBERT 与表头映射 |
| Table 7 | 17 | DeepSeek-R1-32B、Claude 3.0 Haiku、Claude 3.5 Haiku 的 F1、BLEU-1 结果 | 三种额外模型、五类任务、指标顺序 |
| Table 8 | 18 | 不同模型和任务类别对应的 retriever 参数 k | 每个模型的五个 k 值 |

表格的 HTML 重建必须保留多级表头、行分组、单位、精度、粗体/灰底强调和脚注。不能根据扁平化解析文本直接拼接表格。

## 4. 公式清单

| 公式范围 | 页码 | 内容 |
|---|---:|---|
| (1)–(3) | 4 | 记忆笔记结构、LLM 属性生成、文本编码向量 |
| (4)–(6) | 4 | 余弦相似度、Top-k 邻居检索、链接生成 |
| (7) | 4 | 记忆演化与历史记忆替换 |
| (8)–(10) | 5 | 查询向量、查询与记忆相似度、检索集合 |
| (11)–(13) | 14 | F1、Precision、Recall |
| (14)–(16) | 14 | BLEU-1、brevity penalty、modified n-gram precision |
| (17)–(20) | 15 | ROUGE-L、LCS precision/recall、ROUGE-2 |
| (21)–(23) | 15 | METEOR、F-mean、Penalty |
| (24)–(25) | 15 | SBERT Similarity、cosine similarity |

公式总数 25。翻译和解读中保留公式原样，另行解释变量和适用指标；公式编号必须与 PDF 一致。

## 5. 主要 Prompt 清单

Appendix B 必须逐字逐块翻译，不能以概括代替：

- B.1 `P_s1`：从交互内容构建 note，生成 keywords、context、tags。
- B.2 `P_s2`：基于新记忆和 nearest neighbors 判断链接关系。
- B.3 `P_s3`：决定是否演化，并输出动作、建议连接、邻居上下文和标签更新。
- B.4：Dave 的摄影兴趣示例，含 Question、Prediction、Reference、talk start time、memory content、context、keywords 和 tags。

需要特别保留 Prompt 中的角色设定、动作名、字段名、JSON 结构、占位符、列表顺序和原文中的不一致表达。

## 6. 资源提取与来源记录

### 已完成

- Figure 1(a)：作者仓库 `WujiangXu/A-mem/Figure/intro-a.jpg`。
- Figure 1(b)：作者仓库 `WujiangXu/A-mem/Figure/intro-b.jpg`。
- Figure 2：作者仓库 `WujiangXu/A-mem/Figure/framework.jpg`。

这些文件是作者仓库中的原始图像资源，不是根据截图重新绘制的版本。

### 已完成

- Figure 1–5：原图资源均已归档；Figure 3–5 从锁定 PDF 直接提取，manifest 与文件 SHA-256 已核对。
- Table 1–8：数值、单位、精度、脚注、加粗／灰底强调和行列宽已对照 PDF 页面复核；HTML 保留原始多级表头与分组结构。
- Equation (1)–(25)：变量、运算符、上下标和编号已对照 PDF 复核；公式编号的 MathJax tag 语法已规范化。
- 页面截图：不将 28 页全部复制为图片；图表原图和可追溯 PDF 页码足以支撑本次交付。
- 所有图表统一放在本论文 `assets/`，翻译与解读共用。

## 7. 解析异常与风险

1. 原文存在拼写错误：`Methodolodgy`、`Empricial Results`、`Adversial`。译文按语义表达，英文原文不静默修改，并记录到 QA。
2. PDF 解析文本对双栏、复杂表格、多级表头和公式存在展平风险；图表和公式必须回到页面图像核对。
3. Appendix A.3 的比较结果跨越多个表格与段落；不能将 Table 5–7 混为一个表。
4. Appendix B 的 Prompt 包含 JSON 片段和动作名称，必须区分“原文字段”与普通叙述。
5. NeurIPS checklist 是论文的一部分，覆盖 PDF 第 22–28 页，不得省略。
6. 目录页印刷页码为 13，位于 References 后；保持原始顺序。

## 8. 阶段二验收状态

| 检查项 | 状态 |
|---|---|
| 28 页 PDF 页码映射 | 完成 |
| 正文/附录/参考文献/checklist 章节清单 | 完成 |
| Figure 1–5 编号、页码和图注定位 | 完成 |
| Table 1–8 编号、页码和数据内容定位 | 完成 |
| Equation (1)–(25) 编号与页码定位 | 完成 |
| Figure 1(a)、1(b)、2 原图资源 | 已归档 |
| Figure 3–5 原图资源 | 已归档；manifest、源 PDF SHA-256 与 PNG SHA-256 已核验 |
| Table 1–8 结构化重建 | 已完成 |
| Table 1–8 数值、单位、脚注和强调样式逐格核验 | 完成；多级表头及模型/规模分组同步还原 |
| 全文段落级 block ID 与覆盖矩阵 | 已建立；227 个唯一 block，全部 `cross_checked` |

因此，原文结构、图像提取、表格逐格核验和公式编号检查均已完成。翻译与解读的状态为 `cross_checked`；独立人工学术签字仍单独保留，不以机器检查代替。
