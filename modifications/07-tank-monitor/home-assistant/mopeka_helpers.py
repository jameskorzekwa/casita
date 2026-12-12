"""Reproducible UI-template helper definitions (no credentials or deployment).

The four old public entity IDs are a compatibility contract with the e-ink
firmware and home HA mirror. They now belong to template helpers, not ESPHome.
Tank geometry remains an estimate; physical calibration was explicitly deferred.
"""

import json

EMPTY_MM = 38
FULL_MM = 254
CAPACITY_LB = 20
UNITS = {"mm": 1, "cm": 10, "m": 1000, "in": 25.4, "ft": 304.8}


def definitions():
    """Return helper flow fields and the intended existing entity ID."""
    result = []
    for tank in (1, 2):
        source = f"sensor.outside_propane_tank_{tank}_tank_level"
        quality = f"sensor.outside_propane_tank_{tank}_reading_quality"
        level = f"sensor.casita_tank_monitor_propane_{tank}"
        factors = json.dumps(UNITS)
        availability = (
            f"{{{{ is_number(states('{source}')) "
            f"and states('{source}') | float(0) >= 0 "
            f"and state_attr('{source}', 'unit_of_measurement') in {factors} "
            f"and is_number(states('{quality}')) "
            f"and states('{quality}') | float(0) >= 66 }}}}"
        )
        state = (
            f"{{% set factors = {factors} %}}\n"
            f"{{% set raw = states('{source}') | float(none) %}}\n"
            f"{{% set factor = factors.get(state_attr('{source}', 'unit_of_measurement')) %}}\n"
            "{% if raw is not none and factor is not none %}\n"
            f"  {{{{ ([0, [100, (raw * factor - {EMPTY_MM}) / "
            f"{FULL_MM - EMPTY_MM} * 100] | min] | max) | round(1) }}}}\n"
            "{% else %}{{ none }}{% endif %}"
        )
        result.append({
            "entity_id": level,
            "tank": tank,
            "icon": "mdi:propane-tank",
            "fields": {
                "name": f"Propane Tank {tank} Level (estimate)",
                "state": state,
                "unit_of_measurement": "%",
                "state_class": "measurement",
                "additional_options": {"availability": availability},
            },
        })
        result.append({
            "entity_id": f"{level}_remaining",
            "tank": tank,
            "icon": "mdi:weight-pound",
            "fields": {
                "name": f"Propane Tank {tank} Remaining (estimate)",
                "state": (
                    f"{{% set percent = states('{level}') | float(none) %}}\n"
                    f"{{{{ (percent * {CAPACITY_LB} / 100) | round(1) "
                    "if percent is not none else none }}"
                ),
                "unit_of_measurement": "lb",
                "state_class": "measurement",
                "additional_options": {
                    "availability": f"{{{{ is_number(states('{level}')) }}}}"
                },
            },
        })
    return result


if __name__ == "__main__":
    print(json.dumps(definitions(), indent=2))
