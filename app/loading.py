# loading.py: the loading display, used by all tabs (R2-06b step 3 "Loader").
# One loader block with two sizes: .sk-big (nothing on screen yet) and .sk-small (a slim rail above
# a workbench that is already open). CSS in ui_style.py picks the size; this file only writes HTML.
# Mechanics: run_with_steps() yields the loader HTML ONCE, then waits for n8n without new yields.
# All step timing is CSS: every step carries --s / --e (start / end second) and --c (colour) as inline
# style variables, used as animation-delay. The last step has no end: it pulses until the answer arrives.
# The steps mirror the n8n nodes (n8n/round2/spreekorb_email_workbench.json), see the R2-06b_loader notebook.
# app.py only calls run_with_steps() and clear(), so it stays the same.
import html
import uuid
from collections import namedtuple
from concurrent.futures import ThreadPoolExecutor

# One step: icon, title, subtitle, seconds (None = the last step: no end, it pulses)
Step = namedtuple("Step", "icon title subtitle seconds")

# --- QUEUE (tab 1, Bring new email and the next email after a decision): about 11 s ---
QUEUE_PHASES = [
    ("Intake & sorting", [
        Step("📬", "Picking the next email", "Oldest open email in your department", 0.8),
        Step("🔒", "Reserving it for you", "Locked for 30 min, no double work", 0.6),
        Step("🌐", "Detecting the language", "German or English reply", 0.7),
        Step("🏷️", "Sorting the queue", "1 of 4 department queues", 0.7),
        Step("⚡", "Ranking the priority", "5 levels, with a short reason", 0.8),
    ]),
    ("Draft", [
        Step("✍️", "Writing the draft", "AI reply in the customer's language", 2.2),
        Step("📜", "Matching the policy", "Which policy sections apply", 0.9),
        Step("🚩", "Quality check", "Length, sign-off, banned phrases, placeholders", 0.8),
    ]),
    ("How-to guide", [
        Step("🔎", "Searching the guides", "Internal how-to knowledge base", 1.2),
        Step("🎯", "Checking relevance", "Only guides with match of 55% or more", 1.0),
        Step("🧭", "Writing your guide", "Steps with checked links only", 1.6),
    ]),
    ("Ready", [
        Step("💾", "Ready for your decision", "Saved. Nothing is sent automatically", None),
    ]),
]

# --- PASTE (tab 2, Get draft): the same, but picking + reserving become one step ---
PASTE_PHASES = [
    ("Intake & sorting", [Step("📝", "Saving your email", "Added to the review queue as a pasted email", 0.8)]
     + QUEUE_PHASES[0][1][2:]),
] + QUEUE_PHASES[1:]

# --- REWRITE (Edit with AI > Rewrite): 3 steps ---
REWRITE_PHASES = [
    ("Rewrite", [
        Step("✍️", "Rewriting the draft", "Following your instruction", 2.5),
        Step("🚩", "Quality check again", "Same rules as the first draft", 1.0),
        Step("📝", "Logging the edit", "Counted in the department review", None),
    ]),
]

# --- REVIEW (tab 3, Create report): about 12 s ---
REVIEW_PHASES = [
    ("Data", [
        Step("🗂️", "Collecting emails", "Review queue, filtered by scope", 1.2),
        Step("🛡️", "Department level only", "No agent names, no customer text sent to AI", 0.8),
    ]),
    ("Numbers", [
        Step("✅", "Status and approval rate", "Approved, edited, rejected, pending", 1.2),
        Step("⏱️", "Handling time and time saved", "Measured and scenario", 1.2),
        Step("🧭", "Guide usefulness", 'Share of "useful" ratings', 0.9),
    ]),
    ("Insights", [
        Step("🏷️", "Contact reasons and priority mix", "From the guides used and AI priority", 1.2),
        Step("💡", "Writing insights", "AI summary from the numbers only", 2.5),
    ]),
    ("Publish", [
        Step("📊", "Drawing the charts", "Status, reasons, priority", 1.0),
        Step("📤", "Publishing to Notion", "One-page report with link", None),
    ]),
]


def flat(phases):
    # all steps of all phases in one list
    return [s for _, steps in phases for s in steps]


# Public lists (app.py uses WORKBENCH_STEPS, WORKBENCH_STEPS[1:2] and REVIEW_STEPS)
WORKBENCH_STEPS = flat(QUEUE_PHASES)
REVIEW_STEPS = flat(REVIEW_PHASES)

STEP_SECONDS = 2  # seconds per step for a plain list of titles (mode "plain")

# Mode by the webhook function's name (NOT by the steps argument)
MODES = {"call_queue": "queue", "call_paste": "paste", "call_rewrite": "rewrite", "call_review": "review"}
PHASES = {"queue": QUEUE_PHASES, "paste": PASTE_PHASES, "rewrite": REWRITE_PHASES, "review": REVIEW_PHASES}

# Step colours: names of colour tokens in ui_style.COLORS (CSS variables --sk-<name>), never hex codes
ROTATION = ["primary", "secondary", "speed", "mint"]
WARNING_ICONS = {"🚩", "🛡️"}

FOOT = "Usually 10 to 15 seconds. Please keep this tab open."
FOOT_REVIEW = "Usually about 15 seconds."


def css_var(token):
    # colour token -> CSS variable defined in ui_style.py (:root --sk-...)
    return f"var(--sk-{token.replace('_', '-')})"


def title_for(mode, args):
    # the loader's headline
    first = str(args[0]) if args else ""
    if mode == "queue":
        return f"Next email from the {first} queue"
    if mode == "paste":
        return "Preparing your pasted email"
    if mode == "rewrite":
        return "Rewriting your draft"
    if mode == "review":
        scope = "all departments" if first in ("", "All") else first
        return f"Creating the {scope} department review"
    return "Working on it"


def plain_phases(steps):
    # any other function: the steps passed, as plain titles (a string or a Step)
    out = []
    for s in steps or ["Working"]:
        out.append(Step("⏳", s.title if isinstance(s, Step) else str(s), "", STEP_SECONDS))
    out[-1] = out[-1]._replace(seconds=None)  # the last one pulses
    return [("Progress", out)]


def timeline(phases):
    # start and end second of every step, its colour and its number (0, 1, 2, ...)
    t, i, out = 0.0, 0, []
    for name, steps in phases:
        rows = []
        for s in steps:
            color = "warning" if s.icon in WARNING_ICONS else ROTATION[i % len(ROTATION)]
            end = None if s.seconds is None else round(t + s.seconds, 2)
            rows.append({"step": s, "i": i, "s": round(t, 2), "e": end, "c": color})
            t = end if end is not None else t
            i += 1
        out.append((name, rows))
    return out, round(t, 2)


def style(r):
    # inline CSS variables of one step: --s start, --e end (none for the last), --c colour
    vars_ = [f"--s:{r['s']}s", f"--c:{css_var(r['c'])}"]
    if r["e"] is not None:
        vars_.append(f"--e:{r['e']}s")
    return ";".join(vars_)


def caption(r):
    # "<icon> <title>: <subtitle>…", one per step, visible only while its step runs
    s = r["step"]
    text = f"{s.icon} {s.title}: {s.subtitle}…" if s.subtitle else f"{s.icon} {s.title}…"
    last = " sk-last" if r["e"] is None else ""
    return f'<span class="sk-cap{last}" style="{style(r)}">{html.escape(text)}</span>'


def render(mode, title, phases):
    # the whole loader: big and small in one block, CSS shows one of them
    e = html.escape
    rows_by_phase, total = timeline(phases)
    rows = [r for _, rs in rows_by_phase for r in rs]
    run = uuid.uuid4().hex[:10]  # a new id per load, so every load restarts cleanly
    captions = '<div class="sk-caps">' + "".join(caption(r) for r in rows) + "</div>"
    bar = (f'<div class="sk-bar" aria-hidden="true"><span class="sk-bar-fill" style="--t:{total}s"></span></div>')

    cols = []
    for name, rs in rows_by_phase:
        cards = "".join(
            f'<li class="sk-step{" sk-last" if r["e"] is None else ""}" style="{style(r)}">'
            f'<span class="sk-ico" aria-hidden="true">{e(r["step"].icon)}</span>'
            f'<span class="sk-txt"><b>{e(r["step"].title)}</b><small>{e(r["step"].subtitle)}</small></span>'
            f'<span class="sk-spin" aria-hidden="true"></span><span class="sk-tick" aria-hidden="true">✓</span></li>'
            for r in rs)
        cols.append(f'<div class="sk-phase"><div class="sk-phase-title">{e(name)}</div><ol>{cards}</ol></div>')
    one = " sk-one" if len(rows_by_phase) == 1 else ""
    foot = FOOT_REVIEW if mode == "review" else FOOT
    big = (f'<div class="sk-big"><div class="sk-head"><span class="sk-orb" aria-hidden="true"></span>'
           f'<div class="sk-head-text"><div class="sk-title">{e(title)}</div>{captions}</div></div>'
           f'{bar}<div class="sk-grid{one}">{"".join(cols)}</div>'
           f'<div class="sk-foot">{e(foot)}</div></div>')

    dots = "".join(
        f'<li class="sk-dot{" sk-last" if r["e"] is None else ""}" style="{style(r)}" title="{e(r["step"].title)}">'
        f'<span aria-hidden="true">{e(r["step"].icon)}</span></li>'
        for r in rows)
    small = (f'<div class="sk-small"><div class="sk-small-top"><span class="sk-title">{e(title)}</span>'
             f'<ol class="sk-rail">{dots}</ol></div>{bar}{captions}</div>')

    return (f'<div class="sk-loader sk-mode-{mode}" role="status" aria-live="polite" lang="en" '
            f'data-run="{run}">{big}{small}</div>')


def clear():
    # empty display once the answer is there
    return ""


def run_with_steps(fn, steps, *args):
    # Runs fn(*args) in the background (the webhook call).
    # Yields ("step", html) ONCE (the CSS animates the steps), waits for fn, then ("done", result) once.
    # The mode comes from fn's name; "steps" is used only for an unknown function (plain titles).
    mode = MODES.get(getattr(fn, "__name__", ""), "plain")
    phases = PHASES.get(mode) or plain_phases(steps)
    with ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(fn, *args)
        yield "step", render(mode, title_for(mode, args), phases)
        result = future.result()  # wait for n8n, no new yields
    yield "done", result
