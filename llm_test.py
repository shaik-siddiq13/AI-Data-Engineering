
import ollama

prompt = """
You are an AI Data Quality Assistant.

Analyze this customer record:

Customer ID: 103
Customer Name: Ravi
Age: -5
Balance: 3000

Validation result:
Age is invalid because it is negative.

Your tasks:
1. Explain the data quality issue.
2. Explain why it is invalid.
3. Suggest how to investigate and correct it.
4. Do not invent the correct age.
5. Do not modify the original record.

Use simple professional language.
"""

response = ollama.chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

print("\nAI DATA QUALITY ANALYSIS:\n")
print(response["message"]["content"])
