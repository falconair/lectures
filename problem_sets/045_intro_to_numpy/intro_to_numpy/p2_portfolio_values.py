"""
PROBLEM 2
Practises: columns of data as a matrix, and the dot product.

Task: fill in the functions ticker_closes and portfolio_values.

To check your work, type:
    python p2_portfolio_values.py

It should print, for the first three dates, what ticker_closes returned for each
stock and what portfolio_values returned for 10 AAPL, 100 F and 40 KO:
                  AAPL      F     KO  portfolio_values
    date
    2025-09-02  229.72  11.72  69.06            6231.6
    2025-09-03  238.47  11.62  68.99            6306.3
    2025-09-04  239.78  11.68  68.25            6295.8
"""

from pathlib import Path

import numpy as np
import pandas as pd

# prices.csv sits in the same folder as this file, wherever you run it from
PRICES = Path(__file__).parent / "prices.csv"
TICKERS = ["AAPL", "F", "KO"]
SHARES = [10, 100, 40]  # the portfolio: 10 shares of AAPL, 100 of F and 40 of KO


def ticker_closes(closes: np.ndarray, tickers: list[str], ticker: str) -> np.ndarray:
    """Return one stock's column of a matrix of closing prices.

    Args:
        closes: a matrix of closing prices, one row per date, one column per ticker.
        tickers: the tickers of the columns, in order.
        ticker: the stock to return.

    Returns:
        That stock's closing prices, one per date.

    Example:
        closes = np.array([[10.0, 20.0, 30.0],
                           [11.0, 21.0, 31.0]])
        ticker_closes(closes, ["AAPL", "F", "KO"], "F")
    returns
        array([20., 21.])
    """
    raise NotImplementedError  # YOUR WORK: replace this line


def portfolio_values(closes: np.ndarray, shares: list[int]) -> np.ndarray:
    """Return what a portfolio was worth on each date, with a dot product.

    The value on one date is, for every stock, its closing price times the number
    of shares held, all added up.

    Args:
        closes: a matrix of closing prices, one row per date, one column per ticker.
        shares: the number of shares held of each stock, in the order of the columns.

    Returns:
        The value of the portfolio, one per date.

    Example:
        closes = np.array([[10.0, 20.0],
                           [11.0, 19.0],
                           [12.0, 22.0]])
        portfolio_values(closes, [2, 1])
    returns
        array([40., 41., 46.])
    """
    raise NotImplementedError  # YOUR WORK: replace this line


# ---- do not change anything below this line --------------------------------
if __name__ == "__main__":
    prices_df = pd.read_csv(PRICES)
    closes_df = prices_df.pivot(index="date", columns="ticker", values="close")[TICKERS]
    closes = closes_df.to_numpy()
    table = pd.DataFrame(index=closes_df.index)
    for ticker in TICKERS:
        table[ticker] = ticker_closes(closes, TICKERS, ticker)
    table["portfolio_values"] = portfolio_values(closes, SHARES)
    print(table.head(3).round(2).to_string())

# NOTES
#   Not in the lecture: tickers.index("F") gives the position of "F" in the list.
