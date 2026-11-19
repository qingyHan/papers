# LightMem 全文双语翻译

- 论文：**LIGHTMEM: LIGHTWEIGHT AND EFFICIENT MEMORY-AUGMENTED GENERATION**
- Paper ID：`lightmem-2510.18866`
- 会议：ICLR 2026
- arXiv：`2510.18866v4`
- 原始 PDF：`../source/original.pdf`
- 版本依据：归档的 ICLR 2026 会议版 PDF；OpenReview 会议版 PDF 与 arXiv 页面仅作辅助交叉核对。
- 原文长度：24 页；参考文献 53 条。

## 阅读入口

- [全文双语翻译](index.html)
- [深度阅读报告](../analysis/index.html)
- [翻译审查记录](QA_REPORT.md)
- [原始 PDF](../source/original.pdf)
- [论文档案说明](../README.md)

## 翻译覆盖范围

| 内容 | 覆盖情况 |
|---|---|
| 标题、作者、单位、邮箱、摘要 | 已收录 |
| 正文 §1–§7 | 已收录，按原文段落顺序逐段对应 |
| 公式 | 保留原符号、变量和公式语义；疑似原文错误在审查报告说明 |
| Figure 1–5 | 保留归档原图，提供双语图注 |
| Table 1–9 | 全部收录，提供结构化表格和双语表头 / 表注 |
| 参考文献 | 53 条；保留英文书目信息并提供中文题名译文 |
| Appendix A–E | 全部收录，含复杂度符号、方法实现、数据集、硬件与评测提示词 |

## 分块文件

- `blocks/01-frontmatter.json`：标题、作者、摘要、引言。
- `blocks/02-method.json`：预备知识、LightMem 架构与方法细节。
- `blocks/03-experiments.json`：复杂度分析、实验设置、主要结果、消融与睡眠时段更新分析。
- `blocks/04-related-references.json`：相关工作、结论、伦理与可复现性声明、致谢、参考文献。
- `blocks/05-appendix-ab.json`：附录 A、B。
- `blocks/06-appendix-c.json`：附录 C、Figure 4–5、Table 7–9。
- `blocks/07-appendix-de.json`：附录 D、E 和 LLM-as-judge 提示词。

## 原始图表资源

- Figures：`assets/figures/f02F1.png`、`f04F2.png`、`f09F3.png`、`f19F4.png`、`f19F5.png`。
- Tables：`assets/tables/f05T1.png`、`f07T2.png`、`f08T3.png`、`f18T6.png`、`f20T7.png`、`f22T9.png`。
- Table 4、5、8 未提供独立裁切图时，按 PDF 结构化重建；原始 PDF 始终可用于核对。

## 审校状态

当前状态：**cross_checked**。已完成 AI 辅助逐段原文对照、公式 / 表格数据核验、参考文献计数、图表资源与页面结构检查。

此状态不冒称 `human_reviewed`。如果项目发布规范要求人工学术终审，仍应由研究者对高风险公式、参数表冲突、参考文献缺项作最后通读确认。当前交付不包含独立复现实验，也不声称已经运行作者代码或重新生成论文实验结果。

## 近期图表与公式修订

2026-11-19：对照锁定 PDF 第 3–5 页重排 8 个公式，删除页面重复公式文本；五幅图改为 PDF 图面裁切，正式图注单独呈现。正文行内数学记号及其他页面仍需逐项核查。
