from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from app.grades import grade_for, percentage

app = FastAPI(title="Grade Calculator")
INDEX = Path(__file__).resolve().parent.parent / "static" / "index.html"


class Subject(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    obtained: float
    total: float


class Marksheet(BaseModel):
    subjects: list[Subject] = Field(min_length=1, max_length=20)


@app.get("/")
def home():
    return FileResponse(INDEX)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/calculate")
def calculate(sheet: Marksheet):
    results = []
    try:
        for s in sheet.subjects:
            p = percentage(s.obtained, s.total)
            results.append({"name": s.name, "percentage": p, "grade": grade_for(p)})
        overall = percentage(
            sum(s.obtained for s in sheet.subjects),
            sum(s.total for s in sheet.subjects),
        )
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    return {"subjects": results, "percentage": overall, "grade": grade_for(overall)}
