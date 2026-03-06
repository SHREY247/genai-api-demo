import requests
from config import GROQ_API_KEY, GROQ_URL, MODEL_NAME

headers = {
    "Authorization": f"Bearer {GROQ_API_KEY}",
    "Content-Type": "application/json"
}

payload = {
    "model": MODEL_NAME,
    "messages": [
        {
            "role": "user",
            "content": "Explain APIs in simple terms for engineering students."
        }
    ],
    "temperature": 0.7,
    "max_tokens": 200
}

print("Sending request to Groq API...\n")

response = requests.post(GROQ_URL, headers=headers, json=payload)

data = response.json()

print("Full API Response:\n")
print(data)

if response.status_code == 200:
    print("\nModel Response:\n")
    print(data["choices"][0]["message"]["content"])
else:
    print("\nRequest failed with status code:", response.status_code)
