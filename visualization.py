import matplotlib.pyplot as plt
import pandas as pd

def show_graphs():
    # to extract the data
    df = pd.read_csv("players.csv")

    # to get names
    players = df["username"]

    #win players
    win = df["win"]

    #bar chart
    plt.bar(players,win)

    #title
    plt.title("Players win comparison")

    # Axis
    plt.xlabel("Players")
    plt.ylabel("No of Wins")
    plt.grid()
    # show
    plt.show()

    # pie chart
    total_win = df["win"].sum()
    total_loss = df["loss"].sum()
    total_draw = df["draw"].sum()

    # store the values
    result = [total_win,total_loss,total_draw]

    # store the label
    labels = ["win","loss","draw"]

    # create the chart
    plt.pie(result, labels=labels, autopct="%1.1f%%")

    # title
    plt.title("Overall game result")

    plt.show()

    #Calculate the percentage
    df["Win_percentage"] = (df["win"]/df["total_games"]) * 100
    plt.savefig("Win_percentage.png")

    # bar garph
    plt.figure()
    plt.bar(df["username"],df["Win_percentage"], color="skyblue")

    # title and labels
    plt.title("Players win percentage comparision")
    plt.xlabel("Players")
    plt.ylabel("Win percentage(%)")

    # y-axis rnage
    plt.ylim(0,100)

    # gird
    plt.grid(axis="y", linestyle="--", alpha=0.5)

    # spacing
    plt.tight_layout()

    plt.show()

