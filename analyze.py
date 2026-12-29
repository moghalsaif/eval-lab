import json
from pathlib import Path
from evallab.graders import code_grade, gold_number
from evallab.stats import bootstrap_ci, kappa, mcnemar_p

RES = Path("data/financebench/results")
runs = {f.stem: {r["financebench_id"]: r for r in map(json.loads, f.open())} for f in sorted(RES.glob("*.jsonl"))}
ids = sorted(next(iter(runs.values())))
assert all(sorted(r) == ids for r in runs.values())
correct = {n: [r[i]["label"] == "Correct Answer" for i in ids] for n, r in runs.items()}

table = ["| Run | Correct | 95% interval | Refused |", "|---|---|---|---|"]
for n in sorted(runs, key=lambda n: -sum(correct[n])):
    lo, hi = bootstrap_ci(correct[n])
    refused = sum(r["label"] == "Refusal" for r in runs[n].values())
    table.append(f"| {n} | {sum(correct[n])/len(ids):.1%} | {lo:.1%} to {hi:.1%} | {refused} |")

pairs = [("gpt-4-1106-preview_oracle", "gpt-4_oracle"), ("gpt-4-1106-preview_singleStore", "llama2_singleStore"),
         ("gpt-4-1106-preview_inContext_reverse", "claude-2_inContext_reverse")]
compare = ["| A vs B | Gap | p (exact McNemar) |", "|---|---|---|"]
for a, b in pairs:
    gap = (sum(correct[a]) - sum(correct[b])) / len(ids)
    compare.append(f"| {a} vs {b} | {gap:+.1%} | {mcnemar_p(correct[a], correct[b]):.3f} |")

human, code = [], []
for n, r in runs.items():
    for i in ids:
        if gold_number(r[i]["gold_answer"]) is not None:
            human.append(r[i]["label"] == "Correct Answer")
            code.append(code_grade(r[i]["gold_answer"], r[i]["model_answer"]))
grader = {"answers": len(human), "agreement": sum(h == c for h, c in zip(human, code)) / len(human),
          "kappa": kappa(human, code),
          "code_passed_human_failed": sum(c and not h for h, c in zip(human, code)),
          "code_failed_human_passed": sum(h and not c for h, c in zip(human, code))}
out = "\n".join(table) + "\n\n" + "\n".join(compare) + "\n\n" + json.dumps(grader, indent=2)
Path("results/report.md").write_text(out + "\n")
print(len(ids), len(runs)); print(out)
