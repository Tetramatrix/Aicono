/* Aicono download dialog markup.
 *
 * Two dialogs, one per platform: the Windows release with the legacy build,
 * and the Linux packages. Shared by index.html and support.html. downloads.js
 * calls mount() from its init before it looks the dialogs up, so both pages
 * carry exactly the markup below and a change to the options only has to be
 * made once.
 *
 * The markup starts hidden. Without JavaScript the dialogs are never shown and
 * the opening buttons keep their own href as a direct download fallback.
 */
(function (root) {
  'use strict';

  var WINDOWS_DIALOG_HTML = [
    '<div class="download-modal-overlay" id="downloadModalWindows" hidden>',
    '  <div class="download-modal" role="dialog" aria-modal="true" aria-labelledby="downloadModalWindowsTitle">',
    '    <div class="download-modal-head">',
    '      <h2 id="downloadModalWindowsTitle">Download Windows</h2>',
    '      <button type="button" class="download-modal-close" data-download-close aria-label="Close dialog">&times;</button>',
    '    </div>',
    '    <p class="download-modal-intro">Windows 11, portable, no installer. Pick the current release, or the previous build kept for compatibility.</p>',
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
    '    <p class="download-modal-foot">The latest link always points at the current GitHub release. The legacy build comes from the repository and will be removed when compatibility support ends.</p>',
    '  </div>',
    '</div>'
  ].join('\n');

  var LINUX_DIALOG_HTML = [
    '<div class="download-modal-overlay" id="downloadModalLinux" hidden>',
    '  <div class="download-modal" role="dialog" aria-modal="true" aria-labelledby="downloadModalLinuxTitle">',
    '    <div class="download-modal-head">',
    '      <h2 id="downloadModalLinuxTitle">Download Linux</h2>',
    '      <button type="button" class="download-modal-close" data-download-close aria-label="Close dialog">&times;</button>',
    '    </div>',
    '    <p class="download-modal-intro">A portable binary or a package for your distribution. The portable build runs from any folder or USB stick, no installation.</p>',
    '    <div class="download-options">',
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
    '    <p class="download-modal-foot">Latest links always point at the current GitHub release; the release page lists the package checksums.</p>',
    '  </div>',
    '</div>'
  ].join('\n');

  function appendMarkup(html) {
    var host = document.createElement('div');
    host.innerHTML = html;
    document.body.appendChild(host.firstElementChild);
  }

  function mount() {
    if (typeof document === 'undefined') return;
    if (!document.getElementById('downloadModalWindows')) appendMarkup(WINDOWS_DIALOG_HTML);
    if (!document.getElementById('downloadModalLinux')) appendMarkup(LINUX_DIALOG_HTML);
  }

  if (root) root.AiconoDownloadDialog = { mount: mount };
})(typeof window !== 'undefined' ? window : null);
