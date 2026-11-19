(function () {
  "use strict";
  var pending = false;
  var BLOCK = ".formula, .mathbox, .math, .equation, .equation-block";

  function mathSource(block) {
    var display = block.matches(".math-display[data-latex]") ? block : block.querySelector(".math-display[data-latex]");
    if (display && display.dataset.latex) return display.dataset.latex;
    var doc = window.MathJax && window.MathJax.startup && window.MathJax.startup.document;
    if (!doc || !doc.getMathItemsWithin) return "";
    return doc.getMathItemsWithin(block)
      .filter(function (item) { return item.display && item.math; })
      .map(function (item) { return item.math; })
      .join("\n\n");
  }

  // 按钮定位在公式自身的容器上：翻译页的 .equation-block 用内部的 .math-display，
  // 解读页的 .formula / .mathbox / .math 本身就是公式框，避免按钮跑到公式外。
  function hostFor(block) {
    if (block.classList.contains("equation-block")) {
      return block.querySelector(".math-display") || block;
    }
    return block;
  }

  function addButton(block, latex) {
    var host = hostFor(block);
    if (!host || !latex || host.dataset.copyLatexReady) return;
    host.dataset.copyLatexReady = "true";
    host.classList.add("formula-copy-host");
    var button = document.createElement("button");
    button.type = "button";
    button.className = "formula-copy";
    button.textContent = "复制";
    button.setAttribute("aria-label", "复制公式的 LaTeX 源码");
    button.addEventListener("click", async function () {
      try {
        if (!navigator.clipboard || !navigator.clipboard.writeText) throw new Error("clipboard unavailable");
        await navigator.clipboard.writeText(latex);
        button.textContent = "已复制";
      } catch (error) {
        button.textContent = "复制失败";
      }
      setTimeout(function () { button.textContent = "复制"; }, 2000);
    });
    host.appendChild(button);
  }

  function scan() {
    pending = false;
    document.querySelectorAll(BLOCK).forEach(function (block) {
      addButton(block, mathSource(block));
    });
  }

  function schedule() {
    if (!pending) { pending = true; setTimeout(scan, 60); }
  }

  new MutationObserver(schedule).observe(document.body, { childList: true, subtree: true });
  if (window.MathJax && window.MathJax.startup && window.MathJax.startup.promise) {
    window.MathJax.startup.promise.then(schedule);
  }
  schedule();
})();
