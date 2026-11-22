def getRate(code):

    if code == 'L':
        return 25.00
    elif code == 'A':
        return 30.00
    else:
        return 50.00


total_pay = 0.00

run = input("Run pay calculator? ")
run = run.lower()
while run == 'yes':
    lastName = input("enter last name ")
    jobCode = input("enter job code (L, A, J) ").upper()
    hours = float(input("enter hours worked "))
    rate = getRate(jobCode)

    if hours > 40:
        pay = (40 * rate) + ((hours - 40) * rate * 1.5)
    else:
        pay = hours * rate

    total_pay = total_pay + pay

    print(f"last name is: {lastName}")
    print(f"Pay is: ${pay:,.2f}")

    print()
    run = input("run payroll calculator? ")

print(f"total of all payments is: ${total_pay:,.2f}")