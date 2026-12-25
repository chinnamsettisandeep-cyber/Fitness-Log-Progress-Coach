import sys
sys.path.append(".")

import pandas as pd
import coach

data = {
    "date": ["2026-12-01"],
    "exercise": [" "],
    "sets": [3],
    "reps": [10],
    "weight_kg": [20],
    "duration_min": [0],
    "effort": [5]
}

df = pd.DataFrame(data)

try:
    coach.prepare(df)
    print("TEST FAILED: Empty exercise name was accepted.")
except ValueError as e:
    print("TEST PASSED:", e)