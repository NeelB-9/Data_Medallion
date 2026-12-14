import glob
import json
import os
import pandas as pd

project_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
json_path = os.path.join(project_path, "bronze", "extract", "*.json")
all_files = glob.glob(json_path)

records = []

credited_wickets = [
    "bowled",
    "caught",
    "caught and bowled",
    "lbw",
    "stumped",
    "hit wicket"
]

for files in all_files:
    with open(files) as json_file:
        data = json.load(json_file)

        match_id = os.path.basename(files).replace(".json", "")
        date = data["info"]["dates"][0]

        for innings in data["innings"]:
            batting_team = innings["team"]

            bowling_team = next(
                team for team in data["info"]["teams"]
                if team != batting_team
            )

            for over in innings["overs"]:
                for delivery in over["deliveries"]:
                    wickets = delivery.get("wickets", [])

                    for wicket in wickets:
                        if wicket["kind"] in credited_wickets:
                            records.append({
                                "match_id": match_id,
                                "date": date,
                                "bowler": delivery["bowler"],
                                "bowling_team": bowling_team,
                                "player_out": wicket["player_out"],
                                "dismissal_type": wicket["kind"]
                            })

table = pd.DataFrame(records)

wickets = table.groupby("bowler")["player_out"].count().reset_index(name="wickets")
wickets = wickets.sort_values("wickets", ascending=False)

match_wickets = table.groupby(
    ["match_id", "bowler"]
)["player_out"].count().reset_index(name="wickets")

fifer = match_wickets[match_wickets["wickets"] >= 5]

fifer = fifer.groupby("bowler")["wickets"].count().reset_index(name="fifers")
fifer = fifer.sort_values("fifers", ascending=False)

silver_path = os.path.join(project_path, "silver", "bowling_stats")
os.makedirs(silver_path, exist_ok=True)

wickets.to_csv(os.path.join(silver_path, "wickets.csv"), index=False)
fifer.to_csv(os.path.join(silver_path, "fifer.csv"), index=False)


