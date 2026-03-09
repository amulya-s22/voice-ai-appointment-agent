import whisper

model = whisper.load_model("base")

def convert_speech(audio_file):

    result = model.transcribe(audio_file)

    text = result["text"]

    return text