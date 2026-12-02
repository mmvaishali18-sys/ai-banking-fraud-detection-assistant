import joblib
from pathlib import Path

MODEL_PATH = Path(__file__).parent / "fraud_detection_model.pkl"

artifact = joblib.load(MODEL_PATH)

model = artifact["model"]
feature_names = artifact["feature_names"]
fraud_threshold = artifact["fraud_threshold"]

print("Fraud detection model loaded successfully!")