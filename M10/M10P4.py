def getTicketPrice(miles):
    if miles >= 30:
        price = 12.00
    elif miles >= 20:
        price = 10.00
    elif miles >= 10:
        price = 8.00
    else:
        price = 5.00
    return price

totalTickets = 0.00

run = input("run train ticket calculator? (Yes or No ")
run = run.lower()

while run == 'yes':
    lastName = input("enter last name ")
    miles = float(input("enter miles from downtown chicago "))
    ticketPrice = getTicketPrice(miles)
    totalTickets = totalTickets + ticketPrice

    print(f"last name is: {lastName}")
    print(f"ticket price is: ${ticketPrice:.2f}")

    print()
    run = input("run train ticket calculator? (Yes or No) ")

print(f"total of all ticket prices: ${totalTickets:,.2f}")