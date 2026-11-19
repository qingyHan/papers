# A-Mem 原始 Figure 资源

本目录供双语翻译页和深度解读页共享。来源版本统一锁定为 **arXiv:2502.12110v11（2025-10-08）**。不得用 AI 重绘或手工重建的图像替代论文原图。

## 资源清单

| 文件 | 对应图 | PDF 页码 | 来源与说明 |
|---|---|---:|---|
| `figure-01-complete-p2.png` | Figure 1 | 2 | 从锁定 PDF 裁取，包含 (a)、(b) 子图标题，图注单独呈现 |
| `figure-01a-traditional-memory.jpg` | Figure 1(a) | 2 | 作者公开仓库原始图像；传统记忆系统 |
| `figure-01b-agentic-memory.jpg` | Figure 1(b) | 2 | 作者公开仓库原始图像；Agentic Memory |
| `figure-02-framework.jpg` | Figure 2 | 3 | 作者公开仓库原始架构图 |
| `figure-03-retrieval-k-sweep-p8.png` | Figure 3 | 8 | 从锁定 PDF 页面直接裁切图像区域，300 DPI；图注由双语页面单独呈现 |
| `figure-04-tsne-dialogues-1-2-p9.png` | Figure 4 | 9 | 从锁定 PDF 页面直接裁切图像区域，300 DPI；图注由双语页面单独呈现 |
| `figure-05-tsne-dialogues-3-10-p18.png` | Figure 5 | 18 | 从锁定 PDF 页面直接裁切图像区域，300 DPI；图注由双语页面单独呈现 |

## Figure 1、3–5 提取溯源

Figure 1、3–5 使用 `tools/extract_a_mem_figures.py` 从 `source/original.pdf` 直接栅格化图像区域，未重绘、未修改图中数据。原始英文图注不嵌入图片，而是在翻译页中与中文图注并列呈现，避免重复。提取参数、PDF SHA-256、页码、图注边界、裁切矩形、像素尺寸和各 PNG SHA-256 记录在 `extraction-manifest.json`。

执行命令：

```bash
python tools/extract_a_mem_figures.py \
  --pdf papers/a-mem-2502.12110/source/original.pdf \
  --output-dir papers/a-mem-2502.12110/assets/figures \
  --dpi 300
```

## 验收注意

- Figure 3 应包含五个任务子图 (a)–(e)，不应包含 Figure 3 的英文图注或下一张 Table 4 的标题／表格内容；原始图注在双语页面单独呈现。
- Figure 4 应包含 Dialogue 1–2 两个子图，不应把英文图注重复嵌入图片。
- Figure 5 应包含 Dialogue 3–10 八个子图，不应把英文图注重复嵌入图片。
- 若重新提取，需核对 manifest 与 PNG 哈希，并同步检查双语页和深度解读页的本地资源引用。
