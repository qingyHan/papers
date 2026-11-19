# MemoryOS 完整双语对照翻译

- 原文：`../source/original.pdf`
- 版本：arXiv:2506.06326v1，2025-05-30，PDF 共 9 页
- 页面：`index.html`
- 结构化双语内容：`blocks/`
- 审校记录：`QA_REPORT.md`

## 覆盖范围

全文覆盖标题、作者及机构、摘要、正文第 1–5 节、全部段落与小节、公式（1）–（5）、Figure 1–4、Table 1–3、结论及 21 条参考文献。共 122 个结构化内容块，按稳定 ID 与 PDF 页码逐块对齐。

结构文件：

- `01-frontmatter.json`：论文信息、摘要、引言和相关工作。
- `02-method.json`：MemoryOS 架构、三层记忆、更新、检索和响应生成。
- `03-experiments.json`：实验设置、基线、实现参数、表格、图像和结果。
- `04-conclusion-references.json`：结论与参考文献。

## 翻译约定

- 保留原文论证顺序、公式、符号、数字、指标、引用和参考文献书目信息。
- 对 PDF 断行和连字符进行必要规范化，不改变原意。
- 对原文拼写错误和文献元数据异常不静默纠正；在 QA 报告中独立记录。
- Figure 图像使用 arXiv v1 官方 HTML 原图链接；原始 PDF 仍是首要证据源。

## 状态

`cross_checked`：122/122 个内容块已对照锁定 PDF 检查。此状态不代表独立人工学术签字已完成；GitHub Actions Chromium 自动桌面／窄屏验收已通过。原文异常、实验数据解释和未报告配置详见 `QA_REPORT.md`。

## 预览

在仓库根目录运行 `python -m http.server 8000`，访问：

`http://localhost:8000/papers/memoryos-2506.06326/translation/`

## 近期图表与公式修订

2026-11-19：去除编号公式后的重复文本与额外解释，修正公式（1）–（3）PDF 页码；翻译页四幅图改用锁定 PDF 本地裁切。正文行内数学记号及其余内容仍需逐项核查。
