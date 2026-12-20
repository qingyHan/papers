# 交付物与状态契约

本文件定义档案目录结构、metadata 字段、状态语义与发布验收。内容规范见 [TRANSLATION.md](TRANSLATION.md) 与 [ANALYSIS.md](ANALYSIS.md)；状态快照见根目录 `PROJECT_STATUS.md`。

## 1. 档案结构

```text
papers/<paper-id>/
├── metadata.json
├── README.md
├── source/
│   └── original.pdf
├── analysis/
│   └── index.html
├── translation/
│   ├── README.md
│   ├── QA_REPORT.md
│   ├── index.html
│   └── blocks/*.json
├── assets/
│   ├── figures/
│   ├── tables/
│   └── page-renders/
├── drafts/
└── qa.html                 # 质量审查页（存在时）
```

按任务创建必要目录，不需要的可以省略；不得创建指向不存在资源的链接。

## 2. metadata.json

至少记录：

- 稳定 `paper_id`、原始标题与中文标题、作者、机构。
- 来源（arXiv／会议／期刊）、论文 ID、版本号、发布日期、页数。
- 原始 PDF 相对路径（及可选的哈希／页数／大小）。
- 翻译与解读的真实状态与相对路径。
- 资源目录、版本说明与审校说明。
- `topic_id`：首页研究主题标识；未设置的历史档案归入 `agent-memory-systems`。新档案必须显式填写并与索引卡片 `data-topic`、主题按钮 `data-topic-filter` 一致。
- `reading_order`：可选，记录本主题内的阅读优先序。

状态字段必须与真实文件和审校结果一致；不得把未审校初译标为最终版。

### 2.1 分主题与仅建档阶段

- 首页默认展示本轮“记忆互补性与执行成本”（`memory-complementarity-cost`），历史系统类论文放在“Agent Memory 系统与综述”（`agent-memory-systems`），也可选择全部文献。
- 主题切换与关键词搜索取交集；搜索与统计均限定在所选主题。使用 `?topic=<topic_id>` 可以直接打开对应主题。
- 仅复制 PDF 时，可创建 metadata、论文 README、接入记录和建档 QA；翻译与解读保持 `not_started`，内容块计数为 0。
- 此阶段不创建伪翻译页、伪解读页或空 block；卡片只链接实际存在的 PDF 与建档 QA，质量记录必须明确当前核验范围。
- 首页筛选的工程验收不等于论文内容页的浏览器验收，不升级论文的 `browser_acceptance`。
- 卡片右上角显示来源与年份，例如 `arXiv 2026` 或 `NeurIPS 2026 Workshop`。版本与页数保留在论文档案、翻译页和解读页。会议或 Workshop 标签应有版本页或会议信息支持。
- 分批交付使用 `in_progress`，卡片为黄色，页面注明当前范围。首页将带 `data-draft` 的翻译与解读入口计入进行中数量。

## 3. 状态契约（schema v2）

机器可读状态位于 `metadata.workflow_status`；旧版 `status`／`content` 字段仅作兼容，不再驱动网页展示。

| 字段 | 允许值 | 含义 |
|---|---|---|
| `schema_version` | 固定 `2` | 状态规范版本 |
| `source_identity.state` | `verified` / `pending_identity` | 原始 PDF 标题、作者、版本、页数与文件身份是否核实 |
| `analysis.completion` | `not_started` / `in_progress` / `complete` | 深度解读进度 |
| `analysis.evidence_review` | `not_started` / `not_recorded` / `cross_checked` / `human_reviewed` | 解读证据复核等级 |
| `translation.completion` | `not_started` / `in_progress` / `complete` | 双语全文翻译进度 |
| `translation.total_blocks` | 非负整数 | 全文结构化 block 总数 |
| `translation.reviewed_blocks` | 非负整数 | 已声明审校等级覆盖的 block 数 |
| `translation.review_level` | `not_started` / `translated_draft` / `cross_checked` / `human_reviewed` | 翻译审校等级 |
| `human_academic_review.state` | `not_started` / `pending_independent_signoff` / `partially_completed` / `completed` | 独立人工学术审校状态 |
| `human_academic_review.scope` | 字符串 | 人工审校覆盖范围 |
| `browser_acceptance.state` | `not_started` / `not_run` / `passed` / `failed` | 统一 Chromium 桌面／窄屏验收 |
| `browser_acceptance.workflow` | 字符串 | 执行验收的工作流名称 |
| `benchmark_reproduction` | `not_started` / `not_run` / `partial` / `reproduced` | 实验复现状态 |
| `display` | `source`、`analysis`、`translation`、`human_review`、`browser` | 网页展示文案，必须由机器状态生成并同步 |

### 3.1 状态语义

- `verified`：PDF 身份与版本已核实，不代表已翻译或审校。
- `complete`：交付物完成，不自动代表已做原文证据核验。
- `cross_checked`：已按记录范围对照锁定原文交叉核验；AI 辅助与结构检查不能冒充人工审校。
- `human_reviewed`：有明确人工审校记录、范围与报告；只审校翻译时不得把解读也标为人工审校完成。
- `pending_independent_signoff`：交叉核验完成，尚无独立研究者签字。
- `partially_completed`：人工审校只覆盖明确列出的部分，必须记录 `scope`。
- `passed`：统一 Chromium 验收真实通过，且有可追溯记录与视口信息。
- `not_run`／`not_recorded`：没有可追溯证据，不能用“通过”“完成”替代。
- `published`：只表示发布状态，不是证据等级。

### 3.2 固定展示顺序

论文页面与论文 README 必须使用同一组五项状态，顺序固定：

1. 原文身份与版本
2. 深度解读
3. 双语翻译
4. 独立人工学术审校
5. Chromium 桌面／窄屏验收

**总索引卡片只展示三项**：深度解读、双语翻译、审查检验，完整五项留在论文页面与 README。卡片以颜色表达等级（绿＝彻底完成，黄＝进行中，灰＝未开始），具体状态文字放在 `title` 与 `aria-label` 中，不占用首屏空间。

实验复现作为第六个机器字段记录，并在 README／PROJECT_STATUS 说明；它不是翻译交付的前置条件，但不得把未复现描述为已验证。

### 3.3 固定入口

论文页面与 README 的主入口顺序与文字：

1. `原始 PDF`
2. `完整双语翻译`
3. `深度解读报告`
4. `质量审查报告`

总索引可使用短名：`原始文献`、`双语翻译`、`深度解读`、`质量审查`。各论文链接目标可以不同，显示文字不得变化。

总索引只展示实际存在且身份已核验的论文；四个入口仅在文件实际存在时展示。颜色只能辅助识别，不代替文字；不得把某一项的完成误称为全部审查通过。

### 3.4 同步清单

修改任一论文状态时，必须同步更新：

1. `metadata.json` 的 `workflow_status`；
2. 论文 README 的入口、状态与 schema v2 表；
3. `index.html` 对应卡片的五个状态与四个入口；
4. `PROJECT_STATUS.md` 状态表；
5. 对应分析页与翻译页的状态面板。

## 4. 论文 README

至少说明：论文身份与版本、原始 PDF 路径、实际存在的翻译／解读／资源入口、覆盖范围、当前质量状态及含义、已知异常与审校记录、接手入口。

## 5. 发布验收

- [ ] 原始 PDF 可访问，metadata JSON 可解析。
- [ ] block JSON 可解析；每个 block 有稳定 ID、原文、译文与页码。
- [ ] 章节与内容覆盖与 PDF 一致。
- [ ] 图表、公式、数字与引用已核对。
- [ ] HTML 与本地资源链接有效；目录、锚点、窄屏布局正常。
- [ ] README、metadata、索引与真实状态一致。
- [ ] 质量状态没有超出实际审校范围。

## 6. 新论文接入

使用 `templates/INTAKE.md` 记录身份、范围、解析风险、术语与交付文件；接入完成后该记录放入 `papers/<id>/drafts/`，不留在根目录。
