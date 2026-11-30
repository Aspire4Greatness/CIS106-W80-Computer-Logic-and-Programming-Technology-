names = ['James','Timmy','Jimmy','Stan','Phineas','Isabella','Flambo','Perry','Smith','Ten']
scores = [90,50,70,80,60,100,20,50,90,99]

def findLowest(names, scores):
    lowest = 999
    end = 0
    while end < (len(scores)):
        if scores[end] < lowest:
            lowest = scores[end]
            Lindex = end
        end = end + 1
    return Lindex

lowestIndex = findLowest(names, scores)

def findHighest(names, scores):
    highest = 0
    end = 0
    while end < (len(scores)):
        if scores[end] > highest:
            highest = scores[end]
            Hindex = end
        end = end + 1
    return Hindex

HighestIndex = findHighest(names, scores)

print("Lowest is", names[lowestIndex], "with a score of", scores[lowestIndex], "\n")

print("Highest score is", names[HighestIndex], "with a score of", scores[HighestIndex])
