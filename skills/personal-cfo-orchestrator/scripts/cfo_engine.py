#!/usr/bin/env python3
"""Deterministic Personal CFO calculation engine (zero LLM arithmetic)."""

import argparse
import json
import sys
from typing import Any, Dict, List


def calc_years_to_target(pv: float, annual_save: float, r: float, target: float) -> float:
    """Quarterly-compounded years to reach FIRE target (capped at 60)."""
    if target <= 0 or pv >= target:
        return 0.0
    if annual_save <= 0 and r <= 0:
        return 60.0
    bal = pv
    yrs = 0.0
    while bal < target and yrs < 60.0:
        bal = bal * (1.0 + r / 4.0) + annual_save / 4.0
        yrs += 0.25
    return round(yrs, 2)


def compute_cfo_metrics(data: Dict[str, Any]) -> Dict[str, Any]:
    """Compute all cross-statement Personal CFO KPIs deterministically."""
    fx = float(data["fx_usd_twd"])
    prev_nw = float(data.get("prev_day_vested_nw_twd", 0.0))
    guardrails = data["guardrails"]
    cf = data["cashflow"]
    fire_cfg = data["fire_assumptions"]
    holdings: List[Dict[str, Any]] = data["holdings"]
    conflicts: List[Dict[str, Any]] = data.get("conflicts", [])

    class_totals_vested: Dict[str, float] = {
        "domestic_twd_cash": 0.0,
        "overseas_usd_cash": 0.0,
        "defensive_fixed_income": 0.0,
        "tw_equities": 0.0,
        "us_global_etf": 0.0,
        "single_employer_stock": 0.0,
    }
    overseas_usd_cash_orig = 0.0
    unvested_rsu_twd = 0.0
    lookthrough_tech_twd = 0.0
    enriched_holdings = []

    for h in holdings:
        orig_val = float(h["qty"]) * float(h["price"])
        twd_val = orig_val * fx if h["currency"].upper() == "USD" else orig_val
        status = h.get("status", "Vested")
        ac = h["asset_class"]
        enriched = dict(h)
        enriched["orig_val"] = round(orig_val, 2)
        enriched["twd_val"] = round(twd_val)
        enriched_holdings.append(enriched)

        if status == "Unvested":
            unvested_rsu_twd += twd_val
        else:
            if ac not in class_totals_vested:
                class_totals_vested[ac] = 0.0
            class_totals_vested[ac] += twd_val
            if ac == "overseas_usd_cash":
                overseas_usd_cash_orig += orig_val
            lookthrough_tech_twd += twd_val * float(h.get("lookthrough_tech_weight", 0.0))

    vested_nw = sum(class_totals_vested.values())
    daily_delta = vested_nw - prev_nw if prev_nw > 0 else 0.0
    daily_pct = (daily_delta / prev_nw * 100.0) if prev_nw > 0 else 0.0

    twd_cash = class_totals_vested["domestic_twd_cash"]
    emergency_fund = float(guardrails["emergency_fund_twd"])
    sinking_fund = float(guardrails["event_sinking_fund_twd"])
    pending_card = float(cf["pending_card_bills_twd"])
    monthly_income = float(cf["monthly_net_income_twd"])
    monthly_spend = float(cf["monthly_net_spending_twd"])

    net_deployable_twd = twd_cash - pending_card - emergency_fund - sinking_fund
    savings_rate_pct = ((monthly_income - monthly_spend) / monthly_income * 100.0) if monthly_income > 0 else 0.0
    emergency_runway_months = ((twd_cash - pending_card) / monthly_spend) if monthly_spend > 0 else 0.0

    weights_pct = {
        k: round((v / vested_nw * 100.0), 2) if vested_nw > 0 else 0.0
        for k, v in class_totals_vested.items()
    }
    target_weights = guardrails.get("target_weights_pct", {})
    drift_pct = {
        k: round(weights_pct.get(k, 0.0) - float(tgt), 2)
        for k, tgt in target_weights.items()
    }
    lookthrough_tech_pct = (lookthrough_tech_twd / vested_nw * 100.0) if vested_nw > 0 else 0.0

    investable_nw = max(0.0, vested_nw - emergency_fund)
    annual_spend = monthly_spend * 12.0
    annual_save = max(0.0, (monthly_income - monthly_spend) * 12.0)
    r = float(fire_cfg.get("real_return_pct", 6.0)) / 100.0
    cur_age = int(fire_cfg.get("current_age", 34))
    ret_age = int(fire_cfg.get("target_retire_age", 50))
    use_pension = bool(fire_cfg.get("use_pension_offset", False))
    pension_monthly = float(fire_cfg.get("pension_monthly_twd", 0.0))
    pension_annual = pension_monthly * 12.0 if use_pension else 0.0

    net_annual_spend = max(0.0, annual_spend - pension_annual)
    fire_target_40 = net_annual_spend * 25.0
    fire_target_35 = net_annual_spend / 0.035 if net_annual_spend > 0 else 0.0
    fi_pct_40 = (investable_nw / fire_target_40 * 100.0) if fire_target_40 > 0 else 100.0
    fi_pct_35 = (investable_nw / fire_target_35 * 100.0) if fire_target_35 > 0 else 100.0

    yrs_40 = calc_years_to_target(investable_nw, annual_save, r, fire_target_40)
    yrs_35 = calc_years_to_target(investable_nw, annual_save, r, fire_target_35)
    coast_projected = investable_nw * ((1.0 + r) ** max(1, ret_age - cur_age))
    coast_fire_achieved = coast_projected >= fire_target_40
    immediate_safe_monthly_40 = (investable_nw * 0.04) / 12.0 + (pension_monthly if use_pension else 0.0)

    stress_tests = {
        "spending_plus_20pct": {
            "target_40": round(max(0.0, annual_spend * 1.2 - pension_annual) * 25.0),
            "years_40": calc_years_to_target(
                investable_nw, annual_save, r, max(0.0, annual_spend * 1.2 - pension_annual) * 25.0
            ),
        },
        "market_minus_20pct": {
            "investable_nw": round(investable_nw * 0.8),
            "fi_pct_40": round((investable_nw * 0.8 / fire_target_40 * 100.0), 1) if fire_target_40 > 0 else 100.0,
            "years_40": calc_years_to_target(investable_nw * 0.8, annual_save, r, fire_target_40),
        },
        "conservative_35_swr": {
            "target_35": round(fire_target_35),
            "fi_pct_35": round(fi_pct_35, 1),
            "years_35": yrs_35,
        },
    }

    alerts = {"HIGH": [], "MEDIUM": [], "LOW": []}
    thresh = guardrails.get("alert_thresholds", {})
    dd_high = float(thresh.get("daily_drawdown_high_pct", -2.0))
    min_runway = float(thresh.get("min_runway_months", 12.0))
    single_cap = float(guardrails.get("single_stock_cap_pct", 10.0))

    if daily_pct <= dd_high:
        alerts["HIGH"].append(f"單日 Vested-Only 淨值回檔 {daily_pct:.2f}%（{round(daily_delta):+,} TWD）")
    if weights_pct.get("single_employer_stock", 0.0) > single_cap:
        alerts["HIGH"].append(
            f"單一持股已成權佔比 {weights_pct['single_employer_stock']:.1f}%，高於 {single_cap:.0f}% 上限"
        )
    if emergency_runway_months < min_runway:
        alerts["HIGH"].append(f"國內緊急預備金跑道僅 {emergency_runway_months:.1f} 個月，低於 {min_runway:.0f} 個月防線")
    if conflicts:
        alerts["HIGH"].append(f"偵測到 {len(conflicts)} 項待核對衝突（保留雙方紀錄，未靜默覆蓋）")

    if overseas_usd_cash_orig >= 3000.0:
        alerts["MEDIUM"].append(f"海外券商閒置美元 ${overseas_usd_cash_orig:,.2f} 可免換匯部署至低配資產")
    if net_deployable_twd < 0:
        alerts["MEDIUM"].append(f"國內台幣三桶防線後超額資金為負 ({round(net_deployable_twd):+,} TWD)，暫緩台幣加碼")

    if emergency_runway_months >= min_runway:
        alerts["LOW"].append(f"國內緊急預備金跑道 {emergency_runway_months:.1f} 個月（防線穩健）")
    if coast_fire_achieved:
        alerts["LOW"].append("Coast FIRE 維持達標")

    return {
        "as_of": data.get("as_of", ""),
        "fx_usd_twd": fx,
        "vested_only_nw_twd": round(vested_nw),
        "daily_delta_twd": round(daily_delta),
        "daily_delta_pct": round(daily_pct, 2),
        "unvested_rsu_reference_twd": round(unvested_rsu_twd),
        "domestic_twd_cash_twd": round(twd_cash),
        "overseas_usd_cash_orig": round(overseas_usd_cash_orig, 2),
        "overseas_usd_cash_twd": round(class_totals_vested["overseas_usd_cash"]),
        "net_deployable_twd": round(net_deployable_twd),
        "true_savings_rate_pct": round(savings_rate_pct, 1),
        "emergency_runway_months": round(emergency_runway_months, 1),
        "weights_pct": weights_pct,
        "drift_pct": drift_pct,
        "lookthrough_tech_pct": round(lookthrough_tech_pct, 1),
        "fire": {
            "investable_nw_twd": round(investable_nw),
            "use_pension_offset": use_pension,
            "pension_monthly_twd": round(pension_monthly),
            "target_40_twd": round(fire_target_40),
            "fi_pct_40": round(fi_pct_40, 1),
            "years_40": yrs_40,
            "target_35_twd": round(fire_target_35),
            "fi_pct_35": round(fi_pct_35, 1),
            "years_35": yrs_35,
            "coast_fire_achieved": coast_fire_achieved,
            "immediate_safe_monthly_40_twd": round(immediate_safe_monthly_40),
            "stress_tests": stress_tests,
        },
        "alerts": alerts,
        "conflicts": conflicts,
        "holdings": enriched_holdings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic Personal CFO Engine")
    parser.add_argument("--input", required=True, help="Path to normalized snapshot JSON")
    parser.add_argument("--output", help="Optional path to write computed JSON")
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        data = json.load(f)

    result = compute_cfo_metrics(data)
    text = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
