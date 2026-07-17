# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 170
}

portfolio = {}
total_value = 0

print("====================================")
print("     STOCK PORTFOLIO TRACKER")
print("====================================")

while True:
    stock = input("Enter Stock Symbol (AAPL, TSLA, GOOGL, MSFT, AMZN): ").upper()

    if stock not in stock_prices:
        print("❌ Stock not available!")
        continue

    try:
        quantity = int(input("Enter Quantity: "))
    except ValueError:
        print("❌ Please enter a valid number.")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + quantity

    choice = input("Do you want to add another stock? (yes/no): ").lower()
    if choice != "yes":
        break

print("\n========== PORTFOLIO ==========")

for stock, quantity in portfolio.items():
    investment = stock_prices[stock] * quantity
    total_value += investment

    print(f"\nStock: {stock}")
    print(f"Price    : ${stock_prices[stock]}")
    print(f"Quantity : {quantity}")
    print(f"Value    : ${investment}")

print("\n-----------------------------")
print(f"Total Investment Value = ${total_value}")

# Save report to a text file
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO REPORT\n")
    file.write("=========================\n\n")

    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity
        file.write(f"Stock: {stock}\n")
        file.write(f"Price: ${stock_prices[stock]}\n")
        file.write(f"Quantity: {quantity}\n")
        file.write(f"Value: ${investment}\n")
        file.write("-------------------------\n")

    file.write(f"\nTotal Investment Value = ${total_value}")

print("\n✅ Portfolio saved successfully in portfolio.txt")