"""Builds the slide-style PDF report from the real lab outputs (screenshots in img/)."""
import os
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white, black
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader

W, H = 1280, 720
NAVY, BLUE, GREY, LIGHT = HexColor("#12284c"), HexColor("#2a6fbb"), HexColor("#555555"), HexColor("#eef3fa")
REPO = "https://github.com/Nebiyu-6249/spacex-falcon9-landing-prediction"
IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
c = canvas.Canvas("Data Science Capstone Project Report.pdf", pagesize=(W, H))
c.setTitle("Data Science Capstone Project Report")
c.setAuthor("Nebiyu Gemedu")
page = [0]

body = ParagraphStyle("b", fontName="Helvetica", fontSize=21, leading=28, textColor=black)
small = ParagraphStyle("s", fontName="Helvetica", fontSize=19, leading=25, textColor=GREY)
mono = ParagraphStyle("m", fontName="Courier", fontSize=14.5, leading=19, textColor=black)

def para(text, x, y_top, w, style=body):
    p = Paragraph(text, style)
    _, h = p.wrap(w, 1000)
    p.drawOn(c, x, y_top - h)
    return y_top - h

def bullets(items, x=60, y=600, w=1160, style=body, gap=12):
    for it in items:
        y = para("&bull;&nbsp;&nbsp;" + it, x, y, w, style) - gap
    return y

def slide(title, sub=None):
    if page[0]:
        c.showPage()
    page[0] += 1
    c.setFillColor(NAVY); c.rect(0, H - 90, W, 90, fill=1, stroke=0)
    c.setFillColor(white); c.setFont("Helvetica-Bold", 34); c.drawString(50, H - 58, title)
    if sub:
        c.setFont("Helvetica", 16); c.setFillColor(HexColor("#b9c9e6")); c.drawRightString(W - 40, H - 58, sub)
    c.setFillColor(GREY); c.setFont("Helvetica", 12)
    c.drawString(50, 22, "Data Science Capstone Project Report  |  Nebiyu Gemedu")
    c.drawRightString(W - 40, 22, str(page[0]))
    c.setFillColor(black)

def image(name, x, y, w, h):
    ir = ImageReader(os.path.join(IMG, name))
    iw, ih = ir.getSize()
    s = min(w / iw, h / ih)
    dw, dh = iw * s, ih * s
    c.drawImage(ir, x + (w - dw) / 2, y + (h - dh) / 2, dw, dh)
    c.setStrokeColor(HexColor("#cccccc")); c.rect(x + (w - dw) / 2, y + (h - dh) / 2, dw, dh, fill=0)

def url(text, y=48):
    c.setFillColor(BLUE); c.setFont("Helvetica", 15); c.drawString(50, y, text); c.setFillColor(black)

def flow(steps, x=50, y=330, w=1180, h=110, gap=36, fs=15):
    n = len(steps); bw = (w - gap * (n - 1)) / n
    for i, s in enumerate(steps):
        bx = x + i * (bw + gap)
        c.setFillColor(LIGHT); c.setStrokeColor(BLUE); c.setLineWidth(1.8)
        c.roundRect(bx, y, bw, h, 10, fill=1, stroke=1)
        p = Paragraph(s, ParagraphStyle("f", fontName="Helvetica", fontSize=fs, leading=fs + 4, alignment=1))
        _, ph = p.wrap(bw - 16, h)
        p.drawOn(c, bx + 8, y + (h - ph) / 2)
        if i < n - 1:
            ax = bx + bw
            c.setStrokeColor(NAVY); c.setLineWidth(2.5)
            c.line(ax + 3, y + h / 2, ax + gap - 9, y + h / 2)
            c.setFillColor(NAVY)
            pth = c.beginPath(); pth.moveTo(ax + gap - 3, y + h / 2); pth.lineTo(ax + gap - 13, y + h / 2 + 6); pth.lineTo(ax + gap - 13, y + h / 2 - 6); pth.close()
            c.drawPath(pth, fill=1, stroke=0)
    c.setFillColor(black)

def table(data, x, y_top, colw, fs=15, header=True):
    t = Table([[Paragraph(str(v), ParagraphStyle("t", fontName="Helvetica-Bold" if (header and r == 0) else "Helvetica", fontSize=fs, leading=fs + 3,
              textColor=white if (header and r == 0) else black)) for v in row] for r, row in enumerate(data)], colWidths=colw)
    st = [("GRID", (0, 0), (-1, -1), 0.6, HexColor("#b8c4d8")), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
          ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]
    if header: st.append(("BACKGROUND", (0, 0), (-1, 0), BLUE))
    t.setStyle(TableStyle(st))
    tw, th = t.wrap(0, 0)
    t.drawOn(c, x, y_top - th)
    return y_top - th

# 1 title
page[0] += 1
c.setFillColor(NAVY); c.rect(0, 0, W, H, fill=1, stroke=0)
c.setFillColor(white); c.setFont("Helvetica-Bold", 50); c.drawString(70, 440, "Data Science Capstone Project Report")
c.setFont("Helvetica", 28); c.drawString(70, 385, "Predicting SpaceX Falcon 9 first stage landing success")
c.setFont("Helvetica", 20); c.setFillColor(HexColor("#b9c9e6"))
c.drawString(70, 300, "Nebiyu Gemedu"); c.drawString(70, 270, "IBM Applied Data Science Capstone  |  December 2026")
c.setFont("Helvetica", 18); c.drawString(70, 200, "Project GitHub repository:")
c.setFillColor(white); c.drawString(70, 172, REPO)

# 2 executive summary
slide("Executive Summary", "methods and key results")
y = para("<b>Problem.</b> Can we predict whether a Falcon 9 first stage will land, so the cost of a launch can be estimated?", 60, 605, 1160)
y = bullets([
    "<b>Methods.</b> Collected launch data from the SpaceX API and by scraping Wikipedia; wrangled it into a binary landing label; explored it with SQL and charts; built a Folium map and a Plotly Dash dashboard; trained four classifiers with 10-fold grid search.",
    "<b>Data.</b> 90 Falcon 9 launches (2010 to 2020): 60 landed, 30 did not, an overall landing success rate of 66.7%.",
    "<b>Trend.</b> Yearly success rate rose from 0% (2010 to 2013) to 84.2% in 2020. KSC LC-39A has the best site record (76.9%).",
    "<b>Orbits.</b> GTO is the hardest (51.9%); VLEO 85.7%; ES-L1, GEO, HEO and SSO are 100% on very few flights.",
    "<b>Models.</b> Logistic regression, SVM, decision tree and KNN all score 83.3% on the 18-launch test set. The decision tree has the best cross-validated accuracy (87.7%). Every error is a false positive (3 failed landings predicted as landed).",
], y=y - 8, gap=10)

# 3 introduction
slide("Introduction", "background and problem")
y = bullets([
    "<b>Background.</b> SpaceX advertises Falcon 9 launches at about 62 million USD, against 165 million USD or more from other providers. Most of the saving comes from reusing the first stage.",
    "<b>Why it matters.</b> If we can predict whether the first stage will land, we can estimate the real cost of a launch. That is useful to a competitor bidding against SpaceX.",
    "<b>Problem statement.</b> Using public launch records, determine which factors drive a successful first stage landing and build a model that predicts the outcome.",
    "<b>Questions.</b> How do payload mass, orbit, launch site and flight experience relate to landing success? Does success improve over time? Which classifier predicts best?",
], y=595, gap=16)

# 4 data collection API
slide("Data Collection: SpaceX API", "methodology")
flow(["GET api.spacexdata.com /v4/launches/past", "Live API returned HTTP 522: use archived response of the same endpoint", "json_normalize, keep single-core and single-payload launches up to 2020-11-13", "Launch table with rocket, site, payload, outcome, reuse fields"], y=420, h=130, fs=16)
bullets([
    "Raw response: 107 launches; 94 remain after the single core / single payload filter.",
    "Falcon 9 launch table used for analysis: 90 rows x 17 columns; only LandingPad has missing values (26).",
    "The script tries the live API first and states which source was used.",
], y=360, style=small, gap=8)
url(REPO + "/blob/main/scripts/01_data_collection_api.py")

# 5 web scraping
slide("Data Collection: Web Scraping", "methodology")
flow(["HTTP GET Wikipedia: List of Falcon 9 and Falcon Heavy launches (revision 1027686922)", "Parse HTML with BeautifulSoup, find the 9 launch tables", "Extract flight no., site, payload, mass, orbit, outcome, booster, landing, date", "pandas DataFrame, 121 rows x 11 columns"], y=420, h=130, fs=16)
bullets([
    "Booster landing outcomes scraped: Success 80, No 19, Failure 11, Controlled 5, No attempt 3, Uncontrolled 2, Precluded 1.",
    "Rows with merged table cells can shift a column, so the scraped table is used to cross-check the API data, not for modelling.",
], y=360, style=small, gap=8)
url(REPO + "/blob/main/scripts/02_web_scraping.py")

# 6 wrangling
slide("Data Wrangling Methodology")
flow(["Load launch table (90 rows)", "Count launches per site and per orbit", "Count mission outcome types", "Map unsuccessful outcomes to Class = 0, others to Class = 1", "Save labelled data set"], y=470, h=110, gap=30, fs=15)
bullets([
    "Launches per site: CCAFS SLC 40 = 55, KSC LC 39A = 22, VAFB SLC 4E = 13. Most frequent orbits: GTO 27, ISS 21, VLEO 14.",
    "Unsuccessful landing outcomes: False ASDS, False Ocean, False RTLS, None ASDS, None None.",
    "Result: Class 1 = 60 launches, Class 0 = 30 launches; success rate 0.6667.",
], y=410, style=small, gap=8)
url(REPO + "/blob/main/scripts/03_data_wrangling.py")

# 7 EDA dataviz
slide("EDA with Data Visualization", "charts and why they were used")
table([["Chart", "Purpose"],
       ["Scatter: flight number vs payload mass", "Does experience or payload size change the outcome?"],
       ["Scatter: flight number vs launch site", "Do sites differ as the programme matures?"],
       ["Scatter: payload mass vs launch site", "Are heavy payloads tied to certain sites?"],
       ["Bar: success rate by orbit", "Which orbit types land most reliably?"],
       ["Scatter: flight number vs orbit, payload vs orbit", "Orbit effect over time and with payload"],
       ["Line: yearly average success rate", "Is there a learning trend?"]], 60, 620, [520, 640], fs=17)
url(REPO + "/blob/main/scripts/05_eda_dataviz.py", 70)
c.setFont("Helvetica", 15); c.setFillColor(GREY); c.drawString(50, 98, "Also: one-hot encoding of Orbit, LaunchSite, LandingPad and Serial for modelling."); c.setFillColor(black)

# 8 EDA SQL
slide("EDA with SQL", "10 queries on the launch table (SQLite)")
qs = ["Unique launch sites: SELECT DISTINCT Launch_Site",
      "Five records where site starts with 'CCA': LIKE 'CCA%' LIMIT 5",
      "Total payload for NASA (CRS): SUM(PAYLOAD_MASS__KG_)",
      "Average payload for booster F9 v1.1: AVG(...)",
      "First successful ground pad landing: MIN(Date)",
      "Drone ship successes with payload between 4000 and 6000 kg",
      "Total number of each mission outcome: GROUP BY Mission_Outcome",
      "Boosters that carried the maximum payload: subquery with MAX",
      "2015 failed drone ship landings with month, booster and site",
      "Rank landing outcomes between 2010-06-04 and 2017-03-20"]
bullets(qs, y=600, style=ParagraphStyle("q", fontName="Helvetica", fontSize=19, leading=24), gap=5)
url(REPO + "/blob/main/scripts/04_eda_sql.py")

# 9 interactive analytics
slide("Interactive Visual Analytics", "Folium map and Plotly Dash")
y = para("<b>Folium map</b>", 60, 605, 560)
bullets(["Circle and label for each of the 4 launch sites", "Marker cluster of all launches, green = landed, red = not landed", "Lines and haversine distances from CCAFS SLC-40 to coastline, railway, highway and the nearest city", "Answers: are sites close to the coast and transport, and far from cities?"], x=60, y=y - 6, w=560, style=small, gap=6)
y = para("<b>Plotly Dash dashboard</b>", 660, 605, 560)
bullets(["Drop-down to pick a launch site or all sites", "Pie chart of successful launches by site, or success vs failure for one site", "Payload range slider", "Scatter of payload mass vs outcome, coloured by booster version category"], x=660, y=y - 6, w=560, style=small, gap=6)
url("Folium: " + REPO + "/blob/main/scripts/06_folium_map.py", 78)
url("Dash: " + REPO + "/blob/main/scripts/07_spacex_dash_app.py", 52)

# 10-13 EDA results
slide("EDA Results: Flight Number, Payload, Launch Site")
image("c01.png", 40, 380, 1200, 250); image("c02.png", 40, 110, 1200, 260)
para("Orange = landed, blue = did not land. Early flights mostly failed; later flights mostly landed. CCAFS SLC 40 hosts most flights.", 60, 100, 1160, small)
slide("EDA Results: Payload Mass and Launch Site")
image("c03.png", 40, 250, 1200, 380)
bullets(["VAFB SLC 4E has no launch above 10,000 kg; the heaviest payloads (about 15,400 kg) fly from CCAFS and KSC and mostly land.", "At KSC LC 39A most payloads between 2,500 and 5,500 kg landed."], y=235, style=small, gap=6)
slide("EDA Results: Success Rate by Orbit")
image("c04.png", 60, 150, 700, 470)
bullets(["ES-L1, GEO, HEO and SSO: 100% but on 1, 1, 1 and 5 flights.", "VLEO 85.7%, LEO 71.4%, PO and MEO 66.7%, ISS 61.9%.", "GTO is the hardest orbit at 51.9% (27 flights).", "SO: 0% (1 flight)."], x=790, y=600, w=440, style=small, gap=10)
slide("EDA Results: Orbit vs Flight Number and Payload")
image("c05.png", 40, 380, 1200, 250); image("c06.png", 40, 110, 1200, 260)
para("VLEO flights appear only in later flights and mostly land. GTO and ISS missions carry mid-range payloads; the heaviest payloads go to VLEO.", 60, 100, 1160, small)
slide("EDA Results: Yearly Success Trend")
image("c07.png", 50, 130, 760, 480)
table([["Year", "Success rate"], ["2010", "0.000"], ["2012", "0.000"], ["2013", "0.000"], ["2014", "0.333"], ["2015", "0.333"], ["2016", "0.625"], ["2017", "0.833"], ["2018", "0.611"], ["2019", "0.900"], ["2020", "0.842"]], 860, 610, [170, 190], fs=16)

# SQL results
slide("SQL Results: Launch Sites and Records")
y = para("<b>Unique launch sites (4):</b> CCAFS LC-40, VAFB SLC-4E, KSC LC-39A, CCAFS SLC-40.", 60, 605, 1160)
y = para("<b>First five records at sites starting with 'CCA':</b>", 60, y - 14, 1160)
table([["Date", "Booster", "Site", "Payload", "Mass (kg)", "Landing"],
       ["2010-06-04", "F9 v1.0 B0003", "CCAFS LC-40", "Dragon Spacecraft Qualification Unit", "0", "Failure (parachute)"],
       ["2010-12-08", "F9 v1.0 B0004", "CCAFS LC-40", "Dragon demo flight C1", "0", "Failure (parachute)"],
       ["2012-05-22", "F9 v1.0 B0005", "CCAFS LC-40", "Dragon demo flight C2", "525", "No attempt"],
       ["2012-10-08", "F9 v1.0 B0006", "CCAFS LC-40", "SpaceX CRS-1", "500", "No attempt"],
       ["2013-03-01", "F9 v1.0 B0007", "CCAFS LC-40", "SpaceX CRS-2", "677", "No attempt"]], 60, y - 12, [140, 190, 160, 400, 110, 180], fs=14.5)
slide("SQL Results: Payload Mass")
bullets(["<b>Total payload carried for NASA (CRS):</b> 45,596 kg.", "<b>Average payload of booster version F9 v1.1:</b> 2,534.67 kg.",
         "<b>Maximum payload:</b> 15,600 kg, carried by 12 booster versions, all F9 B5: B1048.4, B1049.4, B1051.3, B1056.4, B1048.5, B1051.4, B1049.5, B1060.2, B1058.3, B1051.6, B1060.3, B1049.7.",
         "<b>Drone ship successes with payload between 4,000 and 6,000 kg:</b> F9 FT B1022, F9 FT B1026, F9 FT B1021.2, F9 FT B1031.2."], y=590, gap=18)
slide("SQL Results: Mission Outcomes, Landing Rankings, Time Analysis")
y = bullets(["<b>Mission outcomes:</b> 98 Success, 1 Success (payload status unclear), 1 Success (extra whitespace variant), 1 Failure (in flight).",
             "<b>First successful ground pad landing:</b> 2015-12-22.",
             "<b>2015 failed drone ship landings:</b> January (F9 v1.1 B1012) and April (F9 v1.1 B1015), both from CCAFS LC-40."], y=600, gap=10, style=ParagraphStyle("q2", fontName="Helvetica", fontSize=19, leading=25))
para("<b>Landing outcome ranking, 2010-06-04 to 2017-03-20:</b>", 60, y - 6, 1160, ParagraphStyle("q3", fontName="Helvetica", fontSize=19, leading=25))
table([["Landing outcome", "Count"], ["No attempt", "10"], ["Success (drone ship)", "5"], ["Failure (drone ship)", "5"], ["Success (ground pad)", "3"], ["Controlled (ocean)", "3"], ["Uncontrolled (ocean)", "2"], ["Failure (parachute)", "2"], ["Precluded (drone ship)", "1"]], 60, y - 40, [420, 130], fs=14)

# Folium results
slide("Folium Map: Launch Site Markers and Launch Records")
image("map.png", 40, 215, 760, 410)
table([["Launch site", "Lat", "Long", "Launches", "Success"], ["CCAFS LC-40", "28.5623", "-80.5774", "26", "26.9%"], ["CCAFS SLC-40", "28.5632", "-80.5768", "7", "42.9%"], ["KSC LC-39A", "28.5733", "-80.6469", "13", "76.9%"], ["VAFB SLC-4E", "34.6328", "-120.6107", "10", "40.0%"]], 820, 620, [135, 70, 90, 70, 60], fs=11.5)
para("Cluster counts show launches per area: 10 at Vandenberg (west coast) and 46 around Cape Canaveral and Kennedy (Florida). Green and red markers inside each cluster show landed and not landed.", 60, 195, 1160, small)
slide("Folium Map: Proximity Analysis for CCAFS SLC-40")
image("prox.png", 40, 110, 760, 510)
table([["Feature", "Distance"], ["Coastline", "0.86 km"], ["Highway", "0.61 km"], ["Railway", "1.29 km"], ["Titusville (city)", "23.12 km"]], 840, 600, [220, 160], fs=17)
para("Launch sites sit close to the coast (launches go over water), close to rail and road for transport, and far from cities for safety. Feature coordinates were read off the map, so distances are approximate.", 840, 400, 400, small)

# Dash results
slide("Plotly Dash: Launch Success Pie Charts")
image("dash_pie.png", 40, 110, 600, 500); image("dash_ksc.png", 660, 110, 580, 500)
para("Left: share of all successful launches by site. KSC LC-39A has the largest share (41.7%). Right: KSC LC-39A alone, 76.9% of its launches landed.", 60, 100, 1160, small)
slide("Plotly Dash: Payload vs Launch Outcome")
image("dash_sc.png", 40, 190, 1200, 430)
para("Successful outcomes (class 1) are dominated by FT and B4 boosters between 2,000 and 5,300 kg. The earlier v1.0 and v1.1 boosters account for many class 0 outcomes at low payloads.", 60, 180, 1160, small)

# predictive analysis
slide("Predictive Analysis: Methodology")
flow(["Load Class label and 83 one-hot features", "Standardise features (StandardScaler)", "Split 80 / 20: 72 train, 18 test (random_state = 2)", "GridSearchCV, 10-fold, for 4 models", "Score on test set and build confusion matrices"], y=450, h=130, gap=30, fs=15)
bullets(["Models: logistic regression, support vector machine, decision tree, k-nearest neighbours.", "Selection by 10-fold cross-validated accuracy on the training data; test accuracy reported separately."], y=420, style=small, gap=8)
url(REPO + "/blob/main/scripts/08_ml_prediction.py")
slide("Predictive Analysis: Classification Accuracy")
table([["Model", "Best parameters", "CV acc.", "Test acc."],
       ["Logistic Regression", "C=0.01, penalty=l2, solver=lbfgs", "0.8464", "0.8333"],
       ["SVM", "kernel=sigmoid, C=1.0, gamma=0.0316", "0.8482", "0.8333"],
       ["Decision Tree", "gini, max_depth=8, max_features=sqrt, min_samples_leaf=2, min_samples_split=10, splitter=best", "0.8768", "0.8333"],
       ["KNN", "n_neighbors=10, p=1, algorithm=auto", "0.8482", "0.8333"]], 50, 625, [220, 640, 150, 150], fs=16)
para("The decision tree is the best model: the highest cross-validated accuracy (87.7%), while all four tie at 83.3% on the 18-launch test set. With so few test launches, the models cannot be separated on test accuracy alone.", 60, 370, 1160, body)
slide("Predictive Analysis: Confusion Matrices")
image("cm.png", 40, 270, 1200, 350)
para("All four models produce the same matrix on the test set: 12 true positives, 3 true negatives, 3 false positives (a failed landing predicted as a landing) and 0 false negatives. The models are good at recognising landings and weaker at spotting failures.", 60, 250, 1160, small)

# conclusion
slide("Conclusions")
bullets([
    "Landing success improved with experience: 0% before 2014, 62.5% in 2016, and 84.2% in 2020.",
    "KSC LC-39A has the best record (76.9%); GTO is the hardest orbit (51.9%); heavy payloads to VLEO mostly landed.",
    "Newer boosters (FT, B4, B5) succeed far more often than v1.0 and v1.1.",
    "Four models reach 83.3% test accuracy; the decision tree has the best cross-validated accuracy (87.7%).",
    "<b>Insight.</b> The models never miss a landing but sometimes predict a landing that fails, so a cost estimate based on them is optimistic. Pricing a competing bid should add a safety margin.",
    "<b>Limits and next steps.</b> The data set has only 90 launches and the test set 18. More recent launches, booster age and weather would give a stronger test of the models.",
], y=600, gap=12, style=ParagraphStyle("c", fontName="Helvetica", fontSize=20, leading=26))
url(REPO)
c.save()
print("pages:", page[0])
