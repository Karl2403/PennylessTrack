from fastapi import FastAPI

VERSION = "1.0"

app = FastAPI(title="PennilessTrack")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/version")
def version():
    return {"version": VERSION}
