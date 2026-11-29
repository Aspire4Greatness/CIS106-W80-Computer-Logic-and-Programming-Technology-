def getAverages(g1, g2, g3, hdcp):
    avg = (g1 + g2 + g3) / 3
    avgHdcp = avg + hdcp
    return avg, avgHdcp

lastName = input("last name? ")
game1 = int(input("game 1 score? "))
game2 = int(input("game 2 score? "))
game3 = int(input("game 3 score? "))
handicap = int(input("handicap? "))

average, averageHandicap = getAverages(game1, game2, game3, handicap)

print("Last name: ", lastName)
print(f"Average score: {average:.2f}")
print(f"Average score with handicap: {averageHandicap:.2f}")