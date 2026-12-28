# Incident Postmortem: <Short Title>

- **Date:** YYYY-MM-DD
- **Severity:** SEV-1 / SEV-2 / SEV-3
- **Duration:** XX minutes (HH:MM–HH:MM UTC)
- **Affected services:** `service-a`, `service-b`
- **Error budget consumed:** XX% of 30-day SLO

## Summary

Two or three plain sentences: what broke, who noticed, how service was restored.

## Timeline (UTC)

| Time | Event |
| :--- | :--- |
| HH:MM | First alert / user report |
| HH:MM | On-call acknowledged |
| HH:MM | Mitigation applied |
| HH:MM | Service recovered and verified |

## Root cause

Exact mechanism that triggered the failure (no blame on individuals).

## Contributing factors

- Factor 1 (e.g., missing PDB, retry storm, stale runbook)
- Factor 2

## What worked / what did not

- **Worked:** ...
- **Did not:** ...

## Action items

| ID | Action | Owner | Due | Type |
| :--- | :--- | :--- | :--- | :--- |
| PM-1 | Concrete fix | @owner | YYYY-MM-DD | Prevent / Detect / Mitigate |
