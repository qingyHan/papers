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
})();
