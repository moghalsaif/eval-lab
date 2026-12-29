"""Gapcheck: the screen for this project.  python app.py  then open http://127.0.0.1:8704"""
import json
from functools import lru_cache
from pathlib import Path

from webui import serve
from evallab.graders import code_grade, gold_number
from evallab.stats import bootstrap_ci, mcnemar_p

HERE = Path(__file__).resolve().parent


@lru_cache(None)
def data():
    root = HERE / "data/financebench/results"
    out = {f.stem: {r["financebench_id"]: r for r in map(json.loads, f.open())} for f in sorted(root.glob("*.jsonl"))}
    if not out:
        raise FileNotFoundError(root)
    return out


@lru_cache(None)
def table():
    rows = []
    for name, run in data().items():
        ok = [r["label"] == "Correct Answer" for r in run.values()]
        lo, hi = bootstrap_ci(ok, n=2000)
        rows.append({"run": name, "n": len(ok), "score": sum(ok) / len(ok), "low": lo, "high": hi})
    return sorted(rows, key=lambda r: -r["score"])


def runs(_):
    return {"rows": table()}


def compare(q):
    a, b = data()[q["a"]], data()[q["b"]]
    ids = sorted(a)
    x = [a[i]["label"] == "Correct Answer" for i in ids]
    y = [b[i]["label"] == "Correct Answer" for i in ids]
    return {"gap": (sum(x) - sum(y)) / len(ids), "p": mcnemar_p(x, y), "both": sum(i and j for i, j in zip(x, y)),
            "only_a": sum(i and not j for i, j in zip(x, y)), "only_b": sum(j and not i for i, j in zip(x, y)),
            "neither": sum(not i and not j for i, j in zip(x, y))}


def grade(q):
    if gold_number(q["gold"]) is None:
        return {"gradable": False}
    return {"gradable": True, "passed": code_grade(q["gold"], q["answer"])}


if __name__ == "__main__":
    serve(8704, runs, compare, grade)
