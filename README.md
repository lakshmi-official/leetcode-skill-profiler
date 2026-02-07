# LeetCode Skill Profiler

An end-to-end system that analyzes LeetCode problems to infer developer skill profiles and recommend suitable job roles.

## Features
- Problem → Skill knowledge base (3000+ problems)
- Difficulty & acceptance-weighted skill inference
- User skill profiling from solved problems
- Job role recommendation using cosine similarity
- Interactive Streamlit dashboard

## Tech Stack
- Python
- Pandas, NumPy, Scikit-learn
- Streamlit
- Matplotlib

## How to Run
```bash
pip install -r requirements.txt
streamlit run app/app.py
