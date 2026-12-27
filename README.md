# ShelfScope — Book Price & Rating Analysis

ShelfScope is a Python-based web scraping and data analysis project that collects book data from [Books to Scrape](https://books.toscrape.com/).

The project implements an automated ELT pipeline to extract book information, store raw data in SQLite, clean and transform the dataset, and perform exploratory data analysis (EDA).

## Objectives

- Scrape book data from Books to Scrape using Python.
- Build an automated ELT pipeline for data extraction, loading, and transformation.
- Store scraped data in CSV and load it into a raw SQLite database.
- Clean and transform raw data using pandas and store it in a separate SQLite database.
- Perform exploratory data analysis on book prices and ratings.
- Investigate the relationship between book prices and ratings through statistical analysis and visualizations.

## Technologies Used

- **Python** — Core programming language
- **Requests & BeautifulSoup** — Web scraping
- **Pandas** — Data cleaning and transformation
- **SQLite** — Raw and cleaned data storage
- **Jupyter Notebook** — Data transformation and exploratory analysis
- **Matplotlib & Seaborn** — Data visualization
- **uv** — Python package and project management

## ELT Workflow

**1. Extract**
- Scrape book data from Books to Scrape using Requests and BeautifulSoup.
- Collect book titles, prices, ratings, availability, and URLs.
- Save the extracted data to a CSV file.

**2. Load**
- Load the scraped CSV data into a SQLite database (`raw.db`).
- Store the extracted records in the `raw_books` table.

**3. Transform**
- Remove duplicate book records based on URLs.
- Convert book prices and ratings into numeric data types.
- Standardize column names and convert scraping timestamps to datetime.
- Clean and prepare the dataset for analysis.

**4. Load Transformed Data**
- Store the cleaned dataset in a separate SQLite database (`clean.db`).
- Use the cleaned dataset for exploratory data analysis and visualization.

## Project Structure

```
shelfscope/
├── data/
│   ├── raw_books.csv
│   ├── raw.db
│   └── clean.db
├── visualizations/
├── extract.py
├── load.py
├── main.py
├── transform.ipynb
├── visualization.ipynb
├── pyproject.toml
├── uv.lock
└── README.md
```

**Main Files**

- `extract.py` — Scrapes book data and saves it to CSV.
- `load.py` — Loads scraped data into the raw SQLite database.
- `transform.ipynb` — Cleans and transforms raw data, then stores it in the cleaned database.
- `visualization.ipynb` — Performs exploratory data analysis and generates visualizations.
- `main.py` — Executes the complete ELT pipeline.
- `pyproject.toml` & `uv.lock` — Manage project dependencies and environment.

## Analysis & Visualizations

- **Price Distribution:** How book prices are spread.
- **Books per Rating:** Number of books in each rating.
- **Average Price by Rating:** Mean price for each rating.
- **Price Distribution by Rating:** Price spread and median for each rating.
- **Price vs Rating:** Relationship and correlation between the two.
- **Top 10 Expensive Books:** The highest-priced books.

## Key Findings

- **Dataset:** 1,000 books were scraped from Books to Scrape and analyzed.
- **Price Variation:** Book prices vary widely across the dataset.
- **Average Price by Rating:** Averages are similar, ranging from about £34.5 to £36.
- **Highest and Lowest:** Four-star books have the highest average price, and one-star books the lowest.
- **Correlation:** At about 0.028, there is virtually no linear relationship between price and rating.

## Conclusion

ShelfScope covers the full path from scraping to analysis using Python, SQLite and pandas. In this dataset, a book's rating tells you very little about its price.

- **Outcome:** In this dataset, a book's rating tells you very little about its price.
- **Experience Gained:** The project provided practice in web scraping, database management, data transformation, pipeline automation and exploratory data analysis.

## How to Run the Project

**1. Clone the Repository**
```bash
git clone https://github.com/sov6f/shelfscope
cd shelfscope
```

**2. Install Dependencies**
```bash
uv sync
```

**3. Run the ELT Pipeline**
```bash
uv run main.py
```

> **Note:** `main.py` runs the notebooks automatically. You can also open `transform.ipynb` and `visualization.ipynb` to run or inspect each step yourself.

## Limitations

- Books to Scrape is treated as a real bookstore to practise the workflow, but its prices and ratings are randomly assigned, so the findings describe this dataset only.
- All 1,000 books were listed as in stock, so availability could not be compared.
- Correlation measures only linear association and does not show causation.
- The project does not include sales or customer behaviour data.

## Future Improvements

- Expand the pipeline to scrape data from multiple book websites.
- Schedule automated scraping to keep the dataset updated.
- Scrape book categories and compare prices across them.
- Develop an interactive dashboard to explore book data.
- Improve pipeline monitoring and error handling.
