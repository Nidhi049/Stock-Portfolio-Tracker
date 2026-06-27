# ==========================================
#        STOCK PORTFOLIO TRACKER
# ==========================================
# Author : Your Name
# Language : Python
# Description:
# A simple program to calculate the total
# investment value of a stock portfolio.
# ==========================================

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 145
}

print("=" * 45)
print("      STOCK PORTFOLIO TRACKER")
print("=" * 45)

total_investment = 0
portfolio = {}

while True:
    stock = input("\nEnter Stock Symbol (AAPL, TSLA, GOOGL, MSFT, AMZN): ").upper()

    if stock not in stock_prices:
        print("❌ Stock not available.")
        continue

    try:
        quantity = int(input("Enter Quantity: "))

        if quantity <= 0:
            print("❌ Quantity must be greater than zero.")
            continue

    except ValueError:
        print("❌ Please enter a valid number.")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + quantity

    choice = input("Do you want to add another stock? (yes/no): ").lower()

    if choice != "yes":
        break

print("\n" + "=" * 45)
print("           PORTFOLIO SUMMARY")
print("=" * 45)

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment

    print(f"{stock:6} | Price: ${price:<5} | Qty: {quantity:<3} | Total: ${investment}")

print("=" * 45)
print(f"TOTAL INVESTMENT VALUE : ${total_investment}")
print("=" * 45)

save = input("\nSave result to a text file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio_result.txt", "w") as file:
        file.write("STOCK PORTFOLIO SUMMARY\n")
        file.write("=" * 40 + "\n")

        for stock, quantity in portfolio.items():
            price = stock_prices[stock]
            investment = price * quantity
            file.write(f"{stock} - Qty: {quantity}, Price: ${price}, Total: ${investment}\n")

        file.write("=" * 40 + "\n")
        file.write(f"TOTAL INVESTMENT VALUE: ${total_investment}")

    print("✅ Portfolio saved successfully as 'portfolio_result.txt'")
else:
    print("Thank you for using Stock Portfolio Tracker!")