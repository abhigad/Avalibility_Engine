from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

FAKE_DEALS = [
    {
        "title_id": "T001",
        "territory": "US",
        "media": "SVOD",
        "start": "2027-01-01",
        "end": "2028-12-31",
        "exclusive": True,
        "client": "Paramount"
    }
]

@app.get("/deals")
def get_deals(title_id: str, territory: str, media: str, start: str, end: str):
    conflicts = []
    for d in FAKE_DEALS:
        if (
            d["title_id"] == title_id and
            d["territory"] == territory and
            d["media"] == media and
            not (d["end"] < start or d["start"] > end)
        ):
            conflicts.append(d)
    return {"conflicts": conflicts}