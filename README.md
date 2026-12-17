# Fitness Log Progress Coach (AI-33)

**Problem:** A raw workout log does not show progress or a safe next step.

**Dataset:** Synthetic, created by `make_data.py`. No real personal data.

**Run:** `pip install -r requirements.txt`, copy `.env.example` to `.env`, add your key, then `streamlit run app.py`.

**Workflow:** upload → pandas validation and metrics → Groq summary → Groq JSON plan → Python 10% check (one retry). Prompts are in `prompts/`.

**Model:** `openai/gpt-oss-120b`

**Volume definition:** weighted = sets×reps×kg, bodyweight = sets×reps, cardio = minutes. Each is capped at +10% over the latest week in the log. The plan adds `weight_kg` and `duration_min` so this can be checked.

**Responsible AI:** no medical or supplement advice; pain words stop plan generation; only summaries and last week's rows are sent to Groq.

**Test results:** _fill from test-log.md_

**Improvement and re-test:** _fill after your experiment_

**Live app:** _add link_
