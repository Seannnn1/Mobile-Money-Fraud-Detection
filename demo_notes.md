# Demo testing notes

Date: 23 December 2026
File tested: Demo.html (alert threshold 1.70%)

## Results

| Test | Result | Score | Actual label |
|---|---|---|---|
| Example 1, unedited | No alert | 0.00% | Genuine |
| Example 2, unedited | Review needed | 100.00% | Fraud |
| Example 3, unedited | No alert | 0.00% | Fraud |
| Example 4, unedited | Review needed | 2.72% | Genuine |
| Example 2, amount changed to 500000 | Review needed | 48.75% | Hidden |
| Own payment A | No alert | 0.00% | Hidden |
| Own payment B | Review needed | 88.75% | Hidden |
| Example 2 again, after switching examples to reset | Review needed | 100.00% | Fraud |

Own payment A: transfer of 200, sender 1200 to 1000, recipient 560 to 760.
Own payment B: transfer of 1600000, sender 1600000 to 0, recipient 0 to 1600000.

## What we noticed

- All four unedited examples gave the outcomes we expected: no alert, alert, no alert, alert.
- Example 3 is a fraud the model missed. Example 4 is a genuine payment it flagged by mistake.
- The actual label disappears when any value is edited. This is intended, because an edited payment has no known outcome.
- Without a label, a score is only an estimate. The scores for payments A and B do not prove that they are genuine or fraudulent.

## Fixes and suggestions

- No code was changed.
- To bring the label back, choose a different example, then return to the one you want.
- Suggestion: show a short message such as "Edited payment, no known label" so users know why the label is missing.
