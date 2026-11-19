# MemGPT 双语翻译全文审校报告

- 论文：**MemGPT: Towards LLMs as Operating Systems**
- 原文版本：arXiv:2310.08560v2
- 原始 PDF：`source/original.pdf`
- PDF 页数：13
- 审校日期：2026-11-04
- 审校范围：摘要、正文第 1–5 节、Figure 1–8、Table 1–3、参考文献、Appendix 6.1.1–6.1.6。

## 1. 审校结论

全文 13 页已完成页面级核对；四份结构化翻译 JSON 中的 **131 个内容块**已完成逐段对照审校。

| 内容类型 | 数量 |
|---|---:|
| 段落 | 59 |
| 标题 / 小节标题 | 16 |
| Figure 及双语图注 | 8 |
| Table 及双语表注 | 3 |
| 参考文献 | 35 |
| Prompt / code block | 10 |
| **合计** | **131** |

四份 JSON 共覆盖 8 个论文内容分区。所有内容块均具有稳定 ID、PDF 页码或页码范围，以及对应的原文和译文。未发现重复 block ID、空原文或空译文。三张表格的表头列数与各数据行列数一致。

## 2. 本轮发现并完成的修订

### 2.1 正文与实验段落

1. **`exp-311-003`：原文录入漏句。** 原 PDF 在 “paginated search queries to recall memory” 后还有 “(in order to bring them into main context)”。此前英文 block 和中文译文均遗漏该限定说明。本轮补回英文原文，并译为“以便将相关内容调入主上下文”。
2. **`exp-table-03`：表 3 表注漏译。** 原表注最后一句说明 MemGPT 在多种底层模型下能够超过人工撰写的对话开场。此前中英文表注均未完整收录该句，本轮补齐。
3. **`exp-implementation`：原文自身句子未完。** PDF 中该句结束于 “to show how the underlying model performance affects MemGPT’s.”，所有格后没有后续名词。本轮中文译文以省略号保留未完状态，不补造缺失宾语；具体情况见第 3 节。
4. **`exp-31-002`、`exp-31-003`、`exp-312-001`、`exp-312-002`：术语统一。** 将此处的 `Engagement` 统一处理为“对话吸引力”，避免“参与感”造成指标含义偏移。
5. **`exp-32-001`：Lost in the Middle 描述。** 调整“窗口开头／结尾信息”与“中间位置 token”之间的比较关系，使注意力利用不均衡的含义更清楚。
6. **`exp-321-002`、`exp-321-003`：检索实现。** 明确余弦距离、向量相似性搜索、归档存储检索功能和亚秒级查询耗时之间的关系。
7. **`exp-table-02`：结论措辞。** 将“显著优于”调整为“明显优于”，避免在论文未报告统计显著性检验的情况下造成统计学意义上的误读。
8. **`exp-322-004`：函数检索表达。** 将“函数查询”调整为“通过函数调用反复查询”，与论文机制描述保持一致。

### 2.2 架构与图注

1. **`intro-007`、`abs-001`：`OS-inspired`。** 统一为“受操作系统启发的”，不再使用可能被理解为 heuristic 的“操作系统启发式”。
2. **`arch-fig-03`：Figure 3 图注。** 将英文原文参数修正为 PDF 图注中的 `request_heartbeat=true`；中文同步使用该准确参数名，并将 completion tokens 统一译为“补全 token”。
3. **`arch-fig-04`：Figure 4 图注。** 明确 working context 是位于提示词 token 内的工作上下文区域，不额外创造“工作上下文记忆”这一术语。
4. **`arch-23-003`、`arch-24-002`：上下文约束和事件。** 优化上下文容量限制的表述，并将 scheduled interrupt 译为“定时中断”。

### 2.3 Prompt 与附录

1. **`app-611-002`：conversation search。** 原文是普通短语 `conversation search`，不是代码标识符 `conversation_search`。中文改为“对话检索（conversation search）”。
2. **`app-613-002)：Self-Instruct 示例。** 补回“好问题自然且无法直接从用户 A 的角色画像推断”的说明，并使“不好问题”的判断对象明确指向用户 A 的角色画像。
3. **`app-613-002)：Pacifica 冲浪示例。** 将“很适合初学者”改为“浪不大，也比较容易应对”，避免增加原文没有明确写出的受众限定。
4. **`app-614-002)：年份约束。** 将指令准确表达为“假定年份为 2018 年”。
5. **`app-615-002)：输出占位符。** 原文使用 `[document text]`，此前译文误写为 `[document_text]`。本轮恢复原始空格，保证 Prompt 输出格式一致。
6. **`app-612-002)：评审标准。** 将 “concise and short” 处理为“简短、精炼”，避免中文重复。

### 2.4 参考文献

1. **`ref-02`：作者姓名。** 根据 PDF 页面，将 `George B. Van Den Driessche` 修正为原文排版中的 `George Bm Van Den Driessche`。
2. **`ref-29`：书目信息漏录。** 补回 PDF 中的 Semantic Scholar URL 和 CorpusID：`254877499`。
3. 对 ROUGE、AgentBench、Generative Agents、RAID、ALiBi 和相关工作的中文题名做了学术表达调整；作者、年份、arXiv 编号、会议名称和页码等书目信息继续保留。

## 3. 原论文自身的问题（保留并透明记录）

以下内容属于原论文自身的表述问题，不属于译者可以擅自修正的内容：

### 3.1 实验实现细节中的未完句

PDF 第 4 页的句子结束于：

> to show how the underlying model performance affects MemGPT’s.

该句在所有格 `MemGPT’s` 后终止，缺少后续成分。译文保留省略号，提示读者原文未完，不推测作者原本想写的名词。

### 3.2 Appendix 6.1.3 中的问题角色方向不一致

同一段 Prompt 中：
- 任务说明要求生成一个由 user A 向 user B 提出的问题；
- 随后的示例标题却写作 “User B’s question for user A”，示例对话也由 B 向 A 提问。

这是原文内部的方向不一致。本轮两处均按 PDF 原样翻译，没有替作者统一方向。

### 3.3 Appendix 6.1.5 中的英文语法问题

原 Prompt 包含：
- “whether an LLM correct answered a question”
- “The questions is provided”
- “If the LLM response if ...”

这些是原文中的语法错误。中文按可确定的任务语义翻译；英文原文保持原样，不静默修正。

### 3.4 CSIM 与 SIM 指标标签

正文 `exp-312-001` 使用 “CSIM scores”，而 Table 3 的列名为 SIM-1、SIM-3 和 SIM-H。本轮保留正文的 CSIM 与表格中的 SIM 标签，不将两者擅自统一。该处属于原文术语标记上的不一致，阅读时应以论文表格列名为准理解具体报告的指标。

## 4. 术语统一结果

| English | 本文统一译法 |
|---|---|
| virtual context management | 虚拟上下文管理 |
| virtual memory | 虚拟内存 |
| memory hierarchy | 分层记忆体系 |
| main memory | 主存 |
| main context | 主上下文 |
| external context | 外部上下文 |
| working context | 工作上下文 |
| recall storage | 回忆存储 |
| archival storage | 归档存储 |
| memory pressure | 内存压力 |
| queue eviction | 队列驱逐 |
| paging | 分页调度 / 分页调入调出 |
| page fault | 缺页 |
| function chaining | 函数链式调用 |
| heartbeat | heartbeat 机制 / 心跳续推 |
| agent | 智能体 |
| engagement | 对话吸引力 |
| consistency | 一致性 |
| document QA | 文档问答 |
| gold answer / gold response | 标准答案 / 标准响应 |
| LLM judge | LLM 评审器 |

## 5. 图表与数据核对

- Figure 1–8：编号、原图文件、PDF 页码和双语图注已核对。
- Table 1–3：表头、行列结构、模型名称、指标名称、数值和表注已核对。
- Table 1 包含 10 行模型数据；Table 2 包含 6 行方法结果；Table 3 包含 4 行方法结果。
- 原图继续使用论文 PDF 中的 Figure 资源，没有重绘或以生成图替代。
- 参考文献共 35 条；补齐发现的 URL / CorpusID 漏录。

## 6. 工程校验

- [x] 原始 PDF 13 页页面级检查完成。
- [x] 131 个 block 完成逐段人工学术审校。
- [x] 4 份 JSON 可解析。
- [x] block ID 无重复。
- [x] 每个 block 均有页码、英文原文和中文译文；Figure / Table 使用对应 caption / title 字段。
- [x] Table 1–3 的表头与数据行列数一致。
- [x] Figure 1–8 的资源文件存在。
- [x] 翻译页引用的 JSON block 路径与资源相对路径已核对。
- [x] 翻译页、审校报告、metadata 和论文 README 的状态说明已同步。

## 7. 最终状态

- 翻译状态：`human_reviewed`
- 审校范围：全文 13 页、131 个内容块。
- 原文异常：已在本报告第 3 节记录。
- 发布状态：已完成全文审校和静态资源校验；如后续需要对浏览器实际渲染进行验收，应单独记录该项，不将其与本次逐段学术审校混为一谈。

本报告只记录本次实际检查与修订的范围，不代表对论文实验结果进行了独立复现。
