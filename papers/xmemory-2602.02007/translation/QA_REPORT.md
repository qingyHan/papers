# xMemory 质量审查报告（QA Report）

- 论文：`xmemory-2602.02007`（Beyond RAG for Agent Memory: Retrieval by Decoupling and Aggregation）
- 锁定版本：`arXiv:2602.02007v4 [cs.CL]`（2026-05-12），`source/original.pdf`，26 页，2,141,574 bytes
- SHA-256：`dab7e73744bbf87bb27ba8b53258270775767057c759d623086e5ffbd6d44180`
- 辅助结构化源：`https://arxiv.org/html/2602.02007v4`

## 1. 交付状态（诚实边界）

| 项目 | 机器状态 | 说明 |
|---|---|---|
| 原文身份与版本 | `verified` | PDF 文件头 `%PDF-1.7`、页数（26）、大小与 SHA-256 已实测核验 |
| 深度解读 | `complete` / `cross_checked` | `analysis/index.html` 按 14 节强制骨架撰写，嵌入核心原图并核对表 1–10 与 Fano 界推导 |
| 双语翻译 | `complete` / `cross_checked` | 全文覆盖正文 §1–§6、附录 A–G（含 Algorithm 1 与全部 6 个 Prompt）、Eq. (1)–(9)、Figure 1–7、Table 1–10 与 26 条参考文献（194/194 块） |
| 独立人工学术审校 | `pending_independent_signoff` | 已完成对照锁定 PDF 与官方 HTML v4 的交叉核验，待独立研究者签字 |
| Chromium 桌面／窄屏验收 | `not_run` | 本沙盒未运行 Playwright/Chromium 回归脚本 |
| 实验复现 | `not_run` | 未运行 `HU-xiaobai/xMemory` 或基准评测脚本 |

## 2. 双语块与资源覆盖清单

| JSON 文件 | 覆盖章节 | 块数 | PDF 页码 |
|---|---|---|---|
| `blocks/01-frontmatter.json` | 标题、作者、摘要、§1、Figure 1 | 12 | pp.1–2 |
| `blocks/02-related-and-method.json` | §2、§3（3.1–3.2、Eq. 1–5）、Figure 2 | 28 | pp.2–5 |
| `blocks/03-experiments-and-analysis.json` | §4、§5、Figure 3–6、Table 1/2/3/5/8/10 | 30 | pp.5–9（附表 pp.18–21） |
| `blocks/04-conclusion-limitations-references.json` | §6、Appendix E、References（26 条） | 30 | pp.10–12, pp.22–23 |
| `blocks/05-appendices.json` | Appendix A–D、F–G（含 Algorithm 1、Eq. 6–9、Table 4/6/7/9、Figure 7、6 个 Prompt） | 94 | pp.14–26 |
| **合计** | **14 个公式、7 张原图、10 张表、26 条参考文献、全部 7 个附录** | **194** | **pp.1–26** |

原图清单与裁切坐标/SHA-256 见 `assets/figures/manifest.json`（7 张图均为 `source/original.pdf` 直接高分辨率裁切，排除正式图注，并已逐张目视确认无截断、无过多留白）。

## 3. 原文核验中发现的异常与勘误记录

以下异常均属**原论文自身问题**，本档案严格忠实保留原文并在译文/本报告中说明：

1. **Figure 1 图面拼写**（PDF p.2）：图中左侧标签写为 `Naive Rag`（大小写不一致），正文写作 `Naive RAG`。
2. **Figure 7 图面与文字差异**（PDF p.22）：左上角 `20 January, 2023` 下方有轻微重叠残影 `2023`；图中查询写作 `"When Gina has lost her job at Door Dash?"`，而图注写作 `"When did Gina lose her job at DoorDash?"`。
3. **Appendix C.2.3 笔误**（PDF p.19）：`uniform on {1, ..., k}` 实应为 `uniform on {1, ..., n_k}`；译文已标注原文笔误。
4. **Appendix C.5 标点大小写**（PDF p.21）：逗号后误接大写 `We report`。
5. **Appendix G `Prompt for Boundary Detect`**（PDF p.23）：原文中 `if relevance < 30- Does it involve...` 疑因 LaTeX 未转义百分号 `%` 导致 `%)` 被注释吞掉。
6. **Appendix G `Prompt for group Generation`**（PDF p.25）：保留了 Python 源码 f-string 片段 `f"joined"`。
7. **Appendix G `Prompt for Answer Generation in LOCOMO Dataset`（PDF p.25）**：锁定 PDF 第 25 页底部在 `Ignore the refe` 处被页面裁剪；本档案左栏采用官方 arXiv HTML v4 完整版文本（包含第 8 条及结尾输入占位符）。

## 4. 关键数值精度核对

- LoCoMo（Qwen3-8B，表 1）：`xMemory` Avg BLEU/F1 = `34.48 / 43.98`，Token/query = `4711.29`（vs. `Naive RAG` `27.95 / 36.48`，`8633.28` tok/query；vs. `Nemori` `31.44 / 40.88`，`7754.66` tok/query）。
- 构建成本（Qwen3-8B，表 10）：`421.91k` tokens；仅按 token 数量计算与 `Naive RAG` 的盈亏平衡查询数：`421910 / (8633.28 - 4711.29) = 107.58 ≈ 108` 次查询。
- 回溯性重组（表 8–9）：完整系统动态重分配比率 `44.91%`、`#Groups = 642`、`#Components = 2879`；冻结结构（`w/o merge&split`）为 `0.00%`、`#Groups = 1114`、`F1 = 38.59`。
- 组内上限（表 6 & 附录 C.2.3）：Fano 界 `2^3.529 ≈ 11.5 → 12`，上限 12 时平均每组 `4.48` 个组件，取得最优 `34.48 / 43.98`。
- 公式检查：全部 14 个 `equation` block 的 `latex` 字段均不含任何中文字符；编号公式均附 `\tag{...}`。

## 5. 机器校验

运行 `python3 tools/validate_delivery.py --paper xmemory-2602.02007` 进行校验；按任务约束未修改仓库根目录 `index.html` 与 `PROJECT_STATUS.md`，因此仅预期存在两项根索引注册提示。
