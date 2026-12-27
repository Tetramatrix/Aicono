# Changelog

Download and overview: https://tetramatrix.github.io/Aicono/

📅 27.12.26 - Version 1.1.7

🆕 New Features
🆕 Theme Gallery In Its Own Window: Appearance offers twelve theme identities with matched fonts, shapes, graphics, graph colours and motion. The theme gallery now opens in a native window with a close button.

🔄 Improvements & Changes
🔄 Fallback Chains Are Grouped: the health dashboard groups fallback chain rows into Chat, Routing, Quality and Status tabs, shows a count on each tab and lists every role slot. A tab switch no longer reloads the panel.
🔄 Retired Role Models Stay Visible: a role binding to a model this install cannot reach stays as a pinned row marked unavailable. The row menu offers Clear <Role>, so the role falls back to its default.
🔄 Better Linux And macOS Support: Linux resolves the desktop folder and the GNOME extension location from the XDG paths, shows launcher names without the .desktop suffix, and opens the selected folder in ptyxis, kgx and other terminal emulators. Installed Apps reveal uses gio open when xdg-open is missing, the Desktop icons menu item names the host reason when desktop access is not available, and update downloads point at the correct site or the latest Aicono release. macOS builds carry the Aicono app name and version file, convert the brand icon to .icns and pad a non-square icon instead of stretching it.
🔄 ListenBrainz Export Progress: an export now stores its real date range and shows building, downloading and importing phases with chunk counts. The progress and phase survive a restart, and an existing export is reused from its stored range.
🔄 The Composition Board Refits On Resize: the composition board refits when the stage is measured and on every stage resize while the camera stays automatic. Reset View uses the same fit.
🔄 Fit And Reset View Avoid Board Controls: the canvas measures the floating board controls and fits the content into the largest free area around them. An automatic camera refits when a control appears or resizes.

🐛 Bug Fixes
🐛 Grouped Cards Answer A Double Click In The Overview: at overview zoom a double click on a grouped card now reaches the card and acts on it instead of stopping at the group frame.
🐛 Exports Do Not Approve A Reuse On A Guess: a legacy export range inferred from another import no longer approves a reuse, and an adopted export keeps its own bounds through the import and later reuse.

🔒 Security & Stability
🔒 Linux And macOS Start Without Windows Modules: the taskbar, tray and window backends load without errors on hosts that do not have Windows, and remaining Windows calls are guarded on POSIX hosts.

📅 15.12.26 - Version 1.1.6

🆕 New Features
🆕 Driver Store On A Board (Windows only): the Driver Store opens from the Open menu, next to Installed apps. Cards show provider, class, version and signer, and the 3D graph shows package size and age. The card menu offers Open folder, Copy path, Copy published name and Export package. You can view the devices that use a package, and you can delete a package after you type its published name. The app asks for Windows approval when it needs admin rights.
🆕 Member Tools And Details In The 3D Graph: a group member list gets search, sort, paging, Show all and Show less that stay pinned while the list scrolls. Click a member, or press Enter or Space, to open its details in a dialog while the group stays in the sidebar. Every node answers a right click with Show details and Focus In Graph. Closing a dialog returns focus to the item that opened it.

🔄 Improvements & Changes
🔄 Hubs Size By Their Share: group hubs and the root in the 3D graph now size by bytes or raw log occurrences. App and driver filter chips sort by size, and log hubs show occurrence totals. Boards without sizes keep their count size rule.
🔄 The Version Stamp And Startup Port Are Reliable: two builds can no longer overwrite the version stamp of each other, and the version shown matches the build. Port search now walks to the last port instead of stopping after a fixed span, so a reserved port range no longer blocks startup.

🐛 Bug Fixes
🐛 Group Titles Follow Wrapped Text: every group title now sits above its frame and stays fully clickable when the title wraps onto more than one line, on all boards.
🐛 Driver Store Reads The Real Package List: the Driver Store board reads the real package columns, matches each package to its own folder, and shows a clear error when the store cannot be read.

📅 12.12.26 - Version 1.1.5

🆕 New Features
🆕 Installed Apps As A Source: Aicono reads the apps installed on your computer on Windows, Linux and MacOS. The apps open as a grouped board from the canvas menu or the toolbar. The 3D graph shows each app by the size it takes on disk. The inspector lets you act on an app, and the graph shows the shared app menu on a right click.
🆕 Tray App Icons As A Source (Windows only): Aicono reads the icons in your tray area onto a grouped board. It backs up the current order first. You move the icons into a new order in an order dialog, apply the new order, or restore the old one.
🆕 Every Source As A 3D Graph: every classify and group board also opens as a 3D graph you can rotate, zoom and pan on all axes, with one hub per group. Node size shows storage size and link colour shows age, and the sidebar adds source facts such as file size and listening history. Graph search now finds text in nested node details. App nodes use the install size.
🆕 A Fresh Read Asks First: when a saved board already exists for a source, Aicono asks before it reads the source again.

🔄 Improvements & Changes
🔄 An Update Reuses The Saved Groups: refreshing a windows, taskbar, tray, apps, Git, log or Polymarket board keeps the saved grouping. It does not group from zero again.
🔄 Boards Stay Clean On An Update Read: project agent cards no longer leak onto the windows, taskbar, tray and layout boards. The installed apps board repairs a damaged layout and keeps its fixed card size when a save merges a refresh.
🔄 Cleaner App Boards: apps boards get a fallback menu, app group titles stay inside their frames, and app groups get cleaner spacing.
🔄 Clearer Order Dialogs: the taskbar and tray order dialogs show the backup path once and show skipped items. Both dialogs now share one order list with stable row keys.

🐛 Bug Fixes
🐛 Tray Apply Is More Reliable: missing cards are listed and the rest still apply. The read waits for a stable tray count before it judges the order. Live icons are found in every shell identity form, and each live record moves to its canvas slot. Very large record ids stay exact as text, an unreadable id fails closed, and each apply error shows once.
🐛 The Graph Picks The Right Hub: hover, click and menu now pick the hub near the pointer. Hover text shows in one guarded box.
🐛 Small Board Fixes: the app card menu now uses the folder path. The collections status keeps its fallback to cache board kinds.

📅 09.12.26 - Version 1.1.4

🆕 New Features
🆕 Taskbar Icons As A Source (Windows only): the icons pinned to the Windows taskbar open as cards on the canvas and can be grouped like any other source. The order dialog previews the full order as read row by row from the live pin list, asks for a confirmation before it writes, and then writes that order back to the taskbar, where the app restarts to take it. Only the last three backups stay, older backups are removed at startup and after an apply, and a backup can be restored from the same dialog. The dialog also shows health facts: when the list was read, when it was last written, and how many backups are kept.
🆕 A Window Board That Shows Its State: the windows board now reports whether it is live, stale or held, asks before an apply, and mirrors board edits to the real desktop on the next tick, including the front to back order of the windows. The mirror chip hides while the desktop mirror is switched off, and Applying is shown in that state instead of looking idle.

🔄 Improvements & Changes
🔄 Group Frames Follow The Front Card: whole groups paint in a single order, and a windows board frame is sized and placed from its front card, so frames no longer cover cards that belong to another group.
🔄 Grouping Walks To A Backup Model: when the model that answers a grouping call fails, the walk continues with the backup and spare models, credits the model that actually answered, and stops at once when you cancel. A dead model stays marked for the whole run, and the run warns you when no useful backup model is left. Embedding walks to its backup model on a server error the same way, and a call can carry a time budget so it stops instead of running on.
🔄 A Saved Board Opens At Startup From The Cache: saved source boards reopen from the cache at startup, so opening the app no longer needs a folder scan to show them.
🔄 Every Board Names Its Source: a saved board carries the source it belongs to, so a taskbar board, a window board and a folder board keep their own saved layout and cannot take over each others layout.

🐛 Bug Fixes
🐛 The Taskbar Pins Are Rebuilt From The Layout File: after the pins are cleared, the apply rebuilds them from the layout file as clean named copies and drops the old numbered shortcuts, so the taskbar shows the same order the canvas shows. When the policy value refuses the write, the layout file is kept instead of being lost.
🐛 The Order An Apply Wrote Is The Order It Reads Back: an apply now records the order it just wrote, so the next preview and the health facts start from what is on the taskbar and not from an older read.
🐛 Old Taskbar Backups Are Removed Even When A Pinned Folder Is Read Only: a backup folder the prune cannot remove is logged and retried at the next prune, and an old backup is renamed first so a later restart still cleans it up. The taskbar board also reloads when a grouping job for it finishes, so it shows the new grouping without a reopen.
🐛 Configured Models Stay In The Backend Wizard: a model you configured stays visible in the wizard, and the managed models are loaded before the capability check runs.
🐛 The Apply Prompt Stays When Mirroring Is Off: the prompt to apply the windows board is no longer dismissed by switching the desktop mirror off.

🔒 Security \& Stability
🔒 A Grouping Run Holds A Dead Model For The Whole Run: a model that failed is skipped for the rest of the run instead of being tried again on the next batch, so a long grouping run cannot spend its time on a model that already failed.
📅 06.12.26 - Version 1.1.3

🆕 New Features
🆕 Graph Details On A Click: a node on the 3D graph opens its details in a resizable panel that drags wider, steps with the arrow keys and resets on a double click, with the width remembered per graph. A double click on a selected or member title opens the wider details dialog, and item, member and log titles wrap instead of truncating.

🔄 Improvements \& Changes
🔄 A Saved Source Board Keeps Your Arrangement: a refresh merges the new read into the layout you made instead of resetting cards and frames, and a board save names its source so one board cannot take over the layout another wrote last.
🔄 A Source Board Is Never Rewritten As A Folder: the scan, the layout write and Session History share one rule for what a source is, so a board whose saved details are damaged is reported and stays visible instead of being flattened into a folder listing.
🔄 Session History Opens Faster: the workspace list is read from a saved index instead of walking every workspace on each request.
🔄 A Job Note Names The Source It Belongs To: the canvas note reads its wording from one map instead of a literal fallback, every job badge carries its own phase, and a job's own item noun wins when it sets one.
🔄 A Configured Backend Says What It Is: a backend that is set up but returns no model now shows one diagnostics section naming the configured model and the reason discovery read nothing, instead of a fake model row that sent the backend name as a model name.
🔄 One Row Per Model: a model seen under two providers, or pinned twice, is listed once, and a role bound to a model this install cannot reach is named on the health card.
🔄 A Build Offers Nothing It Cannot Do: the Open menu agent group, the rail entries and the folder tools that need an agent are absent here instead of present and inert.

🐛 Bug Fixes
🐛 Health Cards Follow The Live Quota Ledger: the quota pause and tip rows froze after their first read and now update.
🐛 A Model The Provider Does Not Serve Is Held: one refused link was retried on every call of a run; the binding is now held for 15 minutes.
🐛 Model Discovery Finds The Port The Server Uses: discovery checked a saved port while the server ran on another, so a family of models was missing. It resolves the port first and rewrites the saved endpoints with it.
🐛 A Configured Managed Model Keeps Its Row: a model the bundled catalog does not list was missing from the Model Manager and now has its own row, shown as unavailable.
🐛 The Open Menu Icons Render: the source entries no longer show escape codes where the icons belong.
🐛 A Failed Market Fetch Names The Route And The Block: the notice says which address answered and what blocked it instead of a bare refusal.
🐛 The Window Map's Apply Button Hides With The Window Controls

🔒 Security \& Stability
🔒 Circuit Rotation Works On A Tor Browser Install: rotation completes the cookie handshake the control port offers, the control port the app will use is shown, and a fetch is refused with that reason instead of failing silently.

📅 29.11.26 - Version 1.1.2

🆕 New Features
🆕 Open Windows As A Source: Open windows is now a source beside the desktop and the archives. It reads the visible windows into cards, classifies and groups them on the canvas, and writes the finished arrangement back to the real windows. A card can bring its window to the front or close it, the layout controls work on the window board, and a saved windows session reopens from history. The board keeps its own cache entry, so a window drag cannot merge folder icons into it.
🆕 A Window Overview In The Tray: the tray menu can open a Window Overview of the saved windows board. It reopens at its last position and size, stays above other windows, and keeps the whole board in view when resized. A double click on a card brings that real window to the front. Drag the background to move the overview, press Escape or use the close button to dismiss it, hide it to the tray and hover the tray icon to bring it back, or minimize it to the taskbar. The main app is still available from Show Main Window in the same menu.
🆕 Desktop Boards On Linux: desktop icon management now goes through one platform seam instead of calling the Windows API directly. GNOME with Desktop Icons NG and XFCE can read and write the desktop, and a host without a supported backend reports read-only with the reason instead of opening an empty board. Apply uses the same capability report, so it is disabled with that reason rather than failing after the click.
🆕 Download Managed Models: the Model Manager can now fetch a managed catalog model without activating it. The row menu offers Download, Retry download and Cancel download, the name cell shows percent, transferred size and speed while the fetch runs, and Delete is disabled when the row has no file. A reload during a fetch picks the row up again.

🔄 Improvements \& Changes
🔄 The Canvas Fits Window Cards: snap cells are sized from the largest window card, group frames are fitted around their members, and the desktop backdrop stays on the real work area instead of the larger snap grid. A frame that already contains its cards keeps its size.
🔄 The Window Overview Follows The Canvas: when the canvas saves a change to the windows board, the overview repaints from the new board, including after a card drag, a group move, a group rename or a color change. It does not poll in the background, and saving a desktop or another source board leaves the overview untouched.
🔄 The Window Overview Can Hide Window Titles: right click opens a menu that switches the cards between window titles and app names only, and the choice is kept for the next time you open it.
🔄 Window Positions Can Be Recaptured: the Update control on the windows board now offers Recapture and Update. Recapture refreshes every window position while keeping the saved groups and categories, and adds any new window to Uncategorized. Update regroups the visible windows with the saved categories.
🔄 Apply And Recapture Use The Latest Board: a group or card moved just before either action is saved first, so the layout is taken from the arrangement you see instead of the last saved one.
🔄 A Group Moved In The Window Overview Follows On The Canvas: the canvas takes the saved position directly, so it does not reload or move the camera.

🐛 Bug Fixes
🐛 Classification No Longer Grows The Taxonomy: the consolidation prompt no longer tells a small model to return twelve findings unchanged, so it cannot append short aliases and open review with more categories than discovery found. The coverage guard and its retry stay in place.
🐛 The Configured Batch Size Reaches Both Phases: fixed taxonomy sorting now reads the folder key as well as the files key, and a small collection runs discovery and execution as two separate steps, so the configured size is used instead of a silent fifteen.
🐛 The Window Overview Is Never Captured: Open windows and Apply now ignore the Window Overview itself, including a card saved by an earlier version, so applying a layout can no longer move the overview window.

🔒 Security \& Stability
🔒 A Window Action Checks Its Handle: focusing or closing a card requires the captured window key and handle, and an elevated window cannot be closed from the canvas, so a stale card does not act on the wrong window.
🔒 Apply Refuses Unsupported Hosts Cleanly: an unsupported desktop reports read-only before the click, and the apply route returns the backend's own reason instead of writing to a host that cannot place icons.
🔒 The Window Overview Only Reads The Board: opening the overview reads the saved windows board without a rescan or a capture, so it cannot rewrite the layout that Apply or the canvas depends on.

📅 28.11.26 - Version 1.1.1

🆕 New Features
🆕 Grouping Can Start The Managed Server It Needs: when a grouping run reports that the managed model server is stopped, the notice now offers a button to start it, so the run can be retried without leaving the canvas.

🔄 Improvements \& Changes
🔄 An Empty Desktop Board Says So: opening the desktop workspace before a board has loaded no longer leaves a blank canvas with live controls. The tab now says that nothing is loaded yet, offers the desktop source in the Open menu, hides Organize until a board is there, and offers a retry when a load does not start.
🔄 A Desktop Run Reports The Items It Just Saved: a finished run now reads the saved desktop board and counts it, so the result reports the items it placed instead of zero.
🔄 Cards A Build Hides Are No Longer Requested: health cards that Aicono does not display, and the embedding pane it does not offer, no longer fetch their data in the background. Each request now follows what is on screen, so a card that is not there costs nothing.
🔄 A Late Build Identity Still Gates The Cards: if the build identity becomes known after the health dashboard opened, the reload follows it, so hidden cards stay unrequested instead of being fetched by the next refresh.
🔄 Grouping Runs Report Their Progress: long grouping runs now show batch counts up to ten, report how far they have got and reserve room for the answer, so a run that takes minutes looks alive instead of stuck and long reasoning no longer leaves the categories empty.
🔄 Grouping Takes Its Share Of The Rate Limit: grouping used to skip the background budget and could hold every provider slot while a chat or canvas call waited. Runs are now paced behind a reserved slot, so the rest of the app stays responsive while a long run is going.
🔄 Grouping Failures Name The Stage That Failed: when a managed request cannot be sent, the notice now says what was sent and names the stage that failed, so the guidance points at the step that actually stopped.
🔄 Every Reasoning Off Spelling Works: the setting now accepts all the ways it can be written, so a turn no longer ignores it because of a spelling difference.
🔄 Desktop Group Frames Keep Their Distance: frames on the desktop board are now packed inside the work area with space between them, so a nearly full board no longer draws frames over each other.
🔄 Applying A Layout Matches What You See: positions are scaled to the display size, names that cannot be told apart are skipped instead of guessed, and a desktop folder that cannot be read is reported as a partial board with a warning instead of failing quietly.
🔄 Listing A Folder Reads Its Files: asking to list the files in a folder now calls the folder listing even when the request also reads like a document question.
🔄 The Version You See Is The Version You Installed: the window now takes its version from the running program, so the app no longer shows the version of whatever was built last.
🔄 Your History Stays In Your Own Folder: settings, memory and audit history are kept per brand, and a history written before that split is carried over once, so Aicono no longer shares a folder with another edition.
🔄 Grouping Keeps What It Learned About A Model: a capability re-probe no longer forgets how many completion tokens a model needed, so the same shortfall is not paid for again on the next run.

🐛 Bug Fixes
🐛 A Fixed Category List Keeps Event Text Whole: a fixed list of categories no longer splits event text on semicolons, commas or pipes, so labels stay as they were written and a batch of ordinary event messages is no longer retried one item at a time.
🐛 Categories Are Bounded Wherever They Arrive: a model asked to group may only return a usable list, so a small model can no longer push hundreds of categories into review, and a review dialog cannot send more than the limit either.
🐛 A Stopped Model Server Is Found Once: the install layout is checked without waiting on the server, and a server release that is not recognized is recorded so it cannot start the same download again and again.

🔒 Security \& Stability
🔒 Grouping Errors Do Not Expose Server Details: a saved grouping error now rewrites relative request addresses to host and port and strips secrets, so a stored error cannot carry a server address or a credential.
🔒 A Package Only Carries The Edition It Was Built For: a full build now records what it produced and only that record is packaged, and a request to fetch a build waits for the run of the same edition, so an old program can no longer ship under today's version.

📅 November 26, 2026 — Version 1.1.0 - Full Rust/Tauri rewrite

* Major: Full Rust and Tauri rewrite of the desktop shell

  * Native windows, system tray and native menus, with text and icons rendered crisply at any scale
  * Starts faster and keeps a smaller memory footprint than the previous shell
  * Still ships as one portable executable
* Major: One classifier for every source, and every source opens as its own board that can be reviewed, renamed and reopened
* Major: New sources beyond the desktop

  * Local folders, opened as their own board and classified by the files they contain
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

