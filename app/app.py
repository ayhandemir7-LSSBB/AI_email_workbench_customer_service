# app.py: Spreekorb Email Workbench (Gradio 6). Start: python app/app.py
# The app has NO business logic. Every button calls an n8n webhook and shows the answer.
# n8n does the triage, the AI draft, the how-to guide, saving to Airtable and the Notion report.
# Look and feel: app/ui_style.py. Loading display: app/loading.py. Logo: app/assets/logo.svg.
import base64
import hmac  # safe password compare (Business review tab)
import html
import os
import sys
from pathlib import Path

import gradio as gr
import requests
from dotenv import load_dotenv

APP_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(APP_DIR))  # so "python app/app.py" finds the two modules next to this file
import loading  # noqa: E402
import site_icons
import ui_style  # noqa: E402

load_dotenv()  # local run: reads the env file of the project; on Render the env vars come from the dashboard

# --- Settings (no URL and no secret in the code: both come from the environment) ---
SECRET_HEADER = "X-Spreekorb-Secret"
TIMEOUT_SECONDS = 90
FRIENDLY_ERROR = "Something went wrong, please try again."
DEPARTMENTS = ["Customer Service", "Returns and Exchanges", "Billing and Payments", "Product Support"]
SCOPES = ["All"] + DEPARTMENTS
HITL_LABEL = "AI draft, a person decides. Nothing is sent automatically."
DATA_NOTE = "Demo with synthetic emails only. No real customer data."


# =====================================================================
# 1. Webhook calls (the only thing the app "does")
# =====================================================================
def error_answer():
    # the same friendly answer for every problem (never shows the URL or the secret)
    return {"ok": False, "error": True, "message": FRIENDLY_ERROR}


def post_webhook(path, payload):
    # One POST with JSON to <N8N_WEBHOOK_BASE_URL>/<path>. Returns n8n's answer as a dict.
    base_url = os.getenv("N8N_WEBHOOK_BASE_URL", "").rstrip("/")
    secret = os.getenv("N8N_WEBHOOK_SECRET", "")
    if not base_url or not secret:
        print("Config missing: set N8N_WEBHOOK_BASE_URL and N8N_WEBHOOK_SECRET.")
        return error_answer()
    try:
        response = requests.post(f"{base_url}/{path}", json=payload,
                                 headers={SECRET_HEADER: secret}, timeout=TIMEOUT_SECONDS)
    except requests.RequestException as e:  # timeout, no connection, ...
        print(f"Webhook /{path} failed: {type(e).__name__}")  # log the error type only
        return error_answer()
    if response.status_code != 200:
        print(f"Webhook /{path} answered HTTP {response.status_code}")
        return error_answer()
    try:
        data = response.json()
    except ValueError:
        print(f"Webhook /{path} answered no JSON")
        return error_answer()
    if isinstance(data, list) and data:  # n8n can wrap the answer in a list
        data = data[0]
    return data if isinstance(data, dict) else error_answer()


def call_queue(department):
    # Tab 1: next email of the department, with AI draft and how-to guide
    return post_webhook("queue", {"department": department})


def call_paste(department, subject, body):
    # Tab 2: a pasted email, same answer as call_queue
    return post_webhook("paste", {"department": department, "subject": subject, "body": body})


def call_rewrite(record_id, instruction, current_draft):
    # Edit: n8n rewrites the draft after the agent's instruction
    return post_webhook("rewrite", {"record_id": record_id, "instruction": instruction,
                                    "current_draft": current_draft})


def call_save(record_id, decision, final_reply, reviewer_note, guide_useful, guide_why):
    # Approve or Reject: n8n saves the decision (and decides Approved vs Edited)
    return post_webhook("save", {"record_id": record_id, "decision": decision, "final_reply": final_reply,
                                 "reviewer_note": reviewer_note, "guide_useful": guide_useful,
                                 "guide_why": guide_why})


def call_review(scope):
    # Tab 3: department review one-pager, published to Notion by n8n
    return post_webhook("review", {"scope": scope})


def review_password_ok(password):
    # Business review tab: one shared password for business leads (demo level, SSO before real use).
    # The password lives in the environment variable REVIEW_PASSWORD, never in the code or in git.
    expected = os.getenv("REVIEW_PASSWORD", "")
    if not expected:  # not set: nobody gets in (fail closed)
        return False
    # compare_digest takes the same time for every guess, so the timing gives nothing away
    return hmac.compare_digest(str(password or "").encode("utf-8"), expected.encode("utf-8"))


# =====================================================================
# 2. Small display helpers (only formatting, no decisions)
# =====================================================================
def msg(text, kind="info"):
    # short message; kind = ok / info / error (colours in ui_style.py)
    return f'<div class="msg-{kind}">{html.escape(text)}</div>' if text else ""


def header_html():
    # logo + title + label. Replacing app/assets/logo.svg is enough to show a new logo.
    logo_file = APP_DIR / "assets" / "logo.svg"
    logo = ""
    if logo_file.exists():
        data = base64.b64encode(logo_file.read_bytes()).decode()
        logo = f'<img class="logo" src="data:image/svg+xml;base64,{data}" alt="Spreekorb logo">'
    return (f'<div class="app-header">{logo}<div><h1>Spreekorb Email Workbench</h1>'
            f'<span class="hitl-label">{HITL_LABEL}</span>'
            f'<div class="data-note">{DATA_NOTE}</div></div></div>')


def email_text(a):
    return f"Subject: {a.get('subject', '')}\n\n{a.get('body', '')}"


def badges_html(a):
    items = [("Queue", a.get("ai_queue")), ("Priority", a.get("ai_priority")), ("Language", a.get("ai_language"))]
    return "".join(f'<span class="badge">{name}: {html.escape(str(value))}</span>'
                   for name, value in items if value)


def flags_update(a):
    # yellow banner, only when n8n sent quality flags
    flags = str(a.get("quality_flags") or "").strip()
    return gr.update(value=f"**Please check before you approve:** {flags}", visible=bool(flags))


def guide_meta(a):
    score = a.get("guide_score")
    try:
        score = f"{float(score):.0%}"
    except (TypeError, ValueError):
        score = "n/a"
    source = a.get("guide_sources") or "n/a"
    return f"Match: **{score}** · Source: {source}"


# =====================================================================
# 3. The workbench (same for tab 1 and tab 2)
# =====================================================================
def build_workbench():
    # Creates the components and returns them in a dict (w["draft"], w["approve"], ...)
    w = {}
    w["record_id"] = gr.State("")  # kept hidden, never shown
    w["status"] = gr.HTML()
    w["loading"] = gr.HTML()
    with gr.Row(visible=False) as w["row"]:
        with gr.Column(scale=1):  # left: email on top, AI draft below
            w["email"] = gr.Textbox(label="Customer email", interactive=False, lines=8, max_lines=16)
            w["badges"] = gr.HTML()
            w["flags"] = gr.Markdown(visible=False, elem_classes="flag-banner")
            w["draft"] = gr.Textbox(label="AI draft (you can edit it)", lines=10, max_lines=24, interactive=True)
            with gr.Row():
                w["edit"] = gr.Button("✏️ Edit with AI", interactive=False)
                w["approve"] = gr.Button("✅ Approve", variant="primary", interactive=False)
                w["reject"] = gr.Button("⛔ Reject", variant="stop", interactive=False)
            with gr.Group(visible=False) as w["edit_box"]:
                w["instruction"] = gr.Textbox(label="How should the draft change?",
                                              placeholder="e.g. Warmer tone, shorter, use bullet points")
                w["rewrite"] = gr.Button("Rewrite", interactive=False)
            with gr.Group(visible=False) as w["reject_box"]:
                w["reason"] = gr.Textbox(label="Reason for rejecting")
                w["confirm_reject"] = gr.Button("⛔ Confirm reject", variant="stop", interactive=False)
        with gr.Column(scale=1):  # right: how-to guide
            gr.Markdown("### How-to guide")
            w["guide"] = gr.Markdown()
            w["guide_meta"] = gr.Markdown()
            with gr.Accordion("Guide feedback", open=True):
                w["guide_useful"] = gr.Radio(["Yes", "No"], label="Was the guide useful?")
                w["guide_why"] = gr.Textbox(label="Why?")
    return w


ACTION_BUTTONS = ["edit", "approve", "reject", "rewrite", "confirm_reject"]


def buttons(w, on):
    # Edit / Approve / Reject (and the two confirm buttons) on or off
    return {w[name]: gr.update(interactive=on) for name in ACTION_BUTTONS}


def show_answer(w, a, note=""):
    # n8n answered ok: fill the workbench, buttons on
    return {
        **buttons(w, True),
        w["record_id"]: a.get("record_id", ""),
        w["status"]: msg(note, "ok"),
        w["loading"]: loading.clear(),
        w["row"]: gr.update(visible=True),
        w["email"]: email_text(a),
        w["badges"]: badges_html(a),
        w["flags"]: flags_update(a),
        w["draft"]: a.get("draft_reply", ""),
        w["guide"]: a.get("guide_steps") or "_No how-to guide for this email._",
        w["guide_meta"]: guide_meta(a),
        w["edit_box"]: gr.update(visible=False),
        w["reject_box"]: gr.update(visible=False),
        w["instruction"]: "",
        w["reason"]: "",
        w["guide_useful"]: None,
        w["guide_why"]: "",
    }


def show_no_email(w, a, note=""):
    # empty queue, skipped email or error: show the message, hide the workbench
    kind = "error" if a.get("error") else "info"
    text = a.get("message") or FRIENDLY_ERROR
    return {
        **buttons(w, False),
        w["record_id"]: "",
        w["status"]: msg(note, "ok") + msg(text, kind),
        w["loading"]: loading.clear(),
        w["row"]: gr.update(visible=False),
    }


def load_email(w, fn, *args, note=""):
    # Generator: shows the loading steps, then the email + draft + guide (or a message)
    yield {**buttons(w, False), w["status"]: msg(note, "ok")}
    answer = error_answer()
    for kind, value in loading.run_with_steps(fn, loading.WORKBENCH_STEPS, *args):
        if kind == "step":
            yield {w["loading"]: value}
        else:
            answer = value
    yield show_answer(w, answer, note) if answer.get("ok") else show_no_email(w, answer, note)


def wire_workbench(w, tab, department, extra_outputs=()):
    # Connects Edit / Rewrite / Approve / Reject of one workbench.
    # tab = "queue": after a decision the next email loads. tab = "paste": the form clears.
    outputs = list(w.values()) + list(extra_outputs)

    def toggle_edit():
        return {w["edit_box"]: gr.update(visible=True), w["reject_box"]: gr.update(visible=False)}

    def toggle_reject():
        return {w["reject_box"]: gr.update(visible=True), w["edit_box"]: gr.update(visible=False)}

    def rewrite(record_id, instruction, draft):
        if not instruction.strip():
            yield {w["status"]: msg("Please type how the draft should change.")}
            return
        yield {**buttons(w, False), w["status"]: ""}
        answer = error_answer()
        for kind, value in loading.run_with_steps(call_rewrite, loading.WORKBENCH_STEPS[1:2],
                                                  record_id, instruction, draft):
            if kind == "step":
                yield {w["loading"]: value}
            else:
                answer = value
        if answer.get("ok"):  # new draft, the guide stays as it is
            yield {**buttons(w, True), w["loading"]: loading.clear(),
                   w["draft"]: answer.get("draft_reply", draft), w["flags"]: flags_update(answer),
                   w["instruction"]: "", w["edit_box"]: gr.update(visible=False),
                   w["status"]: msg("Draft rewritten. Check it, then Approve or Reject.", "ok")}
        else:
            yield {**buttons(w, True), w["loading"]: loading.clear(),
                   w["status"]: msg(answer.get("message") or FRIENDLY_ERROR, "error")}

    def save(decision, record_id, draft, reason, useful, why, dept):
        yield {**buttons(w, False), w["status"]: msg("Saving your decision ...")}
        answer = call_save(record_id, decision,
                           draft if decision == "approve" else "",   # Approve sends the current draft
                           reason if decision == "reject" else "",   # Reject: optional reason
                           useful or "", why or "")
        if not answer.get("ok"):
            yield {**buttons(w, True), w["status"]: msg(answer.get("message") or FRIENDLY_ERROR, "error")}
            return
        note = f"Saved as {answer.get('status') or decision}."
        if tab == "queue":  # tab 1: the next email loads automatically
            yield from load_email(w, call_queue, dept, note=note)
        else:  # tab 2: clear the form
            cleared = show_no_email(w, {"message": "Paste the next email."}, note)
            yield {**cleared, **{box: "" for box in extra_outputs}}

    def approve(record_id, draft, reason, useful, why, dept):
        yield from save("approve", record_id, draft, reason, useful, why, dept)

    def reject(record_id, draft, reason, useful, why, dept):
        yield from save("reject", record_id, draft, reason, useful, why, dept)

    save_inputs = [w["record_id"], w["draft"], w["reason"], w["guide_useful"], w["guide_why"], department]
    w["edit"].click(toggle_edit, None, outputs)
    w["reject"].click(toggle_reject, None, outputs)
    w["rewrite"].click(rewrite, [w["record_id"], w["instruction"], w["draft"]], outputs)
    w["approve"].click(approve, save_inputs, outputs)
    w["confirm_reject"].click(reject, save_inputs, outputs)


# =====================================================================
# 4. The app: header + 3 tabs
# =====================================================================
def build_app():
    with gr.Blocks(title="Spreekorb Email Workbench") as demo:
        gr.HTML(header_html())

        with gr.Tab("Email queue"):
            with gr.Row(elem_classes="sk-intro"):  # inputs left, how-to panel right (R2-06b step 2d)
                with gr.Column(elem_classes="sk-intro-inputs"):
                    q_dept = gr.Dropdown(DEPARTMENTS, value=DEPARTMENTS[0], label="Department")
                    q_bring = gr.Button("Bring new email", variant="primary")
                with gr.Column(elem_classes="sk-intro-guide"):
                    gr.HTML(ui_style.GUIDE_QUEUE)
            q = build_workbench()

            def bring_new_email(dept):
                yield from load_email(q, call_queue, dept)

            q_bring.click(bring_new_email, q_dept, list(q.values()))
            wire_workbench(q, "queue", q_dept)

        with gr.Tab("Write or paste"):
            with gr.Row(elem_classes="sk-intro"):  # inputs left, how-to panel right (R2-06b step 2d)
                with gr.Column(elem_classes="sk-intro-inputs"):
                    p_dept = gr.Dropdown(DEPARTMENTS, value=DEPARTMENTS[0], label="Department")
                    gr.HTML(msg("Synthetic test emails only. No real personal data, and no names in notes."))  # GDPR before-test item (R2-12)
                with gr.Column(elem_classes="sk-intro-guide"):
                    gr.HTML(ui_style.GUIDE_PASTE)
            with gr.Column(elem_classes="sk-paste-full"):  # Subject, Email text, Get draft: full width (R2-06b step 2f)
                p_subject = gr.Textbox(label="Subject")
                p_body = gr.Textbox(label="Email text", lines=8)
                p_get = gr.Button("Get draft", variant="primary")
            p = build_workbench()

            def get_draft(dept, subject, body):
                if not body.strip():
                    yield {p["status"]: msg("Please paste the email text first.")}
                    return
                yield from load_email(p, call_paste, dept, subject, body)

            p_get.click(get_draft, [p_dept, p_subject, p_body], list(p.values()))
            wire_workbench(p, "paste", p_dept, extra_outputs=[p_subject, p_body])

        with gr.Tab("Business review", elem_classes="business-tab"):
            gr.Markdown("**For business leads only.** Department level numbers, no agent names. "
                        "The report is published to Notion.")
            # Lock: password box + Unlock. The report part below stays hidden until the password is right.
            with gr.Group(visible=True) as r_lock:
                r_password = gr.Textbox(label="Password", type="password")
                r_unlock = gr.Button("Unlock", variant="primary")
                r_lock_msg = gr.HTML()
            with gr.Group(visible=False) as r_content:
                with gr.Row(elem_classes="sk-intro"):  # inputs left, how-to panel right (R2-06b step 2d)
                    with gr.Column(elem_classes="sk-intro-inputs"):
                        r_scope = gr.Dropdown(SCOPES, value="All", label="Scope")
                        r_create = gr.Button("Create report", variant="primary")
                    with gr.Column(elem_classes="sk-intro-guide"):
                        gr.HTML(ui_style.GUIDE_REVIEW)
                r_loading = gr.HTML()
                r_status = gr.HTML()
                r_report = gr.Markdown()
                r_notion = gr.Button("Open in Notion", link_target="_blank", visible=False)

            def unlock(password):
                # right password: hide the lock, show the report part. Wrong: show a message.
                if review_password_ok(password):
                    return {r_lock: gr.update(visible=False), r_content: gr.update(visible=True), r_lock_msg: ""}
                return {r_lock_msg: msg("Wrong password.", "error")}

            r_unlock.click(unlock, r_password, [r_lock, r_content, r_lock_msg])
            r_password.submit(unlock, r_password, [r_lock, r_content, r_lock_msg])  # Enter in the box

            def create_report(scope, password):
                # check the password again on the server: a hidden button alone is no protection
                if not review_password_ok(password):
                    yield {r_status: msg("Wrong password.", "error"), r_report: "",
                           r_notion: gr.update(visible=False)}
                    return
                yield {r_create: gr.update(interactive=False), r_status: "", r_report: "",
                       r_notion: gr.update(visible=False)}
                answer = error_answer()
                for kind, value in loading.run_with_steps(call_review, loading.REVIEW_STEPS, scope):
                    if kind == "step":
                        yield {r_loading: value}
                    else:
                        answer = value
                done = {r_create: gr.update(interactive=True), r_loading: loading.clear()}
                if not answer.get("ok"):
                    yield {**done, r_status: msg(answer.get("message") or FRIENDLY_ERROR, "error")}
                    return
                url = answer.get("notion_url") or ""
                note = "" if url else msg("Notion link not created.")
                yield {**done, r_status: msg(answer.get("title") or "Report created.", "ok") + note,
                       r_report: answer.get("report_markdown", ""),
                       r_notion: gr.update(link=url, visible=bool(url))}

            r_create.click(create_report, [r_scope, r_password],
                           [r_create, r_loading, r_status, r_report, r_notion])
    return demo


def main():
    demo = build_app()
    demo.queue(default_concurrency_limit=10)  # several people at once; each call mostly waits for n8n
    demo.launch(favicon_path=str(site_icons.FAVICON), app_kwargs=site_icons.app_options(),
                server_name="0.0.0.0", server_port=int(os.getenv("PORT", "7860")),
                theme=ui_style.THEME, css=ui_style.CSS)  # Gradio 6: theme and css go in launch()


if __name__ == "__main__":
    main()
