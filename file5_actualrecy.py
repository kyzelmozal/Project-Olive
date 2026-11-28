import nflreadpy as nfl
import numpy as np
import pandas as pd
season = 2026

# Loading all players' stats


def getActualGameStats(player_name, season, week):
    player_stats_db = nfl.load_player_stats([season]).to_pandas()
    schedule_db = nfl.load_schedules([season]).to_pandas()

    # 1. Find this week's week number (not used yet)
    today = pd.Timestamp.today().normalize()
    upcoming_games = schedule_db[pd.to_datetime(schedule_db["gameday"]).dt.normalize() >= today]
    current_week = upcoming_games["week"].min()

    # 2. Load up player stats for just that week
    player = player_stats_db["player_display_name"].str.lower() == player_name.lower()
    player_stats = player_stats_db[player & (player_stats_db["week"] == week)]

    # 3. If no stats for that week, return
    if player_stats.empty:
        print("Player hasn't played yet")
        return {
            "recy_actual": "Player hasn't played yet"
        }
    
    #4. Return just receiving yards for that week
    player_recy = player_stats["receiving_yards"].iloc[0]
    return {
        "recy_actual": round(float(player_recy), 2)
    }
