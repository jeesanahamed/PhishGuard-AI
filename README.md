# PhishGuard AI 🛡️

### AI-Powered Phishing, Spam & Fraud Email Detection System

PhishGuard AI is a machine learning-based email security application designed to analyze email content and identify potentially malicious, suspicious, and legitimate emails.

The system uses Natural Language Processing (NLP) and a TF-IDF + Logistic Regression machine learning pipeline to estimate email threat probability.

## 🚀 Features

- **Email Analysis:** Analyze email content for potential threats.
- **Machine Learning Detection:** TF-IDF and Logistic Regression model.
- **Risk Classification:** Low, Medium, and High risk levels.
- **Threat Probability:** Displays the estimated probability of an email being malicious.
- **Suspicious Keyword Detection:** Identifies predefined suspicious phrases.
- **Interactive Dashboard:** React-based user interface.
- **REST API:** FastAPI backend for email analysis.

## 🛠️ Technologies Used

| Component | Technology |
|---|---|
| Frontend | React, Vite, CSS |
| Backend | Python, FastAPI |
| Machine Learning | Scikit-learn |
| NLP | TF-IDF |
| ML Algorithm | Logistic Regression |
| Data Processing | Pandas, NumPy |
| Model Storage | Joblib |

## 🧠 Machine Learning

The system uses a TF-IDF vectorizer and Logistic Regression classifier.

The dataset contains 6,000 email records with 8 columns, including sender, receiver, subject, body, URLs, label, and source.

The dataset labels are:
- `0` – Legitimate
- `1` – Phishing / Spam / Fraud

### Risk Classification

| Threat Probability | Classification | Risk |
|---|---|---|
| Below 60% | Legitimate | Low |
| 60% – 74.99% | Suspicious | Medium |
| 75% or above | Phishing / Spam | High |

*These are prototype classification thresholds, not guaranteed real-world threat assessments.*

## 📁 Project Structure

```text
PhishGuard-AI/
│
├── backend/
│   ├── main.py
│   └── ml/
│       ├── check_dataset.py
│       ├── train_model.py
│       ├── phishing_model.joblib
│       └── sih26106-email-forensics-main/
│           └── sih26106-email-forensics-main/
│               └── dataset/
│                   ├── DATASET_README.md
│                   └── starter_phishing_dataset.csv
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── vite.config.js
│
└── .gitignore
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/jeesanahamed/PhishGuard-AI.git
cd PhishGuard-AI
```

### 2. Backend Setup

```bash
cd backend
python -m venv venv
```

Activate the virtual environment:

**Windows Git Bash:**

```bash
source venv/Scripts/activate
```

Install dependencies:

```bash
pip install fastapi uvicorn scikit-learn pandas numpy joblib
```

### 3. Train the Machine Learning Model

```bash
cd ml
python train_model.py
```

This generates the `phishing_model.joblib` model file.

### 4. Start the Backend

```bash
cd ..
python -m uvicorn main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

### 5. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend URL:

http://localhost:5173/

## 🔌 API Endpoint

**POST** `/analyze`

Example request:

```json
{
  "email_content": "URGENT! Your bank account has been suspended. Click here to verify your password."
}
```

The API returns:
- Result
- Risk level
- Confidence
- Threat probability
- Detected keywords
- Analysis message

## ⚠️ Disclaimer

PhishGuard AI is an educational cybersecurity prototype. Its predictions may contain false positives and false negatives. It should not be used as the sole method for making security decisions.

## 👨‍💻 Author

Developed as an AI and Cybersecurity project to explore machine learning-based email threat detection.

**GitHub:** https://github.com/jeesanahamed

---

⭐ If you find this project interesting, consider giving it a star!