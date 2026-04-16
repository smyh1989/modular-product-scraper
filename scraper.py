from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


BASE_URL = "https://webscraper.io"
START_URL = "https://webscraper.io/test-sites/e-commerce/static/computers/laptops"


def setup_driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-blink-features=AutomationControlled")
    driver = webdriver.Chrome(options=options)
    return driver


def get_page_html(driver, url, wait_time=10):
    driver.get(url)

    WebDriverWait(driver, wait_time).until(
        EC.presence_of_all_elements_located((By.CLASS_NAME, "thumbnail"))
    )

    time.sleep(1)
    return driver.page_source


def get_detail_html(driver, product_url, wait_time=10):
    driver.get(product_url)

    WebDriverWait(driver, wait_time).until(
        EC.presence_of_element_located((By.CLASS_NAME, "caption"))
    )

    time.sleep(1)
    return driver.page_source