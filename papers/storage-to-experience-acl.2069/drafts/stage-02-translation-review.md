# 阶段 2 复核：双语翻译

复核日期：2026-11-20。对照 `docs/TRANSLATION.md` 第 13 节清单，并以 SimpleMem / A-Mem 的 block 契约为参照：稳定 ID、英文、中文、PDF 页码、`review_status`。

## 结果

- 381 个块，ID 唯一，无空原文或空译文。
- 页码覆盖物理页 1–31。
- 类型：标题 1、标题层级 30、段落 89、图注 4、公式 6、表 3、参考文献 248。
- 公式 (1)–(6) 使用可复制的 LaTeX，不把编号公式只译成文字。
- 图注与图面分开；图面路径指向 `assets/figures/`。
- 参考文献保留英文书目，中文题名加在原题之后，不替换作者、年份、出处和 arXiv ID。
- 阶段名统一为：存储 Storage、反思 Reflection、经验 Experience。

## 发现并已处理的问题

1. 参考文献开头三条被双栏抽取重复带进正文，其中第三条在 “and Harri” 处截断。已从正文删除，完整条目保留在 `ref-001` 起的参考文献块。
2. 标题脚注原先落在研究问题段落之后。星号属于标题，已把该块移到作者与摘要之间。
3. 断词修复：`rulebased`、`groupbased`、`indepth`、`privacyaware`、`memoryaugmented`、`llmtrained`，以及 `heuristic.Building` 的缺失空格。这些是换行连字符或粘连，不是作者的新词。
4. `Kim and won Hwang, 2025` 按 PDF 文本层保留，不改成 Won。

## 仍开放，不能当成逐段人工签字

- 第 3.1、4.1、4.3、第 6 节和第 9 页 Limitations 等处，双栏行距过近，若干 PDF 段落被并成一个块。内容没有删，但段落边界比 SimpleMem 粗。
- 参考文献题名译文经过抽查，没有第二位研究者逐条签字。
- 部分 PDF 条目本身没有 venue，例如 Allard 等 2026；档案不补造出处。
