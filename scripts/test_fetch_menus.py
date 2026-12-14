import unittest
from datetime import datetime
from unittest.mock import patch

import fetch_menus as menus


TODAY = datetime(2026, 12, 14)
CFG = {"url": "https://example.org/lunch/"}


class MenuTests(unittest.TestCase):
    @patch.object(menus, "fetch")
    def test_heading_only_lunch(self, fetch):
        fetch.return_value = """
        <div class="day_menu_container" data-date="2026-12-14">
          <div class="name_price_container"><h3>Aamiainen (L)</h3></div>
          <div class="name_price_container"><h3>Keitto (L, G)</h3></div>
          <div class="menu_item_container"><span class="menu_item_name"></span></div>
        </div>"""
        self.assertEqual(menus.parse_iss(CFG, TODAY), [("Lounas", ["Keitto (L, G)"])])

    @patch.object(menus, "fetch")
    def test_normal_lunch_rows(self, fetch):
        fetch.return_value = """
        <div class="day_menu_container" data-date="2026-12-14">
          <div class="name_price_container"><h3>Buffet</h3></div>
          <div class="menu_item_container"><span class="menu_item_name">Pasta</span></div>
        </div>"""
        self.assertEqual(menus.parse_iss(CFG, TODAY), [("Buffet", ["Pasta"])])

    @patch.object(menus, "fetch")
    def test_mezza_rejects_old_week(self, fetch):
        fetch.return_value = '<article class="mlm-front-day"><span class="mlm-date">07.12.</span></article>'
        with self.assertRaisesRegex(ValueError, "not published"):
            menus.parse_mezza(CFG, TODAY)
        fetch.assert_called_once_with(CFG["url"] + "?date=2026-12-14")

    @patch.object(menus, "fetch_json")
    def test_compass_rejects_old_week(self, fetch_json):
        fetch_json.return_value = {"MenusForDays": [{"Date": "2026-12-07"}]}
        with self.assertRaisesRegex(ValueError, "day not found"):
            menus.parse_compass({"compass_cost_number": 3114}, TODAY)
        self.assertIn("&date=2026-12-14", fetch_json.call_args.args[0])
