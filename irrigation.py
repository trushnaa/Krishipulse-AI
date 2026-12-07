"""
Irrigation advisory engine — pure water-balance rules, no ML.
Inputs: soil moisture (sensor or RF-downscaled), NASA POWER temp/solar/RH, rainfall.
Output: AdvisoryResponse shape.

ET₀ formula: Hargreaves (1985) — needs only Tmax, Tmin, solar radiation.
Rain-delay gate: if rainfall > threshold in last 24-48h, suppress "irrigate" signal.
"""
from datetime import datetime
import math
from typing import Optional

from app.integrations.nasa_power import fetch_recent_weather, latest_value, sum_recent
from app.integrations.imd_bulletin import fetch_7day_forecast, forecast_summary

# ── Hargreaves ET₀ ────────────────────────────────────────────────────────────

def hargreaves_et0(tmax: float, tmin: float, tmean: float, solar_mj: float) -> float:
    """
    Hargreaves ET₀ (mm/day).
    solar_mj: incoming solar radiation (MJ/m²/day)
    All temperatures in °C.
    """
    # λ = latent heat of vaporisation ≈ 2.45 MJ/kg
    Ra = solar_mj  # simplification: Ra ≈ actual solar radiation for this engine
    et0 = 0.0023 * (tmean + 17.8) * math.sqrt(max(tmax - tmin, 0)) * Ra / 2.45
    return max(et0, 0)


# ── Confidence tier → source mapping ──────────────────────────────────────────

def _confidence_tier(soil_source: str, dist_m: Optional[float]) -> int:
    """
    Tier 1: physical sensor on-site (dist ≤ 100m)
    Tier 2: RF-downscaled, node within ~1km
    Tier 3: RF-downscaled, node 1-5km away, same soil/climate zone
    Tier 4: no nearby node / satellite only / fallback
    """
    if soil_source == "sensor" and (dist_m is None or dist_m <= 100):
        return 1
    if soil_source == "downscaled" and dist_m is not None and dist_m <= 1000:
        return 2
    if soil_source == "downscaled" and dist_m is not None and dist_m <= 5000:
        return 3
    return 4


# ── ACT horizon ───────────────────────────────────────────────────────────────

async def compute_irrigation_act(
    lat: float,
    lon: float,
    soil_moisture_vwc: Optional[float] = None,
    soil_source: str = "fallback",
    dist_m: Optional[float] = None,
    crop_type: str = "rice",
) -> dict:
    """
    Compute the ACT-horizon irrigation advisory (today / 0-48h).
    Returns dict matching AdvisoryResponse fields.
    """
    # Field capacity and wilting point by soil/crop (simplified)
    FC = {"rice": 0.35, "wheat": 0.30, "sugarcane": 0.38, "cotton": 0.28, "soybean": 0.30}
    WP = {"rice": 0.15, "wheat": 0.12, "sugarcane": 0.18, "cotton": 0.10, "soybean": 0.12}
    THRESHOLD = {"rice": 0.55, "wheat": 0.50, "sugarcane": 0.55, "cotton": 0.45, "soybean": 0.50}

    fc = FC.get(crop_type, 0.32)
    wp = WP.get(crop_type, 0.13)
    threshold_frac = THRESHOLD.get(crop_type, 0.50)  # irrigate below this fraction of AWC

    power_data = await fetch_recent_weather(lat, lon, days_back=7)

    tmax = latest_value(power_data, "T2M_MAX") or 32.0
    tmin = latest_value(power_data, "T2M_MIN") or 22.0
    tmean = latest_value(power_data, "T2M") or 27.0
    solar = latest_value(power_data, "ALLSKY_SFC_SW_DWN") or 15.0
    recent_rain_mm = sum_recent(power_data, "PRECTOTCORR", days=2)

    et0 = hargreaves_et0(tmax, tmin, tmean, solar)

    # Rain-delay gate: if >10mm in last 48h, soil likely recharged — don't irrigate
    rain_delay = recent_rain_mm > 10.0

    # Soil moisture decision
    if soil_moisture_vwc is not None:
        awc = fc - wp
        depletion_frac = max(0, (fc - soil_moisture_vwc) / awc) if awc > 0 else 0
        irrigate = depletion_frac > (1 - threshold_frac) and not rain_delay
    else:
        # No soil moisture — use ET₀ heuristic: irrigate if ET₀ > 5mm and no recent rain
        irrigate = et0 > 5.0 and not rain_delay

    tier = _confidence_tier(soil_source, dist_m)

    if rain_delay:
        status = "no_irrigation_needed"
        lang_key = f"irrigation.act.tier{tier}.rain_received"
    elif irrigate:
        status = "irrigate_now"
        lang_key = f"irrigation.act.tier{tier}.needs_water"
    else:
        status = "no_irrigation_needed"
        lang_key = f"irrigation.act.tier{tier}.adequate"

    return {
        "advisory_type": "irrigation",
        "status": status,
        "horizon": "act",
        "confidence_tier": tier,
        "forecast_probability": None,
        "source": soil_source,
        "distance_to_nearest_node_m": dist_m,
        "language_key": lang_key,
        "why_key": f"why.irrigation.et0_{round(et0, 1)}_rain_{round(recent_rain_mm, 1)}",
        "last_updated": datetime.utcnow().isoformat() + "Z",
    }


# ── PLAN horizon ──────────────────────────────────────────────────────────────

async def compute_irrigation_plan(lat: float, lon: float, crop_type: str = "rice") -> dict:
    """
    Compute the PLAN-horizon irrigation advisory (7-14 day outlook).
    Uses forecast data — NEVER uses imperative language (enforced via language key namespace).
    forecast_probability is populated here; confidence_tier still applies for data quality.
    """
    forecast = await fetch_7day_forecast(lat, lon)
    summary = forecast_summary(forecast, window_days=7)

    total_rain = summary["total_precip_mm"]
    dry_days = summary["dry_days"]
    rain_prob = summary["max_precip_prob"] / 100.0  # 0-1

    # Plan status: probabilistic — never imperative
    if dry_days >= 5:
        status = "dry_spell_likely"
        lang_key = "irrigation.plan.tier3.dry_spell_likely"
        probability = max(0.0, 1 - rain_prob)
    elif total_rain > 40:
        status = "rain_expected"
        lang_key = "irrigation.plan.tier3.rain_expected"
        probability = rain_prob
    else:
        status = "normal_outlook"
        lang_key = "irrigation.plan.tier3.normal"
        probability = 0.5

    return {
        "advisory_type": "irrigation",
        "status": status,
        "horizon": "plan",
        "confidence_tier": 3,  # Forecast is always tier 3+ — never tier 1/2 certainty
        "forecast_probability": round(probability, 2),
        "source": "forecast",
        "distance_to_nearest_node_m": None,
        "language_key": lang_key,
        "why_key": "why.irrigation.plan.7day_outlook",
        "last_updated": datetime.utcnow().isoformat() + "Z",
    }
