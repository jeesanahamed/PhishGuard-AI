
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import joblib
from pathlib import Path

app = FastAPI(
    title="PhishGuard AI",
    description="AI-powered Phishing Email Detection System",
    version="1.0.0"
)

# Load trained Machine Learning model
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "ml" / "phishing_model.joblib"

ml_model = joblib.load(MODEL_PATH)

print("PhishGuard AI ML Model Loaded Successfully!")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class EmailRequest(BaseModel):
    email_content: str

@app.get("/")
def home():
    return {
        "message": "Welcome to PhishGuard AI!",
        "status": "Backend is running successfully"
    }

@app.post("/analyze")
def analyze_email(request: EmailRequest):

    email = request.email_content

    # Detect suspicious keywords
    suspicious_keywords = [
        "urgent",
        "verify your account",
        "click here",
        "password",
        "suspended",
        "winner",
        "free",
        "bank account",
        "login",
        "confirm your identity",
        "limited time",
        "claim your prize"
    ]

    detected_keywords = [
        keyword
        for keyword in suspicious_keywords
        if keyword in email.lower()
    ]

    # Get prediction probabilities
    probabilities = ml_model.predict_proba([email])[0]

    # Calculate confidence and threat probability
    confidence = float(max(probabilities))
    threat_probability = float(probabilities[1]) * 100

    # Classify email based on threat probability
    if threat_probability >= 75:
        result = "Phishing / Spam"
        risk_level = "High"

    elif threat_probability >= 60:
        result = "Suspicious"
        risk_level = "Medium"

    else:
        result = "Legitimate"
        risk_level = "Low"

    return {
        "result": result,
        "risk_level": risk_level,
        "confidence": round(confidence * 100, 2),
        "threat_probability": round(threat_probability, 2),
        "detected_keywords": detected_keywords,
        "message": "ML-based email analysis completed"
    }
