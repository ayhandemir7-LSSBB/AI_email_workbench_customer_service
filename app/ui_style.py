# ui_style.py: ALL visual settings of the Spreekorb Email Workbench in one place.
# Colour tokens, fonts, the Gradio theme and the CSS. No colours anywhere else in the code.
# R2-06b (design) only needs to change this file (and app/assets/logo.svg).
import gradio as gr

# --- Colour tokens (placeholders until the design card R2-06b) ---
COLORS = {
    "primary": "#1F4E79",        # main buttons, links, header line
    "accent": "#E8A33D",         # badges, small highlights
    "background": "#F7F7F5",     # page background
    "surface": "#FFFFFF",        # cards and text boxes
    "text": "#1E1E1E",           # normal text
    "muted": "#6B7280",          # small notes (synthetic data note)
    "success": "#2E7D32",        # "Saved" confirmation
    "warning": "#F2C94C",        # quality-flag banner border
    "warning_bg": "#FFF8DB",     # quality-flag banner background (yellow)
    "error": "#C62828",          # "Something went wrong" message
    "business_bg": "#1B2430",    # tab 3 Business review: dark background
    "business_surface": "#26303D",  # tab 3: cards and inputs
    "business_text": "#F2F4F7",  # tab 3: light text
}

# --- Fonts ---
FONT_MAIN = "Inter"            # Google font, loaded by Gradio
FONT_MONO = "IBM Plex Mono"

# --- Gradio theme (passed to launch(theme=...) in Gradio 6) ---
c = COLORS
THEME = gr.themes.Soft(
    font=[gr.themes.GoogleFont(FONT_MAIN), "sans-serif"],
    font_mono=[gr.themes.GoogleFont(FONT_MONO), "monospace"],
).set(
    # same look in light and dark browser mode (the dark area is tab 3 only)
    body_background_fill=c["background"],
    body_background_fill_dark=c["background"],
    body_text_color=c["text"],
    body_text_color_dark=c["text"],
    block_background_fill=c["surface"],
    block_background_fill_dark=c["surface"],
    input_background_fill=c["surface"],
    input_background_fill_dark=c["surface"],
    button_primary_background_fill=c["primary"],
    button_primary_background_fill_dark=c["primary"],
    button_primary_background_fill_hover=c["accent"],
    button_primary_background_fill_hover_dark=c["accent"],
    button_primary_text_color=c["surface"],
    button_primary_text_color_dark=c["surface"],
    link_text_color=c["primary"],
    link_text_color_dark=c["primary"],
    color_accent=c["accent"],
)

# --- CSS (passed to launch(css=...)). Class names are used in app.py and loading.py. ---
CSS = f"""
:root {{
  --sk-primary: {c['primary']};
  --sk-accent: {c['accent']};
  --sk-text: {c['text']};
  --sk-muted: {c['muted']};
  --sk-success: {c['success']};
  --sk-warning: {c['warning']};
  --sk-warning-bg: {c['warning_bg']};
  --sk-error: {c['error']};
}}

/* Header: logo + title + human-in-the-loop label */
.app-header {{ display: flex; align-items: center; gap: 16px;
  border-bottom: 3px solid var(--sk-primary); padding-bottom: 8px; }}
.app-header img.logo {{ height: 56px; width: auto; }}
.app-header h1 {{ margin: 0; font-size: 1.6rem; color: var(--sk-text); }}
.hitl-label {{ display: inline-block; margin-top: 4px; padding: 2px 10px; border-radius: 12px;
  background: var(--sk-primary); color: {c['surface']}; font-weight: 600; font-size: 0.9rem; }}
.data-note {{ color: var(--sk-muted); font-size: 0.8rem; margin-top: 4px; }}

/* Badges above the draft: queue / priority / language */
.badge {{ display: inline-block; margin-right: 6px; padding: 2px 10px; border-radius: 10px;
  border: 1px solid var(--sk-accent); font-size: 0.85rem; }}

/* Yellow banner for quality_flags */
.flag-banner {{ background: var(--sk-warning-bg); border-left: 5px solid var(--sk-warning);
  padding: 6px 12px; border-radius: 4px; }}

/* Short messages: confirmation, info, error */
.msg-ok {{ color: var(--sk-success); font-weight: 600; }}
.msg-info {{ color: var(--sk-text); }}
.msg-error {{ color: var(--sk-error); font-weight: 600; }}

/* Loading display (app/loading.py). R2-06b can swap the text for an animation. */
.loading-box {{ padding: 10px 14px; border: 1px dashed var(--sk-primary); border-radius: 6px;
  color: var(--sk-primary); font-weight: 600; }}
.loading-count {{ color: var(--sk-muted); font-weight: 400; margin-left: 6px; }}

/* Tab 3 Business review: its own darker area, so admins see at once it is different */
.business-tab {{
  background: {c['business_bg']}; color: {c['business_text']}; padding: 16px; border-radius: 8px;
  --body-text-color: {c['business_text']};
  --body-text-color-subdued: {c['business_text']};
  --block-background-fill: {c['business_surface']};
  --block-label-text-color: {c['business_text']};
  --block-title-text-color: {c['business_text']};
  --block-info-text-color: {c['business_text']};
  --input-background-fill: {c['business_surface']};
  --background-fill-primary: {c['business_surface']};
  --background-fill-secondary: {c['business_bg']};
  --link-text-color: {c['accent']};
  --link-text-color-hover: {c['accent']};
}}
.business-tab .msg-info, .business-tab .loading-box {{ color: {c['business_text']}; }}
"""
