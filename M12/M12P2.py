names = ['James','Timmy','Jimmy','Stan','Phineas','Isabella','Flambo','Perry','Smith','Ten']
scores = [90,50,70,80,60,100,20,50,90,100]


def displayNames(names, scores):
    end = 0
    while end < len(names):
        print(names[end])
        print(scores[end])
        end = end + 1
        
def reverseNames(names, scores):
    end = len(names) -1
    while end > -1:
        print(names[end])
        print(scores[end])
        end = end - 1
        

print()
print("forwards:")
displayNames(names, scores)
print()
print("backwards:")
reverseNames(names, scores)