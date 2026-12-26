/* Aicono download dialog markup.
 *
 * Two dialogs, one per platform: the Windows release with the legacy build,
 * and the Linux packages. Both are generated from the same skeleton so the
 * head, close button, intro, options list and foot only exist once. Shared by
 * index.html and support.html; downloads.js calls mount() from its init before
 * it looks the dialogs up.
 *
 * The markup starts hidden. Without JavaScript the dialogs are never shown and
 * the opening buttons keep their own href as a direct download fallback.
 */
(function (root) {
  'use strict';

  var RELEASE = 'https://github.com/Tetramatrix/Aicono/releases/latest';

  function option(href, title, desc, opts) {
    opts = opts || {};
    var role = opts.role ? ' data-download="' + opts.role + '"' : '';
    var label = opts.refreshLabel ? ' data-download-label' : '';
    var tag = opts.tag ? ' <span class="download-option-tag">' + opts.tag + '</span>' : '';
    return [
      '<a class="download-option" href="' + href + '"' + role + '>',
      '<span class="download-option-top"><strong' + label + '>' + title + tag + '</strong><span class="download-option-cta">Download &rarr;</span></span>',
      '<span class="download-option-desc">' + desc + '</span>',
      '</a>'
    ].join('\n');
  }

  function dialog(id, title, intro, options, foot) {
    return [
      '<div class="download-modal-overlay" id="downloadModal' + id + '" hidden>',
      '<div class="download-modal" role="dialog" aria-modal="true" aria-labelledby="downloadModal' + id + 'Title">',
      '<div class="download-modal-head">',
      '<h2 id="downloadModal' + id + 'Title">' + title + '</h2>',
      '<button type="button" class="download-modal-close" data-download-close aria-label="Close dialog">&times;</button>',
      '</div>',
      '<p class="download-modal-intro">' + intro + '</p>',
      '<div class="download-options">',
      options.join('\n'),
      '</div>',
      '<p class="download-modal-foot">' + foot + '</p>',
      '</div>',
      '</div>'
    ].join('\n');
  }

  var DIALOGS = [
    {
      id: 'downloadModalWindows',
      html: dialog('Windows', 'Download Windows',
        'Windows 11, portable, no installer. Pick the current release, or the previous build kept for compatibility.',
        [
          option(RELEASE + '/download/Aicono.exe', 'Latest release',
            'Always the newest published release, served by GitHub Releases. Windows 11, portable, no installer.',
            { role: 'windows' }),
          option('https://github.com/Tetramatrix/Aicono/raw/refs/heads/main/legacy/Aicono.exe', 'Legacy build',
            'The previous build, kept for a limited time for existing setups. Windows 11, portable, the same file the site offered before.',
            { tag: 'compatibility' })
        ],
        'The latest link always points at the current GitHub release. The legacy build comes from the repository and will be removed when compatibility support ends.')
    },
    {
      id: 'downloadModalLinux',
      html: dialog('Linux', 'Download Linux',
        'A portable binary or a package for your distribution. All Linux builds need glibc 2.39 or newer. The portable build runs from any folder or USB stick, no installation.',
        [
          option(RELEASE + '/download/Aicono', 'Aicono',
            'Portable ELF binary. Needs glibc 2.39 or newer. Run it from any folder or USB stick, no installation.',
            { role: 'linux-portable', refreshLabel: true }),
          option(RELEASE, 'Linux .rpm package',
            'Fedora 40 or newer, RHEL 10 or newer, openSUSE Leap 16 or newer, and other rpm based distributions with glibc 2.39 or newer.',
            { role: 'linux-rpm', refreshLabel: true }),
          option(RELEASE, 'Linux .deb package',
            'Debian 13 or newer, Ubuntu 24.04 or newer, Linux Mint 22 or newer, and other apt based distributions with glibc 2.39 or newer.',
            { role: 'linux-deb', refreshLabel: true })
        ],
        'Latest links always point at the current GitHub release; the release page lists the package checksums.')
    }
  ];

  function mount() {
    if (typeof document === 'undefined') return;
    for (var i = 0; i < DIALOGS.length; i++) {
      if (document.getElementById(DIALOGS[i].id)) continue;
      var host = document.createElement('div');
      host.innerHTML = DIALOGS[i].html;
      document.body.appendChild(host.firstElementChild);
    }
  }

  if (root) root.AiconoDownloadDialog = { mount: mount };
})(typeof window !== 'undefined' ? window : null);
