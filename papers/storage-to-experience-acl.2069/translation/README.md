# 从存储到经验 · 完整双语翻译

## 来源锁定

- 原始文件：`../source/original.pdf`
- 论文版本：Findings of ACL 2026，2026.findings-acl.2069
- PDF 页数：31
- PDF SHA-256：`2f4c0b4f7acc5a06a7bf54c051139596251bea6484b7986653590995ea1d2a1e`
- 首要证据源：上述锁定 PDF。arXiv:2605.06716 不参与拼接。

## 覆盖范围

完整覆盖 PDF 第 1–31 页：标题、作者、摘要、脚注、第 1–7 节、局限、致谢、公式 (1)–(6)、Figure 1–4、Table 1–2、248 条参考文献、附录 A–D。

结构化翻译拆分为 12 个 JSON 文件，共 381 个双语内容块。

| 文件 | PDF 页码 | 内容 |
|---|---:|---|
| `01-frontmatter.json` | 1 | 标题、作者、机构、邮箱、脚注、摘要 |
| `02-introduction.json` | 1–2 | 第 1 节、Figure 1 |
| `03-background.json` | 3 | 第 2 节、公式 (1)–(6) |
| `04-drivers.json` | 3–5 | 第 3 节、Figure 2 |
| `05-path.json` | 5–6 | 第 4 节、Table 1 |
| `06-transformative.json` | 6–8 | 第 5 节、Figure 3 |
| `07-future-conclusion.json` | 8–9 | 第 6–7 节、局限、致谢、参考文献标题 |
| `08-appendix-a.json` | 20–21 | 附录 A |
| `09-appendix-b.json` | 21–26 | 附录 B、Figure 4 |
| `10-appendix-c.json` | 26–28 | 附录 C |
| `11-appendix-d.json` | 28–31 | 附录 D、Table 2 |
| `12-references.json` | 9–20 | 248 条参考文献 |

## 阅读方式

打开 `index.html`。页面按英文原文 / 中文译文并排展示。公式由 MathJax 渲染一次，表格在自身容器内横向滚动。

## 状态与审校边界

- 当前状态：`cross_checked`。
- 已执行：版本、页数和作者核对；全页覆盖检查；公式 (1)–(6)；Table 1 的 4 行和 Table 2 的 33 行；Figure 1–4 的裁切；248 条参考文献的书目保留。
- 已执行浏览器检查：2026-11-20，1440×1000 与 375×812，以及仓库三项 Playwright 回归。
- 尚未执行：独立人类学术审校签字、实验复现。
- 已知限制见 `QA_REPORT.md`：若干双栏段落被合并；个别参考文献在 PDF 中没有 venue。

## 图表资源

Figure 1–4 是锁定 PDF 的本地裁切，见 `../assets/figures/README.md`。没有重绘。
