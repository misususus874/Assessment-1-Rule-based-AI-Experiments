import json
import os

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

core_nutrients = [
    "Protein",
    "Total lipid (fat)",
    "Carbohydrate, by difference",
    "Water"
]

fibre_nutrient = "Fiber, total dietary"

plant_count = 0
animal_count = 0

complete_core = 0
complete_core_and_fibre = 0

class_results = {
    "Plant-derived": {"eligible": 0, "core": 0, "core_fibre": 0},
    "Animal-derived": {"eligible": 0, "core": 0, "core_fibre": 0}
}

missing_counts = {name: 0 for name in core_nutrients}
missing_counts[fibre_nutrient] = 0

for food in foods:

    category = food.get("foodCategory", {}).get("description")

    if category in plant_categories:
        label = "Plant-derived"
        plant_count += 1

    elif category in animal_categories:
        label = "Animal-derived"
        animal_count += 1

    else:
        continue

    class_results[label]["eligible"] += 1

    nutrient_values = {}

    for item in food.get("foodNutrients", []):
        nutrient_name = item.get("nutrient", {}).get("name")
        amount = item.get("amount")

        if nutrient_name and amount is not None:
            nutrient_values[nutrient_name] = amount

    has_core = all(
        name in nutrient_values for name in core_nutrients
    )

    has_fibre = fibre_nutrient in nutrient_values

    for name in core_nutrients + [fibre_nutrient]:
        if name not in nutrient_values:
            missing_counts[name] += 1

    if has_core:
        complete_core += 1
        class_results[label]["core"] += 1

        if has_fibre:
            complete_core_and_fibre += 1
            class_results[label]["core_fibre"] += 1

print("\nCLASS COUNTS")
print("=" * 50)

for label, results in class_results.items():
    print("\n", label)
    print("Eligible foods:", results["eligible"])
    print("Complete core nutrients:", results["core"])
    print("Complete core + fibre:", results["core_fibre"])

print("\nOVERALL RESULTS")
print("=" * 50)

print("Plant-derived foods:", plant_count)
print("Animal-derived foods:", animal_count)
print("Total eligible foods:", plant_count + animal_count)

print("\nFoods with all four core nutrients:", complete_core)
print("Foods with all four core nutrients + fibre:",
      complete_core_and_fibre)

print("\nMISSING MEASUREMENTS IN ELIGIBLE FOODS")
print("=" * 50)

for name, count in missing_counts.items():
    print(name, ":", count)



