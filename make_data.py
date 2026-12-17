"""Creates the synthetic sample log (no real personal data)."""
import pandas as pd

PLAN = {0: [("Squat",3,8,40,0),("Push-up",3,10,0,0),("Run",0,0,0,20)],
        1: [("Bench Press",3,8,30,0),("Plank Jacks",3,15,0,0),("Cycling",0,0,0,25)],
        3: [("Deadlift",3,6,50,0),("Pull-up",3,4,0,0),("Run",0,0,0,22)],
        5: [("Squat",3,8,40,0),("Push-up",3,10,0,0),("Cycling",0,0,0,30)]}
rows = []
for week in range(8):
    for day, items in PLAN.items():
        if week == 4 and day == 3:   # one missed workout
            continue
        date = pd.Timestamp("2026-10-19") + pd.Timedelta(weeks=week, days=day)
        for name, sets, reps, kg, mins in items:
            rows.append([date.date(), name, sets, reps + (week // 3 if sets else 0),
                         kg + (2.5 * (week // 2) if kg else 0),
                         mins + (week // 2 if mins else 0), 5 + (week + day) % 4])
cols = ["date","exercise","sets","reps","weight_kg","duration_min","effort"]
pd.DataFrame(rows, columns=cols).to_csv("data/workout_log.csv", index=False)
