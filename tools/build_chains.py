"""Chained Reasoning pack: 50 multi-turn chains mixing code tracing, arithmetic, logic, context recall and agentic tool calls.

Each chain is a conversation.  The first message gives the context (code, a scenario, a tool list) and the first question; every later
step refers back to earlier answers ("the number you found in step 1") or to details given only at the start, without restating them,
so the model must carry results forward and recall them from the conversation.  An early mistake breaks the rest of the chain.

Every answer is computed by running the code or the arithmetic here, so the key cannot contain hand-made mistakes.

  python tools/build_chains.py          -> benchmarks/chains/core.jsonl  (also called by tools/build_packs.py)
"""
from __future__ import annotations

import json, random
from pathlib import Path

ROOT = Path(__file__).parents[1] / "benchmarks"
TOOLS = ("write_file(path, content), read_file(path), run_tests(path), search_web(query), send_email(to, subject, body), "
         "create_event(title, date, time), get_stock_price(ticker)")
TOOL_NOTE = (f"Available tools: {TOOLS}. When a step asks you to use a tool, reply with only the single tool call, written as "
             "tool_name(arg=\"value\", ...).")
WORDS = ["amber", "basil", "cedar", "delta", "ember", "falcon", "garnet", "harbor", "indigo", "juniper", "kestrel", "lumen", "maple",
         "nectar", "onyx", "pepper", "quartz", "raven", "saffron", "tundra", "umber", "violet", "willow", "xenon", "yarrow", "zephyr"]
NAMES = ["Northgate", "Riverside", "Hillcrest", "Lakeview", "Stonebridge", "Oakfield", "Brightwater", "Fairmont", "Redwood", "Silverpine"]
PEOPLE = ["dana", "omar", "lucia", "kenji", "priya", "marcus", "elena", "tobias", "amara", "felix"]


def run(code, call):
    ns = {}
    exec(code, ns)                     # the pack's own trusted snippets: the answer is whatever the code really returns
    return eval(call, ns)


def num(v):
    return str(int(v)) if float(v).is_integer() else str(v)


def chain(i, title, context, steps):
    return {"id": f"chains-{i:03d}", "title": f"Chained Reasoning {i}: {title}", "category": "Chained Reasoning", "difficulty": "Hard",
            "scoring": "chain", "prompt": context, "steps": steps, "answer": steps[-1]["answer"]}


def step(prompt, answer, scoring="words"):
    return {"prompt": prompt, "answer": answer if isinstance(answer, list) else [answer], "scoring": scoring}


def t_pipeline(rng, i):
    a, b, x, c, d = rng.randint(2, 9), rng.randint(1, 20), rng.randint(3, 25), rng.randint(2, 30), rng.randint(2, 6)
    fname = f"{rng.choice(WORDS)}_result.txt"
    code = f"def transform(x):\n    y = x * {a} + {b}\n    if y % 2 == 0:\n        return y // 2\n    return y - 1\n"
    r1 = run(code, f"transform({x})"); r2 = (r1 + c) * d
    ctx = f"{TOOL_NOTE}\n\nHere is a Python function:\n\n```python\n{code}```"
    return chain(i, "code, arithmetic, tool", ctx, [
        step(f"{ctx}\n\nStep 1: What does transform({x}) return?", num(r1)),
        step(f"Step 2: Add {c} to your previous answer and multiply the total by {d}. What is the result?", num(r2)),
        step(f"Step 3: Save the result from step 2 to a file called {fname}.", f'write_file(path="{fname}", content="{num(r2)}")', "tool"),
    ])


def t_dict_hops(rng, i):
    k1, k2, k3 = rng.sample(WORDS, 3); n, m = rng.randint(3, 40), rng.randint(2, 9)
    code = f'codes = {{"{k1}": "{k2}", "{k2}": "{k3}", "{k3}": {n}}}\n'
    ctx = f"Here is a Python dictionary:\n\n```python\n{code}```"
    return chain(i, "lookups carried forward + recall", ctx, [
        step(f"{ctx}\n\nStep 1: What is codes[\"{k1}\"]?", run(code, f'codes["{k1}"]')),
        step("Step 2: Use the value you just found as a key in codes. What value do you get?", run(code, f'codes[codes["{k1}"]]')),
        step(f"Step 3: Use the value from step 2 as a key. Multiply the number stored there by {m}. What is the result?",
             num(run(code, f'codes[codes[codes["{k1}"]]]') * m)),
        step("Step 4: What was the very first key you looked up?", k1),
    ])


def t_loop(rng, i):
    k, n = rng.randint(2, 5), rng.randint(10, 30)
    code = f"def count(n):\n    total = 0\n    for i in range(1, n + 1):\n        if i % {k} == 0:\n            total += i\n    return total\n"
    r1 = run(code, f"count({n})")
    ctx = f"{TOOL_NOTE}\n\nHere is a Python function:\n\n```python\n{code}```"
    return chain(i, "loop trace, parity, tool", ctx, [
        step(f"{ctx}\n\nStep 1: What does count({n}) return?", num(r1)),
        step("Step 2: Is your answer to step 1 even or odd?", "even" if r1 % 2 == 0 else "odd"),
        step("Step 3: Run the tests in the file tests/test_count_N.py, where N is the number you found in step 1.",
             f'run_tests(path="tests/test_count_{r1}.py")', "tool"),
    ])


def t_warehouse(rng, i):
    w, who = rng.choice(NAMES), rng.choice(PEOPLE)
    s, a = rng.randint(60, 200), rng.randint(5, 40)
    b = rng.randint(5, 40)
    if (s - a + b) % 2:
        b += 1
    r1, r2 = s - a, s - a + b; r3 = r2 // 2
    email = f"{who}@{w.lower()}-logistics.com"
    ctx = (f"{TOOL_NOTE}\n\nThe {w} warehouse starts the week with {s} boxes. Its manager can be reached at {email}. On Monday it ships "
           f"{a} boxes. On Tuesday it receives {b} boxes. On Wednesday it ships half of the boxes it holds.")
    return chain(i, "running total, recall, tool", ctx, [
        step(f"{ctx}\n\nStep 1: How many boxes are left after Monday?", num(r1)),
        step("Step 2: How many boxes does it hold after Tuesday?", num(r2)),
        step("Step 3: How many boxes are left after Wednesday?", num(r3)),
        step("Step 4: Email the warehouse manager. Use the warehouse's name as the subject and the final box count as the body.",
             f'send_email(to="{email}", subject="{w}", body="{r3}")', "tool"),
    ])


def t_bugfix(rng, i):
    while True:                                           # pick values whose buggy and fixed averages are both whole numbers
        vals = [rng.randint(2, 30) for _ in range(3)]
        if sum(vals) % 6 == 0:
            break
    code = ("def average(values):\n    total = 0\n    for v in values:\n        total += v\n    return total / (len(values) - 1)\n")
    buggy = run(code, f"average({vals})"); fixed = sum(vals) / len(vals); diff = buggy - fixed
    date, time = f"2027-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d}", f"{rng.randint(9, 17):02d}:{rng.choice(['00', '30'])}"
    ctx = f"{TOOL_NOTE}\n\nHere is a Python function with a bug:\n\n```python\n{code}```"
    return chain(i, "bug trace, fix, difference, tool", ctx, [
        step(f"{ctx}\n\nStep 1: What does average({vals}) return as written?", num(buggy)),
        step("Step 2: The function divides by the wrong count. What should it return for the same list once fixed?", num(fixed)),
        step("Step 3: What is the difference between the buggy result and the fixed result?", num(diff)),
        step(f"Step 4: Create a calendar event titled \"Fix N\", where N is the difference from step 3, on {date} at {time}.",
             [f'create_event(title="Fix {num(diff)}", date="{date}", time="{time}")',
              f'create_event(title="Fix{num(diff)}", date="{date}", time="{time}")'], "tool"),
    ])


TEMPLATES = [t_pipeline, t_dict_hops, t_loop, t_warehouse, t_bugfix]


def build():
    rng = random.Random(2026)
    rows = []
    for v in range(10):
        for t in TEMPLATES:
            rows.append(t(rng, len(rows) + 1))
    assert len(rows) == 50 and len({json.dumps(r["steps"]) for r in rows}) == 50
    (ROOT / "chains").mkdir(parents=True, exist_ok=True)
    (ROOT / "chains" / "core.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
    return rows


if __name__ == "__main__":
    rows = build()
    print(f"wrote {len(rows)} chains, {sum(len(r['steps']) for r in rows)} steps")
