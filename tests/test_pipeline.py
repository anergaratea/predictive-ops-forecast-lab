from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from predictive_ops_forecast_lab.pipeline import build_dashboard_tables


def test_dashboard_returns_forecast_rows():
    _, forecast, anomalies, kpis = build_dashboard_tables(seed=7, horizon=10)
    assert len(forecast) == 10
    assert len(anomalies) >= 1
    assert any(item["metric"] == "mae_backtest" for item in kpis)
