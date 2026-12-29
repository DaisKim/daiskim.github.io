/* DaisKim 보안·AI 노트 — client side behaviour (theme toggle, filter, search) */
(function () {
  'use strict';

  var root = document.documentElement;

  /* ---------- dark / light theme ---------- */
  var THEME_KEY = 'daiskim-theme';
  var toggle = document.getElementById('themeToggle');

  function syncToggleLabel() {
    if (!toggle) return;
    var dark = root.getAttribute('data-theme') === 'dark';
    toggle.setAttribute('aria-label', dark ? '라이트 모드로 전환' : '다크 모드로 전환');
    toggle.setAttribute('aria-pressed', dark ? 'true' : 'false');
  }

  if (toggle) {
    syncToggleLabel();
    toggle.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try {
        localStorage.setItem(THEME_KEY, next);
      } catch (e) {}
      syncToggleLabel();
    });
  }

  /* ---------- home: category filter + instant search ---------- */
  var grid = document.getElementById('postGrid');
  var searchInput = document.getElementById('postSearch');

  if (grid && searchInput) {
    var cards = Array.prototype.slice.call(grid.querySelectorAll('.card'));
    var tabs = Array.prototype.slice.call(document.querySelectorAll('.filter-tabs .tab'));
    var countEl = document.getElementById('resultCount');
    var emptyEl = document.getElementById('noResults');
    var searchIndex = {};

    var indexEl = document.getElementById('searchIndex');
    if (indexEl) {
      try {
        JSON.parse(indexEl.textContent || '[]').forEach(function (row) {
          if (row && row.s && row.x) searchIndex[row.s] = row.x;
        });
      } catch (e) {}
    }

    var state = { cat: 'all', q: '' };

    function norm(s) {
      return String(s || '')
        .toLowerCase()
        .replace(/\s+/g, ' ')
        .trim();
    }

    function apply() {
      var words = state.q ? state.q.split(' ').filter(Boolean) : [];
      var shown = 0;
      cards.forEach(function (card) {
        var catOk = state.cat === 'all' || card.getAttribute('data-category') === state.cat;
        var qOk = true;
        if (words.length) {
          var slug = card.getAttribute('data-slug');
          var hay = norm(
            card.getAttribute('data-title') + ' ' + card.getAttribute('data-tags') + ' ' + card.getAttribute('data-excerpt') + ' ' + (searchIndex[slug] || '')
          );
          qOk = words.every(function (w) {
            return hay.indexOf(w) !== -1;
          });
        }
        var show = catOk && qOk;
        card.hidden = !show;
        if (show) shown++;
      });
      if (countEl) countEl.textContent = shown + '개의 글';
      if (emptyEl) emptyEl.hidden = shown !== 0;
    }

    tabs.forEach(function (tab) {
      tab.addEventListener('click', function () {
        state.cat = tab.getAttribute('data-filter') || 'all';
        tabs.forEach(function (t) {
          var on = t === tab;
          t.classList.toggle('is-active', on);
          t.setAttribute('aria-pressed', on ? 'true' : 'false');
        });
        apply();
      });
    });

    searchInput.addEventListener('input', function () {
      state.q = norm(searchInput.value);
      apply();
    });

    // pre-fill from ?q=... (also used by the header "검색" link)
    try {
      var params = new URLSearchParams(window.location.search);
      var q0 = params.get('q');
      if (q0) {
        searchInput.value = q0;
        state.q = norm(q0);
      }
    } catch (e) {}

    apply();
  }

  /* ---------- header search link / "/" shortcut ---------- */
  var navSearch = document.getElementById('navSearch');
  function focusSearch() {
    if (!searchInput) return false;
    var section = document.getElementById('posts') || searchInput;
    section.scrollIntoView({ behavior: 'smooth', block: 'start' });
    searchInput.focus({ preventScroll: true });
    return true;
  }
  if (navSearch) {
    navSearch.addEventListener('click', function (ev) {
      if (searchInput) {
        ev.preventDefault();
        focusSearch();
      }
    });
  }
  if (window.location.hash === '#search' && searchInput) {
    setTimeout(focusSearch, 60);
  }
  document.addEventListener('keydown', function (ev) {
    if (ev.key !== '/' || ev.ctrlKey || ev.metaKey || ev.altKey) return;
    var el = document.activeElement;
    var tag = (el && el.tagName) || '';
    if (tag === 'INPUT' || tag === 'TEXTAREA' || (el && el.isContentEditable)) return;
    if (searchInput) {
      ev.preventDefault();
      focusSearch();
    }
  });
})();
