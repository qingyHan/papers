# 工具与校验

在仓库根目录执行。脚本只覆盖已知模式，不能替代对照锁定 PDF 的学术核验。

| 脚本 | 作用 | 依赖 |
|---|---|---|
| `validate_paper_status.py` | 索引卡片、`workflow_status`、block 数量与目录链接 | 无 |
| `validate_docs.py` | 根目录白名单、文档地图、Markdown 本地链接、旧文档残留 | 无 |
| `validate_delivery.py` | 通用元数据驱动的论文档案交付校验器，支持 `--all` / `--paper <id>` / `--strict` / `--json` | 无 |
| `validate_a_mem_delivery.py` | A-Mem 专用结构断言（227 blocks、公式、表、图、引用） | 无 |
| `validate_mem0_delivery.py` | Mem0 专用结构断言 | `pymupdf` |
| `validate_memoryos_delivery.py` | MemoryOS 专用结构断言 | 无 |
| `validate_simplemem_delivery.py` | SimpleMem 专用结构断言 | 无 |
| `validate_storage_to_experience_delivery.py` | Storage to Experience 专用结构断言 | 无 |
| `extract_a_mem_figures.py` | 从锁定 PDF 重新裁切 A-Mem 图表并写 manifest | `pymupdf` |
| `extract_mem0_figures.py` | 从锁定 PDF 重新裁切 Mem0 图表并写 manifest | `pymupdf` |

```bash
python tools/validate_paper_status.py
python tools/validate_docs.py
python tools/validate_delivery.py --all
```

单篇脚本保留各档案的历史断言，修改对应论文后按适用性运行。裁切脚本会写入目标资源与 manifest，使用前核对源 PDF、输出路径与裁切范围，不对其他论文直接套用。

## 浏览器测试

需 Python Playwright 与 Chromium：

```bash
python tests/reader_regression.py
python tests/catalog_topics.py
python tests/topic_readers.py
python tests/analysis_layout_regression.py
python tests/translation_boundaries.py
node tests/inline_notation_test.js
```

- `reader_regression.py`：索引状态、目录断点、收起侧栏、代码换行、公式复制与新建论文模板。
- `catalog_topics.py`：新旧主题隔离、主题内搜索与统计、仅建档入口、主题直链与浏览器返回、列表偏好及 1440／900／375／320px 布局。
- `topic_readers.py`：检查首批两篇的完整块序列、原图、表格、公式复制、引用跳转、状态同步、目录和四种视口。
- `analysis_layout_regression.py`：脚本所列八篇既有解读的宽屏收起、四种窄视口、CSS 缩放、封面、图片加载与键盘操作，不含 Memory-R1 或本轮仅建档论文。
- `translation_boundaries.py`：多视口与缩放组合下，正文、行内公式与对照列的边界。
- `inline_notation_test.js`：常见下标、已有 TeX 与非数学标识符。

使用本机 Chrome 时设置 `PAPER_CHROMIUM_PATH` 为浏览器可执行文件绝对路径。仓库已接入 `.github/workflows/ci.yml` 自动运行静态校验、通用交付校验与 Playwright 浏览器回归测试。
