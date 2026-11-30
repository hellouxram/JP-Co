/*!
 * JP & Co. Technologies — site behaviour (vanilla JavaScript, no framework).
 *
 * Every page is complete HTML; this file adds progressive enhancements only:
 *   Header        hairline once the page scrolls
 *   ThemeToggle   light/dark switch, stored choice, follows the system otherwise
 *   MobileNav     accessible full-screen menu
 *   HeroMedia     original wave video over the static poster, when motion is allowed
 *   MotionControl visible pause/play button for the hero video
 *   ContactForm   validation and Formspree submission
 *   Footer        current year
 *
 * Without JavaScript the pages still work: content and links are in the HTML,
 * the hero shows the static poster, and the form posts straight to Formspree.
 */
(function () {
  'use strict';

  var root = document.documentElement;
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  var systemDark = window.matchMedia('(prefers-color-scheme: dark)');

  /* ---------------------------------------------------------------- Header */
  var header = document.querySelector('.site-header');
  function updateHeader() {
    if (header) header.classList.toggle('is-scrolled', window.scrollY > 8 || isMenuOpen());
  }
  window.addEventListener('scroll', updateHeader, { passive: true });

  /* ----------------------------------------------------------- ThemeToggle */
  var THEME_KEY = 'jp-theme';
  function storedTheme() {
    try { var v = localStorage.getItem(THEME_KEY); return v === 'light' || v === 'dark' ? v : null; } catch (_) { return null; }
  }
  function applyTheme(theme) {
    root.dataset.theme = theme;
    document.querySelectorAll('.theme-toggle').forEach(function (btn) {
      var next = theme === 'dark' ? 'light' : 'dark';
      btn.setAttribute('aria-label', 'Switch to ' + next + ' theme');
      btn.setAttribute('aria-pressed', theme === 'dark' ? 'true' : 'false');
      btn.title = 'Switch to ' + next + ' theme';
    });
  }
  applyTheme(root.dataset.theme === 'dark' ? 'dark' : 'light');
  document.querySelectorAll('.theme-toggle').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var next = root.dataset.theme === 'dark' ? 'light' : 'dark';
      applyTheme(next);
      try { localStorage.setItem(THEME_KEY, next); } catch (_) { /* storage unavailable: choice lasts for this page */ }
    });
  });
  systemDark.addEventListener('change', function (e) {
    if (!storedTheme()) applyTheme(e.matches ? 'dark' : 'light');
  });

  /* ------------------------------------------------------------- MobileNav */
  var menuBtn = document.querySelector('.menu-toggle');
  var panel = document.getElementById('mobile-navigation');
  function isMenuOpen() { return !!panel && !panel.hidden; }
  function background() {
    return [document.getElementById('main'), document.querySelector('.site-footer')].filter(Boolean);
  }
  function openMenu() {
    panel.hidden = false;
    menuBtn.setAttribute('aria-expanded', 'true');
    menuBtn.setAttribute('aria-label', 'Close menu');
    document.body.style.overflow = 'hidden';
    background().forEach(function (el) { el.setAttribute('inert', ''); });
    var first = panel.querySelector('a, button');
    if (first) first.focus();
    updateHeader();
  }
  function closeMenu(returnFocus) {
    if (!isMenuOpen()) return;
    panel.hidden = true;
    menuBtn.setAttribute('aria-expanded', 'false');
    menuBtn.setAttribute('aria-label', 'Open menu');
    document.body.style.overflow = '';
    background().forEach(function (el) { el.removeAttribute('inert'); });
    if (returnFocus) menuBtn.focus();
    updateHeader();
  }
  if (menuBtn && panel) {
    menuBtn.addEventListener('click', function () { if (isMenuOpen()) closeMenu(true); else openMenu(); });
    panel.addEventListener('click', function (e) { if (e.target.closest('a')) closeMenu(false); });
    document.addEventListener('keydown', function (e) {
      if (!isMenuOpen()) return;
      if (e.key === 'Escape') { e.preventDefault(); closeMenu(true); return; }
      if (e.key !== 'Tab') return;
      var items = [menuBtn].concat(Array.prototype.slice.call(panel.querySelectorAll('a[href], button:not([disabled])')));
      var first = items[0];
      var last = items[items.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
    window.matchMedia('(min-width: 1024px)').addEventListener('change', function (e) { if (e.matches) closeMenu(false); });
  }

  /* ---------------------------------------------- HeroMedia + MotionControl */
  var video = document.getElementById('hero-video');
  var motionBtn = document.getElementById('motion-toggle');
  if (video) {
    var desktop = window.matchMedia('(min-width: 768px)');
    var state = { userPaused: false, onScreen: true, loaded: false };

    var saveData = function () { return !!(navigator.connection && navigator.connection.saveData); };
    var eligible = function () { return !reduceMotion.matches && desktop.matches && !saveData(); };

    var showVideo = function (on) { video.hidden = !on; };
    var updateButton = function () {
      if (!motionBtn) return;
      motionBtn.hidden = !eligible() || !state.loaded;
      var paused = state.userPaused;
      motionBtn.setAttribute('aria-pressed', paused ? 'true' : 'false');
      motionBtn.querySelector('.label').textContent = paused ? 'Play background animation' : 'Pause background animation';
    };
    var pause = function () { if (!video.paused) video.pause(); };
    var play = function () {
      if (!video.src) { video.src = video.dataset.src; state.loaded = true; }
      video.muted = true;
      var p = video.play();
      if (p && p.catch) p.catch(function () { showVideo(false); });
    };
    var sync = function () {
      if (eligible() && !state.userPaused && state.onScreen && !document.hidden) play();
      else {
        pause();
        if (!eligible() || state.userPaused) showVideo(false);
      }
      updateButton();
    };

    video.addEventListener('playing', function () { showVideo(true); });
    video.addEventListener('error', function () { showVideo(false); if (motionBtn) motionBtn.hidden = true; });

    if (motionBtn) {
      motionBtn.addEventListener('click', function () {
        state.userPaused = !state.userPaused;
        sync();
      });
    }
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        state.onScreen = entries[0].isIntersecting;
        sync();
      }, { threshold: 0.05 }).observe(video.parentElement);
    }
    document.addEventListener('visibilitychange', sync);
    reduceMotion.addEventListener('change', sync);
    desktop.addEventListener('change', sync);
    if (navigator.connection && navigator.connection.addEventListener) navigator.connection.addEventListener('change', sync);
    sync();
  }

  /* ----------------------------------------------------------- ContactForm */
  var form = document.querySelector('form[data-contact-form]');
  if (form) setUpForm(form);

  function setUpForm(form) {
    var EMAIL = 'ram@jpandcotech.com';
    var endpoint = (form.getAttribute('data-endpoint') || '').trim();
    var SERVICES = {
      'ai-workflow-automation': 'AI & Workflow Automation',
      'product-design-ux': 'Product Design & UX',
      'saas-software-engineering': 'SaaS & Software Engineering',
      'product-strategy': 'Product Strategy',
    };
    var ORDER = ['name', 'email', 'business', 'projectType', 'details'];
    var field = function (n) { return document.getElementById('contact-' + n); };
    var status = form.querySelector('.status');
    var submit = form.querySelector('button[type="submit"]');
    var submitLabel = submit.querySelector('.label');

    var preset = SERVICES[new URLSearchParams(location.search).get('service')];
    if (preset) field('projectType').value = preset;

    var values = function () {
      var v = {};
      ORDER.concat('hpField').forEach(function (n) { v[n] = (form.elements[n] && form.elements[n].value) || ''; });
      return v;
    };

    var validate = function (v) {
      var e = {};
      if (!v.name.trim()) e.name = 'Please enter your name.';
      if (!v.email.trim()) e.email = 'Please enter your email address.';
      else if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.email.trim())) e.email = 'Please enter a valid email address, for example name@company.com.';
      if (!v.projectType) e.projectType = 'Please choose the type of project.';
      if (v.details.trim().length < 20) e.details = 'Please add a few sentences about your project (at least 20 characters).';
      if (v.details.length > 5000) e.details = 'Please keep project details under 5,000 characters.';
      return e;
    };

    var setFieldError = function (n, msg) {
      var input = field(n);
      if (!input) return;
      var errId = 'contact-' + n + '-error';
      var existing = document.getElementById(errId);
      if (existing) existing.remove();
      var described = (input.getAttribute('aria-describedby') || '').split(' ').filter(function (id) { return id && id !== errId; });
      if (msg) {
        input.setAttribute('aria-invalid', 'true');
        var p = document.createElement('p');
        p.id = errId;
        p.className = 'field-error';
        p.textContent = msg;
        input.insertAdjacentElement('afterend', p);
        described.push(errId);
      } else {
        input.setAttribute('aria-invalid', 'false');
      }
      if (described.length) input.setAttribute('aria-describedby', described.join(' '));
      else input.removeAttribute('aria-describedby');
    };

    var renderSummary = function (errors) {
      var old = document.getElementById('contact-error-summary');
      if (old) old.remove();
      var keys = ORDER.filter(function (n) { return errors[n]; });
      if (!keys.length) return null;
      var box = document.createElement('div');
      box.id = 'contact-error-summary';
      box.className = 'error-summary';
      box.tabIndex = -1;
      box.setAttribute('role', 'alert');
      var title = document.createElement('p');
      title.textContent = 'Please fix ' + (keys.length === 1 ? 'the following' : 'these ' + keys.length) + ' before continuing:';
      var ul = document.createElement('ul');
      keys.forEach(function (n) {
        var li = document.createElement('li');
        var a = document.createElement('a');
        a.href = '#contact-' + n;
        a.textContent = errors[n];
        a.addEventListener('click', function (e) { e.preventDefault(); field(n).focus(); });
        li.appendChild(a);
        ul.appendChild(li);
      });
      box.appendChild(title);
      box.appendChild(ul);
      form.insertBefore(box, form.querySelector('[data-required-note]'));
      return box;
    };

    var emailLink = '<a href="mailto:' + EMAIL + '">' + EMAIL + '</a>';
    var showStatus = function (html, isError) {
      status.innerHTML = html ? '<p class="status-box' + (isError ? ' is-error' : '') + '"' + (isError ? ' role="alert"' : '') + '>' + html + '</p>' : '';
      if (html) status.focus();
    };

    ORDER.forEach(function (n) {
      var input = field(n);
      if (!input) return;
      input.addEventListener('input', function () {
        if (input.getAttribute('aria-invalid') !== 'true') return;
        setFieldError(n, '');
        var errs = {};
        ORDER.forEach(function (k) {
          var el = document.getElementById('contact-' + k + '-error');
          if (el) errs[k] = el.textContent;
        });
        renderSummary(errs);
      });
    });

    var mailtoHref = function (v) {
      var details = v.details.trim();
      if (details.length > 1500) details = details.slice(0, 1500) + '… (truncated, please paste the rest of your message here)';
      var lines = ['Name: ' + v.name.trim(), 'Email: ' + v.email.trim()];
      if (v.business.trim()) lines.push('Business: ' + v.business.trim());
      lines.push('Project type: ' + v.projectType, '', details);
      return 'mailto:' + EMAIL + '?subject=' + encodeURIComponent('Project enquiry: ' + (v.projectType || 'General')) +
        '&body=' + encodeURIComponent(lines.join('\n'));
    };

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = values();
      var errors = validate(v);
      ORDER.forEach(function (n) { setFieldError(n, errors[n] || ''); });
      var summary = renderSummary(errors);
      if (summary) { showStatus(''); summary.focus(); return; }

      if (!endpoint) {
        window.location.href = mailtoHref(v);
        showStatus('Your email app should now open with your message ready to send. If nothing happened, please email ' + emailLink + ' directly.');
        return;
      }

      submit.disabled = true;
      submitLabel.textContent = 'Sending…';
      var controller = 'AbortController' in window ? new AbortController() : null;
      var timer = setTimeout(function () { if (controller) controller.abort(); }, 15000);
      fetch(endpoint, {
        method: 'POST',
        signal: controller ? controller.signal : undefined,
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({
          name: v.name.trim(),
          email: v.email.trim(),
          business: v.business.trim(),
          projectType: v.projectType,
          details: v.details.trim(),
          _subject: 'New enquiry via website: ' + v.projectType,
          _gotcha: v.hpField,
        }),
      })
        .then(function (res) {
          clearTimeout(timer);
          if (!res.ok) throw new Error('HTTP ' + res.status);
          var done = document.createElement('div');
          done.className = 'form-done';
          done.tabIndex = -1;
          done.setAttribute('role', 'status');
          done.innerHTML = '<h2>Thank you. Your enquiry has been received.</h2>' +
            '<p>We will reply to the email address you provided. If it is urgent, you can also email ' + emailLink + '.</p>';
          form.replaceWith(done);
          done.focus();
        })
        .catch(function () {
          clearTimeout(timer);
          submit.disabled = false;
          submitLabel.textContent = 'Send enquiry';
          showStatus('Sorry, your enquiry could not be sent. Please try again, or email ' + emailLink + ' directly.', true);
        });
    });
  }

  /* ---------------------------------------------------------------- Footer */
  var year = document.querySelector('[data-year]');
  if (year) year.textContent = String(new Date().getFullYear());

  updateHeader();
})();
