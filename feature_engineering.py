# # This script will calculate team strength.
# '''What is Feature Engineering?

# Feature Engineering means:

# Converting raw data into meaningful numerical information (features) that an ML model can learn from.

# For example, the raw data contains:

# Home Team	Away Team	Score
# Brazil	Argentina	2-1
# France	Spain	1-1

# A model can't directly understand that Brazil is strong.

# So we create features like:

# Team	Win Rate	Goals Scored	Goals Conceded
# Brazil	0.72	  2500	            900'''

# import pandas as pd
# # Load cleaned data
# df=pd.read_csv("clean_results.csv")
# '''The CSV is loaded into memory.

# Example:

# home_team	away_team	home_score	away_score
# Brazil	   Argentina	   2	     1'''


# teams = set(df["home_team"]).union(set(df["away_team"]))
# '''
# Some teams appear as:

# home_team

# and some appear as:

# away_team

# We want every team.

# Example:

# Home Teams:

# ["Brazil", "France"]

# Away Teams:

# ["Argentina", "Spain"]

# Union combines them:

# {
#  "Brazil",
#  "Argentina",
#  "France",
#  "Spain"
# }

# The set() removes duplicates.

# '''
# team_stats=[]

# for team in teams:

#     home = df[df["home_team"] == team]
#     # when team is brazil:Find all matches where Brazil played at home.
#     '''Brazil vs Argentina
#        Brazil vs Germany
#        Brazil vs Spain'''
#     away = df[df["away_team"] == team]

#     matches = len(home) + len(away)
#     '''Count all Brazil matches.

# Example:

# Home matches = 500
# Away matches = 450

# Total:

# 950 matches'''

#     wins = (
#         (home["home_score"] > home["away_score"]).sum()
#         +
#         (away["away_score"] > away["home_score"]).sum()
#     )
#     # above counts wins for Brazil ...for its both home and away matches.

#     draws = (
#         (home["home_score"] == home["away_score"]).sum()
#         +
#         (away["away_score"] == away["home_score"]).sum()
#     )

#     losses = matches - (wins + draws)

#     goals_scored = (
#         home["home_score"].sum()
#         +
#         away["away_score"].sum()
#     )

#     goals_conceded = (
#         home["away_score"].sum()
#         +
#         away["home_score"].sum()
#     )

#     win_rate = wins / matches

#     team_stats=team_stats.append([
#         team,
#         matches,
#         wins,
#         draws,
#         losses,
#         goals_scored,
#         goals_conceded,
#         win_rate
#     ])

#     '''
#     [
#     "Brazil",
#     3,
#     2,
#     1,
#     0,
#     6,
#     2,
#     0.6667
# ]

# to the list.'''
# '''
# so:team_stats

# might look like:

# [
#  ["Brazil",3,2,1,0,6,2,0.67],
#  ["Argentina",1,0,0,1,1,2,0.00],
#  ["France",1,0,0,1,0,3,0.00],
#  ["Spain",1,0,1,0,1,1,0.00]
# ]

# '''
# statsdf=pd.DataFrame(team_stats,
#                      columns=[
#                             "team",
#                             "matches",
#                             "wins",
#                             "draws",
#                             "losses",
#                             "goals_scored",
#                             "goals_conceded",
#                             "win_rate"
                         
#                      ])
# '''
# Turns the list into:

# team	matches	wins	draws	losses	goals_scored	goals_conceded	win_rate
# Brazil	3	    2	   1	   0	    6	                  2     	0.67
# Argentina	1	0	   0	   1	   1	                  2	        0.00
# '''

# stats_df = statsdf.sort_values(
#     "win_rate",
#     ascending=False

# If win rates are:

# 0.30, 0.80, 0.50

# With:

# ascending=True → 0.30, 0.50, 0.80
# ascending=False → 0.80, 0.50, 0.30


# Highest win rate comes first.

# Example:

# Team	Win Rate
# Brazil	0.67
# Spain	0.50
# France	0.30'''
# print(statsdf.head(20))

# statsdf.to_csv(
#     "team_strength.csv",
#     index=False
# )


# print("\nSaved team_strength.csv")


import pandas as pd

df = pd.read_csv("clean_results.csv")

teams = set(df["home_team"]).union(set(df["away_team"]))
# set helps us get unique teams. 

team_stats = []

for team in teams:

    home = df[df["home_team"] == team]
    away = df[df["away_team"] == team]

    matches = len(home) + len(away)

    wins = (
        (home["home_score"] > home["away_score"]).sum()
        +
        (away["away_score"] > away["home_score"]).sum()
    )

    draws = (
        (home["home_score"] == home["away_score"]).sum()
        +
        (away["away_score"] == away["home_score"]).sum()
    )

    losses = matches - wins - draws

    goals_scored = (
        home["home_score"].sum()
        +
        away["away_score"].sum()
    )

    goals_conceded = (
        home["away_score"].sum()
        +
        away["home_score"].sum()
    )

    win_rate = wins / matches

    team_stats.append([
        team,
        matches,
        wins,
        draws,
        losses,
        goals_scored,
        goals_conceded,
        win_rate
    ])

stats_df = pd.DataFrame(
    team_stats,
    columns=[
        "team",
        "matches",
        "wins",
        "draws",
        "losses",
        "goals_scored",
        "goals_conceded",
        "win_rate"
    ]
)

stats_df = stats_df.sort_values(
    "win_rate",
    ascending=False
)

print(stats_df.head(20))

stats_df.to_csv(
    "team_strength.csv",
    index=False
)

print("\nSaved team_strength.csv")