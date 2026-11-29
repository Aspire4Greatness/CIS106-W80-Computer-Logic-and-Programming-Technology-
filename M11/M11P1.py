
def getPrice(price, qty, rate):
    DPrice = price*qty*rate
    DAmount = price*qty - DPrice
    return DPrice, DAmount

price = float(input("Price? "))
quantity = int(input("quantity? "))
discount = 1-((float(input("discount percent? ")))/100)


discountPrice, discountAmount = getPrice(price, quantity, discount)

print("Quantity: ", quantity)
print("Price: $", price)
print(f"Discount amount: ${discountAmount:.2f}")
print(f"Discounted price: ${discountPrice:.2f}")