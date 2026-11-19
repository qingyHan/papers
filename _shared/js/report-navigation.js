(function(){
  "use strict";
  var root = document.querySelector(".wrap,.layout,.shell");
  var side = document.querySelector(".sidebar,.layout>aside,.layout>.toc,.shell>aside");
  var source = document.getElementById("toc") || document.querySelector(".sidebar .nav,.layout>aside nav,.layout>.toc ol,.shell>aside ol");
  if (!root || !side) return;

  // 1. 侧边栏折叠按钮
  if (!side.querySelector(".sidebar-toggle")) {
    var head = side.querySelector(".sidebar-head");
    if (!head) {
      head = document.createElement("div");
      head.className = "sidebar-head";
      var first = side.firstElementChild;
      if (first) side.insertBefore(head, first);
      else side.appendChild(head);
    }
    var title = head.querySelector(".side-title") || head.querySelector("h2") || head.querySelector(".brand");
    if (!title) {
      title = document.createElement("span");
      title.className = "side-title";
      title.textContent = "章节目录";
      head.appendChild(title);
    }
    var toggle = document.createElement("button");
    toggle.type = "button";
    toggle.className = "sidebar-toggle";
    toggle.setAttribute("aria-expanded", "true");
    toggle.setAttribute("aria-label", "折叠或展开目录");
    toggle.innerHTML = '<span class="toggle-label">收起目录</span><span aria-hidden="true">‹</span>';
    head.appendChild(toggle);
  }
  var toggle = side.querySelector(".sidebar-toggle");
  toggle.addEventListener("click", function() {
    var collapsed = root.classList.toggle("toc-collapsed");
    toggle.setAttribute("aria-expanded", String(!collapsed));
    var label = toggle.querySelector(".toggle-label");
    if (label) label.textContent = collapsed ? "展开目录" : "收起目录";
    var icon = toggle.querySelector("span[aria-hidden]");
    if (icon) icon.textContent = collapsed ? "›" : "‹";
  });

  // 2. 浮动目录控制（左上角 FAB 与展开抽屉）
  var fab = document.getElementById("toc-fab");
  var panel = document.getElementById("floating-toc-panel") || document.getElementById("floating");
  var floating = document.getElementById("floating-toc") || document.getElementById("floating-list");

  if (!fab) {
    fab = document.createElement("button");
    fab.type = "button";
    fab.id = "toc-fab";
    fab.className = "toc-fab";
    fab.innerHTML = '<span aria-hidden="true">☷</span><span>目录</span>';
    fab.setAttribute("aria-expanded", "false");
    document.body.appendChild(fab);
  }

  if (!panel) {
    panel = document.createElement("aside");
    panel.id = "floating-toc-panel";
    panel.className = "floating-toc-panel";
    panel.hidden = true;
    panel.setAttribute("aria-label", "浮动章节目录");
    var head2 = document.createElement("div");
    head2.className = "floating-toc-head";
    var title2 = document.createElement("strong");
    title2.textContent = "页面目录";
    var closeBtn = document.createElement("button");
    closeBtn.type = "button";
    closeBtn.id = "toc-close";
    closeBtn.setAttribute("aria-label", "关闭目录");
    closeBtn.textContent = "×";
    head2.append(title2, closeBtn);
    floating = document.createElement("ul");
    floating.id = "floating-toc";
    panel.append(head2, floating);
    document.body.appendChild(panel);
  } else {
    floating = floating || panel.querySelector("#floating-toc, #floating-list, ul");
    if (!floating) {
      floating = document.createElement("ul");
      floating.id = "floating-toc";
      panel.appendChild(floating);
    }
  }

  // 构建目录列表：统一交给 toc-tree.js，保证与翻译页相同的中文标签和两级缩进。
  function headingId(h) {
    if (h.id) return h.id;
    var sec = h.closest("section[id]");
    return sec ? sec.id : "";
  }

  function build() {
    var hs = [].slice.call(document.querySelectorAll("main h2, main h3, #report h2, #report h3"));
    if (!hs.length) return;

    // 只为缺少锚点的 h3 生成 id；h2 直接复用所属 section 的 id，避免重复 id。
    hs.forEach(function(h, i) {
      if (!h.id && h.tagName === "H3") h.id = "toc-heading-" + (i + 1);
    });

    if (window.buildReaderToc) {
      window.buildReaderToc(source, floating, hs);
      return;
    }

    if (source) source.innerHTML = "";
    if (floating) floating.innerHTML = "";

    hs.forEach(function(h, i) {
      var id = headingId(h);
      if (!id) return;
      var li = document.createElement("li");
      if (h.tagName === "H3") li.className = "toc-h3 sub";
      var a = document.createElement("a");
      a.href = "#" + id;
      a.textContent = h.textContent.trim();
      li.appendChild(a);
      if (source) source.appendChild(li);
      if (floating) floating.appendChild(li.cloneNode(true));
    });
  }

  function closeDrawer(focus) {
    panel.hidden = true;
    fab.setAttribute("aria-expanded", "false");
    if (focus) fab.focus();
  }

  function openDrawer() {
    panel.hidden = false;
    fab.setAttribute("aria-expanded", "true");
    var c = document.getElementById("toc-close");
    if (c) c.focus();
  }

  fab.addEventListener("click", function(e) {
    e.stopPropagation();
    panel.hidden ? openDrawer() : closeDrawer(false);
  });

  panel.addEventListener("click", function(e) {
    e.stopPropagation();
    if (e.target.closest("#toc-close")) closeDrawer(true);
    else if (e.target.closest("a")) closeDrawer(false);
  });

  document.addEventListener("click", function(e) {
    if (!panel.hidden && !panel.contains(e.target) && !fab.contains(e.target)) {
      closeDrawer(false);
    }
  });

  document.addEventListener("keydown", function(e) {
    if (e.key === "Escape" && !panel.hidden) closeDrawer(true);
  });

  // 活动章节观察
  function active(id) {
    var targets = [source, floating].filter(Boolean);
    targets.forEach(function(list) {
      list.querySelectorAll("a").forEach(function(a) {
        if (a.getAttribute("href") === "#" + id || a.hash === "#" + id) {
          a.setAttribute("aria-current", "location");
        } else {
          a.removeAttribute("aria-current");
        }
      });
    });
  }

  var io = ("IntersectionObserver" in window) ? new IntersectionObserver(function(entries) {
    entries.forEach(function(e) {
      if (e.isIntersecting) active(headingId(e.target));
    });
  }, { rootMargin: "-12% 0px -78% 0px" }) : null;

  // 仅在标题集合变化时重建目录；公式排版等正文变动不会反复重排目录。
  var lastSignature = null;

  function headingNodes() {
    return [].slice.call(document.querySelectorAll("main h2, main h3, #report h2, #report h3"));
  }

  function buildAndObserve(force) {
    var hs = headingNodes();
    var signature = hs.map(function(h) {
      return headingId(h) + ":" + (h.textContent || "").trim();
    }).join("|");
    if (!force && signature === lastSignature) return;
    lastSignature = signature;
    build();
    hs.forEach(function(h) {
      if (io) io.observe(h);
    });
  }

  buildAndObserve(true);

  var mainEl = document.querySelector("main, #report");
  if (mainEl && "MutationObserver" in window) {
    var pending = false;
    new MutationObserver(function() {
      if (pending) return;
      pending = true;
      requestAnimationFrame(function() {
        pending = false;
        buildAndObserve();
      });
    }).observe(mainEl, { childList: true, subtree: true });
  }

  // 3. 右下角 SVG 环形阅读进度条与回顶组件
  var backtop = document.getElementById("backtop");
  if (!backtop) {
    backtop = document.createElement("button");
    backtop.id = "backtop";
    backtop.className = "progress-fab";
    backtop.setAttribute("aria-label", "返回顶部");
    backtop.setAttribute("title", "返回顶部");
    document.body.appendChild(backtop);
  } else {
    backtop.classList.add("progress-fab");
  }

  if (!backtop.querySelector(".progress-ring")) {
    backtop.innerHTML = '<svg class="progress-ring" viewBox="0 0 64 64" aria-hidden="true"><circle class="progress-ring-bg" cx="32" cy="32" r="28"></circle><circle class="progress-ring-fill" cx="32" cy="32" r="28"></circle></svg><span id="progress-label" class="progress-label">↑</span>';
  }

  var label = backtop.querySelector(".progress-label") || document.getElementById("progress-label");
  var ring = backtop.querySelector(".progress-ring-fill");
  if (ring && label) {
    var radius = 28;
    var circumference = 2 * Math.PI * radius;
    var hovering = false;
    var idleTimer = null;
    ring.style.strokeDasharray = circumference + " " + circumference;

    function progress() {
      var rootEl = document.documentElement;
      var max = Math.max(1, rootEl.scrollHeight - window.innerHeight);
      return Math.max(0, Math.min(100, Math.round((window.scrollY || rootEl.scrollTop) / max * 100)));
    }

    function renderProgress() {
      var pct = progress();
      ring.style.strokeDashoffset = String(circumference - (pct / 100) * circumference);
      if (backtop.classList.contains("show-percent")) {
        label.textContent = pct + "%";
      } else {
        label.textContent = "↑";
      }
    }

    function showPercentTemporarily() {
      backtop.classList.add("show-percent");
      renderProgress();
      clearTimeout(idleTimer);
      idleTimer = setTimeout(function() {
        if (!hovering) {
          backtop.classList.remove("show-percent");
          renderProgress();
        }
      }, 900);
    }

    window.addEventListener("scroll", function() {
      backtop.style.display = window.scrollY > 160 ? "grid" : "none";
      renderProgress();
      showPercentTemporarily();
    }, { passive: true });

    backtop.addEventListener("mouseenter", function() {
      hovering = true;
      backtop.classList.add("show-percent");
      renderProgress();
    });

    backtop.addEventListener("mouseleave", function() {
      hovering = false;
      backtop.classList.remove("show-percent");
      renderProgress();
    });

    backtop.addEventListener("click", function() {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });

    renderProgress();
  }

  if (location.hash) {
    var target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (target) active(target.id);
  }
})();
