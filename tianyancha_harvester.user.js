// ==UserScript==
// @name         天眼查搜索结果-整页文本抓取器
// @namespace    https://opencode.local/tianyancha-raw
// @version      0.3.0
// @description  不解析字段、不调 API。每页一个按钮，把当前结果区可见文本整段抓下来追加到本地缓冲，最后导出一个大文本文件，主人在 Excel 里慢慢分列整理。复制后自动滚到底；面板内置「下一页」可纯面板操作。
// @author       远坂凛 for 主人
// @match        *://www.tianyancha.com/*
// @match        *://tianyancha.com/*
// @grant        GM_setValue
// @grant        GM_getValue
// @grant        GM_deleteValue
// @grant        GM_addStyle
// @run-at       document-idle
// @noframes
// ==/UserScript==

(function () {
  'use strict';

  const STORAGE_KEY = 'tyc_raw_buffer_v1';
  const DEBUG = true;
  const log = (...a) => { if (DEBUG) console.log('[TYC-Raw]', ...a); };

  // 缓冲：数组，每个元素 = 一页的文本块（带分隔标记）
  function loadBuf() {
    try { return GM_getValue(STORAGE_KEY, []) || []; } catch { return []; }
  }
  function saveBuf(arr) {
    try { GM_setValue(STORAGE_KEY, arr); } catch (e) { console.warn('存储失败', e); }
  }
  function appendPage(text, tagName) {
    const buf = loadBuf();
    buf.push({
      t: new Date().toISOString(),
      url: location.href,
      tag: tagName || '',
      text: text,
    });
    saveBuf(buf);
    return buf.length;
  }
  function clearBuf() { GM_deleteValue(STORAGE_KEY); }

  // ---- 找"结果列表容器"：尽量只抓结果区，别把整页导航也抓进来 ----
  // 策略：找包含最多 "/company/" 锚的容器，取其文本
  function findResultContainer() {
    const anchors = document.querySelectorAll('a[href*="/company/"]');
    if (!anchors.length) {
      log('未发现 /company/ 链接，回退到 document.body');
      return document.body;
    }
    const score = new Map();
    for (const a of anchors) {
      let p = a;
      for (let d = 0; d < 12 && p; d++) {
        p = p.parentElement;
        if (!p) break;
        score.set(p, (score.get(p) || 0) + 1);
      }
    }
    let best = document.body, bestN = 0;
    for (const [el, n] of score) {
      if (n > bestN && n >= anchors.length * 0.6) {
        bestN = n; best = el;
      }
    }
    log('结果容器:', best, '锚数:', bestN);
    return best;
  }

  // ---- 抓当前页可见文本 ----
  function grabCurrentPage() {
    const root = findResultContainer();
    const clone = root.cloneNode(true);
    clone.querySelectorAll('script,style,noscript,svg').forEach(n => n.remove());
    const blocks = clone.querySelectorAll('div,p,li,tr,dt,dd,h1,h2,h3,h4,h5,h6,section,article,header,footer,br,td,th');
    blocks.forEach(b => { b.append('\n'); });
    let text = (clone.innerText || clone.textContent || '')
      .replace(/\u00a0/g, ' ')
      .replace(/[ \t]+/g, ' ')
      .replace(/\n[ \t]+/g, '\n')
      .replace(/\n{3,}/g, '\n\n')
      .trim();
    return text;
  }

  // ---- 复制到剪贴板 ----
  async function copyText(text) {
    try {
      await navigator.clipboard.writeText(text);
      return true;
    } catch (e) {
      try {
        const ta = document.createElement('textarea');
        ta.value = text; ta.style.position = 'fixed'; ta.style.opacity = '0';
        document.body.appendChild(ta); ta.select();
        document.execCommand('copy'); ta.remove();
        return true;
      } catch (e2) { return false; }
    }
  }

  // ---- 滚到页面最下方 ----
  function scrollToBottom() {
    // 平滑滚到底；若页面是滚动容器（非 body）也尝试滚那个
    try {
      window.scrollTo({ top: document.documentElement.scrollHeight, behavior: 'smooth' });
    } catch (e) {
      window.scrollTo(0, document.documentElement.scrollHeight);
    }
    // 兜底：找出可滚动的内容容器一起滚
    const candidates = document.querySelectorAll('[class*="list"],[class*="result"],[class*="content"],main,section');
    candidates.forEach(el => {
      if (el.scrollHeight > el.clientHeight && el.clientHeight > 0) {
        try { el.scrollTo({ top: el.scrollHeight, behavior: 'smooth' }); } catch (e) {}
      }
    });
  }

  // ---- 找并点击"下一页 / 加载更多" ----
  // 天眼查结果页常用分页：含"下一页"/">"/">>"/"加载更多"的可点击元素
  function findNextButton() {
    const all = Array.from(document.querySelectorAll('a,button,li,div,span'));
    const textMatch = (el) => {
      const t = (el.innerText || el.textContent || '').replace(/\s+/g, '').trim();
      if (!t || t.length > 6) return false; // "下一页"等短文本
      return /^(下一页|下一頁|下一张|后一页|>|>>|›|»|加载更多|查看更多|更多)$/.test(t);
    };
    // 也找 rel=next / aria-label=next
    const ariaMatch = (el) => {
      const a = (el.getAttribute && (el.getAttribute('aria-label') || el.getAttribute('rel') || '')) || '';
      return /next|下[一页]/i.test(a);
    };
    // 优先可点击且非 disabled
    let cands = all.filter(el => (textMatch(el) || ariaMatch(el)) && !el.disabled && !el.getAttribute('aria-disabled'));
    if (!cands.length) return null;
    // 偏好可见
    cands = cands.filter(el => {
      const r = el.getBoundingClientRect();
      return r.width > 0 && r.height > 0;
    });
    if (!cands.length) return null;
    // 偏好离结果容器近的（避免命中页脚的"下一页"）
    const root = findResultContainer();
    cands.sort((a, b) => distance(a, root) - distance(b, root));
    return cands[0];
  }
  function distance(a, b) {
    if (!a || !b) return 999999;
    const ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
    const dx = (ra.left + ra.right) / 2 - (rb.left + rb.right) / 2;
    const dy = (ra.top + ra.bottom) / 2 - (rb.top + rb.bottom) / 2;
    return Math.abs(dx) + Math.abs(dy);
  }
  function clickNext() {
    const btn = findNextButton();
    if (!btn) { setStatus('⚠ 没找到"下一页"按钮'); return false; }
    log('点击下一页元素:', btn, btn.innerText || btn.textContent);
    btn.scrollIntoView({ block: 'center', behavior: 'smooth' });
    // 真实点击
    try {
      btn.click();
      return true;
    } catch (e) {
      // 兜底派发事件
      ['mousedown', 'mouseup', 'click'].forEach(t => {
        btn.dispatchEvent(new MouseEvent(t, { view: window, bubbles: true, cancelable: true }));
      });
      return true;
    }
  }
  let autoNextRunning = false, autoNextTimer = null, autoNextCount = 0;
  function startAutoNext(opts) {
    // opts: { grab: 是否每翻一页先抓 }
    if (autoNextRunning) { stopAutoNext(); return; }
    autoNextRunning = true;
    autoNextCount = 0;
    document.getElementById('tyc-autonext').textContent = '■ 停止自动翻页';
    setStatus('自动翻页开始…');
    const step = () => {
      if (!autoNextRunning) return;
      if (opts.grab) onGrab(true);
      // 稍等本页内容稳定再翻
      setTimeout(() => {
        const ok = clickNext();
        if (!ok) { setStatus('⚠ 到尾页或找不到下一页，自动停止'); stopAutoNext(); return; }
        autoNextCount++;
        setStatus(`自动翻页中… 已 ${autoNextCount} 页 / 缓冲 ${loadBuf().length} 页`);
        autoNextTimer = setTimeout(step, 1800); // 翻页间隔，可调
      }, 500);
    };
    step();
  }
  function stopAutoNext() {
    autoNextRunning = false;
    if (autoNextTimer) { clearTimeout(autoNextTimer); autoNextTimer = null; }
    const b = document.getElementById('tyc-autonext');
    if (b) b.textContent = '▶ 自动翻页(到尾自动停)';
    setStatus(`已停止自动翻页。共翻 ${autoNextCount} 页，缓冲 ${loadBuf().length} 页`);
  }

  // ---- 面板 ----
  let panelEl = null;
  GM_addStyle(`
    #tyc-raw-panel{position:fixed;right:16px;bottom:16px;z-index:2147483647;
      background:#1f1f24;color:#eee;border:1px solid #444;border-radius:8px;
      font:12px/1.6 -apple-system,Segoe UI,Roboto,sans-serif;
      padding:10px 12px;min-width:260px;box-shadow:0 4px 14px rgba(0,0,0,.4);}
    #tyc-raw-panel b{color:#ffd479;}
    #tyc-raw-panel button{cursor:pointer;margin:2px 0;padding:5px 9px;border-radius:4px;border:1px solid #555;background:#333;color:#eee;width:100%;}
    #tyc-raw-panel button:hover{background:#444;}
    #tyc-raw-panel .row{margin:5px 0;}
    #tyc-raw-panel small{color:#aaa;display:block;margin-top:4px;}
    #tyc-raw-panel #tyc-status{color:#7ec699;min-height:16px;}
    #tyc-raw-panel .pair{display:flex;gap:6px;}
    #tyc-raw-panel .pair button{flex:1;}
  `);

  function buildPanel() {
    if (panelEl) return;
    panelEl = document.createElement('div');
    panelEl.id = 'tyc-raw-panel';
    panelEl.innerHTML = `
      <div><b>天眼查整页抓取</b> <small>v0.3 · 面板操作</small></div>
      <div class="row">缓冲已积累 <b id="tyc-pages">0</b> 页</div>
      <div class="row"><button id="tyc-grab">抓本页 → 追加缓冲</button></div>
      <div class="row"><button id="tyc-copy">复制本页文本(后自动滚到底)</button></div>
      <div class="row"><button id="tyc-next">▶ 点下一页</button></div>
      <div class="row"><button id="tyc-grabnext">⇩ 抓本页+翻下一页</button></div>
      <div class="row"><button id="tyc-autonext">▶ 自动翻页(到尾自动停)</button></div>
      <div class="row"><button id="tyc-export">导出全部缓冲( txt )</button></div>
      <div class="row"><button id="tyc-clear">清空缓冲</button></div>
      <div class="row"><small>半自动：每翻一页用「抓+翻」或「自动翻页」；最后「导出」。</small></div>
      <div id="tyc-status"></div>
    `;
    document.body.appendChild(panelEl);
    document.getElementById('tyc-grab').onclick = () => onGrab();
    document.getElementById('tyc-copy').onclick = onCopy;
    document.getElementById('tyc-next').onclick = () => {
      const ok = clickNext();
      if (ok) setStatus('已点下一页，等加载…');
    };
    document.getElementById('tyc-grabnext').onclick = () => {
      onGrab();
      setTimeout(() => { clickNext(); setStatus('已抓 + 翻下一页'); }, 200);
    };
    document.getElementById('tyc-autonext').onclick = () => {
      if (autoNextRunning) stopAutoNext();
      else startAutoNext({ grab: true });
    };
    document.getElementById('tyc-export').onclick = onExport;
    document.getElementById('tyc-clear').onclick = onClear;
    refresh();
  }
  function refresh() {
    const el = document.getElementById('tyc-pages');
    if (el) el.textContent = String(loadBuf().length);
  }
  function setStatus(msg) {
    const el = document.getElementById('tyc-status');
    if (el) el.textContent = msg || '';
  }

  function onGrab() {
    const text = grabCurrentPage();
    if (!text) { setStatus('⚠ 本页没抓到文本'); return false; }
    const n = appendPage(text, document.title || '');
    log(`抓取第 ${n} 页，字符数 ${text.length}`);
    setStatus(`✓ 已追加，缓冲共 ${n} 页 / 本页 ${text.length} 字符`);
    refresh();
    return true;
  }
  async function onCopy() {
    const text = grabCurrentPage();
    if (!text) { setStatus('⚠ 本页没抓到文本'); return; }
    const ok = await copyText(text);
    setStatus(ok ? `✓ 已复制 ${text.length} 字符` : '✗ 复制失败');
    if (ok) scrollToBottom();   // 复制成功后自动滚到底
  }
  function onExport() {
    const buf = loadBuf();
    if (!buf.length) { setStatus('⚠ 缓冲为空'); return; }
    let out = '';
    buf.forEach((p, i) => {
      out += `\n\n========== 第 ${i + 1} 页 / ${p.tag} / ${p.t} ==========\n`;
      out += `URL: ${p.url}\n\n`;
      out += p.text + '\n';
    });
    const blob = new Blob(['\ufeff' + out], { type: 'text/plain;charset=utf-8;' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `tianyancha_raw_${new Date().toISOString().slice(0,10)}_${buf.length}pages.txt`;
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 4000);
    setStatus(`✓ 已导出 ${buf.length} 页`);
    log('导出完成', buf.length);
  }
  function onClear() {
    if (!confirm('清空缓冲？已抓的页会全没。')) return;
    clearBuf(); refresh(); setStatus('已清空');
  }

  // ---- 入口 ----
  if (window.__tycRawInited) return;
  window.__tycRawInited = true;
  function init() {
    buildPanel();
    log('已启动:', location.href);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();