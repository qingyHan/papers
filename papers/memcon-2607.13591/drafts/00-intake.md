# 新论文接入记录

> 依据 `templates/INTAKE.md` 填写，所有字段均对照 `source/original.pdf`（arXiv:2607.13591v4）与官方 arXiv 页面核实。

## 1. 论文身份

- Paper ID：`memcon-2607.13591`
- 原始标题：Memory as a Controlled Process: Learned Adaptive Memory Management for LLM Agents
- 中文标题：作为受控过程的记忆：面向 LLM 智能体的学习型自适应记忆管理
- 作者：Eric Hanchen Jiang*, Zhi Zhang*, Yuchen Wu, Levina Li, Dong Liu, Xiao Liang, Rui Sun, Yubei Li, Edward Sun, Haozheng Luo, Zhaolu Kang, Aylin Caliskan, Kai-Wei Chang, Ying Nian Wu†
- 作者机构：University of California Los Angeles, University of Washington, Northwestern University
- 来源：arXiv (`cs.CL`, `cs.AI`)
- 论文编号 / DOI：`arXiv:2607.13591` / `https://doi.org/10.48550/arXiv.2607.13591`
- 版本：`v4`（v1 提交于 2026-07-15，v4 修订于 2026-12-07）
- 发布日期：2026-12-07（v4）
- PDF 页数：32 页
- 原始 PDF 文件名：`2607.13591.pdf`（归档为 `source/original.pdf`，1,635,080 字节，SHA-256: `7c69fb8b5120362ab390e7bcf22f864d4dbf63065bed90f13aeee43c0c0d995d`）
- 档案路径：`papers/memcon-2607.13591/`

## 2. 任务范围

- 研究主题 ID / 名称：`memory-complementarity-cost`（记忆互补性与执行成本）
- 本主题阅读优先序：2
- 当前阶段：完整核心档案建档 + 核心正文与关键附录双语初译 + 14 节深度解读报告完成
- 完整双语翻译：部分完成（覆盖前置信息、摘要、§§1–5、核心公式 (1)–(15)、图表 1–2/表 1–3/表 8–10/表 12–13/表 25 及全部 39 条参考文献；附录 A–F 全文逐段翻译待补）
- 深度论文解读：是（14 节强制骨架完整，聚焦零额外 LLM 调用的 UCB 控制器与反向折扣信用分配对 `memory-complementarity-cost` 主题的启示）
- 输出格式：HTML（复用 `_shared/` 与 `templates/`）+ 结构化 JSON blocks
- 是否抽取原始 Figure / Table：是（从官方 arXiv HTML v4 获取 Figure 1 `memcon_main.png` 与 Figure 2 `case_study.png` 原图及校验哈希；关键表格结构化重建）
- 指定术语或格式要求：公式统一使用 MathJax LaTeX `\tag{...}`，公式块内不含中文，双语目录仅显示中文两级标签
- 明确不做的工作：不运行实验复现；未执行 Playwright/Chromium 浏览器视觉回归；不修改本档案之外的仓库根目录索引与 `PROJECT_STATUS.md`（交由主仓库合并阶段统一注册）

## 3. 原文解析

- 章节结构：摘要；§1 Introduction；§2 Related Work；§3 Method（3.1 Memory MDP，3.2 Online Policy Learning，3.3 Backend-Agnostic Wrapper and Augmented Operations）；§4 Experiments（4.1 Setup，4.2 Main Results，4.3 Component Analysis and Sensitivity）；§5 Conclusion；References（39 条）；Appendices A–F（pp. 14–32）
- 双栏 / 单栏：单栏（ICLR/arXiv Preprint 版式）
- 公式密度与特殊格式：正文含式 (1)–(7)，附录 C/E 含式 (8)–(15)
- Figure 数量：7 张（Figures 1–7）
- Table 数量：25 张（Tables 1–25，其中 Tables 4–25 位于附录）
- 算法 / 伪代码：以式 (6) UCB 选择与式 (7) 反向折扣更新公式给出，无独立 algorithm 浮动块
- 附录范围：pp. 14–32（A 实验设置、B 各骨干模型完整结果与 Token 成本、C 超参数与实现细节、D 额外实验 D.1–D.11、E 理想化强盗理论分析与适用边界、F Prompt 模板）
- 参考文献范围：pp. 11–13，共 39 条
- OCR 或解析风险：无 OCR 风险，同时取得官方 PDF v4 与官方 LaTeXML HTML v4，版本一致
- 版本差异或原文异常：当前最新为 v4（2026-12-07），较 v3（2026-10-12）新增了部分附录实验与文字修订；本档案严格锁定 v4，不混用 v3 内容

## 4. 术语与覆盖

- 术语表路径：见 `analysis/index.html` 第 14 节
- 覆盖清单路径：见 `translation/QA_REPORT.md`
- Block ID 规则：`sec{n}-p{nn}` / `eq-{n}` / `fig-{n}` / `tab-{n}` / `ref-{nn}`
- 需特别保真的 Prompt / 代码 / 公式：式 (1)–(15) 的符号、上下标与 `\tag{...}`；Table 1/2/3/8/9/10/12/13/25 的原始数值精度

## 5. 交付文件

- 原始 PDF：`source/original.pdf`
- metadata：`metadata.json`
- 论文 README：`README.md`
- 翻译页面：`translation/index.html`
- 翻译 blocks：`translation/blocks/*.json`（5 个编号 JSON 文件，共 117 块）
- 解读页面：`analysis/index.html`
- 原始图表资源：`assets/figures/memcon_main.png`、`assets/figures/case_study.png`、`assets/figures/manifest.json`
- 质量审查报告：`translation/QA_REPORT.md`

## 6. 验收记录

- [x] PDF 版本与页数核实（arXiv:2607.13591v4，32 页，SHA-256 已计算）
- [x] 核心正文（§§1–5）、参考文献（39 条）与关键附录表格/公式覆盖核实
- [x] 原文与译文逐块对应（已生成 117 块 JSON）
- [x] 术语统一
- [x] 公式、数字、单位、核心表格对照 HTML v4 与 PDF v4 核对
- [x] Figure 1–2 与图注核对（含 SHA-256 与像素尺寸）
- [ ] 附录 A–F 全文逐段翻译（待补）
- [x] 参考文献 39 条核对
- [x] `tools/validate_delivery.py` 结构/JSON/链接检查（注：根索引注册项提示待主仓合并）
- [ ] Chromium 桌面与窄屏浏览器验收（本沙盒未运行）
- [ ] 独立人工学术审校签字

## 7. 状态

- 翻译状态：`translated_draft`（`in_progress`，117 块覆盖正文与关键附录）
- 解读状态：`complete`（`cross_checked`，14 节强制骨架完整）
- 审校范围：机器校验与对照 arXiv v4 原文交叉核验完成，待独立人工学术签字
- 未解决问题：附录 A–F 全文逐段翻译待补；Figures 3–7 为 PDF 矢量图，尚未单独裁切导出 PNG；Chromium 浏览器测试待在有 Playwright 的环境执行
- 下一位接手者的入口：`papers/memcon-2607.13591/README.md`、`translation/QA_REPORT.md`
