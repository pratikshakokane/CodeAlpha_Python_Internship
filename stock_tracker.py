
# Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

# Store user investments
portfolio = {}

total_investment = 0

print("================================")
print("     STOCK PORTFOLIO TRACKER")
print("================================")

print("\nAvailable stocks:")

for stock, price in stock_prices.items():
    print(stock, ":", "$", price)

# Ask how many stocks the user wants to enter
number_of_stocks = int(input("\nHow many different stocks do you own? "))

# Collect stock information
for i in range(number_of_stocks):

    stock_name = input("\nEnter stock symbol: ").upper()

    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))

        if quantity > 0:

            portfolio[stock_name] = quantity

            investment = stock_prices[stock_name] * quantity

            total_investment += investment

            print("Investment added successfully!")

        else:
            print("Quantity must be greater than zero.")

    else:
        print("Stock not available!")

# Display portfolio
print("\n========== YOUR PORTFOLIO ==========")

for stock, quantity in portfolio.items():

    investment = stock_prices[stock] * quantity

    print(stock, "Quantity:", quantity,
          "Investment: $", investment)

print("\nTotal Investment: $", total_investment)

# Save results to a text file
with open("portfolio.txt", "w") as file:

    file.write("STOCK PORTFOLIO REPORT\n")

    for stock, quantity in portfolio.items():

        investment = stock_prices[stock] * quantity

        file.write(
            f"{stock} | Quantity: {quantity} | Investment: ${investment}\n"
        )

    file.write(f"\nTotal Investment: ${total_investment}\n")

print("\nPortfolio saved successfully!")
