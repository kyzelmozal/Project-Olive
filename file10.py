import pandas as pd
from file7 import rushing_yards_model1
from file8 import rushing_yards_model2, getUpcomingOpponent
from file9_actualrusy import get_actual_game_stats
from file11_rolling_rushing_yards_model1 import rushing_yards_model3

def test1(player_name, season, week):
    opponent = getUpcomingOpponent(player_name, season, week)
    if opponent == "Player Not Found":
        print(f"{player_name}: Player Not Found")
        return None
    if opponent == "On Bye":
        print(f"{player_name}: On Bye Week")
        return None
    model1 = rushing_yards_model1(player_name, season, week)
    model2 = rushing_yards_model2(player_name, season, week)
    model3 = rushing_yards_model3(player_name, season, week)
    actual = get_actual_game_stats(player_name, season, week)
    if actual == "Player hasn't played yet":
        print(f"{player_name}: Player hasn't played yet")
        return None

    return {
        "player_name": player_name,
        "season": season,
        "week": week,
        "opponent": opponent,
        "model1": model1,
        "model2": model2,
        "model3": model3,
        "actual": actual,
        "error1": round((model1 - actual) / (actual), 4) * 100 if actual != 0 else None,
        "error2": round((model2 - actual) / (actual), 4) * 100 if actual != 0 else None,
        "error3": round((model3 - actual) / (actual), 4) * 100 if actual != 0 else None
    }

players = [
    ("Saquon Barkley", 2024, 10),
    ("Derrick Henry", 2024, 12),
    ("Josh Jacobs", 2024, 8),
    ("Jahmyr Gibbs", 2024, 14),
    ("Bijan Robinson", 2024, 11),
    ("Kyren Williams", 2024, 7),
    ("Jonathan Taylor", 2024, 13),
    ("James Cook", 2024, 9),
    ("Aaron Jones", 2024, 15),
    ("Joe Mixon", 2024, 6),
    ("Alvin Kamara", 2024, 10),
    ("David Montgomery", 2024, 12),
    ("Kenneth Walker III", 2024, 8),
    ("Chuba Hubbard", 2024, 14),
    ("Bucky Irving", 2024, 11),
    ("Rachaad White", 2024, 5),
    ("Tony Pollard", 2024, 13),
    ("Najee Harris", 2024, 9),

    ("Saquon Barkley", 2025, 5),
    ("Derrick Henry", 2025, 11),
    ("Josh Jacobs", 2025, 14),
    ("Jahmyr Gibbs", 2025, 12),
    ("Bijan Robinson", 2025, 8),
    ("Kyren Williams", 2025, 7),
    ("Jonathan Taylor", 2025, 10),
    ("James Cook", 2025, 8),
    ("Chase Brown", 2025, 13),
    ("Bucky Irving", 2025, 9),
    ("Christian McCaffrey", 2025, 6),
    ("David Montgomery", 2025, 11),
    ("Kenneth Walker III", 2025, 12),
    ("Alvin Kamara", 2025, 14),
    ("Aaron Jones", 2025, 7),
    ("Chuba Hubbard", 2025, 10),
    ("Rachaad White", 2025, 13),

    ("Bijan Robinson", 2026, 12),
    ("Jahmyr Gibbs", 2026, 9),
    ("David Montgomery", 2026, 11),
    ("Bucky Irving", 2026, 8),
    ("Jonathan Taylor", 2026, 10),
    ("Chase Brown", 2026, 7),
    ("Saquon Barkley", 2026, 6),
    ("Derrick Henry", 2026, 13),
    ("Josh Jacobs", 2026, 9),
    ("James Cook", 2026, 11),
    ("Kyren Williams", 2026, 5),
    ("Kenneth Walker III", 2026, 12),
    ("Alvin Kamara", 2026, 8),
    ("Christian McCaffrey", 2026, 10),
    ("Chuba Hubbard", 2026, 7),
]

results = [
    test1(player_name, season, week)
    for player_name, season, week, in players
]

results_df = pd.DataFrame([
    r for r in results if r is not None
]) 


print(results_df.to_string(index=False))

print("Model 1 MAPE:", results_df["error1"].abs().mean())
print("Model 2 MAPE:", results_df["error2"].abs().mean())
print("Model 3 MAPE:", results_df["error3"].abs().mean())
