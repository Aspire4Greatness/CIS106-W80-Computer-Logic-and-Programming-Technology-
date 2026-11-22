#Allow the user to enter student last name, credit hours and district code. Use a function to
#compute tuition owed. Charge In district (code of I) $250 per credit hour. Out of district (code of
#O) is $550 per credit hour. The function should receive credit hours and district code and return
#tuition owed. Display student name and tuition owed. Sum and display total of all tuition owed.
total = 0.00
def getTuition(stat, hrs):
    if stat == "I":
        tuition = hrs * 250
    else:
        tuition = hrs*550
    return tuition


run = input("Run tuition calculator? ")
run = run.lower()

while run == 'yes':
    lastName = input("enter last name ")
    code = input("enter district code I or O ").upper()
    hours = float(input("enter number of credit hours "))
    cost = getTuition(code,hours)
    total = total + cost

    print(f"last name is: {lastName}")
    print(f"tuition owed: ${cost:,.2f}")

    print()
    run = input("run tuition calculator? ")

print(f"total of all tuitions: ${total:,.2f}")
