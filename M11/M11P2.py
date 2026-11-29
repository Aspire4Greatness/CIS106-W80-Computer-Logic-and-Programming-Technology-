

def getScores(s1, s2, s3):
    Total = s1 + s2 + s3
    Avg = Total / 3
    return Total, Avg

lastName = input("last name? ")
exam1 = float(input("exam 1 score? "))
exam2 = float(input("exam 2 score? "))
exam3 = float(input("exam 3 score? "))

totalPoints, average = getScores(exam1, exam2, exam3)

print("Last name: ", lastName)
print(f"Total points: {totalPoints:.2f}")
print(f"Average exam score: {average:.2f}")