
import pandas as pd

from fraud_assistant.model_loader import (
    model,
    feature_names,
    fraud_threshold
)


def detect_fraud(
    transaction_amount: float,
    transaction_hour: int,
    location_distance_km: float,
    is_international: int,
    previous_transaction_count: int,
    transaction_type: str
):
    # Step 1: Collect transaction details
    transaction = {
        "transaction_amount": transaction_amount,
        "transaction_hour": transaction_hour,
        "location_distance_km": location_distance_km,
        "is_international": is_international,
        "previous_transaction_count": previous_transaction_count,
        "transaction_type": transaction_type
    }

    # Step 2: Convert dictionary into DataFrame
    input_df = pd.DataFrame([transaction])

    # Step 3: One-hot encode transaction type
    input_df = pd.get_dummies(
        input_df,
        columns=["transaction_type"],
        dtype=int
    )

    # Step 4: Match the training feature columns
    input_df = input_df.reindex(
        columns=feature_names,
        fill_value=0
    )

    # Step 5: Predict fraud probability
    fraud_probability = model.predict_proba(input_df)[0][1]

    # Step 6: Apply fraud threshold
    if fraud_probability >= fraud_threshold:
        risk_status = "HIGH RISK"
    else:
        risk_status = "LOW RISK"

    # Step 7: Return prediction details
    return {
        "fraud_probability": round(float(fraud_probability), 4),
        "fraud_percentage": round(float(fraud_probability) * 100, 2),
        "risk_status": risk_status,
        "threshold_used": fraud_threshold
    }
