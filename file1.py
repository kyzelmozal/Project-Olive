import nflreadpy as nfl
import numpy as np
import pandas as pd
# Installed pyarrow

season = 2026

player_name = "Chris Olave"

# Loading all players' stats
stats = nfl.load_player_stats([season]).to_pandas()

def generatePlayerSummary(player_name):
    player = stats[
        stats["player_display_name"].str.lower() == player_name.lower()
    ]

    position = player["position"].iloc[0]
    games_played = player["game_id"].nunique()

    rec = player["receptions"].sum()
    targets = player["targets"].sum()
    rec_yards = player["receiving_yards"].sum()
    yac = player["receiving_yards_after_catch"].sum()

    catch_per = rec / targets
    target_share = player["target_share"].mean()
    tpg = targets / games_played
    ypg = rec_yards / games_played

    ypt = rec_yards / targets
    ypr = rec_yards / rec
     
    avg_yac = yac / rec 


    player_summary = pd.DataFrame({
        "Player": [player_name],
        "pos": [position],
        "gp": [games_played],
        "rec": [rec],
        "tgt": [targets],
        "rec_yards": [rec_yards],
        "yac": [yac],
        "catch%": [catch_per],
        "tpg": [tpg],
        "ypg": [ypg],
        "ypt": [ypt],
        "ypr": [ypr],
        "avg_yac": [avg_yac],
        "target_share": [target_share]
    })

    print(player_summary)

generatePlayerSummary("Puka Nacua")
generatePlayerSummary("Jordyn Tyson")

