# Pulse Coding Assignment – Review Scraper

This project is a Python-based script developed as part of the Pulse Coding Assignment.
It scrapes product reviews from G2 and Capterra for a given company within a specified
date range and outputs the results in JSON format.

## Features
- Command-line interface for input parameters
- Supports G2 and Capterra review sources
- Date-based filtering of reviews
- Handles pagination automatically
- Outputs clean, structured JSON files

## Setup Instructions
1. Clone or download the project
2. Navigate to the project directory
3. Install dependencies:

pip install -r requirements.txt
Usage

Run the script using the following command:
python main.py --company Slack --source g2 --start_date 2024-01-01 --end_date 2024-06-30
Parameters

--company: Name of the company

--source: Review source (g2 or capterra)

--start_date: Start date (YYYY-MM-DD)

--end_date: End date (YYYY-MM-DD)

Output

The script generates a JSON file named as:
<company>_<source>_reviews.json
Each review object contains:

title

review

date

rating

reviewer

source

Error Handling

Handles invalid pages gracefully

Continues execution even if individual reviews fail to parse

Stops pagination when older reviews are encountered

Limitations

Scraping depends on the public HTML structure of G2 and Capterra

Websites may block automated requests or change layout

Some companies may have different URL slugs on Capterra

Bonus

The project structure is modular and allows easy integration of additional
review sources such as Trustpilot or Software Advice.

Author

BODDU VENKATA POORNA SREE