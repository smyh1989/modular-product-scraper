import time
import random
from pathlib import Path
import logging
from scraper import setup_driver, get_page_html, get_detail_html
from parser import (
    get_all_page_urls,
    parse_products,
    parse_product_details,
    remove_duplicates,
)
from saver import save_to_csv, save_to_json, save_to_excel, save_to_sqlite

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("scraper.log", mode="w", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

START_URL = "https://webscraper.io/test-sites/e-commerce/static/computers/laptops"
MAX_PAGES = 1          # فقط صفحه اول
SAVE_EVERY = 2       # هر 10 محصول یک بار ذخیره کن
DELAY_MIN = 1
DELAY_MAX = 2.5


def save_all_outputs(products):
    unique_products = remove_duplicates(products)
    save_to_csv(unique_products, OUTPUT_DIR / "products.csv")
    save_to_json(unique_products, OUTPUT_DIR / "products.json")
    save_to_excel(unique_products, OUTPUT_DIR / "products.xlsx")
    save_to_sqlite(unique_products, OUTPUT_DIR / "products.db")


def get_detail_html_with_retry(driver, url, retries=3, delay_min=2, delay_max=5):
    for attempt in range(1, retries + 1):
        try:
            return get_detail_html(driver, url)

        except Exception as e:
            logging.warning(
                f"Attempt {attempt}/{retries} failed for {url} | Error: {e}"
            )

            if attempt == retries:
                raise

            sleep_time = random.uniform(delay_min, delay_max)
            logging.info(f"Retrying in {sleep_time:.2f} seconds...")
            time.sleep(sleep_time)

def main():
    driver = setup_driver()
    all_products = []

    try:
        first_page_html = get_page_html(driver, START_URL)
        page_urls = get_all_page_urls(first_page_html)

        print(f"Found {len(page_urls)} pages")
        logging.info(f"Found {len(page_urls)} pages")

        for page_url in page_urls:
            print(f"Scraping list page: {page_url}")
            logging.info(f"Scraping list page: {page_url}")

            try:
                html = get_page_html(driver, page_url)
            except Exception as e:
                logging.error(f"Failed to load page: {page_url} | Error: {e}")
                continue

            try:
                products = parse_products(html)
            except Exception as e:
                logging.error(f"Failed to parse product list: {page_url} | Error: {e}")
                continue

            for product in products:
                if not product.get("product_url"):
                    continue

                try:
                    logging.info(f"Scraping product detail: {product['product_url']}")

                    #detail_html = get_detail_html(driver, product["product_url"])
                    detail_html = get_detail_html_with_retry(driver, product["product_url"])
                    details = parse_product_details(detail_html)

                    product["description"] = details["description"]
                    product["specs"] = details["specs"]

                    all_products.append(product)

                    if len(all_products) % SAVE_EVERY == 0:
                        logging.info(f"Checkpoint save at {len(all_products)} products")
                        save_all_outputs(all_products)

                except Exception as e:
                    logging.error(f"Failed product: {product['product_url']} | Error: {e}")
                    continue

                time.sleep(random.uniform(DELAY_MIN, DELAY_MAX))

            time.sleep(random.uniform(DELAY_MIN, DELAY_MAX))

        all_products = remove_duplicates(all_products)
        
        if len(all_products) % SAVE_EVERY != 0:
            save_to_csv(all_products, OUTPUT_DIR / "products.csv")
            save_to_json(all_products, OUTPUT_DIR / "products.json")
            save_to_excel(all_products, OUTPUT_DIR / "products.xlsx")
            save_to_sqlite(all_products, OUTPUT_DIR / "products.db")

        print(f"Total products scraped: {len(all_products)}")
        logging.info(f"Total products scraped: {len(all_products)}")

    finally:
        driver.quit()


if __name__ == "__main__":
    main()