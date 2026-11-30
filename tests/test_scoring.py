"""Scoring rules of Benchmark Atlas.  Run: python tests/test_scoring.py  (or pytest)."""
import json, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["BENCHMARK_REPOSITORY_URL"] = ""
import server  # noqa: E402

ITEMS = {json.loads(l)["id"]: json.loads(l) for p in (ROOT / "benchmarks").glob("*/core.jsonl") for l in p.read_text(encoding="utf-8").splitlines() if l}
S = lambda i, r: server.score_item(ITEMS[i], r)

CASES = [
    # extra or missing words the question already implies
    ("civics-003", "Legislative", 100), ("civics-003", "the Legislative Branch.", 100), ("civics-003", "Congress", 100), ("civics-003", "Executive", 0),
    ("geography-020", "Amazon", 100),
    # numbers, ordinals, spellings
    ("civics-020", "13th Amendment", 100), ("civics-022", "26th", 100), ("civics-010", "six years", 100), ("science-008", "H₂O", 100),
    ("reasoning-014", "$79.20", 100), ("reasoning-023", "1,461 days", 100),
    # acronyms, but not an echo of the question
    ("computing-032", "IaaS", 100), ("computing-002", "RAM", 0), ("computing-002", "Random Access Memory", 100), ("computing-002", "Random", 33),
    # symbols
    ("computing-026", "{", 100),
    # choice questions: the right option scores, naming other options or echoing the question does not
    ("logic-009", "No", 100), ("logic-009", "No, it did not rain", 100), ("logic-009", "Yes or no", 0), ("logic-012", "carrot (a vegetable)", 100),
    ("logic-012", "banana", 0), ("logic-010", "The shortest is Ann.", 100), ("logic-010", "Mary, Sue, Ann", 0), ("logic-044", "Amy and Ben", 0),
    ("mathematics-025", "The median is 5", 100), ("mathematics-025", "1, 3, 5, 7, 9", 0),
    # tool calls: exact tool name, then points per argument; positional calls mapped by the tool's signature
    ("agentic-001", 'get_weather(city="Paris")', 100), ("agentic-001", 'search_web(query="weather in Paris")', 0),
    ("agentic-020", 'convert_currency(amount=250, from_currency="USD", to_currency="GBP")', 67),
    ("agentic-021", 'convert_currency(100, "GBP", "JPY")', 100), ("agentic-050", "calculator(987/21)", 100),
    ("agentic-037", "convert_currency(amount=1,000, from_currency='EUR', to_currency='CHF')", 100),
]


def test_cases():
    bad = [(i, r, e, S(i, r)) for i, r, e in CASES if S(i, r) != e]
    assert not bad, bad


def test_every_answer_scores_itself():
    bad = [i for i, x in ITEMS.items() if max(server.score_item({**x, "answer": [a]}, a) for a in x["answer"]) < 100]
    assert not bad, bad


def test_packs():
    assert len(ITEMS) == 500 and len({x["prompt"] for x in ITEMS.values()}) == 500


if __name__ == "__main__":
    for t in (test_cases, test_every_answer_scores_itself, test_packs):
        t(); print("ok", t.__name__)
