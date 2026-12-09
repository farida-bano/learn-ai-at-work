# Rounds

## Round 1

Reviewer: Claude, in the reviewer thread. I reviewed `work/bank-summary.md` and did not edit it.

**Note on the goal:** `work/goal.md` had not been saved when I reviewed, so I graded against the goal and five-criterion guide as shown in the writer thread. If you change the guide before saving it, re-grade against the saved version.

### Figure check against `figures.csv`

I recomputed every figure in the summary from `figures.csv`. **All of them match, and no check has failed.**

- Total owed 40,048.40 across 43 invoices: matches.
- Not yet due 19,521.96 (25 invoices); 1 to 30 days 12,722.96 (12); 31 to 60 days 5,304.66 (4); 61 to 90 days 1,414.76 (1); disputed 1,084.06 (1). The five lines add to the total.
- Overdue not in dispute 19,442.38; overdue including the dispute 20,526.44: both match.
- The disputed invoice is 33 days past its due date: matches.
- Harbourline Hotels Group: 10,211.79 across five invoices, overdue by 72, 58, 38, 29 and 5 days, 25.5 percent of the total, and the only customer in the 61 to 90 band. It is the largest customer balance. (The largest single invoice belongs to a different customer, so saying "total balance, not a single invoice" matters.)
- 17 overdue invoices not in dispute: 1 over 60 days (72), 1 at 45 to 60 (58), 3 at 36 to 38, 2 at 29, 10 under 21: all match.

Policy claims checked against the policy: terms, reminder days, hold trigger, who proposes, approves and lifts a hold, no automatic reminders, reminders stop on disputed invoices, version 4.0 and its 1 March 2026 start. All match, apart from the one wording problem in criterion 3.

### Grades

| # | Criterion | Grade |
| --- | --- | --- |
| 1 | The figures are right | **3** |
| 2 | The largest exposure is named and sized | **2** |
| 3 | The credit policy is stated correctly | **2** |
| 4 | A bank would need nothing explained | **2** |
| 5 | Fit for Rosa to sign | **2** |

**1. The figures are right: 3.** Every number matches. The summary says how bands are counted ("The table counts days from the due date."), shows what sits outside the bands (a "Not yet due" row and a separate disputed line), and the table reconciles: "| **Total owed** | **43** | **40,048.40** |".

**2. The largest exposure: 2.** It is named correctly, sized, and its basis is stated: "Our largest exposure is **Harbourline Hotels Group**, a hotel group, which owes **10,211.79** in total, about a quarter (25.5 percent) of everything owed." Grade 3 needs a comparison with the credit limit, and there is none. That is the sources rule rather than a writing fault: the guide names `customers.csv` as a source for limits, but the drafting prompt allowed only `figures.csv` and the policy, so grade 3 can't be reached as things stand.

**3. The credit policy: 2.** The rules are current and accurate (version 4.0, 30-day terms, the 7, 21, 35, 45 and 60 day steps), and it names who decides and says no reminder goes out automatically. Two things hold it at 2:
- "Only the Finance Manager can lift it, once the overdue invoice is paid or a written payment plan is agreed." Policy 4.4 says the cause of the hold must be cleared, and the cause can also be a balance over the limit, so the summary narrows the rule.
- "Of the 17 overdue invoices not in dispute, one (72 days) is past the 60-day hold point…" counts invoices. The guide asks for accounts that have reached a stage, and here that is one account, Harbourline.

**4. A bank would need nothing explained: 2.** The words are plain, "overdue" and "hold" are explained where they appear, and there are no contact or bank details. It doesn't reach 3 for three reasons:
- "The source files do not name a currency, so amounts below have no currency sign" means the bank would have to ask which currency.
- "Overdue in total is 20,526.44 if the disputed invoice is included, or 19,442.38 if it is left out." gives the bank two overdue totals after a headline that gives a third, 1,084.06 as "overdue and in dispute". A banker asking "how much is overdue?" doesn't get one number.
- It says an invoice is "past the 60-day hold point" but not whether Harbourline has been put on hold, which is the obvious next question.

**5. Fit for Rosa to sign: 2.** The total comes first, the Sources line names both files ("Sources: `step-02-three-deliverables/work/claude/figures.csv` … and `copperleaf/policies/credit-and-collections-policy.md` …"), and every figure traces. The disputed-invoice treatment and the exposure basis are labelled. It doesn't reach 3 because the hold-status gap above isn't labelled for Rosa, and I can't confirm from the text that it fits on one page (about 560 words plus a table and five bullets, which is close).

**Result:** no failed checks, and every criterion is at 2 or better, so by the guide's pass rule the draft already passes. The changes below would lift criteria 2 to 5 towards 3.

### The three changes that would most improve it

1. **Give the bank one overdue figure and one currency.** Lead with a single overdue total, say 20,526.44 with 1,084.06 of it in dispute, and drop the "included or left out" sentence. Rosa supplies the currency, and every amount carries it. This lifts criteria 4 and 5.
2. **Say what the bank will ask next about Harbourline.** Rosa should state whether Harbourline is on hold or what is being done, since neither source shows it. To compare its balance with its credit limit (criterion 2, grade 3), add `customers.csv` as a source, which is a decision for you. This lifts criteria 2, 4 and 5.
3. **Tighten two policy sentences.** Change the lift condition to "once the reason for the hold has been cleared or a written payment plan has been agreed" (policy 4.4), and count accounts as well as invoices ("one account, Harbourline, has an invoice past 60 days"). This lifts criterion 3.

### Still for you to do

Round 1 grades are an opinion. Do the human check of every figure and policy claim yourself in `work/fact-check.md`.
