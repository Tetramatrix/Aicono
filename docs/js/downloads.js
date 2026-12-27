/* Aicono download resolver.
 *
 * The page links to the release agnostic asset URL
 * https://github.com/Tetramatrix/Aicono/releases/latest/download/Aicono.exe
 * so a new release needs no site change. This module reads the latest
 * published release and keeps that link correct even when the asset name
 * carries the version, maps the macOS zip and the Linux portable, .deb and .rpm roles to the
 * asset that release actually contains and refreshes the labels marked
 * data-download-label, fills the version pills from VER_Aicono.txt, and
 * drives the Windows and Linux download dialogs.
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
  var CACHE_KEY = 'aicono:latest-release:v1';
  var CACHE_TTL_MS = 15 * 60 * 1000;

  var ROLE_TESTS = {
    windows: /\.exe$/i,
    macos: /\.zip$/i,
    'linux-portable': /^aicono$/i,
    'linux-deb': /\.deb$/i,
    'linux-rpm': /\.rpm$/i
  };

  var ROLE_PREFERENCES = {
    windows: [/^aicono\.exe$/i],
    macos: [/^aicono.*\.zip$/i, /macos|darwin|osx/i],
    'linux-portable': [/^aicono$/i, /(?:linux|x86_64|amd64)/i],
    'linux-deb': [/amd64|x86_64/i],
    'linux-rpm': [/x86_64|amd64/i]
  };

  function pickAsset(assets, role) {
    var test = ROLE_TESTS[role || 'windows'];
    if (!test || !assets || typeof assets.length !== 'number') return null;
    var matches = [];
    var i;
    for (i = 0; i < assets.length; i++) {
      var asset = assets[i];
      if (asset && typeof asset.name === 'string' && test.test(asset.name)) {
        matches.push(asset);
      }
    }
    if (!matches.length) return null;
    var preferences = ROLE_PREFERENCES[role || 'windows'] || [];
    for (i = 0; i < preferences.length; i++) {
      for (var k = 0; k < matches.length; k++) {
        if (preferences[i].test(matches[k].name)) return matches[k];
      }
    }
    return matches[0];
  }

  function trimRelease(release) {
    var assets = [];
    var source = release && release.assets ? release.assets : [];
    for (var i = 0; i < source.length; i++) {
      var asset = source[i] || {};
      assets.push({
        name: asset.name || '',
        browser_download_url: asset.browser_download_url || ''
      });
    }
    return { assets: assets };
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

  function updateLinks(release) {
    if (!release || !release.assets) return;
    var links = document.querySelectorAll('a[data-download]');
    for (var i = 0; i < links.length; i++) {
      var role = links[i].getAttribute('data-download');
      if (!role) continue;
      var asset = pickAsset(release.assets, role);
      if (!asset || !asset.browser_download_url) continue;
      links[i].setAttribute('href', asset.browser_download_url);
      if (!links[i].getAttribute('title')) {
        links[i].setAttribute('title', asset.name);
      }
      var label = links[i].querySelector('[data-download-label]');
      if (label && asset.name) label.textContent = asset.name;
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

  var MODALS = {
    windows: 'downloadModalWindows',
    linux: 'downloadModalLinux'
  };

  function initModal() {
    var overlays = document.querySelectorAll('.download-modal-overlay');
    if (!overlays.length) return;
    var lastFocus = null;

    function closeModal(overlay) {
      overlay.hidden = true;
      document.body.classList.remove('modal-open');
      if (lastFocus && lastFocus.focus) lastFocus.focus();
    }

    function openModal(event) {
      var opener = event.currentTarget;
      var platform = opener.getAttribute('data-download-open') || 'windows';
      var modal = document.getElementById(MODALS[platform] || MODALS.windows);
      /* No dialog means no interception: the link must still download. */
      if (!modal) return;
      event.preventDefault();
      lastFocus = opener;
      modal.hidden = false;
      document.body.classList.add('modal-open');
      var focusTarget = modal.querySelector('.download-option') || modal.querySelector('[data-download-close]');
      if (focusTarget) focusTarget.focus();
    }

    var openers = document.querySelectorAll('[data-download-open]');
    for (var i = 0; i < openers.length; i++) {
      openers[i].addEventListener('click', openModal);
    }

    for (var j = 0; j < overlays.length; j++) {
      (function (overlay) {
        var close = overlay.querySelector('[data-download-close]');
        if (close) close.addEventListener('click', function () { closeModal(overlay); });
        overlay.addEventListener('click', function (event) {
          if (event.target === overlay) closeModal(overlay);
        });
      })(overlays[j]);
    }

    document.addEventListener('keydown', function (event) {
      if (event.key !== 'Escape') return;
      for (var k = 0; k < overlays.length; k++) {
        if (!overlays[k].hidden) closeModal(overlays[k]);
      }
    });
  }

  function init() {
    if (typeof document === 'undefined') return;
    var start = function () {
      if (typeof window !== "undefined" && window.AiconoDownloadDialog) {
        window.AiconoDownloadDialog.mount();
      }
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
    init: init
  };
});
