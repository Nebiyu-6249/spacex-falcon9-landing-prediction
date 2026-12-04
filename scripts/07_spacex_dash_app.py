"""Step 7 - Plotly Dash dashboard: launch success pie + payload/outcome scatter."""
import pandas as pd, plotly.express as px
from dash import Dash, html, dcc
from dash.dependencies import Input, Output
from common import fetch

df = pd.read_csv(fetch("spacex_launch_dash.csv"))
df = df.rename(columns={"class": "class"})
max_p, min_p = df["Payload Mass (kg)"].max(), df["Payload Mass (kg)"].min()
sites = sorted(df["Launch Site"].unique())

import os
PREFIX = os.environ.get('DASH_PREFIX', '/')
app = Dash(__name__, requests_pathname_prefix=PREFIX, routes_pathname_prefix='/')
app.layout = html.Div([
    html.H1("SpaceX Launch Records Dashboard", style={"textAlign": "center", "fontSize": 36}),
    dcc.Dropdown(id="site-dropdown",
                 options=[{"label": "All Sites", "value": "ALL"}] + [{"label": s, "value": s} for s in sites],
                 value="ALL", placeholder="Select a Launch Site here", searchable=True),
    html.Br(),
    dcc.Graph(id="success-pie-chart"),
    html.P("Payload range (Kg):"),
    dcc.RangeSlider(id="payload-slider", min=0, max=10000, step=1000, value=[min_p, max_p],
                    marks={0: "0", 2500: "2500", 5000: "5000", 7500: "7500", 10000: "10000"}),
    dcc.Graph(id="success-payload-scatter-chart"),
])

@app.callback(Output("success-pie-chart", "figure"), Input("site-dropdown", "value"))
def pie(site):
    if site == "ALL":
        return px.pie(df[df["class"] == 1], names="Launch Site", title="Total successful launches by site")
    d = df[df["Launch Site"] == site]["class"].value_counts().reset_index()
    d.columns = ["class", "count"]
    return px.pie(d, values="count", names="class", title=f"Total success launches for site {site}")

@app.callback(Output("success-payload-scatter-chart", "figure"),
              [Input("site-dropdown", "value"), Input("payload-slider", "value")])
def scatter(site, pr):
    d = df[(df["Payload Mass (kg)"] >= pr[0]) & (df["Payload Mass (kg)"] <= pr[1])]
    if site != "ALL":
        d = d[d["Launch Site"] == site]
    return px.scatter(d, x="Payload Mass (kg)", y="class", color="Booster Version Category",
                      title="Correlation between payload and success for " + ("all sites" if site == "ALL" else site))

if __name__ == "__main__":
    import sys
    app.run(host="0.0.0.0", port=int(sys.argv[1]) if len(sys.argv) > 1 else 8050)
