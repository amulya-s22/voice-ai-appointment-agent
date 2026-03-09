from gtts import gTTS

def text_to_speech(text):

    speech = gTTS(text)

    speech.save("response.mp3")