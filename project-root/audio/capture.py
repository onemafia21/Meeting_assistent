import speech_recognition as sr

# 🔹 Old function (KEEP for compatibility / live mode)
def capture_audio():
    r = sr.Recognizer()
    mic = sr.Microphone()

    with mic as source:
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source)

    return audio


# 🔹 New function (Full meeting mode)
def capture_full_meeting():
    r = sr.Recognizer()
    mic = sr.Microphone()

    print("🎤 Recording meeting... Press Ctrl+C to stop")
    audio_chunks = []

    with mic as source:
        r.adjust_for_ambient_noise(source, duration=0.5)

        try:
            while True:
                audio = r.listen(source)
                audio_chunks.append(audio)
        except KeyboardInterrupt:
            print("🛑 Meeting recording stopped")

    return audio_chunks
