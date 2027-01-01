(function () {
  'use strict';

  var root = document.body.dataset.root || '';
  var html = document.documentElement;

  // Theme toggle
  var themeBtn = document.querySelector('.theme-toggle');
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      var next = html.dataset.theme === 'dark' ? 'light' : 'dark';
      html.dataset.theme = next;
      try { localStorage.setItem('ac-theme', next); } catch (e) {}
    });
  }

  // Mobile navigation
  var navToggle = document.querySelector('.nav-toggle');
  var backdrop = document.querySelector('.sidebar-backdrop');
  function closeNav() {
    document.body.classList.remove('nav-open');
    if (navToggle) navToggle.setAttribute('aria-expanded', 'false');
  }
  if (navToggle) {
    navToggle.addEventListener('click', function () {
      var open = document.body.classList.toggle('nav-open');
      navToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }
  if (backdrop) backdrop.addEventListener('click', closeNav);
  document.querySelectorAll('.sidebar a').forEach(function (a) {
    a.addEventListener('click', closeNav);
  });

  // Copy buttons on code blocks
  document.querySelectorAll('.prose pre').forEach(function (pre) {
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'copy-btn';
    btn.textContent = '复制';
    btn.addEventListener('click', function () {
      var code = pre.querySelector('code');
      var text = code ? code.innerText : pre.innerText;
      if (!navigator.clipboard) return;
      navigator.clipboard.writeText(text).then(function () {
        btn.textContent = '已复制';
        setTimeout(function () { btn.textContent = '复制'; }, 1400);
      });
    });
    pre.appendChild(btn);
  });

  // External links
  document.querySelectorAll('.prose a[href^="http"], .home-content a[href^="http"]').forEach(function (a) {
    if (a.hostname !== window.location.hostname) {
      a.target = '_blank';
      a.rel = 'noopener';
    }
  });

  // TOC highlight
  var tocLinks = Array.prototype.slice.call(document.querySelectorAll('.wiki-toc a[href^="#"]'));
  if (tocLinks.length) {
    var headingTargets = tocLinks.map(function (a) {
      var id = decodeURIComponent(a.getAttribute('href').slice(1));
      return document.getElementById(id);
    }).filter(Boolean);
    if ('IntersectionObserver' in window && headingTargets.length) {
      var observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          tocLinks.forEach(function (a) {
            a.classList.toggle('active', a.getAttribute('href') === '#' + entry.target.id);
          });
        });
      }, { rootMargin: '-80px 0px -70% 0px', threshold: 0 });
      headingTargets.forEach(function (el) { observer.observe(el); });
    }
  }

  // Search
  var modal = document.getElementById('search-modal');
  var input = document.getElementById('search-input');
  var resultsEl = document.getElementById('search-results');
  var searchTrigger = document.querySelector('.search-trigger');
  var searchClose = document.querySelector('.search-close');
  var index = null;
  var indexPromise = null;

  function loadIndex() {
    if (index) return Promise.resolve(index);
    if (!indexPromise) {
      indexPromise = fetch(root + 'search-index.json').then(function (res) {
        if (!res.ok) throw new Error('search index failed');
        return res.json();
      }).then(function (data) {
        index = data;
        return data;
      });
    }
    return indexPromise;
  }

  function escapeHtml(str) {
    return String(str).replace(/[&<>"']/g, function (ch) {
      return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[ch];
    });
  }

  function snippet(text, term) {
    var lower = text.toLowerCase();
    var pos = lower.indexOf(term.toLowerCase());
    if (pos < 0) return escapeHtml(text.slice(0, 140)) + (text.length > 140 ? '…' : '');
    var start = Math.max(0, pos - 50);
    var end = Math.min(text.length, pos + term.length + 90);
    var before = text.slice(start, pos);
    var hit = text.slice(pos, pos + term.length);
    var after = text.slice(pos + term.length, end);
    return (start > 0 ? '…' : '') + escapeHtml(before) + '<mark>' + escapeHtml(hit) + '</mark>' + escapeHtml(after) + (end < text.length ? '…' : '');
  }

  function searchTerms(term) {
    return term.trim().toLowerCase().split(/\s+/).filter(Boolean);
  }

  function renderResults(term) {
    var tokens = searchTerms(term);
    if (!tokens.length) {
      resultsEl.innerHTML = '<p class="search-hint">输入关键词、脚本名或章节标题搜索全部文档。</p>';
      return;
    }
    var matches = index.map(function (item) {
      var title = String(item.title || '').toLowerCase();
      var keywords = (item.keywords || []).map(function (k) { return String(k).toLowerCase(); });
      var headings = (item.headings || []).map(function (h) { return String(h).toLowerCase(); });
      var text = String(item.text || '').toLowerCase();
      var score = 0;
      var allMatched = true;
      var textTerms = [];
      tokens.forEach(function (token) {
        var termScore = 0;
        if (title === token) termScore += 160;
        else if (title.indexOf(token) >= 0) termScore += 70;
        if (keywords.indexOf(token) >= 0) termScore += 90;
        else if (keywords.some(function (k) { return k.indexOf(token) >= 0; })) termScore += 35;
        if (headings.some(function (h) { return h.indexOf(token) >= 0; })) termScore += 20;
        if (text.indexOf(token) >= 0) {
          termScore += 8;
          textTerms.push(token);
        }
        if (termScore === 0) allMatched = false;
        score += termScore;
      });
      return { item: item, score: score, textTerms: textTerms, allMatched: allMatched };
    }).filter(function (m) { return m.allMatched && m.score > 0; })
      .sort(function (a, b) { return b.score - a.score; })
      .slice(0, 12);

    if (!matches.length) {
      resultsEl.innerHTML = '<p class="search-hint">没有找到与 “' + escapeHtml(term.trim()) + '” 相关的内容。</p>';
      return;
    }
    resultsEl.innerHTML = matches.map(function (m) {
      var item = m.item;
      var url = root + item.url;
      var snippetTerm = m.textTerms.length ? m.textTerms[0] : tokens[0];
      var hitKeywords = (item.keywords || []).filter(function (k) {
        var lower = String(k).toLowerCase();
        return tokens.some(function (token) { return lower.indexOf(token) >= 0; });
      }).slice(0, 5);
      var keywordLine = hitKeywords.length
        ? '<div class="search-result-keywords">关键词：' + hitKeywords.map(function (k) { return '<span>' + escapeHtml(k) + '</span>'; }).join('') + '</div>'
        : '';
      var hitHeadings = (item.headings || []).filter(function (h) {
        var lower = String(h).toLowerCase();
        return tokens.some(function (token) { return lower.indexOf(token) >= 0; });
      }).slice(0, 2);
      var headingLine = hitHeadings.length
        ? '<div class="search-result-headings">章节：' + hitHeadings.map(function (h) { return '<span>' + escapeHtml(h) + '</span>'; }).join('') + '</div>'
        : '';
      return '<a class="search-result" href="' + escapeHtml(url) + '">' +
        '<div class="search-result-top">' + escapeHtml(item.title) + '<span>' + escapeHtml(item.group) + '</span></div>' +
        '<p>' + snippet(item.text || '', snippetTerm) + '</p>' + keywordLine + headingLine + '</a>';
    }).join('');
  }

  function openSearch(initialTerm) {
    if (!modal) return;
    modal.hidden = false;
    document.body.style.overflow = 'hidden';
    var term = typeof initialTerm === 'string' ? initialTerm : '';
    if (input) {
      input.value = term;
      setTimeout(function () { input.focus(); }, 10);
    }
    loadIndex().then(function () { renderResults(term); }).catch(function () {
      resultsEl.innerHTML = '<p class="search-hint">搜索索引加载失败。</p>';
    });
  }
  function closeSearch() {
    if (!modal) return;
    modal.hidden = true;
    document.body.style.overflow = '';
  }
  if (searchTrigger) searchTrigger.addEventListener('click', function () { openSearch(); });
  if (searchClose) searchClose.addEventListener('click', closeSearch);
  if (modal) modal.addEventListener('click', function (e) { if (e.target === modal) closeSearch(); });
  if (input) {
    var timer = null;
    input.addEventListener('input', function () {
      clearTimeout(timer);
      var value = input.value;
      timer = setTimeout(function () {
        loadIndex().then(function () { renderResults(value); }).catch(function () {
          resultsEl.innerHTML = '<p class="search-hint">搜索索引加载失败。</p>';
        });
      }, 80);
    });
  }
  document.querySelectorAll('.keyword-chip').forEach(function (chip) {
    chip.addEventListener('click', function () {
      var keyword = chip.getAttribute('data-keyword') || chip.textContent || '';
      openSearch(keyword.trim());
    });
  });
  document.addEventListener('keydown', function (e) {
    var typing = /INPUT|TEXTAREA|SELECT/.test((document.activeElement && document.activeElement.tagName) || '');
    if ((e.key === '/' && !typing) || ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k')) {
      e.preventDefault();
      openSearch();
    } else if (e.key === 'Escape' && modal && !modal.hidden) {
      closeSearch();
    }
  });
})();
