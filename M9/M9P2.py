def getAverage(hits, atBats):
    avg = hits / atBats
    return avg


player_count = 0

run = input("Run batting average calculator? ")
run = run.lower()
while run == 'yes':
    lastName = input("enter last name ")
    hits = int(input("enter hits "))
    atBats = int(input("enter at bats "))
    average = getAverage(hits, atBats)
    player_count = player_count + 1

    print(f"last name is: {lastName}")
    print(f"batting average is: {average:.3f}")

    print()
    run = input("run batting average calculator? ")

print(f"number of players entered: {player_count}")