"""Step 5 - EDA with data visualisation + feature engineering."""
import pandas as pd, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, seaborn as sns
from common import fetch, OUT

df = pd.read_csv(fetch("dataset_part_2.csv"))
print("shape:", df.shape); print(df.dtypes.to_string())
df["Year"] = pd.to_datetime(df["Date"]).dt.year
sns.set_theme(style="whitegrid")

def save(name):
    plt.tight_layout(); plt.savefig(f"{OUT}/{name}.png", dpi=110); plt.close()

# 1 flight number vs payload
sns.catplot(y="PayloadMass", x="FlightNumber", hue="Class", data=df, aspect=4, height=3)
plt.xlabel("Flight Number"); plt.ylabel("Payload Mass (kg)"); save("01_flightnumber_vs_payload")
# 2 flight number vs launch site
sns.catplot(y="LaunchSite", x="FlightNumber", hue="Class", data=df, aspect=4, height=3)
save("02_flightnumber_vs_site")
# 3 payload vs launch site
sns.catplot(y="LaunchSite", x="PayloadMass", hue="Class", data=df, aspect=4, height=3)
save("03_payload_vs_site")
# 4 success rate by orbit
orb = df.groupby("Orbit")["Class"].mean().sort_values()
print("\nsuccess rate by orbit:\n", orb.round(3).to_string())
plt.figure(figsize=(9, 4)); orb.plot(kind="bar", color="#2a6fbb"); plt.ylabel("Success rate"); save("04_success_by_orbit")
# 5 flight number vs orbit
sns.catplot(y="Orbit", x="FlightNumber", hue="Class", data=df, aspect=4, height=3); save("05_flightnumber_vs_orbit")
# 6 payload vs orbit
sns.catplot(y="Orbit", x="PayloadMass", hue="Class", data=df, aspect=4, height=3); save("06_payload_vs_orbit")
# 7 yearly trend
yr = df.groupby("Year")["Class"].mean()
print("\nyearly success rate:\n", yr.round(3).to_string())
plt.figure(figsize=(8, 4)); plt.plot(yr.index, yr.values, marker="o", color="#2a6fbb")
plt.xlabel("Year"); plt.ylabel("Success rate"); plt.title("Average yearly landing success rate"); save("07_yearly_trend")

# feature engineering: one-hot encoding
feats = df[["FlightNumber", "PayloadMass", "Orbit", "LaunchSite", "Flights", "GridFins", "Reused", "Legs",
            "LandingPad", "Block", "ReusedCount", "Serial"]].copy()
feats = pd.get_dummies(feats, columns=["Orbit", "LaunchSite", "LandingPad", "Serial"]).astype(float)
print("\none-hot features shape:", feats.shape)
feats.to_csv(f"{OUT}/features_onehot.csv", index=False)
