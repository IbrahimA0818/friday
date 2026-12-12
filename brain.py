from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL = "gemini-3.5-flash-lite"
client = genai.Client()

def ask(text):
    response = client.models.generate_content(
        model=MODEL,
        contents=text,
    )
    return response.text