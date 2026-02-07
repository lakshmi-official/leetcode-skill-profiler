import sys
import os

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "C:\\Users\\Radha\\Documents\\Projects\\leetcode-skill-profiler"))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)
import streamlit as st
import pandas as pd

from utils import get_user_profile, get_job_recommendations
from charts import plot_skill_radar

st.set_page_config(page_title="LeetCode Skill Profiler", layout="centered")

st.title(" LeetCode Skill Profiler")
st.write(
    "Analyze problem-solving skills from solved LeetCode problems "
    "and get job role recommendations."
)

# Load problem-skill matrix
@st.cache_data
def load_problem_skill_matrix():
    return pd.read_csv("C:\\Users\\Radha\\Documents\\Projects\\leetcode-skill-profiler\\data\\problem_skill_matrix.csv")

problem_skill_df = load_problem_skill_matrix()

# User input
st.subheader(" Enter Solved Problem IDs")
ids_input = st.text_input(
    "Comma-separated problem IDs (e.g., 1,2,3,4,5)"
)

if ids_input:
    try:
        solved_ids = [int(x.strip()) for x in ids_input.split(",")]

        raw_vec, norm_vec = get_user_profile(
            problem_skill_df,
            solved_ids
        )

        st.subheader(" Skill Distribution")
        st.dataframe(
            (norm_vec * 100)
            .round(2)
            .rename("Percentage (%)")
        )

        fig = plot_skill_radar(norm_vec)
        st.pyplot(fig)

        st.subheader(" Job Recommendations")
        jobs = get_job_recommendations(norm_vec)

        for i, (job, score) in enumerate(jobs, 1):
            st.write(f"**{i}. {job}** — Match Score: `{score:.2f}`")

    except Exception as e:
        st.error(f"Error processing input: {e}")
