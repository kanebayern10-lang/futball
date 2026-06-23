for _, row in matches.iterrows():

#     home = row["home_team"]
#     away = row["away_team"]

#     if home not in strength.index:
#         continue

#     if away not in strength.index:
#         continue

#     home_win_rate = strength.loc[home, "win_rate"]
#     away_win_rate = strength.loc[away, "win_rate"]

#     home_goals = strength.loc[home, "goals_scored"] / strength.loc[home, "matches"]
#     away_goals = strength.loc[away, "goals_scored"] / strength.loc[away, "matches"]

#     if row["home_score"] > row["away_score"]:
#         result = 0      # Home win

#     elif row["home_score"] < row["away_score"]:
#         result = 2      # Away win

#     else:
#         result = 1      # Draw

#     training_rows.append([
#         home_win_rate,
#         away_win_rate,
#         home_goals,
#         away_goals,
#         result
#     ])
