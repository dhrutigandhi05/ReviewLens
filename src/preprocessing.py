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