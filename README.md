# Shop FAQ Assistant

A small retrieval-based FAQ chatbot for a sample e-commerce store. It uses NLTK to normalize text, scikit-learn TF-IDF vectors and cosine similarity to select a response, and Streamlit for the chat UI.

## Project structure

```text
faq_chatbot/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   └── faqs.json
└── faq_bot/
    ├── __init__.py
    ├── matcher.py
    └── preprocessing.py
```

## Run locally (Windows PowerShell)

1. Install Python 3.10 or newer and open a terminal in this folder.
2. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal, then activate again.
3. Install dependencies and the NLTK language data used by the preprocessing pipeline:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   python -m nltk.downloader stopwords wordnet omw-1.4
   ```
4. Start Streamlit:

   ```powershell
   streamlit run app.py
   ```
5. Open the local URL printed in the terminal (normally `http://localhost:8501`).

## How matching works

FAQ questions are normalized and vectorized when the matcher loads. Each query is normalized by the same pipeline, transformed to TF-IDF, then compared with the FAQ vectors using cosine similarity. The top answer is returned at a score of 0.25 or higher; lower scores receive a polite fallback. Adjust `DEFAULT_THRESHOLD` in `faq_bot/matcher.py` to tune the cutoff.

## Customize

Edit `data/faqs.json` and add entries with `question` and `answer` string fields. Restart the app to rebuild its in-memory vectors. Update the email, shipping terms, and policy text to match your own business before deployment.
