(function () {
  "use strict";
  var cards = Array.from(document.querySelectorAll(".paper-card[data-paper-id]"));
  var counters = { papers: "篇论文档案", translation: "份双语翻译", analysis: "份深度解读报告", qa: "份质量审查报告" };
  var LEVEL = { completed: "pill-completed", "in-progress": "pill-in-progress", "not-started": "pill-not-started" };

  // 由机器状态推导三色等级，避免颜色与 metadata 脱节。
  function levelFor(key, workflow) {
    if (!workflow) return "not-started";
    if (key === "source") return workflow.source_identity.state === "verified" ? "completed" : "not-started";
    if (key === "analysis") {
      var analysis = workflow.analysis || {};
      if (analysis.completion !== "complete") return "not-started";
      return ["cross_checked", "human_reviewed"].indexOf(analysis.evidence_review) >= 0 ? "completed" : "in-progress";
    }
    if (key === "translation") {
      var translation = workflow.translation || {};
      if (translation.completion !== "complete") return "not-started";
      return ["cross_checked", "human_reviewed"].indexOf(translation.review_level) >= 0 ? "completed" : "in-progress";
    }
    if (key === "review" || key === "human_review") {
      var state = (workflow.human_academic_review || {}).state;
      if (state === "completed") return "completed";
      return state === "partially_completed" || state === "pending_independent_signoff" ? "in-progress" : "not-started";
    }
    if (key === "browser") {
      var browser = (workflow.browser_acceptance || {}).state;
      if (browser === "passed") return "completed";
      return browser === "failed" ? "in-progress" : "not-started";
    }
    return "not-started";
  }

  Object.keys(counters).forEach(function (key) {
    var element = document.querySelector('[data-count="' + key + '"]');
    if (!element) return;
    var count = key === "papers" ? cards.length : cards.filter(function (card) {
      var selector = key === "qa" ? 'a[href$="/qa.html"], a[href$="/QA_REPORT.md"]' : 'a[href$="/' + key + '/index.html"]';
      return !!card.querySelector(selector);
    }).length;
    element.textContent = count + " " + counters[key];
  });

  var LABELS = { analysis: "深度解读", translation: "双语翻译", review: "审查检验" };

  cards.forEach(async function (card) {
    try {
      var response = await fetch("papers/" + encodeURIComponent(card.dataset.paperId) + "/metadata.json", { cache: "no-store" });
      if (!response.ok) throw new Error("HTTP " + response.status);
      var metadata = await response.json();
      card.querySelectorAll("[data-status]").forEach(function (pill) {
        var key = pill.dataset.status;
        var displayKey = key === "review" ? "human_review" : key;
        var value = metadata.workflow_status.display[displayKey];
        if (typeof value !== "string") throw new Error("missing display status");
        var detail = (LABELS[key] || "") + "：" + value;
        pill.setAttribute("title", detail);
        pill.setAttribute("aria-label", detail);
        pill.classList.remove("pill-completed", "pill-in-progress", "pill-not-started");
        pill.classList.add(LEVEL[levelFor(key, metadata.workflow_status)]);
      });
    } catch (error) {
      console.warn("论文状态加载失败：", card.dataset.paperId, error);
    }
  });
})();
