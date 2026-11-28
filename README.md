# Stock Growth Rate Projection

A small Python script that calculates each ticker's **CAGR** from a price file and ranks them.

## How CAGR is calculated

**CAGR** = compound annual growth rate — the steady yearly rate that would take the first price to the last price over the period:

```
CAGR = (end_price / start_price) ** (1 / years) - 1
```

For each ticker the script takes the **earliest** and **latest** dated row in `data/prices.csv`, works out the number of years between those dates, and computes CAGR. It then prints the top 15 by CAGR.

## How to run it

Standard library only — no installs.

```bash
python main.py
```

Python 3.7+. If a ticker has fewer than 2 usable rows, it is skipped and listed at the end.

## Where to download prices

Download historical daily closes and export to CSV:

- **Yahoo Finance** — [finance.yahoo.com](https://finance.yahoo.com/) → a ticker → *Historical Data* → *Download*. You get a `Date, Open, High, Low, Close, ...` file.
- Other sources: Stooq, Nasdaq, your broker's export.

Reshape the download into the three columns below (one row per ticker per date).

## File format

`data/prices.csv` — with this header:

```
ticker,date,close
```

Example rows:

```
AAPL,2015-01-02,109.33
AAPL,2020-01-02,300.35
AAPL,2024-12-31,250.42
```

## ⚠️ Disclaimer

**This is an educational exercise, not investment advice.** Past growth does **not** predict future returns. A high CAGR means a stock rose fast in the past — it says nothing about where it goes next, and the fastest risers can fall just as fast. Do your own research and talk to a licensed professional before making investment decisions.

## Files

```
Stock-growth-rate-projection/
├── README.md
├── main.py
└── data/
    └── prices.csv
```
