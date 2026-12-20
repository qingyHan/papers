(function () {
  "use strict";
  var grid = document.getElementById("paper-grid");
  var cards = Array.from(grid.querySelectorAll(".paper-card"));
  var buttons = Array.from(document.querySelectorAll("[data-topic-filter]"));
  var search = document.getElementById("paper-search");
  var result = document.getElementById("result-count");
  var empty = document.getElementById("empty-state");
  var gridButton = document.getElementById("btn-grid");
  var listButton = document.getElementById("btn-list");
  var active = buttons.find(function (b) { return b.getAttribute("aria-pressed") === "true"; }) || buttons[0];
  var counters = { papers: "篇论文档案", translation: "份双语翻译", analysis: "份深度解读报告", qa: "份质量审查记录" };

  function topicFromURL() {
    var topic = new URL(window.location.href).searchParams.get("topic");
    return buttons.find(function (button) { return button.dataset.topicFilter === topic; }) || buttons[0];
  }
  active = topicFromURL();

  function belongs(card, topic) { return topic === "all" || card.dataset.topic === topic; }
  function update() {
    var topic = active.dataset.topicFilter;
    var scoped = cards.filter(function (card) { return belongs(card, topic); });
    var query = search.value.trim().toLocaleLowerCase();
    var visible = 0;
    cards.forEach(function (card) {
      var show = belongs(card, topic) && (!query || card.textContent.toLocaleLowerCase().includes(query));
      card.hidden = !show;
      if (show) visible++;
    });
    result.textContent = query ? "匹配 " + visible + " / " + scoped.length + " 篇" : "共 " + scoped.length + " 篇";
    empty.style.display = visible ? "none" : "block";
    document.getElementById("topic-title").textContent = active.dataset.title;
    document.getElementById("topic-description").textContent = active.dataset.description;
    buttons.forEach(function (button) {
      button.setAttribute("aria-pressed", String(button === active));
      button.querySelector("[data-topic-count]").textContent = cards.filter(function (card) {
        return belongs(card, button.dataset.topicFilter);
      }).length;
    });
    Object.keys(counters).forEach(function (key) {
      var count = key === "papers" ? scoped.length : scoped.filter(function (card) {
        var selector = key === "qa" ? 'a[href$="/qa.html"], a[href$="/QA_REPORT.md"]' : 'a[href$="/' + key + '/index.html"]:not([data-draft])';
        return !!card.querySelector(selector);
      }).length;
      var drafts = key === "analysis" || key === "translation" ? scoped.filter(function (card) {
        return !!card.querySelector('a[data-draft][href$="/' + key + '/index.html"]');
      }).length : 0;
      document.querySelector('[data-count="' + key + '"]').textContent = count + " " + counters[key]
        + (drafts ? " · " + drafts + " 份进行中" : "");
    });
  }
  buttons.forEach(function (button) {
    button.addEventListener("click", function () {
      active = button;
      var url = new URL(window.location.href);
      url.searchParams.set("topic", button.dataset.topicFilter);
      window.history.pushState(null, "", url);
      update();
    });
  });
  window.addEventListener("popstate", function () { active = topicFromURL(); update(); });
  search.addEventListener("input", update);

  function setView(mode) {
    var isList = mode === "list";
    grid.classList.toggle("list-view", isList);
    gridButton.classList.toggle("active", !isList);
    listButton.classList.toggle("active", isList);
    gridButton.setAttribute("aria-pressed", String(!isList));
    listButton.setAttribute("aria-pressed", String(isList));
    try { localStorage.setItem("paper_lab_view", mode); } catch (_) {}
  }
  gridButton.addEventListener("click", function () { setView("grid"); });
  listButton.addEventListener("click", function () { setView("list"); });
  try { if (localStorage.getItem("paper_lab_view") === "list") setView("list"); } catch (_) {}
  update();
})();
