// ==UserScript==
// @name         天眼查高级搜索-结果数自动记录器
// @namespace    https://opencode.local/t15-tyc-count-recorder
// @version      0.1.5
// @description  在天眼查高级搜索页自动记录“找到 XX 条相关结果”和“已选条件”，适合按月份手动点选后批量导出计数表。
// @author       远坂凛 for 主人
// @match        *://www.tianyancha.com/nadvance*
// @match        *://tianyancha.com/nadvance*
// @match        *://www.tianyancha.com/search*
// @match        *://tianyancha.com/search*
// @grant        GM_setValue
// @grant        GM_getValue
// @grant        GM_deleteValue
// @grant        GM_addStyle
// @run-at       document-idle
// @noframes
// ==/UserScript==

(function () {
  'use strict';

  const STORE_KEY = 't15_tyc_count_records_v1';
  const SETTINGS_KEY = 't15_tyc_count_settings_v1';
  const DEFAULT_AUTO_DELAY_MS = 1000;
  const REPLACE_WINDOW_MS = 10000;
  const DEBUG = false;

  const CONDITION_LABELS = [
    '组织机构（机构类型）',
    '组织机构 (机构类型)',
    '组织机构(机构类型)',
    '组织机构 （机构类型）',
    '进出口企业类别',
    '备案网站检测',
    '科技型企业',
    '省份地区',
    '所属行业',
    '成立年限',
    '登记状态',
    '注册资本',
    '机构类型',
    '经济类型',
    '参保人数',
    '实缴资本',
    '投资商地区',
    '员工人数',
    '小微企业',
    '变更信息',
    '分支机构',
    '联系电话',
    '号码过滤',
    '联系邮箱',
    '资本类型',
    '登记机关',
    '失信被执行人',
    '被执行人',
    '限制高消费',
    '裁判文书',
    '行政处罚',
    '破产案件',
    '股权冻结',
    '经营异常',
    '环保处罚',
    '股权出质',
    '动产抵押',
    '清算信息',
    '司法案件',
    '年报年报',
    '纳税人资质',
    '纳税信用',
    '进出口信用',
    '开户行',
    '财务数据',
    '规上企业',
    '招投标',
    '招聘',
    '国有土地受让',
    '融资轮次',
    '上市进程',
    '上市板块',
    '城投企业',
    '发债企业',
    '商标信息',
    '专利信息',
    '专利类型',
    '作品著作权',
    '软件著作权',
    '官网信息',
    '官网检测',
    '标准信息',
    'APP应用',
    '微信公众号',
    '微博',
    '抖音/快手',
    '股东人数',
    '资质证书',
    '企业规模',
    '天眼评分',
    '科创分',
    '组织机构',
    '榜单'
  ];

  const DEFAULT_SETTINGS = {
    auto: true,
    requireDate: true,
    passLabel: '',
    autoDelayMs: DEFAULT_AUTO_DELAY_MS
  };

  const log = (...args) => { if (DEBUG) console.log('[TYC-Count]', ...args); };

  function gmGet(key, fallback) {
    try {
      if (typeof GM_getValue === 'function') return GM_getValue(key, fallback);
    } catch (e) {
      console.warn('[TYC-Count] GM_getValue failed', e);
    }
    try {
      const raw = localStorage.getItem(key);
      return raw == null ? fallback : JSON.parse(raw);
    } catch {
      return fallback;
    }
  }

  function gmSet(key, value) {
    try {
      if (typeof GM_setValue === 'function') {
        GM_setValue(key, value);
        return;
      }
    } catch (e) {
      console.warn('[TYC-Count] GM_setValue failed', e);
    }
    localStorage.setItem(key, JSON.stringify(value));
  }

  function gmDelete(key) {
    try {
      if (typeof GM_deleteValue === 'function') {
        GM_deleteValue(key);
        return;
      }
    } catch (e) {
      console.warn('[TYC-Count] GM_deleteValue failed', e);
    }
    localStorage.removeItem(key);
  }

  function loadRecords() {
    const rows = gmGet(STORE_KEY, []);
    return Array.isArray(rows) ? rows : [];
  }

  function saveRecords(rows) {
    gmSet(STORE_KEY, rows);
  }

  function loadSettings() {
    const settings = Object.assign({}, DEFAULT_SETTINGS, gmGet(SETTINGS_KEY, {}) || {});
    settings.autoDelayMs = normalizeAutoDelayMs(settings.autoDelayMs);
    return settings;
  }

  function saveSettings(next) {
    const settings = Object.assign({}, DEFAULT_SETTINGS, next || {});
    settings.autoDelayMs = normalizeAutoDelayMs(settings.autoDelayMs);
    gmSet(SETTINGS_KEY, settings);
  }

  function normalizeAutoDelayMs(value) {
    const n = Number(value);
    if (!Number.isFinite(n)) return DEFAULT_AUTO_DELAY_MS;
    return Math.min(3000, Math.max(500, Math.round(n / 100) * 100));
  }

  function formatDelay(ms) {
    return `${(normalizeAutoDelayMs(ms) / 1000).toFixed(1)}s`;
  }

  function isVisible(el) {
    if (!el || el.nodeType !== 1) return false;
    const style = getComputedStyle(el);
    if (style.display === 'none' || style.visibility === 'hidden' || Number(style.opacity) === 0) return false;
    const rect = el.getBoundingClientRect();
    return rect.width > 0 && rect.height > 0;
  }

  function cleanSpaces(text) {
    return String(text || '')
      .replace(/\u00a0/g, ' ')
      .replace(/\s+/g, ' ')
      .trim();
  }

  function cleanConditionText(text) {
    return cleanSpaces(text)
      .replace(/^已选条件\s*/, '已选条件 ')
      .replace(/天眼查为您找到\s*[0-9,，]+\s*条相关结果/g, ' ')
      .replace(/找到\s*[0-9,，]+\s*条相关结果/g, ' ')
      .replace(/\s*保存\s*$/g, '')
      .replace(/\s*查一下（查询结果可导出）\s*/g, ' ')
      .replace(/\s*查一下\s*/g, ' ')
      .replace(/\s*重置\s*/g, ' ')
      .replace(/\s*×\s*/g, '')
      .trim();
  }

  function escapeRegExp(text) {
    return String(text).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  }

  function parseCount() {
    const re = /天眼查为您找到\s*([0-9,，]+)\s*条相关结果|找到\s*([0-9,，]+)\s*条相关结果/;
    const nodes = Array.from(document.querySelectorAll('div,span,p,b,strong,em'));
    const hits = [];
    for (const el of nodes) {
      if (!isVisible(el)) continue;
      const text = cleanSpaces(el.innerText || el.textContent || '');
      if (!text || text.length > 220) continue;
      const m = text.match(re);
      if (!m) continue;
      const raw = m[1] || m[2];
      const count = Number(String(raw).replace(/[，,]/g, ''));
      if (Number.isFinite(count)) hits.push({ el, text, count });
    }
    hits.sort((a, b) => a.text.length - b.text.length);
    if (hits.length) return hits[0];

    const bodyText = cleanSpaces(document.body ? document.body.innerText : '');
    const m = bodyText.match(re);
    if (!m) return null;
    const raw = m[1] || m[2];
    const count = Number(String(raw).replace(/[，,]/g, ''));
    return Number.isFinite(count) ? { el: document.body, text: m[0], count } : null;
  }

  function findSelectedArea() {
    const candidates = [];
    const selector = 'div,section,footer,aside,main';
    for (const el of Array.from(document.querySelectorAll(selector))) {
      if (!isVisible(el)) continue;
      const text = cleanSpaces(el.innerText || el.textContent || '');
      if (!text.includes('已选条件') || !text.includes('：')) continue;
      if (text.length < 8 || text.length > 2600) continue;
      const rect = el.getBoundingClientRect();
      const bottomBias = Math.max(0, rect.top);
      candidates.push({ el, text, score: text.length - bottomBias * 0.01 });
    }
    candidates.sort((a, b) => a.score - b.score);
    return candidates.length ? candidates[0].el : null;
  }

  function extractSelectedRaw() {
    const area = findSelectedArea();
    if (!area) return '';
    const chips = extractConditionChips(area);
    const clone = area.cloneNode(true);
    clone.querySelectorAll('script,style,noscript,svg').forEach(n => n.remove());
    let raw = clone.innerText || clone.textContent || '';
    const titleBits = [];
    area.querySelectorAll('[title]').forEach(el => {
      const title = cleanSpaces(el.getAttribute('title') || '');
      if (title && title.length <= 300) titleBits.push(title);
    });
    for (const title of unique(titleBits)) {
      if (!raw.includes(title)) raw += ` ${title}`;
    }
    return cleanConditionText(`已选条件 ${chips.join(' ')} ${raw}`);
  }

  function extractConditionChips(area) {
    const labels = CONDITION_LABELS.slice().sort((a, b) => b.length - a.length);
    const labelPattern = labels.map(escapeRegExp).join('|');
    const labelRe = new RegExp(`(${labelPattern})\\s*[:：]`, 'g');
    const nodes = Array.from(area.querySelectorAll('*'));
    const rawHits = [];
    for (const el of nodes) {
      if (!isVisible(el)) continue;
      let text = cleanConditionText(el.innerText || el.textContent || '');
      if (!text || text === '已选条件' || text.length > 260) continue;
      if (/查一下|查询结果可导出|天眼查为您找到|已记录|复制全部/.test(text)) continue;
      const matches = Array.from(text.matchAll(labelRe));
      if (matches.length !== 1) continue;
      const label = matches[0][1];
      const value = cleanConditionText(text.slice(matches[0].index + matches[0][0].length));
      if (!value || value.length > 180) continue;
      rawHits.push({ el, text: `${label}：${value}` });
    }
    const hits = rawHits.filter(hit => !rawHits.some(other => (
      other !== hit &&
      other.text === hit.text &&
      other.el.contains(hit.el)
    )));
    const out = [];
    for (const hit of hits) {
      if (!out.includes(hit.text)) out.push(hit.text);
    }
    return out;
  }

  function parseConditions(rawText) {
    const raw = cleanConditionText(rawText);
    if (!raw) return {};
    const labels = CONDITION_LABELS.slice().sort((a, b) => b.length - a.length);
    const labelPattern = labels.map(escapeRegExp).join('|');
    const re = new RegExp(`(${labelPattern})\\s*[:：]`, 'g');
    const matches = [];
    let m;
    while ((m = re.exec(raw)) !== null) {
      matches.push({
        label: m[1],
        start: m.index,
        valueStart: re.lastIndex
      });
    }
    const out = {};
    for (let i = 0; i < matches.length; i++) {
      const cur = matches[i];
      const next = matches[i + 1];
      const label = canonicalConditionLabel(cur.label);
      const value = sanitizeConditionValue(label, cleanConditionText(raw.slice(cur.valueStart, next ? next.start : raw.length))
        .replace(/^[:：]/, '')
        .replace(/\s+/g, ' ')
        .trim());
      if (!value) continue;
      if (out[label] && out[label].length <= value.length) continue;
      out[label] = value;
    }
    return out;
  }

  function canonicalConditionLabel(label) {
    const text = cleanSpaces(label).replace(/\s+/g, '');
    if (text === '组织机构(机构类型)' || text === '组织机构（机构类型）') return '组织机构（机构类型）';
    return label;
  }

  function sanitizeConditionValue(label, value) {
    let text = cleanConditionText(value);
    if (!text) return '';
    if (label === '组织机构（机构类型）' || label === '组织机构' || label === '机构类型') {
      text = text.replace(/\d{4}-\d{2}-\d{2}.*$/, '').trim();
      const orgTypes = [
        '一人有限责任公司',
        '有限责任公司',
        '股份有限公司',
        '个人独资企业',
        '普通合伙',
        '有限合伙',
        '全民所有制',
        '集体所有制',
        '联营企业',
        '股份合作企业',
        '个体工商户',
        '农民专业合作社(联合社)',
        '农民专业合作社（联合社）',
        '机关单位',
        '事业单位',
        '社会组织',
        '律师事务所',
        '学校',
        '医疗机构',
        '中国香港企业',
        '中国台湾企业',
        '其他机构'
      ];
      const found = [];
      for (const orgType of orgTypes) {
        if (text.includes(orgType) && !found.some(v => v.includes(orgType) || orgType.includes(v))) {
          found.push(orgType);
        }
      }
      if (found.length) return found.join('、').replace(/农民专业合作社\(联合社\)/g, '农民专业合作社（联合社）');
    }
    return text;
  }

  function unique(arr) {
    return Array.from(new Set(arr.filter(Boolean)));
  }

  function parseDateInfo(conditions, raw) {
    const dateText = conditions['成立年限'] || raw || '';
    const m = String(dateText).match(/(\d{4})-(\d{2})-\d{2}\s*(?:至|~|-|—|到)\s*(\d{4})-(\d{2})-\d{2}/);
    if (!m) return { date_start: '', date_end: '', year_month: '' };
    const full = String(dateText).match(/(\d{4}-\d{2}-\d{2})\s*(?:至|~|-|—|到)\s*(\d{4}-\d{2}-\d{2})/);
    const start = full ? full[1] : `${m[1]}-${m[2]}`;
    const end = full ? full[2] : `${m[3]}-${m[4]}`;
    return {
      date_start: start,
      date_end: end,
      year_month: `${m[1]}-${m[2]}`
    };
  }

  function pickCondition(conditions, labels) {
    for (const label of labels) {
      if (conditions[label]) return conditions[label];
    }
    return '';
  }

  function makeSnapshot(trigger) {
    const countHit = parseCount();
    const selectedRaw = extractSelectedRaw();
    const conditions = parseConditions(selectedRaw);
    const dateInfo = parseDateInfo(conditions, selectedRaw);
    const settings = loadSettings();
    const city = pickCondition(conditions, ['省份地区']);
    const industry = pickCondition(conditions, ['所属行业']);
    const orgScope = pickCondition(conditions, ['组织机构（机构类型）', '组织机构 (机构类型)', '组织机构(机构类型)', '组织机构 （机构类型）', '组织机构', '机构类型']);
    const shareholderScope = pickCondition(conditions, ['股东人数']);
    const statusScope = pickCondition(conditions, ['登记状态']);
    const scopeParts = unique([settings.passLabel, orgScope, shareholderScope, statusScope]);

    return {
      id: `tyc_${Date.now()}_${Math.random().toString(16).slice(2)}`,
      captured_at: localTimestamp(),
      captured_at_ms: Date.now(),
      trigger: trigger || '',
      result_count: countHit ? countHit.count : null,
      count_text: countHit ? countHit.text : '',
      year_month: dateInfo.year_month,
      date_start: dateInfo.date_start,
      date_end: dateInfo.date_end,
      city,
      industry,
      target_scope: scopeParts.join(' | '),
      org_type_scope: orgScope,
      shareholder_scope: shareholderScope,
      status_scope: statusScope,
      pass_label: settings.passLabel || '',
      selected_conditions: selectedRaw,
      conditions_json: JSON.stringify(conditions),
      url: location.href,
      title: document.title || '',
      condition_key: normalizeKey(selectedRaw),
      signature: normalizeKey(`${selectedRaw} || count=${countHit ? countHit.count : ''}`)
    };
  }

  function normalizeKey(text) {
    return cleanSpaces(text).replace(/\s+/g, ' ');
  }

  function localTimestamp() {
    const d = new Date();
    const pad = n => String(n).padStart(2, '0');
    return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}:${pad(d.getSeconds())}`;
  }

  function addOrUpdateRecord(snapshot, mode) {
    const settings = loadSettings();
    if (snapshot.result_count == null) {
      setStatus('等待结果数：还没看到“找到 XX 条相关结果”。');
      return { ok: false, reason: 'no_count' };
    }
    if (!snapshot.selected_conditions) {
      setStatus('等待已选条件：还没找到页面底部“已选条件”。');
      return { ok: false, reason: 'no_conditions' };
    }
    if (settings.requireDate && !snapshot.year_month) {
      setStatus('未记录：没有识别到“成立年限”月度条件。');
      return { ok: false, reason: 'no_date' };
    }

    const rows = loadRecords();
    const last = rows[rows.length - 1];
    if (last && last.condition_key === snapshot.condition_key) {
      const age = Date.now() - Number(last.captured_at_ms || 0);
      if (last.result_count !== snapshot.result_count && age <= REPLACE_WINDOW_MS) {
        rows[rows.length - 1] = Object.assign({}, last, snapshot, {
          id: last.id,
          captured_at: snapshot.captured_at,
          captured_at_ms: snapshot.captured_at_ms,
          trigger: `${snapshot.trigger || ''}:replace_count`
        });
        saveRecords(rows);
        refreshPanel();
        setStatus(`已更新上一条：${snapshot.year_month || '无月份'} → ${snapshot.result_count}`);
        return { ok: true, action: 'updated' };
      }
      if (last.signature === snapshot.signature && mode !== 'manual-duplicate') {
        setStatus(`跳过重复：${snapshot.year_month || '无月份'} / ${snapshot.result_count}`);
        refreshPanel();
        return { ok: false, reason: 'duplicate_last' };
      }
    }

    const exists = rows.some(r => r.signature === snapshot.signature);
    if (exists && mode !== 'manual-duplicate') {
      setStatus(`跳过已存在：${snapshot.year_month || '无月份'} / ${snapshot.result_count}`);
      refreshPanel();
      return { ok: false, reason: 'duplicate_existing' };
    }
    rows.push(snapshot);
    saveRecords(rows);
    refreshPanel();
    setStatus(`已记录：${snapshot.year_month || '无月份'} / ${snapshot.city || '?'} / ${snapshot.industry || '?'} / ${snapshot.result_count}`);
    return { ok: true, action: 'added' };
  }

  let scheduled = null;
  function scheduleAutoRecord(trigger) {
    const settings = loadSettings();
    if (!settings.auto) return;
    clearTimeout(scheduled);
    scheduled = setTimeout(() => {
      const snapshot = makeSnapshot(trigger || 'auto');
      addOrUpdateRecord(snapshot, 'auto');
    }, settings.autoDelayMs);
  }

  function recordCurrentNow(trigger) {
    const snapshot = makeSnapshot(trigger || 'auto_now');
    return addOrUpdateRecord(snapshot, 'auto');
  }

  function recordCurrentSoon(trigger, delayMs) {
    setTimeout(() => {
      if (!loadSettings().auto) return;
      recordCurrentNow(trigger);
    }, delayMs == null ? 150 : delayMs);
  }

  async function copyText(text) {
    try {
      await navigator.clipboard.writeText(text);
      return true;
    } catch {
      const ta = document.createElement('textarea');
      ta.value = text;
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      const ok = document.execCommand('copy');
      ta.remove();
      return ok;
    }
  }

  function csvEscape(value) {
    const s = value == null ? '' : String(value);
    return /[",\n\r]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
  }

  const EXPORT_COLUMNS = [
    'captured_at',
    'result_count',
    'year_month',
    'date_start',
    'date_end',
    'city',
    'industry',
    'target_scope',
    'org_type_scope',
    'shareholder_scope',
    'status_scope',
    'pass_label',
    'selected_conditions',
    'conditions_json',
    'count_text',
    'url',
    'title'
  ];

  function rowsToCsv(rows) {
    const lines = [EXPORT_COLUMNS.join(',')];
    for (const row of rows) {
      lines.push(EXPORT_COLUMNS.map(col => csvEscape(row[col])).join(','));
    }
    return `\ufeff${lines.join('\n')}`;
  }

  function rowsToTsv(rows) {
    return [
      EXPORT_COLUMNS.join('\t'),
      ...rows.map(row => EXPORT_COLUMNS.map(col => String(row[col] == null ? '' : row[col]).replace(/\s+/g, ' ')).join('\t'))
    ].join('\n');
  }

  function downloadCsv() {
    const rows = loadRecords();
    if (!rows.length) {
      setStatus('没有可导出的记录。');
      return;
    }
    const blob = new Blob([rowsToCsv(rows)], { type: 'text/csv;charset=utf-8;' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    const day = new Date().toISOString().slice(0, 10);
    a.href = url;
    a.download = `tianyancha_count_records_${day}_${rows.length}.csv`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 3000);
    setStatus(`已导出 CSV：${rows.length} 条`);
  }

  function undoLast() {
    const rows = loadRecords();
    if (!rows.length) {
      setStatus('没有记录可撤销。');
      return;
    }
    const removed = rows.pop();
    saveRecords(rows);
    refreshPanel();
    setStatus(`已撤销上一条：${removed.year_month || ''} / ${removed.result_count}`);
  }

  function clearRecords() {
    if (!confirm('清空所有已记录的天眼查计数？')) return;
    gmDelete(STORE_KEY);
    refreshPanel();
    setStatus('已清空。');
  }

  function latestRecordText() {
    const rows = loadRecords();
    if (!rows.length) return '';
    return rowsToTsv([rows[rows.length - 1]]);
  }

  let panel = null;
  GM_addStyle(`
    #t15-tyc-count-panel {
      position: fixed;
      right: 14px;
      bottom: 14px;
      z-index: 2147483647;
      width: 330px;
      box-sizing: border-box;
      padding: 10px 12px;
      border: 1px solid rgba(0,0,0,.18);
      border-radius: 8px;
      background: #17191f;
      color: #f2f4f8;
      font: 12px/1.45 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
      box-shadow: 0 8px 26px rgba(0,0,0,.35);
    }
    #t15-tyc-count-panel * { box-sizing: border-box; }
    #t15-tyc-count-panel .tyc-head {
      display:flex; align-items:center; justify-content:space-between; gap:8px; margin-bottom:7px;
    }
    #t15-tyc-count-panel .tyc-title { font-weight: 700; color: #ffd37a; }
    #t15-tyc-count-panel .tyc-mini { color:#aab2c0; font-size:11px; }
    #t15-tyc-count-panel .tyc-row { margin: 6px 0; }
    #t15-tyc-count-panel .tyc-grid { display:grid; grid-template-columns:1fr 1fr; gap:6px; }
    #t15-tyc-count-panel button {
      border:1px solid #3b4252; border-radius:5px; background:#242936; color:#f2f4f8;
      padding:5px 6px; cursor:pointer; font: inherit; min-height:28px;
    }
    #t15-tyc-count-panel button:hover { background:#303748; }
    #t15-tyc-count-panel input[type="text"] {
      width:100%; border:1px solid #3b4252; border-radius:5px; background:#101219; color:#f2f4f8;
      padding:5px 6px; font: inherit;
    }
    #t15-tyc-count-panel input[type="range"] { width:100%; }
    #t15-tyc-count-panel label { display:flex; align-items:center; gap:5px; color:#d7dce6; }
    #t15-tyc-count-panel .tyc-status {
      min-height:18px; color:#8ddda1; word-break:break-word;
    }
    #t15-tyc-count-panel .tyc-last {
      color:#d7dce6; background:#101219; border:1px solid #303748; border-radius:6px;
      padding:6px; max-height:72px; overflow:auto;
    }
    #t15-tyc-count-panel.tyc-collapsed { width:auto; min-width:150px; }
    #t15-tyc-count-panel.tyc-collapsed .tyc-body { display:none; }
  `);

  function buildPanel() {
    if (panel) return;
    panel = document.createElement('div');
    panel.id = 't15-tyc-count-panel';
    panel.innerHTML = `
      <div class="tyc-head">
        <div>
          <div class="tyc-title">天眼查计数记录器</div>
          <div class="tyc-mini">v0.1.5 · 自动看结果数和已选条件</div>
        </div>
        <button id="tyc-count-collapse" title="折叠/展开">收起</button>
      </div>
      <div class="tyc-body">
        <div class="tyc-row">
          <label><input id="tyc-count-auto" type="checkbox"> 自动记录</label>
          <label><input id="tyc-count-require-date" type="checkbox"> 必须有成立年限</label>
        </div>
        <div class="tyc-row">
          <div class="tyc-mini">本轮标签，可填 opc_new / all_llc_new / placebo_new</div>
          <input id="tyc-count-pass-label" type="text" placeholder="可选：当前这轮取数列名">
        </div>
        <div class="tyc-row">
          <div class="tyc-mini">自动记录延迟：<b id="tyc-count-delay-text">1.0s</b></div>
          <input id="tyc-count-delay" type="range" min="500" max="3000" step="100">
        </div>
        <div class="tyc-row tyc-grid">
          <button id="tyc-count-now">立即记录</button>
          <button id="tyc-count-undo">撤销上一条</button>
          <button id="tyc-count-copy-last">复制上一条</button>
          <button id="tyc-count-copy-all">复制全部TSV</button>
          <button id="tyc-count-export">导出CSV</button>
          <button id="tyc-count-clear">清空</button>
        </div>
        <div class="tyc-row tyc-mini">已记录 <b id="tyc-count-n">0</b> 条</div>
        <div id="tyc-count-last" class="tyc-last">还没有记录。</div>
        <div id="tyc-count-status" class="tyc-row tyc-status"></div>
      </div>
    `;
    document.body.appendChild(panel);

    const settings = loadSettings();
    const auto = document.getElementById('tyc-count-auto');
    const requireDate = document.getElementById('tyc-count-require-date');
    const passLabel = document.getElementById('tyc-count-pass-label');
    const delay = document.getElementById('tyc-count-delay');
    const delayText = document.getElementById('tyc-count-delay-text');
    auto.checked = !!settings.auto;
    requireDate.checked = !!settings.requireDate;
    passLabel.value = settings.passLabel || '';
    delay.value = String(settings.autoDelayMs);
    delayText.textContent = formatDelay(settings.autoDelayMs);

    auto.addEventListener('change', () => {
      const next = loadSettings();
      next.auto = auto.checked;
      saveSettings(next);
      setStatus(next.auto ? '自动记录已开启，正在记录当前页面…' : '自动记录已暂停。');
      if (next.auto) {
        recordCurrentSoon('auto_enabled_now', 100);
        scheduleAutoRecord('auto_reenabled');
      }
    });
    requireDate.addEventListener('change', () => {
      const next = loadSettings();
      next.requireDate = requireDate.checked;
      saveSettings(next);
      setStatus(next.requireDate ? '已要求必须有成立年限。' : '允许无成立年限记录。');
    });
    passLabel.addEventListener('change', () => {
      const next = loadSettings();
      next.passLabel = passLabel.value.trim();
      saveSettings(next);
      setStatus(next.passLabel ? `本轮标签：${next.passLabel}` : '已清空本轮标签。');
      scheduleAutoRecord('pass_label_change');
    });
    delay.addEventListener('input', () => {
      delayText.textContent = formatDelay(delay.value);
    });
    delay.addEventListener('change', () => {
      const next = loadSettings();
      next.autoDelayMs = normalizeAutoDelayMs(delay.value);
      saveSettings(next);
      delay.value = String(next.autoDelayMs);
      delayText.textContent = formatDelay(next.autoDelayMs);
      setStatus(`自动记录延迟已设为 ${formatDelay(next.autoDelayMs)}。`);
      scheduleAutoRecord('delay_change');
    });

    document.getElementById('tyc-count-now').onclick = () => addOrUpdateRecord(makeSnapshot('manual'), 'manual');
    document.getElementById('tyc-count-undo').onclick = undoLast;
    document.getElementById('tyc-count-copy-last').onclick = async () => {
      const text = latestRecordText();
      if (!text) { setStatus('没有上一条可复制。'); return; }
      setStatus(await copyText(text) ? '已复制上一条 TSV。' : '复制失败。');
    };
    document.getElementById('tyc-count-copy-all').onclick = async () => {
      const rows = loadRecords();
      if (!rows.length) { setStatus('没有记录可复制。'); return; }
      setStatus(await copyText(rowsToTsv(rows)) ? `已复制全部 TSV：${rows.length} 条。` : '复制失败。');
    };
    document.getElementById('tyc-count-export').onclick = downloadCsv;
    document.getElementById('tyc-count-clear').onclick = clearRecords;
    document.getElementById('tyc-count-collapse').onclick = () => {
      panel.classList.toggle('tyc-collapsed');
      document.getElementById('tyc-count-collapse').textContent = panel.classList.contains('tyc-collapsed') ? '展开' : '收起';
    };

    refreshPanel();
  }

  function setStatus(text) {
    const el = document.getElementById('tyc-count-status');
    if (el) el.textContent = text || '';
  }

  function refreshPanel() {
    const rows = loadRecords();
    const n = document.getElementById('tyc-count-n');
    if (n) n.textContent = String(rows.length);
    const lastBox = document.getElementById('tyc-count-last');
    if (lastBox) {
      const last = rows[rows.length - 1];
      if (!last) {
        lastBox.textContent = '还没有记录。';
      } else {
        lastBox.textContent = `${last.captured_at} | ${last.year_month || '无月份'} | ${last.city || '?'} | ${last.industry || '?'} | ${last.org_type_scope || last.target_scope || '无组织机构'} | ${last.result_count}`;
      }
    }
  }

  function initObserver() {
    let seenUrl = location.href;
    const observer = new MutationObserver(() => {
      if (location.href !== seenUrl) {
        seenUrl = location.href;
        scheduleAutoRecord('url_change');
        return;
      }
      scheduleAutoRecord('mutation');
    });
    observer.observe(document.documentElement || document.body, {
      childList: true,
      subtree: true,
      characterData: true
    });
    setInterval(() => scheduleAutoRecord('interval'), 5000);
  }

  function init() {
    if (window.__t15TycCountRecorderInited) return;
    window.__t15TycCountRecorderInited = true;
    buildPanel();
    initObserver();
    if (loadSettings().auto) recordCurrentSoon('init_now', 400);
    scheduleAutoRecord('init');
    log('started', location.href);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
