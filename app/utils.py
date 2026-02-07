import pandas as pd

from skill_engine.user_skill_builder import build_user_skill_vector
from skill_engine.normalize import normalize_skill_vector
from job_matcher.recommend_jobs import recommend_jobs


def get_user_profile(problem_skill_df: pd.DataFrame, solved_ids: list[int]):
    """
    Build raw and normalized user skill vectors
    """
    raw_vector = build_user_skill_vector(
        problem_skill_df,
        solved_ids
    )

    normalized_vector = normalize_skill_vector(raw_vector)

    return raw_vector, normalized_vector


def get_job_recommendations(skill_vector, top_k=3):
    """
    Return top-k job recommendations
    """
    return recommend_jobs(skill_vector, top_k)
