# print([
#     col for col in player_stats_db.columns
#     if "rush" in col.lower()
# ])

# print([
#     col for col in team_stats_db.columns
#     if "rush" in col.lower()
# ])

# print([
#     col for col in pbp_db.columns
#     if any(x in col.lower() for x in
#            ["rush", "yardline", "goal", "rusher"])
# ])