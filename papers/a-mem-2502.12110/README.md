# A-Mem 论文档案

- Paper ID：`a-mem-2502.12110`
- Title：A-Mem: Agentic Memory for LLM Agents
- 中文题名：A-Mem：面向大语言模型智能体的智能体式记忆
- Authors：Wujiang Xu, Zujie Liang, Kai Mei, Hang Gao, Juntao Tan, Yongfeng Zhang
- Venue：NeurIPS 2025 Main Conference Track
- arXiv：`2502.12110v11`（2025-10-08）
- DOI：`10.52202/085713-0593`
- 原始 PDF：`source/original.pdf`（28 页）

## 版本与原件保护

本档案锁定 **arXiv v11**。仓库中的 `source/original.pdf` 与只读原始文件 `papers_pdf_original/A-Mem.pdf` 的 Git Blob SHA 完全一致（`7293f7fe13cf85ccf4f07f5f3306d48d9b756212`，1,015,164 bytes）。

`papers_pdf_original/A-Mem.pdf` 是用户下载保存原文的只读目录。本任务不会修改、移动、覆盖或删除其中的文件。

## 当前交付进度

- [x] 阶段一：论文身份、作者、版本、页数、原始文件一致性及 NeurIPS 发表信息核验。
- [x] 阶段二：28 页章节、Figure 1–5、Table 1–8、Equation (1)–(25)、References 和 Checklist 覆盖清单。
- [x] 阶段二资源：Figure 1(a)、1(b)、2 使用作者原图；Figure 3–5 从锁定 PDF 直接提取并归档，manifest 和 SHA-256 已记录。
- [x] 阶段三：术语表、稳定 block ID、JSON schema 与翻译覆盖规范。
- [x] 阶段四：完整双语翻译，10 个 JSON 文件、227 个唯一内容块，全部 `cross_checked`。
- [x] 阶段五：深度阅读报告完成，方法、实验、公式、表格、附录和关键结论已逐项回查原文证据。
- [x] 阶段六：25 个公式、8 张表格、39 条参考文献、16 个 Checklist 问题及图表资源完成结构与内容核验。
- [x] 阶段七：双语 HTML、深度解读 HTML、MathJax 公式排版和自动化浏览器验收工作流已建立。

## 统一交付入口

- 原始 PDF：[`source/original.pdf`](source/original.pdf)
- 完整双语翻译：[`translation/index.html`](translation/index.html)
- 深度解读报告：[`analysis/index.html`](analysis/index.html)
- 质量审查报告：[`translation/QA_REPORT.md`](translation/QA_REPORT.md)



## 统一交付状态

- 原文身份与版本：已核验。
- 深度解读：全文报告完成（cross_checked）。
- 双语翻译：227/227 内容块原文核验完成（cross_checked）。
- 独立人工学术审校：待独立学术签字。
- Chromium 桌面／窄屏验收：已通过（2026-11-19，1440×1000 / 375×812）。
- 实验复现：未声明已完成实验复现。


## 本地预览

在仓库根目录运行 `python -m http.server 8000`，访问：

- 双语翻译：`http://localhost:8000/papers/a-mem-2502.12110/translation/`
- 深度解读：`http://localhost:8000/papers/a-mem-2502.12110/analysis/`

原始 PDF 是所有翻译和解读的首要证据源。

## 统一工作流状态（schema v2）

| 阶段 | 当前状态 |
|---|---|
| 原文身份与版本 | `verified` |
| 深度解读 | `complete / cross_checked` |
| 双语翻译 | `complete / cross_checked / 227 of 227 blocks` |
| 独立人工学术审校 | `pending_independent_signoff` |
| Chromium 桌面／窄屏验收 | `passed` |
| 实验复现 | `not_run` |

统一定义见 [`docs/DELIVERY.md`](../../docs/DELIVERY.md)。状态只表示已记录并可追溯的工作，不以页面颜色、内容已发布或自动化结构检查替代学术审校。
