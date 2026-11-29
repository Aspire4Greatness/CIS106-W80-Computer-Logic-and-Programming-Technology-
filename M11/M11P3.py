
def getComission(sales):
    if sales > 100000:
        commission = sales * 0.1
    else:
        commission = sales * .05
    
    target = sales * 1.05
    return commission, target
name = input("name? ")
sales = float(input("sales? "))
print()
commission, NYtarget = getComission(sales)

print('name: ', name)
print(f"Commission is ${commission:.2f}")
print(f"Next year's target is ${NYtarget:.2f}")






