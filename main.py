from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="EMR System API",
    description="Electronic Medical Record System API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/ping")
def ping():
    return {"message": "pong"}

from app.routers import patients, visits, medical_history

app.include_router(patients.router, prefix="/api/v1", tags=["patients"])
app.include_router(visits.router, prefix="/api/v1", tags=["visits"])
app.include_router(medical_history.router, prefix="/api/v1", tags=["medical_history"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)