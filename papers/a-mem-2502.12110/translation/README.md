# A-Mem 完整双语对照翻译

- 原文：`../source/original.pdf`
- 锁定版本：arXiv:2502.12110v11（2025-10-08）
- PDF：28 页
- 页面：`index.html`
- 结构化双语内容：`blocks/`
- 结构清单：`../drafts/02-source-structure-inventory.md`
- 术语表与 block 规范：`../drafts/03-glossary-and-block-plan.md`
- 审查报告：`QA_REPORT.md`
- 共享原图：`../assets/figures/`

## 翻译范围

标题、作者单位、摘要、正文第 1–6 节、Figure 1–5 图注与内部标签、Table 1–8 标题／多级表头／表注／数据、Equation (1)–(25)、References [1]–[39]、目录页、Appendix A.1–A.5、Appendix B.1–B.4，以及 NeurIPS Paper Checklist 全部内容。

英文原文与中文译文按内容块一一对齐。Prompt、JSON、公式、引用编号和专有名词保留原始结构。原文中的拼写错误和内部不一致忠实保留，并在独立 QA 报告中说明。

## 当前审校状态

<badge>cross_checked</badge>

已建立 10 个 JSON 文件，共 **227 个唯一内容块**。全部 227 个 block 均有英文原文、中文译文、PDF 页码和稳定 ID，且全部标记 `cross_checked`，没有 draft block。

结构与内容统计：

- 25 个编号公式，已核对变量、运算符、上下标和编号；MathJax 3 负责页面排版。
- 8 张表格，已核对数值、单位、精度、脚注、粗体与灰底标记。
- Table 1、3、5、6、7 保留原始多级列分组；Table 1、5、6、7 保留模型分组；Table 4 保留记忆规模分组。
- Figure 1–5 使用仓库内归档资源；Figure 3–5 的 PDF 提取过程和 SHA-256 记录在 manifest。
- 39 条参考文献、16 个 Checklist 问题及 Checklist 总说明均有对应内容块。

## 页面与资源

- 页面通过本地 HTTP 服务读取 10 个 JSON 文件，不建议直接以 `file://` 打开。
- 公式由 MathJax 3 渲染，需要网络加载 CDN；若 CDN 不可用，页面保留公式源文本并显示提示。
- Figure 1–5 使用本地图片资源，不依赖远程图片 URL。
- 表格以原始多级表头和分组结构渲染，窄屏下由表格容器横向滚动，不撑破整页。
- GitHub Actions 的 Playwright 工作流负责桌面端、窄屏、公式、图像、目录和 PDF 链接验收；结果以 PR #1 最新检查为准。

## 状态边界

`cross_checked` 表示已按项目约定完成原文对照核验，不等同于独立人工专家签字。当前没有将翻译标记为 `human_reviewed` 或 `published`；最终学术责任与签字由维护者确认。

详细发现见 `QA_REPORT.md`。

## 近期图表与公式修订

2026-11-19：复核编号公式与锁定 PDF 的写法，修正公式（4）、（7）、（9）、（12）、（13）、（15）、（20）的符号或文字呈现；正文行内数学记号及其余内容仍需逐项核查。
