# Predictive Ops Forecast Lab

`Predictive Ops Forecast Lab` is an analytics and predictive AI portfolio project focused on operational time-series monitoring.

It combines forecasting, anomaly detection and KPI reporting in a compact, business-friendly workflow that fits industrial, utility and service operations.

## Why this project is interesting

The direction is inspired by current open-source forecasting work such as:

- large-scale forecasting models like [google-research/timesfm](https://github.com/google-research/timesfm)
- forecasting dashboards and analytics demos seen across the Hugging Face ecosystem

Instead of wrapping a model and stopping there, this repo turns predictive analytics into an operational story:

- generate sensor and demand time series
- forecast near-term behavior
- detect anomalies
- measure backtest quality
- summarize KPI shifts for stakeholders

## Features

- Synthetic operational dataset generation
- Rolling-baseline forecasting
- Anomaly detection with dynamic thresholds
- Backtest metrics
- Gradio dashboard for exploration

## Portfolio value

This project demonstrates:

- predictive analytics thinking
- KPI-first engineering
- anomaly monitoring patterns
- the bridge between data science and business operations

## Repository structure

```text
predictive-ops-forecast-lab/
├── app.py
├── requirements.txt
├── src/
│   └── predictive_ops_forecast_lab/
└── tests/
```

## Quickstart

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

## KPIs included

- `mae_backtest`
- `anomaly_rate`
- `capacity_risk_rate`
- `forecast_next_mean`

## Future upgrades

- Plug in TimesFM or another foundation forecasting model
- Add multivariate forecasting
- Add per-asset segmentation and drift alerts
- Export runs to a monitoring backend

## License

MIT
