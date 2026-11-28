import nflreadpy as nfl
import numpy as np
import pandas as pd

player_stats_db = nfl.load_player_stats(seasons=[2024, 2025, 2026]).to_pandas()
team_stats_db = nfl.load_team_stats(seasons=[2024, 2025, 2026]).to_pandas()
schedule_db = nfl.load_schedules().to_pandas()
pbp_db = nfl.load_pbp().to_pandas()

def rushing_yards_model1(player_name, season, week):

    player = player_stats_db[
        (player_stats_db["player_display_name"].str.lower() == player_name.lower()) &
        (player_stats_db["season"] == season) &
        (player_stats_db["week"] < week)
    ].sort_values("week")
    if player.empty:
        return "Player Not Found"

    team = player["team"].iloc[0]

    team_stats = player_stats_db[
        (player_stats_db["team"] == team) &
        (player_stats_db["season"] == season) &
        (player_stats_db["week"] < week)
    ].sort_values("week")

    # Rush Share
    player_rushes = player["carries"].sum()
    team_rushes = team_stats["carries"].sum()
    rush_share = player_rushes / team_rushes

    # Rush / Carry
    player_rusy = player["rushing_yards"].sum()
    rusy_per_carry = player_rusy / player_rushes

    # Average Team Rushes / Game
    team_rushes_per_game = team_rushes / team_stats["week"].nunique()

    # CALCULATE Predicted Rushing Yards
    predicted_rushing_yards = round(rush_share * rusy_per_carry * team_rushes_per_game, 2)
    return round(float(predicted_rushing_yards), 2)


