# loading.py: the loading display, used by all tabs (R2-06b step 3 "Loader", step 3b "Shorter loader").
# One loader block with two sizes: .sk-big (nothing on screen yet) and .sk-small (a slim rail under the
# decision buttons of a workbench that is already open). CSS in ui_style.py picks the size and the place.
# Mechanics: run_with_steps() yields the loader HTML once, then waits for n8n.
# All step timing is CSS: every step carries --s / --e (start / end second) and --c (colour) as inline
# style variables, used as animation-delay. The last step has no end: it pulses until the answer arrives.
# Step 3b: when n8n answers before the script ends, one more HTML lets the open steps tick in a fast
# cascade (FINISH_SECONDS), then the answer shows. Display only: the answer itself is never changed.
# The steps mirror the n8n nodes (n8n/round2/spreekorb_email_workbench.json), see the R2-06b notebooks.
# app.py only calls run_with_steps() and clear(), so it stays the same.
import html
import time
import uuid
from collections import namedtuple
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FutureTimeout

# One step: icon, title, subtitle, seconds (None = the last step: no end, it pulses)
Step = namedtuple("Step", "icon title subtitle seconds")

# --- QUEUE (tab 1, Bring new email and the next email after a decision): about 7.7 s ---
QUEUE_PHASES = [
    ("Intake & sorting", [
        Step("📬", "Picking your email", "Oldest open one, reserved for 30 min", 0.9),
        Step("🏷️", "Sorting the email", "Language, 1 of 4 queues, 5 priority levels", 1.0),
    ]),
    ("Draft", [
        Step("✍️", "Writing the draft", "AI reply in the customer's language", 2.2),
        Step("🚩", "Quality and policy check", "Policy sections, length, sign-off, placeholders", 1.0),
    ]),
    ("How-to guide", [
        Step("🔎", "Finding the procedure", "How-to search, match of 55% or more", 1.3),
        Step("🧭", "Writing your guide", "Steps with checked links only", 1.3),
    ]),
    ("Ready", [
        Step("💾", "Ready for your decision", "Nothing is sent automatically", None),
    ]),
]

# --- PASTE (tab 2, Get draft): the queue steps, but the first one saves the pasted email; own seconds, about 8.7 s ---
PASTE_PHASES = [
    ("Intake & sorting", [
        Step("📝", "Saving your email", "Added to the review queue as a pasted email", 1.2),
        Step("🏷️", "Sorting the email", "Language, 1 of 4 queues, 5 priority levels", 1.1),
    ]),
    ("Draft", [
        Step("✍️", "Writing the draft", "AI reply in the customer's language", 2.5),
        Step("🚩", "Quality and policy check", "Policy sections, length, sign-off, placeholders", 1.1),
    ]),
    ("How-to guide", [
        Step("🔎", "Finding the procedure", "How-to search, match of 55% or more", 1.4),
        Step("🧭", "Writing your guide", "Steps with checked links only", 1.4),
    ]),
    ("Ready", [
        Step("💾", "Ready for your decision", "Nothing is sent automatically", None),
    ]),
]

# --- REWRITE (Edit with AI > Rewrite): about 6.1 s ---
REWRITE_PHASES = [
    ("Rewrite", [
        Step("✍️", "Rewriting the draft", "Following your instruction", 4.2),
        Step("🚩", "Quality check again", "Same rules as the first draft", 1.9),
        Step("📝", "Logging the edit", "Counted in the department review", None),
    ]),
]

# --- REVIEW (tab 3, Create report): about 7.2 s ---
REVIEW_PHASES = [
    ("Data", [
        Step("🗂️", "Collecting emails", "Filtered by scope, department level only", 1.2),
        Step("📈", "Calculating KPIs", "Approval rate, handling time, time saved, guide usefulness", 1.4),
    ]),
    ("Insights", [
        Step("🏷️", "Contact reasons and priority", "From the guides used and AI priority", 1.2),
        Step("💡", "Writing insights", "AI summary from the numbers only", 2.4),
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
FINISH_SECONDS = 0.6  # the fast tick cascade when n8n answers before the script ends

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
    # the big loader's headline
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


def small_title_for(mode, args):
    # the small loader's headline (under the decision buttons): it carries the message
    first = str(args[0]) if args else ""
    if mode == "queue":
        return f"Next email from the {first} queue is loading"
    if mode == "paste":
        return "New draft loading"
    return title_for(mode, args)  # rewrite: "Rewriting your draft"; review and plain: as the big one


def plain_phases(steps):
    # any other function: the steps passed, as plain titles (a string or a Step)
    out = []
    for s in steps or ["Working"]:
        out.append(Step("⏳", s.title if isinstance(s, Step) else str(s), "", STEP_SECONDS))
    out[-1] = out[-1]._replace(seconds=None)  # the last one pulses
    return [("Progress", out)]


def timeline(phases):
    # start and end second of every step, its colour and its number (0, 1, 2, ...)
    # total = the script's length = the start of the last (pulsing) step
    t, i, out = 0.0, 0, []
    for name, steps in phases:
        rows = []
        for s in steps:
            color = "warning" if s.icon in WARNING_ICONS else ROTATION[i % len(ROTATION)]
            end = None if s.seconds is None else round(t + s.seconds, 2)
            rows.append({"step": s, "i": i, "s": round(t, 2), "e": end, "c": color, "done": False})
            t = end if end is not None else t
            i += 1
        out.append((name, rows))
    return out, round(t, 2)


def finish_timeline(phases, elapsed):
    # n8n answered after "elapsed" seconds, before the script ended:
    # steps already done stay done (no animation); the others, the last one too, tick one after
    # the other within FINISH_SECONDS. The caption of the last step stays.
    rows_by_phase, total = timeline(phases)
    rows = [r for _, rs in rows_by_phase for r in rs]
    open_rows = [r for r in rows if r["e"] is None or r["e"] > elapsed]
    for r in rows:
        if r not in open_rows:
            r.update(s=0, e=0, done=True)
    gap = FINISH_SECONDS / max(1, len(open_rows))
    for k, r in enumerate(open_rows):
        r.update(s=round(k * gap, 2), e=round((k + 1) * gap, 2))
    return rows_by_phase, total


def style(r):
    # inline CSS variables of one step: --s start, --e end (none for the pulsing last), --c colour
    vars_ = [f"--s:{r['s']}s", f"--c:{css_var(r['c'])}"]
    if r["e"] is not None:
        vars_.append(f"--e:{r['e']}s")
    return ";".join(vars_)


def cls(base, r, is_last):
    # class list of one step: sk-done = already done (no animation), sk-last = pulses until the answer
    extra = " sk-done" if r["done"] else (" sk-last" if is_last else "")
    return base + extra


def caption(r, keep):
    # "<icon> <title>: <subtitle>…", one per step, visible only while its step runs; "keep" stays
    s = r["step"]
    text = f"{s.icon} {s.title}: {s.subtitle}…" if s.subtitle else f"{s.icon} {s.title}…"
    return f'<span class="{cls("sk-cap", r, keep)}" style="{style(r)}">{html.escape(text)}</span>'


def render(mode, title, phases, small_title=None, elapsed=None):
    # the whole loader: big and small in one block, CSS shows one of them.
    # elapsed = None: the normal script. elapsed = seconds: the finish cascade (n8n was faster).
    e = html.escape
    finish = elapsed is not None
    if finish:
        rows_by_phase, total = finish_timeline(phases, elapsed)
    else:
        rows_by_phase, total = timeline(phases)
    rows = [r for _, rs in rows_by_phase for r in rs]
    last = rows[-1]
    pulse = lambda r: r is last and not finish  # the last step pulses only in the normal script
    run = uuid.uuid4().hex[:10]  # a new id per load, so every load restarts cleanly
    captions = '<div class="sk-caps">' + "".join(caption(r, r is last) for r in rows) + "</div>"
    if finish:  # the bar runs from where it was to full, within the cascade
        f0 = round(min(0.96, 0.96 * elapsed / total), 3) if total else 0
        bar_style = f"--t:{FINISH_SECONDS}s;--f0:{f0}"
    else:
        bar_style = f"--t:{total}s"
    bar = f'<div class="sk-bar" aria-hidden="true"><span class="sk-bar-fill" style="{bar_style}"></span></div>'

    cols = []
    for name, rs in rows_by_phase:
        cards = "".join(
            f'<li class="{cls("sk-step", r, pulse(r))}" style="{style(r)}">'
            f'<span class="sk-ico" aria-hidden="true">{e(r["step"].icon)}</span>'
            f'<span class="sk-txt"><b>{e(r["step"].title)}</b><small>{e(r["step"].subtitle)}</small></span>'
            f'<span class="sk-spin" aria-hidden="true"></span><span class="sk-tick" aria-hidden="true">✓</span></li>'
            for r in rs)
        cols.append(f'<div class="sk-phase"><div class="sk-phase-title">{e(name)}</div><ol>{cards}</ol></div>')
    one = " sk-one" if len(rows_by_phase) == 1 else ""
    foot = FOOT_REVIEW if mode == "review" else FOOT
    big = (f'<div class="sk-big"><div class="sk-head"><span class="sk-orb" aria-hidden="true"></span>'
           f'<div class="sk-head-text"><div class="sk-title">{e(title)}</div>{captions}</div></div>'
           f'{bar}<div class="sk-grid{one}" style="--p:{len(rows_by_phase)}">{"".join(cols)}</div>'
           f'<div class="sk-foot">{e(foot)}</div></div>')

    dots = "".join(
        f'<li class="{cls("sk-dot", r, pulse(r))}" style="{style(r)}" title="{e(r["step"].title)}">'
        f'<span aria-hidden="true">{e(r["step"].icon)}</span></li>'
        for r in rows)
    small = (f'<div class="sk-small"><div class="sk-small-top"><span class="sk-title">{e(small_title or title)}</span>'
             f'<ol class="sk-rail">{dots}</ol></div>{bar}{captions}</div>')

    state = " sk-finish" if finish else ""
    return (f'<div class="sk-loader sk-mode-{mode}{state}" role="status" aria-live="polite" lang="en" '
            f'data-run="{run}">{big}{small}</div>')


def clear():
    # empty display once the answer is there
    return ""


def run_with_steps(fn, steps, *args):
    # Runs fn(*args) in the background (the webhook call).
    # Yields ("step", html) once (the CSS animates the steps) and waits for fn up to the script's length.
    # fn faster than the script: one more ("step", html) with the fast tick cascade, a 0.6 s pause,
    # then ("done", result). fn slower: ("done", result) as soon as it ends. The result is never changed.
    # The mode comes from fn's name; "steps" is used only for an unknown function (plain titles).
    mode = MODES.get(getattr(fn, "__name__", ""), "plain")
    phases = PHASES.get(mode) or plain_phases(steps)
    title, small_title = title_for(mode, args), small_title_for(mode, args)
    _, total = timeline(phases)
    with ThreadPoolExecutor(max_workers=1) as pool:
        start = time.monotonic()
        future = pool.submit(fn, *args)
        yield "step", render(mode, title, phases, small_title)
        try:
            result = future.result(timeout=total)  # n8n faster than the script?
            elapsed = time.monotonic() - start
            if elapsed < total:
                yield "step", render(mode, title, phases, small_title, elapsed=elapsed)
                time.sleep(FINISH_SECONDS)  # let the cascade play (display only)
        except FutureTimeout:
            result = future.result()  # n8n slower: wait, no new yields
    yield "done", result
