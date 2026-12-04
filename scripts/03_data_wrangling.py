"""Step 3 - data wrangling: landing outcomes -> binary Class label."""
import pandas as pd
from common import fetch, OUT

df = pd.read_csv(fetch("dataset_part_1.csv"))
print("rows, cols:", df.shape)
print("\nlaunches per site:")
print(df["LaunchSite"].value_counts())
print("\nlaunches per orbit:")
print(df["Orbit"].value_counts())
outcomes = df["Outcome"].value_counts()
print("\nmission outcomes:")
for i, (k, v) in enumerate(outcomes.items()):
    print(i, k, v)

bad = {k for k in outcomes.index if k.startswith("False") or k.startswith("None")}
print("\nunsuccessful landing outcomes:", sorted(bad))
df["Class"] = df["Outcome"].map(lambda o: 0 if o in bad else 1)
print("\nClass counts:")
print(df["Class"].value_counts())
print("overall landing success rate: %.4f" % df["Class"].mean())
df.to_csv(f"{OUT}/dataset_wrangled.csv", index=False)
