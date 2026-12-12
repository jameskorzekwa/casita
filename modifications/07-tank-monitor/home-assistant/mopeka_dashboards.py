"""Pure dashboard migration: preserve layout and four compatibility IDs.

Reads a dashboard JSON document from stdin, emits migrated JSON to stdout.
Use --home for rv_ mirrors. Does not contact Home Assistant.
"""

import argparse
import json
import re
import sys

COMPAT = re.compile(r"^sensor\.(?:rv_)?casita_tank_monitor_propane_[12](?:_remaining)?$")
LEGACY = re.compile(
    r"^[a-z_]+\.(?:rv_)?(?:casita_tank_monitor_|retired_dyp_propane_)[a-z0-9_]+$"
)
DROP = object()


def retired(entity):
    return (
        isinstance(entity, str)
        and bool(LEGACY.fullmatch(entity))
        and not COMPAT.fullmatch(entity)
    )


def maintenance(prefix):
    rows = []
    for tank in (1, 2):
        if rows:
            rows.append({"type": "divider"})
        for entity, name in [
            (f"casita_tank_monitor_propane_{tank}", f"Tank {tank} level (estimate)"),
            (f"casita_tank_monitor_propane_{tank}_remaining", f"Tank {tank} remaining (estimate)"),
            (f"outside_propane_tank_{tank}_tank_level", f"Tank {tank} Mopeka liquid height"),
            (f"outside_propane_tank_{tank}_reading_quality", f"Tank {tank} reading quality"),
            (f"outside_propane_tank_{tank}_temperature", f"Tank {tank} temperature"),
            (f"outside_propane_tank_{tank}_battery", f"Tank {tank} sensor battery"),
        ]:
            rows.append({"entity": f"sensor.{prefix}{entity}", "name": name})
    return {"type": "entities", "title": "Mopeka propane sensors",
            "show_header_toggle": False, "entities": rows}


def migrate(config, home=False):
    prefix = "rv_" if home else ""

    def visit(item):
        if isinstance(item, str):
            return DROP if retired(item) else item
        if isinstance(item, list):
            children = [v for child in item if (v := visit(child)) is not DROP]
            # Removing retired-device rows must not leave doubled/trailing dividers.
            clean = []
            for child in children:
                if child == {"type": "divider"} and (
                    not clean or clean[-1] == {"type": "divider"}
                ):
                    continue
                clean.append(child)
            if clean and clean[-1] == {"type": "divider"}:
                clean.pop()
            return clean
        if not isinstance(item, dict):
            return item
        if item.get("title") == "Propane maintenance":
            return maintenance(prefix)
        if retired(item.get("entity")):
            return DROP
        result = {k: v for k, child in item.items() if (v := visit(child)) is not DROP}
        if item.get("type") == "gauge" and COMPAT.fullmatch(item.get("entity", "")):
            name = item.get("name", "Propane")
            result["name"] = name if name.endswith(" (estimate)") else f"{name} (estimate)"
        return result

    return visit(config)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--home", action="store_true")
    args = parser.parse_args()
    print(json.dumps(migrate(json.load(sys.stdin), args.home), indent=2))
