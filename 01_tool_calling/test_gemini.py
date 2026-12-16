
import os

from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model_name = os.getenv("GEMINI_MODEL")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing.")

# Initialize the client
client = genai.Client(api_key=api_key)

# Send a request to the model
response = client.models.generate_content(
    model=model_name,
    contents="Explain what an AI agent is in one sentence."
)

print(response.text)