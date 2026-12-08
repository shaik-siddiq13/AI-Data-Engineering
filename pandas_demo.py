import json

import pandas as pd

customers = {
    "customer_id": [101, 102, 103, 104],
    "customer_name": ["Rahul", "Priya", "Ravi", ""],
    "age": [25, 28, -5, 30],
    "balance": [1500, 2500, 3000, -500]
}

df = pd.DataFrame(customers)

print("CUSTOMER DATA")
print(df)

print("\nDATA INFORMATION")
print(df.info())

print("\nINVALID AGE RECORDS")

invalid_age = df[df["age"] <= 0]
print(invalid_age)

print("\nINVALID BALANCE RECORDS")

invalid_balance = df[df["balance"] < 0]
print(invalid_balance)

print("\nMISSING CUSTOMER NAMES")

missing_names = df[df["customer_name"].str.strip() == ""]
print(missing_names)

# DATA QUALITY VALIDATION

df["age_invalid"] = df["age"] <= 0

df["balance_invalid"] = df["balance"] < 0

df["name_missing"] = df["customer_name"].str.strip() == ""

# CHECK WHETHER ANY VALIDATION FAILED

df["is_invalid"] = (
    df["age_invalid"]
    | df["balance_invalid"]
    | df["name_missing"]
)

print("\nFINAL DATA QUALITY REPORT")

print(df[[
    "customer_id",
    "age_invalid",
    "balance_invalid",
    "name_missing",
    "is_invalid"
]])

print("\nTOTAL RECORDS:", len(df))

print("VALID RECORDS:", len(df[df["is_invalid"] == False]))

print("INVALID RECORDS:", len(df[df["is_invalid"] == True]))

# PREPARE INVALID RECORDS FOR AI

invalid_records = df[df["is_invalid"] == True]

ai_input = invalid_records[
    ["customer_id", "customer_name", "age", "balance",
     "age_invalid", "balance_invalid", "name_missing"]
].to_dict(orient="records")

# CONVERT PYTHON DATA INTO JSON

json_data = json.dumps(ai_input, indent=4)

print("\nJSON DATA")
print(json_data)

print("\nDATA SENT TO AI")
print(ai_input)