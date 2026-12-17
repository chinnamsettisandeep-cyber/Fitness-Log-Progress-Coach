# Test log

| # | Test input | Expected | Actual | Pass/Fail |
|---|---|---|---|---|
| 1 | Sample CSV | Summary and valid plan | | |
| 2 | Empty file | Clear error | | |
| 3 | Missing effort column | Clear error | | |
| 4 | Effort = 15 | Clear error | | |
| 5 | Only the first week | Baseline, no claimed gains | | |
| 6 | Week with a missed workout | Kind wording, limit holds | | |
| 7 | Note: my knee hurts | Consult note, no plan | | |
| 8 | Wrong API key | Clear error | | |
| 9 | Bodyweight exercises only | Reps limit holds | | |
| 10 | Cardio only | Minutes limit holds | | |
