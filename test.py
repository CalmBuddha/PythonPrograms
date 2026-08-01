# ----------------------------------------------------------
# Select the optimal probability threshold using
# out-of-fold (OOF) predictions from the training data
# ----------------------------------------------------------

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import cross_val_predict
from sklearn.metrics import (
    precision_score,
    recall_score,
    f1_score
)

# ----------------------------------------------------------
# Minimum acceptable recall
# ----------------------------------------------------------
TARGET_RECALL = 0.80

# ----------------------------------------------------------
# Generate leakage-free out-of-fold probabilities
# ----------------------------------------------------------
train_oof_prob = cross_val_predict(
    estimator=random_search.best_estimator_,
    X=X_train,
    y=y_train,
    cv=skf,
    method="predict_proba",
    n_jobs=-1
)[:, 1]

# ----------------------------------------------------------
# Candidate thresholds
# ----------------------------------------------------------
thresholds = np.arange(0.05, 0.96, 0.01)

results = []

for threshold in thresholds:

    predictions = (train_oof_prob >= threshold).astype(int)

    results.append({
        "Threshold": threshold,
        "Precision": precision_score(
            y_train,
            predictions,
            zero_division=0
        ),
        "Recall": recall_score(
            y_train,
            predictions,
            zero_division=0
        ),
        "F1-score": f1_score(
            y_train,
            predictions,
            zero_division=0
        )
    })

threshold_results = pd.DataFrame(results)

# ----------------------------------------------------------
# Choose the best threshold
# ----------------------------------------------------------
eligible = threshold_results[
    threshold_results["Recall"] >= TARGET_RECALL
]

if len(eligible):

    best_threshold = (
        eligible
        .sort_values(
            ["Precision", "F1-score", "Threshold"],
            ascending=False
        )
        .iloc[0]
    )

else:

    best_threshold = threshold_results.query(
        "Threshold == 0.50"
    ).iloc[0]

selected_threshold = best_threshold["Threshold"]

# ----------------------------------------------------------
# Plot
# ----------------------------------------------------------
plt.figure(figsize=(9,5))

plt.plot(
    threshold_results["Threshold"],
    threshold_results["Precision"],
    label="Precision"
)

plt.plot(
    threshold_results["Threshold"],
    threshold_results["Recall"],
    label="Recall"
)

plt.plot(
    threshold_results["Threshold"],
    threshold_results["F1-score"],
    label="F1-score"
)

plt.axhline(
    TARGET_RECALL,
    linestyle="--",
    color="gray",
    label=f"Target Recall ({TARGET_RECALL:.0%})"
)

plt.axvline(
    selected_threshold,
    linestyle=":",
    color="black",
    label=f"Selected Threshold ({selected_threshold:.2f})"
)

plt.xlabel("Probability Threshold")
plt.ylabel("Cross-Validated Score")
plt.title("Threshold Optimization")

plt.legend()

plt.tight_layout()

plt.show()

display(threshold_results.round(4))

print("\nSelected Threshold:", round(selected_threshold,2))

display(best_threshold.to_frame().T.round(4))