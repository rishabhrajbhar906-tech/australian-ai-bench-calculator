#!/usr/bin/env python3
"""Simple AUD bench cost calculator for boutique AI engineering studios."""

import argparse


def calculate_bench_cost(
    engineers_on_bench: int,
    weeks_unbilled: float,
    hourly_rate_aud: float,
    billable_hours_per_week: float = 40.0,
) -> dict:
    """Return unbilled hours and lost AUD revenue for a bench gap."""
    total_hours = engineers_on_bench * weeks_unbilled * billable_hours_per_week
    lost_revenue_aud = total_hours * hourly_rate_aud
    return {
        "engineers_on_bench": engineers_on_bench,
        "weeks_unbilled": weeks_unbilled,
        "hourly_rate_aud": hourly_rate_aud,
        "total_unbilled_hours": total_hours,
        "lost_revenue_aud": lost_revenue_aud,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Calculate unbilled AUD revenue during a boutique studio bench gap."
    )
    parser.add_argument("--engineers", type=int, default=2, help="Engineers on bench (default: 2)")
    parser.add_argument("--weeks", type=float, default=3.0, help="Weeks between sprints (default: 3)")
    parser.add_argument("--rate", type=float, default=250.0, help="Blended AUD hourly rate (default: 250)")
    parser.add_argument("--hours", type=float, default=40.0, help="Billable hours per week (default: 40)")
    args = parser.parse_args()

    result = calculate_bench_cost(
        engineers_on_bench=args.engineers,
        weeks_unbilled=args.weeks,
        hourly_rate_aud=args.rate,
        billable_hours_per_week=args.hours,
    )

    print("\n=== Boutique AI Studio Bench Cost (AUD) ===")
    print(f"Engineers on bench    : {result['engineers_on_bench']}")
    print(f"Gap between projects  : {result['weeks_unbilled']:.1f} weeks ({result['total_unbilled_hours']:.0f} hrs)")
    print(f"Blended billable rate : ${result['hourly_rate_aud']:,.0f} AUD / hr")
    print(f"Unbilled revenue lost : ${result['lost_revenue_aud']:,.0f} AUD\n")


if __name__ == "__main__":
    main()
