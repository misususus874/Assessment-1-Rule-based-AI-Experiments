import pandas as pd
def classify_food(protein, fat, carbohydrate, water):

    plant_score = 0
    animal_score = 0

    # Rule 1: Carbohydrate
    if carbohydrate >= 8.38:
        plant_score += 3
    else:
        animal_score += 3

    # Rule 2: Protein
    if protein >= 10.58:
        animal_score += 2
    else:
        plant_score += 2

    # Rule 3: Fat
    if fat >= 4.42:
        animal_score += 1
    else:
        plant_score += 1

    # Rule 4: Water
    if water >= 74.35:
        plant_score += 1
    else:
        animal_score += 1

    # Compare the final scores
    if plant_score > animal_score:
        return "Plant-derived"

    elif animal_score > plant_score:
        return "Animal-derived"

    # Tie-breaker: use carbohydrate
    else:
        if carbohydrate >= 8.38:
            return "Plant-derived"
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

print("ALGORITHM 2 - TESTING RESULTS")
print("=" * 50)

print("Total foods tested:", len(df))
print("Correct classifications:", df["correct"].sum())
print("Incorrect classifications:", (~df["correct"]).sum())

print("\nPREDICTED CLASSIFICATION DISTRIBUTION:")
print(df["predicted_classification"].value_counts())

df.to_csv("results/algorithm_two_predictions.csv", index=False)

print("\nPredictions saved successfully.")
