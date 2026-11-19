# LightMem 深度解读审查记录

## 审查对象与证据
- 报告：`analysis/index.html`
- 首要证据：归档会议版 PDF（`source/original.pdf`）；其 Git Blob SHA 与指定 `papers_pdf/LightMem.pdf` 相同。
- 辅助交叉核对：ICLR 2026 OpenReview 会议版 PDF、arXiv:2510.18866v4。
- 分析报告定位：独立研究解读；不替代逐段双语翻译。

## 审查覆盖
- 研究背景、问题定义与典型记忆流水线。
- Light1：LLMLingua-2 预压缩、保留率 r、注意力 / 相似度混合主题分割。
- Light2：主题片段、STM 缓冲阈值 th、摘要和 LTM 条目结构。
- Light3：在线 soft update、时间戳约束的更新队列、离线并行更新。
- 复杂度公式、符号解释、API 调用成本口径。
- 实验设置、LongMemEval-S / LoCoMo、基线、骨干模型、评估器和硬件。
- Table 2 / 3 / 7 / 8 / 9 的关键数据、在线 / 离线更新差异、参数敏感性。
- 方法优势、实现缺口、评估局限、复现路径和研究启发。

## 关键复算
1. LongMemEval Qwen：70.20 ACC 相对 A-MEM 65.20，差 5.00 个百分点；相对提升约 7.67%。
2. LongMemEval GPT：68.64 相对 A-MEM 62.60，差 6.04 个百分点；正文的 6.40% 上界不能从 Table 2 直接还原。
3. LongMemEval GLM：LightMem 73.20，与 NaiveRAG 73.20 持平，不能称为超过全部基线。
4. LoCoMo Qwen：Full Text 74.87 高于 LightMem 最佳 72.60；LightMem 高于表中记忆基线。
5. LongMemEval 离线更新后 ACC：6 组配置中 2 组上升、4 组下降。
6. Qwen 总 API 调用倍数区间与论文文字报告存在基线选择口径差异，报告没有自行补造解释。

## 关键批判点
- r 是单次压缩后的保留比例；反复压缩的 r^x 是复杂度模型简化。
- 交叉熵公式左侧沿用 P(retain...) 记号，但交叉熵值本身不是概率。
- 主题分割 ground truth 使用 session 边界，指标未报告 boundary precision / recall / F1。
- 在线软追加的安全性案例不能替代更新质量的量化评估。
- Table 2 的离线更新不保证 ACC 上升；成本指标主要覆盖 memory bank construction，不等于端到端 Agent latency。
- 缺少多次运行方差、统计显著性、人类评估和多评审器一致性。
- 离线调度、并发、失败恢复、幂等性和版本回滚机制没有充分说明。

## 原文问题
报告单独记录 §4 对 Table 4 的引用、Table 5 未列 GLM、Table 8 对 Figure 9 的引用、Table 8 / 9 参数行冲突、Table 9 rowspan、Figure 5 图注、作者—年份引用不一致、Reproducibility Statement 与代码链接不一致、Table 3 的 Memo / Mem0 标签差异。

其中，正文 Zhao et al. (2024) / Zhao et al. (2025) 的引用键与参考文献中以 Pan et al. (2024a) / Pan et al. (2025) 为首作者的相关条目不一致（H. Vicky Zhao 为合作者）；正文 Zhong et al. (2024) 与 Titans 书目首作者 Behrouz 不一致。Liu et al. (2025b) 可对应参考文献中的 Zuhong Liu et al. (2025b)，不列为缺项。详情见 `translation/QA_REPORT.md`。

## 审校状态
`cross_checked`。已完成 AI 辅助原文对照、数据复算和逻辑边界审查；不冒称人工学术终审，也不声称已独立运行作者代码或复现实验。
