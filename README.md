# Books to Scrape — Python Scraper

A Python web scraper designed to extract book information from **Books to Scrape** (`books.toscrape.com`), a famous e-commerce sandbox safely designed for scraping practice.

---

## Features

- Scrapes Data from multiple pages.
- Exports cleanly to **CSV** and **Excel** formats.
- Extracts Title, Price, Star Rating, Availability, and Product URL.
- Uses `BeautifulSoup` for HTML parsing and `Requests` for HTTP calls.
- Proper logging system providing terminal feedback.
- Clean and heavily commented codebase for learning.

---

## Prerequisites

- **Python 3.9+**

## Installation

```bash
# Clone the repository
git clone https://github.com/your-username/axademy_scrapping.git
cd axademy_scrapping

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate      # Windows

# Install dependencies
pip install -r requirements.txt
```

*(Note: dependencies include `requests`, `beautifulsoup4`, `pandas`, and `openpyxl`)*

---

## Usage

Simply run the scraping script:

```bash
python books_scraper.py
```

The script will automatically grab books off the catalogue and save them into spreadsheets.

---

## Output Formats

| Column       | Description                       |
| ------------ | --------------------------------- |
| Title        | Name of the Book                  |
| Price        | Price (with currency symbol)      |
| Availability | E.g., `In stock`                  |
| Rating       | Text-based star rating (e.g. `Three`) |
| URL          | Link to the actual product page   |

The extracted datasets will be saved as:
- `toscrape_books.csv`
- `toscrape_books.xlsx`

---

## Why books.toscrape.com?
Unlike real-world retail and clothing sites (which use harsh WAF/Cloudflare security that blocks you), this "Books to Scrape" mock-site is designed specifically to allow data scientists and developers to learn DOM parsing safely unhindered by captchas and anti-bot systems!
