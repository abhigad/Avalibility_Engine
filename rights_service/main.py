from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

FAKE_RIGHTS = [
    {
        "title_id": "T001",
        "territory": "US",
        "media": "SVOD",
        "start": "2025-01-01",
        "end": "2030-12-31"
    }
]

@app.get("/rights-owned")
def rights_owned(title_id: str, territory: str, media: str, start: str, end: str):
    for r in FAKE_RIGHTS:
        if (
            r["title_id"] == title_id and
            r["territory"] == territory and
            r["media"] == media and
            r["start"] <= start and
            r["end"] >= end
        ):
            return {"owned": True}
    return {"owned": False}