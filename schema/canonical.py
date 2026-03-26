"""
Canonical data model for the interoperable PV + Wind study.
Three tables: assets, observations_long, events.

This is the shared schema used by both projects (PV and Wind).
All raw datasets get mapped into this format before any modelling.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Asset:
    """One row = one physical asset (PV site, turbine, or climate zone)."""
    asset_id: str            # e.g. "cyprus_pv_site1", "towie_T01"
    technology: str          # "pv" | "wind"
    dataset_id: str          # e.g. "cyprus_pv_v1", "hill_of_towie_v1"
    version: str
    latitude: Optional[float]
    longitude: Optional[float]
    installed_capacity_kw: Optional[float]


@dataclass
class Observation:
    """
    One row = one measurement of one variable at one asset at one time.
    Long format — wide matrices are derived from this, not stored here.
    """
    asset_id: str
    timestamp_utc: str       # ISO 8601
    resolution_sec: int      # e.g. 600 for 10-min SCADA, 3600 for hourly
    variable_name: str       # canonical name, see VARIABLE_REGISTRY below
    value: float
    unit_ucum: str           # UCUM unit string, e.g. "kW", "W/m2", "Cel"
    source_field: str        # original column name in the raw dataset


@dataclass
class Event:
    """One row = one discrete event (anomaly window, alarm, upgrade, fault)."""
    asset_id: str
    timestamp_utc: str
    event_type: str          # "anomaly" | "alarm" | "upgrade" | "fault_window"
    event_code: Optional[str]
    event_label: Optional[str]   # human-readable, e.g. "soiling", "partial_shading"
    stopping_flag: bool          # True if asset was curtailed/stopped during event


VARIABLE_REGISTRY = {
    "active_power_kw":       "kW",
    "reactive_power_kvar":   "kvar",

    "ghi_wm2":               "W/m2",
    "poa_wm2":               "W/m2",
    "dni_wm2":               "W/m2",

    "ambient_temp_c":        "Cel",
    "module_temp_c":         "Cel",
    "nacelle_temp_c":        "Cel",

    "wind_speed_ms":         "m/s",
    "wind_direction_deg":    "deg",

    "humidity_pct":          "%",
    "rain_flag":             "1",       # dimensionless boolean

    "rotor_speed_rpm":       "rpm",
    "pitch_angle_deg":       "deg",
    "generator_speed_rpm":   "rpm",
}
