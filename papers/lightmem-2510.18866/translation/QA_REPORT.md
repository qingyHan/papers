# LightMem 翻译与页面审查记录

## 1. 审查对象与证据顺序

- 首要证据：`papers_pdf/LightMem.pdf`。
- 档案副本：`source/original.pdf`。
- 两个 PDF 路径的 Git Blob SHA 均为 `59e62440ac071e27002c6379e891cba29d7b3cc4`，文件大小均为 4,604,558 bytes，确认归档副本与指定原始 PDF 是同一文件。
- PDF 首页标注为 ICLR 2026 conference paper；OpenReview 会议版 PDF 和 arXiv:2510.18866v4 用于辅助核对，不替代归档 PDF。
- 译文保留原文页码；参考文献保留英文书目信息并提供中文题名译文。

## 2. 覆盖范围核验

| PDF 页码 | 原文内容 | 译文位置 |
|---|---|---|
| 1 | 标题、作者、单位、摘要、引言 | 01-frontmatter |
| 2 | 引言、Figure 1、研究动机 | 01-frontmatter |
| 3 | §2 Preliminary、§3 架构开端 | 02-method |
| 4 | Figure 2、§3.1 预压缩与主题分割 | 02-method |
| 5 | §3.2 STM、§3.3 LTM、§4 复杂度开端、Table 1 | 02-method / 03-experiments |
| 6 | §4 复杂度、§5.1 实验设置 | 03-experiments |
| 7 | Table 2、LongMemEval 结果 | 03-experiments |
| 8 | Table 3、LoCoMo 结果、预压缩分析 | 03-experiments |
| 9 | Figure 3、§5.4–§5.6 | 03-experiments |
| 10 | 睡眠时段更新案例、相关工作起始 | 03-experiments / 04-related-references |
| 11 | 相关工作、结论、伦理 / 可复现性声明、致谢、参考文献起始 | 04-related-references |
| 12–15 | 参考文献 | 04-related-references |
| 16 | Appendix A.1、Table 4 | 05-appendix-ab |
| 17 | Table 5、Table 6、Appendix B | 05-appendix-ab |
| 18 | Appendix C.1、Figure 4 | 06-appendix-c |
| 19 | Figure 5、Appendix C.2 | 06-appendix-c |
| 20 | Table 7、Table 8、Appendix D.1 | 06-appendix-c / 07-appendix-de |
| 21 | Appendix D.1、D.2 硬件 | 07-appendix-de |
| 22 | Table 9、Appendix E 起始 | 06-appendix-c / 07-appendix-de |
| 23 | E.1 标准、时间、知识更新、偏好评测提示词 | 07-appendix-de |
| 24 | E.1 弃答评测提示词 | 07-appendix-de |

覆盖范围包括标题、作者、摘要、正文 §1–§7、公式、Figure 1–5、Table 1–9、参考文献 53 条、Appendix A–E，以及附录 E 中的 LLM-as-judge 提示词。

## 3. 公式与算法核验

重点核对并保留：
- 预压缩 token 保留公式及百分位阈值。
- LLMLingua-2 retain 类 softmax 表达式。
- 生成式 LLM 过滤的交叉熵表达式。
- 注意力边界集合 B₁、相似度边界集合 B₂ 与最终边界 B=B₁∩B₂。
- STM 摘要公式与 LTM Entry 结构。
- 时间戳约束下的更新队列 Q(eᵢ)。
- 复杂度表中的 Summary Tokens、Update Tokens、API Calls 与 Runtime 公式。
- Appendix A.2 中 N、T、r、x、th、M₁/M₂、R₁/R₂ 等符号定义。

公式按会议版 PDF 保留。对交叉熵被写作保留概率、τ 符号复用、Top-k 与队列长度关系不清、API Calls 复杂度口径不完整等问题，不擅自改写原文，而在深度报告中解释。

## 4. 图表与数据核验

- Figure 1–5 全部纳入译文，使用归档原图并提供双语图注。
- Table 1、2、3、6、7、9 使用归档裁切图并提供结构化数据。
- Table 4、5、8 按 PDF 表格结构重建。
- Table 2 保留 GPT-4o-mini、Qwen3-30B-A3B-Instruct-2507、GLM-4.6 结果；在线软更新与离线并行更新分开呈现。
- Table 3 保留原文显示的 `Memo` 标签，不擅自替换为 Mem0；MemoryOS locomo 与 regular 两行分别保留。
- Table 7 保留所有类别、样本量和 GPT / Qwen 数据。
- Table 8 的参数子集结果与 Table 9 的扩展参数数据均保留。
- 原始图片路径在当前 Git tree 中逐一核对；不存在的页面截图不引用。

## 5. 论文原文内部不一致 / 疑似笔误

以下问题属于论文原文自身，译文忠实保留，不在正文中静默修正：

1. **§4 交叉引用：**复杂度分析段落引用 “Table 4”，但该处复杂度比较表标为 Table 1。
2. **GLM 模型映射：**§5.1 和 Table 2 报告 GLM-4.6；Appendix A.1 的 Table 5 只列 GPT-4o-mini 与 Qwen3。
3. **Table 8 交叉引用：**表注称更多结果见 Figure 9，但论文中未见 Figure 9，后续实际给出 Table 9。
4. **Table 8 / Table 9 数据冲突：**GPT、th=1024、r=0.7 的 Table 8 行为 ACC 64.68、Input 12.93k、Output 6.90k、Total 19.83k、Calls 8.25、Time 209.12；Table 9 同参数行却为 ACC 61.52、Input 39.32k、Output 9.89k、Total 49.21k、Calls 52.97、Time 622.90。Table 9 的 th=768、r=0.7 行与 Table 8 的前一组数据一致。
5. **Table 9 行数：**GPT-4o-mini 单元格标注 rowspan=20，但可见参数数据行有 23 行。
6. **Figure 5 图文数量：**图注称 three representative examples，图像视觉元素呈现两张并列注意力热图，正文只详细描述 first 与 second。
7. **作者—年份引用不一致：**正文出现 Zhao et al. (2024) / Zhao et al. (2025) 的引用键，但参考文献中相关 LLMLingua-2 / SECOM 条目分别以 Pan et al. (2024a) / Pan et al. (2025) 为首作者（H. Vicky Zhao 为合作者），正文引用键与书目首作者不一致；正文的 “Zhong et al. (2024)” 与 Titans 条目的首作者 Behrouz 不一致。Liu et al. (2025b) 则可对应参考文献中的 Zuhong Liu et al. (2025b)，不列为缺项。
8. **可复现性声明：**摘要列出作者代码仓库链接，Reproducibility Statement 却称计划未来发布源代码。
9. **Table 3 标签：**表格显示 `Memo`，而 Appendix D 的基线列表写作 Mem0；译文保留表格原标签并在深度报告说明。
10. **参考文献年份：**Titans 条目列出 arXiv:2501.00663，但年份标为 2024；编号对应 2025 年 1 月的 arXiv 记录，属于原始书目年份疑点，译文保留原文。

## 6. 独立复算记录

- LongMemEval Qwen：LightMem r=0.6、th=768 在线 ACC 70.20，相对 A-MEM 65.20 的绝对差为 5.00 个百分点；相对提升约 7.67%。
- LongMemEval GPT：Table 2 中 A-MEM 62.60；在线 LightMem 最高 68.64，差值 6.04 个百分点。正文声称提升区间上界 6.40%，无法从表中直接复算。
- LongMemEval GLM：LightMem 最佳 73.20，与 NaiveRAG 73.20 持平，高于 A-MEM 70.60。
- LoCoMo Qwen：Full Text 74.87 高于 LightMem 最佳 72.60；LightMem 仍高于表中记忆基线，但不高于 Full Text。
- LongMemEval 在线 + 离线成本按 Table 2 成对求和，分别复核 token、calls、runtime。
- LongMemEval 离线更新后 ACC：6 组配置中 2 组上升、4 组下降；不支持“离线更新一定提高 QA 准确率”的笼统表述。
- Qwen 总 API 调用的正文倍数区间与 Table 2 直接按所有基线复算存在口径差异，报告已明确说明基线选择未充分交代。

## 7. 页面与资源检查

- 翻译页按 7 个 JSON 分块加载，每段显示英文原文、中文译文和 PDF 页码。
- 表格以结构化 HTML 展示；宽表支持横向滚动；有归档裁切图的表格可展开查看原图。
- 图片相对路径均对应当前 Git tree 中存在的 assets；原始 PDF、分析报告、README 和审查记录使用相对链接。
- JSON 解析、内容块 ID 唯一性、表格列数和中英文行数在提交前逐项验证。
- 页面为静态 HTML，无需构建步骤；通过静态站点服务访问，以便浏览器 fetch 加载分块 JSON。直接以部分浏览器的 file:// 方式打开可能受跨域限制。

## 8. 审校状态与客观限制

状态：`cross_checked`。

已完成 AI 辅助逐段原文对照、公式与表格数据复核、图表资源路径核对、参考文献计数、页面结构和链接检查。此记录不将 AI 审校冒称为人工学术审校；若项目发布规范要求 `human_reviewed`，仍需研究者对高风险公式、参数表异常和参考文献完整性进行最后人工通读。当前交付不包含独立复现实验，也不声称已运行作者代码或重新生成论文实验结果。
