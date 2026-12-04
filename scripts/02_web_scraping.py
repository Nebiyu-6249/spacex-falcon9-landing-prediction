"""Step 2 - scrape Falcon 9 launch records from a Wikipedia snapshot."""
import re, requests, pandas as pd
from bs4 import BeautifulSoup
from common import OUT

URL = "https://en.wikipedia.org/w/index.php?title=List_of_Falcon_9_and_Falcon_Heavy_launches&oldid=1027686922"
resp = requests.get(URL, headers={"User-Agent": "Mozilla/5.0 (course lab; scraping demo)"}, timeout=60)
print("HTTP status:", resp.status_code)
soup = BeautifulSoup(resp.text, "html.parser")
print("page title:", soup.title.string)
tables = soup.find_all("table", "wikitable plainrowheaders collapsible")
print("launch tables found:", len(tables))

def date_time(cell):
    return [t.strip() for t in list(cell.strings)][0:2]

def booster_version(cell):
    out = [t for i, t in enumerate(cell.strings) if i % 2 == 0][0:-1]
    return "".join(out)

def landing_status(cell):
    s = list(cell.strings)[0]
    return s.strip()

def get_mass(cell):
    m = re.search(r"(\d[\d,]*)\s*kg", cell.get_text())
    return float(m.group(1).replace(",", "")) if m else 0

cols = ["Flight No.", "Launch site", "Payload", "Payload mass", "Orbit", "Customer", "Launch outcome",
        "Version Booster", "Booster landing", "Date", "Time"]
rows = []
for table in tables:
    for tr in table.find_all("tr"):
        th = tr.find("th")
        if not (th and th.string and th.string.strip().isdigit()):
            continue
        t = tr.find_all("td")
        if len(t) < 8:
            continue
        flight = int(th.string.strip())
        d, tm = date_time(t[0]) if t[0].strings else ("", "")
        rows.append({
            "Flight No.": flight,
            "Date": d.strip(" ,"),
            "Time": tm,
            "Version Booster": booster_version(t[1]),
            "Launch site": t[2].get_text(strip=True),
            "Payload": t[3].get_text(strip=True),
            "Payload mass": get_mass(t[4]),
            "Orbit": t[5].get_text(strip=True),
            "Customer": t[6].get_text(strip=True),
            "Launch outcome": list(t[7].strings)[0].strip(),
            "Booster landing": landing_status(t[8]) if len(t) > 8 else "",
        })
df = pd.DataFrame(rows, columns=cols)
print("scraped records:", df.shape)
print(df.head(8).to_string())
print("\nbooster landing outcomes:")
print(df["Booster landing"].value_counts().head(8))
df.to_csv(f"{OUT}/spacex_web_scraped.csv", index=False)
