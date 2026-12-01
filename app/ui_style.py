# ui_style.py: ALL visual settings of the Spreekorb Email Workbench in one place.
# Colour tokens, fonts, the Gradio theme and the CSS. No colours anywhere else in the code.
# R2-06b step 2 "Look": Spreekorb brand colours (brand/SPREEKORB_ASSETS_README.txt).
# R2-06b step 2b "Fixes": inputs keep their width, button captions, readable Business review.
# R2-06b step 2c: decision buttons aligned (same width, height, border), header logo without the white pill.
# R2-06b step 2d: "How to use" panels next to the inputs of each tab (guide_html, GUIDE_* texts, .sk-intro row).
# R2-06b step 2e: the action button's bottom edge lines up with the guide card's bottom edge.
# Only the look lives here: no function, no event, no text of the app changes.
import gradio as gr

# --- Colour tokens (Spreekorb brand palette) ---
# Rules: secondary and speed are never used for small text (contrast too low).
#        White text only on primary or primary_dark.
COLORS = {
    "primary": "#155B60",        # main buttons, links, tab underline
    "primary_dark": "#0F4A4F",   # button hover, text on lime and mint chips
    "secondary": "#1E8F8A",      # borders, header gradient end (no small text)
    "mint": "#7FD1C3",           # highlight, data note in the header
    "accent": "#1E8F8A",         # Gradio accent (was orange); same as secondary
    "background": "#EAF5F2",     # page background
    "warm": "#F4F0E7",           # customer email box
    "surface": "#FFFFFF",        # cards and text boxes, white text on primary
    "text": "#203338",           # normal text
    "muted": "#5B6B6E",          # small notes
    "speed": "#9ACB25",          # lime chip in the header (no small text)
    "success": "#1E6B45",        # "Saved" card: text and border
    "success_bg": "#E7F5EC",     # "Saved" card: background
    "info_bg": "#EAF5F2",        # info card, guide card, Edit and Reject boxes
    "warning": "#D99A1E",        # quality-flag banner border
    "warning_bg": "#FFF6DD",     # quality-flag banner background
    "error": "#B42318",          # "Something went wrong" card, Reject buttons
    "error_bg": "#FDECEC",       # error card background
    "business_bg": "#0B3F46",    # tab 3 Business review: dark teal background
    "business_surface": "#155B60",  # tab 3: cards and inputs
    "business_text": "#EAF5F2",  # tab 3: light text
    "business_accent": "#7FD1C3",   # tab 3: links, report headings, primary button
}

# --- Fonts ---
FONT_MAIN = "Inter"            # Google font, loaded by Gradio
FONT_MONO = "IBM Plex Mono"

# --- Gradio theme (passed to launch(theme=...) in Gradio 6) ---
c = COLORS


def both(**values):
    # the same value for light mode and dark mode (name and name_dark),
    # so the app always looks light, also when the browser is in dark mode
    out = {}
    for name, value in values.items():
        out[name] = value
        out[name + "_dark"] = value
    return out


THEME = gr.themes.Soft(
    primary_hue="teal",          # Gradio's teal scale for small parts we do not set below
    secondary_hue="teal",
    neutral_hue="slate",
    radius_size=gr.themes.sizes.radius_lg,
    font=[gr.themes.GoogleFont(FONT_MAIN), "sans-serif"],
    font_mono=[gr.themes.GoogleFont(FONT_MONO), "monospace"],
).set(
    # these two have no *_dark variant in Gradio, they count for both modes
    color_accent=c["secondary"],
    input_radius="12px",
    **both(
    # page and text
    body_background_fill=c["background"],
    body_text_color=c["text"],
    body_text_color_subdued=c["muted"],
    background_fill_primary=c["surface"],
    background_fill_secondary=c["background"],
    border_color_primary=c["mint"],
    border_color_accent=c["secondary"],
    color_accent_soft=c["info_bg"],
    link_text_color=c["primary"],
    link_text_color_hover=c["primary_dark"],
    link_text_color_visited=c["primary"],
    # blocks (cards) and labels
    block_background_fill=c["surface"],
    block_border_color=c["mint"],
    block_label_text_color=c["text"],
    block_title_text_color=c["text"],
    block_info_text_color=c["muted"],
    # inputs
    input_background_fill=c["surface"],
    input_border_color=c["mint"],
    input_border_color_focus=c["primary"],
    checkbox_background_color_selected=c["primary"],
    checkbox_border_color_selected=c["primary"],
    checkbox_border_color_focus=c["primary"],
    # primary button: primary, hover primary_dark, white text
    button_primary_background_fill=c["primary"],
    button_primary_background_fill_hover=c["primary_dark"],
    button_primary_text_color=c["surface"],
    button_primary_text_color_hover=c["surface"],
    button_primary_border_color=c["primary"],
    # secondary button: white with a primary outline
    button_secondary_background_fill=c["surface"],
    button_secondary_background_fill_hover=c["info_bg"],
    button_secondary_text_color=c["primary"],
    button_secondary_text_color_hover=c["primary_dark"],
    button_secondary_border_color=c["primary"],
    # stop button (Reject): white with an error outline
    button_cancel_background_fill=c["surface"],
    button_cancel_background_fill_hover=c["error"],
    button_cancel_text_color=c["error"],
    button_cancel_text_color_hover=c["surface"],
    button_cancel_border_color=c["error"],
    ),
)

# --- CSS (passed to launch(css=...)). Class names are used in app.py and loading.py. ---
# The CSS is an f-string: {{ and }} are real CSS braces, {c['...']} inserts a colour token.
CSS = f"""
/* =====================================================================
   WORKBENCH SELECTORS (Gradio 6 DOM; app.py sets only the classes business-tab and sk-intro*)
   If Gradio changes its HTML, only this block needs a look.
   - workbench row   = .row:has(.gr-accordion)   (the only row with the guide feedback accordion)
   - left column     = .row:has(.gr-accordion) > .column:nth-child(1 of .column)   (email + draft + buttons)
                       (not :first-child: the row's first child is Gradio's hidden status div)
   - right column    = .row:has(.gr-accordion) > .column:last-child    (how-to guide)
   - customer email  = the disabled textarea in the left column (interactive=False)
   - draft and edit  = the editable textareas in the left column
   - Edit and Reject boxes = left column > .gr-group
   - decision row    = left column > .row   (Edit = button.secondary, Approve = button.primary,
                       Reject = button.stop; Rewrite and Confirm reject sit in the boxes, not here)
   TABS (Gradio 6 adds a .tabitem when a tab is first opened, always in tab order; tab 1 is open at start)
   - tab 1 Email queue    = .tabitem:nth-child(1 of .tabitem)
   - tab 2 Write or paste = .tabitem:nth-child(2 of .tabitem):not(.business-tab)
   - tab 3 Business review = .business-tab   (elem_classes in app.py)
   INPUTS (step 2d: same width and place before and after a result)
   - every tab: .sk-intro row (elem_classes in app.py) = .sk-intro-inputs column (inputs) + .sk-intro-guide column (guide)
     tab 1: Department + Bring new email; tab 2: Department, synthetic-data note, Subject, Email text, Get draft;
     Business review: Scope + Create report (inside the content group)
   - Business review lock group    = .business-tab > .column > .gr-group:has(input[type="password"])
   - Business review content group = .business-tab > .column > .gr-group:not(:has(input[type="password"]))
   - report markdown = content group .md; a chart = .md > p:has(> img:only-child)
   ===================================================================== */

:root {{
  /* input widths: tune here (step 2b) */
  --sk-input-width: 390px;
  --sk-input-width-review: 460px;
  --sk-primary: {c['primary']};
  --sk-primary-dark: {c['primary_dark']};
  --sk-secondary: {c['secondary']};
  --sk-mint: {c['mint']};
  --sk-accent: {c['accent']};
  --sk-background: {c['background']};
  --sk-warm: {c['warm']};
  --sk-surface: {c['surface']};
  --sk-text: {c['text']};
  --sk-muted: {c['muted']};
  --sk-speed: {c['speed']};
  --sk-success: {c['success']};
  --sk-success-bg: {c['success_bg']};
  --sk-info-bg: {c['info_bg']};
  --sk-warning: {c['warning']};
  --sk-warning-bg: {c['warning_bg']};
  --sk-error: {c['error']};
  --sk-error-bg: {c['error_bg']};
}}

/* ---------- Global ---------- */
.gradio-container {{ max-width: 1180px !important; margin: 0 auto !important; }}
footer {{ display: none !important; }}

/* Tabs: selected tab in teal with a 3px primary underline */
button[role="tab"][aria-selected="true"], .tab-container button.selected {{
  color: var(--sk-primary) !important; font-weight: 700;
  border-bottom: 3px solid var(--sk-primary) !important; }}
button[role="tab"] {{ color: var(--sk-muted); }}

/* ---------- Inputs + how-to panel: same width and place before and after a result (step 2d) ---------- */
/* One centred row per tab: inputs left, guide right, 390px each. It replaces the step 2b width rules.
   The workbench, status, loading, report and Notion button stay below it, full width. */
.sk-intro {{ width: 100% !important; max-width: 820px !important; margin-inline: auto !important;
  gap: 24px !important; align-items: stretch !important; justify-content: center !important;
  flex-wrap: nowrap !important; }}
.sk-intro > .column {{ flex: 0 1 var(--sk-input-width) !important; width: var(--sk-input-width) !important;
  min-width: 0 !important; }}
/* Step 2e: both columns get the height of the taller one; the last button of the inputs
   (Bring new email, Get draft, Create report) goes to the bottom, level with the guide card.
   The guide card keeps its natural height. When the inputs are taller (Write or paste), nothing moves. */
.sk-intro > .sk-intro-inputs {{ display: flex !important; flex-direction: column !important; }}
.sk-intro > .sk-intro-inputs > button:last-of-type {{ margin-top: auto !important; }}
.sk-intro > .sk-intro-guide {{ justify-content: flex-start !important; }}
.sk-intro > .sk-intro-guide > * {{ flex: 0 0 auto !important; }}
/* Gradio's wrapper around every gr.HTML (.html-container) has 10px padding: none at the bottom of the
   guide, so the card's bottom edge is the column's bottom edge (side by side only, see Mobile) */
@media (min-width: 641px) {{
  .sk-intro > .sk-intro-guide .html-container {{ padding-bottom: 0 !important; }}
}}
/* Business review lock group (password + Unlock): as in step 2b */
.business-tab > .column > .gr-group:has(input[type="password"]) {{
  width: 100% !important; max-width: var(--sk-input-width-review) !important; margin-inline: auto !important; }}

/* How-to panel card (guide_html below): light info card, compact */
.sk-guide {{ background: var(--sk-info-bg); border: 1px solid var(--sk-mint); border-radius: 14px;
  padding: 12px 14px; font-size: 13px; line-height: 1.4; color: var(--sk-text); }}
.sk-guide-title {{ font-weight: 800; color: var(--sk-primary); margin: 0 0 6px 0; }}
.sk-guide-steps {{ list-style: none; margin: 0 !important; padding: 0 !important; }}
.sk-guide-steps li {{ display: flex; align-items: flex-start; gap: 8px; margin: 0 0 4px 0 !important;
  padding: 0 !important; color: var(--sk-text); }}
.sk-guide-steps li::marker {{ content: none; }}
.sk-guide-icon {{ flex: 0 0 auto; font-size: 18px; line-height: 1.1; }}
.sk-guide-num {{ font-weight: 700; color: var(--sk-primary); }}
.sk-guide b {{ font-weight: 700; color: var(--sk-text); }}
.sk-guide-tip {{ margin-top: 8px; padding-top: 6px; border-top: 1px dashed var(--sk-mint); color: var(--sk-muted); }}

/* ---------- Gradio's own loading overlay (our loader is .loading-box) ---------- */
/* no timer, no ETA bar, no pulsing border, no grey shimmer. Error toasts stay as they are. */
.eta-bar, .progress-text, .meta-text, .meta-text-center {{ display: none !important; }}
.wrap.generating {{ border: none !important; animation: none !important; }}
.wrap.default, .wrap.translucent {{ background: transparent !important; }}

/* ---------- Header ---------- */
.app-header {{ display: flex; align-items: center; gap: 18px;
  background: linear-gradient(120deg, #0F4A4F, #155B60, #1E8F8A);
  border-radius: 18px; padding: 18px 22px; border-bottom: none;
  box-shadow: 0 8px 24px rgba(21, 91, 96, 0.25); }}
/* logo sits directly on the teal band (step 2c): no pill, the logo's own rounded frame blends in */
.app-header img.logo {{ height: 56px; width: auto; border-radius: 12px; }}
.app-header h1 {{ margin: 0; color: {c['surface']}; font-size: 24px; font-weight: 800; line-height: 1.2; }}
.hitl-label {{ display: inline-block; margin-top: 6px; padding: 3px 12px; border-radius: 999px;
  background: var(--sk-speed); color: var(--sk-primary-dark); font-weight: 700; font-size: 0.85rem; }}
.data-note {{ color: var(--sk-mint); font-size: 0.8rem; margin-top: 6px; }}

/* ---------- Workbench zones ---------- */
/* 1. Customer email (read only): warm paper with a teal edge, normal text colour (not grey) */
.row:has(.gr-accordion) > .column:nth-child(1 of .column) textarea:disabled {{
  background: var(--sk-warm) !important; border-left: 4px solid var(--sk-secondary) !important;
  color: var(--sk-text) !important; -webkit-text-fill-color: var(--sk-text); opacity: 1; }}

/* Badges above the draft: queue / priority / language.
   Icons by position: 1st queue, 2nd priority, 3rd language.
   Note: app.py leaves out a badge with no value, then the icons shift by one. */
.badge {{ display: inline-block; margin: 6px 6px 6px 0; padding: 3px 12px; border-radius: 999px;
  border: 1px solid var(--sk-secondary); background: var(--sk-surface); color: var(--sk-text);
  font-size: 0.85rem; }}
.badge:nth-of-type(1)::before {{ content: "📥 "; }}
.badge:nth-of-type(2)::before {{ content: "⚡ "; }}
.badge:nth-of-type(3)::before {{ content: "🌐 "; }}

/* Quality-flag banner */
.flag-banner {{ background: var(--sk-warning-bg) !important; border-left: 5px solid var(--sk-warning);
  padding: 8px 14px; border-radius: 12px; color: var(--sk-text); }}
.flag-banner::before {{ content: "⚠ "; font-weight: 700; }}

/* 2. AI draft and edit fields: white, 2px primary border on focus */
.row:has(.gr-accordion) > .column:nth-child(1 of .column) textarea:not(:disabled) {{ background: var(--sk-surface) !important; }}
.row:has(.gr-accordion) > .column:nth-child(1 of .column) textarea:not(:disabled):focus {{
  border: 2px solid var(--sk-primary) !important; outline: none; }}

/* Decision bar: Approve solid, Edit outlined, Reject outlined red (filled red on hover) */
button.primary {{ background: var(--sk-primary) !important; color: {c['surface']} !important;
  border: 1px solid var(--sk-primary) !important; }}
button.primary:hover {{ background: var(--sk-primary-dark) !important; }}
button.secondary {{ background: var(--sk-surface) !important; color: var(--sk-primary) !important;
  border: 1px solid var(--sk-primary) !important; }}
button.stop {{ background: var(--sk-surface) !important; color: var(--sk-error) !important;
  border: 1px solid var(--sk-error) !important; }}
button.stop:hover {{ background: var(--sk-error) !important; color: {c['surface']} !important; }}

/* Edit and Reject boxes */
.row:has(.gr-accordion) > .column:nth-child(1 of .column) > .gr-group {{ background: var(--sk-info-bg) !important;
  border-radius: 12px; padding: 10px; }}

/* Captions under Edit / Approve / Reject (step 2b). Text comes from CSS, app.py keeps the short labels.
   Step 2c: the 3 buttons share one row, same width, same height, same top and bottom edges,
   the same 2px border; label and caption centred vertically. Captions show in full (no line limit,
   Ayhan 1 Dec): the row stretches, so all 3 stay equally high. Below 640px they stack, full width.
   Caption colour: muted on the white buttons, white on solid teal (Approve) and on red (Reject hover). */
.row:has(.gr-accordion) > .column:nth-child(1 of .column) > .row {{
  display: flex !important; flex-wrap: nowrap !important; align-items: stretch !important; gap: 12px !important; }}
.row:has(.gr-accordion) > .column:nth-child(1 of .column) > .row > button {{
  flex: 1 1 0 !important; min-width: 0 !important; min-height: 76px; height: auto !important; margin: 0 !important;
  padding: 8px 10px !important; box-sizing: border-box; border-width: 2px !important;
  display: flex !important; flex-direction: column !important; justify-content: center !important;
  align-items: center !important; white-space: normal; line-height: 1.25; }}
.row:has(.gr-accordion) > .column:nth-child(1 of .column) > .row > button.primary {{
  border-color: var(--sk-primary) !important; }}
.row:has(.gr-accordion) > .column:nth-child(1 of .column) > .row > button::after {{
  display: block; margin-top: 3px; font-size: 12px; font-weight: 400; line-height: 1.3; color: var(--sk-muted); }}
.row:has(.gr-accordion) > .column:nth-child(1 of .column) > .row > button.primary::after,
.row:has(.gr-accordion) > .column:nth-child(1 of .column) > .row > button.stop:hover::after {{
  color: var(--sk-surface); }}
/* Tab 1 Email queue: after a decision the next email loads */
.tabitem:nth-child(1 of .tabitem) .row:has(.gr-accordion) > .column:nth-child(1 of .column) > .row > button.secondary::after {{
  content: "Tone, structure, format"; }}
.tabitem:nth-child(1 of .tabitem) .row:has(.gr-accordion) > .column:nth-child(1 of .column) > .row > button.primary::after {{
  content: "Saves your reply. Next email loads."; }}
.tabitem:nth-child(1 of .tabitem) .row:has(.gr-accordion) > .column:nth-child(1 of .column) > .row > button.stop::after {{
  content: "Not sent. Saved as rejected with your reason. Next email loads."; }}
/* Tab 2 Write or paste: after a decision the form clears */
.tabitem:nth-child(2 of .tabitem):not(.business-tab) .row:has(.gr-accordion) > .column:nth-child(1 of .column) > .row > button.secondary::after {{
  content: "Tone, structure, format"; }}
.tabitem:nth-child(2 of .tabitem):not(.business-tab) .row:has(.gr-accordion) > .column:nth-child(1 of .column) > .row > button.primary::after {{
  content: "Saves your reply. Done."; }}
.tabitem:nth-child(2 of .tabitem):not(.business-tab) .row:has(.gr-accordion) > .column:nth-child(1 of .column) > .row > button.stop::after {{
  content: "Not sent. Saved as rejected with your reason."; }}

/* 3. Right column: the how-to guide card */
.row:has(.gr-accordion) > .column:last-child {{ background: var(--sk-info-bg); border-radius: 16px;
  padding: 14px; }}
.row:has(.gr-accordion) > .column:last-child h3 {{ color: var(--sk-primary); }}
.row:has(.gr-accordion) > .column:last-child h3::before {{ content: "🧭 "; }}

/* Guide feedback accordion: open, white card, cannot be collapsed */
.row:has(.gr-accordion) .gr-accordion {{ background: var(--sk-surface) !important;
  border: 1px solid var(--sk-primary) !important; border-radius: 12px; }}
.row:has(.gr-accordion) .gr-accordion .label-wrap {{ pointer-events: none; cursor: default;
  color: var(--sk-primary); font-weight: 700; }}
.row:has(.gr-accordion) .gr-accordion .label-wrap .icon {{ display: none !important; }}

/* ---------- Notifications: inline cards ---------- */
.msg-ok, .msg-info, .msg-error {{ border-radius: 12px; padding: 10px 14px; margin: 6px 0;
  border-left: 4px solid; animation: sk-slide-in .25s ease-out; }}
.msg-ok {{ background: var(--sk-success-bg); color: var(--sk-success); border-left-color: var(--sk-success);
  font-weight: 600; }}
.msg-info {{ background: var(--sk-info-bg); color: var(--sk-text); border-left-color: var(--sk-secondary); }}
.msg-error {{ background: var(--sk-error-bg); color: var(--sk-error); border-left-color: var(--sk-error);
  font-weight: 600; }}
.msg-ok::before {{ content: "✓ "; font-weight: 700; }}
.msg-info::before {{ content: "ℹ "; font-weight: 700; }}
.msg-error::before {{ content: "⚠ "; font-weight: 700; }}
@keyframes sk-slide-in {{ from {{ opacity: 0; transform: translateY(-6px); }}
  to {{ opacity: 1; transform: translateY(0); }} }}
@media (prefers-reduced-motion: reduce) {{
  .msg-ok, .msg-info, .msg-error {{ animation: none; }}
}}

/* ---------- Loading display (app/loading.py). Step 3 "Loader" replaces it. ---------- */
.loading-box {{ padding: 10px 14px; border: 1px dashed var(--sk-secondary); border-radius: 12px;
  background: var(--sk-info-bg); color: var(--sk-primary); font-weight: 600; }}
.loading-count {{ color: var(--sk-muted); font-weight: 400; margin-left: 6px; }}

/* ---------- Tab 3 Business review: dark teal area ---------- */
.business-tab {{
  background: {c['business_bg']} !important; color: {c['business_text']}; padding: 16px; border-radius: 16px;
  --body-text-color: {c['business_text']};
  --body-text-color-subdued: {c['business_text']};
  --block-background-fill: {c['business_surface']};
  --block-border-color: {c['business_surface']};
  --block-label-text-color: {c['business_text']};
  --block-title-text-color: {c['business_text']};
  --block-info-text-color: {c['business_text']};
  --input-background-fill: {c['business_surface']};
  --input-border-color: {c['business_accent']};
  --background-fill-primary: {c['business_surface']};
  --background-fill-secondary: {c['business_bg']};
  --border-color-primary: {c['business_surface']};
  --link-text-color: {c['business_accent']};
  --link-text-color-hover: {c['business_accent']};
  --link-text-color-visited: {c['business_accent']};
}}
.business-tab button.primary {{ background: {c['business_accent']} !important; color: {c['primary_dark']} !important;
  border-color: {c['business_accent']} !important; }}
.business-tab button.primary:hover {{ background: {c['business_text']} !important; }}
.business-tab a {{ color: {c['business_accent']}; }}
.business-tab h2 {{ color: {c['business_accent']}; border-bottom: 2px solid {c['business_accent']};
  padding-bottom: 4px; }}
/* dark variant of the msg cards: transparent, light text, the same coloured left border */
.business-tab .msg-ok, .business-tab .msg-info, .business-tab .msg-error {{
  background: transparent; color: {c['business_text']}; }}
.business-tab .loading-box {{ background: transparent; color: {c['business_text']};
  border-color: {c['business_accent']}; }}
.business-tab .loading-count {{ color: {c['business_text']}; }}

/* White "paper" cards inside the dark frame (step 2b): the lock group and the content group.
   The dark variables above are reset to the light ones, so labels, inputs and text are dark on white. */
.business-tab > .column > .gr-group {{
  background: var(--sk-surface) !important; color: var(--sk-text); border-radius: 14px; padding: 16px;
  --body-text-color: {c['text']};
  --body-text-color-subdued: {c['muted']};
  --block-background-fill: {c['surface']};
  --block-border-color: {c['mint']};
  --block-label-text-color: {c['primary']};
  --block-title-text-color: {c['primary']};
  --block-info-text-color: {c['muted']};
  --input-background-fill: {c['surface']};
  --input-border-color: {c['mint']};
  --background-fill-primary: {c['surface']};
  --background-fill-secondary: {c['background']};
  --border-color-primary: {c['mint']};
  --link-text-color: {c['primary']};
  --link-text-color-hover: {c['primary_dark']};
  --link-text-color-visited: {c['primary']};
}}
/* Gradio paints the inside of a group with the border colour: keep it white */
.business-tab > .column > .gr-group > .gr-group,
.business-tab > .column > .gr-group .styler {{ background: var(--sk-surface) !important; }}
/* labels (Password, Scope): primary text on an info_bg chip */
.business-tab > .column > .gr-group [data-testid="block-info"] {{
  display: inline-block; background: var(--sk-info-bg); color: var(--sk-primary) !important;
  padding: 2px 10px; border-radius: 999px; font-weight: 600; }}
/* Unlock and Create report: primary with white text. Open in Notion: white with a primary outline */
.business-tab > .column > .gr-group button.primary {{ background: var(--sk-primary) !important;
  color: var(--sk-surface) !important; border-color: var(--sk-primary) !important; }}
.business-tab > .column > .gr-group button.primary:hover {{ background: var(--sk-primary-dark) !important; }}
.business-tab > .column > .gr-group a.secondary {{ background: var(--sk-surface) !important;
  color: var(--sk-primary) !important; border: 1px solid var(--sk-primary) !important; }}
/* notification and loading cards inside the paper: the light variants again */
.business-tab > .column > .gr-group .msg-ok {{ background: var(--sk-success-bg); color: var(--sk-success); }}
.business-tab > .column > .gr-group .msg-info {{ background: var(--sk-info-bg); color: var(--sk-text); }}
.business-tab > .column > .gr-group .msg-error {{ background: var(--sk-error-bg); color: var(--sk-error); }}
.business-tab > .column > .gr-group .loading-box {{ background: var(--sk-info-bg); color: var(--sk-primary);
  border-color: var(--sk-secondary); }}
.business-tab > .column > .gr-group .loading-count {{ color: var(--sk-muted); }}
/* how-to panel inside the paper card: the same light card as in tab 1 and 2 */
.business-tab > .column > .gr-group .sk-guide {{ background: var(--sk-info-bg); color: var(--sk-text);
  border: 1px solid var(--sk-mint); }}
/* report: dark text, h2 in primary with a mint underline */
.business-tab > .column > .gr-group .md {{ color: var(--sk-text); }}
.business-tab > .column > .gr-group h2 {{ color: var(--sk-primary); border-bottom: 2px solid var(--sk-mint); }}
.business-tab > .column > .gr-group a {{ color: var(--sk-primary); }}
/* report table: header on info_bg, light borders, scrolls sideways on small screens */
.business-tab > .column > .gr-group table {{ display: block; width: max-content; max-width: 100%;
  overflow-x: auto; border-collapse: collapse; border: 1px solid var(--sk-mint) !important; border-radius: 0; }}
.business-tab > .column > .gr-group th {{ background: var(--sk-info-bg); color: var(--sk-text); }}
.business-tab > .column > .gr-group th,
.business-tab > .column > .gr-group td {{ border: 1px solid var(--sk-mint); padding: 6px 10px; }}
/* charts side by side: the report markdown is a grid; every block spans the full width,
   only the chart paragraphs (a paragraph with just one image) take one cell.
   1 per row on a phone, 2 from 640px, 3 from 900px (see Mobile) */
.business-tab > .column > .gr-group .md {{ display: grid; grid-template-columns: minmax(0, 1fr);
  column-gap: 14px; }}
.business-tab > .column > .gr-group .md > * {{ grid-column: 1 / -1; min-width: 0; }}
.business-tab > .column > .gr-group .md > p:has(> img:only-child) {{ grid-column: auto; margin: 6px 0;
  padding: 8px; background: var(--sk-surface); border: 1px solid var(--sk-mint); border-radius: 12px; }}
.business-tab > .column > .gr-group .md > p:has(> img:only-child) > img {{ display: block; width: 100%;
  max-height: 260px; object-fit: contain; margin: 0 auto; }}

/* ---------- Mobile ---------- */
@media (min-width: 640px) {{
  .business-tab > .column > .gr-group .md {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
}}
@media (min-width: 900px) {{
  .business-tab > .column > .gr-group .md {{ grid-template-columns: repeat(3, minmax(0, 1fr)); }}
}}
@media (min-width: 901px) {{
  /* guide stays in view while the agent scrolls the email and the draft */
  .row:has(.gr-accordion) > .column:last-child {{ position: sticky; top: 12px; align-self: flex-start; }}
}}
@media (max-width: 900px) {{
  .row:has(.gr-accordion) {{ flex-direction: column; }}
  .row:has(.gr-accordion) > .column {{ width: 100%; min-width: 0 !important; }}
}}
@media (max-width: 640px) {{
  .app-header {{ flex-direction: column; align-items: flex-start; gap: 10px; padding: 14px 16px; }}
  .app-header img.logo {{ height: 44px; }}
  .app-header h1 {{ font-size: 20px; }}
  .hitl-label {{ font-size: 0.8rem; }}
  .business-tab {{ padding: 10px; }}
  /* how-to panels (step 2d): inputs first, then the guide, full width */
  .sk-intro {{ flex-direction: column !important; flex-wrap: wrap !important; gap: 12px !important; }}
  .sk-intro > .column {{ flex: 1 1 auto !important; width: 100% !important; }}
  .sk-intro > .sk-intro-inputs > button:last-of-type {{ margin-top: 0 !important; }}   /* step 2e: right under the inputs */
  /* decision buttons stack, full width, still equal (step 2c) */
  .row:has(.gr-accordion) > .column:nth-child(1 of .column) > .row {{ flex-wrap: wrap !important; }}
  .row:has(.gr-accordion) > .column:nth-child(1 of .column) > .row > button {{ flex: 1 1 100% !important; }}
}}
"""


# --- How-to panels (R2-06b step 2d): a small card next to the inputs of each tab ---
# Display only. app.py shows them with gr.HTML(ui_style.GUIDE_QUEUE) and so on.
def guide_html(title, steps, tip):
    # title row, numbered steps (icon + text), one tip line. steps = [(icon, text), ...]
    # The texts are fixed in this file (no user input), so <b> is allowed in them.
    items = "".join(f'<li><span class="sk-guide-icon">{icon}</span>'
                    f'<span><span class="sk-guide-num">{i}.</span> {text}</span></li>'
                    for i, (icon, text) in enumerate(steps, 1))
    return (f'<div class="sk-guide"><div class="sk-guide-title">{title}</div>'
            f'<ol class="sk-guide-steps">{items}</ol>'
            f'<div class="sk-guide-tip">{tip}</div></div>')


GUIDE_QUEUE = guide_html("👉 How to use the email queue", [
    ("📂", "Pick your <b>department</b>."),
    ("📬", "Click <b>Bring new email</b>: the oldest open email is reserved for you for 30 min."),
    ("📖", "Read the <b>email</b>, the <b>AI draft</b> and the <b>how-to guide</b>."),
    ("✅", "<b>Edit with AI</b> or type yourself, then <b>Approve</b> or <b>Reject</b>. The next email loads.")],
    "🔒 Nothing is sent automatically. A person decides.")

GUIDE_PASTE = guide_html("👉 How to test with your own email", [
    ("📂", "Pick the <b>department</b> the email belongs to."),
    ("📝", "Write or paste a <b>synthetic</b> email: subject and text, no real names."),
    ("⚡", "Click <b>Get draft</b> and wait about 15 seconds."),
    ("✅", "Check the draft and the guide, then <b>Approve</b> or <b>Reject</b>. The form clears.")],
    "🧪 For testing: it is saved to the review queue like a queue email.")

GUIDE_REVIEW = guide_html("👉 How to create a department review", [
    ("🎯", "Choose a <b>scope</b>: all departments or one."),
    ("📊", "Click <b>Create report</b>: the numbers come from code, the summary from AI."),
    ("📖", "Read the KPIs, contact reasons and charts here."),
    ("🔗", "Click <b>Open in Notion</b> to share the one-pager.")],
    "🛡️ Department level only. No agent names.")
