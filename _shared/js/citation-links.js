(function () {
  "use strict";
  var scheduled = false;
  function annotate() {
    scheduled = false;
    var references = Array.from(document.querySelectorAll(".reference[id]"));
    if (!references.length) return;
    var numeric = new Map();
    references.forEach(function (ref) {
      var match = ref.id.match(/^ref-0*(\d+)$/);
      if (match) numeric.set(match[1], ref.id);
    });
    function authorTarget(citation) {
      var author = citation.match(/^\s*([A-Z][A-Za-z'’-]+)/);
      var year = citation.match(/\b((?:19|20)\d{2}[a-z]?)\b/);
      if (!author || !year) return null;
      var surname = author[1].toLowerCase();
      var hits = references.filter(function (ref) {
        var text = (ref.querySelector('.cell') || ref).textContent.toLowerCase();
        var authorHead = ref.id === 'references-001' ? text : text.split(/[,.;\n]/, 1)[0];
        var words = authorHead.match(/[a-z]+/g) || [];
        var exactYear = new RegExp("\\b" + year[1].toLowerCase() + "(?![a-z0-9])");
        return words.includes(surname) && exactYear.test(text);
      });
      return hits.length === 1 ? hits[0].id : null;
    }
    document.querySelectorAll('.pair:not(.reference):not(.code-pair) .cell p').forEach(function (paragraph) {
      var walker = document.createTreeWalker(paragraph, NodeFilter.SHOW_TEXT);
      var nodes = [];
      while (walker.nextNode()) nodes.push(walker.currentNode);
      nodes.forEach(function (node) {
        if (node.parentElement.closest('a, code, pre, mjx-container, .citation')) return;
        var text = node.nodeValue;
        var regex = /\[(\d+(?:\s*,\s*\d+)*)\]|\(([^()]*[A-Z][A-Za-z'’-]+[^()]*\b(?:19|20)\d{2}[a-z]?[^()]*)\)/g;
        var match, last = 0, fragment = document.createDocumentFragment(), changed = false;
        while ((match = regex.exec(text))) {
          var pieces = match[1] ? match[1].split(/(\s*,\s*)/) : match[2].split(/(\s*;\s*|,\s*(?=[A-Z][A-Za-z'’-]+(?:\s|,)))/);
          var targets = pieces.map(function (piece) { return match[1] ? numeric.get(piece.trim()) : authorTarget(piece); });
          var looksLikeCitation = match[2] && pieces.some(function (piece) {
            return /^\s*[A-Z][A-Za-z'’-]+(?:\s+et al\.|\s+(?:and|&)\s+[A-Z][A-Za-z'’-]+)?\s*,?\s+(?:19|20)\d{2}[a-z]?/.test(piece);
          });
          if (!targets.some(Boolean) && !looksLikeCitation) continue;
          fragment.appendChild(document.createTextNode(text.slice(last, match.index)));
          var group = document.createElement('span'); group.className = 'citation';
          group.appendChild(document.createTextNode(match[1] ? '[' : '('));
          pieces.forEach(function (piece, i) {
            if (!targets[i]) group.appendChild(document.createTextNode(piece));
            else { var a = document.createElement('a'); a.href = '#' + targets[i]; a.textContent = piece; a.title = '跳转到参考文献'; group.appendChild(a); }
          });
          group.appendChild(document.createTextNode(match[1] ? ']' : ')'));
          fragment.appendChild(group); last = regex.lastIndex; changed = true;
        }
        if (changed) { fragment.appendChild(document.createTextNode(text.slice(last))); node.replaceWith(fragment); }
      });
    });
  }
  if (document.documentElement.hasAttribute("data-reader-math")) {
    // MathJax holds references to the original text nodes while typesetting.
    if (document.documentElement.dataset.mathState) annotate();
    else document.addEventListener("reader-math-settled", annotate, { once: true });
    return;
  }
  function schedule() { if (!scheduled) { scheduled = true; setTimeout(annotate, 150); } }
  new MutationObserver(schedule).observe(document.body, { childList: true, subtree: true });
  schedule();
})();
