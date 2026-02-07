import pandas as pd
from job_matcher.job_profiles import JOB_PROFILES
from job_matcher.similarity import cosine_similarity


def recommend_jobs(user_skill_vector: pd.Series, top_k=3):
    scores = []

    for job, profile in JOB_PROFILES.items():
        user_vec = []
        job_vec = []

        for skill in profile.keys():
            user_vec.append(user_skill_vector.get(skill, 0))
            job_vec.append(profile[skill])

        similarity = cosine_similarity(user_vec, job_vec)
        scores.append((job, similarity))

    scores.sort(key=lambda x: x[1], reverse=True)
    return scores[:top_k]
