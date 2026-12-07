
def make_directory(file):
    players = {}
    f = open(file)
    for line in f:
        parts = line.split()
        #print(parts)
        name = parts[0]
        #print(name)
        players[name] = float(parts[1])
    f.close()
    return players

def show_players(players):
    print("Player      Avg")
    for name in players:
        print(f"{name:<6} {players[name]:>10}")

players = make_directory("Players.txt")
show_players(players)





