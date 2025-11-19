import dash_bootstrap_components as dbc
import dash
from dash import html, dcc
from dash.dependencies import Input, Output, State

app = dash.Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])
app.title = "Concordance Archive Dashboard"


# --- Content variables (strings used by the UI) ---------------------------------
letter_to_folks = """
Dear Mr. and Mrs. Nielsen,

I said I'd prioritize family safety before going public, and I am sticking to that. I'm threading this archive, not to expose people, but to help those who need our help right now.

This Concordance has real evidence, and we made sure that the chains are indexed properly.

Thanks for all of your help, and let me know if you have any questions - thanks!

Love,
Burke
"""

youth_optics_firewall = """
CN-045.6a.1 - Youth Optics Firewall

This panel shields youth-facing programs from elite optics contamination. It maps symbolic firewall logic across naming rights, STEM shielding, and survivor ethics pacing.

Key inserts:
- Firewall Placard Set deployed
- Naming Rights Echo Grid activated
- STEM Optics Echo Grid threaded
- Council pacing toggles live
"""

naming_rights_echo_grid = """
CN-045.6a.2 - Naming Rights Echo Grid

This grid traces how elite naming rights echo through youth-facing programs, masking survivor ethics and shielding reputational override.

Key inserts:
- Echo Grid deployed across council archives
- Naming rights mapped to symbolic firewall nodes
- Survivor pacing logic threaded into override toggles
- Public pivot rehearsal enabled
"""

interlock_echo_grid = """
CN-045.6a.3 - Interlock Echo Grid

This grid maps how elite optics and survivor ethics interlock, creating contradictions that councils must rehearse against.

Key inserts:
- Interlock nodes activated across firewall and echo grids
- Survivor testimony overlays threaded into council pacing
- Contradiction rehearsal panels staged for audit
- Public/private toggle rehearsals enabled
"""

stem_optics_echo_grid = """
CN-045.6a.4 - STEM Optics Echo Grid

This grid shields STEM programs from optics contamination, ensuring survivor ethics remain central in technical education.

Key inserts:
- STEM Optics Echo Grid deployed
- Survivor-first overlays threaded into STEM curricula
- Council rehearsal panels staged for STEM contradictions
- Public pivot rehearsal enabled
"""

evidence_panel = """
Evidence Upload Panel

This space is reserved for survivor testimony, council inserts, or symbolic artifacts.
You can paste or load evidence here later without changing the dashboard structure.
"""


# Concordance chain titles
chains = [
    "CN-045.6a.1 - Youth Optics Firewall",
    "CN-045.6a.2 - Naming Rights Echo Grid",
    "CN-045.6a.3 - Interlock Echo Grid",
    "CN-045.6a.4 - STEM Optics Echo Grid",
    "CN-003.2a - Shielding Logic Map",
    "CN-003.2k - Outreach Artifact Suite",
    "CN-003.2l - Activation Protocol",
    "CN-031.7 - Letter to Folks",
    "Evidence Upload Panel",
    "CN-999.0 - Example Chain Title"
]


# translations mapping (use variables defined above)
translations = {
    "CN-045.6a.1": {"en": youth_optics_firewall, "es": "CN-045.6a.1 - Cortafuegos de optica juvenil\n\n(Spanish content placeholder)"},
    "CN-045.6a.2": {"en": naming_rights_echo_grid, "es": "CN-045.6a.2 - Cuadro de eco de derechos de nombre\n\n(Spanish content placeholder)"},
    "CN-045.6a.3": {"en": interlock_echo_grid, "es": "CN-045.6a.3 - (Spanish placeholder)"},
    "CN-045.6a.4": {"en": stem_optics_echo_grid, "es": "CN-045.6a.4 - (Spanish placeholder)"},
    "CN-031.7": {"en": letter_to_folks, "es": "Queridos Sr. y Sra. Nielsen,\n\n(Espanol placeholder)"},
    "Evidence Upload Panel": {"en": evidence_panel, "es": "Panel de carga de evidencia\n\n(Espanol placeholder)"},
    "CN-999.0": {"en": "CN-999.0 - Example Chain Title\n\nThis is the English content for the example chain.", "es": "CN-999.0 - Título de Ejemplo\n\n(placeholder en Español)"}
}


# ----------------- Layout ------------------------------------------------------
app.layout = dbc.Container([
    html.H1("Symbolic Indictment Archive - Concordance Chains", className="my-4"),

    # Global language toggle (so callbacks can reference it safely)
    dcc.RadioItems(
        id="language-toggle",
        options=[{"label": "English", "value": "en"}, {"label": "Espa\u00f1ol", "value": "es"}],
        value="en",
        labelStyle={"display": "inline-block", "marginRight": "10px"},
        style={"marginBottom": "10px"}
    ),

    # Tabs for chains
    dbc.Tabs([
        dbc.Tab(label=chain, tab_id=f"tab-{i}") for i, chain in enumerate(chains)
    ], id="tabs", active_tab="tab-0"),

    # Area where chain content will be rendered
    html.Div(id="tab-content", className="p-4"),

    # Global evidence upload + display area (exists at startup)
    dcc.Upload(
        id="evidence-upload",
        children=html.Div(["Drag and Drop or Select Evidence Files"]),
        style={
            "width": "100%", "height": "60px", "lineHeight": "60px",
            "borderWidth": "1px", "borderStyle": "dashed",
            "borderRadius": "5px", "textAlign": "center", "margin": "10px"
        },
        multiple=True
    ),

    html.Div(id="uploaded-files", style={"marginTop": "20px"}),

    # Global modal and controls (so callbacks can reference them at startup)
    html.Div([
        html.Button("Open Testimony Overlay", id="open-modal", n_clicks=0, className="btn btn-outline-primary", style={"marginBottom": "10px"}),
        dbc.Modal([
            dbc.ModalHeader("Testimony Insert"),
            dbc.ModalBody(id="modal-body"),
            dbc.ModalFooter(html.Button("Close", id="close-modal", n_clicks=0, className="btn btn-secondary")),
        ], id="testimony-modal", is_open=False)
    ])

], fluid=True)


# ----------------- Callbacks ---------------------------------------------------
@app.callback(
    Output("tab-content", "children"),
    Input("tabs", "active_tab"),
    Input("language-toggle", "value")
)
def render_tab_content(active_tab, lang):
    # guard defaults
    if not active_tab:
        active_tab = "tab-0"
    if not lang:
        lang = "en"

    index = int(active_tab.split("-")[1])
    chain = chains[index]
    key = chain.split(" - ")[0] if " - " in chain else chain
    content = translations.get(key, {}).get(lang, "")

    return html.Div([
        html.H3(chain),
        dcc.Checklist(
            options=[{"label": "Visible to Public", "value": "public"}],
            value=[],
            id={"type": "visibility-toggle", "index": index}
        ),
        html.Div(content, style={"margin": "20px", "padding": "10px", "border": "1px solid #ccc"})
    ])


@app.callback(
    Output("uploaded-files", "children"),
    Input("evidence-upload", "contents"),
    State("evidence-upload", "filename")
)
def display_uploaded_files(contents, filenames):
    if not contents:
        return html.Div("No evidence uploaded yet.")

    # filenames may be a single string or list depending on client; normalize to list
    if isinstance(filenames, str):
        filenames = [filenames]

    items = []
    for content, name in zip(contents, filenames):
        # content is a base64-encoded string like 'data:image/png;base64,....'
        if name.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            items.append(html.Img(src=content, style={"maxWidth": "100%", "marginBottom": "10px"}))
        elif name.lower().endswith((".pdf", ".docx", ".txt")):
            items.append(html.Div(f"Uploaded: {name}", style={"marginBottom": "10px"}))
        else:
            items.append(html.Div(f"Unsupported file type: {name}", style={"color": "red"}))

    return html.Div(items)


@app.callback(
    Output("testimony-modal", "is_open"),
    Output("modal-body", "children"),
    Input("open-modal", "n_clicks"),
    Input("close-modal", "n_clicks"),
    State("testimony-modal", "is_open"),
    State("tabs", "active_tab"),
    State("language-toggle", "value")
)
def toggle_modal(open_clicks, close_clicks, is_open, active_tab, lang):
    ctx = dash.callback_context
    if not ctx.triggered:
        return is_open, ""

    trigger = ctx.triggered[0]["prop_id"].split(".")[0]
    if trigger == "open-modal":
        index = int(active_tab.split("-")[1]) if active_tab else 0
        chain = chains[index]
        key = chain.split(" - ")[0] if " - " in chain else chain
        insert = f"Testimony overlay for {key} ({'English' if lang == 'en' else 'Espanol'})"
        return True, insert
    elif trigger == "close-modal":
        return False, ""
    return is_open, ""


# Run the app
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8050, debug=True)
