import nflreadpy as nfl
import numpy as np
import pandas as pd

player_stats_db = nfl.load_player_stats(seasons=[2024, 2025, 2026]).to_pandas()
team_stats_db = nfl.load_team_stats(seasons=[2024, 2025, 2026]).to_pandas()
schedule_db = nfl.load_schedules().to_pandas()
pbp_db = nfl.load_pbp().to_pandas()

def getDefenseStats(team, season, week):
    defense_stats = player_stats_db[
        (player_stats_db["opponent_team"] == team) &
        (player_stats_db["season"] == season) &
        (player_stats_db["week"] < week)
    ]

    # 2. Group database by defense and their allowed passing yards, attempts, and targets
    defense_stats = (
        defense_stats.groupby("week")[["rushing_yards", "carries"]].sum()
    )

    return round(defense_stats["rushing_yards"].mean(), 2), round(defense_stats["carries"].mean(), 2)

def getUpcomingOpponent(player_name, season, week):
    player = player_stats_db[
        (player_stats_db["player_display_name"].str.lower() == player_name.lower()) &
        (player_stats_db["season"] == season) &
        (player_stats_db["week"] < week)
    ]
    if player.empty:
        return "Player Not Found"
    
    team = player["team"].iloc[-1]
    
    game_upcoming = schedule_db[
        (schedule_db["season"] == season) &
        (schedule_db["week"] == week) &
        ((schedule_db["home_team"] == team) | (schedule_db["away_team"] == team))
    ]

    if game_upcoming.empty:
         return "On Bye"

    opponent_upcoming = game_upcoming["home_team"].iloc[0] if game_upcoming["away_team"].iloc[0] == team else game_upcoming["away_team"].iloc[0]

    # 3. Return upcoming defense
    return opponent_upcoming

def rushing_yards_model2(player_name, season, week):
    player = player_stats_db[
        (player_stats_db["player_display_name"].str.lower() == player_name.lower()) &
        (player_stats_db["season"] == season) &
        (player_stats_db["week"] < week)
    ]
    if player.empty:
        return None

    avg_player_carries = player["carries"].mean()
    upcoming_defense = getUpcomingOpponent(player_name, season, week)
    if upcoming_defense in ["Player Not Found", "On Bye"]:
        return None
    avg_alwd_rusy, avg_alwd_carries = getDefenseStats(upcoming_defense, season, week)

    predicted_rushing_yards = avg_player_carries * (avg_alwd_rusy / avg_alwd_carries)
    return round(float(predicted_rushing_yards), 2)
