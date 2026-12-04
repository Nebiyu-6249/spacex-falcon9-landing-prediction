"""Step 6 - interactive map of launch sites with Folium."""
import pandas as pd, folium
from folium.plugins import MarkerCluster, MousePosition
from math import radians, sin, cos, asin, sqrt
from common import fetch, OUT

TILES = "https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}"
ATTR = "Tiles (c) Esri"
df = pd.read_csv(fetch("spacex_launch_geo.csv"))
print(df.columns.tolist(), df.shape)
sites = df.groupby("Launch Site", as_index=False).first()[["Launch Site", "Lat", "Long"]]
print(sites.to_string(index=False))
rate = df.groupby("Launch Site")["class"].agg(["mean", "count"])
print("\nsuccess rate by site:\n", rate.round(3).to_string())

m = folium.Map(location=[29.559684888503615, -95.0830971930759], zoom_start=4, tiles=TILES, attr=ATTR)
for _, r in sites.iterrows():
    folium.Circle([r.Lat, r.Long], radius=1000, color="#d35400", fill=True).add_child(folium.Popup(r["Launch Site"])).add_to(m)
    folium.map.Marker([r.Lat, r.Long], icon=folium.features.DivIcon(
        icon_size=(20, 20), icon_anchor=(0, 0),
        html=f'<div style="font-size:12px;color:#d35400"><b>{r["Launch Site"]}</b></div>')).add_to(m)
cl = MarkerCluster().add_to(m)
for _, r in df.iterrows():
    folium.Marker([r.Lat, r.Long], icon=folium.Icon(color="white", icon_color="green" if r["class"] == 1 else "red"),
                  popup=f'{r["Launch Site"]} class={r["class"]}').add_to(cl)
MousePosition().add_to(m)
m.save(f"{OUT}/launch_sites_map.html")

def hav(a, b, c, d):
    a, b, c, d = map(radians, (a, b, c, d))
    h = sin((c - a) / 2) ** 2 + cos(a) * cos(c) * sin((d - b) / 2) ** 2
    return 6371.0 * 2 * asin(sqrt(h))

# proximity analysis around CCAFS SLC-40 (coordinates read off the map, approximate)
slc = sites[sites["Launch Site"] == "CCAFS SLC-40"].iloc[0]
pts = {"Coastline": (28.56367, -80.56800), "Railway": (28.57206, -80.58528),
       "Highway": (28.56412, -80.57070), "Titusville (city)": (28.61200, -80.80700)}
m2 = folium.Map(location=[slc.Lat, slc.Long], zoom_start=13, tiles=TILES, attr=ATTR)
print("\nproximity of CCAFS SLC-40:")
rows = []
for name, (la, lo) in pts.items():
    d = hav(slc.Lat, slc.Long, la, lo)
    rows.append((name, round(d, 2)))
    print("%-18s %.2f km" % (name, d))
    folium.Marker([la, lo], icon=folium.DivIcon(icon_size=(160, 20), icon_anchor=(0, 0),
        html=f'<div style="font-size:12px;color:#1a5276"><b>{name}: {d:.2f} km</b></div>')).add_to(m2)
    folium.PolyLine([[slc.Lat, slc.Long], [la, lo]], weight=1.5).add_to(m2)
folium.Circle([slc.Lat, slc.Long], radius=300, color="#d35400", fill=True).add_to(m2)
m2.save(f"{OUT}/proximity_map.html")
pd.DataFrame(rows, columns=["feature", "distance_km"]).to_csv(f"{OUT}/proximity_ccafs_slc40.csv", index=False)
