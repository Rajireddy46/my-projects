import speech_recognition as sr

def recognize_speech():
    """
    Always use the microphone at index 14, listen once and return the recognized text (or empty string).
    Handles mic errors, timeouts, and recognition errors.
    """
    recognizer = sr.Recognizer()
    mic_index = 14 # fixed working mic index

    try:
        mic_names = sr.Microphone.list_microphone_names()
        if mic_index >= len(mic_names):
            print(f"❌ Invalid mic index {mic_index}, only found {len(mic_names)} devices.")
            return ""
        print(f"✅ Using microphone: [{mic_index}] {mic_names[mic_index]}")
    except Exception as e:
        print(f"❌ Could not list microphones: {e}")
        return ""

    try:
        with sr.Microphone(device_index=mic_index) as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.8)
            print("🎤 Speak now (you have ~10 seconds)...")
            try:
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
            except sr.WaitTimeoutError:
                print("⚠ Timeout: No speech detected.")
                return ""
    except Exception as e:
        print(f"❌ Error while recording from microphone: {e}")
        return ""

    try:
        text = recognizer.recognize_google(audio)
        print(f"📝 Recognized: {text}")
        return text
    except sr.UnknownValueError:
        print("❌ Could not understand the audio")
        return ""
    except sr.RequestError as e:
        print(f"❌ API request error (network or service issue): {e}")
        return ""
    except Exception as e:
        print(f"❌ Unexpected recognition error: {e}")
        return ""