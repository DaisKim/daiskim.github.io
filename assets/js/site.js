/* DaisKim 보안·AI 노트 — client side behaviour (theme toggle, view toggle, filter, search, pagination) */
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

  /* ---------- list / card view toggle (persisted in localStorage) ---------- */
  var VIEW_KEY = 'daiskim-view';
  var viewButtons = Array.prototype.slice.call(document.querySelectorAll('.view-toggle .view-btn'));

  function currentView() {
    return root.getAttribute('data-view') === 'card' ? 'card' : 'list';
  }

  function syncViewButtons() {
    var view = currentView();
    viewButtons.forEach(function (btn) {
      var on = btn.getAttribute('data-view') === view;
      btn.classList.toggle('is-active', on);
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
  }

  function setView(view) {
    view = view === 'card' ? 'card' : 'list';
    root.setAttribute('data-view', view);
    try {
      localStorage.setItem(VIEW_KEY, view);
    } catch (e) {}
    syncViewButtons();
  }

  viewButtons.forEach(function (btn) {
    btn.addEventListener('click', function () {
      setView(btn.getAttribute('data-view'));
    });
  });
  syncViewButtons();

  /* ---------- post list: category filter, instant search, 10-per-page pagination ---------- */
  var grid = document.getElementById('postGrid');
  var searchInput = document.getElementById('postSearch');

  if (grid) {
    var PER_PAGE = 10;
    var cards = Array.prototype.slice.call(grid.querySelectorAll('.card'));
    var tabs = Array.prototype.slice.call(document.querySelectorAll('.filter-tabs .tab'));
    var countEl = document.getElementById('resultCount');
    var emptyEl = document.getElementById('noResults');
    var paginationEl = document.getElementById('pagination');
    var listTop = document.getElementById('posts') || grid;
    var searchIndex = {};

    var indexEl = document.getElementById('searchIndex');
    if (indexEl) {
      try {
        JSON.parse(indexEl.textContent || '[]').forEach(function (row) {
          if (row && row.s && row.x) searchIndex[row.s] = row.x;
        });
      } catch (e) {}
    }

    var state = { cat: 'all', q: '', page: 1 };

    function norm(s) {
      return String(s || '')
        .toLowerCase()
        .replace(/\s+/g, ' ')
        .trim();
    }

    function matches(card, words) {
      if (state.cat !== 'all' && card.getAttribute('data-category') !== state.cat) return false;
      if (!words.length) return true;
      var slug = card.getAttribute('data-slug');
      var hay = norm(
        card.getAttribute('data-title') +
          ' ' +
          card.getAttribute('data-tags') +
          ' ' +
          card.getAttribute('data-excerpt') +
          ' ' +
          (searchIndex[slug] || '')
      );
      return words.every(function (w) {
        return hay.indexOf(w) !== -1;
      });
    }

    function pageNumbers(current, total) {
      var list = [];
      if (total <= 7) {
        for (var i = 1; i <= total; i++) list.push(i);
        return list;
      }
      list.push(1);
      var start = Math.max(2, current - 1);
      var end = Math.min(total - 1, current + 1);
      if (start > 2) list.push('…');
      for (var n = start; n <= end; n++) list.push(n);
      if (end < total - 1) list.push('…');
      list.push(total);
      return list;
    }

    function renderPagination(totalPages) {
      if (!paginationEl) return;
      if (totalPages <= 1) {
        paginationEl.hidden = true;
        paginationEl.innerHTML = '';
        return;
      }
      var active = document.activeElement;
      var hadFocus = !!(active && paginationEl.contains(active));
      var focusPage = hadFocus ? active.getAttribute('data-page') : null;

      var parts = [];
      parts.push(
        '<button type="button" class="page-btn page-btn--nav" data-page="' +
          (state.page - 1) +
          '" aria-label="이전 페이지"' +
          (state.page <= 1 ? ' disabled' : '') +
          '><span class="page-arrow" aria-hidden="true">‹</span> 이전</button>'
      );
      pageNumbers(state.page, totalPages).forEach(function (n) {
        if (n === '…') {
          parts.push('<span class="page-ellipsis" aria-hidden="true">…</span>');
          return;
        }
        var cur = n === state.page;
        parts.push(
          '<button type="button" class="page-btn" data-page="' +
            n +
            '"' +
            (cur ? ' aria-current="page"' : '') +
            ' aria-label="' +
            n +
            '페이지' +
            (cur ? ' (현재 페이지)' : '') +
            '">' +
            n +
            '</button>'
        );
      });
      parts.push(
        '<button type="button" class="page-btn page-btn--nav" data-page="' +
          (state.page + 1) +
          '" aria-label="다음 페이지"' +
          (state.page >= totalPages ? ' disabled' : '') +
          '>다음 <span class="page-arrow" aria-hidden="true">›</span></button>'
      );
      paginationEl.innerHTML = parts.join('');
      paginationEl.hidden = false;

      if (hadFocus) {
        var target = paginationEl.querySelector('[data-page="' + focusPage + '"]');
        if (!target || target.disabled) target = paginationEl.querySelector('[aria-current="page"]');
        if (target) target.focus({ preventScroll: true });
      }
    }

    function syncUrl() {
      try {
        var url = new URL(window.location.href);
        if (state.page > 1) url.searchParams.set('page', String(state.page));
        else url.searchParams.delete('page');
        window.history.replaceState(null, '', url.pathname + url.search + url.hash);
      } catch (e) {}
    }

    function apply() {
      var words = state.q ? state.q.split(' ').filter(Boolean) : [];
      var matched = [];
      cards.forEach(function (card) {
        if (matches(card, words)) matched.push(card);
      });
      var total = matched.length;
      var totalPages = Math.max(1, Math.ceil(total / PER_PAGE));
      if (state.page > totalPages) state.page = totalPages;
      if (state.page < 1) state.page = 1;
      var startIdx = (state.page - 1) * PER_PAGE;
      var endIdx = Math.min(total, startIdx + PER_PAGE);

      for (var i = 0; i < cards.length; i++) cards[i].hidden = true;
      for (var j = startIdx; j < endIdx; j++) matched[j].hidden = false;

      if (countEl) {
        if (total === 0) countEl.textContent = '0개의 글';
        else if (totalPages > 1)
          countEl.textContent =
            total +
            '개의 글 · ' +
            (startIdx + 1) +
            '–' +
            endIdx +
            ' 표시 (' +
            state.page +
            '/' +
            totalPages +
            '페이지)';
        else if (total > 1) countEl.textContent = total + '개의 글 · 1–' + total + ' 표시';
        else countEl.textContent = total + '개의 글';
      }
      if (emptyEl) emptyEl.hidden = total !== 0;
      renderPagination(totalPages);
      syncUrl();
    }

    function goToPage(p) {
      state.page = p;
      apply();
      try {
        listTop.scrollIntoView({ behavior: 'smooth', block: 'start' });
      } catch (e) {
        listTop.scrollIntoView();
      }
    }

    if (paginationEl) {
      paginationEl.addEventListener('click', function (ev) {
        var btn = ev.target && ev.target.closest ? ev.target.closest('button[data-page]') : null;
        if (!btn || btn.disabled) return;
        var p = parseInt(btn.getAttribute('data-page'), 10);
        if (!(p >= 1) || p === state.page) return;
        goToPage(p);
      });
    }

    tabs.forEach(function (tab) {
      tab.addEventListener('click', function () {
        state.cat = tab.getAttribute('data-filter') || 'all';
        state.page = 1;
        tabs.forEach(function (t) {
          var on = t === tab;
          t.classList.toggle('is-active', on);
          t.setAttribute('aria-pressed', on ? 'true' : 'false');
        });
        apply();
      });
    });

    if (searchInput) {
      searchInput.addEventListener('input', function () {
        state.q = norm(searchInput.value);
        state.page = 1;
        apply();
      });
    }

    // pre-fill from ?q=... (also used by the header "검색" link) and ?page=...
    try {
      var params = new URLSearchParams(window.location.search);
      var q0 = params.get('q');
      if (q0 && searchInput) {
        searchInput.value = q0;
        state.q = norm(q0);
      }
      var p0 = parseInt(params.get('page') || '1', 10);
      if (p0 > 1) state.page = p0;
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
