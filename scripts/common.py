import os
BASE = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "outputs")
os.makedirs(DATA, exist_ok=True)
os.makedirs(OUT, exist_ok=True)

def fetch(name, url=None):
    """Download a dataset into data/ if it is not there yet and return its path."""
    import requests
    path = os.path.join(DATA, name)
    if not os.path.exists(path):
        r = requests.get(url or f"{BASE}/{name}", timeout=60)
        r.raise_for_status()
        with open(path, "wb") as f:
            f.write(r.content)
    return path
