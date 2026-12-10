import pandas as pd
import os
from sklearn.model_selection import train_test_split

dataset_path = os.path.join(
    "results",
    "food_classification_dataset.csv"
)

df = pd.read_csv(dataset_path)

train_df, test_df = train_test_split(
    df,
    test_size=0.20,
    random_state=42,
    stratify=df["classification"]
)

train_df.to_csv(
    "results/training_dataset.csv",
    index=False
)

test_df.to_csv(
    "results/testing_dataset.csv",
    index=False
)

# Display the split results
print("DATASET SPLIT")
print("=" * 50)

print("Original records:", len(df))
print("Training records:", len(train_df))
print("Testing records:", len(test_df))

print("\nTRAINING CLASS DISTRIBUTION:")
print(train_df["classification"].value_counts())

print("\nTESTING CLASS DISTRIBUTION:")
print(test_df["classification"].value_counts())

nutrients = [
    "protein",
    "fat",
    "carbohydrate",
    "water"
]

print("\nTRAINING DATA: NUTRIENT STATISTICS")
print("=" * 50)

for nutrient in nutrients:

    print(f"\n{nutrient.upper()}")

    print(
        train_df.groupby("classification")[nutrient]
        .describe()
        .round(2)
    )

print("\nTRAINING AND TESTING FILES SAVED SUCCESSFULLY.")
