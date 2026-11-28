
# app/evaluation/metrics.py

from sklearn.metrics import (
    precision_score,
    recall_score,
    f1_score
)


def evaluate_risk_prioritisation(
    actual_labels,
    predicted_labels
):

    return {
        "precision": precision_score(
            actual_labels,
            predicted_labels,
            zero_division=0
        ),

        "recall": recall_score(
            actual_labels,
            predicted_labels,
            zero_division=0
        ),

        "f1": f1_score(
            actual_labels,
            predicted_labels,
            zero_division=0
        )
    }
