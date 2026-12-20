# xMemory 双语翻译目录说明

本目录包含 **xMemory**（arXiv:2602.02007v4，26 页）的完整双语逐段对照翻译与质量记录。

## 文件组成

- `index.html`：双语阅读器页面，复用仓库 `_shared/` 公共样式与脚本，加载 5 个 JSON 分块文件并渲染 Figure 1–7 原图。
- `QA_REPORT.md`：覆盖范围、原图清单、原文异常记录、核验结果与已知边界。
- `blocks/01-frontmatter.json`：论文标题、作者、摘要、§1 Introduction 与 Figure 1（12 块）。
- `blocks/02-related-and-method.json`：§2 Related Work、§3 Method（含 Eq. (1)–(5)）与 Figure 2（28 块）。
- `blocks/03-experiments-and-analysis.json`：§4 Experiments、§5 Analysis、Figure 3–6 与 Table 1/2/3/5/8/10（30 块）。
- `blocks/04-conclusion-limitations-references.json`：§6 Conclusion、Appendix E Limitations 与全部 26 条参考文献（30 块）。
- `blocks/05-appendices.json`：Appendix A（含 Eq. \(k^\star\) 与 Algorithm 1）、Appendix B（含 Table 4）、Appendix C（含 Fano 推导 Eq. (6)–(9) 与 Table 6/7/9）、Appendix D（含 Figure 7）、Appendix F 与 Appendix G（全部 6 个 Prompt）（94 块）。

合计：**194 个内容块**（14 个公式、7 张原图、10 张数据表、26 条参考文献、全部 7 个附录 A–G）。当前机器状态为 `complete` / `cross_checked`，待独立人工学术签字；Chromium 验收与实验复现尚未运行。
