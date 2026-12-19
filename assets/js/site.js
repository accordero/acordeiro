(function () {
  var d = document, root = d.documentElement;
  root.classList.remove('no-js');
  try { localStorage.setItem('lang', root.lang.slice(0, 2)); } catch (e) {}

  // Header border on scroll
  var hdr = d.querySelector('.hdr');
  var onScroll = function () { hdr && hdr.classList.toggle('is-scrolled', window.scrollY > 8); };
  onScroll(); window.addEventListener('scroll', onScroll, { passive: true });

  // Mobile drawer
  var btn = d.querySelector('.menu-btn'), drawer = d.getElementById('drawer');
  if (btn && drawer) {
    btn.addEventListener('click', function () {
      var open = drawer.classList.toggle('is-open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    drawer.addEventListener('click', function (e) {
      if (e.target.closest('a')) { drawer.classList.remove('is-open'); btn.setAttribute('aria-expanded', 'false'); }
    });
  }

  // Reveal on scroll
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    d.querySelectorAll('.rv').forEach(function (el) { io.observe(el); });
  } else {
    d.querySelectorAll('.rv').forEach(function (el) { el.classList.add('in'); });
  }

  // Quote form -> WhatsApp or email, prefilled
  var form = d.getElementById('quote');
  if (form) {
    var build = function () {
      var t = form.dataset, f = form.elements, lines = [t.greet];
      [['name', t.lName], ['contact', t.lContact], ['service', t.lService], ['city', t.lCity], ['date', t.lDate], ['msg', t.lMsg]].forEach(function (p) {
        var v = (f[p[0]] && f[p[0]].value || '').trim();
        if (v) lines.push(p[1] + ': ' + v);
      });
      return lines.join('\n');
    };
    var selOk = function () {
      var w = form.querySelector('[data-sel]'); if (!w) return true;
      var ok = !!w.querySelector('input').value;
      w.classList.toggle('is-invalid', !ok);
      if (!ok) w.querySelector('.sel__btn').focus();
      return ok;
    };
    var st = form.querySelector('.form__status'), sb = form.querySelector('[type=submit]');
    var show = function (kind) { st.textContent = kind ? st.dataset[kind] : ''; st.className = 'form__status' + (kind ? ' is-' + kind : ''); };
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.reportValidity() || !selOk()) return;
      var f = form.elements, body = { lang: form.dataset.lang };
      ['name', 'contact', 'service', 'city', 'date', 'msg', 'company'].forEach(function (k) { if (f[k]) body[k] = f[k].value; });
      var lbl = sb.querySelector('.lbl2'), orig = lbl.innerHTML;
      sb.disabled = true; lbl.textContent = sb.dataset.sending; show('');
      fetch(form.action, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { if (!r.ok || !j.ok) throw 0; }); })
        .then(function () {
          show('ok'); form.reset();
          var w = form.querySelector('[data-sel]'); if (w) { var v = w.querySelector('.sel__val'); v.textContent = v.dataset.ph; w.querySelectorAll('[aria-selected]').forEach(function (o) { o.setAttribute('aria-selected', 'false'); }); }
        })
        .catch(function () { show('err'); })
        .then(function () { sb.disabled = false; lbl.innerHTML = orig; });
    });
    var wa = d.getElementById('quote-wa');
    if (wa) wa.addEventListener('click', function () {
      if (!form.reportValidity() || !selOk()) return;
      window.open('https://wa.me/' + form.dataset.wa + '?text=' + encodeURIComponent(build()), '_blank', 'noopener');
    });
  }

  // Custom select (listbox)
  d.querySelectorAll('[data-sel]').forEach(function (w) {
    var btn = w.querySelector('.sel__btn'), list = w.querySelector('.sel__list'), input = w.querySelector('input'),
        val = w.querySelector('.sel__val'), opts = [].slice.call(list.querySelectorAll('[role=option]')), act = -1;
    opts.forEach(function (o, i) { o.id = 'sel-opt-' + i; });
    var setActive = function (i) {
      act = (i + opts.length) % opts.length;
      opts.forEach(function (o, j) { o.classList.toggle('is-active', j === act); });
      list.setAttribute('aria-activedescendant', opts[act].id);
      opts[act].scrollIntoView({ block: 'nearest' });
    };
    var open = function () {
      list.hidden = false; w.classList.add('is-open'); btn.setAttribute('aria-expanded', 'true');
      var cur = opts.findIndex(function (o) { return o.getAttribute('aria-selected') === 'true'; });
      setActive(cur < 0 ? 0 : cur); list.focus();
    };
    var close = function (focusBtn) {
      list.hidden = true; w.classList.remove('is-open'); btn.setAttribute('aria-expanded', 'false');
      if (focusBtn) btn.focus();
    };
    var pick = function (i) {
      opts.forEach(function (o, j) { o.setAttribute('aria-selected', j === i ? 'true' : 'false'); });
      input.value = opts[i].dataset.value; val.textContent = opts[i].dataset.value;
      w.classList.add('has-value'); w.classList.remove('is-invalid'); close(true);
    };
    btn.addEventListener('click', function () { list.hidden ? open() : close(true); });
    btn.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); open(); }
    });
    list.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { e.preventDefault(); setActive(act + 1); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); setActive(act - 1); }
      else if (e.key === 'Home') { e.preventDefault(); setActive(0); }
      else if (e.key === 'End') { e.preventDefault(); setActive(opts.length - 1); }
      else if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(act); }
      else if (e.key === 'Escape' || e.key === 'Tab') { close(e.key === 'Escape'); }
    });
    opts.forEach(function (o, i) {
      o.addEventListener('click', function () { pick(i); });
      o.addEventListener('mousemove', function () { if (act !== i) setActive(i); });
    });
    d.addEventListener('click', function (e) { if (!w.contains(e.target) && !list.hidden) close(false); });
  });

  // Map: highlight provinces from the list
  var map = d.querySelector('.cm');
  d.querySelectorAll('.ar__prov li').forEach(function (li) {
    var codes = li.dataset.provs.split(' ');
    var on = function (v) {
      li.classList.toggle('is-hl', v);
      codes.forEach(function (c) { var p = map && map.querySelector('[data-prov="' + c + '"]'); if (p) p.classList.toggle('is-hl', v); });
    };
    li.addEventListener('mouseenter', function () { on(true); });
    li.addEventListener('mouseleave', function () { on(false); });
  });
  if (map) map.querySelectorAll('.cm__p').forEach(function (p) {
    var li = [].slice.call(d.querySelectorAll('.ar__prov li')).find(function (x) { return x.dataset.provs.split(' ').indexOf(p.dataset.prov) > -1; });
    p.addEventListener('mouseenter', function () { li && li.dispatchEvent(new Event('mouseenter')); });
    p.addEventListener('mouseleave', function () { li && li.dispatchEvent(new Event('mouseleave')); });
  });
})();

/* service photo carousel */
document.querySelectorAll('[data-car]').forEach(function (c) {
  var tr = c.querySelector('.car__track'), sl = tr.children, out = c.querySelector('[data-car-i]'),
      pv = c.querySelector('[data-car-prev]'), nx = c.querySelector('[data-car-next]');
  function idx() { var w = sl[0].getBoundingClientRect().width + parseFloat(getComputedStyle(tr).columnGap || 0); return Math.round(tr.scrollLeft / w); }
  function upd() {
    var i = idx(), end = tr.scrollLeft + tr.clientWidth >= tr.scrollWidth - 4;
    out.textContent = end ? sl.length : i + 1;
    pv.disabled = tr.scrollLeft < 4; nx.disabled = end;
  }
  function go(d) { var i = Math.max(0, Math.min(sl.length - 1, idx() + d)); tr.scrollTo({ left: sl[i].offsetLeft, behavior: 'smooth' }); }
  pv.addEventListener('click', function () { go(-1); });
  nx.addEventListener('click', function () { go(1); });
  tr.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') { e.preventDefault(); go(1); } if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); } });
  tr.addEventListener('scroll', function () { window.requestAnimationFrame(upd); }, { passive: true });
  window.addEventListener('resize', upd); upd();
});

/* hide floating WhatsApp while the hero buttons are on screen */
(function () {
  var fab = document.querySelector('.fab'), cta = document.querySelector('.hero__cta');
  if (!fab || !cta || !('IntersectionObserver' in window)) return;
  new IntersectionObserver(function (e) { fab.classList.toggle('is-off', e[0].isIntersecting); }).observe(cta);
})();

/* ===== Motion: staggered reveals, counters, hero parallax, map ===== */
(function () {
  var d = document;
  if (!('IntersectionObserver' in window)) return;
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  var seen = new Set(), list = [];
  var tag = function (el, i, mod) {
    if (!el || seen.has(el) || el.closest('.hx, .sp-hero, .fbar, .hdr, .drawer')) return;
    seen.add(el); el.classList.remove('rv'); el.classList.add('mo');
    if (mod) el.classList.add(mod);
    if (i) el.style.setProperty('--i', i);
    list.push(el);
  };

  // groups: children appear one after another
  ['.sc-grid', '.fx__list', '.cb__flow', '.ar__prov', '.faq', '.incl', '.steps', '.msteps', '.channels', '.related', '.ftr__grid', '.form__row']
    .forEach(function (sel) {
      d.querySelectorAll(sel).forEach(function (g) {
        g.classList.remove('rv'); seen.add(g);
        [].forEach.call(g.children, function (c, i) { tag(c, Math.min(i, 8)); });
      });
    });
  // headings and blocks
  d.querySelectorAll('.sec-head > *, .fx__h, .cb__copy > h2, .cb__copy > .lead, .ar__copy > h2, .ar__copy > .lead, .ar__foot, .contact__copy > h2, .contact__copy > .lead, .areas__copy > *, .intl, .car, .glc')
    .forEach(function (el) { tag(el, el.previousElementSibling && el.parentElement.matches('.sec-head') ? 1 : 0); });
  d.querySelectorAll('.cb__media, .ar__map').forEach(function (el) { tag(el, 0, 'mo--l'); });
  d.querySelectorAll('.cb__cta, .form').forEach(function (el) { tag(el, 1, 'mo--r'); });
  d.querySelectorAll('.sc__img, .cb__media figure').forEach(function (el) { el.classList.add('mo-img'); list.push(el); });
  d.querySelectorAll('.rv').forEach(function (el) { tag(el, 0); });

  // counters
  var count = function (el, delay) {
    var to = parseInt(el.textContent, 10); if (!to || to < 2) return;
    el.textContent = '0';
    setTimeout(function () {
      var t0 = null, dur = 1400 + to * 20;
      var step = function (t) {
        if (!t0) t0 = t;
        var p = Math.min((t - t0) / dur, 1), e = 1 - Math.pow(1 - p, 4);
        el.textContent = Math.round(to * e);
        if (p < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    }, delay || 0);
  };
  d.querySelectorAll('.fx__n').forEach(function (el) { el.dataset.count = '1'; list.push(el); });
  var hb = d.querySelector('.hx__badge b'); if (hb) count(hb, 900);

  // map
  var map = d.querySelector('.cm');
  if (map) {
    map.classList.add('mo-wait');
    map.querySelectorAll('.cm__p').forEach(function (p, i) { p.style.setProperty('--i', i); });
    map.querySelectorAll('.cm__pin').forEach(function (p, i) { p.style.setProperty('--i', i); });
    list.push(map);
  }

  var io = new IntersectionObserver(function (es) {
    es.forEach(function (en) {
      if (!en.isIntersecting) return;
      var el = en.target; io.unobserve(el);
      if (el.dataset.count) { var li = el.closest('li'); count(el, li ? (parseInt(li.style.getPropertyValue('--i') || 0, 10) * 90 + 200) : 0); }
      else if (el.classList.contains('cm')) { el.classList.add('mo-go'); el.classList.remove('mo-wait'); }
      else el.classList.add('mo-in');
    });
  }, { rootMargin: '0px 0px -10% 0px', threshold: .08 });
  list.forEach(function (el) { io.observe(el); });

  // hero parallax: scroll + pointer, on the independent `translate` property
  var hx = d.querySelector('.hx');
  if (hx) {
    var L = [[hx.querySelector('.hx__circle'), .10, 10], [hx.querySelector('.hx__brush'), .18, 18], [hx.querySelector('.hx__person'), .04, 6]];
    var mx = 0, my = 0, ticking = false;
    var paint = function () {
      ticking = false;
      var y = Math.min(window.scrollY, 900);
      L.forEach(function (l) { if (l[0]) l[0].style.translate = (mx * l[2]).toFixed(1) + 'px ' + (-y * l[1] + my * l[2]).toFixed(1) + 'px'; });
    };
    var req = function () { if (!ticking) { ticking = true; requestAnimationFrame(paint); } };
    window.addEventListener('scroll', req, { passive: true });
    if (matchMedia('(hover: hover) and (min-width: 960px)').matches) {
      hx.addEventListener('pointermove', function (e) {
        var r = hx.getBoundingClientRect();
        mx = (e.clientX - r.left) / r.width - .5; my = (e.clientY - r.top) / r.height - .5; req();
      });
      hx.addEventListener('pointerleave', function () { mx = my = 0; req(); });
    }
  }
})();
