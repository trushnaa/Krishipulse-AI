"""
Extreme weather alert engine — pure rules.
Always returns horizon="alert" when active, horizon="act" (conditions_normal) otherwise.
Inputs: BME280 pressure trend + IMD bulletin / nowcast.
"""
from datetime import datetime
from typing import Optional


# Pressure drop thresholds (hPa/hour trend)
PRESSURE_RAPID_FALL = -2.0     # hPa/h — heavy rain / thunderstorm watch
PRESSURE_VERY_RAPID_FALL = -4.0  # hPa/h — severe weather alert

# IMD warning levels (from bulletin parsing)
IMD_WARNING_LEVELS = {
    "red": "alert_active",
    "orange": "watch_active",
    "yellow": "monitor",
    "green": None,
}

ACTION_TABLES = {
    "alert_active": [
        "secure_stored_grain",
        "shelter_livestock",
        "avoid_field_work",
        "move_equipment_indoors",
        "check_drainage",
    ],
    "watch_active": [
        "monitor_conditions",
        "prepare_grain_storage",
        "check_crop_supports",
    ],
}


def compute_extreme_weather(
    pressure_trend_hpa_per_hour: Optional[float] = None,
    imd_warning_level: str = "green",
    imd_district_match: bool = True,
) -> dict:
    """
    Compute extreme weather advisory from pressure trend + IMD warning level.
    This engine is purely rule-based — no ML.
    The ALERT horizon fires when a significant risk is detected; otherwise returns ACT with conditions_normal.
    """
    status = "conditions_normal"
    horizon = "act"
    tier = 2  # Default: no on-site pressure sensor configured
    lang_key = "extreme_weather.act.tier2.conditions_normal"
    actions = []

    # IMD bulletin takes priority if available and district-matched
    if imd_district_match and imd_warning_level in ("red", "orange"):
        horizon = "alert"
        status = IMD_WARNING_LEVELS[imd_warning_level]
        lang_key = f"extreme_weather.alert.tier2.{status}"
        actions = ACTION_TABLES.get(status, [])

    # BME280 pressure trend (sensor on-site = tier 1)
    elif pressure_trend_hpa_per_hour is not None:
        tier = 1  # sensor data present
        if pressure_trend_hpa_per_hour <= PRESSURE_VERY_RAPID_FALL:
            horizon = "alert"
            status = "alert_active"
            lang_key = "extreme_weather.alert.tier1.pressure_very_rapid_fall"
            actions = ACTION_TABLES["alert_active"]
        elif pressure_trend_hpa_per_hour <= PRESSURE_RAPID_FALL:
            horizon = "alert"
            status = "watch_active"
            lang_key = "extreme_weather.alert.tier1.pressure_rapid_fall"
            actions = ACTION_TABLES["watch_active"]

    elif imd_warning_level == "yellow" and imd_district_match:
        status = "watch_active"
        horizon = "alert"
        lang_key = "extreme_weather.alert.tier2.watch_active"
        actions = ACTION_TABLES["watch_active"]

    return {
        "advisory_type": "extreme_weather",
        "status": status,
        "horizon": horizon,
        "confidence_tier": tier,
        "forecast_probability": None,
        "source": "sensor" if pressure_trend_hpa_per_hour is not None else "fallback",
        "distance_to_nearest_node_m": None,
        "language_key": lang_key,
        "why_key": f"why.extreme_weather.pressure_trend_{pressure_trend_hpa_per_hour}_imd_{imd_warning_level}",
        "action_items": actions,
        "last_updated": datetime.utcnow().isoformat() + "Z",
    }
