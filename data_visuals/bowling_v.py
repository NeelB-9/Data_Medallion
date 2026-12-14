import os
import pandas as pd
import matplotlib.pyplot as plt

project_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bowling_path = os.path.join(project_path, "silver", "bowling_stats")
gold_path_v = os.path.join(project_path, "gold", "visualizations")
gold_path_s = os.path.join(project_path, "gold", "statistics")
os.makedirs(gold_path_v, exist_ok=True)
os.makedirs(gold_path_s, exist_ok=True)

'''MOST WICKETS'''
wickets_path = os.path.join(bowling_path, "wickets.csv")
df = pd.read_csv(wickets_path)
df = df.head(10)
bowlers = df["bowler"]
wickets = df["wickets"]
plt.figure(figsize=(10, 8))
plt.bar(bowlers, wickets, color="magenta")
plt.xlabel("BOWLER")
plt.ylabel("WICKETS")
plt.title("TOP 10 WICKET TAKERS")
plt.xticks(rotation=45)
plt.savefig(os.path.join(gold_path_v, "top_10_wickettackers.png"))
df.to_csv(os.path.join(gold_path_s, "top_10_wickettackers.csv"),index=False)
plt.show()
'''MOST FIFERS'''
fifer_path = os.path.join(bowling_path, "fifer.csv")
df1 = pd.read_csv(fifer_path)
df1 = df1.head(10)
bowlers = df1["bowler"]
fifers = df1["fifers"]
plt.figure(figsize=(10, 8))
plt.bar(bowlers, fifers, color="orange")
plt.xlabel("BOWLER")
plt.ylabel("FIVE WICKET HAULS")
plt.title("TOP 10 FIVE WICKET HAULS")
plt.xticks(rotation=45)
plt.show()
plt.savefig(os.path.join(gold_path_v, "top_10_fifers.png"))
df1.to_csv(os.path.join(gold_path_s, "to_10_fifers.csv"),index=False)


