# JitMem 完整双语翻译

## 来源锁定

- 原始文件：`../source/original.pdf`
- 论文版本：arXiv:2609.27334v1（2026-09-23）
- PDF 页数：25
- SHA-256：`bc8e15cff34f3188b9cc0a27b3233883a0d5aabf921d26db7ec29052c062d32f`
- 首要证据源：上述仓库 PDF；arXiv HTML 仅用于结构化对照、原图与表格抽取，不与其他版本拼接。

## 覆盖范围

完整覆盖 PDF 第 1–25 页：摘要、正文第 1–5 节、Table 1–9、Figure 1–6、37 条参考文献、Appendix A 的 9 个提示词与全部超参数、Appendix B 的附加结果、3 个示例载荷与训练曲线说明。

结构化翻译拆分为 4 个 JSON 文件，共 114 个双语内容块。每个内容块记录稳定 ID、内容类型、章节、PDF 页码、英文原文、中文译文与审校状态。

| 文件 | PDF 页码 | 内容 |
|---|---|---|
| `01-frontmatter-introduction-method.json` | 1–5 | 摘要、引言、相关工作、方法、Figure 1、1 个显示公式（GRPO） |
| `02-experiments-conclusion.json` | 5–10 | 实验、消融、定性分析、结论、Table 1–5、Figure 2–4 |
| `03-appendix.json` | 14–25 | Appendix A 提示词/超参、Table 6–9、Appendix B、3 个示例载荷、Figure 5–6 |
| `05-references.json` | 11–13 | 参考文献标题 + 37 条书目（整幅编号列表，原文保留） |

## 阅读方式

打开 `index.html`。页面按英文原文 / 中文译文并排展示；表格列名保留英文原表，正文与图注双语，公式由 MathJax 渲染；参考文献因书目为专名与编号，改为整幅编号列表呈现。

## 状态与审校边界

- 当前状态：`cross_checked`（114/114 块）。
- 已执行：页面覆盖、块 ID 唯一性、中文缺失、数字一致性、表格列数、表头语言、资源路径、桌面与窄屏浏览器检查。
- 已知边界：Table 9 为 47 行汇总表，与 Table 1/5 数值交叉一致；参考文献题名不逐条翻译；未复现实验，未做独立人工学术审校。
- 详细记录见 `QA_REPORT.md`。
