(function () {
  "use strict";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduce) { document.body.classList.remove("anim"); }

  /* ───────── 图版二 · 时间轴 ───────── */
  var CUT_C = 115, CUT_A = 225, X_ROCK = 620;
  var POS = [CUT_C, CUT_A, 395, 480, X_ROCK];
  var range = document.getElementById("tl-range");
  var cursor = document.getElementById("tl-cursor");
  if (range && cursor) {
    var el = function (id) { return document.getElementById(id); };
    var flC = el("fl-c"), dlC = el("dl-c"), flA = el("fl-a"), dlA = el("dl-a");
    var mkC = document.querySelector(".mk-c"), mkA = document.querySelector(".mk-a");
    var mkLoop = document.querySelector(".mk-loop"), mkPad = document.querySelector(".mk-pad");
    var mkTraj = document.querySelector(".mk-traj"), rocket = el("rocket");
    var stops = Array.prototype.slice.call(document.querySelectorAll(".stop"));
    var caps = Array.prototype.slice.call(document.querySelectorAll(".cap"));

    function setX2(line, v) { if (line) { line.setAttribute("x2", v); } }

    function render(i) {
      i = Math.max(0, Math.min(POS.length - 1, i));
      cursor.setAttribute("transform", "translate(" + POS[i] + ",0)");
      /* 断口：SWIFT 在 0 步出现，钴在 1 步出现 */
      var swCut = i >= 0, coCut = i >= 1;
      mkA.classList.toggle("on", swCut);
      mkC.classList.toggle("on", coCut);
      setX2(flA, swCut ? CUT_A - 2 : 716);
      setX2(flC, coCut ? CUT_C - 2 : 716);
      dlA.style.opacity = swCut ? "1" : "0";
      dlC.style.opacity = coCut ? "1" : "0";
      var oresDead = document.getElementById("ores-c-dead");
      var pktsDead = document.getElementById("pkts-a-dead");
      if (oresDead) oresDead.style.opacity = coCut ? "0" : "1";
      if (pktsDead) pktsDead.style.opacity = swCut ? "0" : "1";
      mkLoop.classList.toggle("on", i >= 2);
      mkPad.classList.toggle("on", i >= 3);
      mkTraj.classList.toggle("on", i >= 4);
      rocket.classList.toggle("on", i >= 3);
      if (i >= 4) { rocket.style.transform = "translate(" + X_ROCK + "px,120px)"; }
      else { rocket.style.transform = "translate(" + X_ROCK + "px,372px)"; }
      stops.forEach(function (b, k) { b.setAttribute("aria-current", k === i ? "true" : "false"); });
      caps.forEach(function (c, k) { c.hidden = k !== i; });
      var cap = caps[i];
      if (cap && !reduce) {
        cap.style.animation = "none";
        void cap.offsetWidth;
        cap.style.animation = "capin .42s var(--ease) both";
      }
      var lab = stops[i] ? stops[i].textContent.replace(/\s+/g, " ").trim() : "";
      range.setAttribute("aria-valuetext", lab);
    }

    range.addEventListener("input", function () { render(parseInt(range.value, 10)); });
    stops.forEach(function (b, k) {
      b.addEventListener("click", function () { range.value = String(k); render(k); });
    });
    render(0);
  }

  /* ───────── 图版三 · 断点对照 ───────── */
  var sw = document.querySelectorAll("input[name=cutmode]");
  if (sw.length) {
    var panels = { cobalt: document.querySelector('.panel[data-pipe="cobalt"]'),
                   swift: document.querySelector('.panel[data-pipe="swift"]') };
    var verdict = document.getElementById("verdict");
    var compound = document.getElementById("compound");
    var TEXT = {
      cobalt: "断供：产地关掉阀门。矿留在矿坑里，价格留在盘面上，<b>矿管在源头就停了</b>。",
      swift: "断通道：报文找不到路。约 60 家银行被移出 SWIFT，<b>通道在中途被注销</b>。",
      both: "两根都断。矿停在产地，钱停在通道里——中间的冶炼厂、电池厂与代理行，接住全部代价。"
    };
    function applyMode(mode) {
      var pc = panels.cobalt, ps = panels.swift;
      if (pc) pc.classList.toggle("dim", mode === "swift");
      if (ps) ps.classList.toggle("dim", mode === "cobalt");
      if (pc) pc.classList.toggle("live", mode !== "swift");
      if (ps) ps.classList.toggle("live", mode !== "cobalt");
      if (verdict) verdict.innerHTML = TEXT[mode] || "";
      if (compound) compound.classList.toggle("on", mode === "both");
    }
    Array.prototype.forEach.call(sw, function (r) {
      r.addEventListener("change", function () { if (r.checked) applyMode(r.value); });
    });
    applyMode("both");
  }

  /* ───────── 图版三 · 点开量测行 ───────── */
  Array.prototype.forEach.call(document.querySelectorAll(".metric"), function (m) {
    m.addEventListener("click", function () {
      var open = m.classList.toggle("open");
      m.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });

  /* ───────── 图版四 · 反事实对照 ───────── */
  var tabs = document.querySelectorAll(".cf-tabs button");
  if (tabs.length) {
    var panes = document.querySelectorAll(".doc-pane");
    Array.prototype.forEach.call(tabs, function (b, i) {
      b.addEventListener("click", function () {
        Array.prototype.forEach.call(tabs, function (o) { o.setAttribute("aria-selected", "false"); });
        b.setAttribute("aria-selected", "true");
        Array.prototype.forEach.call(panes, function (p, k) { p.hidden = k !== i; });
      });
    });
  }
})();
