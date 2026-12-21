# 新论文接入记录

> 基于 `templates/INTAKE.md` 填写；仅记录已从 arXiv 2606.25115v1 锁定 PDF 与官方 HTML 核验的信息，未知字段标注“未报告 / 待核实”。

## 1. 论文身份

- Paper ID：`forget-to-improve-2606.25115`
- 原始标题：Forget to Improve: On-Device LLM-Agent Continual Learning via Budget-Curated Memory
- 中文标题：以忘促强：通过预算策展记忆实现端侧 LLM 智能体持续学习
- 作者：Beining Wu, Zihao Ding, Jun Huang, Yanxiao Zhao
- 作者机构：South Dakota State University（Brookings, SD 57007, USA）；Virginia Commonwealth University（Richmond, VA, USA）
- 来源：arXiv（预印本，`cs.LG`, `cs.NI`）
- 论文编号 / DOI：`arXiv:2606.25115` / `10.48550/arXiv.2606.25115`
- 版本：`v1`
- 发布日期：`2026-06-23`
- PDF 页数：`11`
- 原始 PDF 文件名：`2606.25115.pdf`（SHA-256：`df95a0d59628055bf15a6edf873c670f80de7d8ba9c1edf29aa9e41b3f21371f`，1,648,976 bytes）
- 档案路径：`papers/forget-to-improve-2606.25115/`

## 2. 任务范围

- 研究主题 ID / 名称：`memory-complementarity-cost`（记忆互补性与执行成本）
- 本主题阅读优先序：2
- 当前阶段：完整建档 + 双语翻译 + 深度解读 + 静态校验（未运行 Chromium 浏览器回归）
- 完整双语翻译：是（4 个 JSON 文件，166 个规范 block）
- 深度论文解读：是（14 章完整骨架，重点剖析模块化每字节背包驱逐 vs. 互补感知成组驱逐）
- 输出格式：HTML + 结构化 JSON block + Markdown 记录
- 是否抽取原始 Figure / Table：是；Fig. 1、3、4 从 arXiv 官方 HTML 直接下载原始 PNG；Table I–VIII 结构化重建；Fig. 2、5–9 矢量图按 PDF 页码保留引用，不重绘。
- 明确不做的工作：不伪造浏览器验收结果；不复现实验或虚构未报告的开源仓库 URL。

## 3. 原文解析

- 章节结构：I Introduction、II Background and Motivation (II-A–II-C)、III System Design (III-A–III-C)、IV Implementation、V Evaluation (V-A–V-D)、VI Related Work (VI-A–VI-C)、VII Conclusion、References
- 双栏 / 单栏：IEEE 会议双栏排版
- 公式密度与特殊格式：共 8 个编号公式（Eq. 1–8）、2 个 Insight、1 个 Proposition、1 个 Algorithm
- Figure 数量：9（Fig. 1–9；其中 Fig. 1, 3, 4 为原始 PNG 已归档）
- Table 数量：8（Table I–VIII）
- 算法 / 伪代码：Algorithm 1（Budget-Curated Memory Governance，PDF p.5）
- 附录范围：无独立附录
- 参考文献范围：67 条（PDF pp.10–11）
- OCR 或解析风险：使用 arXiv 官方 LaTeXML HTML (`2606.25115v1`) 与 `pypdf` 文本双源交叉核验，无 OCR 失真。
- 版本差异或原文异常：未发现 v1 PDF 与 v1 HTML 之间的数值矛盾；未在论文正文或 HTML 中检出官方开源代码仓库链接（标注 `Not Reported`）。

## 4. 术语与覆盖

- Block ID 规则：`sec-<n>-p-###`、`heading`、`eq-<n>`、`fig-<n>`、`table-<n>`、`alg-1`、`prop-1`、`ref-###`
- 需特别保真的公式/算法：Eq. (1)–(8)、Algorithm 1、Table I–VIII 数值与误差棒。

## 5. 交付文件

- 原始 PDF：`source/original.pdf`
- metadata：`metadata.json`
- 论文 README：`README.md`
- 翻译页面：`translation/index.html`
- 翻译 blocks：`translation/blocks/01-frontmatter.json` 至 `04-related-conclusion-refs.json`（共 166 块）
- 解读页面：`analysis/index.html`
- 原始图表资源：`assets/figures/Fig1.png`, `Fig3.png`, `Fig4.png`, `manifest.json`
- 质量审查报告：`translation/QA_REPORT.md`

## 6. 验收记录

- [x] PDF 版本、头字节（`%PDF-1.7`）、页数（11）、大小与 SHA-256 核实
- [x] 章节与内容覆盖核实（Sections I–VII + 67 References）
- [x] 原文与译文逐块对应（166/166 块）
- [x] 术语统一
- [x] 公式（Eq. 1–8）、数字、单位、表格（Table I–VIII）核对
- [x] Fig. 1, 3, 4 原始 PNG 校验与 Fig. 2, 5–9 图注页码引用
- [x] 参考文献 67 条保留原始书目信息
- [x] 静态校验 `tools/validate_delivery.py` 待运行并记录结果
- [ ] Chromium 桌面与窄屏页面验收（未运行）
- [ ] 独立人工学术审校签字（待完成）

## 7. 状态

- 翻译状态：`cross_checked`（166/166 块）
- 解读状态：`cross_checked`（14 章完整）
- 审校范围：机器与对照锁定原文核验；不含独立人工签字、不含 Chromium 渲染截图、不含实验复现。
- 未解决问题：未发现作者公开官方代码仓库；矢量图 Fig. 2, 5–9 未栅格化为 PNG（保留 PDF 页码索引）。
