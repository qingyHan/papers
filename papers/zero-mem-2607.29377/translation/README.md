# Zero-Mem 双语翻译说明

本目录包含 **Zero-Mem: Zero-Token Memory Operations for LLM Agents**（arXiv:2607.29377v2，9 页）的完整英文原文—简体中文逐块对照翻译。

## 文件清单

- `index.html`：双语阅读器页面，复用仓库 `_shared/` CSS/JS 资产，宽屏双栏对齐、窄屏堆叠、支持 MathJax 公式渲染与 LaTeX 一键复制。
- `QA_REPORT.md`：质量审查与覆盖报告。
- `blocks/01-frontmatter-intro-prelim.json`：论文信息、摘要、§1 引言（含 Figure 1）、§2 相关工作、§3 预备知识（Eq. 1–2、Figure 2），共 22 块。
- `blocks/02-method.json`：§4 方法（Eq. 3–16、Table 1–2），共 46 块。
- `blocks/03-experiment-conclusion.json`：§5 实验（Table 3、Figure 3–4）与 §6 结论，共 17 块。
- `blocks/04-references.json`：30 条原始参考文献，共 30 块。

**总计：115 个唯一内容块，覆盖锁定 PDF 全部 1–9 页。**

## 阅读与校验

请通过本地 HTTP 服务打开 `index.html`（直接 `file://` 打开时浏览器会阻止 `fetch` 加载 `blocks/*.json`）。
