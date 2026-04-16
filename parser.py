from bs4 import BeautifulSoup


BASE_URL = "https://webscraper.io"
START_URL = "https://webscraper.io/test-sites/e-commerce/static/computers/laptops"


def get_all_page_urls(html):
    soup = BeautifulSoup(html, "html.parser")
    page_urls = [START_URL]

    pagination = soup.find("ul", class_="pagination")
    if pagination:
        links = pagination.find_all("a")
        for link in links:
            href = link.get("href", "").strip()
            if href:
                full_url = BASE_URL + href
                if full_url not in page_urls:
                    page_urls.append(full_url)

    return page_urls


def parse_products(html):
    soup = BeautifulSoup(html, "html.parser")
    products = []

    cards = soup.find_all("div", class_="thumbnail")

    for card in cards:
        title_tag = card.find("a", class_="title")
        price_tag = card.find("h4", class_="price")
        rating_tag = card.find("p", attrs={"data-rating": True})

        title = title_tag.get("title", "").strip() if title_tag else ""

        product_url = (
            BASE_URL + title_tag.get("href", "").strip()
            if title_tag and title_tag.get("href")
            else ""
        )

        price_text = price_tag.get_text(strip=True).replace("$", "") if price_tag else ""
        price = float(price_text) if price_text else 0.0

        rating_text = rating_tag.get("data-rating", "").strip() if rating_tag else ""
        rating = int(rating_text) if rating_text else 0

        products.append(
            {
                "title": title,
                "price": price,
                "rating": rating,
                "product_url": product_url,
            }
        )

    return products


def parse_product_details(html):
    soup = BeautifulSoup(html, "html.parser")

    description_tag = soup.find("p", class_="description")
    description = description_tag.get_text(strip=True) if description_tag else ""

    specs = {}
    table = soup.find("table", class_="table")

    if table:
        rows = table.find_all("tr")
        for row in rows:
            cells = row.find_all("td")
            if len(cells) == 2:
                key = cells[0].get_text(strip=True)
                value = cells[1].get_text(strip=True)
                specs[key] = value

    return {
        "description": description,
        "specs": specs,
    }


def remove_duplicates(products):
    seen = set()
    unique_products = []

    for product in products:
        url = product.get("product_url", "")
        if url and url not in seen:
            seen.add(url)
            unique_products.append(product)

    return unique_products