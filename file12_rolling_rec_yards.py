import nflreadpy as nfl
import numpy as np
import pandas as pd

player_stats_db = nfl.load_player_stats(seasons=[2024, 2025, 2026]).to_pandas()
team_stats_db = nfl.load_team_stats(seasons=[2024, 2025, 2026]).to_pandas()
schedule_db = nfl.load_schedules().to_pandas()
playbyplay_db = nfl.load_pbp().to_pandas()

def receiving_yards_model3(player_name, season, week):
    #1 Get player and team stats
    player_stats = player_stats_db[
        (player_stats_db["player_display_name"].str.lower() == player_name.lower()) &
        (player_stats_db["season"] == season) &
        (player_stats_db["week"] < week)
    ].sort_values("week")
    if player_stats.empty:
        return "Player Not Found"
    team = player_stats["team"].iloc[0]
    team_stats = player_stats_db[
        (player_stats_db["team"] == team) &
        (player_stats_db["season"] == season) &
        (player_stats_db["week"] < week)
    ].sort_values("week")

    #2 Get last 3 week player and team stats
    last_3_weeks = player_stats["week"].unique()[-3:]
    rolling_player_stats = player_stats[
        player_stats["week"].isin(last_3_weeks)
    ]
    rolling_team_stats = team_stats[
        team_stats["week"].isin(last_3_weeks)
    ]

    #3 Calcualte rolling target share
    rolling_player_targets = rolling_player_stats["targets"].sum()
    rolling_team_targets = rolling_team_stats["targets"].sum()
    rolling_target_share = rolling_player_targets / rolling_team_targets

    #4 Calculate rolling yards per target
    rolling_player_receiving_yards = rolling_player_stats["receiving_yards"].sum()
    rolling_yards_per_target = rolling_player_receiving_yards / rolling_player_targets

    #5 Calculate rolling team targets / game
    rolling_team_targets_per_game = rolling_team_targets / rolling_team_stats["week"].nunique()

    #6 Calculate and return predicted receiving yards
    predicted_receiving_yards = round(
        rolling_target_share * rolling_yards_per_target * rolling_team_targets_per_game
    )

    return float(predicted_receiving_yards)


