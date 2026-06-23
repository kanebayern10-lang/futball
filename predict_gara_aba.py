import pandas as pd
import joblib
model=joblib.load("football.pkl")
# hwr=float(input("Enter home win rate: "))
# awr=float(input("Enter away win rate: "))
# hag=float(input("Enter home average goals: "))
# aag=float(input("Enter away average goals: "))

home_win_rate = 0.73
away_win_rate = 0.68

home_avg_goals = 2.4
away_avg_goals = 2.1

match = pd.DataFrame([
    [
        home_win_rate,
        away_win_rate,
        home_avg_goals,
        away_avg_goals
    ]
], columns=[
    "home_win_rate",
    "away_win_rate",
    "home_avg_goals",
    "away_avg_goals"
])

prediction = model.predict(match)

print(prediction)
prob = model.predict_proba(match)
if prediction[0] == 0:
    print ("Home team is predicted to win with probability", prob[0][0])
elif prediction[0] == 1:
    print ("Away team is predicted to win with probability", prob[0][1])
else:
    print ("The match is predicted to end in a draw with probability", prob[0][2])
# print(prob)
# for i in range(1000):
    