import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Step 1: Create the PlantGrowth dataset
data = {
    "weight": [4.17, 5.58, 5.18, 6.11, 4.50, 4.61, 5.17, 4.53, 5.33, 5.14,
               4.81, 4.17, 4.41, 3.59, 5.87, 3.83, 6.03, 4.89, 4.32, 4.69,
               6.31, 5.12, 5.54, 5.50, 5.37, 5.29, 4.92, 6.15, 5.80, 5.26],
    "group": ["ctrl"] * 10 + ["trt1"] * 10 + ["trt2"] * 10
}
PlantGrowth = pd.DataFrame(data)

# Step 2: Create boxplot of weight by group
plt.figure(figsize=(8, 5))
sns.boxplot(data=PlantGrowth, x="group", y="weight", palette="pastel")
plt.title("Plant Weight by Treatment Group")
plt.xlabel("Group")
plt.ylabel("Weight")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout()
plt.show()

# Step 3: Calculate percentage of trt1 weights below min of trt2
min_trt2 = PlantGrowth[PlantGrowth["group"] == "trt2"]["weight"].min()
trt1_weights = PlantGrowth[PlantGrowth["group"] == "trt1"]["weight"]
below_min_trt2 = trt1_weights[trt1_weights < min_trt2]
percentage_below = (len(below_min_trt2) / len(trt1_weights)) * 100

# Step 4: Print result
print(f"Minimum weight in trt2 group: {min_trt2}")
print(f"Number of trt1 weights below that: {len(below_min_trt2)} out of {len(trt1_weights)}")
print(f"Approximately {percentage_below:.0f}% of trt1 weights are below the minimum trt2 weight.")