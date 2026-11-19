# SimpleMem 论文档案

- **Paper ID**：`simplemem-2601.02553`
- **英文标题**：SimpleMem: Efficient Lifelong Memory for LLM Agents
- **中文标题**：SimpleMem：面向 LLM 智能体的高效终身记忆
- **作者**：Jiaqi Liu、Yaofeng Su、Peng Xia、Siwei Han、Zeyu Zheng、Cihang Xie、Mingyu Ding、Huaxiu Yao
- **来源版本**：arXiv:2601.02553v3，2026-01-29，cs.AI
- **原始 PDF**：[`source/original.pdf`](source/original.pdf)（14 页，844,453 bytes）
- **PDF Git blob**：`bdc2ee1d8bc083943aa6abe5a7e11b4097e575d9`

## 统一交付入口

- 原始 PDF：[`source/original.pdf`](source/original.pdf)
- 完整双语翻译：[`translation/index.html`](translation/index.html)
- 深度解读报告：[`analysis/index.html`](analysis/index.html)
- 质量审查报告：[`translation/QA_REPORT.md`](translation/QA_REPORT.md)



## 覆盖范围

- 标题、作者、摘要、关键词、引言。
- 第 2 节全部方法：语义结构化压缩、在线语义综合、意图感知检索规划；公式（1）–（6）。
- 第 3 节全部实验：实验设置、LoCoMo、LongMemEval-S、基线、模型、实现参数、指标、表 1–5、消融、效率分析和案例研究。
- Figure 1–3 及图注；Table 1–7 及数据。
- 第 4 节相关工作、第 5 节结论、致谢、40 条参考文献。
- Appendix A.1–A.4 全部系统提示词；Appendix B.1–B.3 数据集、超参数与敏感性分析。

## 统一交付状态

- 原文身份与版本：已核验。
- 深度解读：全文报告完成（cross_checked）。
- 双语翻译：127/127 内容块原文核验完成（cross_checked）。
- 独立人工学术审校：待独立学术签字。
- Chromium 桌面／窄屏验收：已通过（2026-11-19，1440×1000 / 375×812）。
- 实验复现：实验复现尚未执行。


## 版本边界

本档案严格跟随仓库原始 14 页 PDF（arXiv v3）。官方代码仓库 `aiming-lab/SimpleMem` 后续增加了多模态和自进化等功能；这些后续功能不属于本论文 v3 的方法描述或实验结论。复现实验时应先锁定与论文版本对应的代码提交、依赖和数据，而不能直接将当前主分支等同于论文实验实现。

## 统一工作流状态（schema v2）

| 阶段 | 当前状态 |
|---|---|
| 原文身份与版本 | `verified` |
| 深度解读 | `complete / cross_checked` |
| 双语翻译 | `complete / cross_checked / 127 of 127 blocks` |
| 独立人工学术审校 | `pending_independent_signoff` |
| Chromium 桌面／窄屏验收 | `passed` |
| 实验复现 | `not_run` |

统一定义见 [`docs/DELIVERY.md`](../../docs/DELIVERY.md)。状态只表示已记录并可追溯的工作，不以页面颜色、内容已发布或自动化结构检查替代学术审校。
