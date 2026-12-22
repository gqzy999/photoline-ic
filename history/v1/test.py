"""Replay finalized observations without a VM, network or signing key."""
import json
from pathlib import Path

source = Path("contract.py").read_text().split("class ")[0]
exec(source.replace("from genlayer import *", ""))
records = json.loads(Path("network.json").read_text())["transactions"][1:]


def rejects(fn, *args):
    try:
        fn(*args)
    except Exception:
        return
    raise AssertionError(args)


for tx in records:
    record = tx["state"]
    data = record["input"]
    prepare(data)
    observed = record["snapshot"] if "snapshot" in record else normalize(data, record["rows"])
    assert solve(data, observed) == record["result"]
    print(tx["ref"], record["result"]["status"])

from itertools import permutations, combinations
assert [x["state"]["result"]["status"] for x in records] == ["REVIEW","DECIDED","CONFLICT"]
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
rejects(normalize, records[0]["state"]["input"], [["Ada","Cy"],["Ada","Cy"]])
