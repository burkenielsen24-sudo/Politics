Example: How to add a new Concordance chain
-------------------------------------------------

This repository stores the UI strings and the list of concordance chains in `concordance_dashboard.py`.
When adding a new chain you must update two places in that file so the UI shows the new tab and the
content renders correctly:

1) Add the title to the `chains` list (same format used in the file). The UI derives the chain key by
   splitting the title by " - " and using the left side as the translation key. Example:

```python
# inside concordance_dashboard.py
chains.append("CN-999.0 - Example Chain Title")
```

2) Add a corresponding entry to the `translations` dict using the left-side key `CN-999.0` and provide
   at least the `"en"` (English) value. You can add an `"es"` (Spanish) placeholder as well. Example:

```python
# inside concordance_dashboard.py
translations["CN-999.0"] = {
    "en": "CN-999.0 - Example Chain Title\n\nThis is the English content for the example chain.",
    "es": "CN-999.0 - Título de Ejemplo\n\n(placeholder en Español)"
}
```

Notes & gotchas:
- Keep the `chains` title and the `translations` key consistent: the key must match the left side of the title
  before the first ` - ` (space-hyphen-space) so the app's `render_tab_content` callback finds the right entry.
- The repository uses plain string variables for large content blocks (e.g. `letter_to_folks`). For long content
  you can also define a module-level variable and reference it from `translations` instead of putting a long
  literal into the dict.
- Upload/evidence handling is client-side (base64); adding a chain does not change how uploads are handled.

Quick check after edits:
- Restart the app locally:

```powershell
python concordance_dashboard.py
```

If the new tab appears and its content shows the English text you added, the change is correct.

If you'd like I can apply an example edit that adds `CN-999.0 - Example Chain Title` to the repo file for you.
