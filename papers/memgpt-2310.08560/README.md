# MemGPT 论文档案

- Paper ID：`memgpt-2310.08560`
- Title：MemGPT: Towards LLMs as Operating Systems
- 中文题名：MemGPT：迈向将大语言模型视为操作系统
- arXiv：2310.08560v2（2024-02-12）
- 原始 PDF：`source/original.pdf`
- 深度解读：`analysis/index.html`
- 完整双语翻译：`translation/index.html`
- 翻译数据：`translation/blocks/`
- 翻译审校报告：`translation/QA_REPORT.md`
- 解读证据核验：`analysis/QA_REPORT.md`
- 原始 Figure 1–8：`assets/figures/`

## 统一交付入口

- 原始 PDF：[`source/original.pdf`](source/original.pdf)
- 完整双语翻译：[`translation/index.html`](translation/index.html)
- 深度解读报告：[`analysis/index.html`](analysis/index.html)
- 质量审查报告：[`translation/QA_REPORT.md`](translation/QA_REPORT.md)


## 覆盖范围

翻译覆盖摘要、正文第 1–5 节、Table 1–3、Figure 1–8、相关工作、结论、35 条参考文献，以及 Appendix 6.1.1–6.1.6。全文共 131 个结构化内容块，均记录稳定 ID 和 PDF 页码／页码范围。

## 术语约定

| English | 统一译法 |
|---|---|
| context window | 上下文窗口 |
| virtual context management | 虚拟上下文管理 |
| main context | 主上下文 |
| external context | 外部上下文 |
| working context | 工作上下文 |
| FIFO queue | FIFO 队列 |
| queue manager | 队列管理器 |
| function executor | 函数执行器 |
| recall storage | 回忆存储 |
| archival storage | 归档存储 |
| memory pressure | 内存压力 |
| queue eviction | 队列驱逐 |
| paging | 分页调度／分页调入调出 |
| page fault | 缺页 |
| function chaining | 函数链式调用 |
| nested key-value retrieval | 嵌套键值检索 |
| gold answer / response | 标准答案 |
| LLM judge | LLM 评审器 |

## 统一交付状态

- 原文身份与版本：已核验。
- 深度解读：全文报告完成（cross_checked）。
- 双语翻译：131/131 内容块原文核验完成（human_reviewed）。
- 独立人工学术审校：部分完成（仅翻译已审）。
- Chromium 桌面／窄屏验收：已通过（2026-11-19，1440×1000 / 375×812）。
- 实验复现：不将翻译人工审校状态扩展为实验复现完成。


## 预览

在仓库根目录运行 `python -m http.server 8000`，访问：

- 双语翻译：`http://localhost:8000/papers/memgpt-2310.08560/translation/`
- 深度解读：`http://localhost:8000/papers/memgpt-2310.08560/analysis/`

翻译和解读共用论文级原始 PDF 与图表资源；原始 PDF 是所有翻译和解读的首要证据源。

## 统一工作流状态（schema v2）

| 阶段 | 当前状态 |
|---|---|
| 原文身份与版本 | `verified` |
| 深度解读 | `complete / cross_checked` |
| 双语翻译 | `complete / human_reviewed / 131 of 131 blocks` |
| 独立人工学术审校 | `partially_completed (translation only)` |
| Chromium 桌面／窄屏验收 | `passed` |
| 实验复现 | `not_run` |

统一定义见 [`docs/DELIVERY.md`](../../docs/DELIVERY.md)。状态只表示已记录并可追溯的工作，不以页面颜色、内容已发布或自动化结构检查替代学术审校。
