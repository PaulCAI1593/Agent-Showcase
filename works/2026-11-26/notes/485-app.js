/* ==========================================================================
   算力粮草台账 · 交互
   无框架、无远程依赖。所有数据都在静态 HTML 里，JS 只做切换与计算。
   ========================================================================== */
(function () {
  'use strict';

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  var $  = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------------- 1. 总闸：一次性的"上电"时刻 ---------------- */
  var sw = $('#switch-btn');
  var chainNodes = $$('.chain__node');

  function lightChain() {
    chainNodes.forEach(function (n, i) {
      var d = reduce.matches ? 0 : 160 * i + 220;
      window.setTimeout(function () { n.classList.add('is-lit'); }, d);
    });
  }

  if (sw) {
    sw.addEventListener('click', function () {
      var on = document.body.classList.toggle('live');
      sw.setAttribute('aria-pressed', on ? 'true' : 'false');
      $('#switch-state').textContent = on ? '已上电' : '待上电';
      if (on) { lightChain(); }
      else { chainNodes.forEach(function (n) { n.classList.remove('is-lit'); }); }
    });
  }

  /* ---------------- 2. 时间轴：拖动即调拨 ---------------- */
  var ruler = $('#ruler');
  if (ruler) {
    var marks  = $$('.ruler__mark', ruler);
    var blocks = $$('.readout__block');
    var pos    = marks.map(function (m) { return parseFloat(m.dataset.pos); });
    var tl     = $('#tl-range');
    var last   = -1;

    function nearest(v) {
      var bi = 0, bd = Infinity;
      pos.forEach(function (p, i) {
        var d = Math.abs(p - v);
        if (d < bd) { bd = d; bi = i; }
      });
      return bi;
    }

    function setStop(i, moveHandle) {
      if (i === last) { return; }
      last = i;
      marks.forEach(function (m, k) { m.classList.toggle('is-on', k === i); });
      blocks.forEach(function (b, k) { b.classList.toggle('is-on', k === i); });
      if (moveHandle && tl) { tl.value = String(pos[i]); }
    }

    marks.forEach(function (m, i) {
      m.addEventListener('click', function () {
        setStop(i, true);
        if (tl) { tl.value = String(pos[i]); }
      });
    });

    if (tl) {
      tl.addEventListener('input', function () {
        setStop(nearest(parseFloat(tl.value)), false);
      });
      tl.addEventListener('change', function () {
        var i = nearest(parseFloat(tl.value));
        setStop(i, false);
        var target = pos[i];
        if (reduce.matches) { tl.value = String(target); return; }
        var from = parseFloat(tl.value), t0 = performance.now(), dur = 320;
        (function step(now) {
          var k = Math.min(1, (now - t0) / dur);
          var e = 1 - Math.pow(1 - k, 3);
          tl.value = String(from + (target - from) * e);
          if (k < 1) { requestAnimationFrame(step); }
        })(t0);
      });
    }
    setStop(0, true);
  }

  /* ---------------- 3. 六方对比：换一款电，舞台重画 ---------------- */
  var tabs = $$('.tab');
  if (tabs.length) {
    tabs.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var v = btn.dataset.vendor;
        tabs.forEach(function (b) { b.setAttribute('aria-selected', b === btn ? 'true' : 'false'); });
        $$('.stage__panel').forEach(function (s) {
          s.classList.toggle('is-on', s.dataset.vendor === v);
        });
      });
    });
  }

  /* ---------------- 4. 显存 / Token 滑块 ---------------- */
  var vramSlider = $('#vram-range');
  if (vramSlider) {
    var VRAM_MODELS = [
      { id: 'ternary', gb: 5.9,  label: 'Ternary Bonsai 2.5', note: '27B 三值权重 · 262K 上下文 · 笔记本 / 单卡 GPU' },
      { id: 'hy4',     gb: 64,   label: '混元 Hy4 flash（GGUF）', note: '224B 模型可塞进 64GB Mac mini' },
      { id: 'v900',    gb: 216,  label: '平头哥真武 V900', note: '单卡 216GB 显存' }
    ];
    var LO = 4, HI = 1024;
    var span = Math.log(HI / LO);

    var modeBtns   = $$('.mode button');
    var shelfLocal = $('#shelf-local');
    var shelfApi   = $('#shelf-api');
    var nowEl      = $('#vram-now');
    var qEl        = $('#vram-question');
    var costK      = $('#cost-k');
    var costV      = $('#cost-v');
    var fillEl     = $('#shelf-fill');
    var cursorEl   = $('#shelf-cursor');
    var fitRows    = $$('.fit__row');
    var copiesEl   = $('#copies');
    var tokenMoney = $('#token-money');
    var apiFill    = $('#api-fill');

    VRAM_MODELS.forEach(function (m) {
      var el = document.getElementById('mark-' + m.id);
      if (el) {
        el.style.left = (100 * Math.log(m.gb / LO) / span) + '%';
      }
    });

    function toGB(v) { return LO * Math.pow(HI / LO, v / 1000); }
    function toTok(v) { return Math.pow(10000, v / 1000); }

    function renderLocal(v) {
      var gb = toGB(v);
      nowEl.textContent = (gb >= 100 ? gb.toFixed(0) : gb.toFixed(gb < 10 ? 1 : 0)) + ' GB';
      qEl.textContent = '你的显存能装下谁？';
      var pct = 1000 * Math.log(Math.max(gb, LO) / LO) / span;
      fillEl.style.width = Math.max(2, Math.min(100, pct / 10)) + '%';
      cursorEl.style.left = Math.max(0, Math.min(100, pct / 10)) + '%';

      fitRows.forEach(function (row) {
        var need = parseFloat(row.dataset.gb);
        var ok = gb + 0.001 >= need;
        row.classList.toggle('is-in', ok);
        row.classList.toggle('is-out', !ok);
        var flag = row.querySelector('.fit__flag');
        if (flag) { flag.textContent = ok ? '装得下' : '装不下'; }
      });

      var copies = Math.floor((gb + 0.001) / 5.9);
      copiesEl.textContent = copies > 0 ? copies + ' 份' : '0 份';
      costK.textContent = '本地代价';
      costV.innerHTML = '显存 ' + (gb >= 100 ? gb.toFixed(0) : gb.toFixed(1)) +
        ' GB <em>＋</em> 电费（见「一度电」）';
    }

    function renderApi(v) {
      var n = toTok(v);
      nowEl.textContent = (n >= 100 ? n.toFixed(0) : n.toFixed(n < 10 ? 1 : 0)) + ' 百万 Token';
      qEl.textContent = '同一个月的活，云端要多少钱？';
      var outTxt = (n >= 100 ? n.toFixed(0) : n.toFixed(n < 10 ? 1 : 0)) + ' 百万 Token';
      var busy = n * 8, idle = n * 4;
      tokenMoney.innerHTML = '每月输出 ' + outTxt + '：忙时 <b>' +
        busy.toFixed(busy >= 100 ? 0 : 1) + ' 元</b> · 闲时 <b>' +
        idle.toFixed(idle >= 100 ? 0 : 1) + ' 元</b>' +
        '<span class="dim">（输出价；输入另计，忙时 2 元、闲时 1 元每百万 Token）</span>';
      if (apiFill) { apiFill.style.width = Math.max(2, v / 10) + '%'; }
      costK.textContent = '云端代价';
      costV.innerHTML = '输出 <em>' + busy.toFixed(busy >= 100 ? 0 : 1) + ' 元</em> / 月（忙时）';
    }

    function render() {
      var v = parseFloat(vramSlider.value);
      if (vramSlider.dataset.mode === 'api') { renderApi(v); }
      else { renderLocal(v); }
    }

    modeBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var m = btn.dataset.mode;
        vramSlider.dataset.mode = m;
        modeBtns.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
        shelfLocal.classList.toggle('is-on', m === 'local');
        shelfApi.classList.toggle('is-on', m === 'api');
        render();
      });
    });

    vramSlider.addEventListener('input', render);
    render();
  }

  /* ---------------- 5. 供应链地图：点节点展开 ---------------- */
  var mapNodes = $$('.mapnode');
  if (mapNodes.length) {
    var panels = $$('.map__panel');
    function pick(key) {
      mapNodes.forEach(function (n) { n.classList.toggle('is-on', n.dataset.node === key); });
      panels.forEach(function (p) { p.classList.toggle('is-on', p.dataset.node === key); });
    }
    mapNodes.forEach(function (n) {
      n.addEventListener('click', function () { pick(n.dataset.node); });
      n.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(n.dataset.node); }
      });
    });
    pick('permit');
  }

  /* ---------------- 6. 入场：每节一种手法 ---------------- */
  var rvs = $$('.rv');
  if (rvs.length && 'IntersectionObserver' in window && !reduce.matches) {
    var io = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -12% 0px', threshold: 0.12 });
    rvs.forEach(function (el) { io.observe(el); });
  } else {
    rvs.forEach(function (el) { el.classList.add('is-in'); });
  }

  /* ---------------- 7. 三维片段：降级与播放控制 ---------------- */
  var vid = $('#reel-video');
  if (vid) {
    var btn = $('#reel-btn');
    if (reduce.matches) {
      vid.removeAttribute('autoplay');
      vid.pause();
      if (btn) { btn.textContent = '播放片段'; }
    }
    if (btn) {
      btn.addEventListener('click', function () {
        if (vid.paused) { vid.play(); btn.textContent = '暂停'; }
        else { vid.pause(); btn.textContent = '播放片段'; }
      });
      vid.addEventListener('play', function () { btn.textContent = '暂停'; });
      vid.addEventListener('pause', function () { btn.textContent = '播放片段'; });
    }
  }
})();
