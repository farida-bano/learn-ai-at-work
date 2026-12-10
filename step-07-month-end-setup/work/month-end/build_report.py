"""Copperleaf month-end receivables report. Rules: instructions.md. Draft only.

Usage: python3 build_report.py YYYY-MM-DD
"""
import csv
import re
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CLIENT = ROOT / "copperleaf"
POLICY = CLIENT / "policies" / "credit-and-collections-policy.md"
INPUTS = [CLIENT / "invoices.csv", CLIENT / "payments-week-44.csv",
          CLIENT / "customers.csv", POLICY, HERE / "corrections.csv"]
BANDS = ["not yet due", "1-30", "31-60", "61-90", "over 90"]
ZERO = Decimal("0.00")


def read(path):
    # utf-8-sig: spreadsheet apps may add a hidden mark that would break the first column name
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [{k: (v or "").strip() for k, v in row.items()} for row in csv.DictReader(f)]


def money(x):
    return f"{x:,.2f}"


def band(days):
    if days <= 0:
        return "not yet due"
    if days <= 30:
        return "1-30"
    if days <= 60:
        return "31-60"
    if days <= 90:
        return "61-90"
    return "over 90"


def table(head, rows):
    if not rows:
        return ["None."]
    lines = ["| " + " | ".join(head) + " |", "|" + " --- |" * len(head)]
    return lines + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]


def main():
    # No default date: a guessed date would silently age every invoice wrongly
    if len(sys.argv) != 2:
        sys.exit("Give the run date, for example: python3 build_report.py 2026-11-02")
    run = date.fromisoformat(sys.argv[1])

    # Read the version from the policy itself, and stop if it is no longer the approved one
    found = re.search(r"\|\s*Version\s*\|\s*([\d.]+)\s*\|", POLICY.read_text(encoding="utf-8"))
    version = found.group(1) if found else "unknown"
    if version != "4.0":
        sys.exit(f"Policy version is {version}, instructions expect 4.0. Ask a person.")

    customers = {c["customer_id"]: c for c in read(CLIENT / "customers.csv")}
    invoices = {i["invoice_no"]: i for i in read(CLIENT / "invoices.csv")}
    # Decimal, not float, so pennies always add up
    owed = {n: Decimal(i["amount"]) - Decimal(i["amount_paid"]) for n, i in invoices.items()}
    payments = sorted(read(CLIENT / "payments-week-44.csv"),
                      key=lambda p: (p["date_received"], p["payment_id"]))
    left = {p["payment_id"]: Decimal(p["amount"]) for p in payments}
    received = sum(left.values(), ZERO)

    # A person's confirmation outranks automatic matching, so it goes first
    confirmed, applied_rows, problems = set(), [], []
    for row in read(HERE / "corrections.csv"):
        pid, inv = row["payment_id"], row["invoice_no"]
        if not all(row[k] for k in ("payment_id", "invoice_no", "confirmed_by", "date")):
            problems.append(f"Incomplete correction row: {pid or '?'} / {inv or '?'}")
            continue
        if pid not in left or inv not in owed:
            problems.append(f"Unknown payment or invoice in corrections: {pid} / {inv}")
            continue
        confirmed.add(pid)
        used = min(owed[inv], left[pid])
        if used <= 0:
            problems.append(f"Correction applied nothing: {pid} / {inv}")
            continue
        owed[inv] -= used
        left[pid] -= used
        applied_rows.append([pid, inv, money(used), row["confirmed_by"], row["date"]])

    # Exact matches only (policy 8.1): anything doubtful stays whole and unallocated
    for p in payments:
        pid, inv = p["payment_id"], p["reference"]
        if pid in confirmed or inv not in invoices:
            continue
        i = invoices[inv]
        if (i["status"] == "Open" and owed[inv] > 0 and owed[inv] == left[pid]
                and customers[i["customer_id"]]["name"] == p["payer_name"]):
            owed[inv] = ZERO
            left[pid] = ZERO

    bands = {b: ZERO for b in BANDS}
    disputed, balance, overdue60, final = [], {}, {}, []
    for n, i in invoices.items():
        if owed[n] <= 0 or date.fromisoformat(i["invoice_date"]) > run:
            continue
        cid = i["customer_id"]
        days = (run - date.fromisoformat(i["due_date"])).days
        # Balance means everything owed, including disputed and not yet due (policy Appendix B)
        balance[cid] = balance.get(cid, ZERO) + owed[n]
        if days > 60:
            note = " (disputed)" if i["status"] == "Disputed" else ""
            overdue60.setdefault(cid, []).append(f"{n} {days} days{note}")
        if i["status"] == "Disputed":
            disputed.append([n, customers[cid]["name"], money(owed[n]), days])
            continue
        bands[band(days)] += owed[n]
        # Final notice runs from day 45 until the hold stage takes over at day 60
        if 45 <= days < 60:
            final.append([n, customers[cid]["name"], money(owed[n]), days])

    total = sum(balance.values(), ZERO)
    disputed_total = sum((owed[r[0]] for r in disputed), ZERO)
    unallocated = [p for p in payments if left[p["payment_id"]] > 0]
    unallocated_total = sum((left[p["payment_id"]] for p in unallocated), ZERO)
    applied_total = received - unallocated_total

    top = sorted(balance, key=lambda c: (-balance[c], c))[:5]
    holds = []
    for cid in sorted(balance):
        c = customers[cid]
        reasons = []
        if cid in overdue60:
            reasons.append("over 60 days: " + ", ".join(overdue60[cid]))
        # "More than 10 percent over": exactly 10 percent over does not count
        if balance[cid] > Decimal(c["credit_limit"]) * Decimal("1.10"):
            reasons.append("balance more than 10% over limit")
        if reasons:
            holds.append([c["name"], money(balance[cid]), money(Decimal(c["credit_limit"])),
                          "; ".join(reasons)])

    banded = sum(bands.values(), ZERO)
    out = ["# Copperleaf month-end receivables report (DRAFT, not sent)", "",
           f"Run date: {run.isoformat()}  ", f"Policy version: {version}  ", "Inputs:", ""]
    out += [f"- `{p.relative_to(ROOT).as_posix()}`" for p in INPUTS]
    out += ["", f"## Total open: {money(total)}", "", "## Totals by band", ""]
    out += table(["Band", "Amount"], [[b, money(bands[b])] for b in BANDS])
    out += ["", f"## Disputed total: {money(disputed_total)}", ""]
    out += table(["Invoice", "Customer", "Open", "Days overdue"], disputed)
    out += ["", f"## Unallocated payments: {money(unallocated_total)}", ""]
    out += table(["Payment", "Payer", "Reference", "Unallocated"],
                 [[p["payment_id"], p["payer_name"], p["reference"], money(left[p["payment_id"]])]
                  for p in unallocated])
    out += ["", "## Five largest balances", ""]
    out += table(["Customer", "Balance", "Credit limit"],
                 [[customers[c]["name"], money(balance[c]),
                   money(Decimal(customers[c]["credit_limit"]))] for c in top])
    out += ["", "## Accounts meeting the hold rule (policy 4.1), for a person to decide", ""]
    out += table(["Customer", "Balance", "Credit limit", "Why"], holds)
    out += ["", "## Final-notice stage (45 to 59 days overdue, undisputed)", ""]
    out += table(["Invoice", "Customer", "Open", "Days overdue"], final)
    out += ["", "## Corrections applied", ""]
    out += table(["Payment", "Invoice", "Applied", "Confirmed by", "Date"], applied_rows)
    out += ["", "## Needs a person", ""]
    out += [f"- {x}" for x in problems] or ["No problem rows in corrections.csv."]
    out += ["", "## Checks", "",
            f"- Bands {money(banded)} + disputed {money(disputed_total)} = "
            f"{money(banded + disputed_total)}; total open {money(total)}: "
            f"{'OK' if banded + disputed_total == total else 'FAILED'}",
            f"- Applied {money(applied_total)} + unallocated {money(unallocated_total)} = "
            f"payments received {money(received)}"]

    (HERE / "october-report.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("Wrote october-report.md")


if __name__ == "__main__":
    main()
