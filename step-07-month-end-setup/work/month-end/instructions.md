# Copperleaf month-end receivables report: standing instructions

## Inputs
Paths are from the repository root.

- `copperleaf/invoices.csv`
- `copperleaf/payments-week-44.csv`
- `copperleaf/customers.csv`
- `copperleaf/policies/credit-and-collections-policy.md` (version 4.0, effective 1 March 2026)
- `step-07-month-end-setup/work/month-end/corrections.csv`

Use no other file as a source, including anything in `copperleaf/archive/` or `copperleaf/emails/`.

## Run date
Each run is given a run date. If none is given, stop and ask.

## Applying payments (policy 8.1)
1. An invoice's open amount is `amount` minus `amount_paid`.
2. Apply confirmed rows in `corrections.csv` first.
3. Then take the other payments in order of date received, then payment ID. Apply one only when the payer name, reference and amount all match exactly one open, undisputed invoice. The payer must be that invoice's customer, and the amount must equal its open amount.
4. Hold every other payment, in full, as unallocated. Never guess, split or part-apply a payment.
5. An invoice that has been fully paid cannot take a second payment.

## Corrections
- A row counts only if all of `payment_id`, `invoice_no`, `confirmed_by` and `date` are filled in.
- Apply no more than the invoice's open amount or the payment's remaining money. Any money left over stays unallocated, and any amount still owed stays open.
- One payment may have several rows, one for each invoice.
- If a row names an unknown payment or invoice, don't apply it. List it for a person to check.

## Ageing
- Age every open invoice from its due date to the run date.
- Bands: not yet due (including due on the run date), 1-30, 31-60, 61-90, over 90 days overdue.
- Keep disputed invoices out of the bands and show them separately. They still count in total open.

## Output
- At the top, state the run date, the input files used and the policy version.
- Name customers by name or ID. Leave out contact details.

## Limits
- Draft only. Send nothing and contact nobody.
- Don't change any input file. Don't place or lift holds; list them for a person to decide.
- Never commit or push.
