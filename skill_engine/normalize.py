import pandas as pd

def normalize_skill_vector(skill_vector: pd.Series) -> pd.Series:
    total = skill_vector.sum()

    if total == 0:
        return skill_vector

    return skill_vector / total
