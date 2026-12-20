# 项目状态

此文件是当前独立仓库的状态快照，长期规范见 `README.md` 与 [`docs/DELIVERY.md`](docs/DELIVERY.md)。状态值取自各论文 metadata；其历史审校声明尚需结合具体证据核验。

## 记忆互补性与执行成本（本轮）

2026-12-19 依用户指示先复制原件并独立建档。源文件保留在 `E:/desktop/agent-memory/Research-Record/PDF/no_read/`，未移动、未修改；本批两份复制件分别核对 SHA-256 一致，共 42 页。首页默认显示本主题，不继承旧论文内容与完成状态。

| 阅读顺序 | Paper ID | 页数／版本 | 原文身份与版本 | 深度解读 | 双语翻译 | 独立人工学术审校 | 论文内容页 Chromium 验收 | 实验复现 |
|---|---|---|---|---|---|---|---|---|
| 1 | `value-of-memory-2610.31303` | 35／v4 | PDF 与 arXiv v4 已核对 | 完成，原文核验 | 35 页，401/401 块核验 | 待独立签字 | 通过 | not_run |
| 2 | `retrieval-as-traversal-2610.40545` | 7／v1 | PDF 与 arXiv v1 已核对 | 完成，原文核验 | 7 页，107/107 块核验 | 待独立签字 | 通过 | not_run |
| 3 | `xmemory-2602.02007` | 26／v4 | PDF 与 arXiv v4 已核对 | 完成，原文核验 | 26 页，194/194 块核验（含附录 A–G 与图 1–7） | 待独立签字 | not_run | not_run |
| 4 | `forget-to-improve-2606.25115` | 11／v1 | PDF 与 arXiv v1 已核对 | 完成，原文核验 | 11 页，166/166 块核验（含图 1–9） | 待独立签字 | not_run | not_run |
| 5 | `zero-mem-2607.29377` | 9／v2 | PDF 与 arXiv v2 已核对 | 完成，原文核验 | 9 页，115/115 块核验（含图 1–4） | 待独立签字 | not_run | not_run |
| 6 | `memcon-2607.13591` | 32／v4 | PDF 与 arXiv v4 已核对 | 完成，原文核验 | 32 页，242/242 块核验（含附录 A–F 与图 1–7） | 待独立签字 | not_run | not_run |

- 前两篇的全文翻译与解读已接入本地索引。逐篇证据与复现状态见 [Value of Memory 审查](papers/value-of-memory-2610.31303/translation/QA_REPORT.md) 和 [Retrieval as Traversal 审查](papers/retrieval-as-traversal-2610.40545/translation/QA_REPORT.md)。
- 第二篇作者在附录 A 提供复现脚本入口。复核期间返回 HTTP 401，训练结果仅引用论文报告。
- 首页支持主题筛选、主题内搜索、按主题统计、主题直链与列表切换。首页工程检查与论文内容页验收分开记录。
- 本轮实际验证：`validate_paper_status.py`（11 项）、`validate_docs.py`、`validate_delivery.py --all`（11/11）、`inline_notation_test.js`、`catalog_topics.py`、`reader_regression.py`、`translation_boundaries.py` 与 `analysis_layout_regression.py` 均通过。新首页在 1440／900／375／320px 验证，已目视检查 1440px 与 375px 截图。解读布局测试首次在 MemGPT 页面导航时发生 30 秒超时，独立重跑后八篇全部通过；未据此更改论文原有质量状态，未运行远程 CI。

## Agent Memory 系统与综述（既有档案）

| Paper ID | 原文身份与版本 | 深度解读 | 双语翻译 | 独立人工学术审校 | Chromium 桌面／窄屏验收 | 实验复现 |
|---|---|---|---|---|---|---|
| `a-mem-2502.12110` | 已核验 | 全文报告完成（cross_checked） | 227/227 内容块原文核验完成（cross_checked） | 待独立学术签字 | 已通过（2026-11-19） | not_run |
| `lightmem-2510.18866` | 已核验 | 全文报告完成（cross_checked） | 209/209 内容块原文核验完成（cross_checked） | 待独立学术签字 | 已通过（2026-11-19） | not_run |
| `mem0-2504.19413` | 已核验 | 全文报告完成（cross_checked） | 125/125 内容块原文核验完成（cross_checked） | 待独立学术签字 | 已通过（2026-11-19） | not_run |
| `memgpt-2310.08560` | 已核验 | 全文报告完成（cross_checked） | 131/131 内容块原文核验完成（human_reviewed） | 部分完成（仅翻译已审） | 已通过（2026-11-19） | not_run |
| `memoryos-2506.06326` | 已核验 | 全文报告完成（cross_checked） | 122/122 内容块原文核验完成（cross_checked） | 待独立学术签字 | 已通过（2026-11-19） | not_run |
| `simplemem-2601.02553` | 已核验 | 全文报告完成（cross_checked） | 127/127 内容块原文核验完成（cross_checked） | 待独立学术签字 | 已通过（2026-11-19） | not_run |
| `jitmem-2609.27334` | 已核验 | 全文报告完成（cross_checked） | 114/114 内容块原文核验完成（cross_checked） | 待独立学术签字 | 已通过（2026-11-27） | not_run |
| `storage-to-experience-acl.2069` | 已核验 | 全文报告完成（cross_checked） | 381/381 内容块原文核验完成（cross_checked） | 待独立学术签字 | 已通过（2026-11-20，1440×1000 / 375×812） | not_run |
| `memory-r1-acl.583` | 已核验 | 全文报告完成（cross_checked） | 163/163 内容块原文核验完成（cross_checked） | 待独立学术签字 | 待 CI 统一验收 | not_run |

## 已知问题与后续工作

- 近期发现各论文公式、图像裁切、图注和页码存在历史错误，已按各论文 translation/README 记录部分修复。**全库正文行内公式、图注中英对应和逐页忠实性复核尚未完成**；历史 cross_checked 声明不能替代对这些问题的复核。
- 翻译页的目录列表已统一由 `_shared/js/toc-tree.js` 生成（中文标签、两级缩进），但悬浮按钮、折叠与进度环仍保留各页内联逻辑，尚未整体迁移到 `_shared/js/report-navigation.js`；修改导航时必须检查重复事件及键盘行为。
- 既有原始 PDF 副本保存在 `papers_pdf_original/`；新增文件不自动进入索引。前六篇的统一 Chromium 验收已于 2026-11-19 在本地执行（1440×1000 / 375×812，24 个页面组合）。`storage-to-experience-acl.2069` 于 2026-11-20、`jitmem-2609.27334` 于 2026-11-27 用同一对视口检查了索引、翻译、解读与质量记录。仓库已有 `.github/workflows/ci.yml`；配置文件存在不代表本次远程 CI 已执行。
- 独立人工学术审校与实验复现范围以论文 metadata 和审查记录为准，不以机器检查或本文件代替。

## 文档体系（2026-11-19 重构）

- 根目录只保留 `README.md`、`AGENTS.md`、`PROJECT_STATUS.md`；原根目录 9 份规范与 `docs/` 3 份说明合并为 `docs/` 下五份：WORKFLOW、TRANSLATION、ANALYSIS、DELIVERY、GOVERNANCE。
- `templates/` 只保留两个页面骨架与 `INTAKE.md`；论文内的重复说明（SimpleMem blocks 清单、A-Mem 审查报告）已归入对应 README 与 `translation/QA_REPORT.md`。
- `tools/validate_docs.py` 校验根目录白名单、文档地图、本地链接、论文档案必备文档与 `blocks/` 内不得放 Markdown；文档地图维护在 `README.md`。

## 阅读器近期调整

- 翻译页与解读页的目录统一为中文标签、两级层级（章节 → 小节），由 `_shared/js/toc-tree.js` 生成；移除侧栏“目录自动生成”说明，收起后仅保留紧凑展开按钮。
- 深度解读页公式统一以 MathJax 排版：LightMem、Mem0 补齐 MathJax 并把 Unicode 近似公式改写为 LaTeX；公式块内只保留公式本体，中文标签、出处与页码移到块外；每个公式块一个“复制”按钮，可复制完整 LaTeX。
- 八篇翻译页已接入常见行内记号排版与参考文献显示；可唯一匹配的引用提供站内跳转。自动识别不覆盖全部数学表达式，也不能代替对锁定 PDF 的逐式核对；存在歧义的作者—年份引用不会自动关联到某一条目。
- 翻译页和解读页页首去除了来源锁定说明，版本和审校证据保留于论文档案与质量报告；解读封面改为浅色。
