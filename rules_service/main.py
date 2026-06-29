from fastapi import FastAPI
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}


class RuleRequest(BaseModel):
    conflicts: List[Dict]
    exclusivity_requested: bool

@app.post("/evaluate-rules")
def evaluate_rules(req: RuleRequest):
    # Simple exclusivity rule
    if req.exclusivity_requested and req.conflicts:
        return {"blocking": True, "reason": "Existing conflicting exclusive deal"}
    if not req.exclusivity_requested and any(c["exclusive"] for c in req.conflicts):
        return {"blocking": True, "reason": "Existing exclusive deal blocks non-exclusive"}
    return {"blocking": False}