from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY")
)

def transcribe_audio(audio_file):

    transcription = client.audio.transcriptions.create(
        model="whisper-1",
        file=audio_file
    )

    return transcription.text
    text = transcribe_audio(audio_file)
def generate_speech(text, output_file="feedback.mp3"):

    response = client.audio.speech.create(
        model="whisper-large-v3",
        voice="alloy",
        input=text
    )

    response.stream_to_file(output_file)

    return output_file

