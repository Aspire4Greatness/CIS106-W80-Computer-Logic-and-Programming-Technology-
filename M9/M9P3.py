def getMpg(miles, gallons):
    if gallons == 0:
        return 0.0
    return miles / gallons


trip_count = 0

run = input("Run mpg calculator? ")
run = run.lower()
while run == 'yes':
    city = input("enter destination city ")
    miles = float(input("enter miles travelled "))
    gallons = float(input("enter gallons used "))
    mpg = getMpg(miles, gallons)
    trip_count = trip_count + 1

    print(f"destination city is: {city}")
    print(f"miles travelled is: {miles:.1f}")
    print(f"miles per gallon is: {mpg:.2f}")

    print()
    run = input("run mpg calculator? ")

print(f"number of entries made: {trip_count}")