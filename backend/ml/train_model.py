
import pandas as pd
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Dataset location
BASE_DIR = Path(__file__).parent

DATASET_PATH = (
    BASE_DIR
    / "sih26106-email-forensics-main"
    / "sih26106-email-forensics-main"
    / "dataset"
    / "starter_phishing_dataset.csv"
)

# Load dataset
df = pd.read_csv(DATASET_PATH)

print("\nDataset Label Distribution:")
print(df["label"].value_counts())

print("\nDataset Sample:")
print(df[["subject", "body", "label"]].head(10))


# Prepare email text
df["subject"] = df["subject"].fillna("")
df["body"] = df["body"].fillna("")

df["email_text"] = df["subject"] + " " + df["body"]

X = df["email_text"]
y = df["label"]

# Split dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Create ML pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer(stop_words="english", max_features=10000)),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Train model
print("Training ML model...")
model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)


# Test different threat probability thresholds
threat_probabilities = model.predict_proba(X_test)[:, 1]

# Find emails suitable for Medium risk testing
print("\nMedium Risk Test Emails:")

candidate_positions = [
    i for i, probability in enumerate(threat_probabilities)
    if 60 <= probability * 100 < 75
]

for i in candidate_positions[:5]:
    print("\nThreat Probability:",
          round(threat_probabilities[i] * 100, 2), "%")
    print("Actual Label:", y_test.iloc[i])
    print("Email:", X_test.iloc[i][:500])
    

for threshold in [0.50, 0.60, 0.65, 0.70, 0.75]:

    threshold_predictions = (
        threat_probabilities >= threshold
    ).astype(int)

    print(f"\nResults for Threshold: {threshold * 100:.0f}%")

    print(confusion_matrix(y_test, threshold_predictions))

    print(classification_report(
        y_test,
        threshold_predictions
    ))


# Find legitimate emails incorrectly classified as threats
test_results = pd.DataFrame({
    "email_text": X_test,
    "actual": y_test,
    "predicted": predictions
})

false_positives = test_results[
    (test_results["actual"] == 0) &
    (test_results["predicted"] == 1)
]

print("\nFalse Positive Emails:")
print("Count:", len(false_positives))

for index, row in false_positives.head(5).iterrows():
    print("\nEmail:")
    print(row["email_text"][:500])
    print("Actual Label:", row["actual"])
    print("Predicted Label:", row["predicted"])


accuracy = accuracy_score(y_test, predictions)

print("\nModel Accuracy:")
print(f"{accuracy * 100:.2f}%")

print("\nClassification Report:")
print(classification_report(y_test, predictions))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

# Save trained model
MODEL_PATH = BASE_DIR / "phishing_model.joblib"

joblib.dump(model, MODEL_PATH)

print("\nModel saved successfully!")
print(f"Saved location: {MODEL_PATH}")
