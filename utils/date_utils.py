from datetime import datetime
from dateutil import parser as date_parser


def parse_date(date_str):
    """Parse date string into date object"""
    return date_parser.parse(date_str).date()


def is_date_in_range(review_date, start_date, end_date):
    """Check if review date is within range"""
    return start_date <= review_date <= end_date
