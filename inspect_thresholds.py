import pandas as pd

df = pd.read_csv("results/training_dataset.csv")

nutrients = ["protein", "fat", "carbohydrate", "water"]

print("NUTRIENT THRESHOLD EXPLORATION")
print("=" * 60)

for nutrient in nutrients:

    medians = df.groupby("classification")[nutrient].median()

    threshold = (medians["Plant-derived"] + medians["Animal-derived"]) / 2

    print(f"\n{nutrient.upper()}")
    print("-" * 40)
    print(f"Plant-derived median: {medians['Plant-derived']:.2f}")
    print(f"Animal-derived median: {medians['Animal-derived']:.2f}")
    print(f"Exploratory threshold: {threshold:.2f}")

    for classification in ["Plant-derived", "Animal-derived"]:

        class_data = df[df["classification"] == classification]

        above = (class_data[nutrient] >= threshold).sum()
        below = (class_data[nutrient] < threshold).sum()

        above_percentage = (above / len(class_data)) * 100
        below_percentage = (below / len(class_data)) * 100

        print(f"\n{classification}:")
        print(f"At or above threshold: {above} ({above_percentage:.1f}%)")
        print(f"Below threshold: {below} ({below_percentage:.1f}%)")

