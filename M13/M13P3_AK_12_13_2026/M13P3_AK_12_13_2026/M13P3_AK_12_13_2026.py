
#M13P3: Player Dictionary with Batting Averages

#Function to display player names and averages
def display_players(players):
    print("Player Names and Batting Averages")
    print()

    print(f"{'Last Name':<20}{'Batting Average':>18}")
    print("-" * 38)

    for name in players:
        print(f"{name:<20}{players[name]:>18.3f}")


#Input
players = {}

file = open("M13P3.txt", "r")

while True:
    last_name = file.readline()

    if last_name == "":
        break

    last_name = last_name.strip()
    average = float(file.readline())

    players[last_name] = average

file.close()

#Process and Output
display_players(players)
