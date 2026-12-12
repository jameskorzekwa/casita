import unittest

from mopeka_dashboards import maintenance, migrate


class DashboardTest(unittest.TestCase):
    def test_replaces_dyp_maintenance_with_mopeka(self):
        for home in (False, True):
            cfg = {"views": [{"cards": [{"title": "Propane maintenance", "type": "entities", "entities": []}]}]}
            out = migrate(cfg, home)
            self.assertEqual(out["views"][0]["cards"][0], maintenance("rv_" if home else ""))
            self.assertEqual(len(out["views"][0]["cards"][0]["entities"]), 13)

    def test_removes_retired_controls_and_keeps_compatibility(self):
        card = {"type": "entities", "entities": [
            {"entity": "sensor.other"},
            {"type": "divider"},
            {"entity": "sensor.rv_casita_tank_monitor_uptime"},
            {"type": "divider"},
            "number.rv_casita_tank_monitor_propane_1_full_level",
            {"entity": "sensor.rv_casita_tank_monitor_propane_1"},
            {"entity": "sensor.rv_casita_tank_monitor_propane_2_remaining"},
            {"type": "divider"},
        ]}
        out = migrate(card, True)
        self.assertEqual(out["entities"], [
            {"entity": "sensor.other"}, {"type": "divider"},
            {"entity": "sensor.rv_casita_tank_monitor_propane_1"},
            {"entity": "sensor.rv_casita_tank_monitor_propane_2_remaining"},
        ])

    def test_preserves_unrelated_content(self):
        cfg = {"background": None, "views": [{"title": "Power", "cards": [
            {"entity": "sensor.battery", "type": "gauge", "min": 0},
            {"type": "markdown", "content": "Historical casita_tank_monitor_ note"},
        ]}]}
        self.assertEqual(migrate(cfg), cfg)

    def test_marks_gauges_as_estimates(self):
        out = migrate({"entity": "sensor.casita_tank_monitor_propane_1", "type": "gauge", "name": "Tank 1"})
        self.assertEqual(out["name"], "Tank 1 (estimate)")
        self.assertEqual(migrate(out), out)


if __name__ == "__main__":
    unittest.main()
