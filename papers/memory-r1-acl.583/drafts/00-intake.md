# 论文接入记录：`memory-r1-acl.583`

## 1. 论文身份
- **Paper ID**：`memory-r1-acl.583`
- **原始标题**：Memory-R1: Enhancing Large Language Model Agents to Manage and Utilize Memories via Reinforcement Learning
- **中文标题**：Memory-R1：通过强化学习增强大语言模型智能体的记忆管理与利用能力
- **作者**：Sikuan Yan*, Xiufeng Yang*, Zuchao Huang, Ercong Nie, Zifeng Ding, Zonggen Li, Xiaowen Ma, Jinhe Bi, Kristian Kersting, Jeff Z. Pan, Hinrich Schuetze, Volker Tresp, Yunpu Ma†
- **机构**：LMU Munich、MCML、TU Munich、University of Cambridge、HKU、TU Darmstadt、University of Edinburgh
- **来源与编号**：ACL 2026 Long Papers (`2026.acl-long.583`, DOI: `10.18653/v1/2026.acl-long.583`, pp. 12805–12825)
- **发布日期**：2026-07（July 2-7, 2026）
- **PDF 页数**：21 页（正文 9 页 + 参考文献 2.1 页 + 附录 A–G 10 页）
- **原始 PDF 文件名**：`Memory-R1-2026.acl-long.583.pdf`（3,697,363 bytes / 3.53 MB）
- **档案路径**：`papers/memory-r1-acl.583/`

## 2. 任务范围
- **完整双语翻译**：是（覆盖全部 21 页、5 个分块文件、161 个内容块）
- **深度论文解读**：是（14 节标准骨架，严格四层分离）
- **原始 Figure/Table 抽取**：是（10 张可视化插图经 PyMuPDF 240 DPI 精确裁切入库；5 张数据表忠实重建为 HTML/JSON 结构化表格；图 9–12 提示词框以双语 prompt 块呈现）
- **明确不做的工作**：本次不执行实际 GPU 实验复现（`benchmark_reproduction: not_run`），不替代独立人工学术签字（`pending_independent_signoff`）。

## 3. 原文解析
- **版式**：ACL 双栏排版（第 6、19 页含跨栏宽表，第 15–18 页含整页提示词框）
- **公式数量**：6 个编号公式（Eq. 1–4 位于第 4 页，Eq. 5–6 位于第 5 页），全部以标准 MathJax AMS `\tag{n}` 排版
- **Figure 数量**：14 个编号图（其中 Figures 1–8、13–14 为嵌入式图形；Figures 9–12 为附录 C 提示词文本框）
- **Table 数量**：5 张（Table 1 第 6 页、Table 2 第 8 页、Tables 3–5 第 19 页）
- **算法/伪代码**：5 个（Algorithm 1 第 14 页、Algorithm 2 第 16 页、Algorithms 3–5 第 20 页）
- **参考文献**：40 条（pp. 9–11）
- **原文异常/内部不一致（已核验记录）**：
  1. Introduction (p. 2) 称相对增幅 28%/34%/30% 对比 Mem0，但 Section 4.2 (p. 6) 与 Table 1 实际计算显示该比例为对比 MemoryOS（45.02/35.04-1=28.5%）。
  2. Appendix B.2 正文 (p. 14) 写临时记忆库使用前 24 轮（preceding 24 turns），而同页 Algorithm 1 第 5 行写为前 50 轮（previous 50 turns）。
  3. Section 4.1 (p. 5) 称 LoCoMo 对话约 600 轮 / 26k tokens，而 Appendix B.1 (p. 13) 称平均 300 轮 / 9k tokens。
  4. Appendix E (p. 16) 原文标题拼写为 `Alogirthm`，Algorithm 5 第 14 行 UPDATE 写为 `M <- M U M_tmp`（未写出差集 `\ M_ret`）。

## 4. 术语与覆盖
- 术语表与分块清单：`drafts/03-glossary-and-block-plan.md`
- Block ID 规则：`fm-*`、`s1-*`..`s5-*`、`eq-1`..`eq-6`、`fig-*`、`tab-1`..`tab-5`、`ref-01`..`ref-40`、`app-*`、`alg-*`

## 5. 交付文件
- `source/original.pdf`、`metadata.json`、`README.md`、`drafts/00-intake.md`、`drafts/03-glossary-and-block-plan.md`
- `assets/figures/figure-{1..8,13,14}.png` + `assets/figures/manifest.json`
- `translation/index.html`、`translation/README.md`、`translation/QA_REPORT.md`、`translation/blocks/01..05.json`
- `analysis/index.html`
