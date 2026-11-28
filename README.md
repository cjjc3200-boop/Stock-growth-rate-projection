# Stock Growth Rate Projection

Calculates each ticker's **CAGR** from real historical prices and ranks them.

![CAGR ranking](charts/cagr_ranking.png)

## Results (Dec 2016 → Dec 2025, split-adjusted)

| Rank | Ticker | CAGR | $1,000 would have become |
|------|--------|------|---------------------------|
| 1 | NVDA | **60.30%** | $60,300 |
| 2 | AAPL | **28.26%** | $8,300 |
| 3 | MSFT | **25.61%** | $7,100 |
| 4 | AMZN | **22.38%** | $5,400 |
| 5 | KO | **5.98%** | $1,600 |

Over the same nine years a savings account paid roughly 0.5% a year. The spread between the best and worst performer here is enormous — and that spread is the entire point of the disclaimer below.

## How CAGR is calculated

**CAGR** = compound annual growth rate — the steady yearly rate that would take the first price to the last:

```
CAGR = (end_price / start_price) ** (1 / years) - 1
```

For each ticker the script takes the **earliest** and **latest** dated row in `data/prices.csv`, works out the years between, and computes CAGR. It prints the top 15 by CAGR.

CAGR describes a *steady* rate that produces the observed start and end. Real prices never move that smoothly — NVDA's path included a 2022 drawdown of more than 50%. CAGR hides that entirely, which is why it flatters fast risers.

## How to run it

Standard library only — no installs:

```bash
python main.py
```

Python 3.7+. Tickers with fewer than 2 usable rows are skipped and listed at the end.

## Where the data comes from

Real, **split-adjusted** monthly closes for five tickers (AAPL, MSFT, NVDA, AMZN, KO) from 2016 to 2025, sourced via stockanalysis.com. Split adjustment matters: NVDA's raw 2016 price of ~$107 would give a nonsense CAGR without it, because the stock later split 4-for-1 and 10-for-1. Adjusted, the 2016 close is ~$2.67.

To extend or change the set, download history from [Yahoo Finance](https://finance.yahoo.com/) → a ticker → *Historical Data* → *Download*, and reshape to the columns below.

## File format

`data/prices.csv`:

```
ticker,date,close
AAPL,2016-12-01,28.955
```

## ⚠️ Disclaimer

**This is an educational exercise, not investment advice.** Past growth does **not** predict future returns. The table above is a rear-view mirror: it shows what already happened, and the fastest riser on it can fall just as fast. Do your own research and talk to a licensed professional before making investment decisions.

## Files

```
Stock-growth-rate-projection/
├── README.md
├── main.py
├── charts/
│   └── cagr_ranking.png
└── data/
    └── prices.csv
```
