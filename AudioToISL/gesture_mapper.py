from pathlib import Path

ASSETS_DIR = Path(__file__).parent / "assets"
GESTURES_DIR = ASSETS_DIR / "gestures"
ALPHABET_DIR = ASSETS_DIR / "alphabet"

def get_gesture(word: str):
    """
    Returns a file path (str) to the gesture GIF for the word if it exists, else None.
    """
    if not word:
        return None
    path = GESTURES_DIR / f"{word.lower()}.gif"
    return str(path) if path.exists() else None

def spell_word(word: str):
    """
    Returns a list of file paths (str) for letter GIFs to spell the given word.
    """
    if not word:
        return []
    paths = []
    for ch in word.lower():
        if ch.isalpha():
            p = ALPHABET_DIR / f"{ch}.gif"
            if p.exists():
                paths.append(str(p))
    return paths
