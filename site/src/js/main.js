/* Axelsio Studio — main.js
   Progressive enhancement only: every page works without JavaScript.
   01 Mobile navigation · 02 Scroll reveals · 03 Work filters · 04 Enquiry form */
(function () {
  'use strict';

  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var SLOW = reduceMotion ? 0 : 320; // --ax-duration-slow

  /* 01 · Header + full-screen menu -------------------------------------- */
  var header = document.querySelector('.site-header');
  var toggle = document.querySelector('.nav-toggle');
  var sheet = document.getElementById('mobile-nav');
  if (toggle && sheet) {
    var closeTimer;
    var focusables = function () {
      return [toggle].concat(Array.prototype.slice.call(sheet.querySelectorAll('a[href]:not([tabindex="-1"])')));
    };
    var open = function () {
      clearTimeout(closeTimer);
      sheet.hidden = false;
      toggle.setAttribute('aria-expanded', 'true');
      document.documentElement.classList.add('nav-open');
      header.classList.add('is-scrolled');
      header.dataset.theme = 'dark';  /* the menu sheet is always dark */
      requestAnimationFrame(function () { sheet.classList.add('is-open'); });
      if (document.activeElement !== toggle) toggle.focus();
    };
    var close = function (returnFocus) {
      toggle.setAttribute('aria-expanded', 'false');
      sheet.classList.remove('is-open');
      document.documentElement.classList.remove('nav-open');
      onScroll();
      closeTimer = setTimeout(function () { sheet.hidden = true; }, SLOW);
      if (returnFocus) toggle.focus();
    };
    toggle.addEventListener('click', function () {
      toggle.getAttribute('aria-expanded') === 'true' ? close(false) : open();
    });
    document.addEventListener('keydown', function (ev) {
      if (toggle.getAttribute('aria-expanded') !== 'true') return;
      if (ev.key === 'Escape') { close(true); return; }
      if (ev.key === 'Tab') {
        var f = focusables(), first = f[0], last = f[f.length - 1];
        if (ev.shiftKey && document.activeElement === first) { ev.preventDefault(); last.focus(); }
        else if (!ev.shiftKey && document.activeElement === last) { ev.preventDefault(); first.focus(); }
      }
    });
  }
  /* The header takes the theme of whatever sits under it: Lime at the top, dark further down. */
  var mainEl = document.getElementById('main');
  var opening = mainEl && mainEl.firstElementChild;
  var setHead = function () { if (mainEl && opening) mainEl.style.setProperty('--head-h', opening.offsetHeight + 'px'); };
  var themeUnder = function () {
    if (!header) return;
    var y = header.offsetHeight + 1, x = Math.round(window.innerWidth / 2);
    var el = document.elementFromPoint(x, y), t = null;
    while (el && el !== document.body) {
      if (el !== header && !header.contains(el) && el.dataset && el.dataset.theme) { t = el.dataset.theme; break; }
      el = el.parentElement;
    }
    if (t && header.dataset.theme !== t) header.dataset.theme = t;
  };
  function onScroll() {
    if (!header || document.documentElement.classList.contains('nav-open')) return;
    header.classList.toggle('is-scrolled', window.scrollY > 40);
    themeUnder();
  }
  /* Scroll colour: one solid colour for the page that moves from each section's colour to the next
     as that section's top travels from 80% to 35% of the screen. Halfway, every section switches to
     the incoming theme so text always reads against the colour behind it. */
  var stageEls = [].slice.call(document.querySelectorAll('main > *, .site-footer .fcta'));
  // Homepage only (it opens with .lhero); every other page keeps static solid section colours.
  if (mainEl && mainEl.querySelector(':scope > .lhero') && stageEls.length > 1 && !reduceMotion) {
    var rgb = function (el) {
      var m = getComputedStyle(el).backgroundColor.match(/[\d.]+/g);
      return m && (m.length < 4 || +m[3] > 0) ? [+m[0], +m[1], +m[2]] : null;
    };
    var baseCol = rgb(mainEl) || [241, 241, 236], baseTheme = mainEl.dataset.theme || 'light';
    var cols = stageEls.map(function (el) { return rgb(el) || baseCol; });
    var themes = stageEls.map(function (el) { return el.dataset.theme || baseTheme; });
    var themed = [mainEl].concat(stageEls.filter(function (el) { return el.dataset.theme; }));
    var root = document.documentElement, stageTick = false, current = null;
    var stage = function () {
      var vh = window.innerHeight, y = window.scrollY;
      var maxY = document.documentElement.scrollHeight - vh, k = 0, p = 1, prevEnd = 0;
      for (var i = 1; i < stageEls.length; i++) {
        var topDoc = stageEls[i].getBoundingClientRect().top + y;
        // Starts when the section's top reaches 80% of the screen and ends at 35%, but never before the
        // page is scrolled (so the opening colour shows at the top) and always by the end of the page.
        // Short sections on the first screen take turns rather than all changing at once.
        var s0 = Math.max(prevEnd, topDoc - vh * 0.8), s1 = Math.max(s0 + vh * 0.25, topDoc - vh * 0.35);
        if (s1 > maxY) { s1 = maxY; s0 = Math.max(0, Math.min(s0, s1 - vh * 0.25)); }
        if (s1 <= s0) s1 = s0 + 1;
        prevEnd = s1;
        if (y < s0) break;
        k = i; p = Math.min(1, (y - s0) / (s1 - s0));
      }
      var from = cols[k > 0 ? k - 1 : 0], to = cols[k];
      var mix = from.map(function (f, n) { return Math.round(f + (to[n] - f) * p); });
      root.style.setProperty('--stage', 'rgb(' + mix.join(',') + ')');
      var t = (k > 0 && p < 0.5) ? themes[k - 1] : themes[k];
      if (t !== current) { current = t; themed.forEach(function (el) { el.dataset.theme = t; }); themeUnder(); }
      stageTick = false;
    };
    stage();
    root.classList.add('tone');
    window.addEventListener('scroll', function () { if (!stageTick) { stageTick = true; requestAnimationFrame(stage); } }, { passive: true });
    window.addEventListener('resize', stage);
  }

  /* Cursor shape (fine pointers only): a dot that rings links and grows into a Lime disc over work. */
  if (window.matchMedia('(hover: hover) and (pointer: fine)').matches && !reduceMotion) {
    var cur = document.createElement('div');
    cur.className = 'cursor'; cur.setAttribute('aria-hidden', 'true');
    cur.innerHTML = '<span class="cursor__label">View</span>';
    document.body.appendChild(cur);
    var cx = 0, cy = 0, tx = 0, ty = 0, raf = 0;
    var move = function () {
      cx += (tx - cx) * 0.35; cy += (ty - cy) * 0.35;
      cur.style.transform = 'translate(' + cx.toFixed(1) + 'px,' + cy.toFixed(1) + 'px)';
      raf = (Math.abs(tx - cx) + Math.abs(ty - cy) > 0.3) ? requestAnimationFrame(move) : 0;
    };
    document.addEventListener('pointermove', function (ev) {
      if (ev.pointerType !== 'mouse') return;
      tx = ev.clientX; ty = ev.clientY;
      if (!cur.classList.contains('is-on')) { cx = tx; cy = ty; cur.classList.add('is-on'); }
      var t = ev.target, view = t.closest && t.closest('.wcard__link, .reel a, .work-row a, .showcase a');
      var link = !view && t.closest && t.closest('a, button, summary, [role="button"]');
      var themed = t.closest && t.closest('[data-theme]');
      cur.classList.toggle('is-view', !!view);
      cur.classList.toggle('is-link', !!link);
      cur.classList.toggle('is-dark', !!themed && themed.dataset.theme === 'dark');
      if (!raf) raf = requestAnimationFrame(move);
    }, { passive: true });
    document.addEventListener('mouseleave', function () { cur.classList.remove('is-on'); });
  }

  setHead();
  window.addEventListener('resize', function () { setHead(); themeUnder(); });
  window.addEventListener('load', setHead);
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* 01b · Client logo marquee: a pause control for anyone who can't hover (WCAG 2.2.2) */
  var mqToggle = document.querySelector('[data-marquee-toggle]');
  var mq = document.querySelector('[data-logo-marquee]');
  if (mqToggle && mq) {
    mqToggle.addEventListener('click', function () {
      var paused = mqToggle.getAttribute('aria-pressed') !== 'true';
      mqToggle.setAttribute('aria-pressed', String(paused));
      mq.classList.toggle('is-paused', paused);
    });
  }

  /* 01c · Hero lens: a square window shows the old profile under the new one */
  var lens = document.querySelector('[data-lens]');
  var lensBtn = document.querySelector('[data-lens-toggle]');
  if (lens) {
    var top = lens.querySelector('.lens__top');
    var R = 90;
    lens.addEventListener('pointermove', function (ev) {
      if (lens.classList.contains('is-full') || ev.pointerType === 'touch') return;
      var b = lens.getBoundingClientRect(), x = ev.clientX - b.left, y = ev.clientY - b.top;
      top.style.clipPath = 'inset(' + Math.max(0, y - R) + 'px ' + Math.max(0, b.width - x - R) + 'px ' +
        Math.max(0, b.height - y - R) + 'px ' + Math.max(0, x - R) + 'px)';
    });
    lens.addEventListener('pointerleave', function () { if (!lens.classList.contains('is-full')) top.style.clipPath = ''; });
    if (lensBtn) lensBtn.addEventListener('click', function () {
      var on = lensBtn.getAttribute('aria-pressed') !== 'true';
      lensBtn.setAttribute('aria-pressed', String(on));
      lensBtn.querySelector('.label').textContent = on ? 'Show the new profile' : 'Show the old profile';
      lens.classList.toggle('is-full', on);
      top.style.clipPath = '';
    });
  }

  /* 01d · Scroll-linked type, drift and zoom (off with reduced motion) --- */
  if (!reduceMotion) {
    var rows = document.querySelectorAll('[data-marquee]');
    var drifts = document.querySelectorAll('[data-drift]');
    var zooms = document.querySelectorAll('[data-zoom]');
    var words = document.querySelectorAll('[data-words] .mani__w');
    var wordBox = document.querySelector('[data-words]');
    var reel = document.querySelector('[data-reel]');
    var ticking = false;
    var progress = function (el) {
      var b = el.getBoundingClientRect(), vh = window.innerHeight;
      return Math.min(1, Math.max(0, (vh - b.top) / (vh + b.height)));
    };
    var frame = function () {
      ticking = false;
      rows.forEach(function (r) {
        var p = progress(r.parentNode), dir = Number(r.dataset.marquee);
        r.style.transform = 'translateX(' + (dir < 0 ? -10 - p * 25 : -40 + p * 25) + '%)';
      });
      drifts.forEach(function (d) {
        if (window.innerWidth < 1024) { d.style.transform = ''; return; }
        var b = d.getBoundingClientRect(), off = (b.top + b.height / 2 - window.innerHeight / 2);
        d.style.transform = 'translateY(' + (off * Number(d.dataset.drift)).toFixed(1) + 'px)';
      });
      zooms.forEach(function (z) { z.style.transform = 'scale(' + (1.12 - progress(z.parentNode) * 0.12).toFixed(3) + ')'; });
      if (reel && window.innerWidth >= 600) {
        var rb = reel.getBoundingClientRect(), extra = Math.max(0, reel.scrollWidth - window.innerWidth);
        var rp = Math.min(1, Math.max(0, 1 - (rb.top + rb.height) / (window.innerHeight + rb.height)));
        reel.style.transform = 'translateX(' + (-rp * Math.min(extra, window.innerWidth * 0.6)).toFixed(1) + 'px)';
      } else if (reel) { reel.style.transform = ''; }
      if (wordBox) {
        var b = wordBox.getBoundingClientRect(), vh = window.innerHeight;
        var p = Math.min(1, Math.max(0, (vh * 0.85 - b.top) / (b.height + vh * 0.35)));
        var shown = [].filter.call(words, function (w) { return w.offsetParent !== null; });  /* phones show a shorter statement */
        var n = Math.round(p * shown.length);
        shown.forEach(function (w, i) { w.classList.toggle('is-lit', i < n); });
      }
    };
    var req = function () { if (!ticking) { ticking = true; requestAnimationFrame(frame); } };
    window.addEventListener('scroll', req, { passive: true });
    window.addEventListener('resize', req);
    frame();
  } else {
    document.querySelectorAll('[data-words] .mani__w').forEach(function (w) { w.classList.add('is-lit'); });
  }

  /* 01e · Folding lists: open from 600px up, folded on phones ------------ */
  var wide = window.matchMedia('(min-width: 600px)');
  var syncFolds = function () {
    document.querySelectorAll('details[data-open-wide]').forEach(function (d) { d.open = wide.matches; });
  };
  syncFolds();
  if (wide.addEventListener) wide.addEventListener('change', syncFolds);

  /* 02 · Scroll reveals (once, slow, ease-snap) --------------------------- */
  var reveals = document.querySelectorAll('.reveal');
  if (!('IntersectionObserver' in window) || reduceMotion) {
    reveals.forEach(function (el) { el.classList.add('is-in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add('is-in'); io.unobserve(entry.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  }

  /* 03 · Work filters ----------------------------------------------------- */
  var filterBar = document.querySelector('.filters');
  var grid = document.querySelector('[data-work-grid]');
  if (filterBar && grid) {
    var buttons = filterBar.querySelectorAll('[data-filter]');
    var items = grid.querySelectorAll('[data-category]');
    var status = document.querySelector('[data-filter-status]');
    var empty = document.querySelector('[data-empty]');
    var reset = document.querySelector('[data-filter-reset]');
    filterBar.hidden = false;

    var apply = function (key, push) {
      var shown = 0;
      buttons.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.filter === key)); });
      items.forEach(function (li) {
        if (!li.classList.contains('work-grid__item')) return;
        var match = key === 'all' || li.dataset.category.split(' ').indexOf(key) > -1;
        li.hidden = !match;
        li.classList.remove('is-entering');
        if (match) {
          shown++;
          void li.offsetWidth; // restart the entrance animation
          li.classList.add('is-entering');
          var t = li.querySelector('.reveal');
          if (t) t.classList.add('is-in');
        }
      });
      var total = grid.querySelectorAll('.work-grid__item').length;
      if (status) status.textContent = 'Showing ' + shown + ' of ' + total + ' projects';
      if (empty) empty.hidden = shown !== 0;
      if (push) {
        var url = new URL(window.location.href);
        if (key === 'all') url.searchParams.delete('service'); else url.searchParams.set('service', key);
        history.replaceState(null, '', url);
      }
    };
    buttons.forEach(function (b) { b.addEventListener('click', function () { apply(b.dataset.filter, true); }); });
    if (reset) reset.addEventListener('click', function () { apply('all', true); });
    var initial = new URLSearchParams(window.location.search).get('service');
    var valid = Array.prototype.some.call(buttons, function (b) { return b.dataset.filter === initial; });
    apply(valid ? initial : 'all', false);
  }

  /* 04 · Enquiry form ----------------------------------------------------- */
  var form = document.querySelector('[data-enquiry]');
  if (!form) return;

  var summary = form.querySelector('[data-summary]');
  var result = document.querySelector('[data-result]');
  var submit = form.querySelector('[data-submit]');
  var submitLabel = form.querySelector('[data-submit-label]');
  var endpoint = (form.dataset.endpoint || '').trim();
  var fallbackEmail = (form.dataset.fallbackEmail || '').trim();

  // Pre-select a service from ?service=slug (links from the Services page)
  var pre = new URLSearchParams(window.location.search).get('service');
  if (pre && form.service && form.service.querySelector('option[value="' + CSS.escape(pre) + '"]')) form.service.value = pre;

  var EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  var rules = {
    name: function (v) { return v.trim() ? '' : 'Enter your name.'; },
    email: function (v) {
      if (!v.trim()) return 'Enter your email address.';
      return EMAIL.test(v.trim()) ? '' : 'Enter an email address like name@company.com.';
    },
    service: function (v) { return v ? '' : 'Choose what you need help with, or “Not sure yet”.'; },
    timeline: function (v) { return v ? '' : 'Choose when you need it.'; },
    message: function (v) {
      var n = v.trim().length;
      if (!n) return 'Tell us a little about your project.';
      return n < 30 ? 'Add a bit more detail, at least 30 characters (' + n + ' so far).' : '';
    }
  };
  var labels = { name: 'Name', email: 'Email', service: 'What you need', timeline: 'When you need it', message: 'Your project' };

  var setError = function (name, msg) {
    var input = form.elements[name];
    var err = document.getElementById(name + '-error');
    if (!input || !err) return;
    if (msg) { input.setAttribute('aria-invalid', 'true'); err.textContent = msg; err.hidden = false; }
    else { input.removeAttribute('aria-invalid'); err.textContent = ''; err.hidden = true; }
  };
  var validateField = function (name) {
    var msg = rules[name](form.elements[name].value);
    setError(name, msg);
    return msg;
  };

  // E.01: validate on blur; re-validate live once a field has shown an error
  Object.keys(rules).forEach(function (name) {
    var input = form.elements[name];
    input.addEventListener('blur', function () { if (input.value || input.hasAttribute('aria-invalid')) validateField(name); });
    input.addEventListener('input', function () { if (input.hasAttribute('aria-invalid')) validateField(name); });
    input.addEventListener('change', function () { if (input.tagName === 'SELECT') validateField(name); });
  });

  var setBusy = function (busy) {
    if (busy) {
      submit.style.width = submit.offsetWidth + 'px'; // width locked (E.01 Loading)
      submit.setAttribute('aria-busy', 'true');
      submit.disabled = true;
      submitLabel.textContent = 'Sending…';
    } else {
      submit.removeAttribute('aria-busy');
      submit.disabled = false;
      submit.style.width = '';
      submitLabel.textContent = 'Send message';
    }
  };

  var esc = function (s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; };
  var ICON_CHECK = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12l5 5L20 6"/></svg>';
  var ICON_INFO = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 8v.01M12 11v6"/><rect x="3" y="3" width="18" height="18"/></svg>';

  var showResult = function (kind, html) {
    result.className = 'form-result form-result--' + kind;
    result.innerHTML = html;
    result.hidden = false;
    result.setAttribute('role', kind === 'success' ? 'status' : 'alert');
    result.focus();
  };

  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    if (submit.getAttribute('aria-busy') === 'true') return;

    var failed = Object.keys(rules).filter(function (n) { return validateField(n); });
    if (failed.length) {
      summary.innerHTML = '<h2 class="h4">Check ' + failed.length + ' field' + (failed.length > 1 ? 's' : '') + ' before sending</h2><ul>' +
        failed.map(function (n) { return '<li><a href="#' + n + '">' + labels[n] + ': ' + esc(rules[n](form.elements[n].value)) + '</a></li>'; }).join('') + '</ul>';
      summary.hidden = false;
      summary.focus();
      return;
    }
    summary.hidden = true;
    if (result) result.hidden = true;

    // Honeypot: bots fill hidden fields. Pretend nothing happened.
    if (form.elements.website && form.elements.website.value) return;

    var data = {};
    new FormData(form).forEach(function (v, k) { if (k !== 'website') data[k] = v; });

    // No backend configured: be honest, never fake a success.
    if (!endpoint) {
      var mail = fallbackEmail
        ? '<div class="btn-row"><a class="btn btn--primary btn--md" href="mailto:' + esc(fallbackEmail) + '?subject=' +
          encodeURIComponent('Project enquiry from ' + data.name) + '&body=' + encodeURIComponent(data.message) + '"><span>Email the studio instead</span></a></div>'
        : '';
      showResult('info',
        '<p class="label result-tag">' + ICON_INFO + 'Not sent</p>' +
        '<h2 class="h4">This form isn’t connected yet.</h2>' +
        '<p>Nothing was sent. Your answers are still in the form, so you won’t lose them.' +
        (fallbackEmail ? ' You can send the same details by email.' : ' Please check back soon.') + '</p>' + mail);
      return;
    }

    setBusy(true);
    var controller = 'AbortController' in window ? new AbortController() : null;
    var timer = setTimeout(function () { if (controller) controller.abort(); }, 15000);
    fetch(endpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
      body: JSON.stringify(data),
      signal: controller ? controller.signal : undefined
    }).then(function (res) {
      clearTimeout(timer);
      if (!res.ok) throw new Error('HTTP ' + res.status);
      setBusy(false);
      form.hidden = true;
      showResult('success',
        '<p class="label result-tag">' + ICON_CHECK + 'Sent</p>' +
        '<h2 class="h3">Message sent.</h2>' +
        '<p>Thanks, ' + esc(data.name.split(' ')[0]) + '. We’ve got your message and will reply to ' + esc(data.email) + '.</p>' +
        '<div class="btn-row"><button class="btn btn--secondary btn--md" type="button" data-again><span>Send another message</span></button></div>');
      var again = result.querySelector('[data-again]');
      again.addEventListener('click', function () {
        form.reset(); form.hidden = false; result.hidden = true; form.elements.name.focus();
      });
    }).catch(function (err) {
      clearTimeout(timer);
      setBusy(false);
      var timeout = err && err.name === 'AbortError';
      showResult('error',
        '<p class="label result-tag">' + ICON_INFO + 'Not sent</p>' +
        '<h2 class="h4">' + (timeout ? 'That took too long.' : 'Your message couldn’t be sent.') + '</h2>' +
        '<p>Nothing was lost — your answers are still in the form. Check your connection and try again' +
        (fallbackEmail ? ', or email <a class="link-plain" href="mailto:' + esc(fallbackEmail) + '">' + esc(fallbackEmail) + '</a>.' : '.') + '</p>');
    });
  });
})();
