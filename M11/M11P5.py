total = 0.00
tax = 0.00

def getTotal(qty, price):
    global total, tax
    total = qty * price
    tax = total * 0.07

quantity = int(input("quantity? "))
unitPrice = float(input("unit price? "))

getTotal(quantity, unitPrice)
print()
print("Quantity:", quantity)
print(f"Unit price: ${unitPrice:.2f}")
print(f"Total: ${total:.2f}")
print(f"Tax: ${tax:.2f}")