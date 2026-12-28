# incident-postmortems-lab

[![ci](https://github.com/qwertqaze102-prog/incident-postmortems-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/qwertqaze102-prog/incident-postmortems-lab/actions/workflows/ci.yml)

Practical SRE reliability toolkit:

- **`error_budget.py`** — stdlib CLI computing error budget minutes, remaining budget, freeze recommendation, and Google SRE Workbook multi-window burn-rate thresholds.
- **[`templates/postmortem-template.md`](./templates/postmortem-template.md)** — concise blameless postmortem template.
- **[`examples/2026-10-checkout-502.md`](./examples/2026-10-checkout-502.md)** — worked example showing timeline, root cause, and concrete action items.
- **[`runbooks/high-latency.md`](./runbooks/high-latency.md)** — quick triage checklist for p99 latency incidents.

## Usage

```bash
python3 error_budget.py --slo 99.9 --days 30 --bad-minutes 18
```

## Tests

```bash
python3 -m pytest -q
```

## License

MIT
