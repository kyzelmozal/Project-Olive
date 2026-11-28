import nflreadpy as nfl
import numpy as np
import pandas as pd

def recyM1(player_name, season, week):
    player_stats_db = nfl.load_player_stats([season]).to_pandas()
    team_stats_db = nfl.load_team_stats([season]).to_pandas()
    schedule_db = nfl.load_schedules([season]).to_pandas()

    player = player_stats_db["player_display_name"].str.lower() == player_name.lower()
    if not player.any():
        return None
    
    player_stats = player_stats_db[
        player & 
        (player_stats_db["week"] < week)
    ]

    player_games_list = player_stats["game_id"].unique()
    player_games_played = player_stats["game_id"].nunique()

    team = player_stats["team"].iloc[-1]
    team_stats = team_stats_db[
        (team_stats_db["team"] == team) & 
        (team_stats_db["week"] < week) &
        (team_stats_db["game_id"].isin(player_games_list))
    ]

    player_stats_ao = player_stats.agg({
        "receptions": "sum",
        "targets": "sum",
        "receiving_yards": "sum",
        "target_share": "mean"
    })
    team_stats_ao = team_stats.agg({
        "attempts": "sum",
    })

    pass_attempts_per_game = team_stats_ao["attempts"] / player_games_played
    target_share = player_stats_ao["target_share"]
    catch_rate = player_stats_ao["receptions"] / player_stats_ao["targets"]
    yards_per_rec = player_stats_ao["receiving_yards"] / player_stats_ao["receptions"]

    predicted_recy = pass_attempts_per_game * target_share * catch_rate * yards_per_rec

    
    return {
        "recyM1_prediction": round(float(predicted_recy), 2)
    }
