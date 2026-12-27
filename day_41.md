# AI-Assisted Test Design
## Test table to compare my predictions against AI suggestions and the actual results

| # | ID to try    | My Predictions    |AI Suggestions | Actual Results    |
|----|------|-----|--------|-------|
| 1.    | ""(blank) | Reject    | Reject    | Accept    |
| 2.    | "  "(spaces only) | Reject    | Reject    | Accept    |
| 3.    | "L001" (duplicate)    | Reject    | Reject    | Reject    |
| 4.    | "l001" (small letter) | Reject    | Reject    | Accept    |
| 5.    | " L001 " (extra spaces)   | Reject    | Reject    | Accept    |

## Disagreements
#### My predictions and the AI suggestions said all five IDs would be rejected. The actual results only rejected "L001".
| ID    | Why it was accepted   |
|-------|-----------------------|
| ""    | The function does not check for a blank ID    |
| spaces only   | The function does not check for a blank ID    |
| 'l001'    | Capital and small letters are treated as different    |
| ' L001 '  | Extra spaces are not removed  |

### What I want
#### Blank IDs should be rejected. Capitals and extra spaces should not create a new ID.

### Status
##### day_33.py has not been fixed yet.