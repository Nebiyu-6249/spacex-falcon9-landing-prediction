"""Step 4 - EDA with SQL (SQLite via pandas)."""
import sqlite3, pandas as pd, requests, os
from common import fetch, DATA, OUT

URLS = ["https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/labs/module_2/data/Spacex.csv",
        "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/Spacex.csv"]
path = None
for u in URLS:
    try:
        path = fetch("Spacex.csv", u)
        head = open(path, encoding="utf-8", errors="ignore").read(200)
        if head.lstrip().startswith("<?xml"):
            os.remove(path); path = None; continue
        break
    except Exception as e:
        path = None
assert path, "could not download Spacex.csv"
df = pd.read_csv(path)
df.columns = [c.strip() for c in df.columns]
print("columns:", list(df.columns))
con = sqlite3.connect(os.path.join(OUT, "my_data1.db"))
df.to_sql("SPACEXTBL", con, if_exists="replace", index=False)

def q(title, sql):
    print("\n--", title)
    print(sql.strip())
    r = pd.read_sql(sql, con)
    print(r.to_string(index=False))
    return r

C = {c.lower(): c for c in df.columns}
site, pay, mass, orb, cust, out_, ver, date, land = (
    C.get("launch_site"), C.get("payload"), C.get("payload_mass__kg_"), C.get("orbit"), C.get("customer"),
    C.get("mission_outcome"), C.get("booster_version"), C.get("date"), C.get("landing_outcome"))
print(site, pay, mass, orb, cust, out_, ver, date, land)
q("1. unique launch sites", f"SELECT DISTINCT {site} FROM SPACEXTBL")
q("2. five sites starting with CCA", f"SELECT * FROM SPACEXTBL WHERE {site} LIKE 'CCA%' LIMIT 5")
q("3. total payload mass for NASA (CRS)", f"SELECT SUM({mass}) AS total_mass FROM SPACEXTBL WHERE {cust} = 'NASA (CRS)'")
q("4. average payload mass for F9 v1.1", f"SELECT AVG({mass}) AS avg_mass FROM SPACEXTBL WHERE {ver} LIKE 'F9 v1.1%'")
q("5. first successful ground pad landing", f"SELECT MIN({date}) AS first_ground_pad FROM SPACEXTBL WHERE {land} = 'Success (ground pad)'")
q("6. drone ship successes with payload 4000-6000", f"SELECT DISTINCT {ver} FROM SPACEXTBL WHERE {land} = 'Success (drone ship)' AND {mass} > 4000 AND {mass} < 6000")
q("7. mission outcome totals", f"SELECT {out_}, COUNT(*) AS n FROM SPACEXTBL GROUP BY {out_}")
q("8. boosters that carried max payload", f"SELECT DISTINCT {ver}, {mass} FROM SPACEXTBL WHERE {mass} = (SELECT MAX({mass}) FROM SPACEXTBL)")
q("9. 2015 failed drone ship landings", f"SELECT substr({date}, 6, 2) AS month, {land}, {ver}, {site} FROM SPACEXTBL WHERE substr({date}, 0, 5) = '2015' AND {land} = 'Failure (drone ship)'")
q("10. landing outcome ranking 2010-06-04 to 2017-03-20", f"SELECT {land}, COUNT(*) AS n FROM SPACEXTBL WHERE {date} BETWEEN '2010-06-04' AND '2017-03-20' GROUP BY {land} ORDER BY n DESC")
