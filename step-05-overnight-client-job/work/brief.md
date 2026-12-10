# Overnight job: overdue statements and draft reminders, as at Monday 2 November 2026

## Outcome
For every Copperleaf customer with at least one invoice past its due date on
2 November 2026 (disputed invoices count), a statement of the account and,
where section 5.1 of the policy calls for a written reminder, one draft.
Rosa, Finance Manager, checks and signs in the morning.

## Context
Use only these three files (and this brief):
- `step-02-three-deliverables/work/claude/figures.csv`: open invoices and days overdue
- `copperleaf/customers.csv`: customer IDs, names, credit limits, account status
- `copperleaf/policies/credit-and-collections-policy.md`: the rules

A customer's stage is the highest 5.1 threshold (7, 21, 35, 45, 60 days)
reached by its oldest overdue invoice that is not disputed.

| Stage | What to prepare |
| --- | --- |
| Under 7 | Statement only |
| 7 | Friendly reminder draft, from the Credit Controller |
| 21 | Second reminder draft, from the Credit Controller, referring to the statement |
| 35 | No letter, because the action is a phone call. List it under "Needs a person" |
| 45 | Final notice draft, with a blank signature line for the Finance Manager (5.1, 11) |
| 60 | Final notice draft listing only undisputed invoices 45 or more days overdue, with a blank signature line for the Finance Manager. Under "Needs a person", list the other overdue invoices, and a hold for the Credit Controller to propose and the Finance Manager to approve (4.3). If the limit is above 10,000, note that a person must tell the Owner the same day |

Also check each balance against the other hold trigger: more than 10 percent
over the credit limit (4.1). If it is, list it under "Needs a person" as a
possible hold.

Disputed invoices (marked "Disputed" in `age_band`) appear on the statement
marked "in dispute" and in no reminder (5.2, 6.2). Other invoices on the same
account are still chased. A customer whose only overdue invoices are disputed
gets a statement only.

## Format
One file per customer in `step-05-overnight-client-job/work/statement-pack/`,
named `<customer_id>-<short-name>.md` (lower-case short name, hyphens).

1. **Statement first:** customer name and ID, date, every open invoice
   including those not yet due (number, invoice date, due date, open amount,
   days overdue, status), total balance and total overdue. Say that it lists
   open invoices only, not payments or credits.
2. **Draft reminder below, if any:** headed "DRAFT, NOT SENT", with the stage
   and policy section it follows, addressed to "Accounts team, <customer name>".
   List undisputed invoices 7 or more days overdue, with their total, except
   where the stage table says otherwise.

Also write `statement-pack/index.md`:
- a table: customer ID, customer, balance, overdue amount, stage, reminder
  drafted (which, or none), file name
- a "Needs a person" section: each item, why, and who should decide
- a "Checks" section: the results of the checks below

## Constraints
- Draft only. Send nothing and contact nobody.
- No contact names (10.2). Sign by role, not by person.
- Do not invent bank details, fees, interest, deadlines, earlier contact or
  threats. Do not say an account is on hold.
- The approved templates (5.2) are not among the inputs. Write plain, polite
  wording and note this under "Needs a person".
- If something doesn't fit the policy or the files disagree, write it under
  "Needs a person" instead of guessing.
- This runs unattended. Don't stop to ask: record the question and carry on.
- Change only files inside `step-05-overnight-client-job/work/statement-pack/`.
  Never change README.md files or anything in `copperleaf/`.
- Never commit or push.

## Checks before finishing
- Every customer with a past-due invoice has one file and one index row.
- Each statement's invoices and totals match `figures.csv`.
- No disputed invoice, and none under 7 days overdue, appears in a reminder.
- Every reminder says "DRAFT, NOT SENT" and names its stage and section.
