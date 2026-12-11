# This dataset contained missing values and inconsistennt formatting.
# Gender and active status values were standardised.
# Hourly rates and client satisfaction were cleaned and converted to numeric types.
# Missing numerical and categorical values were handled, unknown active statuses were preserved.
# Duplicate records were removed and two new features were engineered 

import pandas as pd
import numpy as np

#load the dataset
df = pd.read_csv("global_freelancers_raw.csv")

# Create a working copy
df_clean = df.copy()

# Standardise gender values
df_clean["gender"] = df_clean["gender"].str.strip().str.lower()

df_clean["gender"] = df_clean["gender"].replace({
    "f": "Female",
    "female": "Female",
    "m": "Male",
    "male": "Male"
})

print(df_clean["gender"].value_counts())

# Standardise active status
df_clean["is_active"] = (
    df_clean["is_active"]
    .astype("string")
    .str.strip()
    .str.lower()
    .replace({
        "1": True,
        "yes": True,
        "y": True,
        "true": True,
        "0": False,
        "no": False,
        "n": False,
        "false": False
    })
)

print(df_clean["is_active"].value_counts(dropna=False))

# Clean hourly rate
df_clean["hourly_rate (USD)"] = (
    df_clean["hourly_rate (USD)"]
    .astype("string")
    .str.replace("USD", "", regex=False)
    .str.replace("$", "", regex=False)
    .str.strip()
)
df_clean["hourly_rate (USD)"] = pd.to_numeric(
    df_clean["hourly_rate (USD)"],
    errors="coerce"
)

print(df_clean["hourly_rate (USD)"].head(10))
print(df_clean["hourly_rate (USD)"].dtype)

# Clean client satisfaction
df_clean["client_satisfaction"] = (
    df_clean["client_satisfaction"]
    .astype("string")
    .str.replace("%", "", regex=False)
    .str.strip()
)
df_clean["client_satisfaction"] = pd.to_numeric(
    df_clean["client_satisfaction"],
    errors="coerce"
)

print(df_clean["client_satisfaction"].head(10))
print(df_clean["client_satisfaction"].dtype)

# Handle missing numerical values
numeric_columns = [
    "age",
    "years_of_experience",
    "rating",
    "hourly_rate (USD)",
    "client_satisfaction"
]
for column in numeric_columns:
    df_clean[column] = df_clean[column].fillna(
        df_clean[column].median()
    )
# Hanle missing categorical values
categorical_columns = [
    "country",
    "language",
    "primary_skill"
]

for column in categorical_columns:
    df_clean[column] = df_clean[column].fillna(
       df_clean[column].mode()[0] 
    )
# Check missing values 
print("\nMissing values after cleaning:")
print(df_clean.isnull().sum())

# Remove duplicate records
df_clean = df_clean.drop_duplicates()

# Check remaining dulicates
print("Duplicates remaining:"), df_clean.duplicated().sum()

# Feature 1: Caculate earning potential
df_clean["annual_earning_potential"] = (
    df_clean["hourly_rate (USD)"] * 40 * 52
)

# feature 2: Categorise freelancer experience
df_clean["experience_category"] = pd.cut(
    df_clean["years_of_experience"],
    bins=[-1, 2, 5, 10, float("inf")],
    labels=["Beginner", "Intermediate", "Experienced", "Expert"]
)

# Display the new features
print(df_clean[[
    "name",
    "hourly_rate (USD)",
    "annual_earning_potential",
    "years_of_experience",
    "experience_category"
]].head(10).to_string(index=False))

# Final dataset verification

print("\nFINAL DATASET INFORMATION")
df_clean.info()

print("\nMISSING VALUES")
print(df_clean.isnull().sum())

print("\nDUPLICATE ROWS")
print(df_clean.duplicated().sum())

print("\nDATASET SHAPE")
print(df_clean.shape)

print("\nFIRST FIVE ROWS")
print(df_clean.head())

# Save cleaned dataset
df_clean.to_csv("global_freelancers_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")