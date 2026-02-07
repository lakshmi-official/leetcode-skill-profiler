import pandas as pd

def load_leetcode_dataset(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    print("Dataset loaded successfully")
    print("Shape:", df.shape)
    return df


if __name__ == "__main__":
    df = load_leetcode_dataset("C:\\Users\\Radha\\Documents\\Projects\\leetcode-skill-profiler\\data\\leetcode_problems.csv")
    print(df.head())
