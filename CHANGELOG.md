# Changelog

📅 November 26, 2026 — Version 1.1.0 - Full Rust/Tauri rewrite

* Major: Full Rust and Tauri rewrite of the desktop shell

  * Native windows, system tray and native menus, with text and icons rendered crisply at any scale
  * Starts faster and keeps a smaller memory footprint than the previous shell
  * Still ships as one portable executable
* Major: One classifier for every source, and every source opens as its own board that can be reviewed, renamed and reopened
* Major: New sources beyond the desktop

  * Local and remote Git repositories, classified by the area of work the commits describe
  * Standard log files plus platform logs: Windows 11 System and Application, journald on Linux, macOS unified log
  * Polymarket public markets, saved as timestamped snapshots with no wallet, sign in or API key
  * Music history archives from ListenBrainz, Spotify, YouTube Music, Apple Music and Last.fm
* New: Plain language questions over a Git history, a log stream, a market snapshot or a listening archive
* Canvas editor: WYSIWYG editing stays per board, and desktop icons and folders remain the default source

📅 March 26, 2026 — Version 1.0.11 - 1.0.13

* Bugfix: icon placement

📅 March 16, 2026 — Version 1.0.10

* Bugfix: pith-sdk batch size

📅 March 15, 2026 — Version 1.0.9

* Bugfix: ssl certificate

📅 March 14, 2026 — Version 1.0.8

* Major: AI core completely rewritten — now powered by Pith SDK

  * Scalable batch processing: handles thousands of items (no single-prompt limits)
  * Smart prompt tiers optimized for 1B, 8B, and 30B models
  * Breakthrough: Small models (1B, 8B) achieve now accurate grouping \& categorization
* Major: Externalized Llama.cpp with automatic download \& caching
* Major: Much smaller binary
* Internal: Core engine refactored for improved stability
* Bugfix: UI buttons rebuilt and refreshed for a cleaner experience
* Bugfix: Context Menu rebuilt and cleaned up
* Bugfix: Grid-points
* Bugfix: Model Manager select and activate model
* Bugfix: Splash screen freeze

📅 March 12, 2026 - Version 1.0.7

* Update Llama.cpp b8272
* Bugfix : Llama.cpp support for AMD GPU
* Bugfix : Built-in model organize function
* minor core engine update ( bugfixes, stability, architecture)
* smaller binary

📅 February 14, 2026 - Version 1.0.4 - 1.0.6

* Bugfix Model Manager on-prem and cloud model activation

Version 1.0.3

* Bugfix built-in models
* Significant performance enhancement for organizing large Desktop Icons structures using new iterative algorithms

Version: 1.0.2
Headline: Major Update: Mindmap Mode, WYSIWYG Editor, Persistent Sessions \& Website Redesign

Changelog:

New Features:

Mindmap Visualization: A new view mode that generates a mindmap-style diagram of your desktop hierarchy, helping users visualize icon relationships and group structures before applying changes.

Full WYSIWYG Canvas Editor: Completely transformed user experience. Users can now drag and drop icons between groups, create new groups, delete unwanted groups, and resize boundaries visually on an interactive canvas.

Multi-Service AI Integration: Added a comprehensive Model Manager that connects to both on-prem services (Ollama, LlamaCpp) and cloud providers (OpenAI, Mistral), allowing users to choose the best model for their privacy and performance needs.

Persistent Sessions: The application now remains open after the initial arrangement, allowing for immediate fine-tuning and adjustments without needing to restart the analysis process.

Improvements:

Website \& Documentation Redesign: A completely overhauled website provides clearer onboarding, better documentation for model configuration, and a more modern user experience.

Enhanced Layout Engine: Improved grid algorithm prevents icon overlaps and strictly respects user-defined working areas.

Offline Capability: Includes pre-configured lightweight models for immediate offline use, with options to download larger, more capable models.

Portable Design: Maintained zero-installation footprint; no registry writes or system file modifications.

Fixes:

Resolved the issue where the application would close automatically after a single arrangement pass.

Addressed "hit-or-miss" categorization by adding manual override capabilities via the visual editor.

