import requests
import pandas as pd
import time

API = "https://api.coingecko.com/api/v3/coins/markets"
HEADERS = {"User-Agent": "Mozilla/5.0 (CryptoAnalysis-Intern)"}

def fetch_page(page):
    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": "100",
        "page": str(page),
        "price_change_percentage": "1h,24h,7d",
    }
    r = requests.get(API, params=params, headers=HEADERS, timeout=40)
    r.raise_for_status()
    return r.json()

rows = []
for p in (1, 2):
    print("Scraping page", p, "...")
    for c in fetch_page(p):
        rows.append({
            "Coin Name": c["name"],
            "Symbol": (c["symbol"] or "").upper(),
            "Price (USD)": c["current_price"],
            "1h Change (%)": c.get("price_change_percentage_1h_in_currency"),
            "24h Change (%)": c.get("price_change_percentage_24h_in_currency"),
            "7d Change (%)": c.get("price_change_percentage_7d_in_currency"),
            "Market Cap": c["market_cap"],
            "Volume (24h) USD": c["total_volume"],
            "Circulating Supply": c["circulating_supply"],
        })
    time.sleep(2)

df = pd.DataFrame(rows)
df.to_csv("crypto_raw_200.csv", index=False)
print("Saved", len(df), "coins to crypto_raw_200.csv")