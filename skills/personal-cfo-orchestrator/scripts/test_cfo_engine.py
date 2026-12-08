#!/usr/bin/env python3
"""Unit tests for personal-cfo-orchestrator deterministic calculation engine."""

import json
import os
import unittest

from cfo_engine import compute_cfo_metrics

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXAMPLE_PATH = os.path.join(BASE_DIR, "references", "config.example.json")


class TestCfoEngine(unittest.TestCase):
    def setUp(self):
        with open(EXAMPLE_PATH, "r", encoding="utf-8") as f:
            self.sample = json.load(f)

    def test_vested_only_excludes_unvested_rsu(self):
        res = compute_cfo_metrics(self.sample)
        expected_vested = round(1800000 + 5000 * 32.98 + 730000 + 3000000 + 99000 * 32.98 + 35000 * 32.98)
        expected_unvested = round(30 * 700 * 32.98)
        self.assertEqual(res["vested_only_nw_twd"], expected_vested)
        self.assertEqual(res["unvested_rsu_reference_twd"], expected_unvested)

    def test_dual_currency_cash_stratification(self):
        res = compute_cfo_metrics(self.sample)
        self.assertEqual(res["domestic_twd_cash_twd"], 1800000)
        self.assertEqual(res["overseas_usd_cash_orig"], 5000.0)
        self.assertEqual(res["net_deployable_twd"], 1800000 - 50000 - 1000000 - 500000)

    def test_pension_offset_reduces_fire_target(self):
        res_no = compute_cfo_metrics(self.sample)
        sample_yes = json.loads(json.dumps(self.sample))
        sample_yes["fire_assumptions"]["use_pension_offset"] = True
        res_yes = compute_cfo_metrics(sample_yes)
        self.assertLess(res_yes["fire"]["target_40_twd"], res_no["fire"]["target_40_twd"])
        self.assertGreater(res_yes["fire"]["fi_pct_40"], res_no["fire"]["fi_pct_40"])

    def test_conflict_preservation_and_high_alert(self):
        res = compute_cfo_metrics(self.sample)
        self.assertEqual(len(res["conflicts"]), 1)
        self.assertTrue(any("待核對衝突" in a for a in res["alerts"]["HIGH"]))
        self.assertTrue(any("單一持股" in a for a in res["alerts"]["HIGH"]))


if __name__ == "__main__":
    unittest.main()
