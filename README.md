# Boutique AI Studio Bench Cost Calculator (AUD)

A zero dependency Python CLI to measure how much unbilled AUD revenue a boutique AI or data engineering studio loses during a gap between client sprints.

## Quick Run

```bash
python bench_cost_calculator.py --engineers 2 --weeks 3 --rate 250
```

## Example Output

```text
=== Boutique AI Studio Bench Cost (AUD) ===
Engineers on bench    : 2
Gap between projects  : 3.0 weeks (240 hrs)
Blended billable rate : $250 AUD / hr
Unbilled revenue lost : $60,000 AUD
```

Built by [ReachAbh](https://tryreachabh.online) for Australian AI engineering studios.
