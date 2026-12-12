# Native PDF tabs in Zed — 12-11-2026

**Doc link:** <https://github.com/brando90/agents-config/blob/main/dotfiles/zed/pdf-viewer.md>

**TLDR:** Use `zed-pdf` or **Zed with PDF Viewer** to read Portable Document Format (PDF) files in actual Zed tabs. This is a separately installed, unofficial Zed build—not a plugin for stock Zed and not an external Preview window.

As of **12-11-2026**, this setup is installed and tested on the MacBook Pro.

**Google Doc:** <https://docs.google.com/document/d/1tRTk5PeWtaQGDN2nEIDFIgbUUOcDefjaYbC_3cPUpMU/edit> (restricted to Brando; inherits the Agent Sync folder's access).

## Open a PDF

```sh
zed-pdf /path/to/project /path/to/project/paper.pdf
```

The command uses [`scripts/zed_pdf.sh`](https://github.com/brando90/agents-config/blob/main/scripts/zed_pdf.sh), linked at `~/.local/bin/zed-pdf`. The application is `/Applications/Zed with PDF Viewer.app`. Once its project is open, selecting a PDF in the project tree opens a native PDF tab.

**The ordinary `zed` command is unchanged.** Stock Zed remains installed at `/Applications/Zed.app`, and existing agent conversations keep running there. This task verified the existing Pi conversation; it did not test every agent integration in the PDF-enabled build.

## What is installed

| Component | Verified installation |
|---|---|
| Stock Zed | 1.32.0, unchanged |
| PDF-enabled Zed | [TendonT52/zed-with-pdf-viewer, v1.24.4-pdf.2](https://github.com/TendonT52/zed-with-pdf-viewer/releases/tag/v1.24.4-pdf.2), Apple Silicon |
| Rendering | Native PDF tab using the app's bundled Pdfium library |
| Settings and keybindings | Shared `~/.config/zed/settings.json` and `keymap.json` |
| Workspace history | Stock uses `~/Library/Application Support/Zed/db/0-stable`; this fork uses `0-dev` |
| LaTeX source support | LaTeX extension 0.2.3 and TexLab 5.26.0; build-on-save disabled |

**Why a separate build?** Stock Zed's extension interface does not provide a custom PDF editor or webview. The reviewed third-party extensions either launch an external browser or open rendered page images. Neither met the requested native-tab behavior. See the [upstream webview issue](https://github.com/zed-industries/zed/issues/21208) and the fork's [architecture and limitations](https://github.com/TendonT52/zed-with-pdf-viewer/blob/v1.24.4-pdf.2/crates/pdf_viewer/ARCHITECTURE.md).

**Limitations:** This build supports reading, scrolling, zoom and live reload, but not PDF text selection, copying, search or annotations. It is based on an older Zed release than the installed stock app. Remote PDF viewing was not tested.

**Shared preferences, separate workspace history:** No separate configuration profile is claimed. This release's bundled macOS command-line interface ignores `--user-data-dir` when it launches an app bundle, so the launcher deliberately omits that flag. Other Zed development builds may also use `0-dev`.

## Manage Zed

| Operation | Shortcut or location |
|---|---|
| Commands | **Command–Shift–P** |
| Extensions | **Command–Shift–X** |
| Settings | **Command–comma** |
| Raw preferences | `~/.config/zed/settings.json` |
| Keybindings | `~/.config/zed/keymap.json` |
| External agents | Command palette → `agent: open settings` → External Agents |
| Agent transport logs | Command palette → `dev: open acp logs` (Agent Client Protocol) |
| Version and selected application | `zed --version` or `zed-pdf --version` |

**PDF controls (focus the PDF pane first):** Left/right arrows change pages; Home/End reach the first/last page; Command–plus/minus zoom; Command–0 fits the width. Next-page, first/last-page, zoom-in and fit-width actions were verified here. The toolbar displays the current page, page count and zoom.

**Updates:** Stock Zed keeps its own updater. The PDF build updates from its fork's GitHub releases, not from stock Zed. Its `auto_update` preference is shared with stock Zed. See the fork's [maintenance guide](https://github.com/TendonT52/zed-with-pdf-viewer/blob/v1.24.4-pdf.2/crates/pdf_viewer/MAINTAINING.md).

## Verification on 12-11-2026

- **Native rendering:** Opened an existing 66-page local paper directly as a `.pdf` tab. Inspected pages **1, 4 and 66**; this is not a claim that every page was individually inspected.
- **Navigation and zoom:** Automated native key events and inspected screenshots. The viewer's own SQLite state confirmed page index `3` for page 4, and a fixed zoom of approximately `248%` during the zoom test.
- **Live reload:** Opened a disposable one-page PDF, atomically replaced it with a two-page PDF, and observed the same tab change from `1 / 1` to `1 / 2` without reopening it.
- **Original unchanged:** The original paper's SHA-256 hash matched before and after the tests; neither its source nor its PDF modification time changed.
- **Coexistence:** Stock Zed, its active Pi process and the PDF-enabled Zed remained running together.
- **Installation integrity:** The downloaded disk image matched GitHub's release-asset SHA-256, and `codesign --verify --deep --strict` passed. The signature is **ad hoc**, not an Apple Developer ID signature; the app is **not Apple-notarized**. No macOS security settings were changed.
- **Preference cleanup:** Removed the temporary **View PDF in Preview** task and Control–Option–P binding after the user clarified that an external viewer was unwanted. No PDF default-app association was changed.

The disk-image SHA-256 was:

```text
8369e2bbe7b592d82b54a222e09e9f29edc619da523339ac22c8033da9bdc41f
```

Private screenshots and local test receipts are retained at `~/.local/state/zed-pdf/verification/2026-12-11/`; they are not published in this repository. Copies are saved in the [agents-config folder in Agent Sync on Google Drive](https://drive.google.com/drive/folders/1XPAjzEp9tQIuEoLI4IT2yGKmOn0sJFU1), with inherited access verified as restricted to Brando. Drive access was recovered through the existing Google Docs login.

## Reinstall the launcher

After installing the application from the pinned release above:

```sh
chmod +x ~/agents-config/scripts/zed_pdf.sh
ln -s ~/agents-config/scripts/zed_pdf.sh ~/.local/bin/zed-pdf
zed-pdf --version
```

If the link already exists, inspect it instead of overwriting a different launcher. Removing this optional app and its `zed-pdf` symlink leaves stock Zed available; retain shared settings, extensions and workspace history.
