from nltk.tokenize import word_tokenize
import nltk

# Ensure punkt and punkt_tab are installed
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    print("🔽 Downloading punkt...")
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    print("🔽 Downloading punkt_tab...")
    nltk.download('punkt_tab', quiet=True)

def clean_text(text: str):
    """
    Tokenize and normalize text.
    Keeps only alphabetic tokens and lowercases them.
    Returns a list of words.
    """
    if not text:
        return []
    try:
        tokens = word_tokenize(text)
    except Exception as e:
        print(f"❌ Tokenization failed: {e}")
        return []

    words = [tok.lower() for tok in tokens if tok.isalpha()]
    return words