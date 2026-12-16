# 💱 Currency-Conversion-Tool

An LLM tool-calling demo: **Google Gemini** decides which tools to call, fetches a live exchange rate, and converts an amount, all from a plain-English request. Built with **LangChain**.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-tool_calling-2E8B57)
![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4?logo=google&logoColor=white)
![Status](https://img.shields.io/badge/status-learning_project-orange)

> **Status:** A learning project that runs locally from the command line. It is not deployed. I built it to learn how LLM tool calling works, especially chaining two tools where the second one depends on the first.

---

## ✨ What It Does

You give the model a request such as:

> *"Use the available tools to find the current USD to INR conversion factor, then convert 10 USD to INR."*

The model then works through it in steps:

1. It calls `get_conversion_factor` to fetch the live USD → INR rate.
2. It calls `convert` with the amount to calculate the result.
3. It writes the final answer in natural language.

---

## 🧠 How It Works

```mermaid
sequenceDiagram
    participant U as You
    participant L as Gemini (with tools)
    participant R as ExchangeRate API
    U->>L: Find USD→INR rate and convert 10 USD
    L->>R: get_conversion_factor("USD", "INR")
    R-->>L: conversion_rate
    L->>L: convert(10, conversion_rate)
    L-->>U: Final answer
```

### The two tools

| Tool | Purpose |
|---|---|
| `get_conversion_factor(base_currency, target_currency)` | Calls the ExchangeRate-API pair endpoint and returns the live conversion rate |
| `convert(base_currency_value, conversion_rate)` | Multiplies the amount by the rate |

### Key concept: `InjectedToolArg`

The model should never guess an exchange rate. `conversion_rate` is marked with `InjectedToolArg`, so it is hidden from the model's tool schema. The code fills it in from the real API result of the first tool. This keeps the rate trustworthy and shows how to pass data between tool calls safely.

---

## 🛠️ Tech Stack

- **Language:** Python
- **Framework:** LangChain (`@tool`, `bind_tools`, `InjectedToolArg`)
- **LLM:** Google Gemini through `langchain-google-genai`
- **Data:** [ExchangeRate-API](https://www.exchangerate-api.com/)

---

## 📂 Project Structure

```text
Currency-Conversion-Tool/
├── currency.py         # Tools, model binding and the tool-calling flow
├── requirements.txt    # Python dependencies
├── .env.example        # Template for API keys
└── .gitignore
```

---

## ⚙️ Getting Started

### Prerequisites

- Python 3.10 or newer
- A [Google AI Studio API key](https://aistudio.google.com/app/apikey)
- A free [ExchangeRate-API key](https://www.exchangerate-api.com/)

### 1. Clone and install

```bash
git clone https://github.com/mohit9618/Currency-Conversion-Tool.git
cd Currency-Conversion-Tool

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

### 2. Add your API keys

```bash
cp .env.example .env
```

```env
GOOGLE_API_KEY=your_google_key
EXCHANGERATE_API_KEY=your_exchangerate_key
```

> 🔒 Never commit `.env` or paste API keys into the code.

### 3. Run it

```bash
python currency.py
```

Expected result: the model prints the current USD to INR rate and the value of 10 USD in INR.

### 4. Try your own request

In `currency.py`, edit the message in this line:

```python
messages = [HumanMessage("Use the available tools to find the current USD to INR conversion factor, then convert 10 USD to INR.")]
```

For example, ask for EUR to GBP or a different amount.

---

## ⚠️ Known Limitations

- The request is written in the script, so you edit the file to ask something new.
- The amount must be a whole number (`int`).
- It expects the model to call both tools. If it answers without calling them, the script will fail.
- Basic error handling only: an invalid currency code or an API error is not handled gracefully.
- Command line only, with no UI.

---

## 🗺️ Roadmap

- [ ] Accept the request from the command line or an input prompt
- [ ] Allow decimal amounts
- [ ] Handle invalid currency codes and API errors
- [ ] Wrap the flow in a LangGraph agent loop instead of manual steps
- [ ] Add a Streamlit interface

---

## 📚 What I Learned

- Defining tools with the `@tool` decorator and binding them to an LLM.
- Reading `tool_calls` from the model and running the matching Python function.
- Passing results back to the model as tool messages.
- Chaining dependent tools safely with `InjectedToolArg`.
- Fetching live data from a REST API inside an LLM workflow.

---

## 👨‍💻 Author

**Mohit Jangid** · [GitHub](https://github.com/mohit9618) · [LinkedIn](https://www.linkedin.com/in/mohit-jangid0815/)

⭐ If this helped you understand tool calling, consider giving the repo a star.
