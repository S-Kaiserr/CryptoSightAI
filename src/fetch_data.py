import requests
import pandas as pd
from dotenv import load_dotenv
import os
from datetime import datetime
from pathlib import Path

load_dotenv()

API_KEY = os.getenv("COINGECKO_API_KEY")


def fetch_data():
   

    url = "https://api.coingecko.com/api/v3/coins/markets"

    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": 25,
        "page": 1,
        "sparkline": "false",
        "price_change_percentage": "24h"
    }

    headers = {
        "x_cg_demo_api_key": API_KEY
    }

    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()

    data = response.json()

    df = pd.DataFrame(data)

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

    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)

    today = datetime.now().strftime("%Y-%m-%d")
    output_file = output_dir / f"crypto_market_data_{today}.csv"

    df.to_csv(output_file, index=False)

    print(f"Saved crypto market data to: {output_file}")
    print(df.head())


if __name__ == "__main__":
    fetch_data()