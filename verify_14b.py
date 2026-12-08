"""Recompute the report's theorem-paired 14B comparison from the audit."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import random


DATA = Path(__file__).resolve().parent / "rango-supplement/larger-model"


def read(path):
    return json.loads((DATA / path).read_text(encoding="utf-8"))


def main():
    cases = read("cases.json")["cases"]
    audit = read("verification/analysis.json")
    summary = read("summary.json")["aggregate"]
    assert audit["complete_and_all_successes_independently_verified"]
    outcomes = {
        (row["case_id"], row["strategy"]): int(row["independently_verified"])
        for row in audit["per_run_audit"]
    }
    by_theorem = defaultdict(list)
    for row in cases:
        case = row["case_id"]
        by_theorem[row["task_id"]].append(outcomes[case, "memory"] - outcomes[case, "baseline"])
    assert len(by_theorem) == 50 and {len(v) for v in by_theorem.values()} == {2}
    totals = [sum(v) for v in by_theorem.values()]
    observed = sum(totals)
    rng = random.Random(587)
    draws = sorted(sum(rng.choices(totals, k=len(totals))) for _ in range(10000))
    ci = [draws[249], draws[9749]]
    assert observed == summary["difference_pp"] and ci == summary["paired_95_pp"]

    nonzero = [value for value in totals if value]
    null = [sum(value * sign for value, sign in zip(nonzero, signs))
            for signs in product((-1, 1), repeat=len(nonzero))]
    tail = Fraction(sum(abs(x) >= abs(observed) for x in null), len(null))
    print(f"Memory minus Baseline: {observed:+d} percentage points")
    print(f"Paired bootstrap 95% interval: [{ci[0]:+d}, {ci[1]:+d}] percentage points")
    print(f"Exact two-sided paired permutation p-value: {float(tail):.6f} ({tail})")


if __name__ == "__main__":
    main()
