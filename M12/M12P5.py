names = ['James','Timmy','Jimmy','Stan','Phineas','Isabella','Flambo','Perry','Smith','Ten']
batAverage = [90,50,70,80,60,100,20,50,90,99]

def displayNames(names, batAverage):
    end = 0
    while end < len(names):
        print(names[end])
        print(batAverage[end])
        end = end + 1

def findName(names, scores, search):
    end = 0
    while end < len(names):
        if search == names[end].lower():
            return end
        end = end + 1 
    return -1

#displayNames(names, batAverage)
cont = input("search name and batting average? ").lower()
while cont == 'yes':
    search = input("name? ").lower()
    index = findName(names, batAverage, search)
    if index == -1:
        print("Name not found")
    else:
        print("Name:", names[index], "\nscore:", batAverage[index])
        
    cont = input("search name and batting average? ").lower()