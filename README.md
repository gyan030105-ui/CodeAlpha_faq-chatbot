# Shop FAQ Assistant

A lightweight FAQ chatbot for a sample online store. It uses natural-language preprocessing, TF-IDF text vectors, and cosine similarity to match a customer's question to the closest FAQ.

The app is built with Streamlit and runs locally as a chat interface. It requires no API key or external AI service.

## Features

- Conversational Streamlit chat interface
- Retrieval-based FAQ matching
- Lowercase, punctuation, stop-word, and lemma normalization
- Confidence score for matched answers
- Clear-conversation control
- Friendly fallback response for unmatched questions
- Easy FAQ customization through a JSON file

## Technology stack

| Component | Technology |
| --- | --- |
| User interface | Streamlit |
| Text matching | scikit-learn TF-IDF and cosine similarity |
| Text preprocessing | NLTK |
| FAQ storage | JSON |
| Language | Python 3.10+ |

## Project structure

```text
CodeAlpha_faq_chatbot/
├── app.py                  # Streamlit application entry point
├── requirements.txt        # Python dependencies
├── README.md
├── data/
│   └── faqs.json           # FAQ questions and answers
└── faq_bot/
    ├── __init__.py
    ├── matcher.py          # FAQ loading and similarity matching
    └── preprocessing.py    # Text normalization
```

## Prerequisites

- Python 3.10 or newer
- `pip`
- Internet access for the initial package and NLTK downloads

## Installation

### Windows (PowerShell)

```powershell
git clone https://github.com/gyan030105-ui/CodeAlpha_faq-chatbot.git
cd CodeAlpha_faq-chatbot

python -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m nltk.downloader stopwords wordnet omw-1.4
```

If PowerShell prevents virtual-environment activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate `.venv` again.

### macOS or Linux

```bash
git clone https://github.com/gyan030105-ui/CodeAlpha_faq-chatbot.git
cd CodeAlpha_faq-chatbot

python3 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m nltk.downloader stopwords wordnet omw-1.4
```

## Run the app

From the project directory with the virtual environment activated:

```bash
streamlit run app.py
```

Open the local address printed in the terminal, typically:

```text
http://localhost:8501
```

Use the chat input to ask about orders, shipping, returns, payments, refunds, or account access.

## How it works

1. FAQ questions are loaded from `data/faqs.json`.
2. NLTK normalizes the FAQ questions and each user query:
   - converts text to lowercase
   - keeps alphabetic words
   - removes English stop words
   - lemmatizes remaining words
3. The normalized questions are converted into TF-IDF vectors.
4. The user query is transformed with the same vectorizer.
5. Cosine similarity identifies the closest FAQ.
6. An answer is shown only when the similarity score meets the configured threshold.

The default threshold is `0.25`, defined by `DEFAULT_THRESHOLD` in `faq_bot/matcher.py`. Lowering it makes fallback responses less likely, while raising it makes the chatbot more selective.

## Customize the FAQs

Edit `data/faqs.json`. Each entry must contain a `question` and an `answer` string:

```json
{
  "faqs": [
    {
      "question": "How can I track my order?",
      "answer": "Open Your Account > Orders, select the order, and choose Track package."
    }
  ]
}
```

Restart the Streamlit app after changing this file. The app rebuilds its TF-IDF vectors on startup.

Before deployment, replace the sample:

- store details
- support email
- shipping policy
- return policy
- payment options
- international shipping rules

## Troubleshooting

### NLTK data is missing

Run:

```bash
python -m nltk.downloader stopwords wordnet omw-1.4
```

Make sure the command is run in the same Python environment used to start Streamlit.

### Streamlit cannot find the app module

Run `streamlit run app.py` from the repository root and confirm the virtual environment is activated.

### PowerShell rejects `.venv` activation

Allow activation only for the current PowerShell process:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## Limitations

This project is a local FAQ retrieval demo. It does not use a large language model, maintain a database, call external support APIs, or perform real order, account, payment, or refund actions.
