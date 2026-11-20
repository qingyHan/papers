# 阶段 3 复核：图与表

复核日期：2026-11-20。对照 `docs/TRANSLATION.md` 第 6、10 节和 `docs/ANALYSIS.md` 第 11 节，并以 Mem0 的本地裁切 manifest 为参照。

## 图

四张图都从锁定 PDF 用 PyMuPDF 裁切，2.4 倍缩放，不重绘。

| 图 | 页 | 裁切框（点） | 检查 |
|---|---|---|---|
| Figure 1 | 2 | 58, 68, 538, 312 | 含工作流、存储、反思、经验三列；图注在框外 |
| Figure 2 | 4 | 300, 66, 536, 150 | 含时间有效性与因果结构；图注在框外 |
| Figure 3 | 7 | 300, 232, 540, 322 | 含轨迹组、四种抽象和三层结果；图注在框外 |
| Figure 4 | 22 | 58, 62, 540, 282 | 含分类树与演化箭头；图注在框外 |

SHA-256 记在 `assets/figures/manifest.json`。翻译页和解读页共用这四份文件，没有第二套副本。

## 表

- Table 1：4 行，维度、反思、经验。单元格按第 7 页表区域核对，包括代表工作 Reflexion / CLIN / AgentFold 与 FLEX / MemSkill / SkillRL。
- Table 2：33 行。第 30 页 14 行单独成表，第 31 页 19 行作为续表。说明文字按换行拼接。
- 阶段标签在表内垂直放置。第 31 页 “Reflection Stage” 紧挨 LoCoMo，因此其上的 Minerva、HaluMem、MABench、PRM、PersonMemv2 归入存储组。这是版面判断，已写进表注，没有另造作者脚注。

## 仍开放

- 没有用像素标尺测量裁切框是否吃掉 1 点线宽。目视检查未见缺角或把正式图注裁进去。
- 表 2 的 “Scalable” 在 PDF 里有时与文献列挤在同一行，规模列仍记为 Scalable。
