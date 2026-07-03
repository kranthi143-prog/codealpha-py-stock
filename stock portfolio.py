# Stock Portfolio Tracker

STOCK_PRICES = {
    "AAPL": ("Apple Inc.", 180),
    "TSLA": ("Tesla Inc.", 250),
    "GOOGL": ("Alphabet Inc.", 140),
    "MSFT": ("Microsoft Corporation", 330),
    "AMZN": ("Amazon.com Inc.", 145)
}


def display_stocks():
    """Display available stocks."""

    print("\nAvailable Stocks")
    print("-" * 65)
    print(f"{'Symbol':<10}{'Company':<30}{'Price'}")
    print("-" * 65)

    for symbol, (company, price) in STOCK_PRICES.items():
        print(f"{symbol:<10}{company:<30}${price}")

    print("-" * 65) 


def get_portfolio():
    """Collect stock details from the user."""

    portfolio = []

    while True:
        try:
            stock_count = int(input("\nHow many different stocks do you own? "))
            if stock_count > 0:
                break
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input! Enter a valid number.")

    for i in range(1, stock_count + 1):

        print(f"\nStock {i}")

        while True:
            symbol = input("Enter Stock Symbol: ").upper()

            if symbol in STOCK_PRICES:
                break

            print("Stock not found! Choose a valid symbol.")

        while True:
            try:
                quantity = int(input("Enter Quantity: "))
                if quantity > 0:
                    break
                print("Quantity must be greater than 0.")
            except ValueError:
                print("Invalid quantity! Enter a valid number.")

        portfolio.append((symbol, quantity))

    return portfolio


def generate_summary(portfolio):
    """Generate portfolio summary."""

    total = 0
    summary = []

    for symbol, quantity in portfolio:

        company, price = STOCK_PRICES[symbol]
        investment = price * quantity
        total += investment

        summary.append({
            "company": company,
            "symbol": symbol,
            "quantity": quantity,
            "price": price,
            "investment": investment
        })

    return summary, total


def display_summary(summary, total):
    """Display portfolio summary."""

    print("\n" + "=" * 80)
    print(" " * 28 + "PORTFOLIO SUMMARY")
    print("=" * 80)

    print(f"{'Company':<30}{'Symbol':<10}{'Qty':<8}{'Price':<10}{'Investment'}")
    print("-" * 80)

    for stock in summary:
        print(
            f"{stock['company']:<30}"
            f"{stock['symbol']:<10}"
            f"{stock['quantity']:<8}"
            f"${stock['price']:<9}"
            f"${stock['investment']}"
        )

    print("-" * 80)
    print(f"{'Total Investment':<58}${total}")
    print("=" * 80)


def save_to_file(summary, total):
    """Save portfolio summary to a text file."""

    with open("portfolio_summary.txt", "w") as file:

        file.write("PORTFOLIO SUMMARY\n")
        file.write("=" * 80 + "\n")
        file.write(f"{'Company':<30}{'Symbol':<10}{'Qty':<8}{'Price':<10}{'Investment'}\n")
        file.write("-" * 80 + "\n")

        for stock in summary:
            file.write(
                f"{stock['company']:<30}"
                f"{stock['symbol']:<10}"
                f"{stock['quantity']:<8}"
                f"${stock['price']:<9}"
                f"${stock['investment']}\n"
            )

        file.write("-" * 80 + "\n")
        file.write(f"{'Total Investment':<58}${total}\n")

    print("\nPortfolio summary saved as 'portfolio_summary.txt'")


def main():

    print("=" * 45)
    print("         STOCK PORTFOLIO TRACKER")
    print("=" * 45)

    display_stocks()

    portfolio = get_portfolio()

    summary, total = generate_summary(portfolio)

    display_summary(summary, total)

    save_to_file(summary, total)


if __name__ == "__main__":
    main()
