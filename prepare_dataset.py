import json
import os
import pandas as pd

file_path = os.path.join(
    "dataset",
    "FF_JSON",
    "FoodData_Central_foundation_food_json_2026-10-29.json"
)

with open(file_path, "r", encoding="utf-8") as file:
    data = json.load(file)

foods = data["FoundationFoods"]

plant_categories = [
    "Legumes and Legume Products",
    "Vegetables and Vegetable Products",
    "Nut and Seed Products",
    "Fruits and Fruit Juices",
    "Cereal Grains and Pasta"
]

animal_categories = [
    "Sausages and Luncheon Meats",
    "Dairy and Egg Products",
    "Poultry Products",
    "Finfish and Shellfish Products",
    "Beef Products",
    "Pork Products",
    "Lamb, Veal, and Game Products"
]

selected_nutrients = [
    "Protein",
    "Total lipid (fat)",
    "Carbohydrate, by difference",
    "Water"
]

processed_foods = []

for food in foods:

    category = food.get("foodCategory", {}).get("description")

    if category in plant_categories:
        classification = "Plant-derived"

    elif category in animal_categories:
        classification = "Animal-derived"

    else:
        continue

    nutrient_values = {}

    for item in food.get("foodNutrients", []):

        nutrient_name = item.get("nutrient", {}).get("name")
        amount = item.get("amount")

        if nutrient_name in selected_nutrients and amount is not None:
            nutrient_values[nutrient_name] = amount

    if not all(
        nutrient in nutrient_values
        for nutrient in selected_nutrients
    ):
        continue

    processed_foods.append({
        "fdc_id": food.get("fdcId"),
        "description": food.get("description"),
        "food_category": category,
        "protein": nutrient_values["Protein"],
        "fat": nutrient_values["Total lipid (fat)"],
        "carbohydrate": nutrient_values["Carbohydrate, by difference"],
        "water": nutrient_values["Water"],
        "classification": classification
    })

df = pd.DataFrame(processed_foods)

os.makedirs("results", exist_ok=True)

output_path = os.path.join(
    "results",
    "food_classification_dataset.csv"
)

df.to_csv(output_path, index=False)

print("DATASET CREATED SUCCESSFULLY")
print("=" * 50)

print("Total usable foods:", len(df))

print("\nCLASS DISTRIBUTION:")
print(df["classification"].value_counts())

print("\nDATASET PREVIEW:")
print(df.head())

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nSAVED TO:", output_path)
