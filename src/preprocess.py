import pandas as pd
import numpy as np
from pathlib import Path

def get_raw(raw_dir="data/raw"):
    raw_path = Path(raw_dir)
    csv_files = list(raw_path.glob("crypto_market_data_*.csv"))

    if not csv_files:
        raise FileNotFoundError("No csv file found in data/raw.")
    
    latest_file = max(csv_files, key=lambda file: file.stat().st_mtime)
    return latest_file

def simulate_sentiment(row):
    
    # Simulated social Media Sentiment, real app would use scraping.
    

    price_change = row["price_change_percentage_24h"]
    volume = row["total_volume"]

    base_sentiment = 0

    if price_change > 5:
        base_sentiment += 0.5
    elif price_change > 0:
        base_sentiment += 0.2
    elif price_change < -5:
        base_sentiment -= 0.5
    else:
        base_sentiment -= 0.2
    
    if volume > row["average_volume"]:
        base_sentiment += 0.1
    
    noise = np.random.uniform(-0.15, 0.15)

    sentiment = base_sentiment + noise

    return round(max(-1, min(1, sentiment)), 2)

def preprocess():
    input_file = get_raw() #SKULL EMOJI
    
    df = pd.read_csv(input_file)

    # way to keep only useful columns
    selected_columns = [
        "id",
        "symbol",
        "name",
        "current_price",
        "market_cap",
        "total_volume",
        "price_change_percentage_24h"
    ]

    df = df[selected_columns]

    # Remove rows if missing important values
    df = df.dropna(subset=[
        "current_price",
        "market_cap",
        "total_volume",
        "price_change_percentage_24h"
    ])

    df = df.drop_duplicates(subset=["id"])

    numeric_columns = [
        "current_price",
        "market_cap",
        "total_volume",
        "price_change_percentage_24h",
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df = df.dropna(subset=numeric_columns)

    df["average_volume"] = df["total_volume"].mean()

    df["sentiment_score"] = df.apply(simulate_sentiment, axis=1)

    # target vars: 1= positive 24h trend, 0= neg or neutral trend
    df["trend"] = (df["price_change_percentage_24h"] > 0).astype(int)

    final_columns = [
        "id",
        "symbol",
        "name",
        "current_price",
        "market_cap",
        "total_volume",
        "price_change_percentage_24h",
        "sentiment_score",
        "trend"
    ]

    cleaned_df = df[final_columns]

    output_dir = Path("data/processed")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "cleaned_crypto_data.csv"
    cleaned_df.to_csv(output_file, index=False)

    print(f"Cleaned dataset saved to: {output_file}")
    print(cleaned_df.head())


if __name__ == "__main__":
    preprocess()