
import pandas as pd
import ollama
import json

# STEP 1: CUSTOMER DATA

customers = {
    "customer_id": [101, 102, 103, 104],
    "customer_name": ["Rahul", "Priya", "Ravi", ""],
    "age": [25, 28, -5, 30],
    "balance": [1500, 2500, 3000, -500]
}

df = pd.DataFrame(customers)

# STEP 2: DATA QUALITY VALIDATION

df["age_invalid"] = df["age"] <= 0
df["balance_invalid"] = df["balance"] < 0
df["name_missing"] = df["customer_name"].str.strip() == ""

df["is_invalid"] = (
    df["age_invalid"]
    | df["balance_invalid"]
    | df["name_missing"]
)

# STEP 3: EXTRACT INVALID RECORDS

invalid_records = df[df["is_invalid"] == True]

ai_input = invalid_records[
    [
        "customer_id",
        "customer_name",
        "age",
        "balance",
        "age_invalid",
        "balance_invalid",
        "name_missing"
    ]
].to_dict(orient="records")

# STEP 4: CONVERT DATA INTO JSON

json_data = json.dumps(ai_input, indent=4)

# STEP 5: PREPARE PROMPT

prompt = f"""
You are an AI Data Quality Assistant.

IMPORTANT BUSINESS RULES:
1. A customer age must be greater than zero.
2. A customer balance must be zero or greater.
3. Customer name must not be empty.

The Python validation system has already checked
these rules. Its validation flags are authoritative.

Analyze these customer records:

{json_data}

STRICT INSTRUCTIONS:

1. Only report issues where the corresponding
   validation flag is True.

2. If balance_invalid is True, report negative
   balance as INVALID. Do not assume it is a debt.

3. If balance_invalid is False, do not report
   a balance issue.

4. Never override Python validation results.

5. Never invent missing or corrected customer values.

6. Suggest verification steps for each invalid field.

7. Do not modify original customer data.

Generate a clear professional report.
"""

# STEP 6: SEND DATA TO LLM

response = ollama.chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

# STEP 7: DISPLAY AI REPORT

print("\n========== AI DATA QUALITY REPORT ==========\n")

print(response["message"]["content"])
