
from google import genai
import os
from dotenv import load_dotenv
from pathlib import Path

# Load API key
load_dotenv(Path(__file__).parent / ".env")

api_key = os.getenv("GEMINI_API_KEY")

# Connect to Gemini
client = genai.Client(api_key=api_key)

print("Connected to Gemini!")
print("Sending your prompt...\n")

# Generate response
response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Explain Generative AI in simple words with an example."
)

print("Gemini Response:")
print(response.text)
