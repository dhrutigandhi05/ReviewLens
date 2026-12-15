import time
import pandas as pd
from google_play_scraper import Sort, reviews

APPS = {
    "Spotify": "com.spotify.music",
    "Netflix": "com.netflix.mediaclient",
    "Instagram": "com.instagram.android",
    "TikTok": "com.zhiliaoapp.musically",
    "Discord": "com.discord",
    "ChatGPT": "com.openai.chatgpt",
    "Uber": "com.ubercab",
    "Amazon": "com.amazon.mShop.android.shopping"
}

COLUMNS = [
    "app_name",
    "app_id",
    "reviewId",
    "content",
    "score",
    "at",
    "reviewCreatedVersion",
    "thumbsUpCount"
]

def collect_reviews(app_id, count=1000):
    result, _ = reviews(
        app_id,
        lang="en",
        country="us",
        sort=Sort.NEWEST,
        count=count
    )

    df = pd.DataFrame(result)
    df["app_id"] = app_id

    return df

if __name__ == "__main__":
    all_reviews = []

    for app_name, app_id in APPS.items():
        print(f"Collecting {app_name} reviews...")
        df = collect_reviews(app_id)
        df["app_name"] = app_name
        df = df.reindex(columns=COLUMNS)
        all_reviews.append(df)
        print(f"Collected {len(df)} reviews")
        time.sleep(2)

    final_df = pd.concat(all_reviews, ignore_index=True)
    final_df.to_csv("data/raw/app_reviews.csv", index=False)
    print("\nDataset shape:", final_df.shape)
    print(final_df["app_name"].value_counts())
    print("\nReviews saved successfully")