import sqlite3
import pandas as pd

df = pd.read_csv("data/raw_books.csv")
df["scraped_at"] = pd.Timestamp.now().isoformat()

with sqlite3.connect("data/raw.db") as conn:
    df.to_sql("raw_books", conn, if_exists="replace", index=False)

print(f"Loaded {len(df)} rows into raw_books")