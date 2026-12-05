import pandas as pd
from file3_model1 import receiving_yards_model1
from file4_model2 import receiving_yards_model2, getUpcomingOpponent
from file5_actualrecy import get_actual_game_stats
from file12_rolling_rec_yards import receiving_yards_model3

def test1(player_name, season, week):
    opponent = getUpcomingOpponent(player_name, season, week)
    if opponent == "Player Not Found":
        print(f"{player_name}: Player Not Found")
        return None
    if opponent == "On Bye":
        print(f"{player_name}: On Bye Week")
        return None
    model1 = receiving_yards_model1(player_name, season, week)
    model2 = receiving_yards_model2(player_name, season, week)
    model3 = receiving_yards_model3(player_name, season, week)
    actual = get_actual_game_stats(player_name, season, week)
    if actual == "Player hasn't played yet":
        actual = 0

    return {
        "player_name": player_name,
        "season": season,
        "week": week,
        "opponent": opponent,
        "model1": model1,
        "model2": model2,
        "model3": model3,
        "actual": actual,
        "error1": model1 - actual if actual != 0 else None,
        "error2": model2 - actual if actual != 0 else None,
        "error3": model3 - actual if actual != 0 else None
    }


season = 2026
week = 13

# players = [
#     ("Blake Corum", 2026, 13),
#     ("Kyren Williams", 2026, 13),
#     ("Kenneth Walker III", 2026, 13)
# ]

players = [
    "Konata Mumpfield",
    "Tutu Atwell",
    "CJ Daniels",
    "Xavier Worthy",
    "Josh Downs",
    "Rashee Rice",
    "Travis Kelce"
]


results = [
    test1(player_name, season, week)
    for player_name in players
]

results_df = pd.DataFrame([
    r for r in results if r is not None
]) 


print(results_df.to_string(index=False))