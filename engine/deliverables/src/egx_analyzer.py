
"""Analyze historical Egyptian Exchange (EGX) data."""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "egx_daily_summaries.csv"


def analyze_egx():
    df = pd.read_csv(DATA_PATH, parse_dates=["Date"])

    required = {
        "Date", "Ticker", "Open",
        "Close", "Volume", "Sector"
    }

    if not required.issubset(df.columns):
        raise ValueError("Missing required EGX columns")

    latest_date = df["Date"].max()

    latest = df[df["Date"] == latest_date].copy()

    latest["Daily_Change_%"] = (
        (latest["Close"] - latest["Open"])
        / latest["Open"] * 100
    ).round(2)

    latest = latest.sort_values(
        by="Daily_Change_%",
        ascending=False
    )

    return {
        "date": latest_date.strftime("%Y-%m-%d"),
        "total_companies": len(latest),
        "market_data": latest[
            [
                "Ticker", "Close", "Volume",
                "Sector", "Daily_Change_%"
            ]
        ].to_dict(orient="records"),
        "top_gainer": latest.iloc[0]["Ticker"],
        "top_loser": latest.iloc[-1]["Ticker"],
    }


if __name__ == "__main__":
    result = analyze_egx()

    print("EGX Analysis Date:", result["date"])
    print("Total Companies:", result["total_companies"])
    print("Top Gainer:", result["top_gainer"])
    print("Top Loser:", result["top_loser"])

    for company in result["market_data"]:
        print(
            company["Ticker"],
            company["Daily_Change_%"],
            "%"
        )
