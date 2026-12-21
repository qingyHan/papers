# 质量审查报告（QA Report）— Forget to Improve (`2606.25115v1`)

## 1. 核验摘要

| 检查维度 | 当前状态 | 核验说明与证据 |
|---|---|---|
| 原文身份与版本 | `verified` | 下载自 `https://arxiv.org/pdf/2606.25115.pdf`，`%PDF-1.7` 头校验通过，11 页，1,648,976 字节，SHA-256：`df95a0d59628055bf15a6edf873c670f80de7d8ba9c1edf29aa9e41b3f21371f`。 |
| 图表资源完整性 | `complete (9/9)` | `Fig1.png`, `Fig3.png`, `Fig4.png` 取自 arXiv 官方 HTML 原始 PNG；`Fig2.png`, `Fig5.png`, `Fig6.png`, `Fig7.png`, `Fig8.png`, `Fig9.png` 从锁定 `source/original.pdf` 按 300 DPI 精准裁切并逐张目视核验（无裁切文字、不含正式图注、保留 `(a)/(b)` 子图标题），已写入 `assets/figures/manifest.json`。 |
| 双语翻译完整性 | `cross_checked` | 4 个编号 JSON 文件共 166 块，经严格精度复核，覆盖标题、作者、摘要、关键词、Sections I–VII、Eq. (1)–(8)、Algorithm 1、Proposition 1、Tables I–VIII、Figs. 1–9 与全部 67 条参考文献。 |
| 深度解读报告 | `cross_checked` | `analysis/index.html` 按 `docs/ANALYSIS.md` 固定 14 章骨架撰写，已嵌入全部 9 张图表中的关键实证图（Fig. 2–9），新增 7.1 端侧成本核算透明度表（Measured vs. Proxy vs. `Not Reported`），强化互补/冗余/干扰三分法批判分析。 |
| 公式与排版契约 | `cross_checked` | 全部 8 个显示公式使用 MathJax LaTeX `\tag{...}`，无旧式 `\tag(...)`；公式块内零中文字符；目录为纯中文两级结构。 |
| 独立人工学术审校 | `pending_independent_signoff` | 尚未经独立人类研究者签字复核。 |
| Chromium 桌面／窄屏验收 | `not_run` | 本归档环境未执行 Playwright / Chromium 实测，诚实标注为 `not_run`。 |
| 实验复现 | `not_run` | 作者未在论文或 HTML 中披露可核验的官方开源代码仓库 URL；未运行 Jetson 或基准复现。 |

## 2. 本轮严格复核修正记录

1. **补齐全部 6 张矢量图（300 DPI 裁切）**：`Fig2.png` (1068×472, p.3)、`Fig5.png` (1068×463, p.7)、`Fig6.png` (1068×475, p.8)、`Fig7.png` (1068×475, p.8)、`Fig8.png` (1068×476, p.8)、`Fig9.png` (1068×475, p.9)，已由 `paragraph` 占位升级为规范 `kind: "figure"` 块并接入 `analysis/index.html`。
2. **修正 `sec-5-4-p-001` Thor 节点精确数值**：由原先简写 `62.x 级别` 精确核定为锁定 PDF p.9 原值——能耗 `27.0 → 16.1 J`、常驻内存 `62.0 → 24.0 MB`、上行 `118 → 47 B/决策`，并补全“决策延迟保持不变”与 Qwen2.5-7B 保持 0.38–0.64 倍比例的完整陈述。
3. **补全第 VI 节全部缺失引用与对比措辞**：`sec-6-1-p-001` 补回 `[55]`, `[23]`, `[14]`, `[61]`, `[62]`, `[63]` 及其句子；`sec-6-2-p-001` 补回 `[43]`, `[65]`, `[66]`；`sec-6-3-p-001` 忠实译出原文“discrete skill bundles”对比。
4. **深化 `analysis/index.html`**：补入 Fig. 2, 5, 6, 7, 8, 9；新增 7.1 端侧成本核算表区分实测/代理/未报告；强化“冻结权重前提对长尾遗忘的限制”及“冗余 vs. 干扰 vs. 互补”三分法批判；修复编辑过程中 Table VII 尾部重复闭合标签。

## 3. 已知外部缺口

- **官方代码仓库**：在 `2606.25115v1` PDF、HTML 与公开检索中未发现作者确认的 GitHub/代码仓库地址，已标注 `Not Reported`。
- **根目录登记**：按本轮约束未修改根目录 `index.html`、`PROJECT_STATUS.md` 与 `tests/*.py`，因此 `tools/validate_delivery.py` 的 2 条根目录登记错误属于预期状态。
