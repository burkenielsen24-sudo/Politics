"""
concordance_dashboard_v2.py
A compact, self-contained Dash app scaffold for the Concordance dashboard.
Features:
- Tabbed chains loader
- Simple translations (en/es)
- Evidence upload modal (base64 -> saved file)
- Artifact tracker (artifact_tracker.json)
- Minimal dependencies: dash, dash-bootstrap-components
"""

import os
import json
import base64
from datetime import datetime

import dash
from dash import Dash, html, dcc, Input, Output, State
import dash_bootstrap_components as dbc

# -----------------------
# Configuration / Data
# -----------------------
APP_TITLE = "Symbolic Indictment Archive — Concordance Chains"
EVIDENCE_DIR = "evidence"
TRACKER_FILE = "artifact_tracker.json"

# Example chains (replace or extend)
chains = [
    {
        "id": "CN047.3b",
        "title": "Bozeman Outreach Brief",
        "description": "Ballot ethics, food transparency, and survivor-paced council rehearsal logic.",
        "source": "bozeman_outreach_brief.md"
    },
    {
        "id": "CN045.6a.1",
        "title": "Youth Optics Firewall",
        "description": "A protective panel for youth programs and optics.",
        "source": "youth_optics_firewall.md"
    }
]

# Simple translations mapping (strings or references)
translations = {
    "CN047.3b": {
        "en": chains[0]["description"],
        "es": "CN047.3b: Informe de divulgación de Bozeman — ética de boletas y transparencia alimentaria."
    },
    "CN045.6a.1": {
        "en": chains[1]["description"],
        "es": "CN045.6a.1: Cortafuegos de óptica juvenil — protección de programas juveniles."
    }
}

# Ensure directories exist
os.makedirs(EVIDENCE_DIR, exist_ok=True)

# -----------------------
# Utility: Artifact tracker
# -----------------------
def log_artifact(name, chain_id, filename=None, action="activated"):
    """Append a simple artifact event to the tracker JSON file."""
    entry = {
        "name": name,
        "chain_id": chain_id,
        "filename": filename,
        "action": action,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }
    try:
        if os.path.exists(TRACKER_FILE):
            with open(TRACKER_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
        else:
            data = []
    except Exception:
        data = []
    data.append(entry)
    with open(TRACKER_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    return entry

# -----------------------
# App initialization
# -----------------------
external_stylesheets = [dbc.themes.BOOTSTRAP]
app = Dash(__name__, external_stylesheets=external_stylesheets, title=APP_TITLE)
server = app.server  # for WSGI servers if needed

# -----------------------
# Layout
# -----------------------
def make_tabs(chains_list):
    return dbc.Tabs(
        [
            dbc.Tab(label=chain["title"], tab_id=f"tab-{i}")
            for i, chain in enumerate(chains_list)
        ],
        id="tabs",
        active_tab="tab-0",
        className="mb-3"
    )

app.layout = dbc.Container([
    html.H1(APP_TITLE, className="my-4"),
    dbc.Row([
        dbc.Col(make_tabs(chains), width=9),
        dbc.Col(
            [
                dcc.Dropdown(
                    id="language",
                    options=[{"label": "English", "value": "en"}, {"label": "Español", "value": "es"}],
                    value="en",
                    clearable=False
                ),
                html.Div(id="tracker-status", className="mt-2 small text-muted")
            ],
            width=3
        )
    ]),
    html.Div(id="tab-content", className="p-3"),
    html.Hr(),
    dbc.Row([
        dbc.Col(dbc.Button("Open Evidence Modal", id="open-modal", color="primary"), width="auto"),
        dbc.Col(dcc.Upload(
            id="upload-evidence",
            children=html.Div(["Drag and drop or click to upload evidence (files will be saved)"]),
            style={
                "width": "100%",
                "height": "60px",
                "lineHeight": "60px",
                "borderWidth": "1px",
                "borderStyle": "dashed",
                "borderRadius": "4px",
                "textAlign": "center",
            },
            multiple=False
        ), width=9)
    ], align="center"),
    # Evidence modal
    dbc.Modal(
        [
            dbc.ModalHeader(dbc.ModalTitle("Evidence / Testimony")),
            dbc.ModalBody([
                dcc.Textarea(id="evidence-text", style={"width": "100%", "height": "200px"}),
                html.Div(id="evidence-preview", className="mt-2 small text-muted")
            ]),
            dbc.ModalFooter([
                dbc.Button("Save Evidence", id="save-evidence", color="success"),
                dbc.Button("Close", id="close-modal", color="secondary")
            ])
        ],
        id="evidence-modal",
        is_open=False,
        size="lg"
    ),
    html.Div(id="hidden-output", style={"display": "none"})
], fluid=True)

# -----------------------
# Callbacks
# -----------------------
@app.callback(
    Output("tab-content", "children"),
    Input("tabs", "active_tab"),
    Input("language", "value")
)
def render_tab_content(active_tab, lang):
    """Render the content for the selected chain tab."""
    try:
        index = int(active_tab.split("-")[1])
    except Exception:
        index = 0
    chain = chains[index]
    chain_id = chain.get("id")
    text = translations.get(chain_id, {}).get(lang, chain.get("description", "No description available."))
    content = [
        html.H3(chain.get("title")),
        html.P(text),
        html.P(html.Strong("Source: "), chain.get("source") or "N/A"),
        html.Div([
            dbc.Button("Log Activation", id={"type": "log-activation", "index": index}, color="info", className="me-2"),
            dbc.Button("Open Evidence Modal", id="open-modal-inline", color="secondary")
        ], className="mt-3")
    ]
    return content

@app.callback(
    Output("evidence-modal", "is_open"),
    Output("evidence-preview", "children"),
    Input("open-modal", "n_clicks"),
    Input("open-modal-inline", "n_clicks"),
    Input("close-modal", "n_clicks"),
    Input("save-evidence", "n_clicks"),
    State("evidence-modal", "is_open"),
    State("tabs", "active_tab"),
    State("language", "value"),
    State("evidence-text", "value"),
    prevent_initial_call=True
)
def toggle_modal(open_clicks, open_inline, close_clicks, save_clicks, is_open, active_tab, lang, evidence_text):
    """Open/close modal and optionally save evidence text when Save is clicked."""
    ctx = dash.callback_context
    trigger = ctx.triggered[0]["prop_id"].split(".")[0] if ctx.triggered else None

    # Determine chain context
    try:
        index = int(active_tab.split("-")[1])
    except Exception:
        index = 0
    chain = chains[index]
    chain_id = chain.get("id")

    # Save evidence if requested
    if trigger == "save-evidence":
        if evidence_text and evidence_text.strip():
            timestamp = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
            filename = f"{chain_id}_evidence_{timestamp}.txt"
            path = os.path.join(EVIDENCE_DIR, filename)
            with open(path, "w", encoding="utf-8") as f:
                f.write(evidence_text)
            log_artifact(chain.get("title"), chain_id, filename=filename, action="evidence_saved")
            preview = f"Saved evidence to {path}"
        else:
            preview = "No evidence text to save."
        return False, preview

    # Open modal triggers
    if trigger in ("open-modal", "open-modal-inline"):
        insert = f"Testimony overlay for {chain_id} ({'English' if lang == 'en' else 'Español'})"
        return True, insert

    # Close modal
    if trigger == "close-modal":
        return False, ""

    return is_open, ""

@app.callback(
    Output("hidden-output", "children"),
    Output("tracker-status", "children"),
    Input("upload-evidence", "contents"),
    State("upload-evidence", "filename"),
    State("tabs", "active_tab"),
    State("language", "value"),
    prevent_initial_call=True
)
def handle_upload(contents, filename, active_tab, lang):
    """Handle a single file upload (base64), save it, and log the artifact."""
    if not contents:
        return "", "No upload detected."

    # Determine chain context
    try:
        index = int(active_tab.split("-")[1])
    except Exception:
        index = 0
    chain = chains[index]
    chain_id = chain.get("id")

    # contents is like "data:<mime>;base64,<data>"
    try:
        header, b64 = contents.split(",", 1)
        data = base64.b64decode(b64)
    except Exception as e:
        return "", f"Upload parse error: {e}"

    safe_name = filename or f"{chain_id}_upload"
    timestamp = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
    out_name = f"{chain_id}_{timestamp}_{safe_name}"
    out_path = os.path.join(EVIDENCE_DIR, out_name)

    try:
        with open(out_path, "wb") as f:
            f.write(data)
        log_artifact(chain.get("title"), chain_id, filename=out_name, action="file_uploaded")
        status = f"Saved upload to {out_path}"
    except Exception as e:
        status = f"Failed to save upload: {e}"

    return json.dumps({"saved": out_name}), status

@app.callback(
    Output("hidden-output", "children"),
    Input({"type": "log-activation", "index": dash.ALL}, "n_clicks"),
    State("tabs", "active_tab"),
    prevent_initial_call=True
)
def handle_log_activation(n_clicks_list, active_tab):
    """Log activation when the 'Log Activation' button is clicked."""
    ctx = dash.callback_context
    if not ctx.triggered:
        return ""
    prop = ctx.triggered[0]["prop_id"]
    # prop looks like '{"type":"log-activation","index":0}.n_clicks'
    try:
        # Extract index from prop_id
        idx_part = prop.split(".")[0]
        idx_json = json.loads(idx_part)
        index = int(idx_json.get("index", 0))
    except Exception:
        index = 0
    chain = chains[index]
    entry = log_artifact(chain.get("title"), chain.get("id"), action="activation_logged")
    return json.dumps(entry)

# -----------------------
# Startup: log initial activation for first chain (optional)
# -----------------------
# Log that the app was started / reactivated for the first chain
try:
    log_artifact("AppStart", chains[0]["id"], action="app_started")
except Exception:
    pass

# -----------------------
# Run server
# -----------------------
if __name__ == "__main__":
    # For local dev: python concordance_dashboard_v2.py
    app.run_server(host="0.0.0.0", port=8050, debug=True)
    