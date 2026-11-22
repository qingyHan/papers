# 新论文接入记录

## 1. 论文身份

- Paper ID：`storage-to-experience-acl.2069`
- 原始标题：From Storage to Experience: A Survey on the Evolution of LLM Agent Memory Mechanisms
- 中文标题：从存储到经验：大语言模型智能体记忆机制的演化综述
- 作者：Jinghao Luo、Yuchen Tian、Chuxue Cao、Ziyang Luo、Hongzhan Lin、Kaixin Li、Chuyi Kong、Ruichao Yang、Jing Ma
- 作者机构：华南师范大学；香港浸会大学；香港科技大学；新加坡国立大学；北京科技大学
- 来源：Findings of the Association for Computational Linguistics: ACL 2026
- 论文编号 / DOI：2026.findings-acl.2069。DOI 10.18653/v1/2026.findings-acl.2069 不印在锁定 PDF 上，只作为外部著录，不充当正文证据。
- 版本：ACL 2026 Findings 相机稿（PDF 生成时间 2026-06-09）
- 发布日期：会议日期 July 2–7, 2026（以 PDF 页眉为准）
- PDF 页数：31
- 原始 PDF 文件名：`From Storage to Experience-acl.2069.pdf`
- 档案路径：`papers/storage-to-experience-acl.2069/`

## 2. 任务范围

- 完整双语翻译：是
- 深度论文解读：是
- 输出格式：HTML + JSON blocks
- 是否抽取原始 Figure / Table：是。Figure 1–4 从锁定 PDF 裁切；Table 1–2 重建为 HTML
- 指定术语或格式要求：遵循仓库翻译与解读规范
- 明确不做的工作：不改写 `papers_pdf_original/`；不把 arXiv:2605.06716 预印本混入正文；不复现综述所引用的第三方实验

## 3. 原文解析

- 章节结构：1–7 节正文，Limitations，Acknowledgment，References，附录 A–D
- 双栏 / 单栏：ACL 双栏
- 公式密度与特殊格式：正文编号公式 (1)–(6)；摘要框 “Summary & Ideas”
- Figure 数量：4
- Table 数量：2（Table 2 跨第 30–31 页）
- 算法 / 伪代码：无独立算法环境
- 附录范围：A 概述，B 演化路径细节，C 多模态记忆，D 数据集
- 参考文献范围：第 9–20 页，248 条
- OCR 或解析风险：双栏断词、公式上下标、图内标签、Table 2 阶段标签居中
- 版本差异或原文异常：arXiv:2605.06716（2026-05-07）是更早预印本，不是本档案证据源。部分参考文献在 PDF 中未给出 venue。

## 4. 术语与覆盖

- 术语表路径：`drafts/glossary.md`
- 覆盖清单路径：翻译 blocks 与 `translation/QA_REPORT.md`
- Block ID 规则：正文 `c####`，参考文献 `ref-###`，表格 `table-00N`
- 需特别保真的 Prompt / 代码 / 公式：公式 (1)–(6)；阶段名 Storage / Reflection / Experience

## 5. 交付文件

- 原始 PDF：`source/original.pdf`
- metadata：`metadata.json`
- 论文 README：`README.md`
- 翻译页面：`translation/index.html`
- 翻译 blocks：`translation/blocks/`
- 解读页面：`analysis/index.html`
- 原始图表资源：`assets/figures/`
- 质量审查报告：`qa.html` 与 `translation/QA_REPORT.md`

## 6. 验收记录

- [x] PDF 版本与页数核实（见 `drafts/stage-01-intake-review.md`）
- [x] 章节与内容覆盖核实（阶段 2；部分双栏段落被合并，见翻译复核）
- [x] 原文与译文逐块对应
- [x] 术语统一
- [x] 公式、数字、单位、表格核对
- [x] Figure 与图注核对（图面裁切）
- [x] 附录核对（本文没有独立 Prompt 环境）
- [x] 参考文献核对（248 条；中文题名未做独立签字）
- [x] JSON / HTML / 资源路径检查
- [x] 桌面与窄屏页面检查（2026-11-20）
- [x] README / metadata / 索引状态一致
- [x] Git 提交记录变更范围与真实验证

## 7. 状态

- 翻译状态：`cross_checked`
- 解读状态：`cross_checked`
- 审校范围：尚无独立人工学术签字
- 未解决问题：见质量报告
- 下一位接手者的入口：`README.md` 与 `translation/QA_REPORT.md`
