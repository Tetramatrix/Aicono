# Aicono - AI intelligent desktop icon autopilot

![Aicono: an AI grouped desktop board beside the Open windows board](docs/og-card.png)

Aicono organizes what you keep on the desktop and beyond. One classifier reads your sources, groups them with AI, and lays those groups out as boards you can review, rename and reopen. The desktop stays the default: let the classifier assign categories and arrange the icons into a neat layout without overlaps, then fine-tune every group in the WYSIWYG canvas editor. It runs portable with sane defaults out of the box.

On Windows only, Open windows, Taskbar icons and Tray app icons are sources beside desktop icons and folders. Open windows reads the visible windows, classifies and groups them on a canvas, then applies the arrangement back to the real windows. The tray Window Overview is Windows only and keeps that board always on top so you can navigate a messy desktop: zoom, pan or fit the board, then double click a card to bring that real window to the front.

## Key features

- Zero AI knowledge required: download, extract, run; default settings deliver classification, grouping and layout on Windows 10/11 64-bit.
- Desktop boards on Linux: GNOME with Desktop Icons NG can read and write the desktop through the same platform seam the Windows path uses. XFCE can read the desktop, but Apply works only with a supported layout file; XFCE 4.20 and newer use a layout file Aicono does not write. KDE Plasma and other unsupported Linux desktops are read only: you can review the board, but Apply is disabled. macOS does not support desktop icons: Finder has no supported API for icon placement.
- 🧠 Advanced Model Management: Connect to multiple cloud, on-prem and local LLM backends including OpenAI, Mistral, Lemonade, Llamacpp, LM Studio, Ollama and many other compatible services. The model manager lists all available models and allows users to activate or deactivate models as needed for specific tasks.
  - Local and On-Prem Services: Lemonade, Llamacpp, LM Studio, Ollama and other self-hosted LLM solutions
  - Cloud Services: OpenAI, Mistral, Gemini and other cloud-based AI platforms with your own API key (BYOK)
  - Flexible Configuration: Easily switch between different AI backends based on your needs, privacy requirements, and performance considerations
- Managed model downloads: the Model Manager can fetch a managed catalog model without activating it. The row menu offers Download, Retry download and Cancel download, the name cell shows percent, transferred size and speed while the fetch runs, Delete is disabled when the row has no file, and a reload during a fetch picks the row up again.
- Full WYSIWYG Canvas Editor: direct manipulation of workspace elements. Drag and drop icons between groups, rearrange groups, rename items, and adjust group boundaries with an intuitive visual interface.
- WYSIWYG layout editor: adjust grid density and snapping, preview placement, and fine-tune the layout on the canvas.
- Smart layout engine: places icons neatly without overlaps inside the desktop work area.
- Native Rust and Tauri shell: the interface is a native desktop application with real windows, a system tray and native menus. It starts faster and keeps a smaller memory footprint than the previous shell, and still ships as a single portable program on Windows and Linux.
- Right panel: a docked tool panel opens from the title bar in the main and workspace windows. It holds a File Explorer, a Local Browser, a Terminal and a Git Log, each in its own tab. The tab menu adds, switches and closes tabs, drag the panel divider to resize it, and the panel remembers its width, open tabs and active tab between sessions. A folder picked in File Explorer is shared with Terminal and Git Log.
- Themes and skins: 12 theme identities in six families, each with a dark and a light mode. Every theme carries its own fonts, heading style, corner shape and background pattern. Preview a theme in Appearance, or open Compare all themes to open the Theme Gallery in its own window with the full element specimen for each theme. Boards, 3D graphs and dialogs follow the active theme.
- Platform support: the app runs on Windows, Linux and macOS. Desktop icon placement works on Windows and Linux; macOS does not support desktop icons because Finder has no supported API for icon placement. Open windows, Taskbar icons, Tray app icons and the Window Overview are Windows only.
- One classifier, every source: classify and group desktop icons on Windows and Linux, plus folders, local and remote Git repositories, standard and platform logs (Windows 11 System and Application, journald on Linux, macOS unified log), Polymarket public markets, music history archives from ListenBrainz, Spotify, YouTube Music, Apple Music and Last.fm, and Installed apps. On Windows only, it also covers Open windows, Taskbar icons and Tray app icons.
- Open windows source (Windows only): reads the visible windows into cards, classifies and groups them on a canvas just like your desktop, can recapture positions, update grouping, rename groups, move groups, and apply the arrangement back to the real windows.
- Taskbar icons source (Windows only): reads the pinned shortcuts and running apps in taskbar order into cards, classifies and groups them on a canvas, writes the pinned order back with Apply order, and saves a backup before every write.
- Tray app icons source (Windows only): reads the icons in your tray area onto a board, backs up the current order, lets you move icons into a new order in an order dialog, and applies the new order or restores the old one.
- Window Overview mini map (Windows only): a small always on top tray window shows the saved windows board fit scaled with groups. Use it to navigate a messy desktop: zoom, pan or fit the board, then double click any window to bring that real window to the front. Drag groups, rename them, hide to tray, minimize, or dismiss. The Window Overview never captures itself.
- Installed apps source: reads the apps installed on your computer on Windows, Linux and macOS into a board from the canvas menu or the toolbar, groups them, shows each app in the graph by the size it takes on disk, and lets the inspector act on an app from the graph.
- A board per source: every source becomes its own board on the canvas, so you can review the categories, rename or drop groups, and reopen the board later without mixing layouts.
- Source boards keep their arrangement: refreshing a board merges the new read into the layout you made, and Session History reopens, rescans or removes a saved board.
- 3D graph for every source: every classify and group board also opens as a 3D graph you can rotate, zoom and pan on all axes, with one hub per group. Node size shows storage size and link colour shows age, and the sidebar adds source facts such as file size, listening history, albums and top tracks. Click a hub or a node to inspect it, filter by group, size or age, and double click a file or folder to open it. Folders, music archives, Git repositories, logs, Polymarket markets and Installed apps all open in the same graph. On Windows only, the graph also covers Open windows, Taskbar icons and Tray app icons.
- 3D graph inspector: click a node to open its details in a resizable panel that remembers its width per graph, or double click for the wider dialog.
- Model diagnostics: a backend that is set up but returns no model is named with the reason, each model is listed once, and a role bound to a model this install cannot reach is flagged on the health card.
- Portable by design: no installation, no registry writes, and no system files touched, keeping the footprint minimal.
- Visual fine-tuning: drag & drop icons between groups to reclassify them visually, resize and reposition groups directly on the canvas, and rename groups with real-time preview.

## Screenshots

![Aicono before and after: cluttered desktop vs organized board](docs/desktop_clutter.png)
![Aicono classification board grouping desktop icons into categories](docs/desktop.png)
![Aicono reading Open windows into classified and grouped cards on the canvas](docs/aicono_windows.png)
![Aicono Window Overview mini map of grouped Open windows, always on top](docs/windows_overview.png)
![Aicono classification board grouping log events into categories](docs/aicono_logs.png)
![Aicono classification board grouping Windows log files into categories](docs/windows_log.png)
![Aicono classifying and grouping music history archives into categories](docs/music_archives.png)
![Aicono reading remote Git history into classified and grouped cards](docs/remote_git_log.png)
![Aicono Workspace Graph of installed apps: 183 apps in 8 groups, node size by disk size](docs/installed_apps.png)
![Aicono canvas with tray app icons grouped into 8 groups](docs/tray_apps.png)
![Aicono category review and taxonomy before grouping](docs/review_taxonomy.png)
![Aicono reading Polymarket public markets into a grouped board with odds, correlation and expiry](docs/polymarket_trends.png)
![Aicono composition 3D graph: every visible folder layer in one graph, 24 groups and 73 items, hubs per group with file nodes shaded by size and age](docs/composition_graph.png)
![Aicono 3D graph of a Spotify and ListenBrainz archive: 6 groups and 3560 artists, sidebar open on the Jam and Funk group](docs/graph_spotify.png)
![Aicono 3D graph inspector for one artist: Progressive Rock group with listening history, albums, top tracks and recent plays from the archive](docs/graph_spotify_2.png)
![Aicono 3D graph of a remote Git repository: 12 groups and 521 history items, one hub per area of work, node size by storage and link colour by age](docs/remote_git_log_graph.png)
![Aicono Appearance dialog showing 12 themes grouped by family with dark and light mode controls and a Compare all themes button](docs/appearance.png)
![Theme Gallery detail view for Memphis Pop showing colour swatches, ink ladder, typography, shape and pattern specimen](docs/theme_gallery.png)
![Theme Gallery detail view for Club Marquee showing colour swatches, ink ladder, typography, shape and pattern specimen](docs/theme_gallery_2.png)
![Theme Gallery detail view for Horizon Console showing colour swatches, ink ladder, typography, shape and pattern specimen](docs/theme_gallery_3.png)
![Aicono right panel File Explorer with a filter field, workspace folder tree and a menu to open an item](docs/right_panel_files.png)
![Aicono right panel Local Browser with an address bar and the Import browser data dialog](docs/right_panel_browser.webp)
![Aicono right panel Git log listing uncommitted changed files with added and removed line counts](docs/right_panel_changes.png)

## Quick start

- Download the build for your platform: Aicono.exe on Windows, the portable binary or package on Linux, or the Aicono app on macOS. Extract anywhere and run it.
- Optional: open the Model Manager to configure LLM backends and use the visual editor to fine-tune your desktop layout.

## Technical Implementation

### AI Model Performance

Aicono uses AI models to intelligently classify and group desktop icons based on semantic meaning and logical relationships. The built-in default model is lightweight and works offline, but may not always classify icons perfectly, especially for less common applications. For optimal performance, we recommend using Llama 3.1 8b Instruct or higher models. Processing time depends entirely on the number of desktop icons - fewer icons mean faster processing times. Naturally, the best performance is achieved with paid cloud services.

### Hardware Requirements

- Built-in Models: Range from 1B parameter (806MB) to 20B parameter (12-16GB)
- Recommended 8B Models (e.g., Llama 3.1 8b Instruct): Minimum 12 GB RAM or 8 GB VRAM for smooth operation
- Hardware Requirements Increase with Model Size: Larger models with more parameters require higher specifications
- Cloud Models: No local hardware requirements (requires internet connection)

### Alternatives for Limited Hardware

If your system has limited hardware resources, you have two main options:

- Built-in Portable Model: Works fully offline but may classify complex icons as "Miscellaneous"
- Cloud-based LLMs: Bring your own API key (BYOK) to connect services like OpenAI, Mistral, etc. for high accuracy without local hardware costs

### Model Management

Built-in Models: Range from 1B parameter (806MB) to 20B parameter (17-18GB). The smallest model (~806MB) is downloaded on first run and works fully offline. It is fast, but may sometimes classify complex icons as "Miscellaneous". For significantly better results, we recommend Llama 3.1 8b Instruct or higher models.

AI Integration: Supports connection to both on-prem and cloud-based AI services:

- Built-in Models: Pre-configured models accessible through the model manager.
- On-Prem Services: Lemonade, Llamacpp, Ollama, and other self-hosted LLM solutions
- Cloud Services: OpenAI, Mistral and other cloud-based AI platforms with your own API key (BYOK); paid services provide the best performance
- Configuration: Switch between different AI backends based on requirements

Note: Larger models can provide better classification and grouping, but require more memory and processing power. Processing time is directly proportional to the number of icons - fewer icons result in faster processing. For the best performance, especially with large desktops, we recommend using paid cloud services.

## 🌐 Installation & Setup

🌐 Website: https://tetramatrix.github.io/Aicono

## 📥 Downloads

- 🆕 Latest version: Aicono.exe v1.1.7
- 🔢 MD5 Checksum (legacy Aicono.exe): `legacy/Aicono.exe.md5`, currently `3132a4eb39f3dbd9140adc17386a3b3b  Aicono.exe`, verify against the current artifact
- 📥 Download: https://tetramatrix.github.io/Aicono
- ⬇️ Direct Windows download: https://github.com/Tetramatrix/Aicono/releases/latest/download/Aicono.exe
- ⬇️ Linux portable plus `.deb` plus `.rpm`: https://github.com/Tetramatrix/Aicono/releases/latest
- ⬇️ macOS app (Apple Silicon .app): https://github.com/Tetramatrix/Aicono/releases/latest
- 🐧 Linux builds need glibc 2.39 or newer: Debian 13 or newer, Ubuntu 24.04 or newer, Linux Mint 22 or newer, Fedora 40 or newer, RHEL 10 or newer, and openSUSE Leap 16 or newer.
- 🏪 Microsoft Store: https://apps.microsoft.com/detail/9N5FS0JJCZQV

## 🎨 Visual Fine-Tuning with WYSIWYG Canvas Editor

✨ Aicono now features a full visual editor that allows you to fine-tune your desktop organization with an intuitive drag-and-drop interface. No more manual configuration needed!

- 🖱️ Drag & Drop Icons: Simply drag icons between groups to reclassify them. For example, if the AI placed Steam in Work, just drag it to the Games group.
- 🔄 Resize & Reposition Groups: Adjust the size and position of icon groups directly on the canvas.
- ✏️ Rename Groups: Click on group names to rename them according to your preferences.
- 👀 Visual Feedback: See changes in real-time as you make adjustments to your desktop layout.

💡 The visual editor eliminates the need for manual configuration, making fine-tuning accessible to all users.

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for the full version history.

## 💰 Support the Development

💝 If you find Aicono useful, please consider donating to support ongoing development!
☕ Buy us a coffee or support via PayPal or Bitcoin Cash !

🪙 Bitcoin Cash (BCH): bitcoincash:qrvhk77ujevd9n7jse4jewm99eg95at7tvc6m9v2vv
💳 PayPal:paypal.me/Gigamegs

🙏 Thank you for your support!

## 🚀 Discover our Spaceship! 🚀

🎮 Retro Arcade 2d side-scroller bullet-hell shmup game: Spaceship

🌐 https://tetramatrix.github.io/spaceship/
🎮 https://www.indiedb.com/games/new-spaceship
🎮 https://tetramatrix.itch.io/old-school-retro-mini-game-spaceship

## 🔍 Discover our other tools!

### 🚀 RyzenZPilot - AMD Ryzen Power Management Tool

💻 RyzenZPilot - AMD Ryzen Power Management Tool

RyzenZPilot is a powerful tool for managing AMD Ryzen processor power settings on Windows.
It allows users to adjust CPU performance, power limits, and thermal configurations
for optimal performance and efficiency.

🌐 Website: http://tetramatrix.github.io/RyzenZPilot
💬 Discord: https://discord.gg/4QkQSfSATF

### 🚀 Sorana - Visual AI Workspace

🧠 Sorana is an AI-powered visual workspace that transforms how you organize and interact with digital files. Using semantic AI analysis, it automatically classifies and groups related files and folders onto a spatial 2D canvas, replacing traditional hierarchies with intuitive visual layouts. Build drag-and-drop workspaces and no-code agent pipelines, connect to on-prem or cloud AI backends (OpenAI, Mistral, LLamacpp, Lemonade, Ollama), and keep your data under your control.

🌐 Website: https://tetramatrix.github.io/Sorana/
📰 Softpedia: https://www.softpedia.com/get/System/File-Management/Sorana.shtml
💬 Discord: https://discord.gg/4QkQSfSATF

### 🧩 TabNeuron - AI spatial tab manager & research workspace 🧩

TabNeuron breaks your browser tabs out of the tab bar and maps them onto an infinite 2D canvas. AI automatically groups them by content, you can chat with any page or the live internet, deploy no-code research agents, and sync your layout back to Chrome Tab Groups — all from a portable desktop app that runs fully offline with a built-in model.

🌐 Website: http://tetramatrix.github.io/TabNeuron
💬 Discord: https://discord.gg/4QkQSfSATF

### Audrix - Real-time speech-to-text engine

Real-time speech-to-text engine. Capture microphone or system audio, transcribe instantly with noise suppression and crosstalk detection. Runs entirely offline on Windows.

🌐 Website: http://tetramatrix.github.io/Audrix

### I Ging - Bilingual I Ching oracle

Bilingual I Ching oracle. Cast hexagrams, browse all 64 hexagrams in three text editions, keep a journal, read the Chinese sexagenary clock.

🌐 Website: https://tetramatrix.github.io/hexagram
