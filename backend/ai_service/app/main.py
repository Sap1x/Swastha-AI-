from fastapi import FastAPI, HTTPException
from datetime import datetime
from contextlib import asynccontextmanager
from .routes import symptom_routes
from .model.biobert_model import BioModel

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("AI Service starting - Loading BioBERT model...")
    app.state.model = BioModel()
    yield
    print("AI Service shutting down...")

app = FastAPI(
    title="SwasthaAI AI Service",
    description="NLP-based symptom analysis and health predictions",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(symptom_routes.router, prefix="/ai", tags=["AI Analysis"])

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "ai-service",
        "timestamp": datetime.utcnow().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
