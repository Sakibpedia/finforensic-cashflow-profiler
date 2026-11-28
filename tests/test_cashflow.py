from finforensic_cashflow_profiler.cashflow import analyze

def test_period_totals():
    rows = [{"date": "2026-01-01", "amount": 100}, {"date": "2026-01-02", "amount": -40}]
    p = analyze(rows)["profile"][0]
    assert (p["inflow"], p["outflow"], p["net"]) == (100.0, 40.0, 60.0)

def test_empty():
    assert analyze([])["profile"] == []
