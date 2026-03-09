from services.speech_to_text import convert_speech

text = convert_speech("voice.wav")

print(text)