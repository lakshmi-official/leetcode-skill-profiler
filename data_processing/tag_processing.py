import ast
import pandas as pd

def parse_tags(tag_value):
    if isinstance(tag_value, list):
        return tag_value

    try:
        return ast.literal_eval(tag_value)
    except Exception:
        return [tag.strip() for tag in str(tag_value).split(",")]


def normalize_tags(df: pd.DataFrame) -> pd.DataFrame:
    df["parsed_tags"] = df["topic_tags"].apply(parse_tags)
    df["parsed_tags"] = df["parsed_tags"].apply(
        lambda tags: [t.strip().lower() for t in tags]
    )
    print("Tags normalized")
    return df


if __name__ == "__main__":
    df = pd.read_csv("C:\\Users\\Radha\\Documents\\Projects\\leetcode-skill-profiler\\data\\leetcode_problems.csv")
    df = normalize_tags(df)
    print(df["parsed_tags"].head())
