import requests
import pandas as pd
from bs4 import BeautifulSoup
import logging
import time

# ── Logging ─────────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(message)s",
)
logger = logging.getLogger(__name__)


def scrape_books(pages: int = 5) -> pd.DataFrame:
    """
    Scrapes book data from books.toscrape.com (an e-commerce sandbox website
    designed specifically for practicing web scraping).
    """

    data: dict[str, list[str]] = {
        "Title": [],
        "Price": [],
        "Availability": [],
        "Rating": [],
        "URL": []
    }

    base_url = "http://books.toscrape.com/catalogue/"

    try:
        for page in range(1, pages + 1):
            url = f"{base_url}page-{page}.html"
            
            logger.info("Scraping page %d ...", page)
            
            response = requests.get(url)
            # Raise an error if the request fails (e.g., 404)
            if response.status_code == 404:
                logger.warning("Reached the end of the catalog at page %d.", page)
                break
                
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            # Find all book articles on the page
            books = soup.select("article.product_pod")

            if not books:
                logger.warning("Page %d: no products found — stopping.", page)
                break

            for book in books:
                # Extract Title
                h3_a = book.select_one("h3 a")
                title = h3_a.get("title") if h3_a and h3_a.has_attr("title") else "N/A"

                # Extract Price
                price_el = book.select_one("p.price_color")
                price = price_el.get_text(strip=True) if price_el else "N/A"

                # Extract Availability
                avail_el = book.select_one("p.instock.availability")
                availability = avail_el.get_text(strip=True) if avail_el else "N/A"

                # Extract Rating (It's an attribute on the p tag, e.g. "Three")
                star_el = book.select_one("p.star-rating")
                rating = star_el.get("class")[1] if star_el and len(star_el.get("class", [])) > 1 else "None"

                # Build full URL
                book_link = h3_a.get("href") if h3_a else ""
                full_url = f"{base_url}{book_link}" if book_link else "N/A"

                data["Title"].append(title)
                data["Price"].append(price)
                data["Availability"].append(availability)
                data["Rating"].append(rating)
                data["URL"].append(full_url)

                logger.info("Scraped: %s | %s | Rating: %s", title[:30] + "..." if len(title)>30 else title, price, rating)

            # Be a polite scraper and wait briefly
            time.sleep(0.5)

    except Exception:
        logger.exception("An error occurred during scraping")

    return pd.DataFrame(data)


def main() -> None:
    # We will scrape 3 pages of books as an example
    df = scrape_books(pages=3)

    if df.empty:
        logger.warning("No data scraped — output files will NOT be created.")
        return

    # Save to CSV and Excel
    df.to_csv("toscrape_books.csv", index=False)
    df.to_excel("toscrape_books.xlsx", index=False)
    
    logger.info(
        "Success! Data saved to 'toscrape_books.csv' and 'toscrape_books.xlsx' "
        "(%d rows)", len(df),
    )


if __name__ == "__main__":
    main()
