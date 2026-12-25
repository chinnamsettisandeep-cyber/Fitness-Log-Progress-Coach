# Generative AI Portfolio – Prompt Templates

**Student Name:** Chinnamsetti Sandeep Sobhan  
**Project:** AI-33 Fitness Log Progress Coach  
**Course:** Generative AI  

## Introduction

This document contains five prompt examples showing how I improved my instructions to Generative AI. Each example includes an initial prompt, an improved prompt, and a quality score.

## Prompt 1: Workout Progress Summary

**Before:**
> Summarize my workout data.

**After:**
> Act as a fitness log assistant. Analyze the workout data provided. Summarize weekly training volume, workout frequency, and personal bests. Compare the latest week with the previous week when data is available. Use only the supplied data, avoid making up statistics, and keep the summary simple and encouraging. Do not provide medical advice.

**Improvement:** Added a role, specific analysis requirements, data accuracy rules, and safety instructions.

**Quality Score:** Before: 2/5 | After: 5/5

## Prompt 2: Next-Week Workout Plan

**Before:**
> Create a workout plan for next week.

**After:**
> Create a next-week workout plan using only the exercises and training information in the supplied workout log. Return valid JSON containing day, exercise, sets, and reps. Keep rest days realistic and avoid sudden increases in training volume. The Python program will independently validate the plan and reject any plan that exceeds the permitted 10% weekly volume increase. Do not provide medical, injury, or supplement advice.

**Improvement:** Added data restrictions, output format, safety instructions, and a validation requirement handled by Python.

**Quality Score:** Before: 2/5 | After: 5/5

## Prompt 3: Explain a Programming Bug

**Before:**
> Find the bug in my Python code.

**After:**
> Review the Python code I provide. Identify the bug, explain why it happens in beginner-friendly English, and suggest the smallest correct fix. Show the corrected code and provide one test input with the expected output. Do not rewrite unrelated parts of the program.

**Improvement:** Asked for the cause, a simple fix, and a test while avoiding unnecessary code changes.

**Quality Score:** Before: 2/5 | After: 5/5

## Prompt 4: Create a Project README

**Before:**
> Write a README for my project.

**After:**
> Create a clear GitHub README for my Fitness Log Progress Coach project. Include the problem statement, project features, technologies used, dataset details, AI workflow, model name, setup instructions, test results, responsible AI rules, and live application link. Use simple English and Markdown headings. Do not claim features or test results that have not been verified.

**Improvement:** Specified the README structure, project details, writing style, and accuracy requirements.

**Quality Score:** Before: 2/5 | After: 5/5

## Prompt 5: Weekly Project Reflection

**Before:**
> Write a reflection about my AI project.

**After:**
> Help me write a student reflection about developing the Fitness Log Progress Coach. Cover what I learned about Python, pandas, Streamlit, prompt engineering, and AI output validation. Discuss challenges, how I tested the application, what AI can get wrong, and how I used Python rules to check AI-generated plans. Use simple first-person English and avoid inventing experiences.

**Improvement:** Added reflection topics, first-person style, and a rule against inventing personal experiences.

**Quality Score:** Before: 2/5 | After: 5/5

## Conclusion

I learned that clear prompts produce more useful and structured AI responses. Adding context, specific requirements, output formats, and safety rules helps improve results. AI output still needs to be checked, especially when calculations and safety limits are involved.