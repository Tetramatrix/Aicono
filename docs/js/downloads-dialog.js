/* Aicono download dialog markup.
 *
 * Shared by index.html and support.html. downloads.js calls mount() from its
 * init before it looks the dialog up, so both pages carry exactly the markup
 * below and a change to the options only has to be made once.
 *
 * The markup starts hidden. Without JavaScript the dialog is never shown and
 * the opening buttons keep their own href as a direct download fallback.
 */
(function (root) {
  'use strict';

  var DIALOG_HTML = [
    '<div class="download-modal-overlay" id="downloadModal" hidden>',
    '  <div class="download-modal" role="dialog" aria-modal="true" aria-labelledby="downloadModalTitle">',
    '    <div class="download-modal-head">',
    '      <h2 id="downloadModalTitle">Download Aicono</h2>',
    '      <button type="button" class="download-modal-close" data-download-close aria-label="Close dialog">&times;</button>',
    '    </div>',
    '    <p class="download-modal-intro">Pick your platform: the current Windows release, the previous build kept for compatibility, or one of the Linux packages.</p>',
    '    <p class="download-group-title">Windows</p>',
    '    <div class="download-options">',
    '      <a class="download-option" href="https://github.com/Tetramatrix/Aicono/releases/latest/download/Aicono.exe" data-download="windows">',
    '        <span class="download-option-top"><strong>Latest release</strong><span class="download-option-cta">Download &rarr;</span></span>',
    '        <span class="download-option-desc">Always the newest published release, served by GitHub Releases. Windows 11, portable, no installer.</span>',
    '      </a>',
    '      <a class="download-option" href="https://github.com/Tetramatrix/Aicono/raw/refs/heads/main/docs/Aicono.exe" data-download="legacy">',
    '        <span class="download-option-top"><strong>Legacy build <span class="download-option-tag">compatibility</span></strong><span class="download-option-cta">Download &rarr;</span></span>',
    '        <span class="download-option-desc">The previous build, kept for a limited time for existing setups. Windows 11, portable, the same file the site offered before.</span>',
    '      </a>',
    '    </div>',
    '    <p class="download-group-title">Linux</p>',
    '    <div class="download-options" data-download-group="linux">',
    '      <a class="download-option" href="https://github.com/Tetramatrix/Aicono/releases/latest/download/Aicono" data-download="linux-portable">',
    '        <span class="download-option-top"><strong data-download-label>Aicono</strong><span class="download-option-cta">Download &rarr;</span></span>',
    '        <span class="download-option-desc">Portable ELF binary. Run it from any folder or USB stick, no installation.</span>',
    '      </a>',
    '      <a class="download-option" href="https://github.com/Tetramatrix/Aicono/releases/latest" data-download="linux-rpm">',
    '        <span class="download-option-top"><strong data-download-label>Linux .rpm package</strong><span class="download-option-cta">Download &rarr;</span></span>',
    '        <span class="download-option-desc">Fedora, openSUSE, RHEL and other rpm based distributions.</span>',
    '      </a>',
    '      <a class="download-option" href="https://github.com/Tetramatrix/Aicono/releases/latest" data-download="linux-deb">',
    '        <span class="download-option-top"><strong data-download-label>Linux .deb package</strong><span class="download-option-cta">Download &rarr;</span></span>',
    '        <span class="download-option-desc">Debian, Ubuntu, Linux Mint and other apt based distributions.</span>',
    '      </a>',
    '    </div>',
    '    <p class="download-modal-foot">The latest release link always points at the current GitHub release, so it never goes stale. The legacy build is served from the repository and will be removed once compatibility support ends. Linux packages also come from the latest release; the release page lists their checksums.</p>',
    '  </div>',
    '</div>'
  ].join('\n');

  function mount() {
    if (typeof document === 'undefined') return;
    if (document.getElementById('downloadModal')) return;
    var host = document.createElement('div');
    host.innerHTML = DIALOG_HTML;
    document.body.appendChild(host.firstElementChild);
  }

  if (root) root.AiconoDownloadDialog = { mount: mount };
})(typeof window !== 'undefined' ? window : null);
