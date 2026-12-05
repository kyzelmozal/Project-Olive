import nflreadpy as nfl
import numpy as np
import pandas as pd
season = 2026

# Loading all players' stats

player_stats_db = nfl.load_player_stats(seasons=[2024, 2025, 2026]).to_pandas()
team_stats_db = nfl.load_team_stats(seasons=[2024, 2025, 2026]).to_pandas()
schedule_db = nfl.load_schedules().to_pandas()
pbp_db = nfl.load_pbp().to_pandas()

def get_actual_game_stats(player_name, season, week):

    # 1. Find this week's week number (not used yet)
    today = pd.Timestamp.today().normalize()
    upcoming_games = schedule_db[pd.to_datetime(schedule_db["gameday"]).dt.normalize() >= today]
    current_week = upcoming_games["week"].min()

    # 2. Load up player stats for just that week
    player_stats = player_stats_db[
        (player_stats_db["player_display_name"].str.lower() == player_name.lower()) &
        (player_stats_db["season"] == season) &
        (player_stats_db["week"] == week)
    ]

    # 3. If no stats for that week, return
    if player_stats.empty:
        return "Player hasn't played yet"
    
    #4. Return just receiving yards for that week
    player_rusy = player_stats["rushing_yards"].iloc[0]
    return round(float(player_rusy), 2)
