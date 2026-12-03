import json
import re
from pathlib import Path

import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import TreebankWordTokenizer, word_tokenize
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DEFAULT_FAQ_PATH = Path(__file__).parent / "faqs.json"
STEMMER = PorterStemmer()
FALLBACK_TOKENIZER = TreebankWordTokenizer()


def _has_nltk_resource(resource_path: str) -> bool:
    try:
        nltk.data.find(resource_path)
        return True
    except LookupError:
        return False


HAS_PUNKT = _has_nltk_resource("tokenizers/punkt_tab")
STOP_WORDS = (
    set(stopwords.words("english"))
    if _has_nltk_resource("corpora/stopwords")
    else set(ENGLISH_STOP_WORDS)
)


def preprocess_text(text: str) -> str:
    """Clean, tokenize, remove stopwords, and stem text using NLTK."""
    cleaned = re.sub(r"[^a-z0-9\s]", " ", text.lower())
    tokens = (
        word_tokenize(cleaned)
        if HAS_PUNKT
        else FALLBACK_TOKENIZER.tokenize(cleaned)
    )
    filtered = [STEMMER.stem(word) for word in tokens if word not in STOP_WORDS]

    # Keep stemmed tokens if stopword filtering empties very short queries.
    if not filtered:
        filtered = [STEMMER.stem(word) for word in tokens]
    return " ".join(filtered)


class FAQChatbot:
    """Lightweight FAQ chatbot using NLTK preprocessing and TF-IDF cosine similarity."""

    def __init__(self, faq_path: Path = DEFAULT_FAQ_PATH, threshold: float = 0.15) -> None:
        self.threshold = threshold
        with open(faq_path, "r", encoding="utf-8") as file:
            self.faqs = json.load(file)

        # Combine FAQ question and keywords so related phrasing matches reliably.
        corpus = [
            preprocess_text(f"{item['question']} {item.get('keywords', '')}")
            for item in self.faqs
        ]
        self.vectorizer = TfidfVectorizer()
        self.faq_vectors = self.vectorizer.fit_transform(corpus)

    def get_response(self, user_question: str) -> dict:
        """Return the best matching FAQ answer using cosine similarity."""
        query = user_question.strip()
        if not query:
            return {
                "answer": "Please type a question so I can help you.",
                "matched_question": None,
                "confidence": 0.0,
                "matched": False,
            }

        processed_query = preprocess_text(query)
        if not processed_query:
            return {
                "answer": "Please include a few descriptive words about your question.",
                "matched_question": None,
                "confidence": 0.0,
                "matched": False,
            }

        query_vector = self.vectorizer.transform([processed_query])
        similarities = cosine_similarity(query_vector, self.faq_vectors).flatten()

        best_index = int(similarities.argmax())
        best_score = float(similarities[best_index])

        if best_score < self.threshold:
            return {
                "answer": (
                    "Sorry, I could not find an exact match for that. "
                    "Try asking about shipping, returns, order tracking, payments, or warranty."
                ),
                "matched_question": None,
                "confidence": round(best_score, 2),
                "matched": False,
            }

        matched_faq = self.faqs[best_index]
        return {
            "answer": matched_faq["answer"],
            "matched_question": matched_faq["question"],
            "confidence": round(best_score, 2),
            "matched": True,
        }


if __name__ == "__main__":
    bot = FAQChatbot()
    print("TechStore FAQ Chatbot (type 'quit' to exit)")
    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in {"quit", "exit"}:
            print("Bot: Goodbye!")
            break
        result = bot.get_response(user_input)
        print(f"Bot: {result['answer']} (confidence: {result['confidence']})")
