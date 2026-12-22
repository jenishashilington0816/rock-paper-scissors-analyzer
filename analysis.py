
import pandas as pd


# Load player data
def load_player_data():
    df = pd.read_csv("players.csv")

    df["Win_percentage"] = (
        df["win"] / df["total_games"]
    ) * 100

    return df


# Player performance analysis
def show_analysis():
    df = load_player_data()

    # Calculate statistics
    print("\n===== PLAYER PERFORMANCE ANALYSIS =====")

    print("Total Players:", len(df))
    print("Total Wins:", df["win"].sum())
    print("Total Losses:", df["loss"].sum())
    print("Total Draws:", df["draw"].sum())
    print("Total Games:", df["total_games"].sum())

    # Sort players according to wins
    sort_players = df.sort_values(
        by="win", ascending=False
    )

    print("\nPlayers sorted by wins:")
    print(sort_players)

    # Find players with more than 3 wins
    top_players = df[df["win"] > 3]

    print("\nPlayers with more than 3 wins:")
    print(top_players)

    # Find players with win percentage above 50
    good_players = df[df["Win_percentage"] > 50]

    print("\nPlayers with win percentage above 50:")
    print(good_players)

    # Find best player
    best_player = df.loc[df["Win_percentage"].idxmax()]

    print("\nBest Player:")
    print(best_player)

    # Player with highest wins
    top_winner = df.loc[df["win"].idxmax()]

    print("\nTop Player by Wins:")
    print("Username:", top_winner["username"])
    print("Wins:", top_winner["win"])

    # Player with highest win percentage
    top_percentage = df.loc[df["Win_percentage"].idxmax()]

    print("\nBest Win Percentage:")
    print("Username:", top_percentage["username"])
    print("Win Percentage:", top_percentage["Win_percentage"])

    # Player with most games
    most_games = df.loc[df["total_games"].idxmax()]

    print("\nMost Active Player:")
    print("Username:", most_games["username"])
    print("Total Games:", most_games["total_games"])


# Display leaderboard
def show_leaderboard():
    df = load_player_data()

    leaderboard = df.sort_values(
        by="Win_percentage",
        ascending=False
    )

    print("\n===== PLAYER LEADERBOARD =====")

    print(leaderboard[
        ["username", "win", "loss", "draw",
         "total_games", "Win_percentage"]
    ])

    # Export leaderboard
    leaderboard.to_csv(
        "player_leaderboard.csv", index=False
    )

    print("\nLeaderboard exported successfully!")
