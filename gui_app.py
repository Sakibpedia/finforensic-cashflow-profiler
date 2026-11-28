"""Desktop GUI launcher for Cashflow Profiler."""

from finforensic_core.gui import launch
from finforensic_cashflow_profiler.cashflow import analyze

if __name__ == "__main__":
    launch("Cashflow Profiler", analyze, db_path="finforensic-cashflow-profiler-cases.db")
