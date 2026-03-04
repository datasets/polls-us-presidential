## Update Script Maintenance Report

Date: 2026-03-04

- Root cause: repository had no updater script or workflow despite an accessible source feed.
- Fixes made: added `scripts/update.py` to sync `approval_polllist.csv` from the FiveThirtyEight CSV endpoint with schema guard checks.
- Automation: added first scheduled/manual GitHub Actions workflow with `permissions: contents: write` and guarded commit flow.
- Validation: ran updater locally; upstream endpoint currently returns HTML (not CSV), so updater safely skipped overwrite to preserve dataset integrity.
- Known blocker: `https://projects.fivethirtyeight.com/trump-approval-data/approval_polllist.csv` no longer serves direct CSV to unauthenticated automation requests.
