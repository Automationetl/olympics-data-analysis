import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("olympics (1).csv", sep=";")

# Show first 5 rows
print(df.head())

print("\n==============================")
print("Dataset Information")
print("==============================")
df.info()

print("\n==============================")
print("Dataset Shape")
print("==============================")
print(df.shape)

print("\n==============================")
print("Column Names")
print("==============================")
print(df.columns)

print("\n==============================")
print("Missing Values")
print("==============================")
print(df.isnull().sum())

print("\n==============================")
print("Duplicate Rows")
print("==============================")
print(df.duplicated().sum())

print("\n==============================")
print("Summary Statistics")
print("==============================")
print(df.describe())

# ==============================
# DATA CLEANING
# ==============================

# Create a copy of the original dataset
df_clean = df.copy()

# Height and Weight values are stored 10 times larger than expected.
# Example: 1700 represents 170.0 cm and 600 represents 60.0 kg.
# Therefore, divide both columns by 10.

df_clean["Height"] = df_clean["Height"] / 10
df_clean["Weight"] = df_clean["Weight"] / 10

# Replace invalid age (0) with missing value
df_clean["Age"] = df_clean["Age"].replace(0, np.nan)

print("\nHeight after cleaning:")
print(df_clean["Height"].describe())

print("\nWeight after cleaning:")
print(df_clean["Weight"].describe())

print("\nAge after cleaning:")
print(df_clean["Age"].describe())

# ==============================
# CHECK MISSING VALUES
# ==============================

print("\nMissing Values After Cleaning")
print(df_clean.isnull().sum())

print("\nMissing Values Percentage")
print((df_clean.isnull().sum() / len(df_clean) * 100).round(2))

# ==============================
# SAVE CLEANED DATASET
# ==============================

df_clean.to_csv("olympics_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")

# ==============================
# EXPLORATORY DATA ANALYSIS (EDA)
# ==============================

# Top 10 countries by medal-winning athlete records
top_countries = (
    df_clean[df_clean["Medal"].notna()]
    .groupby("Country")
    .size()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Countries by Medal-Winning Athlete Records")
print(top_countries)

# ==============================
# VISUALIZATION - TOP 10 COUNTRIES
# ==============================

top_countries.plot(kind="bar", figsize=(10,6))

plt.title("Top 10 Countries by Medal-Winning Athlete Records")
plt.xlabel("Country")
plt.ylabel("Medal-Winning Athlete Records")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()

# ==============================
# EDA QUESTION 2
# WHICH SPORTS HAVE THE MOST MEDALS?
# ==============================

top_sports = (
    df_clean[df_clean["Medal"].notna()]
    .groupby("Sport")
    .size()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Sports by Medal-Winning Athlete Records")
print(top_sports)

top_sports.plot(kind="bar", figsize=(10,6))

plt.title("Top 10 Sports by Medal-Winning Athlete Records")
plt.xlabel("Sport")
plt.ylabel("Medal-Winning Athlete Records") 

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()

# ==============================
# EDA QUESTION 3
# MEDAL DISTRIBUTION
# ==============================

medal_distribution = (
    df_clean[df_clean["Medal"].notna()]
    .groupby("Medal")
    .size()
    .sort_values(ascending=False)
)

medal_distribution.plot(
    kind="pie",
    figsize=(7,7),
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Distribution of Olympic Medals")
plt.ylabel("")

plt.tight_layout()

plt.show()


# ==============================
# EDA QUESTION 4
# ATHLETE PARTICIPATION OVER TIME
# ==============================

participation = (
    df_clean.groupby("Year")["ID"]
    .nunique()
)

print("\nAthlete Participation by Year")
print(participation)


participation.plot(kind="line", figsize=(12,6), marker="o")

plt.title("Olympic Athlete Participation Over Time")
plt.xlabel("Year")
plt.ylabel("Number of Athletes")

plt.grid(True)

plt.tight_layout()

plt.show()

# ==============================
# EDA QUESTION 5
# MALE VS FEMALE PARTICIPATION
# ==============================

gender_trend = (
    df_clean.groupby(["Year", "Sex"])["ID"]
    .nunique()
    .unstack(fill_value=0)
)

print("\nMale vs Female Participation Over Time")
print(gender_trend)

gender_trend.plot(figsize=(12,6), marker="o")

plt.title("Male vs Female Olympic Participation Over Time")
plt.xlabel("Year")
plt.ylabel("Number of Athletes")

plt.grid(True)

plt.tight_layout()

plt.show()

# ==============================
# EDA QUESTION 6
# # AGE DISTRIBUTION OF MEDAL-WINNING ATHLETE RECORDS
# ==============================

medal_winners = df_clean[df_clean["Medal"].notna()]

print("\nAge Statistics of Medal-Winning Athlete Records")
print(medal_winners["Age"].describe())

plt.figure(figsize=(10,6))

plt.hist(
    medal_winners["Age"].dropna(),
    bins=20,
    edgecolor="black"
)

plt.title("Age Distribution of Medal-Winning Athlete Records")
plt.xlabel("Age")
plt.ylabel("Medal-Winning Athlete Records")

plt.grid(True)

plt.tight_layout()

plt.show()


# ==============================
# EDA QUESTION 7
# HEIGHT VS WEIGHT
# ==============================

plt.figure(figsize=(10,6))

plt.scatter(
    df_clean["Height"],
    df_clean["Weight"],
    alpha=0.3
)

plt.title("Height vs Weight of Olympic Athletes")
plt.xlabel("Height (cm)")
plt.ylabel("Weight (kg)")

plt.grid(True)

plt.tight_layout()

plt.show()

# ==============================
# EDA QUESTION 8
# TOP 10 MOST SUCCESSFUL ATHLETES
# ==============================

top_athletes = (
    df_clean[df_clean["Medal"].notna()]
    .groupby("Name")
    .size()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Athletes by Medal-Winning Athlete Records")
print(top_athletes)

top_athletes.plot(kind="bar", figsize=(12,6))

plt.title("Top 10 Most Successful Olympic Athletes")
plt.xlabel("Athlete")
plt.ylabel("Number of Medal Records")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.show()

# ==============================
# FINAL BUSINESS INSIGHTS
# ==============================

print("\nFINAL BUSINESS INSIGHTS")

print("- USA has the highest number of medal-winning athlete records.")
print("- Athletics and other major sports contribute the largest share of medal-winning athletes.")
print("- Female participation has increased significantly over time.")
print("- Most medal winners are between 20 and 30 years old.")
print("- Height and weight show a positive relationship among Olympic athletes.")
print("- Michael Phelps is the most successful athlete in this dataset based on medal-winning athlete records.")

# ==========================================
# NORMALIZATION - CREATE DATABASE TABLES
# ==========================================

import os

output_folder = "Normalized_CSV"
os.makedirs(output_folder, exist_ok=True)

# -------------------------
# Countries Table
# -------------------------

countries = (
    df_clean[["Country", "NOC"]]
    .drop_duplicates()
    .reset_index(drop=True)
)

countries["CountryID"] = countries.index + 1

countries = countries[
    ["CountryID", "Country", "NOC"]
]

countries.to_csv(
    os.path.join(output_folder, "Countries.csv"),
    index=False
)

print("Countries.csv created successfully!")

# -------------------------
# Sports Table
# -------------------------

sports = (
    df_clean[["Sport"]]
    .drop_duplicates()
    .reset_index(drop=True)
)

sports["SportID"] = sports.index + 1

sports = sports[
    ["SportID", "Sport"]
]

sports.to_csv(
    os.path.join(output_folder, "Sports.csv"),
    index=False
)

print("Sports.csv created successfully!")

# -------------------------
# Events Table
# -------------------------

events = (
    df_clean[["Event", "Sport"]]
    .drop_duplicates()
    .reset_index(drop=True)
)

events = events.merge(
    sports,
    on="Sport",
    how="left"
)

events["EventID"] = events.index + 1

events = events[
    ["EventID", "Event", "SportID"]
]

events.to_csv(
    os.path.join(output_folder, "Events.csv"),
    index=False
)

print("Events.csv created successfully!")

# -------------------------
# Athletes Table
# -------------------------

athletes = (
    df_clean[["Name", "Sex", "Age", "Height", "Weight", "Country"]]
    .drop_duplicates()
    .reset_index(drop=True)
)

athletes = athletes.merge(
    countries,
    on="Country",
    how="left"
)

athletes["AthleteID"] = athletes.index + 1

athletes = athletes[
    ["AthleteID", "Name", "Sex", "Age", "Height", "Weight", "CountryID"]
]
athletes["Age"] = athletes["Age"].astype("Int64")
athletes.to_csv(
    os.path.join(output_folder, "Athletes.csv"),
    index=False
)

print("Athletes.csv created successfully!")

# -------------------------
# Participation Table
# -------------------------

participation = (
    df_clean[["Name", "Event", "Year", "Medal"]]
    .copy()
)

# Add AthleteID
participation = participation.merge(
    athletes[["AthleteID", "Name"]],
    on="Name",
    how="left"
)

# Add EventID
participation = participation.merge(
    events[["EventID", "Event"]],
    on="Event",
    how="left"
)

participation["ParticipationID"] = participation.index + 1

participation = participation[
    ["ParticipationID", "AthleteID", "EventID", "Year", "Medal"]
]

participation.to_csv(
    os.path.join(output_folder, "Participation.csv"),
    index=False
)

print("Participation.csv created successfully!")