# MemoryOS 论文档案

- **Paper ID：** `memoryos-2506.06326`
- **原始标题：** Memory OS of AI Agent
- **中文标题：** 面向 AI 智能体的记忆操作系统
- **作者：** Jiazheng Kang、Mingming Ji、Zhe Zhao、Ting Bai
- **arXiv：** `2506.06326v1`（2025-05-30）
- **PDF：** 9 页；原始文件 `source/original.pdf`
- **翻译：** `translation/index.html`
- **深度解读：** `analysis/index.html`
- **翻译审校：** `translation/QA_REPORT.md`

## 统一交付入口

- 原始 PDF：[`source/original.pdf`](source/original.pdf)
- 完整双语翻译：[`translation/index.html`](translation/index.html)
- 深度解读报告：[`analysis/index.html`](analysis/index.html)
- 质量审查报告：[`translation/QA_REPORT.md`](translation/QA_REPORT.md)

## 来源与版本锁定

本档案对应仓库中的 `papers_pdf_original/MemoryOS.pdf`。该 PDF 的内嵌元数据明确标识 `arXiv:2506.06326v1`，Git Blob SHA 为 `a4dc6731649d29f5b5f52e1c81a88176743d2119`，文件大小为 849,565 bytes。档案中的 `source/original.pdf` 复用该只读 Blob，不重新生成或修改原件。

- arXiv 页面：https://arxiv.org/abs/2506.06326
- 锁定版本 PDF：https://arxiv.org/pdf/2506.06326v1
- 作者代码仓库：https://github.com/BAI-LAB/MemoryOS

## 交付范围

- 9 页 PDF 全文：标题、作者与单位、摘要、正文第 1–5 节、公式（1）–（5）、Figure 1–4、Table 1–3、21 条参考文献。
- 双语翻译：英文原文与中文译文按稳定 block ID 逐块对应，覆盖 9/9 页。
- 深度解读：问题背景、OS 类比、三层记忆架构、记忆生命周期、公式、实验设计与结果、消融、超参数、局限、可复现性和研究问题。
- 图像：使用 arXiv v1 官方 HTML 提供的原始图像 URL；原始 PDF 是本地归档的最终图像证据源。图像尚未另行提取为本地 PNG，详见 `assets/figures/README.md`。

## 统一交付状态

- 原文身份与版本：已核验。
- 深度解读：全文报告完成（cross_checked）。
- 双语翻译：122/122 内容块原文核验完成（cross_checked）。
- 独立人工学术审校：待独立学术签字。
- Chromium 桌面／窄屏验收：已通过（2026-11-19，1440×1000 / 375×812）。
- 实验复现：benchmark 复现尚未执行。


## 本地预览

在仓库根目录运行：

```bash
python -m http.server 8000
```

访问：

- 双语翻译：`http://localhost:8000/papers/memoryos-2506.06326/translation/`
- 深度解读：`http://localhost:8000/papers/memoryos-2506.06326/analysis/`

## 维护提示

更新翻译时，先修改 `translation/blocks/`，再检查双语页面；更新图像时，必须保留原 PDF 页码、图号、来源 URL 和提取方式。原文拼写异常、表格计算差异及实验未报告项记录在翻译 QA 和深度解读报告中，不要静默修正作者原文。

## 统一工作流状态（schema v2）

| 阶段 | 当前状态 |
|---|---|
| 原文身份与版本 | `verified` |
| 深度解读 | `complete / cross_checked` |
| 双语翻译 | `complete / cross_checked / 122 of 122 blocks` |
| 独立人工学术审校 | `pending_independent_signoff` |
| Chromium 桌面／窄屏验收 | `passed` |
| 实验复现 | `not_run` |

统一定义见 [`docs/DELIVERY.md`](../../docs/DELIVERY.md)。状态只表示已记录并可追溯的工作，不以页面颜色、内容已发布或自动化结构检查替代学术审校。
