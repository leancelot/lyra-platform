from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "running on android like a rebel"}
