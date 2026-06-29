import requests
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/availability")
def availability(title_name: str):
    meta = requests.get(f"http://localhost:8001/title/{title_name}").json()
    return {"meta": meta, "availability": "available"}

BASE_URL_METADATA = "http://localhost:8001"
BASE_URL_RIGHTS = "http://localhost:8002"
BASE_URL_DEALS = "http://localhost:8003"
BASE_URL_RULES = "http://localhost:8004"

@app.get("/availability")
def check_availability(
    title_name: str,
    territory: str,
    media: str,
    start: str,
    end: str,
    exclusivity: bool
):
    # 1. Resolve title
    t_res = requests.get(f"{BASE_URL_METADATA}/title/{title_name}").json()
    if not t_res.get("found"):
        return {"status": "NOT_AVAILABLE", "reason": "Title not found"}
    title_id = t_res["data"]["id"]

    # 2. Check rights owned
    r_res = requests.get(
        f"{BASE_URL_RIGHTS}/rights-owned",
        params={"title_id": title_id, "territory": territory, "media": media,
                "start": start, "end": end}
    ).json()
    if not r_res.get("owned"):
        return {"status": "NOT_AVAILABLE", "reason": "Rights not owned"}

    # 3. Check existing deals
    d_res = requests.get(
        f"{BASE_URL_DEALS}/deals",
        params={"title_id": title_id, "territory": territory, "media": media,
                "start": start, "end": end}
    ).json()
    conflicts = d_res.get("conflicts", [])

    # 4. Apply rules
    rules_res = requests.post(
        f"{BASE_URL_RULES}/evaluate-rules",
        json={"conflicts": conflicts, "exclusivity_requested": exclusivity}
    ).json()
    if rules_res.get("blocking"):
        return {"status": "NOT_AVAILABLE", "reason": rules_res.get("reason")}

    # 5. Final decision
    return {"status": "AVAILABLE"}