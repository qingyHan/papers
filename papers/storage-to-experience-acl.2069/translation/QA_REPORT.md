# 从存储到经验 · 质量审查

- 论文：From Storage to Experience: A Survey on the Evolution of LLM Agent Memory Mechanisms
- 锁定原文：Findings of ACL 2026，2026.findings-acl.2069，31 页
- 复核日期：2026-11-20
- 本报告区分结构核验、浏览器验收和独立人工签字。

## 1. 结论

双语块、四张原图、两张表和深度解读已经按锁定 PDF 做完交叉核对，交付状态为 `cross_checked`。这不是独立人工学术签字，也不是实验复现。

- 翻译：`cross_checked`（381/381）。
- 深度解读：`cross_checked`。
- 浏览器验收：2026-11-20 本地 Playwright 通过。视口 1440×1000 与 375×812；翻译页渲染 381 个内容单元，无页面错误、无整页横向溢出。同时通过 `tests/reader_regression.py`、`tests/analysis_layout_regression.py`、`tests/translation_boundaries.py`。
- 实验复现：`not_run`。本文不报告新实验。

## 2. 分阶段复核

| 阶段 | 记录 | 主要发现 | 处理 |
|---|---|---|---|
| 建档 | `drafts/stage-01-intake-review.md` | 起初没有 metadata；DOI 不在 PDF 上 | 补上 schema v2；DOI 标为外部著录 |
| 翻译 | `drafts/stage-02-translation-review.md` | 参考文献开头被截断后重复进入正文 | 删除残缺块；脚注移到作者旁 |
| 图表 | `drafts/stage-03-figure-review.md` | 图注必须留在裁切框外 | 四张图均不含正式图注 |
| 解读 | `drafts/stage-04-analysis-review.md` | 状态曾提前写成已完成 | 与 metadata 对齐，浏览器保持未执行 |

## 3. 覆盖

| 检查项 | 结果 |
|---|---:|
| JSON 文件 | 12 |
| 内容块 | 381 |
| 唯一 ID | 381 |
| 空原文或空译文 | 0 |
| 未覆盖的 PDF 页 | 0 |
| 编号公式 | 6 |
| 图 | 4 |
| 表 | 3 个块（Table 1，以及跨页的 Table 2） |
| 参考文献 | 248 |

## 4. 不能忽略的原文事实

- PDF 文本层写作 `Kim and won Hwang, 2025`，译文不改姓的大小写。
- 若干参考文献没有 venue。档案不补。
- 第 3.1、4.1、4.3、第 6 节和 Limitations 的部分段落在抽取时被合并。句子都在，段落边界比其他六篇粗。
- Table 2 第 31 页上半的五行，按 “Reflection Stage” 标签的位置归入存储组。

## 5. 版本

不使用 arXiv:2605.06716 的句子。作者 GitHub 列表的后续增补也不写进论文结论。
