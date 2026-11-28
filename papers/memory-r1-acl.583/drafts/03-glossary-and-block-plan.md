# 术语表与分块计划：`memory-r1-acl.583`

## 统一中英术语表
| English Term | 统一中文译法 | 备注 |
|---|---|---|
| Memory Manager | 记忆管理器 | 执行 {ADD, UPDATE, DELETE, NOOP} 的 RL 微调智能体 |
| Answer Agent | 回答智能体 | 对检索记忆执行蒸馏并生成答案的 RL 微调智能体 |
| Memory Distillation | 记忆蒸馏 | 在作答前从 Top-60 RAG 候选记忆中筛选高相关条目的策略 |
| Outcome-driven RL | 结果驱动的强化学习 | 仅以下游问答最终正确性（EM）作为标量奖励，无需中间操作标注 |
| Proximal Policy Optimization (PPO) | 近端策略优化（PPO） | 含 Actor 与 Critic 双网络 |
| Group Relative Policy Optimization (GRPO) | 组相对策略优化（GRPO） | 无 Critic，通过组内 G 个候选的标准化回报计算相对优势 |
| Exact Match (EM) | 精确匹配（EM） | 最终答案奖励函数 |
| LLM-as-a-Judge (J) | LLM 裁判评分（J） | 语义正确性二元评测指标（CORRECT / WRONG） |
| Temporal Memory Bank | 临时记忆库 / 时间记忆库 | 由历史轮次构建的对话记忆快照 |

## 分块文件清单（共 5 文件 / 161 blocks）
1. `translation/blocks/01-frontmatter-intro-related.json`：16 blocks（题录摘要 + Sec 1 + Fig 1 + Sec 2）
2. `translation/blocks/02-method.json`：23 blocks（Sec 3 + Fig 2 + Sec 3.1/3.2 + Eq. 1–6）
3. `translation/blocks/03-experiments-conclusion.json`：33 blocks（Sec 4 + Table 1–2 + Fig 3–8 + Sec 5 + Limitations + Acknowledgements）
4. `translation/blocks/04-references.json`：40 blocks（全部 40 条参考文献，pp. 9–11）
5. `translation/blocks/05-appendix.json`：49 blocks（Appendices A–G + Algorithms 1–5 + Prompts Fig. 9–12 + Tables 3–5 + Fig. 13–14）
