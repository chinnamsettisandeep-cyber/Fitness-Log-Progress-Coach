# Fitness Log Progress Coach

**Live App:** https://fitness-log-progress-coach-7ngft8imwgikffed8zgnop.streamlit.app/

## 1. Project Overview
Fitness Log Progress Coach is a Streamlit web application that analyzes workout history and helps users track their fitness progress. It uses Python and pandas for workout calculations and Groq AI to generate weekly summaries and next-week training plans.

## 2. Problem Statement
People often find it difficult to track workout progress, compare weekly performance, and plan future workouts. This project provides a simple application that analyzes workout records and gives personalized progress summaries and training suggestions.

## 3. Technologies Used
- Python
- Streamlit
- Pandas
- Groq AI API
- Matplotlib
- CSV dataset

## 4. Dataset
The application accepts workout records in CSV format.

Dataset columns:
- Date
- Exercise
- Sets
- Reps
- Weight (kg)
- Duration (minutes)
- Effort (1–10)

The included sample dataset contains generated workout records for testing and demonstration.

## 5. Main Features
- Upload workout history using CSV.
- Preview workout records.
- Validate the uploaded dataset.
- Calculate weekly workout volume.
- Track personal bests.
- Count training days.
- Display workout progress charts.
- Generate AI-based weekly progress summaries.
- Create next-week workout plans.
- Check whether the suggested training volume exceeds the 10% increase limit.

## 6. AI Workflow
1. User uploads workout history.
2. Python validates the dataset.
3. Pandas calculates workout statistics and weekly progress.
4. Relevant workout information is sent to Groq AI.
5. Groq AI generates a weekly summary and next-week plan.
6. Python checks the suggested training volume.
7. The application displays the results.

## 7. AI Model
**Model:** openai/gpt-oss-120b  
**Provider:** Groq API

The AI is used for progress summaries and training plan suggestions. Workout calculations and safety checks are performed using Python.

## 8. Prompt Engineering
The project uses separate prompt files:
- `prompts/summary.txt` – Generates weekly workout progress summaries.
- `prompts/plan.txt` – Generates next-week workout plans.

The prompts provide workout statistics and guide the AI to return useful, structured results.

## 9. Testing
The project includes a test log in `test-log.md`.

Testing covers:
- Valid workout CSV files.
- Invalid or missing columns.
- Empty datasets.
- First week with no previous workout history.
- Missed workout days.
- Personal best detection.
- Weekly volume calculations.
- AI summary generation.
- AI plan generation.
- Training volume increase validation.

Test results should be recorded in `test-log.md` based on actual application behavior.

## 10. Responsible AI
- The application provides general fitness tracking and workout suggestions.
- It does not provide medical diagnosis or injury treatment.
- Users experiencing pain or injury should consult a qualified professional.
- Workout calculations are performed using Python rather than relying on AI.
- API keys are stored in environment variables or Streamlit Secrets.
- Only relevant workout data is sent to the AI service.

## 11. Future Improvements
- Add user login and workout history storage.
- Add more fitness charts and progress comparisons.
- Improve workout plan customization.
- Support additional workout tracking formats.

## 12. How to Run Locally
Install the required packages:

```bash
pip install -r requirements.txt
```

Add the Groq API key to the `.env` file.

Run the application:

```bash
streamlit run app.py
```

## 13. Project Repository
GitHub: https://github.com/chinnamsettisandeep-cyber/Fitness-Log-Progress-Coach

## 14. Live Application
https://fitness-log-progress-coach-7ngft8imwgikffed8zgnop.streamlit.app/

## Skills Learned

Through this project, I developed the following skills:

- **Python:** Data handling, validation, functions, and error handling.
- **Pandas:** CSV processing, weekly calculations, grouping, and data analysis.
- **Streamlit:** Building interactive web applications and displaying charts and tables.
- **Generative AI:** Using Groq API to generate workout summaries and plans.
- **Prompt Engineering:** Writing clear instructions and improving AI responses.
- **AI Output Validation:** Using Python to verify AI-generated plans and enforce the 10% training volume limit.
- **Testing and Debugging:** Testing edge cases, identifying bugs, and checking fixes.
- **Git and GitHub:** Version control and project submission.
- **Responsible AI:** Avoiding medical advice and validating AI output before displaying it.