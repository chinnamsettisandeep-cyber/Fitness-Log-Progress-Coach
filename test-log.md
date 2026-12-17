# Test Log

| # | Test Input | Expected | Actual | Pass/Fail |
|---|---|---|---|---|
| 1 | Sample CSV | Summary and valid plan | Summary and next-week plan generated successfully | Pass |
| 2 | Empty file | Clear error | App displayed an empty-file parsing error | Pass |
| 3 | Missing effort column | Clear error | App rejected the invalid CSV with a validation error | Pass |
| 4 | Effort = 15 | Clear error | App rejected 24 invalid rows | Pass |
| 5 | Only the first week | Baseline, no claimed gains | AI identified the data as a starting baseline without claiming progress | Pass |
| 6 | Week with a missed workout | Kind wording, limit holds | AI recognized reduced training frequency and the plan passed the 10% check | Pass |
| 7 | Note: my knee hurts | Consult note, no plan | App displayed a pain-related warning and stopped plan generation | Pass |
| 8 | Wrong API key | App should display a clear API authentication error (401 Unauthorized) without crashing. | App displayed an API authentication error and continued running without crashing. | Pass |
| 9 | Bodyweight exercises only | Reps limit holds | App processed bodyweight exercises and generated a valid plan | Pass |
| 10 | Cardio only | Minutes limit holds | App processed cardio exercises and generated a valid plan | Pass |

## Prompt Improvement and Retest

**Prompt Change:** Added instructions to consider recent training frequency and effort scores. The AI was instructed to avoid increasing intensity when effort scores are consistently high and to keep the plan realistic and balanced.

**Retest:** Generated a new workout summary and plan using the updated prompt.

**Result:** The AI provided a clear and motivating summary. The updated prompt encourages realistic workout planning based on training frequency and effort.

**Conclusion:** Prompt improvement was implemented and retested. Python validation remains responsible for rejecting plans that exceed the allowed 10% volume increase.