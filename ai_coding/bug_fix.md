# AI Coding: Bug Identification and Fix

**Student Name:** Chinnamsetti Sandeep Sobhan  
**Project:** AI-33 Fitness Log Progress Coach

## 1. Purpose

I used Generative AI to review my Python code, identify a validation bug, suggest a fix, and help me test the corrected program.

## 2. Bug Identified

The `prepare()` function in `coach.py` validated missing exercise values but did not reject exercise names containing only spaces.

For example, a CSV row containing `" "` as the exercise name could pass validation.

This could create an empty exercise category in the workout analysis.

## 3. Original Code

```python
df["exercise"] = df.exercise.astype(str).str.strip()
```

The original code removed surrounding spaces but did not check whether the exercise name was empty afterward.

## 4. Corrected Code

```python
df["exercise"] = df.exercise.astype(str).str.strip()

bad_exercise = df["exercise"].eq("")
if bad_exercise.any():
    raise ValueError(
        f"{bad_exercise.sum()} row(s) have an empty exercise name."
    )
```

## 5. Test Input

```python
data = {
    "date": ["2026-12-01"],
    "exercise": [" "],
    "sets": [3],
    "reps": [10],
    "weight_kg": [20],
    "duration_min": [0],
    "effort": [5]
}
```

## 6. Expected Result

The program should reject the row because the exercise name is empty after removing spaces.

## 7. Actual Result

The test produced:

`TEST PASSED: 1 row(s) have an empty exercise name.`

## 8. Conclusion

The bug was fixed by adding an empty exercise-name validation check. I tested the change with a Python test file and confirmed that the program correctly rejects the invalid row.

This exercise helped me understand how Generative AI can assist with code review, bug identification, and testing. I also learned that AI-generated code should be tested before accepting it.