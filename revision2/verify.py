"""Check the saved continuation table without fitting any classifier."""
import csv
from pathlib import Path
from collections import defaultdict


def ap(pairs):
    groups = defaultdict(list)
    for score, outcome in pairs:
        groups[float(score)].append(int(outcome))
    hits = count = area = 0
    for score in sorted(groups, reverse=True):
        n = sum(groups[score])
        hits += n
        count += len(groups[score])
        area += n * hits / count
    return area / hits if 0 < hits < count else None


def check(path):
    with path.open() as f:
        rows = list(csv.DictReader(f))
    assert [int(r["id"]) for r in rows] == list(range(200))
    assert all(r["split"] == "train" and not r["forest"] for r in rows[:120])
    test = rows[120:]
    assert all(r["split"] == "test" and 0 <= float(r["forest"]) <= 1 for r in test)
    assert all((float(r["held"]) > 0) == bool(int(r["y_hold"])) for r in rows)
    assert len({(r["speed"], r["step_deg"]) for r in rows}) == 200
    labels = ["y_hold", "y_trim", "y_add"]
    assert all(r[k] in {"0","1"} for k in labels for r in test)
    print("discordant", sum(len({r[k] for k in labels}) > 1 for r in test))
    for keys in [[k] for k in labels] + [labels]:
        print(keys, [ap((r[s], r[k]) for r in test for k in keys)
                     for s in ("angle", "linear", "held", "forest")])


if __name__ == "__main__":
    check(Path(__file__).with_name("continuations.csv"))
