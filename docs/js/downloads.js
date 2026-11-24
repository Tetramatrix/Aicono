/* Aicono download resolver.
 *
 * The page links to the release agnostic asset URL
 * https://github.com/Tetramatrix/Aicono/releases/latest/download/Aicono.exe
 * so a new release needs no site change. This module reads the latest
 * published release and keeps that link correct even when the asset name
 * carries the version, fills the version pills from VER_Aicono.txt, and
 * drives the two option download dialog.
 *
 * Every link keeps a working fallback: the release page for the latest
 * build, and the repository copy for the legacy build. A rate limit or an
 * offline visitor costs precision, never a download.
 */
(function (root, factory) {
  'use strict';
  var api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  if (root) root.AiconoDownloads = api;
  if (typeof document !== 'undefined') api.init();
})(typeof window !== 'undefined' ? window : null, function () {
  'use strict';

  var REPO = 'Tetramatrix/Aicono';
  var API_URL = 'https://api.github.com/repos/' + REPO + '/releases/latest';
  var RELEASE_PAGE = 'https://github.com/' + REPO + '/releases/latest';
  var CACHE_KEY = 'aicono:latest-release:v1';
  var CACHE_TTL_MS = 15 * 60 * 1000;

  function isExe(name) {
    return typeof name === 'string' && name.toLowerCase().endsWith('.exe');
  }

  function pickAsset(assets) {
    if (!assets || typeof assets.length !== 'number') return null;
    var fallback = null;
    for (var i = 0; i < assets.length; i++) {
      var asset = assets[i] || {};
      if (!isExe(asset.name)) continue;
      if (String(asset.name).toLowerCase() === 'aicono.exe') return asset;
      if (!fallback) fallback = asset;
    }
    return fallback;
  }

  function trimRelease(release) {
    var assets = [];
    var source = release && release.assets ? release.assets : [];
    for (var i = 0; i < source.length; i++) {
      var asset = source[i] || {};
      assets.push({
        name: asset.name || '',
        browser_download_url: asset.browser_download_url || '',
        size: asset.size || 0
      });
    }
    return {
      tag_name: release && release.tag_name ? release.tag_name : '',
      html_url: release && release.html_url ? release.html_url : '',
      assets: assets
    };
  }

  function readCache() {
    try {
      if (!root || !root.sessionStorage) return null;
      var raw = root.sessionStorage.getItem(CACHE_KEY);
      if (!raw) return null;
      var cached = JSON.parse(raw);
      if (!cached || !cached.savedAt || !cached.release) return null;
      if (Date.now() - cached.savedAt > CACHE_TTL_MS) return null;
      return cached.release;
    } catch (error) {
      return null;
    }
  }

  function writeCache(release) {
    try {
      if (!root || !root.sessionStorage) return;
      root.sessionStorage.setItem(CACHE_KEY, JSON.stringify({
        savedAt: Date.now(),
        release: trimRelease(release)
      }));
    } catch (error) {
      /* Blocked or full storage must not stop the links from updating. */
    }
  }

  function fetchLatest() {
    var cached = readCache();
    if (cached) return Promise.resolve(cached);
    if (typeof fetch !== 'function') return Promise.resolve(null);
    return fetch(API_URL, {
      headers: { Accept: 'application/vnd.github+json' },
      cache: 'no-cache'
    }).then(function (response) {
      if (!response.ok) throw new Error('HTTP ' + response.status);
      return response.json();
    }).then(function (release) {
      var trimmed = trimRelease(release);
      writeCache(trimmed);
      return trimmed;
    }).catch(function () {
      return null;
    });
  }

  function latestUrl(release) {
    var asset = pickAsset(release && release.assets);
    if (asset && asset.browser_download_url) return { url: asset.browser_download_url, name: asset.name || '' };
    return {
      url: (release && release.html_url) || RELEASE_PAGE,
      name: ''
    };
  }

  function updateLinks(release) {
    if (!release) return;
    var target = latestUrl(release);
    var links = document.querySelectorAll('a[data-download="windows"]');
    for (var i = 0; i < links.length; i++) {
      links[i].setAttribute(
        'href', target.url
      );
      if (target.name && !links[i].getAttribute('title')) {
        links[i].setAttribute('title', target.name);
      }
    }
  }

  function loadVersionPills() {
    var pills = document.querySelectorAll('.version-pill');
    if (!pills.length || typeof fetch !== 'function') return;
    fetch('VER_Aicono.txt', { cache: 'no-cache' })
      .then(function (response) {
        if (!response.ok) throw new Error('HTTP ' + response.status);
        return response.text();
      })
      .then(function (text) {
        var parts = String(text).trim().split(/\s+/);
        var value = parts.length ? parts[0] : '';
        if (!/^[0-9]+[.][0-9]+[.][0-9]+/.test(value)) return;
        for (var i = 0; i < pills.length; i++) pills[i].textContent = 'v' + value;
      })
      .catch(function () { /* keep the static fallback visible */ });
  }

  function initModal() {
    var modal = document.getElementById('downloadModal');
    if (!modal) return;
    var openers = document.querySelectorAll('[data-download-open]');
    var lastFocus = null;
    function openModal(event) {
      event.preventDefault();
      lastFocus = event.currentTarget;
      modal.hidden = false;
      document.body.classList.add('modal-open');
      var closeBtn = modal.querySelector('[data-download-close]');
      if (closeBtn) closeBtn.focus();
    }
    function closeModal() {
      modal.hidden = true;
      document.body.classList.remove('modal-open');
      if (lastFocus && lastFocus.focus) lastFocus.focus();
    }
    for (var i = 0; i < openers.length; i++) {
      openers[i].addEventListener('click', openModal);
    }
    var close = modal.querySelector('[data-download-close]');
    if (close) close.addEventListener('click', closeModal);
    modal.addEventListener('click', function (event) {
      if (event.target === modal) closeModal();
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && !modal.hidden) closeModal();
    });
  }

  function init() {
    if (typeof document === 'undefined') return;
    var start = function () {
      loadVersionPills();
      initModal();
      fetchLatest().then(updateLinks);
    };
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', start);
      return;
    }
    start();
  }

  return {
    pickAsset: pickAsset,
    trimRelease: trimRelease,
    latestUrl: latestUrl,
    init: init
  };
});
