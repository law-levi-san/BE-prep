from fastapi import FastAPI
app = FastAPI()

@app.get("/")
async def root():
    return {"application": "BE-prepared","status": "running","message": "Hello World"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.post("/")
async def create_item():
    return {"application": "BE-prepared","status": "running","message": "Item created"}
