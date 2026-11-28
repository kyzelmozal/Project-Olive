import nflreadpy as nfl
import numpy as np
import pandas as pd

from file5_actualrecy import getActualGameStats

def getDefenseStats(team, season, week):
    player_stats_db = nfl.load_player_stats([season]).to_pandas()

    # 1. Use only regular season games
    defense_stats = player_stats_db[
        (player_stats_db["season_type"] == "REG") &
        (player_stats_db["week"] < week)
    ].copy()

    # 2. Group database by defense and their allowed passing yards, attempts, and targets
    defense_stats = (
        defense_stats.groupby(["season", "week", "opponent_team"])
        [["passing_yards", "attempts", "targets"]]
        .sum()
        .reset_index()
    )

    # 3. Rename columns
    defense_stats = defense_stats.rename(
        columns={
            "opponent_team": "defense_team",
            "passing_yards": "defense_alwd_pasy",
            "attempts": "defense_alwd_pasa",
            "targets": "defense_alwd_tgts",
        }
    )

    # 4. Return stats of each week of the entered defense
    defense_stats = defense_stats[defense_stats["defense_team"] == team]

    # 5. Sum each stat
    defense_stats = defense_stats[["defense_alwd_pasy", "defense_alwd_pasa", "defense_alwd_tgts"]].sum()

    return defense_stats

def getUpcomingOpponent(player_name, season, week):
    player_stats_db = nfl.load_player_stats([season]).to_pandas()
    schedule_db = nfl.load_schedules([season]).to_pandas()

    # 1. Basic Definitions
    player = player_stats_db["player_display_name"].str.lower() == player_name.lower()
    player_stats = player_stats_db[player & (player_stats_db["week"] < week)]
    team = player_stats["team"].iloc[-1]

    # 2. Find upcoming defense
    game_upcoming = schedule_db[
        (schedule_db["week"] == week) &
        ((schedule_db["home_team"] == team) | (schedule_db["away_team"] == team))
    ]

    if game_upcoming.empty:
         return "On Bye"

    opponent_upcoming = game_upcoming["home_team"].iloc[0] if game_upcoming["away_team"].iloc[0] == team else game_upcoming["away_team"].iloc[0]

    # 3. Return upcoming defense
    return opponent_upcoming

def recyM2(player_name, season, week):
    player_stats_db = nfl.load_player_stats([season]).to_pandas()

    # 1. Define basic variables
    player = player_stats_db["player_display_name"].str.lower() == player_name.lower()
    player_stats = player_stats_db[player & (player_stats_db["week"] < week)]
    # 1.5 Defend no player found (wrong spelling, etc.)
    if player_stats.empty: 
        # print("Player not found")
        return None
    player_tgts = player_stats["targets"].sum()
    player_gp = player_stats["game_id"].nunique()
    upcoming_defense = getUpcomingOpponent(player_name, season, week)
    upcoming_defense_stats = getDefenseStats(upcoming_defense, season, week)
    if upcoming_defense_stats["defense_alwd_tgts"] == 0:
        return {
                "recyM2_prediction": "None",
                "upcoming_opponent": "Bye Week"
            }

    # 2. Get average player targets and average allowed receiving yards per target (recyptgt)
    average_player_tgts = player_tgts / player_gp
    average_allowed_recyPtgt = upcoming_defense_stats["defense_alwd_pasy"] / upcoming_defense_stats["defense_alwd_tgts"]

    # 3. Predict total receiving yards this upcoming game
    predicted_recy = average_player_tgts * average_allowed_recyPtgt

    return {
        "recyM2_prediction": round(float(predicted_recy), 2),
        "upcoming_opponent" : upcoming_defense
    }