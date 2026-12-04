"""Step 1 - collect launch data from the SpaceX REST API.

The live endpoint (api.spacexdata.com/v4) is tried first. If it is down
(HTTP 5xx / timeout) the archived response of /v4/launches/past that the
course hosts is used instead, and the script says which source it used.
"""
import json, sys
import pandas as pd, requests
from common import fetch, OUT

LIVE = "https://api.spacexdata.com/v4/launches/past"
source = None
try:
    r = requests.get(LIVE, timeout=20)
    r.raise_for_status()
    data = r.json()
    source = "live SpaceX API"
except Exception as e:
    print("live API unavailable:", type(e).__name__, str(e)[:80])
    with open(fetch("API_call_spacex_api.json"), encoding="utf-8") as f:
        data = json.load(f)
    source = "archived /v4/launches/past response"
print("data source:", source)

df = pd.json_normalize(data)
print("raw launches:", df.shape)
df = df[["rocket", "payloads", "launchpad", "cores", "flight_number", "date_utc"]]
df = df[df["cores"].map(len) == 1]
df = df[df["payloads"].map(len) == 1]
df["cores"] = df["cores"].map(lambda x: x[0])
df["payloads"] = df["payloads"].map(lambda x: x[0])
df["date"] = pd.to_datetime(df["date_utc"]).dt.date
df = df[df["date"] <= pd.to_datetime("2020-11-13").date()]
print("single core / single payload launches up to 2020-11-13:", df.shape)
print(df[["flight_number", "date", "rocket", "launchpad"]].head())
df.drop(columns=["cores", "payloads"]).to_csv(f"{OUT}/launch_ids.csv", index=False)

# Launch table as delivered by the course after the id look-ups (rocket, launchpad, payload, core)
ds = pd.read_csv(fetch("dataset_part_1.csv"))
print("\nenriched launch table:", ds.shape)
print(ds.head(5).to_string())
print("\nmissing values per column:")
print(ds.isnull().sum()[ds.isnull().sum() > 0])
ds.to_csv(f"{OUT}/spacex_launch_data.csv", index=False)
