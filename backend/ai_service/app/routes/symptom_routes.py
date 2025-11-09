from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uuid

from ..model.biobert_model import BioModel
from ..utils.nlp_utils import parse_symptoms, calculate_severity

router = APIRouter()

class SymptomInput(BaseModel):
    symptoms: List[str]
    duration: str  # e.g., "3 days", "1 week"
    severity: int  # 1-10 scale
    medical_history: Optional[List[str]] = None
    medications: Optional[List[str]] = None

class AIAnalysisResponse(BaseModel):
    analysis_id: str
    symptoms: List[str]
    possible_conditions: List[dict]
    severity_level: str
    risk_factors: List[str]
    recommendations: List[str]
    confidence: float
    timestamp: str

class HealthPrediction(BaseModel):
    patient_id: str
    risk_score: float
    risk_level: str
    conditions_at_risk: List[str]
    preventive_measures: List[str]

# Sample symptom-condition mapping for mock implementation
SYMPTOM_CONDITIONS_MAP = {
    "headache": ["migraine", "tension headache", "common cold"],
    "fever": ["flu", "common cold", "covid-19", "malaria"],
    "cough": ["common cold", "flu", "asthma", "bronchitis"],
    "chest pain": ["anxiety", "heart disease", "pneumonia"],
    "shortness of breath": ["asthma", "pneumonia", "covid-19"],
    "nausea": ["food poisoning", "gastritis", "migraine"],
    "fatigue": ["anemia", "thyroid", "depression"],
    "diarrhea": ["food poisoning", "gastroenteritis", "irs"],
}

CONDITION_SEVERITY = {
    "migraine": 6,
    "tension headache": 4,
    "common cold": 3,
    "flu": 5,
    "covid-19": 7,
    "malaria": 8,
    "asthma": 5,
    "heart disease": 9,
    "anxiety": 4,
    "pneumonia": 8,
}

@router.post("/analyze", response_model=AIAnalysisResponse)
async def analyze_symptoms(request: SymptomInput):
    """
    Analyze symptoms using NLP and return possible conditions
    Placeholder uses mock data - in production would use BioBERT
    """
    try:
        # Generate analysis ID
        analysis_id = str(uuid.uuid4())
        
        # Parse symptoms
        normalized_symptoms = parse_symptoms(request.symptoms)
        
        # Find possible conditions
        possible_conditions = []
        condition_scores = {}
        
        for symptom in normalized_symptoms:
            if symptom.lower() in SYMPTOM_CONDITIONS_MAP:
                for condition in SYMPTOM_CONDITIONS_MAP[symptom.lower()]:
                    if condition not in condition_scores:
                        condition_scores[condition] = 0
                    condition_scores[condition] += 1
        
        # Sort by frequency
        for condition, score in sorted(condition_scores.items(), key=lambda x: x[1], reverse=True)[:5]:
            severity = CONDITION_SEVERITY.get(condition, 5)
            possible_conditions.append({
                "condition": condition,
                "probability": min((score / len(normalized_symptoms)) * 100, 100),
                "severity": severity
            })
        
        # Calculate overall severity
        severity_level = calculate_severity(request.severity)
        
        # Risk factors based on inputs
        risk_factors = []
        if request.medical_history:
            risk_factors.extend(request.medical_history[:2])
        if request.severity >= 7:
            risk_factors.append("High symptom severity")
        
        # Generate recommendations
        recommendations = [
            "Stay hydrated and get adequate rest",
            "Monitor symptoms over the next 24-48 hours",
            "Consult a healthcare professional if symptoms persist",
            "Avoid self-medication; follow doctor's advice"
        ]
        
        # Calculate confidence based on symptom clarity
        confidence = min(0.5 + (len(normalized_symptoms) * 0.1), 0.95)
        
        return {
            "analysis_id": analysis_id,
            "symptoms": normalized_symptoms,
            "possible_conditions": possible_conditions,
            "severity_level": severity_level,
            "risk_factors": risk_factors,
            "recommendations": recommendations,
            "confidence": confidence,
            "timestamp": datetime.utcnow().isoformat()
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

@router.get("/analysis/{analysis_id}")
async def get_analysis(analysis_id: str):
    """
    Retrieve previous analysis by ID
    """
    # In production, fetch from database
    return {
        "analysis_id": analysis_id,
        "created_at": datetime.utcnow().isoformat(),
        "possible_conditions": [
            {"condition": "Common Cold", "probability": 70, "severity": 3}
        ],
        "severity_level": "Mild"
    }

@router.post("/predict-health-risk")
async def predict_health_risk(patient_id: str, health_data: dict):
    """
    Predict health risks based on patient data
    Uses historical data and health metrics
    """
    try:
        # Mock prediction logic
        risk_score = health_data.get("age", 30) / 100  # Simplified
        
        if risk_score < 0.3:
            risk_level = "Low"
            conditions_at_risk = ["Common Cold"]
        elif risk_score < 0.6:
            risk_level = "Moderate"
            conditions_at_risk = ["Diabetes", "Hypertension"]
        else:
            risk_level = "High"
            conditions_at_risk = ["Heart Disease", "Stroke", "Diabetes"]
        
        preventive_measures = [
            "Regular exercise (150 mins/week)",
            "Balanced diet rich in vegetables",
            "Adequate sleep (7-8 hours)",
            "Stress management",
            "Regular health checkups"
        ]
        
        return {
            "patient_id": patient_id,
            "risk_score": risk_score,
            "risk_level": risk_level,
            "conditions_at_risk": conditions_at_risk,
            "preventive_measures": preventive_measures,
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

@router.post("/symptom-severity")
async def calculate_symptom_severity(symptoms: List[str]):
    """
    Calculate overall severity from list of symptoms
    """
    total_severity = 0
    
    for symptom in symptoms:
        # Find max severity for this symptom across conditions
        severity = 5  # Default
        for condition_list in SYMPTOM_CONDITIONS_MAP.values():
            if any(symptom.lower() in cond.lower() for cond in condition_list):
                for cond in condition_list:
                    severity = max(severity, CONDITION_SEVERITY.get(cond, 5))
        total_severity += severity
    
    avg_severity = total_severity / len(symptoms) if symptoms else 0
    
    return {
        "average_severity": avg_severity,
        "severity_level": calculate_severity(int(avg_severity))
    }
