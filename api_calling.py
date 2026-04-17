from google import genai
from dotenv import load_dotenv
import os, io
from gtts import gTTS

# loading the environment variable
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# initializing a client
client = genai.Client(api_key=api_key)


# Note generator
def note_generator(images):

    prompt = """Summarize the picture in note formate at max 200 words,
    and make sure to add necessary markdown to differentiate different sections"""
    
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [images, prompt]
    )

    return response.text

# Audio Transcription
def audio_transcription(text):
    speech = gTTS(text, lang='en', slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer


# Quiz generator
def quiz_generator(images, difficulty):
    prompt = f"Generate 3 quizzes based on the {difficulty}. Make sure to add necessary markdown to differentiate different sections"
    
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [images, prompt]
    )

    return response.text