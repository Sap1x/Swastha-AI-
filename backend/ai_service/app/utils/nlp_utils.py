from typing import List

def parse_symptoms(symptoms: List[str]) -> List[str]:
    """
    Normalize and parse symptom descriptions
    """
    normalized = []
    for symptom in symptoms:
        # Convert to lowercase and strip whitespace
        norm_symptom = symptom.lower().strip()
        
        # Remove common words
        stopwords = ["a", "an", "the", "i", "have", "get", "feel"]
        words = [w for w in norm_symptom.split() if w not in stopwords]
        normalized_text = " ".join(words)
        
        if normalized_text and normalized_text not in normalized:
            normalized.append(normalized_text)
    
    return normalized

def calculate_severity(severity_score: int) -> str:
    """
    Convert severity score (1-10) to level
    """
    if severity_score <= 2:
        return "Mild"
    elif severity_score <= 4:
        return "Mild-Moderate"
    elif severity_score <= 6:
        return "Moderate"
    elif severity_score <= 8:
        return "Moderate-Severe"
    else:
        return "Severe"

def extract_duration(duration_text: str) -> int:
    """
    Extract duration in hours from text like '3 days', '1 week'
    """
    import re
    
    # Simple regex-based extraction
    if "day" in duration_text.lower():
        match = re.search(r'(\d+)\s*day', duration_text.lower())
        if match:
            return int(match.group(1)) * 24
    
    if "week" in duration_text.lower():
        match = re.search(r'(\d+)\s*week', duration_text.lower())
        if match:
            return int(match.group(1)) * 24 * 7
    
    if "hour" in duration_text.lower():
        match = re.search(r'(\d+)\s*hour', duration_text.lower())
        if match:
            return int(match.group(1))
    
    return 24  # Default to 1 day

def generate_health_tips(condition: str) -> List[str]:
    """
    Generate health tips based on condition
    """
    health_tips_db = {
        "common_cold": [
            "Rest and stay hydrated",
            "Use saline nasal drops",
            "Take vitamin C supplements"
        ],
        "flu": [
            "Rest for at least 3-5 days",
            "Stay hydrated with fluids",
            "Avoid contact with others"
        ],
        "headache": [
            "Stay hydrated",
            "Get adequate sleep",
            "Reduce screen time"
        ]
    }
    
    return health_tips_db.get(condition.lower(), ["Consult a doctor", "Rest well"])
