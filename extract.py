from pathlib import Path
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup
import pandas as pd


OUTPUT = Path("data/raw_books.csv")
 
 
def scrape_books():
    url = "https://books.toscrape.com/"
    rows = []
 
    with requests.Session() as session:
        while url:
            response = session.get(url, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, "html.parser")
 
            for book in soup.select("article.product_pod"):
                link = book.h3.a
                rows.append({
                    "title": link["title"],
                    "price": book.select_one("p.price_color").get_text(strip=True),
                    "rating": book.select_one("p.star-rating")["class"][1],
                    "availability": book.select_one("p.availability").get_text(strip=True),
                    "url": urljoin(url, link["href"]),
                })
 
            print(f"Scraped {len(rows)} books")
 
            next_link = soup.select_one("li.next a")
            url = urljoin(url, next_link["href"]) if next_link else None
 
    return pd.DataFrame(rows)

if __name__ == "__main__":
    OUTPUT.parent.mkdir(exist_ok=True)
    df = scrape_books()
    df.to_csv(OUTPUT, index=False)
    print(f"Saved {len(df)} rows to {OUTPUT}")