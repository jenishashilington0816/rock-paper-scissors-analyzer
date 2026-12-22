
import csv

players = [
    {"Username": "Jenisha", "Win": 3, "Loss": 2, "Draw": 1},
    {"Username": "Rahul", "Win": 5, "Loss": 1, "Draw": 2}
]

with open("players.csv", "w", newline="") as file:

    fieldnames = ["Username", "Win", "Loss", "Draw"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    writer.writerows(players)

print("Player data saved successfully!")


new_player = {
    "Username": "Jeru",
    "Win": 2,
    "Loss": 1,
    "Draw": 2
}

with open("players.csv", "a", newline="") as file:
    fieldnames = ["Username", "Win", "Loss", "Draw"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writerow(new_player)

print("New player added!")
with open("players.csv","r")as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row)