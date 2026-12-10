import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    balanced_accuracy_score,
    confusion_matrix,
    classification_report
)

algorithm_one = pd.read_csv(
    "results/algorithm_one_predictions.csv"
)

algorithm_two = pd.read_csv(
    "results/algorithm_two_predictions.csv"
)

actual = algorithm_one["classification"]

predicted_one = algorithm_one["predicted_classification"]
predicted_two = algorithm_two["predicted_classification"]

positive_class = "Animal-derived"

algorithms = {
    "Algorithm 1 - Hierarchical": predicted_one,
    "Algorithm 2 - Weighted": predicted_two
}

for name, predictions in algorithms.items():

    print("\n" + "-" * 60)
    print(name.upper())
    print("-" * 60)

    print("Accuracy:",
          round(accuracy_score(actual, predictions), 4))

    print("Precision:",
          round(precision_score(
              actual, predictions,
              pos_label=positive_class
          ), 4))

    print("Recall:",
          round(recall_score(
              actual, predictions,
              pos_label=positive_class
          ), 4))

    print("F1-score:",
          round(f1_score(
              actual, predictions,
              pos_label=positive_class
          ), 4))

    print("Balanced accuracy:",
          round(balanced_accuracy_score(
              actual, predictions
          ), 4))

    print("\nCONFUSION MATRIX")
    print("Rows = Actual, Columns = Predicted")
    print("[[Plant correct, Plant predicted as Animal],")
    print(" [Animal predicted as Plant, Animal correct]]")

    print(confusion_matrix(
        actual,
        predictions,
        labels=["Plant-derived", "Animal-derived"]
    ))

    print("\nCLASSIFICATION REPORT")
    print(classification_report(
        actual,
        predictions,
        labels=["Plant-derived", "Animal-derived"],
        zero_division=0
    ))
