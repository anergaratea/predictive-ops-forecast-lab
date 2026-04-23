from __future__ import annotations

import numpy as np
import pandas as pd


def generate_series(seed: int = 7, periods: int = 96) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    timestamps = pd.date_range("2026-01-01", periods=periods, freq="H")
    trend = np.linspace(85, 105, periods)
    daily_pattern = 8 * np.sin(np.arange(periods) * 2 * np.pi / 24)
    noise = rng.normal(0, 2.5, periods)
    values = trend + daily_pattern + noise
    anomaly_indices = [25, 57, 72]
    values[anomaly_indices] += np.array([18, -15, 22])
    return pd.DataFrame({"timestamp": timestamps, "load_value": values.round(2)})


def rolling_forecast(history: pd.DataFrame, horizon: int = 12) -> pd.DataFrame:
    baseline = history["load_value"].tail(24).mean()
    slope = history["load_value"].tail(12).mean() - history["load_value"].tail(24).head(12).mean()
    steps = np.arange(1, horizon + 1)
    future_values = baseline + (slope / 12.0) * steps + 2 * np.sin(steps * 2 * np.pi / 24)
    future_index = pd.date_range(history["timestamp"].iloc[-1] + pd.Timedelta(hours=1), periods=horizon, freq="H")
    return pd.DataFrame({"timestamp": future_index, "forecast_value": future_values.round(2)})


def detect_anomalies(history: pd.DataFrame) -> pd.DataFrame:
    rolling_mean = history["load_value"].rolling(window=12, min_periods=6).mean()
    rolling_std = history["load_value"].rolling(window=12, min_periods=6).std().fillna(0.0)
    deviation = (history["load_value"] - rolling_mean).abs()
    threshold = (rolling_std * 2.2).fillna(0.0)
    anomaly_mask = deviation > threshold
    anomalies = history.loc[anomaly_mask, ["timestamp", "load_value"]].copy()
    anomalies["severity"] = np.where(anomalies["load_value"] > history["load_value"].median(), "high_peak", "low_drop")
    return anomalies.reset_index(drop=True)


def backtest_mae(history: pd.DataFrame) -> float:
    train = history.iloc[:-12]
    test = history.iloc[-12:]
    forecast = rolling_forecast(train, horizon=12)
    mae = (forecast["forecast_value"].to_numpy() - test["load_value"].to_numpy())
    return round(float(np.abs(mae).mean()), 4)


def build_kpis(history: pd.DataFrame, forecast: pd.DataFrame, anomalies: pd.DataFrame) -> list[dict]:
    anomaly_rate = round(len(anomalies) / len(history), 4)
    capacity_risk_rate = round(float((forecast["forecast_value"] > 108).mean()), 4)
    forecast_next_mean = round(float(forecast["forecast_value"].mean()), 4)
    return [
        {"metric": "mae_backtest", "value": backtest_mae(history)},
        {"metric": "anomaly_rate", "value": anomaly_rate},
        {"metric": "capacity_risk_rate", "value": capacity_risk_rate},
        {"metric": "forecast_next_mean", "value": forecast_next_mean},
    ]


def build_dashboard_tables(seed: int = 7, horizon: int = 12):
    history = generate_series(seed=seed)
    forecast = rolling_forecast(history, horizon=horizon)
    anomalies = detect_anomalies(history)
    kpis = build_kpis(history, forecast, anomalies)
    return history, forecast, anomalies, kpis
