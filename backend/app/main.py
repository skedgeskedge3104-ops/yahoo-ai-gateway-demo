from fastapi import FastAPI

app = FastAPI(title = "yahoo-ai-gateway-demo")

@app.get("/health")
def health_check():
    return {"status":"ok","phase":"1-base"}
