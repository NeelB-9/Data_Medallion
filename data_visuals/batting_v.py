import os
import pandas as pd
import matplotlib.pyplot as plt
project_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
batter_runs_path = os.path.join(project_path,'silver','batting_stats','batter_runs.csv')
gold_path_v = os.path.join(project_path, "gold", "visualizations")
gold_path_s = os.path.join(project_path, "gold", "statistics")
batter_runs = pd.read_csv(batter_runs_path)
os.makedirs(gold_path_s, exist_ok=True)
os.makedirs(gold_path_v, exist_ok=True)

'''MOST RUNS'''
df = pd.read_csv(batter_runs_path)
df = df.head(10)
batters = df['batter']
batter_runs = df['batter_runs']
plt.bar(batters,batter_runs,color='magenta')
plt.xlabel('BATSMAN')
plt.ylabel('RUNS')
plt.title('TOP 10 RUNSCORERS')
plt.xticks(rotation=45)
plt.savefig(os.path.join(gold_path_v,'top_10_runscorers.png'))
plt.show()

'''RUNS BY SEASON'''
batter_runs_season_path = os.path.join(project_path,'silver','batting_stats','batter_runs_season.csv')
df1 = pd.read_csv(batter_runs_season_path)
df1 = df1.groupby("season_order").head(1)
df1.to_csv(os.path.join(gold_path_s,'batter_runs_season.csv'),index=False)
plt.figure(figsize=(10, 8))
batsman = df1["batter"]
runs = df1["batter_runs"]
plt.bar(batsman,runs)
plt.xlabel('BATSMAN')
plt.ylabel('RUNS')
plt.xticks(rotation=45)
plt.title('TOP RUNSCORERS BY SEASON')
plt.savefig(os.path.join(gold_path_v,'batter_runs_season.png'))
plt.show()
'''MOST FOURS'''
fours_path = os.path.join(project_path,'silver','batting_stats','fours.csv')
df2 = pd.read_csv(fours_path)
df2 = df2.head(20)
df2.to_csv(os.path.join(gold_path_s,'fours.csv'),index=False)
batsman = df2["batter"]
fours = df2["fours"]
plt.figure(figsize=(10, 15))
plt.pie(fours,labels=batsman,autopct="%1.1f%%")
plt.title('TOP FOURS HITTERS')
plt.savefig(os.path.join(gold_path_v,'fours.png'))
plt.show()

'''MOST SIXES'''
six_path = os.path.join(project_path,'silver','batting_stats','sixes.csv')
df3 = pd.read_csv(six_path)
df3 = df3.head(20)
df3.to_csv(os.path.join(gold_path_s,'sixes.csv'),index=False)
batsman = df3["batter"]
sixes = df3["sixes"]
plt.figure(figsize=(10, 8))
plt.pie(sixes,labels=batsman,autopct="%1.1f%%")
plt.title('TOP SIXES HITTERS')
plt.savefig(os.path.join(gold_path_v,'sixes.png'))
plt.show()