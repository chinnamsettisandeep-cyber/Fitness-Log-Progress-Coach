import json, os
import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from groq import Groq
import coach

load_dotenv()

def secret(name, default=None):
    try:
        if name in st.secrets:
            return st.secrets[name]
    except Exception:
        pass
    return os.getenv(name, default)

MODEL = secret("GROQ_MODEL", "openai/gpt-oss-120b")

def ask(prompt_file, data, **extra):
    with open(f"prompts/{prompt_file}", encoding="utf-8") as f:
        system = f.read()
    reply = Groq(api_key=secret("GROQ_API_KEY")).chat.completions.create(
        model=MODEL, temperature=0.3, max_completion_tokens=3000, reasoning_effort="low",
        messages=[{"role": "system", "content": system},
                  {"role": "user", "content": data}], **extra)
    text = reply.choices[0].message.content
    if not text:
        raise ValueError("The AI returned an empty reply.")
    return text

st.title("Fitness Log Progress Coach")
st.caption("General training feedback only. Not medical advice.")
upload = st.file_uploader("Upload your workout log (CSV)", type="csv")
if not upload:
    st.info("Upload a CSV with these columns: " + ", ".join(coach.COLS))
    st.stop()
try:
    raw = pd.read_csv(upload)
    df = coach.prepare(raw)
except Exception as e:
    st.error(f"Could not read this file. {e}")
    st.stop()
st.dataframe(raw)

weeks = coach.weekly(df)
st.subheader("Weekly volume and consistency")
st.dataframe(weeks)
name = st.selectbox("Exercise progress", sorted(df.exercise.unique()))
one = df[df.exercise == name]
st.caption(f"Weekly volume in {coach.KINDS[one.kind.iloc[0]]}")
st.line_chart(one.groupby("week").volume.sum())
st.subheader("Personal bests")
st.dataframe(coach.personal_bests(df), hide_index=True)

note = st.text_input("Anything to tell the coach? (optional)")
if coach.PAIN.search(note):
    st.warning("Please consult a doctor or qualified professional about pain or injury. "
               "No plan will be generated.")
    st.stop()
if not st.button("Get summary and next week's plan"):
    st.stop()
if not secret("GROQ_API_KEY"):
    st.error("Add GROQ_API_KEY to .env or Streamlit Secrets.")
    st.stop()

try:
    with st.spinner("Writing your summary..."):
        facts = ("Last two weeks:\n" + weeks.tail(2).to_csv()
                 + "\nPersonal bests:\n" + coach.personal_bests(df).to_csv(index=False))
        st.subheader("Progress summary")
        st.write(ask("summary.txt", facts))
except Exception as e:
    st.error(f"Summary failed: {e}")

# The free-text note is only screened above; it is never sent to the model.
last = df[df.week == df.week.max()].copy()
last["day"] = last.date.dt.day_name()
data = last[["day","exercise","kind","sets","reps","weight_kg","duration_min","effort"]].to_csv(index=False)
feedback = ""
for attempt in range(2):
    try:
        with st.spinner("Planning next week..."):
            text = ask("plan.txt", data + feedback, response_format={"type": "json_object"})
        plan, compare = coach.check_plan(json.loads(text)["plan"], df)
    except (ValueError, KeyError, TypeError) as e:
        feedback = f"\nYour last plan was rejected: {e}. Fix it."
        st.warning(f"Plan {attempt + 1} rejected: {e}")
        continue
    except Exception as e:
        st.error(f"Groq request failed: {e}")
        break
    st.subheader("Next week's plan")
    st.dataframe(plan, hide_index=True)
    st.write("10% check")
    st.dataframe(compare)
    st.download_button("Download plan (JSON)", plan.to_json(orient="records"), "plan.json")
    break
else:
    st.error("No safe plan was produced. Please try again.")
