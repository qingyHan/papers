# 质量审查报告：`memory-r1-acl.583`

## 1. 核验范围与真实状态
- **锁定 PDF 核验**：`source/original.pdf` 共 21 页，3,697,363 bytes，SHA-256 `35f4f543501f2e2d1c8cc95503bae81a31b87c550e84c8977380b5ad3985a80e`（已核验）。
- **结构与数据覆盖**：5 个 JSON 文件共 161 个唯一 ID 内容块，100% 附带 `pdf_page` 页码溯源；6 个编号公式全部采用 MathJax AMS `\tag{n}` 语法；10 张可视化插图均从锁定 PDF 240 DPI 无损裁切并写入 `assets/figures/manifest.json`（含 SHA-256 与像素尺寸）；5 张数据表与 40 条参考文献全部核对入库。
- **状态边界**：
  - `translation.review_level`: `cross_checked`（已完成对照锁定 PDF 的机器/交叉核验）
  - `analysis.evidence_review`: `cross_checked`
  - `human_academic_review`: `pending_independent_signoff`（尚待独立人工学术签字）
  - `browser_acceptance`: `not_run`（待合入仓库后由 `.github/workflows/ci.yml` 运行 Playwright 验收）
  - `benchmark_reproduction`: `not_run`

## 2. 交叉核验发现的原文内部差异（忠实保留并在解读中标明）
1. **相对增幅基线对象不一致（p. 2 vs. p. 6）**：Introduction 第 2 页写“over the most competitive baseline, Mem0... relative improvements of 28% in F1, 34% in BLEU-1, and 30% in LLM-as-a-Judge”；但 Section 4.2 第 6 页及 Table 1 实算表明，28.5% / 34.0% / 30.2% 实为相对 **MemoryOS**（45.02/35.04−1 = 28.48%，37.51/27.99−1 = 34.01%，62.74/48.20−1 = 30.17%），相对 Mem0 的增幅更高（+48.0% / +68.8% / +37.3%）。
2. **临时记忆库窗口轮数不一致（p. 14）**：Appendix B.2 正文写“preceding **24** turns”，而同页 Algorithm 1 第 5 行写“previous **50** turns”。
3. **LoCoMo 规模统计口径差异（p. 5 vs. p. 13）**：Section 4.1 写“about 600 turns, 26k tokens”，Appendix B.1 写“averaging 300 turns and 9k tokens”。
4. **附录 E 标题与伪代码笔误（p. 16, p. 20）**：Appendix E 标题原文为 `Alogirthm`；Algorithm 5 第 14 行 UPDATE 操作写为 `M ← M ∪ Mtmp`，未像 Algorithm 3 第 13 行那样写出 `M \ Mold`。
