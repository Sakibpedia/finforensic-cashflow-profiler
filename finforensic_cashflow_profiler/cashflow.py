"""Cash-flow aggregation and concentration profiling."""

from __future__ import annotations

from collections import defaultdict

def analyze(rows, threshold=0.6):
    totals = defaultdict(lambda: [0.0, 0.0])
    for row in rows:
        period = str(row.get("date", ""))[:7] or "unknown"
        amount = float(row.get("amount", 0))
        totals[period][0 if amount >= 0 else 1] += abs(amount)
    profile = [
        {"period": p, "inflow": round(v[0], 2), "outflow": round(v[1], 2),
         "net": round(v[0] - v[1], 2)}
        for p, v in sorted(totals.items())
    ]
    concentrated = [
        p["period"] for p in profile
        if p["inflow"] and max(p["inflow"], p["outflow"]) / (p["inflow"] + p["outflow"]) > threshold
    ]
    return {"summary": f"{len(profile)} periods", "profile": profile,
            "concentrated_periods": concentrated}
