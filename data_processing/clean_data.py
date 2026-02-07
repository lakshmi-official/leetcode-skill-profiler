import pandas as pd

DIFFICULTY_MAP = {
    "Easy": 1,
    "Medium": 2,
    "Hard": 3
}

def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    # Drop duplicates
    df = df.drop_duplicates(subset=["id"])

    # Drop rows without tags
    df = df.dropna(subset=["topic_tags"])

    # Normalize difficulty
    df["difficulty_level"] = df["difficulty"].map(DIFFICULTY_MAP)

    # Convert acceptance rate to float
    df["acceptance"] = (
        df["acceptance"]
        .astype(str)
        .str.replace("%", "")
        .astype(float) / 100
    )

    # Fill missing numerical columns
    numeric_cols = [
        "accepted", "submission", "likes",
        "dislikes", "discussion_count", "solution"
    ]
    df[numeric_cols] = df[numeric_cols].fillna(0)

    print("Dataset cleaned")
    return df


if __name__ == "__main__":
    df = pd.read_csv("C:\\Users\\Radha\\Documents\\Projects\\leetcode-skill-profiler\\data\\leetcode_problems.csv")
    df = clean_dataset(df)
    print(df[["title", "difficulty", "acceptance"]].head())
