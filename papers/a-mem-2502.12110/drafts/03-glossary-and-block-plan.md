# A-Mem 阶段三：术语表与翻译内容块规范

> 状态：glossary_and_block_schema_completed；翻译初稿已按本规范建立  
> 适用版本：arXiv:2502.12110v11  
> 目的：在完整翻译开始前固定关键术语、缩写、原文异常处理方式和 block ID 规则。

## 1. 核心方法术语

| English | 统一中文译法 | 使用说明 |
|---|---|---|
| agentic memory | 智能体式记忆 | 核心概念；首次出现保留英文 |
| agentic memory system | 智能体式记忆系统 | 不简化为普通“记忆系统” |
| memory note | 记忆笔记 | A-Mem 的基本记忆单元 |
| atomic note | 原子笔记 | 强调单条笔记的独立知识单元 |
| note construction | 笔记构建 | 3.1 节 |
| link generation | 链接生成 | 3.2 节；表示建立记忆之间的关联 |
| memory evolution | 记忆演化 | 3.3 节；对已有邻居记忆属性进行更新 |
| memory retrieval | 记忆检索 | 通用过程 |
| retrieve relative memory | 关联记忆检索 | 3.4 节标题；relative 指相关联的记忆 |
| memory organization | 记忆组织 | 不等同于仅存储或索引 |
| memory structure | 记忆结构 | 结构层面的组织形式 |
| memory repository | 记忆库 | 存储历史记忆的集合 |
| historical memory | 历史记忆 | 与新记忆相对 |
| nearest-neighbor memory | 最近邻记忆 | 语义检索得到的候选邻居 |
| nearest-neighbor set | 最近邻集合 | 公式中的集合 |
| relative memory | 关联记忆 | 与新记忆存在链接或共同属性的记忆 |
| memory network | 记忆网络 | 由记忆节点及其连接形成的结构 |
| higher-order pattern | 高阶模式 | 多条记忆之间形成的更抽象模式 |
| memory attribute | 记忆属性 | context、keywords、tags 等 |
| contextual description | 上下文描述 | LLM 为记忆生成的语义描述 |
| structured attribute | 结构化属性 | 记忆中的字段化信息 |
| memory embedding | 记忆嵌入 | 记忆的向量表示 |
| dense vector representation | 稠密向量表示 | 编码器输出 |
| embedding vector | 嵌入向量 | 统一使用“向量”而非“嵌入值” |
| semantic similarity | 语义相似度 | 语义空间中的相似程度 |
| cosine similarity | 余弦相似度 | 公式 (4)、(9)、(25) |
| top-k retrieval | Top-k 检索 | 保留 Top-k 写法 |
| link set | 链接集合 | 记忆关联的集合 |
| flexible linking | 灵活链接 | Zettelkasten 的组织特点 |
| memory box / box | 记忆盒（box） | 首次出现保留 box；是论文对关联记忆分组的概念描述，不是物理容器 |

## 2. 记忆属性与提示词字段

| English / 字段 | 统一中文译法 | 处理规则 |
|---|---|---|
| content / c_i | 内容 | 保留符号 |
| timestamp / t_i | 时间戳 | 保留符号 |
| keywords / K_i | 关键词 | JSON key 保持英文 |
| tags / G_i | 标签 | JSON key 保持英文 |
| context / X_i | 上下文描述 | JSON key 保持英文 |
| embedding / e_i | 嵌入向量 | 保留符号 |
| linked memories / L_i | 已链接记忆 | 保留符号 |
| query / q | 查询 | 保留符号 |
| nearest_neighbors_memories | 最近邻记忆 | JSON key 原样保留 |
| suggested_connections | 建议连接 | JSON key 原样保留 |
| tags_to_update | 待更新标签 | JSON key 原样保留 |
| new_context_neighborhood | 邻居记忆的新上下文 | JSON key 原样保留 |
| new_tags_neighborhood | 邻居记忆的新标签 | JSON key 原样保留 |
| should_evolve | 是否演化 | JSON key 原样保留 |
| actions | 操作动作 | JSON key 原样保留 |

## 3. 模块、动作和系统术语

| English | 统一中文译法 | 使用说明 |
|---|---|---|
| Link Generation (LG) | 链接生成（LG） | 缩写固定为 LG |
| Memory Evolution (ME) | 记忆演化（ME） | 缩写固定为 ME |
| Note Construction | 笔记构建 | Prompt 和方法模块共用 |
| Memory Retrieval | 记忆检索 | 检索阶段 |
| text encoder | 文本编码器 | 将文本编码为向量 |
| text encoding model | 文本编码模型 | 不与 LLM 混为一谈 |
| foundation model | 基础模型 | 保留模型名 |
| LLM agent | 大语言模型智能体 | 首次出现给出 LLM 全称 |
| structured output API | 结构化输出 API | API 保留英文 |
| local instantiation | 本地实例化部署 | 指模型运行方式 |
| Ollama | Ollama | 专有名词不翻译 |
| LiteLLM | LiteLLM | 专有名词不翻译 |
| strengthen | 加强连接 | Prompt 动作名保留英文 |
| update_neighbor | 更新邻居记忆 | Prompt 动作名保留英文 |
| merge | 合并 | Prompt 动作名保留英文 |
| prune | 剪枝 | Prompt 动作名保留英文 |
| link | 链接 / 连接 | 按句子语义选择；模块名统一“链接生成” |

## 4. 实验、数据集与指标术语

| English | 统一中文译法 | 处理规则 |
|---|---|---|
| long-term conversational memory | 长期对话记忆 | 保留 long-term 的长期性 |
| long-range dependency | 长程依赖 | 不译作“远程依赖” |
| single-hop | 单跳 | 任务类别 |
| multi-hop | 多跳 | 任务类别 |
| temporal reasoning | 时序推理 | 关注时间顺序和时间信息 |
| open-domain | 开放域 | 任务类别 |
| adversarial question | 对抗性问题 | 本文中用于测试无法回答问题的识别 |
| question-answer pair | 问答对 | QA pair |
| ablation study | 消融实验 | 4.4 节 |
| hyperparameter analysis | 超参数分析 | 4.5 节 |
| scaling analysis | 规模分析 | 4.6 节 |
| memory analysis | 记忆分析 | 4.7 节 |
| retrieval time | 检索时间 | 单位按原文 |
| memory usage | 内存占用 | 单位按原文 |
| token length | Token 长度 / Token 数 | 根据句子指代决定 |
| token consumption | Token 消耗 | 不简化为“上下文长度” |
| memory operation | 记忆操作 | 不等同于一次对话轮次 |
| F1 score | F1 分数 | 保留指标名 |
| Precision | 精确率 | 指标名 |
| Recall | 召回率 | 指标名 |
| BLEU-1 | BLEU-1 | 不翻译名称 |
| ROUGE-L | ROUGE-L | 不翻译名称 |
| ROUGE-2 | ROUGE-2 | 不翻译名称 |
| METEOR | METEOR | 不翻译名称 |
| SBERT Similarity | SBERT 相似度 | 指标名 |
| t-SNE visualization | t-SNE 可视化 | 保留 t-SNE |
| base memory | 基础记忆 | Figure 4/5 中与 A-Mem 对比的版本 |
| episode pagination | 分集分页（episode pagination） | ReadAgent 基线将长文档按 episode 划分为可处理片段 |
| memory gisting | 记忆要点提取（memory gisting） | ReadAgent 基线将页面内容提炼为简洁记忆表示 |
| state-of-the-art (SOTA) | 当前最优水平（SOTA） | 首次出现保留缩写；避免只写 SOTA 而不解释 |

## 5. 数据集、模型和专有名词

以下名称保持原样，不自行翻译或更改大小写：

- 数据集：LoCoMo、DialSim。
- 基线：ReadAgent、MemoryBank、MemGPT、LoCoMo。
- 模型：GPT-4o-mini、GPT-4o、Qwen2.5-1.5B、Qwen2.5-3B、Llama 3.2 1B、Llama 3.2 3B、DeepSeek-R1-32B、Claude 3.0 Haiku、Claude 3.5 Haiku。
- 编码模型：原文写法 all-minilm-l6-v2；译文保留原文拼写，不静默标准化。
- 方法：Zettelkasten（卡片盒笔记法）。
- 工具：Ollama、LiteLLM。

## 6. 原文拼写与异常处理规则

| 原文写法 | 语义译法 | 处理方式 |
|---|---|---|
| Methodolodgy | 方法论 | 英文原文照录；审校记录注明原文拼写错误 |
| Empricial Results | 实验结果 | 英文原文照录；审校记录注明原文拼写错误 |
| Adversial | 对抗性问题 | 英文表头照录；正文译法按任务定义统一 |
| constrctd | 构建完成的 | 若在锁定 PDF 确认存在拼写错误，保留英文原文并在 QA 记录注明 |
| Contrastly | 相比之下 | 英文原文照录；译文按语义处理，不将编辑修正混入英文块 |

英文原文块必须忠实于 PDF。中文译文可在不改变语义的前提下采用正确中文表达；任何原文异常都应在独立 QA 记录中登记，不在英文源文中静默修订。

## 7. 稳定 block ID 规则

### 7.1 命名模式

采用：section-kind-sequence。

示例：

- front-title-001
- front-author-001
- abs-p-001
- sec-1-h-001
- sec-1-p-001
- sec-3-eq-001
- sec-4-fig-003
- sec-4-table-001
- app-a-p-001
- app-b-prompt-001
- ref-001
- checklist-q-001

### 7.2 kind 类型

| kind | 含义 |
|---|---|
| title | 标题 |
| author | 作者与单位 |
| h | 标题 / 小节标题 |
| p | 普通段落 |
| list | 列表 |
| eq | 公式 |
| fig | Figure 与图注 |
| table | Table 与表注 |
| footnote | 脚注 |
| prompt | Prompt |
| code | 代码、JSON 或伪代码 |
| ref | 参考文献 |
| checklist | NeurIPS checklist 条目 |

### 7.3 内容块 JSON 结构

每个 JSON block 至少包含以下字段：

    {
      "id": "sec-3-p-001",
      "kind": "paragraph",
      "section_id": "methodology",
      "pdf_page": 4,
      "source": {
        "language": "en",
        "text": "Exact English text from the locked PDF."
      },
      "translation": {
        "language": "zh-CN",
        "text": ""
      },
      "asset_refs": [],
      "review_status": "not_started",
      "review_note": ""
    }

规则：

1. 一个英文段落原则上对应一个中文段落。
2. 英文源文不得用摘要、改写或解析器生成的概述替代。
3. 公式、图表、Prompt、JSON、代码和参考文献使用专用 kind。
4. PDF 页码采用印刷页码，必要时另加 PDF file index。
5. block ID 一经创建不因润色或翻译修改而改变。
6. 翻译初稿完成后才允许将 review_status 改为 draft；逐段核验后再更新状态。

## 8. 翻译覆盖范围

必须覆盖：

- 标题、作者、机构、摘要。
- 正文第 1–6 节全部段落。
- Figure 1–5 图注和相关说明。
- Table 1–8 标题、表注、表头、行列和脚注。
- Equation (1)–(25) 及其变量解释。
- References [1]–[39] 的完整书目信息。
- Appendix A.1–A.5。
- Appendix B.1–B.4 的完整 Prompt 和示例。
- NeurIPS Paper Checklist 全部 7 页内容。

## 9. 阶段三验收状态

| 项目 | 状态 |
|---|---|
| 核心方法术语 | 已建立 |
| 实验与指标术语 | 已建立 |
| 数据集、模型、工具名规则 | 已建立 |
| 原文拼写异常处理规则 | 已建立 |
| 稳定 block ID 命名规则 | 已建立 |
| JSON block schema | 已建立 |
| 翻译覆盖范围 | 已明确 |
| 正式翻译内容块 | 已建立 10 个 JSON 文件、227 个唯一 block；全部 `cross_checked`，无 draft |
| 完整双语 HTML | 已创建；Figure 1–5 本地资源齐全，25 个公式接入 MathJax，Playwright 桌面/窄屏验收由 CI 执行 |
| 原文对照与术语/数值一致性复核 | 227/227 内容块完成 `cross_checked`；独立人工专家签字未声明 |

当前工作已完成全文 227 个 block 的原文对照、公式/数值/图表/引用一致性复核。后续仅保留独立人工学术签字与 PR 最终合并；不得将 `cross_checked` 误标为 `human_reviewed`。


## 10. 最终状态更新（2026-11-05）

- 术语表和 block schema：完成。
- 翻译内容：10 个 JSON 文件、227 个 block，全部 `cross_checked`。
- 数学公式：25 个公式编号和 LaTeX 标签已统一为 MathJax 兼容写法。
- 表格：Table 1–8 的数据、单位、精度和强调样式已核验；Table 1、3、5、6、7 保留多级表头，Table 1、5、6、7 保留模型分组，Table 4 保留记忆规模分组。
- 图像：Figure 1–5 已归档，Figure 3–5 有 PDF 提取 manifest。
- 状态边界：全文为 `cross_checked`；没有声称独立人工专家签字或 `published`。
