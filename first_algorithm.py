import pandas as pd

def classify_food(protein, fat, carbohydrate, water):

    # Rule 1: Check carbohydrate first
    if carbohydrate >= 8.38:
        return "Plant-derived"

    # Rule 2: Check protein
    elif protein >= 10.58:
        return "Animal-derived"

    # Rule 3: Check fat
    elif fat >= 4.42:
        return "Animal-derived"

    # Rule 4: Check water
    elif water >= 74.35:
        return "Plant-derived"

    # Rule 5: Default classification
    else:
        return "Animal-derived"

df = pd.read_csv("results/testing_dataset.csv")

df["predicted_classification"] = df.apply(
    lambda row: classify_food(
        row["protein"],
        row["fat"],
        row["carbohydrate"],
        row["water"]
    ),
    axis=1
)

df["correct"] = (
    df["predicted_classification"] == df["classification"]
)

print("ALGORITHM 1 - TESTING RESULTS")
print("=" * 50)

print("Total foods tested:", len(df))
print("Correct classifications:", df["correct"].sum())
print("Incorrect classifications:", (~df["correct"]).sum())

print("\nPREDICTED CLASSIFICATION DISTRIBUTION:")
print(df["predicted_classification"].value_counts())

df.to_csv("results/algorithm_one_predictions.csv", index=False)

print("\nPredictions saved successfully.")
