"""Offline replay of recorded observations. No live consensus is simulated."""
from pathlib import Path
import json

source = Path("contract.py").read_text().split("class ")[0]
exec(source.replace("from genlayer import *", ""))
log = json.loads(Path("network.json").read_text())
states = {t["ref"]:t["state"] for t in log["transactions"][1:]}


def rejects(fn, *args):
    try:
        fn(*args)
    except Exception:
        return
    raise AssertionError(args)


for s in states.values():
    reports = s["reports"]
    if len(reports)>=2:
        assert solve(s["race"],[p for report in reports.values() for p in report["edges"]]) == s["result"]
assert states["South"]["result"]["status"]=="REVIEW"
assert states["Reserve"]["result"]["qualified"]==["Ada","Bo"]
assert states["West"]["result"]["status"]=="CONFLICT"
assert len(states["Reserve"]["reports"])==3
from itertools import permutations, combinations
field = list("ABCD")
edges = list(combinations(field, 2))
for mask in range(64):
    pairs = [e for j,e in enumerate(edges) if mask & (1 << j)]
    orders = [p for p in permutations(field) if all(p.index(a)<p.index(b) for a,b in pairs)]
    for k in range(1,4):
        cuts = [set(p[:k]) for p in orders]
        r = solve({"field":field,"cut":k}, pairs)
        assert r["orders"] == len(orders)
        assert set(r["qualified"]) == set.intersection(*cuts)
        assert set(r["contested"]) == set.union(*cuts)-set.intersection(*cuts)
