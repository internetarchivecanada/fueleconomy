'use strict';
const $ = (s, r = document) => r.querySelector(s);
const page = document.body.dataset.page;
const root = document.body.dataset.root || '';
const qs = new URLSearchParams(location.search);
const fmt = n => Math.round(n).toLocaleString('en-US');
const money = n => '$' + fmt(n);

function el(tag, attrs, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v === null || v === undefined || v === false) continue;
    if (k === 'class') e.className = v;
    else if (k.startsWith('on')) e.addEventListener(k.slice(2), v);
    else e.setAttribute(k, v === true ? '' : v);
  }
  for (const k of kids.flat()) if (k !== null && k !== undefined && k !== false) e.append(k);
  return e;
}
function store(key, val) {
  try {
    if (val === undefined) return JSON.parse(localStorage.getItem(key));
    localStorage.setItem(key, JSON.stringify(val));
  } catch (e) { return null; }
  return val;
}

function announce(message) {
  const s = $('#status');
  s.textContent = '';
  setTimeout(() => { s.textContent = message; }, 100);
}

let META;
const cache = {};
async function getJSON(path) {
  const r = await fetch(root + path);
  if (!r.ok) throw new Error(path + ' ' + r.status);
  return r.json();
}
function loadYear(y) {
  if (!cache[y]) {
    cache[y] = getJSON(`data/y${y}.json`).then(d => d.rows.map(row => {
      const o = Object.fromEntries(d.cols.map((c, i) => [c, row[i]]));
      o.year = +y;
      return o;
    }));
  }
  return cache[y];
}

/* ---------- personal settings and costs ---------- */
function settings() {
  const s = store('fe-settings') || {};
  return { miles: s.miles || 15000, city: s.city ?? 55, prices: { ...META.prices, ...(s.prices || {}) } };
}
const FUEL_KEY = f => /Hydrogen/.test(f) ? 'Hydrogen' : f === 'Electricity' ? 'Electricity' : /CNG|natural gas/.test(f) && !/Gasoline or/.test(f) ? 'CNG'
  : /Diesel/.test(f) ? 'Diesel' : /Premium/.test(f) && !/or E85/.test(f) ? 'Premium' : /Midgrade/.test(f) ? 'Midgrade' : 'Regular';
/* The archived annual cost assumes 15,000 miles, 55% city and the data file's fuel prices; scale it to the visitor's. */
function annualCost(c, s = settings()) {
  const k = FUEL_KEY(c.fuel);
  const share = s.city / 100;
  const mix = x => x / c.city + (1 - x) / c.hwy;
  const driving = c.city && c.hwy ? mix(share) / mix(0.55) : 1;
  return c.cost * (s.miles / 15000) * (META.prices[k] ? s.prices[k] / META.prices[k] : 1) * driving;
}
function fiveYear(c, s = settings()) {
  const average = META.avg5 * (s.miles / 15000) * (s.prices.Regular / META.prices.Regular);
  return average - 5 * annualCost(c, s);
}
const isEV = c => c.atv === 'EV';
const unit = c => (isEV(c) ? 'MPGe' : /CNG/.test(c.atv) && c.fuel === 'CNG' ? 'MPGe' : c.atv === 'FCV' ? 'MPGe' : 'MPG');
const name = c => `${c.year} ${c.make} ${c.model}`;
const key = c => `${c.year}-${c.id}`;
const spec = c => [c.disp ? c.disp + ' L' : '', c.cyl ? c.cyl + ' cyl' : '', c.trany, c.drive, c.turbo ? 'Turbo' : '', c.fuel].filter(Boolean).join(', ');
const carLink = c => `${root}car.html?y=${c.year}&id=${c.id}`;

function settingsPanel(onChange) {
  const s = settings();
  const inputs = {};
  const field = (id, label, val, attrs) => {
    inputs[id] = el('input', { id: 's-' + id, type: 'number', value: val, ...attrs });
    return el('div', null, el('label', { for: 's-' + id }, label), inputs[id]);
  };
  const save = () => {
    const n = (i, d) => (+i.value > 0 ? +i.value : d);
    const prices = {};
    for (const k of Object.keys(META.prices)) prices[k] = n(inputs[k], META.prices[k]);
    store('fe-settings', { miles: n(inputs.miles, 15000), city: Math.min(100, Math.max(0, +inputs.city.value || 0)), prices });
    onChange();
  };
  const form = el('form', { class: 'in', onsubmit: e => { e.preventDefault(); save(); } },
    el('div', { class: 'form' },
      field('miles', 'Miles you drive a year', s.miles, { min: 100, step: 100 }),
      field('city', 'Percent city driving', s.city, { min: 0, max: 100, step: 5 }),
      Object.keys(META.prices).map(k => field(k, k === 'Electricity' ? 'Electricity, $ per kWh' : k + (k === 'Hydrogen' ? ', $ per kg' : ', $ per gallon'), s.prices[k], { min: 0.01, step: 0.01 }))),
    el('button', { type: 'submit' }, 'Save my numbers'), ' ',
    el('button', { type: 'button', class: 'alt', onclick: () => {
      store('fe-settings', {});
      const d = settings();
      inputs.miles.value = d.miles; inputs.city.value = d.city;
      for (const k of Object.keys(META.prices)) inputs[k].value = d.prices[k];
      onChange();
    } }, 'Use the defaults'),
    el('p', { class: 'note' }, `Default fuel prices are the ones in the site's data file, saved ${META.saved}. They are not today's prices.`));
  return el('details', { class: 'panel' }, el('summary', null, 'Personalize fuel costs'), form);
}

/* ---------- compare list ---------- */
const picked = () => store('fe-compare') || [];
function toggleCompare(c, btn) {
  let list = picked();
  const k = key(c);
  if (list.includes(k)) list = list.filter(x => x !== k);
  else if (list.length < 4) list.push(k);
  else { tray('You can compare up to 4 vehicles. Remove one first.'); announce('You can compare up to 4 vehicles. Remove one first.'); return; }
  store('fe-compare', list);
  labelCompare(c, btn);
  tray();
  announce(`${list.length} of 4 vehicles picked`);
}
function labelCompare(c, btn) {
  const text = picked().includes(key(c)) ? 'Remove from compare' : 'Add to compare';
  btn.textContent = text;
  btn.setAttribute('aria-label', `${text}: ${name(c)}, ${spec(c)}`);
}
function compareButton(c) {
  const b = el('button', { type: 'button', class: 'alt' });
  labelCompare(c, b);
  b.addEventListener('click', () => toggleCompare(c, b));
  return b;
}
function tray(message) {
  let t = $('.tray');
  if (!t) { t = el('div', { class: 'tray' }); $('main').after(t); }
  const list = picked();
  t.hidden = !list.length || page === 'compare';
  t.replaceChildren(el('span', null, message || `${list.length} of 4 vehicles picked`),
    el('a', { class: 'btn', href: `${root}compare.html?v=${list.join(',')}` }, 'Compare side-by-side'),
    el('button', { type: 'button', onclick: () => { store('fe-compare', []); location.reload(); } }, 'Clear'));
}

/* ---------- vehicle display ---------- */
function mpgBlock(c) {
  const u = unit(c);
  const box = (v, label, main) => el('div', { class: main ? 'main' : null }, el('b', null, String(v || '—')), el('span', null, label));
  const block = el('div', { class: 'mpg' }, box(c.city, 'city'), box(c.comb, 'combined ' + u, true), box(c.hwy, 'highway'));
  const extra = [];
  if (c.combA) extra.push(c.atv === 'Plug-in Hybrid' ? `On electricity: ${c.combA} MPGe combined` : `On the second fuel: ${c.combA} MPG combined`);
  if (c.range) extra.push(`Range on a full charge or tank: ${c.range} miles`);
  if (c.kwh) extra.push(`${c.kwh} kWh per 100 miles`);
  return el('div', null, block, extra.map(x => el('div', { class: 'meta' }, x)));
}
function savings(c, s) {
  const v = fiveYear(c, s);
  return el('div', null, 'You ', el('span', { class: v >= 0 ? 'save' : 'spend' }, `${v >= 0 ? 'save' : 'spend'} ${money(Math.round(Math.abs(v) / 250) * 250)}`),
    ` in fuel over 5 years compared with the average new vehicle`);
}
function card(c, s = settings()) {
  return el('article', { class: 'vehicle' },
    el('div', null,
      el('h3', null, el('a', { href: carLink(c) }, name(c)), c.atv ? el('span', { class: 'tag' }, c.atv) : null),
      el('p', { class: 'meta' }, spec(c), el('br'), c.vclass),
      el('div', { class: 'actions' }, compareButton(c))),
    mpgBlock(c),
    el('div', { class: 'cost' }, 'Annual fuel cost', el('b', null, c.cost ? money(annualCost(c, s)) : 'Not rated'), c.cost ? savings(c, s) : null));
}

/* ---------- year / make / model / version pickers ---------- */
function options(sel, list, placeholder) {
  sel.replaceChildren(el('option', { value: '' }, placeholder), ...list.map(([v, t]) => el('option', { value: v }, t)));
  sel.disabled = !list.length;
}
const uniq = a => [...new Set(a)].sort((x, y) => String(x).localeCompare(String(y), 'en', { numeric: true }));
function picker(host, onPick, idp = 'p', preset = {}) {
  const sel = {};
  const wrap = (k, label) => { sel[k] = el('select', { id: idp + k }); return el('div', null, el('label', { for: idp + k }, label), sel[k]); };
  host.append(el('div', { class: 'form' }, wrap('y', 'Year'), wrap('mk', 'Make'), wrap('md', 'Model'), wrap('v', 'Engine and transmission')));
  options(sel.y, Object.keys(META.years).reverse().map(y => [y, y]), 'Select year');
  for (const k of ['mk', 'md', 'v']) options(sel[k], [], '—');
  let rows = [];
  const step = async from => {
    if (from === 'y') {
      rows = sel.y.value ? await loadYear(sel.y.value) : [];
      options(sel.mk, uniq(rows.map(r => r.make)).map(m => [m, m]), 'Select make');
      options(sel.md, [], '—'); options(sel.v, [], '—');
    } else if (from === 'mk') {
      options(sel.md, uniq(rows.filter(r => r.make === sel.mk.value).map(r => r.model)).map(m => [m, m]), 'Select model');
      options(sel.v, [], '—');
    } else if (from === 'md') {
      const vs = rows.filter(r => r.make === sel.mk.value && r.model === sel.md.value);
      options(sel.v, vs.map(r => [r.id, spec(r)]), vs.length > 1 ? 'Show all versions' : 'Select version');
      if (vs.length === 1) sel.v.value = vs[0].id;
      if (vs.length) onPick(vs.length === 1 ? vs : vs, sel);
    } else if (sel.v.value) onPick(rows.filter(r => String(r.id) === sel.v.value), sel);
    else onPick(rows.filter(r => r.make === sel.mk.value && r.model === sel.md.value), sel);
  };
  for (const k of ['y', 'mk', 'md', 'v']) sel[k].addEventListener('change', () => step(k));
  (async () => {
    for (const k of ['y', 'mk', 'md']) {
      if (!preset[k]) return;
      sel[k].value = preset[k];
      if (!sel[k].value) return;
      await step(k);
    }
  })();
  return sel;
}

/* ---------- pages ---------- */
const pages = {
  home() {
    picker($('#picker'), (vs, sel) => {
      const p = new URLSearchParams({ year: sel.y.value, make: sel.mk.value, model: sel.md.value });
      $('#go').setAttribute('href', 'find.html?' + p);
      $('#go').hidden = false;
    }, 'h');
  },

  find() {
    const out = $('#results');
    let current = [];
    const draw = () => {
      const s = settings();
      out.replaceChildren(...(current.length ? [el('h2', null, `${name(current[0])}: ${current.length} version${current.length > 1 ? 's' : ''}`), ...current.map(c => card(c, s))] : []));
    };
    $('#settings').append(settingsPanel(() => { draw(); announce('Fuel costs updated'); }));
    picker($('#picker'), (vs, sel) => {
      current = vs;
      history.replaceState(null, '', '?' + new URLSearchParams({ year: sel.y.value, make: sel.mk.value, model: sel.md.value }));
      draw();
      announce(`${vs.length} version${vs.length === 1 ? '' : 's'} shown`);
    }, 'f', { y: qs.get('year'), mk: qs.get('make'), md: qs.get('model') });
  },

  async car() {
    const out = $('#results');
    const y = qs.get('y');
    const c = META.years[y] ? (await loadYear(y)).find(r => String(r.id) === qs.get('id')) : null;
    if (!c) { out.replaceChildren(el('h1', null, 'Vehicle not found'), el('p', null, el('a', { href: 'find.html' }, 'Find a car'))); return; }
    document.title = `${name(c)} fuel economy — FuelEconomy.gov, Rebuilt`;
    const draw = () => {
      const s = settings();
      const cost = annualCost(c, s);
      const rows = [
        ['Fuel', c.fuel], ['Vehicle class', c.vclass], ['Engine and drive', spec(c)],
        ['Fuel to drive 25 miles', money2(cost / s.miles * 25)],
        ['Fuel to drive 100 miles', money2(cost / s.miles * 100)],
        ['Annual fuel cost', money(cost)],
        ['Tailpipe CO2, grams per mile', c.co2 >= 0 ? fmt(c.co2) : null],
        ['EPA fuel economy score (10 is best)', c.fe > 0 ? c.fe : null],
        ['EPA greenhouse gas score (10 is best)', c.ghg > 0 ? c.ghg : null],
        ['240-volt charge time, hours', c.charge || null], ['Electric motor', c.motor || null],
      ].filter(r => r[1] !== null && r[1] !== '');
      out.replaceChildren(
        el('h1', null, name(c)),
        card(c, s),
        el('div', { class: 'scroll' }, el('table', null, el('caption', null, 'Details'), el('tbody', null, rows.map(([k, v]) => el('tr', null, el('th', { scope: 'row' }, k), el('td', null, String(v))))))),
        el('p', null, el('a', { href: `https://web.archive.org/web/${META.stamp}/https://www.fueleconomy.gov/feg/Find.do?action=sbs&id=${c.id}` }, 'Look for the original page in the Wayback Machine'),
          ' · ', el('a', { href: `years/${c.year}.html` }, `All ${c.year} vehicles`)));
    };
    $('#settings').append(settingsPanel(() => { draw(); announce(`Fuel costs updated. Annual fuel cost ${money(annualCost(c))}`); }));
    draw();
  },

  async compare() {
    const out = $('#results');
    const asked = (qs.get('v') ?? picked().join(',')).split(',').filter(Boolean).slice(0, 4);
    const cars = [];
    for (const k of asked) {
      const [y, id] = k.split('-');
      if (!META.years[y]) continue;
      const c = (await loadYear(y)).find(r => String(r.id) === id);
      if (c) cars.push(c);
    }
    const setList = list => {
      store('fe-compare', list);
      location.search = list.length ? '?v=' + list.join(',') : '?v=';
    };
    const keys = cars.map(key);
    if (cars.length) store('fe-compare', keys);
    const draw = () => {
      if (!cars.length) { out.replaceChildren(el('p', null, 'No vehicles picked yet. Choose one below.')); return; }
      const s = settings();
      const row = (label, f, best) => {
        const vals = cars.map(f);
        if (vals.every(v => v === null || v === '')) return null;
        const nums = vals.filter(v => typeof v === 'number');
        const top = best && nums.length > 1 ? Math[best](...nums) : null;
        return el('tr', null, el('th', { scope: 'row' }, label), vals.map(v => el('td', null,
          v === null || v === '' ? '—' : typeof v === 'number' && /cost|sav/i.test(label) ? (v < 0 ? '−' : '') + money(Math.abs(v)) : String(v),
          v === top ? el('span', { class: 'tag' }, 'Best') : null)));
      };
      out.replaceChildren(el('div', { class: 'scroll' }, el('table', null,
        el('caption', null, 'Side-by-side comparison'),
        el('thead', null, el('tr', null, el('td'), cars.map(c => el('th', { scope: 'col' }, el('a', { href: carLink(c) }, name(c)), el('br'),
          el('button', { type: 'button', class: 'alt', 'aria-label': 'Remove ' + name(c), onclick: () => setList(keys.filter(k => k !== key(c))) }, 'Remove'))))),
        el('tbody', null,
          row('Combined MPG or MPGe', c => c.comb, 'max'), row('City', c => c.city, 'max'), row('Highway', c => c.hwy, 'max'),
          row('Annual fuel cost', c => Math.round(annualCost(c, s)), 'min'),
          row('5-year savings (or spending) vs. average new vehicle', c => Math.round(fiveYear(c, s)), 'max'),
          row('Tailpipe CO2, grams per mile', c => c.co2 >= 0 ? Math.round(c.co2) : null, 'min'),
          row('Electric MPGe (plug-in hybrid)', c => c.combA && c.atv === 'Plug-in Hybrid' ? c.combA : null, 'max'),
          row('Range, miles', c => c.range || null, 'max'),
          row('Fuel', c => c.fuel), row('Class', c => c.vclass), row('Engine and drive', spec)))));
    };
    $('#settings').append(settingsPanel(() => { draw(); announce('Comparison updated'); }));
    draw();
    if (cars.length < 4) {
      picker($('#picker'), vs => {
        announce(`${vs.length} version${vs.length === 1 ? '' : 's'} listed below, each with an Add button`);
        $('#choices').replaceChildren(el('p', null, 'Pick a version to add:'), ...vs.map(c => el('p', null,
          el('button', { type: 'button', class: 'alt', onclick: () => setList([...keys, key(c)]) }, 'Add ' + spec(c)))));
      }, 'c');
    } else $('#add').hidden = true;
  },

  search() {
    const f = $('#search');
    const years = Object.keys(META.years).reverse();
    options(f.from, years.map(y => [y, y]), 'From year');
    options(f.to, years.map(y => [y, y]), 'To year');
    f.from.value = f.to.value = String(META.current);
    options(f.make, META.makes.map(m => [m, m]), 'Any make');
    options(f.vclass, META.classes.map(m => [m, m]), 'Any class');
    for (const [k, v] of qs) if (f.elements[k] && f.elements[k].type !== 'checkbox') f.elements[k].value = v;
    let found = [], shown = 50;
    const draw = () => {
      const s = settings();
      const out = $('#results');
      out.replaceChildren(
        el('h2', null, `${fmt(found.length)} vehicle version${found.length === 1 ? '' : 's'} found`),
        ...found.slice(0, shown).map(c => card(c, s)));
      if (found.length > shown) out.append(el('button', { type: 'button', onclick: () => {
        const first = shown;
        shown += 50;
        draw();
        out.querySelectorAll('.vehicle h3 a')[first].focus();
        announce(`${Math.min(shown, found.length)} of ${fmt(found.length)} shown`);
      } }, 'Show 50 more'));
    };
    const run = async push => {
      let a = +f.from.value || META.current, b = +f.to.value || a;
      if (a > b) [a, b] = [b, a];
      $('#results').replaceChildren(el('p', null, 'Searching…'));
      const lists = await Promise.all(Object.keys(META.years).filter(y => y >= a && y <= b).map(loadYear));
      const q = f.q.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
      found = lists.flat().filter(c =>
        (!f.make.value || c.make === f.make.value) && (!f.vclass.value || c.vclass === f.vclass.value) &&
        (!f.type.value || (f.type.value === 'gas' ? !c.atv : c.atv === f.type.value)) &&
        (!f.drive.value || c.drive.includes(f.drive.value)) && (!+f.min.value || c.comb >= +f.min.value) &&
        q.every(w => `${c.make} ${c.model}`.toLowerCase().includes(w)));
      const s = settings();
      const by = { mpg: (x, y) => y.comb - x.comb, cost: (x, y) => annualCost(x, s) - annualCost(y, s),
        new: (x, y) => y.year - x.year || name(x).localeCompare(name(y)), name: (x, y) => name(x).localeCompare(name(y)) }[f.sort.value];
      found.sort(by);
      shown = 50;
      announce(`${fmt(found.length)} vehicle versions found`);
      if (push) history.pushState(null, '', '?' + new URLSearchParams([...new FormData(f)].filter(([, v]) => v)));
      draw();
    };
    f.addEventListener('submit', e => { e.preventDefault(); run(true); });
    addEventListener('popstate', () => location.reload());
    $('#settings').append(settingsPanel(async () => { await run(false); announce('Fuel costs updated'); }));
    run(false);
  },

  best() {
    const f = $('#best');
    options(f.year, Object.keys(META.years).reverse().map(y => [y, y]), 'Year');
    options(f.vclass, META.classes.map(m => [m, m]), 'All classes');
    f.year.value = META.years[qs.get('year')] ? qs.get('year') : String(META.current);
    f.vclass.value = qs.get('class') || '';
    f.ev.checked = qs.get('ev') === '1';
    const draw = async () => {
      const all = (await loadYear(f.year.value)).filter(c => c.comb && (!f.vclass.value || c.vclass === f.vclass.value));
      const rows = all.filter(c => f.ev.checked || !isEV(c));
      const list = (title, sorted) => {
        const seen = new Set();
        const top = sorted.filter(c => { const k = c.make + c.model; if (seen.has(k)) return false; seen.add(k); return true; }).slice(0, 10);
        return el('div', { class: 'scroll' }, el('table', null, el('caption', null, title),
          el('thead', null, el('tr', null, el('th', { scope: 'col' }, 'Vehicle'), el('th', { scope: 'col', class: 'n' }, 'City/Hwy'), el('th', { scope: 'col', class: 'n' }, 'Combined'))),
          el('tbody', null, top.map(c => el('tr', null, el('td', null, el('a', { href: carLink(c) }, name(c)), el('div', { class: 'meta' }, spec(c))),
            el('td', { class: 'n' }, `${c.city}/${c.hwy}`), el('td', { class: 'n' }, el('b', null, `${c.comb} ${unit(c)}`)))))));
      };
      $('#results').replaceChildren(el('div', { class: 'pair' },
        list(`Best fuel economy, ${f.year.value}`, [...rows].sort((a, b) => b.comb - a.comb)),
        list(`Worst fuel economy, ${f.year.value}`, [...rows].sort((a, b) => a.comb - b.comb))));
      announce(`Best and worst lists shown for ${f.year.value}`);
    };
    f.addEventListener('submit', e => e.preventDefault());
    f.addEventListener('change', () => {
      history.replaceState(null, '', '?' + new URLSearchParams({ year: f.year.value, class: f.vclass.value, ev: f.ev.checked ? '1' : '' }));
      draw();
    });
    draw();
  },

  calculators() {
    const s = settings();
    const trip = $('#trip');
    trip.price.value = s.prices.Regular;
    const doTrip = () => {
      const miles = +trip.miles.value * (trip.round.checked ? 2 : 1), mpg = +trip.mpg.value, price = +trip.price.value;
      $('#trip-out').textContent = miles > 0 && mpg > 0 && price > 0 ? `${money2(miles / mpg * price)} for ${fmt(miles)} miles, using ${(miles / mpg).toFixed(1)} gallons` : 'Fill in all three numbers.';
    };
    trip.addEventListener('input', doTrip); trip.addEventListener('submit', e => e.preventDefault()); doTrip();
    const sv = $('#saver');
    sv.miles.value = s.miles; sv.price.value = s.prices.Regular;
    const doSave = () => {
      const [a, b, miles, price] = [sv.a, sv.b, sv.miles, sv.price].map(i => +i.value);
      if (!(a > 0 && b > 0 && miles > 0 && price > 0)) { $('#saver-out').textContent = 'Fill in all four numbers.'; return; }
      const d = (miles / a - miles / b) * price;
      $('#saver-out').textContent = `${d >= 0 ? 'The second vehicle saves' : 'The second vehicle costs'} ${money(Math.abs(d))} ${d >= 0 ? 'a year' : 'more a year'}, or ${money(Math.abs(d) * 5)} over 5 years.`;
    };
    sv.addEventListener('input', doSave); sv.addEventListener('submit', e => e.preventDefault()); doSave();
    const sp = $('#speed');
    sp.price.value = s.prices.Regular;
    const doSpeed = () => {
      const price = +sp.price.value, speed = +sp.mph.value;
      const extra = Math.max(0, (speed - 50) / 5) * 0.28 * (price / META.tipPrice);
      $('#speed-out').textContent = price > 0 ? `At ${speed} mph, it is like paying ${money2(price + extra)} a gallon instead of ${money2(price)}.` : 'Enter a fuel price.';
    };
    sp.addEventListener('input', doSpeed); sp.addEventListener('submit', e => e.preventDefault()); doSpeed();
  },

  mympg() {
    const f = $('#log');
    f.date.value = new Date().toLocaleDateString('en-CA');
    const draw = () => {
      const rows = store('fe-mympg') || [];
      const miles = rows.reduce((t, r) => t + r.miles, 0), gal = rows.reduce((t, r) => t + r.gal, 0);
      $('#results').replaceChildren(rows.length ? el('div', null,
        el('p', null, 'Your average: ', el('span', { class: 'big' }, (miles / gal).toFixed(1) + ' MPG'), ` from ${rows.length} fill-up${rows.length > 1 ? 's' : ''}`),
        el('div', { class: 'scroll' }, el('table', null, el('caption', null, 'Your fill-ups'),
          el('thead', null, el('tr', null, ['Date', 'Miles', 'Gallons', 'MPG', 'Remove'].map(h => el('th', { scope: 'col' }, h)))),
          el('tbody', null, rows.map((r, i) => el('tr', null, el('td', null, r.date), el('td', null, fmt(r.miles)), el('td', null, r.gal.toFixed(2)), el('td', null, (r.miles / r.gal).toFixed(1)),
            el('td', null, el('button', { type: 'button', class: 'alt', 'aria-label': `Remove fill-up of ${r.date}`, onclick: () => {
              rows.splice(i, 1); store('fe-mympg', rows); draw();
              const left = document.querySelectorAll('#results tbody button');
              (left[Math.min(i, left.length - 1)] || f.date).focus();
              announce(`Fill-up removed. ${rows.length} left`);
            } }, '×'))))))))
        : el('p', null, 'No fill-ups yet.'));
    };
    f.addEventListener('submit', e => {
      e.preventDefault();
      const miles = +f.miles.value, gal = +f.gal.value;
      if (!(miles > 0 && gal > 0)) return;
      const rows = store('fe-mympg') || [];
      rows.push({ date: f.date.value, miles, gal });
      if (!store('fe-mympg', rows)) { $('#results').textContent = 'This browser will not let the page save your log.'; return; }
      f.miles.value = f.gal.value = '';
      draw();
      announce(`Fill-up added: ${(miles / gal).toFixed(1)} MPG`);
    });
    draw();
  },
};
function money2(n) { return '$' + n.toFixed(2); }

(async () => {
  if (!pages[page] && !picked().length) return;
  try {
    META = await getJSON('data/meta.json');
    if (pages[page]) await pages[page]();
    tray();
  } catch (e) {
    console.error(e);
    const t = $('#results') || $('#picker');
    if (t) t.append(el('p', { class: 'notice', role: 'alert' }, 'The vehicle data did not load. Reload the page to try again.'));
  }
})();
