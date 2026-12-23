"""Board survey: a photo-derived inventory (CSV) -> report. It does NOT trace nets."""
import csv
import sys

TITLES = {"on-card": "On the card", "mod": "The mod", "buy": "Buy list"}


def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["confidence"] = float(r["confidence"])
        if not r["evidence"] or not 0 <= r["confidence"] <= 1:
            raise ValueError(f"bad row: {r['item']}")
    return rows


def report(rows):
    out = ["# Board survey", "", "Photo inventory only. No nets traced; not enough to fabricate a board."]
    for group, title in TITLES.items():
        out += ["", f"## {title}", "", "| Item | Qty | Status | Evidence |", "|---|---|---|---|"]
        for r in (r for r in rows if r["group"] == group):
            status = "needs review" if r["confidence"] < 0.8 else "ok"  # same cut-off as provenance.py
            out.append(f"| {r['item']} | {r['qty'] or '?'} | {status} | {r['evidence']} |")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    print(report(load(sys.argv[1])), end="")
