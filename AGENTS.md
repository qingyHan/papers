# 接手与协作契约

本仓库是论文双语翻译、深度解读与可追溯档案项目。开始任务前按顺序阅读 `README.md`、本文件、`docs/WORKFLOW.md`，再按交付类型读 `docs/TRANSLATION.md` 或 `docs/ANALYSIS.md`；状态与验收见 `docs/DELIVERY.md`，文档与 Git 规则见 `docs/GOVERNANCE.md`。先检查 Git 状态与目标档案，保留已有工作。

## 红线

- 以 `papers/<paper-id>/source/original.pdf` 为唯一证据，核验版本，禁止混用不同版本；保留用户原件与 `papers_pdf_original/`。
- 翻译逐块对齐并标 PDF 页码，覆盖正文、图表、公式、脚注、附录与参考文献；翻译与研究者解读分离。
- 图面与正式图注分开；子图标题属于图面；不得另造图内文字块或重复展示同一图；图表只用论文级原图，不用 AI 生成替代。
- 数学符号、行内公式、编号、上下标逐项对照 PDF；显示公式用 TeX 排版一次，支持复制 LaTeX；不得以猜测改写公式。
- 新页面复用 `_shared/` 与 `templates/`：宽屏侧栏可收起且不显示悬浮目录；≤1050px 隐藏侧栏并启用悬浮目录；半屏与窄屏双语堆叠；长文本、代码、链接不得重叠。
- 状态以 `workflow_status` 为唯一来源，展示五项并区分机器核验、人工审校、浏览器验收与实验复现；禁止夸大 `cross_checked` 或 `human_reviewed`。
- 不链接不存在的交付物；不覆盖无关文件；资料与原图不散落在仓库根目录。
- 新选题用 `metadata.topic_id` 分主题建档，与索引 `data-topic` 同步。仅复制 PDF 时，翻译、解读、内容页验收保持未开展；首页工程测试不升级论文内容状态。

## 文档维护

- 根目录只允许 `README.md`、`AGENTS.md`、`PROJECT_STATUS.md` 三份 Markdown；规范放 `docs/`，模板放 `templates/`。
- 新增文档前先查 `README.md` 文档地图；同一主题优先扩写既有文件，不新建平行说明。
- 规范变更必须同步 `templates/`、`_shared/` 实现、`tools/` 校验与 `PROJECT_STATUS.md`。
- 文档地图与链接由 `python tools/validate_docs.py` 校验；新增或重命名文件后必须更新地图。

## 状态与索引

修改任一论文状态时同步：`metadata.json` 的 `workflow_status`、论文 `README.md`、`index.html` 卡片、`PROJECT_STATUS.md`、翻译页与解读页状态面板。五项顺序固定：原文身份与版本、深度解读、双语翻译、独立人工学术审校、Chromium 桌面／窄屏验收。

## 验证

```bash
python tools/validate_paper_status.py
python tools/validate_docs.py
python tests/catalog_topics.py
python tests/reader_regression.py
python tests/analysis_layout_regression.py
python tests/translation_boundaries.py
```

报告只写实际执行的验证；未运行的检查不得勾选。浏览器测试需要 Playwright 与 Chromium。提交按 `docs/GOVERNANCE.md` 的 Conventional Commits 规范，说明变更范围与真实验证。
