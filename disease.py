"""
Disease risk advisory engine — 3-stage.
Stage 1: LWD RF model (leaf wetness duration hours/day) — model loaded at startup.
Stage 2: Yoshino temperature threshold rules (no ML).
Stage 3: Crowdsourced symptom reports within 5km / 7 days → tier bump.

NOTE: Stage 1 RF uses the loaded model if available, falls back to NASA POWER
      RH/temp heuristic if the model isn't trained yet (demo mode).
"""
from datetime import datetime, timedelta
from typing import Optional
import math

from app.integrations.nasa_power import fetch_recent_weather, latest_value
from app.integrations.imd_bulletin import fetch_7day_forecast, forecast_summary

# Yoshino et al. (1978) thresholds for blast risk (rice blast / Pyricularia oryzae)
# Temp range 20-30°C + LWD > 10h = high risk
YOSHINO_TEMP_LOW = 20.0
YOSHINO_TEMP_HIGH = 30.0
YOSHINO_LWD_THRESHOLD_H = 10.0   # hours leaf wetness per day for Stage 2 risk
YOSHINO_HIGH_RISK_THRESHOLD_H = 16.0  # hours for high risk


def _rh_to_lwd_hours(rh: float, temp: float) -> float:
    """
    Heuristic LWD estimate from RH and temperature (used when Stage 1 model unavailable).
    Based on Thompson (1981): if RH > 90%, assume ~2-3h wetness per hour of high RH.
    """
    if rh >= 90 and YOSHINO_TEMP_LOW <= temp <= YOSHINO_TEMP_HIGH:
        return min((rh - 85) * 0.8, 18.0)
    if rh >= 80:
        return min((rh - 75) * 0.4, 10.0)
    return 0.0


def _stage1_lwd(lwd_sensor: Optional[float], power_data: dict, lwd_model=None) -> tuple[float, str]:
    """
    Returns (lwd_hours, source_label).
    Priority: sensor > RF model > NASA POWER heuristic.
    """
    if lwd_sensor is not None:
        return lwd_sensor, "sensor"
    rh = latest_value(power_data, "RH2M") or 70.0
    temp = latest_value(power_data, "T2M") or 25.0
    if lwd_model is not None:
        try:
            import numpy as np
            dew_depression = temp - (temp - ((100 - rh) / 5))
            features = np.array([[rh, temp, dew_depression, 2.0]])  # wind default 2 m/s
            lwd = float(lwd_model.predict(features)[0])
            return max(lwd, 0), "downscaled"
        except Exception:
            pass
    return _rh_to_lwd_hours(rh, temp), "fallback"


def _stage2_yoshino(lwd_hours: float, temp: float) -> str:
    """Yoshino stage-based risk classification (rules, no ML)."""
    if not (YOSHINO_TEMP_LOW <= temp <= YOSHINO_TEMP_HIGH):
        return "low"
    if lwd_hours >= YOSHINO_HIGH_RISK_THRESHOLD_H:
        return "high"
    if lwd_hours >= YOSHINO_LWD_THRESHOLD_H:
        return "moderate"
    return "low"


def _stage3_crowdsource_bump(base_risk: str, nearby_reports: int) -> str:
    """
    Stage 3: bump risk tier up if there are confirmed reports within 5km/7 days.
    Follows CROPSAP precedent: human-reviewed reports trigger the bump.
    """
    if nearby_reports >= 3:
        if base_risk == "low":
            return "moderate"
        if base_risk == "moderate":
            return "high"
    elif nearby_reports >= 1:
        if base_risk == "low":
            return "moderate"
    return base_risk


def _confidence_tier(lwd_source: str, dist_m: Optional[float]) -> int:
    if lwd_source == "sensor" and (dist_m is None or dist_m <= 100):
        return 1
    if lwd_source == "downscaled" and dist_m is not None and dist_m <= 1000:
        return 2
    if lwd_source == "downscaled":
        return 3
    return 4


async def compute_disease_act(
    lat: float,
    lon: float,
    lwd_sensor: Optional[float] = None,
    lwd_source: str = "fallback",
    dist_m: Optional[float] = None,
    nearby_reports: int = 0,
    lwd_model=None,
) -> dict:
    """ACT-horizon disease risk advisory."""
    power_data = await fetch_recent_weather(lat, lon, days_back=3)
    temp = latest_value(power_data, "T2M") or 25.0

    lwd_hours, actual_source = _stage1_lwd(lwd_sensor, power_data, lwd_model)
    base_risk = _stage2_yoshino(lwd_hours, temp)
    final_risk = _stage3_crowdsource_bump(base_risk, nearby_reports)

    status_map = {"low": "low_risk", "moderate": "moderate_risk", "high": "high_risk"}
    status = status_map[final_risk]

    tier = _confidence_tier(actual_source, dist_m)
    lang_key = f"disease.act.tier{tier}.{final_risk}"

    return {
        "advisory_type": "disease",
        "status": status,
        "horizon": "act",
        "confidence_tier": tier,
        "forecast_probability": None,
        "source": actual_source,
        "distance_to_nearest_node_m": dist_m,
        "language_key": lang_key,
        "why_key": f"why.disease.lwd_{round(lwd_hours, 1)}h_reports_{nearby_reports}",
        "last_updated": datetime.utcnow().isoformat() + "Z",
    }


async def compute_disease_plan(lat: float, lon: float) -> dict:
    """PLAN-horizon disease risk (7-day forecast — probabilistic language only)."""
    forecast = await fetch_7day_forecast(lat, lon)
    summary = forecast_summary(forecast, window_days=7)

    rain_days = summary["rain_days"]
    max_prob = summary["max_precip_prob"] / 100.0

    if rain_days >= 4:
        status = "high_risk"
        lang_key = "disease.plan.tier3.conditions_favourable"
        prob = max_prob
    elif rain_days >= 2:
        status = "moderate_risk"
        lang_key = "disease.plan.tier3.watch_conditions"
        prob = max_prob * 0.7
    else:
        status = "low_risk"
        lang_key = "disease.plan.tier3.low_risk_outlook"
        prob = max_prob * 0.3

    return {
        "advisory_type": "disease",
        "status": status,
        "horizon": "plan",
        "confidence_tier": 3,
        "forecast_probability": round(prob, 2),
        "source": "forecast",
        "distance_to_nearest_node_m": None,
        "language_key": lang_key,
        "why_key": "why.disease.plan.7day_outlook",
        "last_updated": datetime.utcnow().isoformat() + "Z",
    }
