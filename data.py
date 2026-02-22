import pandas as pd 
import numpy as np

np.random.seed(42)

rows = 10000

timestamps = pd.date_range(
    start="2024-01-01",
    periods = rows,
    freq = "T"      # minute level data
)

base_price = 30000

price_changes = np.random.normal(0,50,rows).cumsum()
close = base_price + price_changes

open_price = close + np.random.normal(0,10,rows)
high = np.maximum(open_price , close) + np.random.uniform(0,20,rows)
low = np.minimum(open_price , close) - np.random.uniform(0,20,rows)

volume_btc = np.random.uniform(0.1 , 5.0 , rows)
volume_usd = volume_btc * close

df = pd.DataFrame({
    "timestamp" : timestamps.astype(str),
    "open" : open_price,
    "high" : high,
    "low" : low,
    "close" : close,
    "volume_btc" : volume_btc,
    "volume_usd" : volume_usd
})

df.to_csv("data.csv" , index = False)

print(" data.csv generated with 10,000 rows")