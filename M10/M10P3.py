totalMSRP = 0.00
totalSales = 0.00
def getOutDoorPrice(make, model, elecCode, MSRP):
    discount = 0
    if elecCode == 'y':
        discount = 0.30
    else:
        if make == 'honda':
            if model == 'accord':
                discount = 0.10
            else:
                discount = 0.05
        elif make == 'toyota':
            if model == 'rav4':
                discount =  0.15
            else:
                discount = 0.05
        else:
            discount = 0.05
    
    pretax = float(MSRP * (1-discount))
    postTax = float(pretax * 1.07)
    return postTax
            
run = input("run out the door price calculator? ")
run = run.lower()

while run == 'yes':
    make = input("enter make ").lower()
    model = input("enter model ").lower()
    eCode = input("is the car electric, y or n ").lower()
    msrp = float(input("what is the msrp? "))
    endPrice = getOutDoorPrice(make, model, eCode, msrp)
    
    totalMSRP = totalMSRP + msrp
    totalSales = endPrice+totalSales
    print(f"total out the door: ${endPrice:,.2f}\n")

    run = input("run out the door price calculator? ")

print(f"total msrp's: ${totalMSRP:,.2f}")
print(f"total sales: ${totalSales:,.2f}")