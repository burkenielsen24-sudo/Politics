<!-- .github/copilot-instructions.md - guidance for AI coding agents -->
# Copilot Instructions — Concordance Dashboard

Purpose: Help AI coding agents understand this codebase's architecture, workflows, and conventions to be immediately productive.

## Architecture Overview

**Two implementations exist side-by-side:**
- `concordance_dashboard.py` — production version (simpler, client-side only)
- `concordance_dashboard_v2.py` — enhanced version with artifact tracking and file persistence

Both are single-module Dash apps rendering "concordance chains" (CN-coded content tabs) with bilingual support (English/Spanish). The dashboard is designed to run **offline**, **encrypted**, and **without cloud services** (see `CoverLetter.txt`).

### concordance_dashboard.py (Primary)
- **Data model:** `chains` list (tab titles) + `translations` dict (keyed by chain codes like `CN-045.6a.1`)
- **Content storage:** Module-level string variables (e.g., `youth_optics_firewall`, `letter_to_folks`) referenced in `translations`
- **Evidence handling:** Client-side base64 uploads via `dcc.Upload`, displayed inline (images) or as file names; no server persistence
- **Callbacks:** `render_tab_content` (tab+language switching), `display_uploaded_files` (evidence preview), `toggle_modal` (testimony overlay)

### concordance_dashboard_v2.py (Enhanced)
- **Data model:** `chains` list of dicts with `id`, `title`, `description`, `source` fields
- **Artifact tracking:** `log_artifact()` function writes to `artifact_tracker.json` with timestamps
- **File persistence:** Uploads saved to `evidence/` directory (base64 decoded); modal for text testimony
- **Additional features:** "Log Activation" buttons per chain, upload confirmation status in UI

## Critical Conventions

### Adding/Editing Chains
**MUST update two locations** (see `EXAMPLES_ADD_CHAIN.md`):
1. Append to `chains` list: `"CN-999.0 - Example Chain Title"`
2. Add to `translations` dict using left-side key before ` - `:
   ```python
   translations["CN-999.0"] = {
       "en": "English content...",
       "es": "Spanish content..."
   }
   ```
- Key extraction logic: `chain.split(" - ")[0]` (space-hyphen-space delimiter)
- For long content, define a module variable and reference it in `translations`

### Callback Patterns
- Uses **pattern-matching callbacks** with dict IDs: `{"type": "visibility-toggle", "index": index}`
- Guard against missing inputs: default `lang = "en"` and `active_tab = "tab-0"`
- Evidence callbacks check file extensions for display logic (.jpg/.png → inline image, .pdf/.txt → filename only)

### Deployment & Distribution
- **Offline-first design:** No external APIs, designed for USB/encrypted ZIP distribution
- **Inno Setup packaging:** `setup.iss` creates encrypted installer (`Password=Marcie2012$` — **do not commit passwords to public repos**)
- **Heroku-style deployment:** `Procfile.txt` specifies `gunicorn concordance_dashboard:app` (note: missing `.server` in Procfile, should be `concordance_dashboard:app.server`)
- **Python version:** `runtime.txt` pins to `python-3.11.6`

## Developer Workflows

**Local development:**
```powershell
pip install -r requirements.txt
python concordance_dashboard.py        # or
.\launch_dashboard.bat                 # Windows shortcut
```
App runs at `http://0.0.0.0:8050` (debug mode enabled in `if __name__ == "__main__"` block)

**Production server:**
```powershell
gunicorn concordance_dashboard:app.server --bind 0.0.0.0:8050
```
- Reference `app.server` (WSGI object), not `app` directly

**Building installer:**
- Compile `setup.iss` with Inno Setup → outputs to `Compiler Output/base.exe`
- Installer bundles `.py`, `.bat`, `.txt` files with password protection

## File Map

| File | Purpose |
|------|---------|
| `concordance_dashboard.py` | **Main app** — canonical reference for UI/callbacks |
| `concordance_dashboard_v2.py` | Enhanced version with artifact tracking |
| `EXAMPLES_ADD_CHAIN.md` | Step-by-step guide for adding new concordance chains |
| `requirements.txt` | Dependencies: `dash`, `dash-bootstrap-components`, `gunicorn` |
| `launch_dashboard.bat` | Windows dev launcher (changes to script dir, runs Python) |
| `Procfile.txt` | Heroku/gunicorn config (needs `.server` fix) |
| `runtime.txt` | Python version pinning for deployment |
| `setup.iss` | Inno Setup script for encrypted installer |
| `CoverLetter.txt` | Project context (offline archive, First Amendment expression) |
| `evidence/` | Directory for v2 file uploads (not used in v1) |

## Gotchas & Safety

- **Key consistency:** Chain keys in `chains` list MUST match `translations` dict keys (derived by splitting on ` - `)
- **Base64 handling:** v1 keeps uploads in memory as base64 strings; v2 decodes and saves to disk
- **Privacy:** Evidence may contain sensitive survivor testimony — never commit uploads or secrets to public repos
- **Password in setup.iss:** Hardcoded password should be externalized for production use
- **Procfile bug:** Current `Procfile.txt` is missing `.server` (should be `concordance_dashboard:app.server`)
- **No tests:** No test suite present; manual testing via local launch required

## Questions to Clarify

- Should `concordance_dashboard_v2.py` replace v1 or remain as an optional enhancement?
- Is artifact tracking (`artifact_tracker.json`) needed for deployment, or only for development?
- Should the Inno Setup password be moved to environment variables or build-time config?
- Are there any CI/CD pipelines or automated deployment scripts not yet in the repo?
