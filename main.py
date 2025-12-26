import argparse
import json

from scraper.g2 import scrape_g2_reviews
from scraper.capterra import scrape_capterra_reviews


def main():
    parser = argparse.ArgumentParser(description="Pulse Review Scraper")

    parser.add_argument("--company", required=True, help="Company name")
    parser.add_argument("--source", required=True, choices=["g2", "capterra"], help="Review source")
    parser.add_argument("--start_date", required=True, help="Start date (YYYY-MM-DD)")
    parser.add_argument("--end_date", required=True, help="End date (YYYY-MM-DD)")

    args = parser.parse_args()

    if args.source == "g2":
        reviews = scrape_g2_reviews(args.company, args.start_date, args.end_date)
    else:
        reviews = scrape_capterra_reviews(args.company, args.start_date, args.end_date)

    print(f"Total reviews fetched: {len(reviews)}")

    output_file = f"{args.company}_{args.source}_reviews.json".lower()

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(reviews, file, indent=4, ensure_ascii=False)

    print(f"Reviews saved to {output_file}")


if __name__ == "__main__":
    main()
