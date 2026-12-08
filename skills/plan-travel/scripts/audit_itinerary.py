#!/usr/bin/env python3
"""Deterministic Pre-Delivery Error-Audit Gate for plan-travel itineraries."""

import argparse
import datetime
import json
import re
import sys
from typing import Any, Dict, List

WEEKDAYS_ZH = ["一", "二", "三", "四", "五", "六", "日"]


def audit_itinerary_text(
    text: str,
    default_year: int,
    banned_terms: List[str] | None = None,
) -> Dict[str, Any]:
    """Run deterministic checks on an itinerary document."""
    banned_terms = [t.strip() for t in (banned_terms or []) if t.strip()]

    pattern = re.compile(r"(?:(202\d)[/-])?(\d{1,2})/(\d{1,2})\s*[（(]週?([一二三四五六日])[）)]")
    weekday_checked = 0
    weekday_errors = []
    for m in pattern.finditer(text):
        yr = int(m.group(1)) if m.group(1) else default_year
        mo, dy, wk = int(m.group(2)), int(m.group(3)), m.group(4)
        if not m.group(1) and mo == 1 and "12/" in text:
            yr = default_year + 1
        try:
            d = datetime.date(yr, mo, dy)
            actual = WEEKDAYS_ZH[d.weekday()]
            weekday_checked += 1
            if actual != wk:
                weekday_errors.append(
                    {
                        "matched": m.group(0),
                        "expected_weekday": f"週{actual}",
                        "context": text[max(0, m.start() - 18) : m.end() + 18].replace("\n", " "),
                    }
                )
        except ValueError:
            weekday_errors.append({"matched": m.group(0), "expected_weekday": "INVALID_DATE", "context": ""})

    stale_hits = []
    lines = text.splitlines()
    for term in banned_terms:
        for idx, line in enumerate(lines, start=1):
            if term in line:
                stale_hits.append({"term": term, "line": idx, "excerpt": line.strip()[:100]})

    warnings = []
    if "已查證實價" not in text or "暫估" not in text:
        warnings.append("Missing explicit price-basis split (`已查證實價` vs. `暫估`).")
    if not any(k in text for k in ["死線", "開放預約", "截止", "前完成"]):
        warnings.append("Missing computed reservation/booking deadlines.")
    if not any(k in text for k in ["常備藥", "止痛", "護唇膏", "防蚊液"]):
        warnings.append("Missing personal medicine / climate-matched skincare checklist.")
    if not any(k in text for k in ["駐外", "辦事處", "代表處"]):
        warnings.append("Missing Taiwan representative office (`駐外館處`) emergency hotline.")

    passed = len(weekday_errors) == 0 and len(stale_hits) == 0
    return {
        "passed": passed,
        "weekday_checked": weekday_checked,
        "weekday_errors": weekday_errors,
        "stale_term_hits": stale_hits,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic Itinerary Error-Audit Gate")
    parser.add_argument("--file", required=True, help="Path to itinerary text/markdown file")
    parser.add_argument("--year", type=int, required=True, help="Primary trip year (e.g., 2026 or 2027)")
    parser.add_argument(
        "--banned-terms",
        default="",
        help="Comma-separated stale terms that must not remain (e.g., '登別,道南巴士,自駕')",
    )
    args = parser.parse_args()

    with open(args.file, "r", encoding="utf-8") as f:
        text = f.read()

    banned = [x.strip() for x in args.banned_terms.split(",") if x.strip()]
    report = audit_itinerary_text(text, args.year, banned)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
