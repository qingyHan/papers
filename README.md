# Agent Memory Paper Lab

面向中文研究者的学术论文**双语翻译、深度解读与可追溯档案**工作流。输入用户提供的论文 PDF，产出可逐段核对的双语翻译、基于证据的深度解读、质量记录与统一状态。当前收录 Agent Memory 方向八篇论文，流程本身不绑定主题或篇数。

## 快速开始

```bash
# 本地预览（必须在仓库根目录启动，翻译数据通过 HTTP 加载）
python -m http.server 8000     # 打开 http://localhost:8000/

# 结构校验
python tools/validate_paper_status.py
python tools/validate_docs.py
```

浏览入口：[`index.html`](index.html)。公式由 MathJax CDN 渲染，离线时公式可能降级。

## 文档地图

项目只有一套文档体系：入口在根目录，规范在 `docs/`，模板在 `templates/`，脚本说明在 `tools/`。新增文档前先查此表；已有文件能承载同一主题时扩写，不新建。

| 文档 | 定位 | 读者 | 何时更新 |
|---|---|---|---|
| [`README.md`](README.md) | 项目入口、文档地图、目录结构 | 所有读者 | 结构或入口变化 |
| [`AGENTS.md`](AGENTS.md) | 接手顺序、红线、验证命令 | 协作者与 AI | 规范或校验变化 |
| [`PROJECT_STATUS.md`](PROJECT_STATUS.md) | 八篇论文的五项状态与已知问题快照 | 维护者 | 状态或证据变化 |
| [`docs/WORKFLOW.md`](docs/WORKFLOW.md) | 七阶段流程、任务裁剪、模板与工具用法 | 执行者 | 流程变化 |
| [`docs/TRANSLATION.md`](docs/TRANSLATION.md) | 翻译内容规范与翻译页出版规范 | 译者 | 翻译规则变化 |
| [`docs/ANALYSIS.md`](docs/ANALYSIS.md) | 解读内容规范与解读页出版规范 | 解读者 | 解读规则变化 |
| [`docs/DELIVERY.md`](docs/DELIVERY.md) | 档案结构、metadata、状态契约、验收 | 维护者 | 字段或验收变化 |
| [`docs/GOVERNANCE.md`](docs/GOVERNANCE.md) | 事实来源、文档生命周期、同步与 Git 规范 | 维护者 | 治理规则变化 |
| [`templates/INTAKE.md`](templates/INTAKE.md) | 新论文接入记录 | 执行者 | 接入字段变化 |
| [`tools/README.md`](tools/README.md) | 校验与提取脚本用法 | 执行者 | 脚本变化 |

## 目录结构

```text
.
├── index.html                  # 论文库入口与状态总览
├── papers/<paper-id>/          # 论文档案：PDF、metadata、翻译、解读、资源、审查记录
├── _shared/                    # 跨论文共享样式与交互（CSS/JS）
├── templates/                  # 页面骨架与新论文接入记录
├── docs/                       # 流程、翻译、解读、交付、治理五份规范
├── tools/                      # 结构校验与图表提取脚本
├── tests/                      # 浏览器回归与布局边界测试
├── papers_pdf_original/        # 用户提供的原始 PDF，只读保留，不自动建档
└── PROJECT_STATUS.md           # 实时状态快照
```

每个目录只承担一种职责：`papers/` 存内容与证据，`_shared/` 存呈现层，`templates/` 存可复制骨架，`docs/` 存规范，`tools/` 与 `tests/` 存自动化。`papers_pdf_original/` 是用户的文献存放区，不删除、不改写、不自动纳入索引。

## 核心原则

- 锁定的 `papers/<paper-id>/source/original.pdf` 是唯一证据源，不同版本不混用。
- 翻译忠实完整；解读区分论文事实、研究者解释、批判评价与未报告事项。
- 状态只表示可追溯的工作：交叉核验不等于人工审校，页面检查不等于实验复现。
- 独立人工学术审校、浏览器验收与实验复现分别记录，详见 [`docs/DELIVERY.md`](docs/DELIVERY.md)。
- 文档与实现同步变更；根目录只保留三份 Markdown，规则见 [`docs/GOVERNANCE.md`](docs/GOVERNANCE.md)。

## 当前状态

八篇论文的双语翻译与深度解读均已完成交叉核验。前六篇的统一 Chromium 验收记录于 2026-11-19；`storage-to-experience-acl.2069` 于 2026-11-20、`jitmem-2609.27334` 于 2026-11-27 在 1440×1000 与 375×812 通过本地 Playwright 检查。独立人工学术审校与实验复现尚未完成。逐篇状态见 [`PROJECT_STATUS.md`](PROJECT_STATUS.md)。

---

文档最后审查：2026-11-19。文档地图与链接由 `python tools/validate_docs.py` 持续校验；变更范围记录在 Git 提交中。
