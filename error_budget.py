#!/usr/bin/env python3
"""SRE error budget and burn-rate calculator (stdlib only)."""
from __future__ import annotations

import argparse
import json


def calculate(slo_percent: float, window_days: int = 30, bad_minutes: float = 0.0) -> dict:
    if not (0 < slo_percent < 100):
        raise ValueError("slo_percent must be between 0 and 100 (exclusive)")
    if window_days <= 0:
        raise ValueError("window_days must be positive")
    if bad_minutes < 0:
        raise ValueError("bad_minutes cannot be negative")

    total_minutes = window_days * 24 * 60
    budget_fraction = 1.0 - (slo_percent / 100.0)
    budget_minutes = total_minutes * budget_fraction
    remaining_minutes = max(0.0, budget_minutes - bad_minutes)
    consumed_pct = (bad_minutes / budget_minutes * 100.0) if budget_minutes else 0.0

    # Google SRE Workbook multi-window burn-rate thresholds (2% in 1h, 5% in 6h)
    fast_burn_ratio = round((0.02 * (window_days * 24 / 1.0)) * budget_fraction, 6)
    slow_burn_ratio = round((0.05 * (window_days * 24 / 6.0)) * budget_fraction, 6)

    return {
        "slo_percent": slo_percent,
        "window_days": window_days,
        "budget_minutes": round(budget_minutes, 2),
        "bad_minutes": round(bad_minutes, 2),
        "remaining_minutes": round(remaining_minutes, 2),
        "consumed_percent": round(consumed_pct, 2),
        "fast_burn_1h_error_ratio": fast_burn_ratio,
        "slow_burn_6h_error_ratio": slow_burn_ratio,
        "freeze_recommended": consumed_pct >= 100.0,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Calculate SRE error budget and alert burn thresholds")
    parser.add_argument("--slo", type=float, required=True, help="Target SLO percent, e.g. 99.9")
    parser.add_argument("--days", type=int, default=30, help="Window length in days (default: 30)")
    parser.add_argument("--bad-minutes", type=float, default=0.0, help="Observed downtime minutes")
    args = parser.parse_args(argv)
    print(json.dumps(calculate(args.slo, args.days, args.bad_minutes), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
