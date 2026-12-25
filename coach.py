"""All numbers are computed here with pandas, never by the LLM."""
import re
import pandas as pd

COLS = ["date", "exercise", "sets", "reps", "weight_kg", "duration_min", "effort"]
LIMIT = 1.10
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
KINDS = {"weighted": "kg lifted", "bodyweight": "reps", "cardio": "minutes"}

PAIN = re.compile(
    r"\b(pain\w*|hurt\w*|injur\w*|ach(e|es|ing)|sore\w*|sprain\w*|strain\w*|swell\w*|swollen|dizz\w*)\b",
    re.I
)


def volume(df):
    """weighted: sets*reps*kg | bodyweight: sets*reps | cardio: minutes"""
    reps = df.sets * df.reps
    return (reps * df.weight_kg).where(
        df.kind == "weighted",
        reps.where(df.kind == "bodyweight", df.duration_min)
    )


def prepare(raw):
    df = raw.rename(columns=lambda c: str(c).strip().lower())

    missing = [c for c in COLS if c not in df.columns]
    if missing:
        raise ValueError("Missing columns: " + ", ".join(missing))

    if df.empty:
        raise ValueError("The file has no rows.")

    df = df[COLS].copy()
    df["date"] = pd.to_datetime(df.date, errors="coerce", format="mixed")

    for c in COLS[2:]:
        df[c] = pd.to_numeric(df[c], errors="coerce")

    df[["sets", "reps", "weight_kg", "duration_min"]] = (
        df[["sets", "reps", "weight_kg", "duration_min"]].fillna(0)
    )

    bad = (
        df.date.isna()
        | df.exercise.isna()
        | ~df.effort.between(1, 10)
        | (df[["sets", "reps", "weight_kg", "duration_min"]] < 0).any(axis=1)
    )

    if bad.any():
        raise ValueError(
            f"{bad.sum()} row(s) have a bad date, exercise, number or effort (1-10)."
        )

    df["exercise"] = df.exercise.astype(str).str.strip()

    # Reject empty exercise names
    bad_exercise = df["exercise"].eq("")
    if bad_exercise.any():
        raise ValueError(
            f"{bad_exercise.sum()} row(s) have an empty exercise name."
        )

    heaviest = df.groupby("exercise")[["weight_kg", "sets"]].transform("max")

    df["kind"] = "bodyweight"
    df.loc[heaviest.weight_kg > 0, "kind"] = "weighted"
    df.loc[heaviest.sets == 0, "kind"] = "cardio"

    df["volume"] = volume(df)
    df["week"] = df.date.dt.to_period("W-SUN").dt.start_time

    return df


def weekly(df):
    table = df.pivot_table(
        index="week", columns="kind", values="volume", aggfunc="sum"
    )
    table = table.reindex(columns=list(KINDS))

    table["days_trained"] = df.groupby("week").date.apply(
        lambda d: d.dt.date.nunique()
    )

    every_week = pd.date_range(
        df.week.min(), df.week.max(), freq="7D", name="week"
    )

    return table.reindex(every_week).fillna(0)


def personal_bests(df):
    return df.groupby("exercise")[
        ["weight_kg", "reps", "duration_min"]
    ].max().reset_index()


def check_plan(plan, df):
    """Returns (plan table, comparison table). Raises ValueError to reject a plan."""
    if not isinstance(plan, list) or not plan:
        raise ValueError("Plan is empty or not a list.")

    kinds = df.groupby("exercise").kind.first()
    best = df.groupby("exercise").weight_kg.max()
    rows = []

    for item in plan:
        try:
            row = {"day": item["day"], "exercise": item["exercise"]}

            for c in ["sets", "reps", "weight_kg", "duration_min"]:
                value = float(
                    item.get(c, 0) if c in ("weight_kg", "duration_min") else item[c]
                )

                if not 0 <= value < 10000:
                    raise ValueError

                row[c] = value

        except (KeyError, TypeError, ValueError, AttributeError):
            raise ValueError(f"Invalid plan row: {item}")

        name = row["exercise"]

        if row["day"] not in DAYS or name not in kinds.index:
            raise ValueError(f"Unknown day or exercise: {row['day']}, {name}")

        row["kind"] = kinds[name]

        needed = {
            "weighted": ["sets", "reps", "weight_kg"],
            "bodyweight": ["sets", "reps"],
            "cardio": ["duration_min"]
        }[row["kind"]]

        if any(row[c] <= 0 for c in needed):
            raise ValueError(f"{name} needs positive {', '.join(needed)}.")

        if row["weight_kg"] > best[name] * LIMIT:
            raise ValueError(f"{name}: weight jumps more than 10% above your best.")

        rows.append(row)

    table = pd.DataFrame(rows)

    last = df[df.week == df.week.max()].groupby("kind").volume.sum()
    planned = volume(table).groupby(table.kind).sum()

    compare = pd.DataFrame({
        "last_week": last,
        "planned": planned
    }).fillna(0)

    compare["max_allowed"] = compare.last_week * LIMIT

    over = compare[compare.planned > compare.max_allowed + 1e-6]

    if not over.empty:
        raise ValueError("Over the 10% limit for: " + ", ".join(over.index))

    return table.drop(columns="kind"), compare.round(1)