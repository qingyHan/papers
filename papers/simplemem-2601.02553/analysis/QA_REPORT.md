# SimpleMem 深度解读审查记录

## 1. 范围与证据层级

- 分析对象：仓库原始 PDF，arXiv:2601.02553v3（2026-01-29），14 页。
- 首要证据：`source/original.pdf`。
- 辅助结构来源：arXiv v3 HTML，用于校验章节顺序、表格文本和作者原图链接；不与其他论文版本拼接。
- 补充资料：作者代码仓库 `https://github.com/aiming-lab/SimpleMem`。当前主分支已经包含论文发表后演进的能力，不将这些后续功能反向归因于论文 v3。

## 2. 已审查内容

- [x] 研究问题、动机和贡献。
- [x] 三阶段架构与公式（1）–（6）。
- [x] 语义门控、De-linearization、三视图索引、会话内综合和意图感知检索。
- [x] LoCoMo / LongMemEval-S 数据集、基线、骨干模型、参数和评估协议。
- [x] Table 1–7 的关键结果、效率和消融数据。
- [x] Figure 1–3 案例和架构图的用途。
- [x] 作者主张、实验结果和独立分析分层表述。
- [x] 论文内部配置不一致、指标缺失和复现信息缺口记录。

## 3. 核心数值复核

- LoCoMo / GPT-4.1-mini：SimpleMem 43.24 F1，Mem0 34.20；相对提升约 26.4%。
- Token Cost：SimpleMem 531，表 1 全上下文 LoCoMo 行 16,910；比值约 31.9×。
- LongMemEval-S / GPT-4.1-mini：SimpleMem 76.87%，LightMem 68.67%，Mem0 59.81%，Full-context 39.57%。
- Table 4：SimpleMem 构建 92.6 s、检索 388.3 s、总计 480.9 s、F1 43.24。
- Table 5：去掉 Semantic Compression 后 Temporal F1 58.62→25.40（下降 56.7%）；去掉 Online Synthesis 后 Multi-hop F1 43.46→29.85（下降 31.3%）；去掉 Intent-Aware Retrieval 后 Open Domain 19.76→14.50（下降 26.6%）。
- Table 6：SimpleMem 在 k=3 得分 42.85，在 k=10 得分 43.45，约为峰值的 98.6%。

## 4. 关键批判性结论

1. “Semantic lossless compression”没有形式化的信息保留保证；论文没有给出可测量的门控熵、阈值或未来查询保留率。
2. Eq. (1) 中 `|{m_k}| ≥ 0` 本身不构成有效阈值约束；空集合语义来自 Prompt / 模型行为。
3. Eq. (2) 的函数复合形式看起来是串行组合，但正文又称抽取、共指消解、时间锚定为联合生成任务；具体实现细节未充分展开。
4. Eq. (4) 只定义规划器输出，未给出复杂度 d 到候选数 n 的映射函数。
5. Eq. (6) 使用集合并；Table 7 又写 multi-view score fusion。分数归一化、排序和融合规则没有明确说明。
6. 在线综合限定为 intra-session，跨会话全局巩固、事实冲突、来源追溯和删除策略描述不足。
7. LongMemEval-S 使用宽松 LLM judge；未报告人类校验、评判器一致性或误判分析。
8. §3.1 提及 Adversarial Success Rate，但表格没有相应数值。
9. Table 4 缺少硬件、API 并发、缓存和完整计时边界，不能把其时间加速比无条件外推。
10. 当前官方代码仓库包含后续扩展，复现必须锁定历史版本。

## 5. 原文内部不一致

- 正文骨干模型清单未列 GPT-4.1，但 Table 2 有 GPT-4.1。
- 正文写 Qwen-Plus，Table 1 写 Qwen3-Plus。
- Appendix A 总述称 Prompt 针对 GPT-4o-mini 优化，Table 7 的生成 / 规划后端是 gpt-4.1-mini。
- 正文 §3.1 说 (k_{min}=3)，Table 7 又列 Retrieval Range [3,20] 和 Minimum Depth 1。
- Appendix B.2 正文写 recursive consolidation，Table 7 Stage 2 写 Online Semantic Synthesis。
- Appendix A.4 同时要求输出一句解释并且只返回 JSON 标签。

## 6. 尚未完成的验收

- 未进行独立人类学术审稿人签字；分析状态保持 `cross_checked`。
- [x] Playwright 桌面端（1440×1000）与窄屏（375×812）验收通过，GitHub Actions run 41993784099。两幅报告插图均成功加载，MathJax 公式无解析错误，页面无横向溢出。
- 未执行论文实验复现或独立重跑统计。
- Figure 1–3 目前引用官方远程原图 URL，没有本地二进制副本。

## 7. 结论

报告已经覆盖论文的研究问题、方法、实验过程、主要数据、消融、局限与研究价值，并对关键数值进行复核。当前报告适合进入独立人类学术审校与实验复现阶段；不宣称已完成独立人类签字或实验复现。
