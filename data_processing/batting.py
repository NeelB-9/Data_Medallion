import glob
import json
import os

import pandas as pd

project_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
json_path = os.path.join(project_path, "bronze", "extract", "*.json")
all_files = glob.glob(json_path)
'''x= 0
for file in all_files:
    x+=1
print(x)''' #for verifying total no of files
seasons = []

records = []
for files in all_files:
    with open(files) as json_file:
        data = json.load(json_file)
        match_id = os.path.basename(files).replace(".json", "")
        pd.set_option('display.max_rows', None)
        pd.set_option('display.max_columns', None)
        for innings in data["innings"]:
            for over in innings["overs"]:
                info = over["deliveries"]
                for x in range(len(info)):
                    info1 = info[x]
                    info2 = info[x]["runs"]
                    records.append({
                            "season" : data["info"]["season"],
                            "season_order": int(str(data["info"]["season"])[-2:]),
                            "match_id": match_id,
                            "team": innings["team"],
                            "batter": info1["batter"],
                            "bowler": info1["bowler"],
                            "batter_runs": info2["batter"],
                            "extras": info2["extras"],
                            "total": info2["total"]
                        })

table = pd.DataFrame(records)

batter_runs = table.groupby(["batter"])["batter_runs"].sum().sort_values(ascending=False)
batter_runs_team = table.groupby(["team","batter"])["batter_runs"].sum()
batter_runs_match= table.groupby(["match_id","team","batter"])["batter_runs"].sum()
batter_runs_season = table.groupby(["season","season_order","batter"])["batter_runs"].sum().reset_index().sort_values(by=["season_order","batter_runs"],ascending=[True,False])
#.reset index values so that it gets converted in dataframe and sort values work on series it dosent work
sixes= table[table["batter_runs"]==6].groupby("batter")["batter_runs"].count().reset_index(name="sixes").sort_values(by="sixes",ascending=False)
fours= table[table["batter_runs"]==4].groupby("batter")["batter_runs"].count().reset_index(name="fours").sort_values(by="fours",ascending=False)


silver_path = os.path.join(project_path, "silver", "batting_stats")
os.makedirs(silver_path, exist_ok=True)

batter_runs.to_csv(os.path.join(silver_path, "batter_runs.csv"))
batter_runs_team.to_csv(os.path.join(silver_path, "batter_runs_team.csv"),)
batter_runs_match.to_csv(os.path.join(silver_path, "batter_runs_match.csv"))
batter_runs_season.to_csv(os.path.join(silver_path, "batter_runs_season.csv"),index=False)
sixes.to_csv(os.path.join(silver_path, "sixes.csv"),index=False)
fours.to_csv(os.path.join(silver_path, "fours.csv"),index= False)
