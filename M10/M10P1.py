def getForecast(month, sales):
    if month == "jan" or month == "feb" or month == "mar":
        percent = 0.10
    elif month == "apr" or month == "may" or month == "jun":
        percent = 0.15
    elif month == "jul" or month == "aug" or month == "sep":
        percent = 0.20
    else:
        percent = 0.25
    return sales * (1 + percent)


run = input("Run sales forecast? ")
run = run.lower()

while run == 'yes':
    lastName = input("enter last name ")
    month = input("enter month ").lower()
    sales = float(input("enter sales "))
    nextSales = getForecast(month, sales)

    print(f"last name is: {lastName}")
    print(f"next month's forecast is: ${nextSales:,.2f}")

    print()
    run = input("run sales forecast? ")