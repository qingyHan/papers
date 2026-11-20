# 阶段 1 复核：建档与版本锁定

复核日期：2026-11-20。对照 `docs/WORKFLOW.md` 阶段 1、`docs/DELIVERY.md` 第 2 节与第 6 节、`templates/INTAKE.md`，并以 `papers/simplemem-2601.02553/metadata.json` 的字段完整度为参照。

## 核对过的身份事实

- 标题、9 位作者、上标机构、†‡§ 标记、邮箱，均来自锁定 PDF 第 1 页。
- 页眉：Findings of ACL 2026，pages 41622–41652，July 2–7, 2026。
- 物理页数 31；字节数 812,743；SHA-256 `2f4c0b4f…1d2a1e`；Git blob `1df191db…bd7ef892`。
- `source/original.pdf` 与 `papers_pdf_original/From Storage to Experience-acl.2069.pdf` 逐字节相同。用户原件未改名、未改写。
- 脚注中的资源列表：`https://github.com/FeishuLuo/Evolving-LLM-Agent-Memory-Survey`。

## 发现并已处理的问题

1. 档案起初没有 `metadata.json`。已按 schema v2 写上，五项 `display` 顺序与 `docs/DELIVERY.md` 一致。
2. 接入记录把 DOI 和会议城市写得像 PDF 事实。DOI 不在锁定 PDF 里，已改成外部著录并写明证据边界；会议城市不写入 metadata。
3. arXiv:2605.06716 是 2026-05-07 预印本，不是本 PDF。metadata 只把它放在 `related_preprint`，`version_note` 禁止混用正文。
4. 翻译、解读、人工审校、浏览器验收和实验复现都还没有完成阶段复核。workflow 状态保持 `not_started` / `not_recorded` / `not_run`，不提前写成 `cross_checked`。

## 仍开放

- 翻译块总数要等阶段 2 结束后回写 `total_blocks`。
- Anthology 下载件没有与本地 PDF 做逐字节比对，所以不声称“与线上 PDF 字节相同”。
