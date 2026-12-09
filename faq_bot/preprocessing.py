"""Text normalization helpers for the FAQ matcher."""
import re
import string

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Match words while excluding punctuation. Apostrophes and hyphens split words.
TOKEN_PATTERN = re.compile(r"[a-zA-Z]+")
LEMMATIZER = WordNetLemmatizer()


def preprocess(text: str) -> str:
    """Lowercase, remove punctuation/stopwords, and lemmatize English text."""
    tokens = TOKEN_PATTERN.findall(text.lower())
    ignored = set(stopwords.words("english"))
    # Basic inflection handling makes common user queries match FAQ wording.
    return " ".join(
        LEMMATIZER.lemmatize(token)
        for token in tokens
        if token not in ignored and token not in string.punctuation
    )
