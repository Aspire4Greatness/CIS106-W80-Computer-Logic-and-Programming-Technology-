names = ['James','Timmy','Jimmy','Stan','Phineas','Isabella','Flambo','Perry','Smith','Ten']

def displayNames(names):
    for name in names:
        print(name)
        


def reverseNames(names):
    backward = ['','','','','','','','','','']
    end = len(names) - 1
    start = 0
    while end >= 0:
        backward[start] = names[end]
        end = end - 1 
        start = start +1
    for name in backward:
        print(name)
    

print("forwards:")
displayNames(names)
print()
print("backwards:")
reverseNames(names)


