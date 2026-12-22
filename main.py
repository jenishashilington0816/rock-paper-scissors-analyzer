import random
import csv
from analysis import show_analysis, show_leaderboard
from visualization import show_graphs

                  
def play_game():
     choices = ["rock","paper","scissor"]
     win = 0
     loss = 0
     draw = 0
     total_games = 0
     print("\n Welcome to the game...!!")

     players = {}
     # load existing players
     try:
           with open("players.csv","r") as file:
               reader = csv.DictReader(file)
               for row in reader:
                    username = row["username"]
                    players[username] = {
                         "win" : int(row["win"]),
                         "loss" : int(row["loss"]),
                         "draw" : int(row["draw"]),
                         "total_games" : int(row["total_games"])
                    }
     except FileNotFoundError:
           print("New player database will be created")

     while True:
               username = input("Enter your name:").strip().title()
               if username:
                    break
               else:
                    print("Name cannot be empty. Please enter your name.")
     if username in players:
          print("Welcome back..!")
     else:
          players[username] = {
               "win" : 0,
               "loss" : 0,
               "draw" : 0,
               "total_games" : 0
          }
          print("New player is created")
     print(players)


     while True:
          person_choice = input("Enter rock, paper or scissor: ").lower()
          if person_choice not in choices:
               print("Invalid choice")
               continue
          computer_choice = random.choice(choices)
          print("Computer choice:",computer_choice)
          print("Person choice:",person_choice)
          total_games += 1

          if computer_choice == person_choice:
               draw +=1
               print("Draw")
          elif ((person_choice == "rock" and computer_choice == "scissor") or
                    (person_choice == "paper" and computer_choice == "rock") or(person_choice == "scissor" and computer_choice == "paper")):
                    win +=1 
                    print("You WON..!!")
          else:
               loss +=1
               print("Computer WON..!!")


          while True:
                    play_again = input("Would you like to play the game: ").lower()
                    if play_again == "yes":
                         break
                    elif play_again == "no":
                              break
                    else:
                              print("Please enter yes or no:")
          if play_again == "no":
               break
             
     players[username]["win"] += win
     players[username]["loss"] += loss
     players[username]["draw"] += draw
     players[username]["total_games"] += total_games

     print("Player statistics")
     print("Username:", username)
     print("Total win:",players[username]["win"])
     print("Total loss:",players[username]["loss"])
     print("Total draw:",players[username]["draw"])
     print("Total games:",players[username]["total_games"])
     win_percentage = (players[username]["win"]/players[username]["total_games"] * 100)
     print("Win percentage:", win_percentage)

     # to save data in csv file
     with open("players.csv", "w", newline="") as file:
          fieldnames = ["username", "win", "loss", "draw", "total_games"]
          writer = csv.DictWriter(file,fieldnames=fieldnames)
          writer.writeheader()
          for name, stats in players.items():
               writer.writerow({
                    "username" : name,
                    "win" : stats["win"],
                    "loss" : stats["loss"],
                    "draw" : stats["draw"],
                    "total_games" : stats["total_games"]
               })
          print("Played data is saved successfully..!!!")

# menu for the game
def main():
      while True:
            print("---ROCK PAPER SCISSORS ANALYZER---")
            print("1. Play Game")
            print("2. Player Analysis")
            print("3. View Graph")
            print("4. view Leaderboard")
            print("5. Exit")

            choice = input("Enter your choice: ").strip()
            if choice == "1":
                  play_game()
            elif choice == "2":
                  show_analysis()
            elif choice == "3":
                 show_graphs()
            elif choice == "4":
                  show_leaderboard()
            elif choice == "5":
                  print("Thank you for using the application")
                  break
            else:
                  print("Invalid choice! Try again")
main()
                  
