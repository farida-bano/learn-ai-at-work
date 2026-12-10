---
name: copperleaf-month-end
description: Builds Copperleaf Supply's month-end receivables report as a draft. Use whenever someone asks to run or rebuild the Copperleaf month-end report, aged-debt report or October report, with or without naming the script.
---

# Copperleaf month-end report

All paths are in `step-07-month-end-setup/work/month-end/`.

1. Read `instructions.md`. It holds the rules; if this file and it disagree, it wins.
2. Get the run date. If none was given, ask. Never assume today.
3. Run `python3 build_report.py <run date>`. It writes `october-report.md`. Don't edit the script or any input to change a result.
4. Check the totals add up: the five bands plus the disputed total equal total open, and applied plus unallocated equals payments received. Add up the figures yourself rather than relying only on the report's "OK". If they don't agree, say so and stop.
5. Show the report. List every unallocated payment, every account meeting the hold rule, every final-notice invoice and everything under "Needs a person".
6. Stop. Never send, email or message anything, never contact a customer, never place a hold, and never commit or push. A person decides what happens next.
