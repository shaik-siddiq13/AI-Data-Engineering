
# CUSTOMER DATA QUALITY CHECKER

# Step 1: Input Customer Records

customers = [
    {
        "customer_id": 101,
        "customer_name": "Rahul",
        "customer_age": 25,
        "customer_balance": 1500.75
    },
    {
        "customer_id": 102,
        "customer_name": "Priya",
        "customer_age": 28,
        "customer_balance": 2500.00
    },
    {
        "customer_id": 103,
        "customer_name": "Kiran",
        "customer_age": -5,
        "customer_balance": 3500.50
    },
    {
        "customer_id": 104,
        "customer_name": "",
        "customer_age": 30,
        "customer_balance": 2000.00
    },
    {
        "customer_id": 105,
        "customer_name": "Anil",
        "customer_age": 35,
        "customer_balance": -500.00
    },
    {
        "customer_id": 101,
        "customer_name": "Rahul",
        "customer_age": 25,
        "customer_balance": 1500.75
    }
]

# Step 2: Create empty collections

valid_records = []
invalid_records = []
seen_customer_ids = set()

# Step 3: Process customer records

for customer in customers:

    error_reasons = []

    customer_id = customer["customer_id"]

    # Check duplicate customer ID

    if customer_id in seen_customer_ids:

        error_reasons.append("Duplicate Customer ID")

    else:

        seen_customer_ids.add(customer_id)

    # Validate customer name

    if customer["customer_name"] is None or customer["customer_name"] == "":

        error_reasons.append("Customer name is missing")

    # Validate customer age

    if customer["customer_age"] is None or customer["customer_age"] <= 0:

        error_reasons.append("Invalid customer age")

    # Validate customer balance

    if customer["customer_balance"] is None or customer["customer_balance"] < 0:

        error_reasons.append("Invalid customer balance")

    # Separate valid and invalid records

    if len(error_reasons) == 0:

        valid_records.append(customer)

    else:

        invalid_records.append({
            "customer": customer,
            "errors": error_reasons
        })

# Step 4: Display valid records

print("\nVALID CUSTOMER RECORDS")
print("----------------------")

for customer in valid_records:

    print(customer)

# Step 5: Display invalid records with reasons

print("\nINVALID CUSTOMER RECORDS")
print("------------------------")

for record in invalid_records:

    print("Customer ID:", record["customer"]["customer_id"])
    print("Customer Name:", record["customer"]["customer_name"])
    print("Reasons:", record["errors"])
    print("------------------------")

# Step 6: Final report

print("\nFINAL DATA QUALITY REPORT")
print("-------------------------")

print("Total Records:", len(customers))
print("Valid Records:", len(valid_records))
print("Invalid Records:", len(invalid_records))
