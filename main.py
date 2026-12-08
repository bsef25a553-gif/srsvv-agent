from pathlib import Path
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import HTMLResponse, PlainTextResponse
from pydantic import BaseModel
from agent import review_srs, to_markdown
from extract import extract_text

app = FastAPI(title="SRS V&V Agent", version="1.0")
BASE = Path(__file__).parent


class SRSIn(BaseModel):
    text: str


@app.get("/", response_class=HTMLResponse)
def home():
    return (BASE / "static" / "index.html").read_text(encoding="utf-8")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/review")
def review_text(body: SRSIn):
    report = review_srs(body.text)
    if "error" in report:
        raise HTTPException(400, report["error"])
    return report


@app.post("/api/review/file")
async def review_file(file: UploadFile = File(...)):
    try:
        text = extract_text(file.filename, await file.read())
    except ValueError as e:
        raise HTTPException(400, str(e))
    report = review_srs(text)
    if "error" in report:
        raise HTTPException(400, report["error"])
    return report


@app.post("/api/review/markdown", response_class=PlainTextResponse)
def review_markdown(body: SRSIn):
    return to_markdown(review_srs(body.text))