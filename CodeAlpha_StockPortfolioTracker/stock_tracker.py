"""
CodeAlpha Python Programming Internship - Task 2
Stock Portfolio Tracker

A simple stock tracker that calculates total investment value based on
manually defined (hardcoded) stock prices and user-provided quantities.
The final portfolio summary can optionally be saved to a .txt or .csv file.

Key Concepts Used: dictionary, input/output, basic arithmetic, file handling.
"""

import csv
import os
from datetime import datetime

# Hardcoded stock prices (in USD)
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 145,
    "MSFT": 410,
    "META": 480,
    "NFLX": 650,
    "NVDA": 120,
}


def show_available_stocks():
    print("\nAvailable stocks and prices (USD):")
    print("-" * 32)
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol:<8} ${price}")
    print("-" * 32)


def get_portfolio_input():
    """Collect stock symbols and quantities from the user."""
    portfolio = {}

    print("\nEnter stock symbol and quantity (type 'done' when finished).")
    while True:
        symbol = input("\nStock symbol (or 'done'): ").upper().strip()

        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print(f"'{symbol}' is not in the available stock list. Please try again.")
            continue

        while True:
            qty_input = input(f"Quantity of {symbol}: ").strip()
            if qty_input.isdigit() and int(qty_input) > 0:
                quantity = int(qty_input)
                break
            print("Please enter a positive whole number.")

        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        print(f"Added {quantity} share(s) of {symbol}.")

    return portfolio


def calculate_investment(portfolio):
    """Calculate per-stock and total investment values."""
    breakdown = []
    total = 0

    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * quantity
        total += value
        breakdown.append({
            "symbol": symbol,
            "quantity": quantity,
            "price": price,
            "value": value,
        })

    return breakdown, total


def display_summary(breakdown, total):
    print("\n" + "=" * 45)
    print("PORTFOLIO SUMMARY")
    print("=" * 45)
    print(f"{'Symbol':<8}{'Qty':<8}{'Price':<10}{'Value':<10}")
    print("-" * 45)
    for item in breakdown:
        print(f"{item['symbol']:<8}{item['quantity']:<8}${item['price']:<9}${item['value']:<9}")
    print("-" * 45)
    print(f"TOTAL INVESTMENT: ${total}")
    print("=" * 45)


def save_to_file(breakdown, total):
    """Ask the user if they'd like to save the summary, and in which format."""
    choice = input("\nSave summary to a file? (y/n): ").lower().strip()
    if choice != "y":
        return

    fmt = input("Choose format - txt or csv: ").lower().strip()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    output_dir = "portfolio_reports"
    os.makedirs(output_dir, exist_ok=True)

    if fmt == "csv":
        filepath = os.path.join(output_dir, f"portfolio_{timestamp}.csv")
        with open(filepath, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Symbol", "Quantity", "Price (USD)", "Value (USD)"])
            for item in breakdown:
                writer.writerow([item["symbol"], item["quantity"], item["price"], item["value"]])
            writer.writerow([])
            writer.writerow(["Total Investment", "", "", total])
    else:
        filepath = os.path.join(output_dir, f"portfolio_{timestamp}.txt")
        with open(filepath, "w") as f:
            f.write("PORTFOLIO SUMMARY\n")
            f.write("=" * 45 + "\n")
            f.write(f"{'Symbol':<8}{'Qty':<8}{'Price':<10}{'Value':<10}\n")
            f.write("-" * 45 + "\n")
            for item in breakdown:
                f.write(f"{item['symbol']:<8}{item['quantity']:<8}${item['price']:<9}${item['value']:<9}\n")
            f.write("-" * 45 + "\n")
            f.write(f"TOTAL INVESTMENT: ${total}\n")

    print(f"Summary saved to '{filepath}'.")


def main():
    print("=" * 45)
    print("Welcome to the Stock Portfolio Tracker")
    print("=" * 45)

    show_available_stocks()
    portfolio = get_portfolio_input()

    if not portfolio:
        print("\nNo stocks were added. Exiting.")
        return

    breakdown, total = calculate_investment(portfolio)
    display_summary(breakdown, total)
    save_to_file(breakdown, total)


if __name__ == "__main__":
    main()
