def getWallArea(length, width, height):
    surfaceArea = (length * height * 2) + (2 * height * width)
    return surfaceArea


def getCeilingArea(length, width):
    ceilingArea = length * width
    return ceilingArea


run = input("Run paint calculator? ")
run = run.lower()

while run == 'yes':
    length = float(input("enter room length "))
    width = float(input("enter room width "))
    height = float(input("enter room height "))

    wallArea = getWallArea(length, width, height)
    wallGallons = wallArea / 50

    ceilingArea = getCeilingArea(length, width)
    ceilingGallons = ceilingArea / 50

    print(f"gallons of paint needed for wall: {wallGallons:.2f}")
    print(f"gallons of paint needed for ceiling: {ceilingGallons:.2f}\n")
    run = input("Run paint calculator? ")