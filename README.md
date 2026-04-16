# Product Scraper

A modular Python web scraping project built with Selenium and BeautifulSoup.

## Features

- Scrapes product listing pages and product detail pages
- Supports pagination
- Random delay between requests
- Retry mechanism for failed detail-page requests
- Logging for tracing the scraping process
- Checkpoint saving to avoid data loss during long runs
- Exports data to:
  - CSV
  - JSON
  - Excel
  - SQLite

## Project Structure

- `scraper.py` → handles browser setup and HTML fetching
- `parser.py` → extracts data from HTML
- `saver.py` → saves scraped data in multiple formats
- `main.py` → runs the scraping workflow

## Technologies Used

- Python
- Selenium
- BeautifulSoup
- openpyxl
- sqlite3
- logging

## Current Target Website

This version was tested on the Webscraper.io e-commerce test site:

`https://webscraper.io/test-sites/e-commerce/static/computers/laptops`

The scraper structure is reusable, and parsing logic can be adjusted later for real-world websites.

## Output Formats

The scraper saves results into an `output/` folder as:

- `products.csv`
- `products.json`
- `products.xlsx`
- `products.db`

## Sample Output

Here is a sample of the scraped data:

```json
{
  "title": "Packard 255 G2",
  "price": 416.99,
  "rating": 2,
  "product_url": "https://webscraper.io/test-sites/e-commerce/static/product/31",
  "description": "15.6\", AMD E2-3800 1.3GHz, 4GB, 500GB, Windows 8.1",
  "specs": {}
}
```
The full dataset is saved in JSON, CSV, Excel, and SQLite formats inside the output/ directory.

## Reliability Features

- Skips failed products instead of stopping the whole program
- Saves progress incrementally during long runs
- Uses retry logic for temporary page failures

## Future Improvements

- Config file for scraper settings
- CLI arguments for test/full mode
- Website-specific parsing modules
- Smarter pagination handling for real websites

## How to Run

```bash
pip install -r requirements.txt
python main.py
