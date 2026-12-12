"""Run: python3 -m unittest discover -s <this directory> -v (requires Jinja2)."""

import unittest

from jinja2 import Environment, StrictUndefined

from mopeka_helpers import definitions


class HelpersTest(unittest.TestCase):
    def render(self, template, values, unit="mm"):
        env = Environment(undefined=StrictUndefined)
        env.globals.update(
            states=lambda entity: str(values.get(entity, "unavailable")),
            state_attr=lambda entity, attribute: unit,
            is_number=lambda value: self.is_number(value),
        )
        return env.from_string(template).render().strip()

    @staticmethod
    def is_number(value):
        try:
            import math
            return math.isfinite(float(value))
        except (ValueError, TypeError):
            return False

    def test_mapping_and_compatibility_ids(self):
        helpers = definitions()
        self.assertEqual(len(helpers), 4)
        for helper in helpers:
            self.assertIn(f"_propane_{helper['tank']}", helper["entity_id"])
            fields = helper["fields"]
            self.assertIn("(estimate)", fields["name"])
            self.assertEqual(fields["state_class"], "measurement")
            if not helper["entity_id"].endswith("_remaining"):
                self.assertIn(f"outside_propane_tank_{helper['tank']}_", fields["state"])
                self.assertNotIn(f"outside_propane_tank_{3-helper['tank']}_", fields["state"])

    def test_percent_units_and_clamping(self):
        for helper in definitions()[::2]:
            fields = helper["fields"]
            source = f"sensor.outside_propane_tank_{helper['tank']}_tank_level"
            quality = f"sensor.outside_propane_tank_{helper['tank']}_reading_quality"
            for raw, unit, expected in [
                (0, "mm", 0), (38, "mm", 0), (146, "mm", 50),
                (254, "mm", 100), (300, "mm", 100), (10, "in", 100),
                (14.6, "cm", 50), (0.146, "m", 50), (254/304.8, "ft", 100),
            ]:
                with self.subTest(tank=helper["tank"], raw=raw, unit=unit):
                    values = {source: raw, quality: 100}
                    self.assertEqual(self.render(fields["additional_options"]["availability"], values, unit), "True")
                    self.assertEqual(float(self.render(fields["state"], values, unit)), expected)

    def test_missing_invalid_and_low_quality_are_unavailable(self):
        fields = definitions()[0]["fields"]
        source = "sensor.outside_propane_tank_1_tank_level"
        quality = "sensor.outside_propane_tank_1_reading_quality"
        for raw, q, unit in [
            ("unknown", 100, "mm"), ("unavailable", 100, "mm"),
            (None, 100, "mm"), ("nan", 100, "mm"),
            (146, "unavailable", "mm"), (146, 33, "mm"),
            (146, 0, "mm"), (-1, 100, "mm"), (146, 100, "unexpected"),
        ]:
            with self.subTest(raw=raw, quality=q, unit=unit):
                self.assertEqual(self.render(fields["additional_options"]["availability"],
                                             {source: raw, quality: q}, unit), "False")
        # A numeric zero with good quality is a real empty value, not missing data.
        self.assertEqual(self.render(fields["additional_options"]["availability"],
                                     {source: 0, quality: 100}), "True")

    def test_pounds_depend_on_guarded_percent(self):
        for helper in definitions()[1::2]:
            fields = helper["fields"]
            source = helper["entity_id"].removesuffix("_remaining")
            for pct, pounds in [(0, 0), (50, 10), (100, 20), (75.5, 15.1)]:
                self.assertEqual(float(self.render(fields["state"], {source: pct})), pounds)
            for state in ("unknown", "unavailable"):
                self.assertEqual(self.render(fields["additional_options"]["availability"], {source: state}), "False")
                self.assertEqual(self.render(fields["state"], {source: state}), "None")


if __name__ == "__main__":
    unittest.main()
