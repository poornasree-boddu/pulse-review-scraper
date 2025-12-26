import requests
from bs4 import BeautifulSoup
from datetime import datetime
import time

from utils.date_utils import parse_date, is_date_in_range

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def scrape_g2_reviews(company, start_date, end_date):
    start_date = datetime.strptime(start_date, "%Y-%m-%d").date()
    end_date = datetime.strptime(end_date, "%Y-%m-%d").date()

    company_slug = company.lower().replace(" ", "-")
    base_url = f"https://www.g2.com/products/{company_slug}/reviews"

    all_reviews = []
    page = 1

    while True:
        url = f"{base_url}?page={page}"
        print(f"Fetching G2 page {page}")

        response = requests.get(url, headers=HEADERS, timeout=10)
        if response.status_code != 200:
            break

        soup = BeautifulSoup(response.text, "html.parser")
        reviews = soup.select("div.paper.paper--box")

        if not reviews:
            break

        stop_scraping = False

        for review in reviews:
            try:
                title = review.select_one("h3").get_text(strip=True)
                body = review.select_one("div[itemprop='reviewBody']").get_text(strip=True)
                date_text = review.select_one("time").get("datetime")
                review_date = parse_date(date_text)
                rating = review.select_one("span[itemprop='ratingValue']").get_text(strip=True)
                reviewer = review.select_one("span[itemprop='name']").get_text(strip=True)

                if review_date < start_date:
                    stop_scraping = True
                    break

                if is_date_in_range(review_date, start_date, end_date):
                    all_reviews.append({
                        "title": title,
                        "review": body,
                        "date": review_date.isoformat(),
                        "rating": rating,
                        "reviewer": reviewer,
                        "source": "G2"
                    })

            except Exception:
                continue

        if stop_scraping:
            break

        page += 1
        time.sleep(1)

    return all_reviews
