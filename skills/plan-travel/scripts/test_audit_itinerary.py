#!/usr/bin/env python3
"""Unit tests for plan-travel deterministic itinerary error-audit gate."""

import unittest
from audit_itinerary import audit_itinerary_text


class TestAuditItinerary(unittest.TestCase):
    def test_valid_itinerary_passes(self):
        doc = """
        Day 1 2027/04/13（二）出發曼谷，2027/04/21（三）看火腿隊。
        費用分流：已查證實價 NT$19,893；暫估餐飲 NT$12,000。
        倒推死線：2027/04/10 前完成 TDAC。
        行前必帶：常備藥、防蚊液。
        緊急聯絡：駐泰國台北經濟文化辦事處 +66-81-666-4006。
        """
        res = audit_itinerary_text(doc, default_year=2027, banned_terms=["登別", "自駕"])
        self.assertTrue(res["passed"])
        self.assertEqual(res["weekday_checked"], 2)
        self.assertEqual(res["warnings"], [])

    def test_catches_weekday_mismatch(self):
        doc = "Day 1 2027/04/13（三）出發"
        res = audit_itinerary_text(doc, default_year=2027)
        self.assertFalse(res["passed"])
        self.assertEqual(len(res["weekday_errors"]), 1)
        self.assertEqual(res["weekday_errors"][0]["expected_weekday"], "週二")

    def test_catches_stale_banned_terms(self):
        doc = "Day 1 2027/04/13（二）搭道南巴士去登別"
        res = audit_itinerary_text(doc, default_year=2027, banned_terms=["登別", "道南巴士"])
        self.assertFalse(res["passed"])
        self.assertEqual(len(res["stale_term_hits"]), 2)


if __name__ == "__main__":
    unittest.main()
