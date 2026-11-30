# loading.py: the loading display, used by all tabs.
# Today it shows one step text after the other (about 2 s each) until n8n answers.
# Later (R2-06b) an animation can replace the text: change only render() below,
# e.g. return an SVG/CSS swan that carries a basket one step further per step.
# app.py only calls run_with_steps() and clear(), so it stays the same.
import html
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FutureTimeout

# Friendly steps for agents (tab 1 and tab 2)
WORKBENCH_STEPS = [
    "Reading the email",
    "Writing the draft",
    "Finding the right procedure",
    "Checking the links",
]

# Business steps for admins (tab 3)
REVIEW_STEPS = [
    "Collecting department data",
    "Calculating KPIs",
    "Analysing contact reasons",
    "Writing recommendations",
    "Publishing to Notion",
]

STEP_SECONDS = 2  # how long each step is shown


def render(steps, index):
    # HTML for one step. Colours and look come from the CSS classes in ui_style.py.
    # After the last step we stay on it (we never jump back to step 1).
    i = min(index, len(steps) - 1)
    text = html.escape(steps[i])
    return (f'<div class="loading-box" data-step="{i + 1}">{text} ...'
            f'<span class="loading-count">step {i + 1} of {len(steps)}</span></div>')


def clear():
    # empty display once the answer is there
    return ""


def run_with_steps(fn, steps, *args):
    # Runs fn(*args) in the background (the webhook call).
    # Yields ("step", html) every STEP_SECONDS while waiting, then ("done", result) once.
    with ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(fn, *args)
        index = 0
        while True:
            yield "step", render(steps, index)
            try:
                result = future.result(timeout=STEP_SECONDS)
                break
            except FutureTimeout:
                index += 1  # still waiting: show the next step
    yield "done", result
