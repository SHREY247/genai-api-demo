# GenAI API Demo

This repository demonstrates how a **Python backend** calls an **AI model** through APIs using the **Groq API** (OpenAI-compatible endpoint).

Built as a clean, minimal teaching resource for classroom demos.

---

## What This Repo Demonstrates

- **API request structure** — how HTTP requests are built and sent
- **JSON payload design** — structuring inputs for AI model endpoints
- **Python backend calling an AI model** — using `requests` to interact with Groq
- **Parsing model responses** — extracting useful data from the API response

---

## Project Structure

```
genai-api-demo/
│
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
│
└── src/
    ├── config.py
    ├── main.py
    └── groq_postman_payload.json
```

---

## Getting Started

### 1. Create and Activate a Virtual Environment

```bash
python3 -m venv venv
```

Activate it:

- **Linux / macOS:**
  ```bash
  source venv/bin/activate
  ```
- **Windows:**
  ```bash
  venv\Scripts\activate
  ```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Setup Environment

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_api_key_here
```

> You can get your API key from [https://console.groq.com](https://console.groq.com)

### 4. Run the Demo

```bash
python src/main.py
```

---

## Tech Stack

- **Python** — backend scripting
- **Groq API** — OpenAI-compatible AI inference endpoint
- **LLaMA 3.1 8B Instant** — the AI model used in this demo
