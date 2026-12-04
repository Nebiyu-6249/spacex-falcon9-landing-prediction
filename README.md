# SpaceX Falcon 9 First Stage Landing Prediction

IBM Applied Data Science Capstone project by Nebiyu Gemedu.

The goal is to predict whether a Falcon 9 first stage lands successfully, using launch data from the SpaceX API and Wikipedia.

## Pipeline (scripts/)

| Step | Script | What it does |
|---|---|---|
| 1 | `01_data_collection_api.py` | SpaceX REST API collection (falls back to the course's archived response when the live API is down) |
| 2 | `02_web_scraping.py` | Scrapes Falcon 9 launch tables from a Wikipedia revision |
| 3 | `03_data_wrangling.py` | Builds the binary landing `Class` label |
| 4 | `04_eda_sql.py` | EDA with 10 SQL queries in SQLite |
| 5 | `05_eda_dataviz.py` | EDA charts and one-hot features |
| 6 | `06_folium_map.py` | Folium launch site map and proximity analysis |
| 7 | `07_spacex_dash_app.py` | Plotly Dash dashboard |
| 8 | `08_ml_prediction.py` | Logistic regression, SVM, decision tree, KNN with GridSearchCV |

Run from the repository root: `python3 scripts/01_data_collection_api.py` and so on. Datasets are downloaded from the course storage into `data/`.

## Key results

- 90 Falcon 9 launches: 60 landed, 30 did not (66.7%).
- Yearly landing success rose from 0% (2010 to 2013) to 84.2% (2020).
- Best launch site: KSC LC-39A (76.9%). Hardest orbit: GTO (51.9%).
- All four models reach 0.8333 test accuracy (18 launches); the decision tree has the best 10-fold CV accuracy (0.8768).

## Report

`report/Data_Science_Capstone_Project_Report.pdf` is the slide report. It is built by `report/build_report.py` from screenshots of the outputs in the lab (`report/img/`).

## Notes

The live SpaceX API returned HTTP 522 when the data was collected, so the archived `/v4/launches/past` response and the course's enriched launch table (`dataset_part_1.csv`) were used. Proximity distances in the Folium map use coordinates read off the map and are approximate.
