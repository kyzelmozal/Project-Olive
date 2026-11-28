from file3_model1 import recyM1
from file4_model2 import recyM2
from file5_actualrecy import getActualGameStats

def test1(player_name, season, week):
    return {
        "player_name": player_name,
        "season": season,
        "week": week,
        "opponent": recyM2(player_name, season, week)["upcoming_opponent"],
        "recyM1": recyM1(player_name, season, week)["recyM1_prediction"],
        "recyM2": recyM2(player_name, season, week)["recyM2_prediction"],
        "recyActual": getActualGameStats(player_name, season, week)["recy_actual"]
    }

print(test1("Courtland Sutton", 2026, 12))
print(test1("Jaylen Waddle", 2026, 12))



