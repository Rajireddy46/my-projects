from speech_input import recognize_speech
from nlp_processor import clean_text
from gesture_mapper import get_gesture, spell_word
from display_gui import show_gesture, show_spelled_word

def run_once():
    """
    Runs one capture → process → display cycle.
    """
    text = recognize_speech()
    if not text:
        return

    words = clean_text(text)
    if not words:
        print("ℹ️ Nothing to display after cleaning.")
        return

    for word in words:
        gesture = get_gesture(word)
        if gesture:
            print(f"🖼️ Showing gesture for: {word}")
            show_gesture(gesture)
        else:
            print(f"🔤 Spelling word (gesture not found): {word}")
            spell_paths = spell_word(word)
            if not spell_paths:
                print(f"⚠️ No alphabet images found to spell '{word}'. Skipping.")
                continue
            show_spelled_word(spell_paths)

def run_translator():
    """
    Continuous loop until Ctrl+C. Each iteration records one utterance and displays it.
    """
    print("✅ Audio → ISL Translator (press Ctrl+C to exit)\n")
    try:
        while True:
            run_once()
    except KeyboardInterrupt:
        print("\n👋 Exiting. Bye!")

if __name__ == "__main__":
    run_translator()