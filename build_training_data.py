# now we move to actual ml part
import pandas as pd

matches = pd.read_csv("clean_results.csv")
strength = pd.read_csv("team_strength.csv")

strength=strength.set_index("team")
# print(strength.head())
#  print(strength.loc["Brazil"])

training_rows = []


for index, match in matches.iterrows():
    '''Imagine you have this match:

Home Team	Away Team	Score
Brazil	Argentina	2-1

Your goal is to turn this match into numbers that a machine can understand.

Step 1: Go Through Every Match
for _, match in matches.iterrows():

Meaning:

Take first match
Then second match
Then third match
...'''
    home_team = match["home_team"]
    away_team = match["away_team"]

    # Get team statistics
    home_stats = strength.loc[home_team]
    away_stats = strength.loc[away_team]

    # Features
    home_win_rate = home_stats["win_rate"]
    away_win_rate = away_stats["win_rate"]

    home_avg_goals = home_stats["goals_scored"] / home_stats["matches"]
    away_avg_goals = away_stats["goals_scored"] / away_stats["matches"]



    # Target
    if match["home_score"] > match["away_score"]:
        result = 0

    elif match["home_score"] < match["away_score"]:
        result = 2

    else:
        result = 1

    training_rows.append([
        home_win_rate,
        away_win_rate,
        home_avg_goals,
        away_avg_goals,
        result
    ])

training_df = pd.DataFrame(training_rows, columns=[
    "home_win_rate",
    "away_win_rate",
    "home_avg_goals",
    "away_avg_goals",
    "result"
])

print(training_df.head())

training_df.to_csv(
    "training_data.csv",
    index=False
)

print("Saved training_data.csv")