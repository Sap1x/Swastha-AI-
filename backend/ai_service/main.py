from fastapi import FastAPI
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("AI Service starting...")
    yield
    print("AI Service shutting down...")

app = FastAPI(
    title="SwasthaAI AI Service",
    description="AI-powered symptom analysis and prediction service",
    version="1.0.0",
    lifespan=lifespan
)

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "ai"}

@app.post("/ai/analyze-symptoms")
async def analyze_symptoms(symptoms: list, duration: str, severity: int):
    """
    Analyze symptoms using BioBERT model
    Mock implementation for scaffolding
    """
    return {
        "analysis_id": "analysis_123",
        "possible_conditions": ["Common Cold", "Flu"],
        "severity": "moderate",
        "confidence": 0.85
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
