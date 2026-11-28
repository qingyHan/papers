# JitMem 论文档案

- Paper ID：`jitmem-2609.27334`
- Title：Just-in-Time Memory: Learning to Curate Task-Adaptive Memory for LLM Agents
- 中文题名：即时记忆：为 LLM 智能体学习整理任务自适应记忆
- arXiv：2609.27334v1（2026-09-23，preprint，Salesforce AI Research）
- 原始 PDF：`source/original.pdf`
- 深度解读：`analysis/index.html`
- 完整双语翻译：`translation/index.html`
- 翻译数据：`translation/blocks/`
- 翻译审校报告：`translation/QA_REPORT.md`
- 解读证据核验：`analysis/QA_REPORT.md`
- 原始 Figure 1–6：`assets/figures/`

## 统一交付入口

- 原始 PDF：[`source/original.pdf`](source/original.pdf)
- 完整双语翻译：[`translation/index.html`](translation/index.html)
- 深度解读报告：[`analysis/index.html`](analysis/index.html)
- 质量审查报告：[`translation/QA_REPORT.md`](translation/QA_REPORT.md)

## 覆盖范围

翻译覆盖 PDF 第 1–25 页：摘要、正文第 1–5 节、Table 1–9、Figure 1–6、37 条参考文献、Appendix A 的 9 个提示词与全部超参数、Appendix B 的附加结果、示例载荷与训练曲线。全文共 114 个结构化内容块，均记录稳定 ID 与 PDF 页码。

## 术语约定

| English | 统一译法 |
|---|---|
| write-time curation | 写入时整理 |
| read-time curation | 读取时整理 |
| curator | 整理器 |
| payload | 载荷 |
| memory bank | 记忆库 |
| trajectory | 轨迹 |
| executor | 执行器 |
| credit assignment | 信用分配 |
| task-adaptive | 任务自适应 |
| staged bank refresh | 分阶段记忆库刷新 |
| warm-starting | 预热 |
| LLM-as-judge | LLM 评审器 |

## 已知边界

- 参考文献保留原始书目信息，中文侧不逐条改写题名；书目以整幅编号列表呈现，不再中英两列重复。
- 原文以小型大写排版系统名（JITMEM、SKILLOS 等）时，译文与页面统一写作 JitMem、SkillOS 等既有专名，属排印规范化，不改变指称。
- 未复现论文实验，未运行作者代码；官方代码仓库未在 PDF 中给出。
- 独立人工学术审校尚未进行。

## 统一交付状态

- 原文身份与版本：已核验。
- 深度解读：全文报告完成（cross_checked）。
- 双语翻译：114/114 内容块原文核验完成（cross_checked）。
- 独立人工学术审校：待独立学术签字。
- Chromium 桌面／窄屏验收：已通过（2026-11-27）。
- 实验复现：not_run。

## 统一工作流状态（schema v2）

| 阶段 | 当前状态 |
|---|---|
| 原文身份与版本 | `verified` |
| 深度解读 | `complete / cross_checked` |
| 双语翻译 | `complete / cross_checked / 114 of 114 blocks` |
| 独立人工学术审校 | `pending_independent_signoff` |
| Chromium 桌面／窄屏验收 | `passed` |
| 实验复现 | `not_run` |

统一定义见 [`docs/DELIVERY.md`](../../docs/DELIVERY.md)。状态只表示已记录并可追溯的工作，不以页面颜色、内容已发布或自动化结构检查替代学术审校。
