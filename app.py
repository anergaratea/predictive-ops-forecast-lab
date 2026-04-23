from pathlib import Path
import sys

import gradio as gr
import pandas as pd

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from predictive_ops_forecast_lab.pipeline import build_dashboard_tables


def run_dashboard(seed: int, horizon: int):
    history, forecast, anomalies, kpis = build_dashboard_tables(seed=seed, horizon=horizon)
    return pd.DataFrame(history), pd.DataFrame(forecast), pd.DataFrame(anomalies), pd.DataFrame(kpis)


with gr.Blocks(title="Predictive Ops Forecast Lab") as demo:
    gr.Markdown(
        """
        # Predictive Ops Forecast Lab
        Forecast operational signals, detect anomalies and summarize KPI risk.
        """
    )
    seed = gr.Slider(1, 100, value=7, step=1, label="Random seed")
    horizon = gr.Slider(6, 30, value=12, step=1, label="Forecast horizon")
    run_button = gr.Button("Run Forecast Lab", variant="primary")
    history_output = gr.Dataframe(label="Historical series")
    forecast_output = gr.Dataframe(label="Forecast")
    anomalies_output = gr.Dataframe(label="Detected anomalies")
    kpis_output = gr.Dataframe(label="KPIs")
    run_button.click(run_dashboard, inputs=[seed, horizon], outputs=[history_output, forecast_output, anomalies_output, kpis_output])


if __name__ == "__main__":
    demo.launch()
