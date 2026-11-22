def getAssessedValue(county, marketValue):
    if county == "cook":
        percent = 0.90
    elif county == "dupage":
        percent = 0.80
    elif county == "mchenry":
        percent = 0.75
    elif county == "kane":
        percent = 0.60
    else:
        percent = 0.70
    return marketValue * percent

totalMarket = 0.00
totalAssessed = 0.00

run = input("run assessed value calculator? (Yes or No) ")
run = run.lower()

while run == 'yes':
    county = input("enter county ").lower()
    marketValue = float(input("enter market value of home "))
    
    assessedValue = getAssessedValue(county, marketValue)

    totalMarket = totalMarket + marketValue
    totalAssessed = totalAssessed + assessedValue

    print(f"county is: {county}")
    print(f"market value is: ${marketValue:,.2f}")
    print(f"assessed value is: ${assessedValue:,.2f}")

    print()
    run = input("run assessed value calculator? (Yes or No) ")

print(f"total of all market values: ${totalMarket:,.2f}")
print(f"total of all assessed values: ${totalAssessed:,.2f}")