(function () {
  "use strict";
  // Only convert the established variable forms; preserve pre-marked TeX and code verbatim.
  window.formatInlineNotation = function (value) {
    return String(value == null ? "" : value).split(/(\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\])/g).map(function (part) {
      if (/^\\[([]/.test(part)) return part;
      return part.replace(/(^|[^A-Za-z0-9_\\])((?:[A-Za-z]|page|segment|meta|Entry)_(?:\{[^{}]+\}|[A-Za-z0-9]+(?:-[A-Za-z]+)?)(?:\^[A-Za-z0-9]+)?|D\^\([a-z]\))/g, function (_, prefix, token) {
        var latex = token.replace(/^D\^\(([a-z])\)$/, "D^{($1)}");
        latex = latex.replace(/^([A-Za-z]+)_/, function (_, base) { return (base.length > 1 ? "\\mathit{" + base + "}" : base) + "_"; });
        latex = latex.replace(/_([A-Za-z0-9]+(?:-[A-Za-z]+)?)/, function (_, sub) { return "_{" + (sub.length > 1 && /^[A-Za-z-]+$/.test(sub) ? "\\mathrm{" + sub + "}" : sub) + "}"; });
        latex = latex.replace(/\^([A-Za-z0-9]+)/, function (_, sup) { return "^{" + (sup.length > 1 ? "\\mathrm{" + sup + "}" : sup) + "}"; });
        return prefix + "\\(" + latex + "\\)";
      });
    }).join("");
  };
  // 行内公式只在真正超出列宽时出现滚动条；2px 容差用于吸收亚像素取整。
  var scheduled = false;
  function markInlineOverflow() {
    scheduled = false;
    var nodes = document.querySelectorAll('.pair .cell p mjx-container:not([display="true"])');
    for (var i = 0; i < nodes.length; i += 1) {
      var node = nodes[i];
      var parent = node.parentElement;
      var style = parent ? getComputedStyle(parent) : null;
      var available = parent ? parent.clientWidth - parseFloat(style.paddingLeft) - parseFloat(style.paddingRight) : 0;
      // 只有公式被列宽钳制、且确实溢出时才滚动；短符号的字形外伸不算溢出。
      var clamped = available > 0 && node.getBoundingClientRect().width >= available - 2;
      node.classList.toggle('math-overflow', clamped && node.scrollWidth > node.clientWidth + 2);
    }
  }
  function scheduleOverflowCheck() {
    if (scheduled) return;
    scheduled = true;
    requestAnimationFrame(markInlineOverflow);
  }
  // 仅浏览器环境注册测量逻辑；纯 Node 下只导出 formatInlineNotation，便于单测。
  if (typeof document !== "undefined" && typeof window.addEventListener === "function") {
    window.addEventListener('load', scheduleOverflowCheck);
    window.addEventListener('resize', scheduleOverflowCheck);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(scheduleOverflowCheck);
    if (window.MathJax && MathJax.startup && MathJax.startup.promise) {
      MathJax.startup.promise.then(function () {
        scheduleOverflowCheck();
        setTimeout(scheduleOverflowCheck, 300);
      });
    }
    if ('MutationObserver' in window) {
      new MutationObserver(scheduleOverflowCheck).observe(document.documentElement, { childList: true, subtree: true });
    }
  }
})();
