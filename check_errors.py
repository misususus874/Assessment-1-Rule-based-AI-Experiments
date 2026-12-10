import pandas as pd
from matplotlib import pyplot as plt
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

algorithm_one = pd.read_csv(
    "results/algorithm_one_predictions.csv"
)

algorithm_two = pd.read_csv(
    "results/algorithm_two_predictions.csv"
)

errors_one = algorithm_one[
    algorithm_one["correct"] == False
]

errors_two = algorithm_two[
    algorithm_two["correct"] == False
]

print("ALGORITHM 1 - INCORRECT CLASSIFICATIONS")
print("-" * 60)

print(errors_one[[
    "description",
    "classification",
    "predicted_classification",
    "protein",
    "fat",
    "carbohydrate",
    "water"
]].to_string(index=False))

print("\nALGORITHM 2 - INCORRECT CLASSIFICATIONS")
print("-" * 60)

print(errors_two[[
    "description",
    "classification",
    "predicted_classification",
    "protein",
    "fat",
    "carbohydrate",
    "water"
]].to_string(index=False))

# Load predictions from both algorithms
algorithm_one = pd.read_csv(
    "results/algorithm_one_predictions.csv"
)

algorithm_two = pd.read_csv(
    "results/algorithm_two_predictions.csv"
)

# Define the classification labels
labels = ["Plant-derived", "Animal-derived"]

# Create confusion matrices
matrix_one = confusion_matrix(
    algorithm_one["classification"],
    algorithm_one["predicted_classification"],
    labels=labels
)

matrix_two = confusion_matrix(
    algorithm_two["classification"],
    algorithm_two["predicted_classification"],
    labels=labels
)

# Create Algorithm 1 confusion matrix
display_one = ConfusionMatrixDisplay(
    confusion_matrix=matrix_one,
    display_labels=labels
)

fig, ax = plt.subplots(figsize=(7, 6))

display_one.plot(
    ax=ax,
    cmap="Blues",
    values_format="d"
)

ax.set_title("Algorithm 1 - Hierarchical Confusion Matrix")
plt.tight_layout()

plt.savefig(
    "results/algorithm_one_confusion_matrix.png",
    dpi=300
)

plt.show()


# Create Algorithm 2 confusion matrix
display_two = ConfusionMatrixDisplay(
    confusion_matrix=matrix_two,
    display_labels=labels
)

fig, ax = plt.subplots(figsize=(7, 6))

display_two.plot(
    ax=ax,
    cmap="Greens",
    values_format="d"
)

ax.set_title("Algorithm 2 - Weighted Confusion Matrix")
plt.tight_layout()

plt.savefig(
    "results/algorithm_two_confusion_matrix.png",
    dpi=300
)

plt.show()

print("All research charts saved successfully!")
