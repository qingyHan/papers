# LightMem 论文档案

- **Paper ID**：`lightmem-2510.18866`
- **Title**：LIGHTMEM: LIGHTWEIGHT AND EFFICIENT MEMORY-AUGMENTED GENERATION
- **Venue**：ICLR 2026
- **arXiv**：https://arxiv.org/abs/2510.18866
- **作者**：Jizhan Fang, Xinle Deng, Haoming Xu, Ziyan Jiang, Yuqi Tang, Ziwen Xu, Shumin Deng, Yunzhi Yao, Mengru Wang, Shuofei Qiao, Huajun Chen, Ningyu Zhang
- **原始 PDF**：`source/original.pdf`（与 `papers_pdf_original/LightMem.pdf` 的 Git Blob SHA 相同：`59e62440ac071e27002c6379e891cba29d7b3cc4`）

## 统一交付入口

- 原始 PDF：[`source/original.pdf`](source/original.pdf)
- 完整双语翻译：[`translation/index.html`](translation/index.html)
- 深度解读报告：[`analysis/index.html`](analysis/index.html)
- 质量审查报告：[`translation/QA_REPORT.md`](translation/QA_REPORT.md)



## 交付内容

1. **完整双语翻译**：覆盖标题、作者、单位、邮箱、摘要、正文 §1–§7、Figure 1–5、Table 1–9、参考文献 53 条，以及 Appendix A–E。
2. **深度阅读报告**：系统解释三阶段记忆架构、预压缩、主题分割、STM 批处理、LTM 睡眠时段更新、复杂度、实验设计与结果，并区分论文事实、作者解释和独立审查。
3. **原始资源**：沿用归档的 5 张 Figure、6 张表格裁切图和可用页截图；没有独立裁切图的表格以结构化 HTML 重建。
4. **审查记录**：记录公式、数据、交叉引用、表格、参考文献和页面资源核验结果；原文疑似笔误不作静默修订。

## 统一交付状态

- 原文身份与版本：已核验。
- 深度解读：全文报告完成（cross_checked）。
- 双语翻译：209/209 内容块原文核验完成（cross_checked）。
- 独立人工学术审校：待独立学术签字。
- Chromium 桌面／窄屏验收：已通过（2026-11-19，1440×1000 / 375×812）。
- 实验复现：未声明已完成独立实验复现。


## 原文问题提示

审查记录已标注：§4 对 Table 4 的疑似错误引用、Table 5 漏列 GLM-4.6、Table 8 引用不存在的 Figure 9、Table 8 / Table 9 的 GPT 参数行数据冲突、Table 9 rowspan 不一致、Figure 5 图注与图像数量不一致、正文作者—年份引用不一致、可复现性声明与摘要代码链接表述不一致、Table 3 的 Memo / Mem0 标签差异。详情见两份 QA_REPORT。

## 统一工作流状态（schema v2）

| 阶段 | 当前状态 |
|---|---|
| 原文身份与版本 | `verified` |
| 深度解读 | `complete / cross_checked` |
| 双语翻译 | `complete / cross_checked / 209 of 209 blocks` |
| 独立人工学术审校 | `pending_independent_signoff` |
| Chromium 桌面／窄屏验收 | `passed` |
| 实验复现 | `not_run` |

统一定义见 [`docs/DELIVERY.md`](../../docs/DELIVERY.md)。状态只表示已记录并可追溯的工作，不以页面颜色、内容已发布或自动化结构检查替代学术审校。
