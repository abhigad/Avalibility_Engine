from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

#@app.get("/title/{title_name}")
#def get_title(title_name: str):
    #return {"found": True, "id": "T001", "title": title_name, "description": "This is a test title"}*/

FAKE_TITLES = {
    "friends": {"id": "T001", "type": "series", "seasons": 10}
}

@app.get("/title/{title_name}")
def get_title(title_name: str):
    key = title_name.lower()
    if key in FAKE_TITLES:
        return {"found": True, "data": FAKE_TITLES[key]}
    return {"found": False}
