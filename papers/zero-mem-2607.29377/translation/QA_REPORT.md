# Zero-Mem 质量审查报告

2026-12-20 完成建档、原文锁存、图表裁切、全文双语翻译（115/115 块）与 14 章深度解读（`cross_checked`）。独立人工学术签字待完成；Chromium 浏览器验收与实验复现未运行。

## 原件与覆盖

锁定 [9 页 PDF](../source/original.pdf)，arXiv `2607.29377v2`（`cs.CL`），v1 提交 2026-07-31，v2 修订 2026-11-30，大小 **739,307 字节**，SHA-256 为 `58bc02aa7cccfe59a0b21704b49dd20605f51a330989c001462f043de25c88f7`。[arXiv v2 页面](https://arxiv.org/abs/2607.29377v2)

| PDF 页码 | 原文范围 | 对应 block 文件与内容 |
|---|---|---|
| 1 | 标题、作者、机构、摘要、§1 引言（部分）、Figure 1 | `01-frontmatter-intro-prelim.json` |
| 2 | §1 引言（续）、§2 相关工作、§3 预备知识（Eq. 1–2）、§4.1 概览 | `01-frontmatter-intro-prelim.json`、`02-method.json` |
| 3 | Figure 2、§4.2 记忆基座（Eq. 3–5） | `01-frontmatter-intro-prelim.json`、`02-method.json` |
| 4 | §4.3 路由（Eq. 6–7）、§4.4 双视图检索（Eq. 8–11）、§4.5 证据闭合（Eq. 12–14） | `02-method.json` |
| 5 | Table 1、§4.6 确定性校准（Eq. 15–16）、§5.1 实验设置 | `02-method.json`、`03-experiment-conclusion.json` |
| 6 | Table 2、Table 3、§5.2 主要结果、§5.3 效率对比 | `02-method.json`、`03-experiment-conclusion.json` |
| 7 | §5.3（续）、Figure 3、§5.4 消融实验、Figure 4、§5.5 检索预算、§6 结论 | `03-experiment-conclusion.json` |
| 8–9 | References（共 30 条） | `04-references.json` |

共核对 **115 个唯一内容块**：16 个显示公式（`eq-1` 至 `eq-16`，全部使用官方 LaTeX 与 `\tag{...}`，公式块内无中文）、4 张裁切原图（`fig1-regimes.png` 至 `fig4-budget.png`，哈希与尺寸记录于 [manifest.json](../assets/figures/manifest.json)）、3 张重建原表（保留原始英文列名与数值精度）、30 条原始参考文献。

## 质量审查与原文异常记录

- **忠实性与术语**：严格区分“零 token 记忆操作（zero-token memory operations）”与“零计算（zero computation）”，全文保留原文关于编码器、NER 与最终问答阅读器单独核算的限定。
- **原文异常 1（缺失附录）**：§5.1 *Baselines*（PDF p. 5）写明 “Additional baseline descriptions are provided in the Appendix.”，但官方 9 页 `arXiv:2607.29377v2` PDF（含 p. 8–9 参考文献）**不包含附录**。翻译中按原文忠实译出并加注说明，解读中明确列为论文未报告/缺失项。
- **原文异常 2（Table 2 基准对象）**：Table 2 的 `Relative Gain/Reduction` 行混用了两个基准方法（F1/BLEU-1 提升 `10.0% ↑`/`11.5% ↑` 相对于 GAM；延迟降低 `57.6% ↓` 相对于 LightMem）。解读报告已明确拆解并注明基准。
- **独立校验**：由 Table 2 总 token 与单查询 token 反推查询总数约为 `1,540` 条（`14,096,246 / 9,153.41 ≈ 1,540.0`），已标为研究者解读。

## 工程验证与未执行项

- **已执行**：`python3 tools/validate_delivery.py --paper zero-mem-2607.29377` 校验（注意：本任务未改动仓库根目录的 `index.html` 与 `PROJECT_STATUS.md`，因此根注册校验项会预期提示待集成登记）。
- **未执行**：Playwright/Chromium 桌面与窄屏浏览器验收未在本环境运行；基准实验复现未运行。
