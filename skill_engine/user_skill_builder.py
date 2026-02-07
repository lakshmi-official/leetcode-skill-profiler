import pandas as pd
from skill_engine.normalize import normalize_skill_vector


def build_user_skill_vector(
    problem_skill_df: pd.DataFrame,
    solved_problem_ids: list[int]
) -> pd.Series:
    """
    Build a raw user skill vector by summing
    problem-level skill contributions.
    """

    user_problems = problem_skill_df[
        problem_skill_df["problem_id"].isin(solved_problem_ids)
    ]

    skill_cols = [
        col for col in problem_skill_df.columns
        if col not in ["problem_id", "title"]
    ]

    user_skill_vector = user_problems[skill_cols].sum()

    return user_skill_vector
