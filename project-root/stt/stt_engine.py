def speech_to_text(recognizer, audio):
    try:
        return recognizer.recognize_google(audio)
    except Exception as e:
        print("Speech recognition error:", e)
        return ""

def meeting_speech_to_text(recognizer, audio_chunks):
    full_text = []

    for audio in audio_chunks:
        try:
            text = recognizer.recognize_google(audio)
            full_text.append(text)
        except:
            continue

    return " ".join(full_text)
