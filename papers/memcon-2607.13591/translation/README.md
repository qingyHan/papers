# MemCon 双语翻译说明

基于锁定的 `source/original.pdf`（arXiv:2607.13591v4，2026-12-07，32 页）及同版官方 LaTeXML HTML v4 构建。

当前已生成 **8 个编号 JSON 文件、共 242 个结构化内容块**，覆盖 PDF 全部 32 页：
- `01-frontmatter.json`（15 块）：标题、作者、机构、出版说明、摘要、§1 引言与 Figure 1
- `02-related-work-and-method.json`（30 块）：§2 相关工作、§3 方法（3.1–3.3）、式 (1)–(7) 与 Figure 2
- `03-experiments-and-conclusion.json`（26 块）：§4 实验（4.1–4.3）、Figures 3–7、Tables 1–3 与 §5 结论
- `04-references.json`（39 块）：参考文献全部 39 条
- `05-appendix-a-b.json`（28 块）：附录 A（A.1–A.4）与附录 B（B.1–B.5，Tables 4–8）
- `06-appendix-c.json`（13 块）：附录 C 超参数与实现细节（式 (8)、Tables 9–10）
- `07-appendix-d.json`（44 块）：附录 D 额外实验（D.1–D.11，Tables 11–25）
- `08-appendix-e-f.json`（47 块）：附录 E 理想化强盗分析（式 (9)–(15)）与附录 F Prompt 模板

复核等级为 `cross_checked`（242/242 块已对照锁定 PDF/HTML v4 核验），独立人工学术签字待完成。

- [双语阅读页](index.html)
- [锁定 PDF](../source/original.pdf)
- [深度解读报告](../analysis/index.html)
- [质量审查报告](QA_REPORT.md)
