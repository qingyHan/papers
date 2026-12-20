# 新论文接入记录

> 基于 `templates/INTAKE.md` 填写，仅记录从锁定 PDF 与官方 arXiv v2 页面核实的事实。

## 1. 论文身份

- Paper ID：`zero-mem-2607.29377`
- 原始标题：Zero-Mem: Zero-Token Memory Operations for LLM Agents
- 中文标题：Zero-Mem：面向 LLM 智能体的零 Token 记忆操作
- 作者：Yilin Xiao, Zhehan Zhu, Yujing Zhang, Jin Chen, Zijin Hong, Luyao Zhuang, Qinggang Zhang, Shengyuan Chen, Xiaocao Ouyang, Lingfei Ren, Xiao Huang
- 作者机构：The Hong Kong Polytechnic University (Hong Kong SAR)；School of Computing and Artificial Intelligence, Southwestern University of Finance and Economics；School of Artificial Intelligence, Jilin University
- 来源：arXiv Preprint (`cs.CL`)
- 论文编号 / DOI：`arXiv:2607.29377`（`10.48550/arXiv.2607.29377`）
- 版本：`v2`（v1 提交 2026-07-31；v2 修订 2026-11-30）
- 发布日期：2026-11-30（v2）
- PDF 页数：9 页（Letter, 612 × 792 pts）
- 原始 PDF 文件名：`source/original.pdf`（739,307 字节，SHA-256: `58bc02aa7cccfe59a0b21704b49dd20605f51a330989c001462f043de25c88f7`）
- 档案路径：`papers/zero-mem-2607.29377/`

## 2. 任务范围

- 研究主题 ID / 名称：`memory-complementarity-cost`（记忆互补性与执行成本）
- 本主题阅读优先序：3
- 当前阶段：建档、原文锁存、图面裁切、全文双语翻译与 14 章深度解读均已完成（`cross_checked`）；独立人工学术审校待签字；浏览器回归验收与实验复现未运行。
- 完整双语翻译：是（115 块，覆盖 PDF 第 1–9 页）
- 深度论文解读：是（14 章完整骨架）
- 输出格式：HTML + 结构化 JSON blocks
- 是否抽取原始 Figure / Table：是（Figure 1–4 从 PDF 150 DPI 渲染图裁切为 PNG；Table 1–3 按原表结构与英文列名忠实重建 HTML 表格）
- 明确不做的工作：未运行基准评测复现；未运行 Playwright/Chromium 浏览器回归验收；未修改仓库根 `index.html` 与 `PROJECT_STATUS.md`（由集成阶段统一登记）。

## 3. 原文解析

- 章节结构：6 个主章节（§§1–6）+ 参考文献（30 条），无附录
- 双栏 / 单栏：双栏 ACL 风格排版
- 公式密度与特殊格式：16 个编号显示公式（Eq. 1–16），均使用 MathJax LaTeX 与 `\tag{...}` 排版
- Figure 数量：4（Figure 1 位于 p.1，Figure 2 位于 p.3，Figure 3–4 位于 p.7）
- Table 数量：3（Table 1 位于 p.5，Table 2–3 位于 p.6）
- 算法 / 伪代码：无独立 Algorithm 伪代码块
- 附录范围：9 页 v2 PDF 无附录（但 §5 Experimental Setup 正文仍提及“Additional baseline descriptions are provided in the Appendix.”）
- 参考文献范围：PDF 第 8–9 页，共 30 条
- 版本差异或原文异常：
  1. arXiv v1 提交于 2026-07-31，v2 修订于 2026-11-30；锁定 PDF 边栏标注 `arXiv:2607.29377v2 [cs.CL] 30 Nov 2026`。
  2. §5 Baselines 末尾提到 “Additional baseline descriptions are provided in the Appendix.”，但 9 页 PDF 未附 Appendix。
  3. Table 2 效率对比中的相对降低/提升（`10.0% ↑`, `11.5% ↑`, `57.6% ↓`）以不同基线为基准（质量指标对 GAM，开销指标对 LightMem）。

## 4. 术语与覆盖

- Block ID 规则：`title`/`authors`/`correspondence`/`publication-note`/`abs-p-001`、`sec-{s}-p-{nnn}`、`sec-{s}-li-{nnn}`、`sec-{s}-{ss}-h`、`eq-{n}`、`fig-{n}`、`tbl-{n}`、`ref-{nnn}`
- 需特别保真的公式：Eq. (1)–(16) 全量使用官方 arXiv HTML v2 `alttext` LaTeX 并对照 PDF 排版核验。

## 5. 交付文件

- 原始 PDF：`source/original.pdf`
- metadata：`metadata.json`
- 论文 README：`README.md`
- 翻译页面：`translation/index.html`
- 翻译 blocks：`translation/blocks/01-frontmatter-intro-prelim.json`、`02-method.json`、`03-experiment-conclusion.json`、`04-references.json`
- 解读页面：`analysis/index.html`
- 原始图表资源：`assets/figures/fig1-regimes.png`、`fig2-overview.png`、`fig3-ablation.png`、`fig4-budget.png`、`manifest.json`
- 质量审查报告：`translation/QA_REPORT.md`

## 6. 验收记录

- [x] PDF 版本与页数核实（arXiv:2607.29377v2，9 页，SHA-256 校验）
- [x] 章节与内容覆盖核实（§§1–6、Figure 1–4、Table 1–3、Eq. 1–16、Refs 1–30）
- [x] 原文与译文逐块对应（115/115 块）
- [x] 术语统一
- [x] 公式、数字、单位、表格核对
- [x] Figure 与图注核对（不含正式图注于图面之内）
- [x] 参考文献核对（30 条原样保留）
- [x] JSON / HTML / 资源路径检查（`tools/validate_delivery.py`）
- [ ] 桌面与窄屏 Chromium 浏览器验收（本环境未运行）
- [ ] 独立人工学术签字（待完成）
- [ ] 实验复现（未运行）

## 7. 状态

- 翻译状态：`cross_checked`（115/115 块）
- 解读状态：`cross_checked`（14 章完整骨架）
- 审校范围：全文 9 页对照 arXiv v2 PDF 与官方 HTML v2 机器与逻辑核验。
- 未解决问题：需集成阶段在根 `index.html` 与 `PROJECT_STATUS.md` 注册；需独立研究者学术签字与 Chromium 浏览器视觉回归验收。
- 下一位接手者的入口：`README.md`、`translation/QA_REPORT.md`、`metadata.json`。
