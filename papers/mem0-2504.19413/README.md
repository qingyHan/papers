# Mem0 论文档案

- Paper ID：mem0-2504.19413
- 标题：Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory
- 作者：Prateek Chhikara、Dev Khant、Saket Aryan、Taranjeet Singh、Deshraj Yadav
- 原文版本：arXiv:2504.19413v1（2025-04-28），23 页
- 出版信息：ECAI 2025，pp. 2993–3000；DOI: 10.3233/FAIA251160
- 原始 PDF：source/original.pdf
- 深度解读：analysis/index.html
- 完整双语翻译：translation/index.html
- 翻译审查报告：translation/QA_REPORT.md

## 统一交付入口

- 原始 PDF：[`source/original.pdf`](source/original.pdf)
- 完整双语翻译：[`translation/index.html`](translation/index.html)
- 深度解读报告：[`analysis/index.html`](analysis/index.html)
- 质量审查报告：[`translation/QA_REPORT.md`](translation/QA_REPORT.md)


## 版本锁定
本档案以仓库原始文件 papers_pdf_original/Mem0.pdf 对应的 arXiv v1 为唯一正文证据源。source/original.pdf 与根目录原始 PDF 的 Git Blob SHA 一致。ECAI 2025 正式出版版本仅用于核对 DOI、会议和页码等出版元数据；不混用两版正文、图表或实验数据。

## 覆盖范围
双语翻译覆盖 PDF 第 1–23 页：标题、作者、版本信息、摘要、正文第 1–6 节、Figure 1–4、Table 1–2、3 条脚注、30 条参考文献、Appendix A–C。共 125 个结构化内容块：20 个标题、63 个段落、1 个列表（含 3 项）、4 个 Figure、2 个 Table、30 条参考文献和 5 个 Prompt／算法代码块。

深度解读覆盖研究背景、问题定义、Mem0 与 Mem0g 架构、实验设置、基线、指标、结果、效率权衡、局限、可复现性和后续研究方向。

## 统一交付状态

- 原文身份与版本：已核验。
- 深度解读：全文报告完成（cross_checked）。
- 双语翻译：125/125 内容块原文核验完成（cross_checked）。
- 独立人工学术审校：待独立学术签字。
- Chromium 桌面／窄屏验收：已通过（2026-11-19，1440×1000 / 375×812）。
- 实验复现：LOCOMO 代码级基准复现尚未执行。


Figure 1–4 由原始 PDF 直接裁剪，保留原始图形内容，不重绘或生成替代图。裁剪框、尺寸、源 PDF SHA-256 和图片 SHA-256 记录在 assets/figures/manifest.json。

在仓库根目录运行 python -m http.server 8000，访问 papers/mem0-2504.19413/translation/ 或 analysis/。

## 统一工作流状态（schema v2）

| 阶段 | 当前状态 |
|---|---|
| 原文身份与版本 | `verified` |
| 深度解读 | `complete / cross_checked` |
| 双语翻译 | `complete / cross_checked / 125 of 125 blocks` |
| 独立人工学术审校 | `pending_independent_signoff` |
| Chromium 桌面／窄屏验收 | `passed` |
| 实验复现 | `not_run` |

统一定义见 [`docs/DELIVERY.md`](../../docs/DELIVERY.md)。状态只表示已记录并可追溯的工作，不以页面颜色、内容已发布或自动化结构检查替代学术审校。
