def track_portfolio():
    stock_prices = {
        "AAPL": 150.00,
        "GOOGL": 2800.00,
        "TSLA": 250.00,
        "MSFT": 300.00,
        "AMZN": 100.00
    }

    portfolio = {}

    print("Welcome to the Stock Portfolio Tracker!")
    print("Available stocks and their current prices:")
    for ticker, price in stock_prices.items():
        print(f" - {ticker}: ${price:.2f}")

    print("\nEnter your portfolio details. Type 'DONE' when you are finished.")

    while True:
        ticker = input("\nEnter Stock Ticker (or 'DONE'): ").upper().strip()

        if ticker == 'DONE':
            break

        if ticker not in stock_prices:
            print("Sorry, that stock is not in our database. Please select from the available list.")
            continue

        try:
            shares = float(input(f"Enter number of shares for {ticker}: "))
            if shares < 0:
                print("Shares cannot be negative. Try again.")
                continue

            if ticker in portfolio:
                portfolio[ticker] += shares
            else:
                portfolio[ticker] = shares

        except ValueError:
            print("Invalid input. Please enter a numerical value for shares.")

    print("\n--- Portfolio Summary ---")

    if not portfolio:
        print("Your portfolio is empty. Exiting tracker.")
        return

    total_investment = 0.0
    report_lines = ["Stock Portfolio Summary", "-----------------------"]

    for ticker, shares in portfolio.items():
        current_price = stock_prices[ticker]
        value = shares * current_price
        total_investment += value

        line = f"{ticker}: {shares} shares @ ${current_price:.2f} = ${value:.2f}"
        print(line)
        report_lines.append(line)

    summary_line = f"\nTotal Investment Value: ${total_investment:.2f}"
    print(summary_line)
    report_lines.append(summary_line)
    
    save_option = input("\nWould you like to save this report to a file? (yes/no): ").lower().strip()
    if save_option in ['yes', 'y']:
        filename = "portfolio_summary.txt"
        with open(filename, "w") as file:
            for line in report_lines:
                file.write(line + "\n")
        print(f"Report successfully saved to {filename} in your current directory.")


if __name__ == "__main__":
    track_portfolio()