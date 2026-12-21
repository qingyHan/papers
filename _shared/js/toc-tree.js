(function () {
  "use strict";

  // 带公式的标题可提供适合纯文本目录的中文标签。
  function chineseLabel(node) {
    var attr = node.getAttribute("data-toc-label");
    if (attr && attr.trim()) return attr.trim();
    var zh = node.querySelector(".sec-zh, .heading-zh");
    if (zh) return (zh.textContent || "").replace(/^\s*\/\s*/, "").trim();
    return "";
  }

  function labelOf(node) {
    return chineseLabel(node) || (node.textContent || "").replace(/\s+/g, " ").trim();
  }

  // 依据编号与所在章节判断层级：同一 section 内的第二个标题视为下级。
  function levelOf(node, label, sectionId, seenSections) {
    if (/^\d+\.\d/.test(label) || /^[A-Za-z]\.\d/.test(label)) return 3;
    if (/^\d+[.、]?\s+/.test(label)) return 2;
    if (/^(附录|参考文献|references|appendix|致谢|伦理声明)/i.test(label)) return 2;
    if (node.tagName === "H2") {
      // 每个 section 的第一个 h2 是章节标题，其后同 section 的 h2 是内嵌小标题。
      return sectionId && seenSections.has(sectionId) ? 3 : 2;
    }
    return 3;
  }

  function anchorOf(node) {
    if (node.id) return node.id;
    var section = node.closest("section[id], article[id]");
    return section ? section.id : "";
  }

  // side 与 floating 使用同一份结构；嵌套层级用 ul.toc-sub 表达。
  window.buildReaderToc = function (side, floating, heads) {
    if (!side) return 0;
    side.innerHTML = "";
    var lastTop = null;
    var sub = null;
    var count = 0;
    var seenSections = new Set();

    (heads || []).forEach(function (node) {
      var id = anchorOf(node);
      var label = labelOf(node);
      if (!id || !label) return;
      // 以冒号或句号收尾的是行内提示语（如“数据集。”），不作为目录条目。
      if (/[：:。]$/.test(label)) return;

      var section = node.closest("section[id], article[id]");
      var sectionId = section ? section.id : "";
      var level = levelOf(node, label, sectionId, seenSections);

      var li = document.createElement("li");
      var link = document.createElement("a");
      link.href = "#" + id;
      link.textContent = label;
      link.title = label;
      li.appendChild(link);

      if (level === 3 && lastTop) {
        if (!sub) {
          sub = document.createElement("ul");
          sub.className = "toc-sub";
          lastTop.appendChild(sub);
        }
        li.className = "toc-h3";
        sub.appendChild(li);
      } else {
        side.appendChild(li);
        lastTop = li;
        sub = null;
        if (sectionId) seenSections.add(sectionId);
      }
      count += 1;
    });

    if (floating) floating.innerHTML = side.innerHTML;
    return count;
  };
})();
