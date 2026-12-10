
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load restaurant tips dataset
df = sns.load_dataset("tips")

df.to_csv("tips_data.csv", index=False)

df = pd.read_csv("tips_data.csv")

# Display first 5 rows
print(df.head())

# Dataset shape
print("\nDataset Shape:")
print(df.shape)

# Dataset information
print("\nDataset Information:")
df.info()

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Calculate tip percentage
df["tip_percentage"] = (df["tip"] / df["total_bill"]) * 100

# Display selected columns
print("\nTip Percentage Analysis:")
print(df[["total_bill", "tip", "tip_percentage"]].head(10))

# Calculate average tip percentage
average_tip = df["tip_percentage"].mean()

print("\nAverage Tip Percentage:", round(average_tip, 2), "%")


# Day-wise average tip analysis

day_analysis = df.groupby("day")["tip"].mean()

print("\nAverage Tip by Day:")
print(day_analysis)

# Find the day with highest average tip
best_day = day_analysis.idxmax()

print("\nDay with Highest Average Tip:", best_day)


# Day-wise Tip Visualization

plt.figure(figsize=(8, 5))

sns.barplot(
    x=day_analysis.index,
    y=day_analysis.values
)

plt.title("Average Tip by Day")
plt.xlabel("Day")
plt.ylabel("Average Tip Amount")

plt.tight_layout()

# Save chart
plt.savefig("charts/day_wise_tips.png")

# Display chart
plt.show()

# Lunch vs Dinner Analysis

time_analysis = df.groupby("time")["tip"].mean()

print("\nAverage Tip by Time:")
print(time_analysis)

# Find the highest average tip
best_time = time_analysis.idxmax()

print("\nHighest Tipping Time:", best_time)

# Visualize Lunch vs Dinner tips

plt.figure(figsize=(7, 5))

sns.barplot(
    x=time_analysis.index,
    y=time_analysis.values
)

plt.title("Average Tip: Lunch vs Dinner")
plt.xlabel("Meal Time")
plt.ylabel("Average Tip Amount")

plt.tight_layout()
plt.savefig("charts/lunch_vs_dinner.png")
plt.show()

# Smoker vs Non-Smoker Analysis

smoker_analysis = df.groupby("smoker")["tip"].mean()

print("\nAverage Tip: Smoker vs Non-Smoker")
print(smoker_analysis)

# Find who gives higher average tip
highest_smoker_tip = smoker_analysis.idxmax()

print("\nHigher Average Tip Category:", highest_smoker_tip)

# Visualize Smoker vs Non-Smoker tips

plt.figure(figsize=(7, 5))

sns.barplot(
    x=smoker_analysis.index,
    y=smoker_analysis.values
)

plt.title("Average Tip: Smoker vs Non-Smoker")
plt.xlabel("Smoker Status")
plt.ylabel("Average Tip Amount")

plt.tight_layout()
plt.savefig("charts/smoker_vs_non_smoker.png")
plt.show()

# Party Size vs Tip Analysis

party_analysis = df.groupby("size")["tip"].mean()

print("\nAverage Tip by Party Size:")
print(party_analysis)

# Find party size with highest average tip
best_party_size = party_analysis.idxmax()

print("\nParty Size with Highest Average Tip:", best_party_size)

# Visualize Party Size vs Tip

plt.figure(figsize=(8, 5))

sns.barplot(
    x=party_analysis.index,
    y=party_analysis.values
)

plt.title("Average Tip by Party Size")
plt.xlabel("Number of Customers")
plt.ylabel("Average Tip Amount")

plt.tight_layout()
plt.savefig("charts/party_size_vs_tip.png")
plt.show()

# User Defined Functions

# Function 1: Calculate average tip
def calculate_average_tip(data):
    average = data["tip"].mean()
    return average


# Function 2: Find highest average category
def find_highest_category(data):
    highest = data.idxmax()
    return highest

# Using User Defined Functions

overall_average = calculate_average_tip(df)

highest_tip_day = find_highest_category(day_analysis)

highest_tip_party = find_highest_category(party_analysis)

print("\n--- Function Results ---")

print("Overall Average Tip:", round(overall_average, 2))

print("Highest Tipping Day:", highest_tip_day)

print("Highest Tipping Party Size:", highest_tip_party)

days = ["Thur", "Fri", "Sat", "Sun"]

student = {
    "name": "Ashwini",
    "course": "BTech CSE"
}


# Lists and Dictionaries

# Create a list of days
days_list = day_analysis.index.tolist()

print("\nDays List:")
print(days_list)


# Create a dictionary of analysis results
analysis_summary = {
    "Average Tip": overall_average,
    "Highest Tipping Day": best_day,
    "Highest Tipping Time": best_time,
    "Highest Tipping Party Size": best_party_size,
    "Highest Tipping Smoker Category": highest_smoker_tip
}

print("\nRestaurant Analysis Summary:")

for key, value in analysis_summary.items():
    print(key, ":", value)

# Professional Visualization Theme

sns.set_theme(style="whitegrid", palette="viridis")

plt.rcParams["figure.figsize"] = (9, 5)
plt.rcParams["figure.dpi"] = 120
plt.rcParams["axes.titlesize"] = 15
plt.rcParams["axes.labelsize"] = 11



# Correlation Analysis

correlation = df[["total_bill", "tip", "size"]].corr()

print("\nCorrelation Analysis:")
print(correlation)


# Correlation Heatmap

plt.figure(figsize=(7, 5))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Between Restaurant Variables")

plt.tight_layout()
plt.savefig("charts/correlation_heatmap.png")
plt.show()


# Final Project Findings

print("\n========== FINAL PROJECT FINDINGS ==========")

print("1. Average Tip Percentage:",
      round(average_tip, 2), "%")

print("2. Highest Tipping Day:", best_day)

print("3. Highest Tipping Time:", best_time)

print("4. Highest Tipping Party Size:", best_party_size)

print("5. Higher Tipping Smoker Category:",
      highest_smoker_tip)

print("6. Correlation between Total Bill and Tip:",
      round(correlation.loc["total_bill", "tip"], 2))

print("\n========== PROJECT COMPLETED ==========")




# Save Analysis Results to CSV

try:
    analysis_results = {
        "Average Tip": [round(average_tip, 2)],
        "Highest Tipping Day": [best_day],
        "Highest Tipping Time": [best_time],
        "Highest Tipping Party Size": [best_party_size]
    }

    results_df = pd.DataFrame(analysis_results)

    results_df.to_csv("analysis_results.csv", index=False)

    print("Analysis results saved successfully!")

except Exception as e:
    print("Error while saving results:", e)


