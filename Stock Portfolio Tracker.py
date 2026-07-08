# ===============================
# Stock Portfolio Tracker
# CodeAlpha Internship Project
# ===============================

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 145,
    "NFLX": 420
}

portfolio = {}
total_value = 0

print("=" * 40)
print("     STOCK PORTFOLIO TRACKER")
print("=" * 40)

while True:

    print("\nAvailable Stocks:")
    for stock, price in stock_prices.items():
        print(f"{stock} : ${price}")

    stock = input("\nEnter Stock Name (or 'done'): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available!")
        continue

    try:
        quantity = int(input("Enter Quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than 0")
            continue

    except ValueError:
        print("Invalid Quantity!")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + quantity

print("\n========== PORTFOLIO ==========")

for stock, quantity in portfolio.items():

    value = quantity * stock_prices[stock]
    total_value += value

    print(f"{stock:8} Qty: {quantity:<5} Price: ${stock_prices[stock]:<5} Value: ${value}")

print("-" * 35)
print(f"Total Investment Value = ${total_value}")

# Save Report
file = open("portfolio_report.txt", "w")

file.write("STOCK PORTFOLIO REPORT\n")
file.write("=" * 30 + "\n")

for stock, quantity in portfolio.items():
    value = quantity * stock_prices[stock]
    file.write(f"{stock} | Qty: {quantity} | Value: ${value}\n")

file.write("\n")
file.write(f"Total Investment = ${total_value}")

file.close()

print("\nPortfolio report saved as 'portfolio_report.txt'")
print("Thank You!")