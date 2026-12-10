from fastapi import FastAPI
import uvicorn

app = FastAPI(title="ERP-AI")

@app.get("/")
def root():
    return {"status": "ok"}

@app.get("/api/health")
def health():
    return { "status": "ok" }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")