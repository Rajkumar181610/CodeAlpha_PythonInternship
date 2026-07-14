# CodeAlpha Stock Portfolio Tracker

A simple command-line stock portfolio tracker built in Python for the
**CodeAlpha Python Programming Internship** (Task 2).

## Description
Users enter stock symbols and quantities, and the program calculates the
total investment value based on a hardcoded dictionary of stock prices.
The final summary can optionally be exported to a `.txt` or `.csv` file.

## Features
- Hardcoded dictionary of stock prices (e.g. `{"AAPL": 180, "TSLA": 250}`)
- Interactive input loop for adding multiple stocks
- Input validation for stock symbols and quantities
- Per-stock and total investment breakdown
- Optional export to `.txt` or `.csv` inside a `portfolio_reports/` folder

## Key Concepts Used
Dictionaries, input/output, basic arithmetic, file handling (optional)

## How to Run
```bash
python stock_tracker.py
```

## Example
```
Stock symbol (or 'done'): AAPL
Quantity of AAPL: 10
Added 10 share(s) of AAPL.

Stock symbol (or 'done'): done

PORTFOLIO SUMMARY
Symbol  Qty     Price     Value
AAPL    10      $180      $1800
TOTAL INVESTMENT: $1800
```

## Author
Built as part of the CodeAlpha Python Programming Internship.
