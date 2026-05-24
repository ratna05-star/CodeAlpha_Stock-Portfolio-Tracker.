stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320
}

total_investment = 0

print("=================================")
print("      STOCK PORTFOLIO TRACKER")
print("=================================")

n = int(input("How many stocks do you want to add? "))

for i in range(n):
    stock_name = input("\nEnter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        price = stock_prices[stock_name]
        investment = price * quantity
        total_investment += investment

        print("Price per stock:", price)
        print("Investment value:", investment)

    else:
        print("Stock not found!")

print("\n=================================")
print("Total Investment Value:", total_investment)
print("=================================")

save = input("Do you want to save result in file? (yes/no): ").lower()

if save == "yes":
    file = open("portfolio.txt", "w")

    file.write("STOCK PORTFOLIO RESULT\n")
    file.write("-----------------------\n")
    file.write("Total Investment Value: ")
    file.write(str(total_investment))

    file.close()

    print("Result saved in portfolio.txt")

print("Program Finished!")