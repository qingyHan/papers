# 新论文接入记录

## 1. 论文身份

- Paper ID：`xmemory-2602.02007`
- 原始标题：Beyond RAG for Agent Memory: Retrieval by Decoupling and Aggregation
- 中文标题：超越 RAG 的智能体记忆：通过解耦与聚合实现检索
- 作者：Zhanghao Hu, Qinglin Zhu, Runcong Zhao, Di Liang, Hanqi Yan, Yulan He, Lin Gui
- 作者机构：King’s College London；Tencent, Yuanbao Team
- 来源（arXiv / 会议 / 期刊 / 其他）：arXiv preprint (`cs.CL`, `cs.AI`)；官方 GitHub 仓库标注已被 NeurIPS 2026 接收
- 论文编号 / DOI：`arXiv:2602.02007` / `https://doi.org/10.48550/arXiv.2602.02007`
- 版本：`v4`（v1: 2026-02-02, v2: 2026-02-25, v3: 2026-04-11, v4: 2026-05-12）
- 发布日期：2026-05-12（v4 修订日期）
- PDF 页数：26 页（正文 pp.1–10，参考文献 pp.10–12，附录 pp.13–26）
- 原始 PDF 文件名：`2602.02007.pdf`（归档为 `source/original.pdf`，2,141,574 bytes，SHA-256：`dab7e73744bbf87bb27ba8b53258270775767057c759d623086e5ffbd6d44180`）
- 档案路径：`papers/xmemory-2602.02007/`

## 2. 任务范围

- 研究主题 ID / 名称：`memory-complementarity-cost`（记忆互补性与执行成本）
- 本主题阅读优先序：待首页索引统一排定
- 当前阶段：正文与核心表双语初译（94 块）+ 14 节深度解读交叉核验完成；附录 A–D/F–G、原图裁切与 Chromium 验收待补
- 完整双语翻译：部分完成（正文 §1–§6、附录 E 局限性、Table 1/2/3/5/8/10、Eq. (1)–(5)、全部 26 条参考文献）
- 深度论文解读：是（14 节完整骨架，含与互补感知捆绑驱逐的专题对比）
- 输出格式：HTML + 结构化 JSON blocks
- 是否抽取原始 Figure / Table：Table 1/2/3/5/8/10 已按官方 HTML v4 忠实重建为单表；Figure 原图尚未从 PDF 裁切（未伪造替代图）
- 指定术语或格式要求：严格遵循 `docs/TRANSLATION.md` 与 `docs/ANALYSIS.md`
- 明确不做的工作：不运行实验复现，不伪造未执行的 Chromium 浏览器验收，不虚构人工审校签字

## 3. 原文解析

- 章节结构：§1 Introduction、§2 Related Work、§3 Method（3.1–3.2）、§4 Experiments（4.1–4.2）、§5 Analysis（5.1–5.3）、§6 Conclusion、References（26 条）、Appendix A–G
- 双栏 / 单栏：NeurIPS 风格单栏正文（26 页）
- 公式密度与特殊格式：主文 5 个核心编号公式 Eq. (1)–(5)；附录 C.2 含 Fano 不等式推导公式 Eq. (6)–(9)
- Figure 数量：7 张（Figure 1–7）
- Table 数量：10 个主要与附录数据表（Table 1–10；另有 6 个 LaTeXML 排版表）
- 算法 / 伪代码：附录 A.4 含完整流水线伪代码（本轮待补翻译）
- 附录范围：pp.13–26（A 方法细节、B 实现设置、C 扩展实验与理论、D 案例分析、E 局限性、F 社会影响、G 提示词设计）
- 参考文献范围：pp.10–12（共 26 条，已全部提取至 `04-conclusion-limitations-references.json`）
- OCR 或解析风险：无 OCR 风险；英文原文与 LaTeX 均直接提取自官方 `https://arxiv.org/html/2602.02007v4`，并与下载的 26 页 PDF 页码范围对齐
- 版本差异或原文异常：arXiv v1（2026-02-02）与 v4（2026-05-12）结构有较大幅度重写（如 v4 强调 "decoupling before aggregation" 与 "groups / memory components" 术语）；本档案统一锁定 v4

## 4. 术语与覆盖

- 术语表路径：见 `analysis/index.html` 第 14 节
- 覆盖清单路径：见 `translation/QA_REPORT.md`
- Block ID 规则：`title`、`authors`、`pub-note`、`abstract-h`、`abstract-p`、`sec-X-b-NNN`、`sec-3-eq-N`、`table-N`、`app-e-b-NNN`、`ref-NNN`
- 需特别保真的 Prompt / 代码 / 公式：Eq. (1)–(5) 已完整保留 LaTeX 并附 `\tag{1}`–`\tag{5}`；Appendix G 的 Prompt 尚未纳入本轮翻译

## 5. 交付文件

- 原始 PDF：`source/original.pdf`
- metadata：`metadata.json`
- 论文 README：`README.md`
- 翻译页面：`translation/index.html`
- 翻译 blocks：`translation/blocks/01-frontmatter.json`、`02-related-and-method.json`、`03-experiments-and-analysis.json`、`04-conclusion-limitations-references.json`
- 解读页面：`analysis/index.html`
- 原始图表资源：暂未裁切 Figure 原图（无虚构链接）
- 质量审查报告：`translation/QA_REPORT.md`

## 6. 验收记录

- [x] PDF 版本与页数核实（26 页，SHA-256 已校验）
- [ ] 全文附录与全部图表完整覆盖（本轮完成正文 §1–§6 + 附录 E + 核心表 + 全部参考文献）
- [x] 已纳入块的原文与译文逐块对应（94 块）
- [x] 核心术语统一
- [x] 核心公式 Eq. (1)–(5) 与 Table 1/2/3/5/8/10 数值对照官方 HTML v4
- [ ] Figure 原图裁切与图注核对（待补）
- [ ] 附录 A–D/F–G 与 Prompt 核对（待补）
- [x] 参考文献 26 条完整提取
- [x] `tools/validate_delivery.py` 校验（见最终报告）
- [ ] 桌面与窄屏 Playwright/Chromium 验收（未运行）
- [ ] 仓库根目录 `index.html` / `PROJECT_STATUS.md` 同步（待合并至主仓库时统一更新）
- [ ] Git 提交（未要求提交到远端）

## 7. 状态

- 翻译状态：`translated_draft`（`in_progress`，94 块）
- 解读状态：`complete`（`cross_checked`，14 节）
- 审校范围：机器提取与结构交叉核对；未进行独立人工学术签字
- 未解决问题：附录 A–D/F–G 全文翻译、Figure 1–7 原图裁切、Chromium 桌面/窄屏回归测试
- 下一位接手者的入口：`translation/QA_REPORT.md` 与 `analysis/index.html`
