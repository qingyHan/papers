(function () {
  "use strict";

  var reader = document.documentElement;
  window.MathJax.startup = { typeset: false };
  var loaded = new Promise(function (resolve) {
    document.addEventListener("DOMContentLoaded", resolve, { once: true });
  });

  function showUnavailable(root) {
    var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    var nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    nodes.forEach(function (node) {
      if (node.parentElement.closest("code, pre, mjx-container")) return;
      var pattern = /\\\[([\s\S]*?)\\\]|\\\(([\s\S]*?)\\\)/g;
      var match;
      var end = 0;
      var fragment = document.createDocumentFragment();
      while ((match = pattern.exec(node.data))) {
        fragment.append(node.data.slice(end, match.index));
        var placeholder = document.createElement("span");
        placeholder.className = "reader-math-unavailable";
        placeholder.textContent = "[公式未显示]";
        fragment.append(placeholder);
        end = pattern.lastIndex;
      }
      if (end) {
        fragment.append(node.data.slice(end));
        node.replaceWith(fragment);
      }
    });

    var notice = document.createElement("p");
    notice.className = "reader-math-unavailable";
    notice.setAttribute("role", "status");
    notice.textContent = "公式排版未完成。可刷新页面，或在原始 PDF 中查看公式。";
    root.prepend(notice);
  }

  function markScrollable(root) {
    root.querySelectorAll("mjx-container").forEach(function (node) {
      var scrolls = node.scrollWidth > node.clientWidth + 2;
      node.classList.toggle("reader-math-scroll", scrolls);
      if (scrolls) node.tabIndex = 0;
      else node.removeAttribute("tabindex");
    });
  }

  window.typesetReaderMath = async function (root) {
    try {
      await loaded;
      var math = window.MathJax;
      if (!math.startup.promise) throw new Error("MathJax failed to load");
      await math.startup.promise;
      await math.typesetPromise([root]);
      reader.dataset.mathState = "ready";
      markScrollable(root);
      if (document.fonts) document.fonts.ready.then(function () { markScrollable(root); });
      var frame;
      window.addEventListener("resize", function () {
        cancelAnimationFrame(frame);
        frame = requestAnimationFrame(function () { markScrollable(root); });
      });
    } catch (error) {
      reader.dataset.mathState = "unavailable";
      showUnavailable(root);
      console.warn("MathJax typeset error:", error);
    } finally {
      document.dispatchEvent(new Event("reader-math-settled"));
    }
  };

  if (reader.dataset.readerMath === "static") {
    loaded.then(function () { window.typesetReaderMath(document.querySelector("main")); });
  }
})();
