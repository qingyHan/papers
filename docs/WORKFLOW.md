# 工作流：从论文 PDF 到可追溯档案

本文件是唯一的流程说明。它定义阶段顺序、每阶段产物、任务裁剪方式和模板／工具用法；内容质量规则见 [TRANSLATION.md](TRANSLATION.md) 与 [ANALYSIS.md](ANALYSIS.md)，交付结构与状态见 [DELIVERY.md](DELIVERY.md)，文档与 Git 规则见 [GOVERNANCE.md](GOVERNANCE.md)。

## 1. 目标与产物

把用户提供的论文 PDF 转化为可逐段核对、可独立审校、可长期维护的档案：锁定原文、双语翻译、深度解读、质量记录与统一状态。流程不绑定论文、主题、模型或篇数；每篇按实际内容选择解析与呈现方式。

## 2. 阶段 0：接手检查

1. 阅读 `README.md`、`AGENTS.md` 和本文件，确认任务范围。
2. 检查 Git 状态与目标档案，保留已有工作，不覆盖无关文件。
3. 若档案已存在，先读其 `metadata.json`、`README.md`、`translation/QA_REPORT.md`，按真实状态增量修订。

## 3. 阶段 1：建档与版本锁定

1. 核对标题、作者、机构、版本、发布日期、来源、页数。
2. 生成稳定 `paper-id`：短标题 + arXiv ID（如 `mem0-2504.19413`）；无 ID 时用稳定短名。
3. 原始 PDF 保存为 `papers/<paper-id>/source/original.pdf`，不覆盖用户原件；`papers_pdf_original/` 只读保留。
4. 填写 `templates/INTAKE.md` 的接入记录（可放在 `drafts/`），创建 `metadata.json` 与论文 `README.md`。
5. 记录用户要求与范围边界；未要求的工作不擅自扩展。
6. 填写 `topic_id` 与本主题阅读顺序；用户要求先复制时，只完成建档阶段。翻译与解读保持 `not_started`，首页只开放已存在的入口，不继承历史论文状态。

产物：锁定 PDF、metadata、档案 README、接入记录。

## 4. 阶段 2：解析与资源抽取

目标是恢复论文真实结构，而不是得到连续纯文本。

需要识别：标题／作者／摘要／关键词、章节层级、段落／列表／脚注、公式／算法／代码／Prompt、Figure／Table 及图注、附录、参考文献。

要求：

1. 每个内容块记录 PDF 页码或页码范围。
2. 检查双栏阅读顺序、跨栏段落、断词、页眉页脚与浮动图表。
3. Figure 优先从原始 PDF 直接裁切；保留编号、图注、页码；记录裁切框与图片哈希。
4. 表格可重建 HTML，但逐格核对数值、单位、精度与脚注。
5. OCR／解析器只作辅助，无法辨认时回到 PDF；不确定内容标注待核实，不臆造。

工具分工（按论文特点选择，不要求全部使用）：

- **arXiv HTML / LaTeX source**：优先检查官方结构化版本。
- **GROBID**：学术元数据、章节、引用与图表坐标。
- **Docling**：统一文档模型，适合复杂版式与阅读顺序。
- **Marker**：Markdown/JSON/HTML 初稿、图表与公式提取。
- **PDF.js**：展示原文，不代替结构化提取。

产物：结构化原文、`assets/` 资源、覆盖清单。

## 5. 阶段 3：术语表与覆盖清单

1. 建立论文级术语表，确定核心术语、缩写、模型名、数据集名与指标名译法。
2. 确定稳定 block ID 与内容类型。
3. 每个 block 记录章节、页码、英文原文、中文译文、审校状态。
4. 建立“章节—页码—内容类型”覆盖清单，确保附录、图注、参考文献不遗漏。

术语表放在论文档案内（如 `papers/<id>/drafts/`），不写进全局规范。

## 6. 阶段 4／5：翻译与解读

- 翻译：按 [TRANSLATION.md](TRANSLATION.md) 逐块对照，一个原文段落对应一个译文段落。
- 解读：按 [ANALYSIS.md](ANALYSIS.md) 的事实分层与章节骨架写作。
- 用户只要求其中一项时，只执行对应交付，不擅自扩展另一项。

## 7. 阶段 6：质量审查

四层检查，缺一层就不能声称对应等级：

1. **完整性**：PDF 全页覆盖；标题、章节、图表、脚注、附录、参考文献齐全；无空 block／重复 ID／无页码内容。
2. **忠实性**：英文与锁定 PDF 一致；中文保留限定、因果、转折；公式、数值、单位、图表、引用一致；Prompt 保留约束与输出格式。
3. **学术与语言**：术语统一、技术表达准确、中文自然；不得把推断写成作者结论。
4. **工程**：JSON 可解析；HTML／锚点／资源路径有效；双栏、目录、窄屏正常。

状态边界：初译完成 ≠ 交叉审校完成；机器检查通过 ≠ 人工学术审校完成。部分范围必须写明范围。

## 8. 阶段 7：页面构建与发布

1. 新页面从 `templates/` 复制骨架，先读对应出版规范。
2. 按 [DELIVERY.md](DELIVERY.md) 检查档案结构与 metadata。
3. 更新论文 README、`index.html` 卡片与 `PROJECT_STATUS.md` 的真实状态。
4. 只链接实际存在的文件；不制作伪链接。
5. 按 [GOVERNANCE.md](GOVERNANCE.md) 提交，提交说明只列真实执行的验证。

## 9. 任务裁剪

| 用户要求 | 执行范围 |
|---|---|
| 只翻译 | 建档、提取、翻译、翻译 QA；不生成解读 |
| 只解读 | 建档、提取、解读、解读 QA；不扩写成全文翻译 |
| 翻译 + 解读 | 两项独立交付，共享论文级资源 |
| 审校既有成果 | 先查现有状态与 PDF，再增量修订，不覆盖无关内容 |
| 未指定格式 | 默认 HTML + 结构化 JSON block；改用 Markdown 需说明理由 |

## 10. 模板与工具

模板（`templates/`）：

- `translation-template.html`：双语翻译页骨架，引用共享 CSS／JS。
- `analysis-template.html`：深度解读页骨架，含封面、目录、公式与图表组件。
- `INTAKE.md`：新论文接入记录。

模板中的资源路径按“复制到 `papers/<id>/translation/` 或 `papers/<id>/analysis/` 之后”的位置书写，因此不能直接双击打开；占位符（如图片名、仓库 URL）必须替换为真实资源后才能发布。

工具（`tools/`）：

```bash
python tools/validate_paper_status.py   # 索引、metadata、block 数与链接
python tools/validate_docs.py           # 文档地图、根目录白名单与链接
python tools/validate_a_mem_delivery.py # 单篇专用断言
python tools/validate_mem0_delivery.py
python tools/validate_memoryos_delivery.py
python tools/validate_simplemem_delivery.py
```

浏览器回归（需 Playwright 与 Chromium）：

```bash
python tests/reader_regression.py
python tests/analysis_layout_regression.py
python tests/translation_boundaries.py
node tests/inline_notation_test.js
```

工具细节见 `tools/README.md`。脚本只覆盖已知模式，不能替代对照锁定 PDF 的学术核验。

## 11. 可复用性

不要把某篇论文的章节数、方法名、实验数量或完成状态写成全局规则。论文特有术语、异常与审校记录放在对应档案；全局文档只保留跨论文稳定的流程与质量标准。
