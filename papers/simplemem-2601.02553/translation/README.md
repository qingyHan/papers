# SimpleMem 完整双语翻译

## 来源锁定

- 原始文件：`../source/original.pdf`
- 论文版本：arXiv:2601.02553v3（2026-01-29）
- PDF 页数：14
- PDF Git blob：`bdc2ee1d8bc083943aa6abe5a7e11b4097e575d9`
- 首要证据源：上述仓库 PDF。arXiv v3 HTML 仅用于辅助结构提取、链接核对和原图引用，不与其他版本拼接。

## 覆盖范围

完整覆盖 PDF 第 1–14 页：标题、作者、摘要、关键词、正文第 1–5 节、公式（1）–（6）、Figure 1–3、Table 1–7、致谢、40 条参考文献、Appendix A.1–A.4 和 Appendix B.1–B.3。

结构化翻译拆分为 7 个 JSON 文件，共 127 个双语内容块。每个内容块记录稳定 ID、内容类型、章节、PDF 页码、英文原文、中文译文和审校状态。

| 文件 | PDF 页码 | 内容 |
|---|---:|---|
| `01-frontmatter-introduction.json` | 1–2 | 标题、作者、摘要、关键词、引言、Figure 1 |
| `02-architecture.json` | 2–4 | 架构总览、Figure 2、§2.1–§2.3、公式（1）–（6） |
| `03-experiments-results.json` | 4–6 | §3、实验设置、Table 1–3、结果分析 |
| `04-efficiency-ablation-case.json` | 6–8 | 效率分析、Table 4–5、消融、Figure 3、案例研究 |
| `05-related-work-references.json` | 8–10 | 相关工作、结论、致谢、40 条参考文献 |
| `06-appendix-a-prompts.json` | 11–13 | Appendix A.1–A.4 全部系统提示词 |
| `07-appendix-b.json` | 13–14 | Appendix B.1–B.3、Table 6–7 |

内容块使用稳定 ID，字段包括 `id`、`kind`、`section_id`、`pdf_page`、`source`、`translation`、`review_status`；`kind` 取值见 `docs/TRANSLATION.md`。

## 阅读方式

打开 `index.html`。页面按英文原文 / 中文译文并排展示；表格保留原始数值，公式使用 MathJax 渲染，Prompt 保留换行、占位符和 JSON 结构。

## 状态与审校边界

- 当前状态：`cross_checked`。
- 已执行：版本、页数和作者信息核验；章节覆盖检查；公式（1）–（6）检查；表格 1–7 的数值转录核对（合计 87 行数据记录）；Prompt 与附录覆盖检查；40 条参考文献数量核对；JSON 语法检查。
- 已完成：Playwright 桌面端（1440×1000）与窄屏（375×812）验收，GitHub Actions run 41993784099。127 个双语块、6 条公式、7 张表、3 幅原图、4 份 Prompt 均正常渲染；MathJax 无解析错误；长公式和宽表格在内部容器滚动；页面无横向溢出；原始 PDF 链接返回 HTTP 200；Figure 1–3 均加载成功。
- 尚未执行：独立人类学术审校签字、论文基准复现。
- 不得将当前状态误读为 `human_reviewed` 或 `published`。

## 图表资源说明

Figure 1–3 使用 arXiv v3 官方 HTML 图像 URL，见 `../assets/figures/README.md`。图像仍为作者原图，没有重绘或 AI 生成；但本次没有本地二进制副本，离线使用需下载后按资源清单保存。

## 原文异常处理

- 表 3 中 ReadAgent 在 Qwen2.5-1.5B、Qwen3-1.7B 两行的 OpenDomain BLEU 分别为 12.24、12.45，均高于相应 F1；按原文保留，不擅自修正。
- 附录 B.2 正文使用 “recursive consolidation”，而表 7 模块名称为 “Online Semantic Synthesis”；保留原文差异。
- 表 7 同时列出 Retrieval Range `[3, 20]`、Minimum Depth `1`，而正文 §3.1 说明简单查询的 (k_{min}=3)；保留并在审校报告中说明。
- 附录 A 总述称提示词针对 GPT-4o-mini 优化，而 §3.1 / 表 7 的实验后端为 gpt-4.1-mini；保留并记录。
- Appendix A.4 的评判提示词同时要求先输出一句解释、最后输出 CORRECT/WRONG，又要求只返回 JSON 标签；原文格式要求存在冲突，未擅自改写。

## 近期图表与公式修订

2026-11-19：修正 6 个公式的数学分隔符与重复显示；修正 Figure 1、2 页码，翻译页三幅图改用锁定 PDF 本地裁切。正文行内数学记号及其余内容仍需逐项核查。
