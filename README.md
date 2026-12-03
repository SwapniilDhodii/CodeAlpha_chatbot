# CodeAlpha FAQ Chatbot

A lightweight NLP FAQ chatbot built with Python, NLTK, Scikit-learn, FastAPI, and Streamlit.

## Project Structure

- `faqs.json` — Collected FAQ questions, keywords, and answers.
- `chatbot.py` — NLTK text preprocessing and TF-IDF cosine similarity matcher (also runs in CLI).
- `app.py` — Lightweight FastAPI backend serving the chat endpoint and UI.
- `streamlit_app.py` — Streamlit chat app for local use and Streamlit Community Cloud.
- `static/index.html` — Simple, responsive chat interface.
- `requirements.txt` — Python dependencies.

## How It Works (Easy Explanation)

1. **Collect FAQs**: Store questions, helpful keywords, and answers in `faqs.json`.
2. **Preprocess Text (NLTK)**: Lowercase text, remove punctuation, tokenize words, remove stopwords, and stem words (`PorterStemmer`) so variations like *"shipping"* and *"ships"* match.
3. **Similarity Matching**: Convert FAQs and the user's question into TF-IDF vectors, then calculate **Cosine Similarity** to find the closest FAQ.
4. **Display Answer**: Return the best-matching answer in the chat UI (or a fallback message if no close match is found).

## How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the Streamlit chat app:
   ```bash
   streamlit run streamlit_app.py
   ```
   Streamlit prints a local URL to open in your browser.

3. Or run the FastAPI web chat UI:
   ```bash
   python app.py
   ```
   Open `http://127.0.0.1:8000` in your browser.

4. Or run directly in the terminal (CLI mode):
   ```bash
   python chatbot.py
   ```

## Deploy on Streamlit Community Cloud

1. Push this project to GitHub.
2. Sign in at [Streamlit Community Cloud](https://share.streamlit.io/) and select **Create app**.
3. Choose this repository, the `main` branch, and `streamlit_app.py` as the app file.
4. Select **Deploy**. Community Cloud installs the packages from `requirements.txt`.
