# 新论文接入记录

## 1. 论文身份

- Paper ID：`jitmem-2609.27334`
- 原始标题：Just-in-Time Memory: Learning to Curate Task-Adaptive Memory for LLM Agents
- 中文标题：即时记忆：为 LLM 智能体学习整理任务自适应记忆
- 作者：Yefan Zhou*、Yang Li*、Zeyu Leo Liu、Semih Yavuz、Shafiq Joty（* 共同一作）
- 机构：Salesforce AI Research
- 来源：arXiv:2609.27334v1（preprint）
- 发布日期：2026-09-23
- PDF 页数：25
- 原始 PDF：`papers_pdf_original/Just-in-Time Memory-2609.27334v1.pdf`
- 档案路径：`papers/jitmem-2609.27334/`

## 2. 任务范围

- 完整双语翻译：是
- 深度论文解读：是
- 输出格式：HTML + 结构化 JSON blocks
- 抽取原始 Figure 1–6：是
- 重建 Table 1–9：是
- 明确不做：论文实验复现、外部代码运行、独立人工学术签字

## 3. 原文解析

- 章节结构：摘要、1 Introduction、2 Related Work、3 Method、4 Experiments（4.1–4.3）、5 Conclusion、References、Appendix A（提示与超参）、Appendix B（附加结果与曲线）。
- 双栏排版；公式为 LaTeX；表格 9 张，图 6 幅。
- 解析风险：PDF 文本层把部分双栏段落拆行；Appendix A 的 Prompt 含花括号占位符，需保留原样。
- 原文异常：Table 3 中 “Trained w/ GPT-5.4 exec.” 在 Qwen3-8B 列为 “—”；Table 4 输入 token 的 “0” 与 “9.0” 相邻（09.0）为排版粘连，按 9.0 记录。

## 4. 术语与覆盖

- 术语表：`drafts/01-glossary.md`
- 核心术语：write-time curation 写入时整理；read-time curation 读取时整理；curator 整理器；payload 载荷；memory bank 记忆库；trajectory 轨迹；executor 执行器；credit assignment 信用分配；task-adaptive 任务自适应；staged bank refresh 分阶段记忆库刷新；warm-starting 预热。
- Block ID：按章节前缀 + 序号（如 `sec3-p2`、`tab-1`、`fig-1`）。

## 5. 交付文件

- 原始 PDF：`source/original.pdf`
- metadata：`metadata.json`
- 论文 README：`README.md`
- 翻译页面：`translation/index.html`
- 翻译 blocks：`translation/blocks/*.json`
- 解读页面：`analysis/index.html`
- 原始图表：`assets/figures/`
- 质量审查：`translation/QA_REPORT.md`

## 6. 验收记录

- [x] PDF 版本与页数核实
- [x] 章节与内容覆盖核实
- [ ] 原文与译文逐块对应
- [ ] 术语统一
- [ ] 公式、数字、单位、表格核对
- [ ] Figure 与图注核对
- [ ] 附录与 Prompt 核对
- [ ] 参考文献核对
- [ ] JSON / HTML / 资源路径检查
- [ ] 桌面与窄屏页面检查
- [ ] README / metadata / 索引状态一致

## 7. 状态

- 翻译状态：`translated_draft`
- 解读状态：`draft`
- 审校范围：AI 辅助起草，待逐块核验
- 未解决问题：见 QA 报告
- 接手入口：`docs/WORKFLOW.md`
