import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/raw")
OUTPUT_PATH = Path("data/processed")

LABEL_MAP = {
    "PD": "bug_report",
    "FR": "feature_request",
    "UE": "user_experience",
    "RT": "general_rating"
}

def clean_text(text):
    if pd.isna(text):
        return ""

    text = " ".join(text.split())
    return text

def preprocess_maalej():
    df = pd.read_excel(DATA_PATH / "Maalej Dataset.xlsx")
    df = df[["id_num", "review", "task", "rating", "appId", "dataSource"]].copy()

    df = df.rename(columns={
        "id_num": "record_id",
        "review": "review_text",
        "task": "category",
        "appId": "app_id",
        "dataSource": "source"
    })

    df["review_text"] = df["review_text"].apply(clean_text)
    df["category"] = df["category"].map(LABEL_MAP)

    # remove missing labels and empty reviews
    df = df.dropna(subset=["category"])
    df = df[df["review_text"].str.contains(r"[^\W_]", na=False)].copy()

    # make temp key for finding duplicates
    df["text_key"] = df["review_text"].str.casefold()

    # find identical reviews with different labels
    label_counts = df.groupby("text_key")["category"].transform("nunique")

    print("Conflicting label rows:", (label_counts > 1).sum())
    df = df[label_counts == 1].copy()
    df = df.drop_duplicates(subset=["text_key"])
    df = df.drop(columns=["text_key"])
    return df.reset_index(drop=True)