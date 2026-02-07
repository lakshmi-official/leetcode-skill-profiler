import pandas as pd
from collections import defaultdict

SKILL_MAP = {
    "data_structures": [
        "array", "hash table", "linked list",
        "stack", "queue", "heap"
    ],
    "algorithms": [
        "binary search", "greedy", "divide and conquer"
    ],
    "dynamic_programming": ["dynamic programming"],
    "graphs": [
        "graph", "breadth-first search",
        "depth-first search", "shortest path"
    ],
    "trees": [
        "tree", "binary tree", "binary search tree"
    ],
    "math_logic": ["math", "bit manipulation"]
}
def build_problem_skill_matrix(df: pd.DataFrame) -> pd.DataFrame:
    rows = []

    for _, row in df.iterrows():
        skill_vector = defaultdict(float)

        for skill, tags in SKILL_MAP.items():
            for tag in row["parsed_tags"]:
                if tag in tags:
                    weight = row["difficulty_level"] * (1 - row["acceptance"])
                    skill_vector[skill] += weight

        skill_vector["problem_id"] = row["id"]
        skill_vector["title"] = row["title"]

        rows.append(skill_vector)

    skill_df = pd.DataFrame(rows).fillna(0)
    print("Problem-skill matrix built")
    return skill_df
    
if __name__ == "__main__":
    import os
    from clean_data import clean_dataset
    from tag_processing import normalize_tags
    df = pd.read_csv("C:\\Users\\Radha\\Documents\\Projects\\leetcode-skill-profiler\\data\\leetcode_problems.csv")
    df = clean_dataset(df)
    df = normalize_tags(df)
    skill_matrix = build_problem_skill_matrix(df)
    os.makedirs("C:\\Users\\Radha\\Documents\\Projects\\leetcode-skill-profiler\\data", exist_ok=True)
    output_path = "C:\\Users\\Radha\\Documents\\Projects\\leetcode-skill-profiler\\data\\problem_skill_matrix.csv"
    skill_matrix.to_csv(output_path, index=False)
    print(f"\nProblem-skill matrix saved to {output_path}")
    print(skill_matrix.head())

skill_matrix.to_csv(
    "C:\\Users\\Radha\\Documents\\Projects\\leetcode-skill-profiler\\data\\problem_skill_matrix.csv",
    index=False
)
