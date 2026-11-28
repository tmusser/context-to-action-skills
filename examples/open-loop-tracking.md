# Open-loop tracking across sessions

## Situation

An analyst needs to remember commitments across two daily briefs without a task-management backend.

## Messy input

Monday, source M1: "I'll send the lift report to Maya by Friday," says the analyst.
Monday, M2: "I'll send the budget approval," says Sam.
Monday, M3: Jordan asks whether the analyst could refresh a dashboard. The analyst has not agreed.
Tuesday, T1: Sam writes, "The budget approval is attached; approved."
Tuesday, T2: Jordan asks, "Could we move the lift report to next Monday?" No agreement follows.
Tuesday, T3: The analyst writes, "I can send the dashboard refresh tomorrow."

Use `open-loops` on Monday, then supply Monday's ledger and Tuesday's context on the next run.

## What the skill notices

The budget obligation has evidence of completion. The report deadline has only a proposed extension. The dashboard request was not a commitment until Tuesday. The same IDs should survive the update.

## Clean output

| ID | Direction | Monday state | Tuesday proposed state | Evidence |
| --- | --- | --- | --- | --- |
| OL-001 | I owe | open; Friday | open; Friday | M1; T2 is a request only |
| OL-002 | Waiting on | open | resolved | M2 → T1 |
| OL-003 | I owe | unconfirmed | open; tomorrow relative to T3 | M3 → T3 |

Action view: send the lift report by Friday unless an authorized change is agreed; confirm the exact dashboard delivery date if the source date is unavailable. The budget item stays in the ledger history but leaves the outstanding action view.

## Source gaps

Only the pasted Monday and Tuesday extracts were reviewed. The exact dates and any other agreements are unknown. Source confidence is high for the quoted commitments, not for completeness. The proposed ledger is not saved or used to send reminders.

A generic summary of Tuesday alone could miss Monday's original report deadline. The ledger preserves it.
