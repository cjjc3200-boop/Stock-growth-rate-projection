#!/usr/bin/env python3
"""Rank tickers by CAGR (compound annual growth rate) from a price file.

    CAGR = (end_price / start_price) ** (1 / years) - 1

This is an educational exercise. Past growth does not predict future
returns, and nothing here is investment advice.

Usage:
    python main.py

Reads: data/prices.csv
Columns: ticker, date, close

Standard library only.
"""

import csv
import os
import sys
from datetime import date

DATA_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "data", "prices.csv"
)
TOP_N = 15
DISCLAIMER = "Past growth only -- not investment advice."


def parse_date(text):
    """Parse YYYY-MM-DD (also accepts YYYY/MM/DD). Returns None on failure."""
    text = (text or "").strip().replace("/", "-")
    try:
        return date.fromisoformat(text)
    except ValueError:
        return None


def load_prices(path):
    """Return {ticker: [(date, close), ...]} with each series sorted by date."""
    if not os.path.exists(path):
        print("Data file not found: %s" % path)
        print("Download prices and add rows. See README.md for the format.")
        return {}
    by_ticker = {}
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            ticker = (row.get("ticker") or "").strip().upper()
            if not ticker:
                continue
            day = parse_date(row.get("date"))
            if day is None:
                continue
            try:
                close = float(row.get("close"))
            except (TypeError, ValueError):
                continue
            by_ticker.setdefault(ticker, []).append((day, close))
    for ticker in by_ticker:
        by_ticker[ticker].sort(key=lambda item: item[0])
    return by_ticker


def cagr(first_price, last_price, years):
    """Compound annual growth rate, or None if it cannot be computed."""
    if first_price <= 0 or years <= 0:
        return None
    return (last_price / first_price) ** (1.0 / years) - 1.0


def main():
    print("Stock Growth Rate Projection -- CAGR Ranking")
    print(DISCLAIMER)
    print()

    by_ticker = load_prices(DATA_FILE)
    if not by_ticker:
        print("No price data to analyze. The file is empty or unreadable.")
        return 0

    results = []
    skipped = []
    for ticker, series in by_ticker.items():
        if len(series) < 2:
            skipped.append(ticker)
            continue
        first_day, first_price = series[0]
        last_day, last_price = series[-1]
        years = (last_day - first_day).days / 365.25
        value = cagr(first_price, last_price, years)
        if value is None:
            skipped.append(ticker)
            continue
        results.append(
            (value, ticker, first_price, last_price, years, first_day, last_day)
        )

    if not results:
        print("No ticker had at least 2 usable price points.")
        return 0

    results.sort(key=lambda item: item[0], reverse=True)

    print("%-6s %10s %12s %12s  %s" % ("Ticker", "CAGR", "First", "Last", "Period"))
    print("-" * 66)
    for value, ticker, first_price, last_price, years, first_day, last_day in results[:TOP_N]:
        print(
            "%-6s %9.2f%% %12.2f %12.2f  %s to %s (%.1fy)"
            % (ticker, value * 100, first_price, last_price, first_day, last_day, years)
        )

    print("\n%d ticker(s) ranked by CAGR." % len(results))
    if skipped:
        print("Skipped (not enough data): %s" % ", ".join(sorted(skipped)))
    print(DISCLAIMER)
    return 0


if __name__ == "__main__":
    sys.exit(main())
