grand_total = 0.00

def getPrice(prc, qty):
    mult = float(prc*qty)
    if mult > 10000.00:
        mult = mult * .9
        
    return mult
    

run = input("Run price getter? ")
run = run.lower()
while run == 'yes':
    price = float(input("enter price "))
    quantity = int(input("enter quantity "))
    total = getPrice(price, quantity)
    grand_total = total + grand_total
    
    print(f"quantity is: {quantity:>4}")
    print(f"price is: ${price:.2f}")
    print(f"total is: ${total:.2f}")
    
    print()
    run = input("run price getter? ")

print(f"grand total is: ${grand_total:.2f}")

