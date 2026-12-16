import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from mcp import StdioServerParameters


ROOT_DIR = Path(__file__).resolve().parent.parent

load_dotenv(ROOT_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL")

MAX_ITERATIONS = 5

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing.")

if not MODEL:
    raise ValueError("GEMINI_MODEL is missing.")


client = genai.Client(api_key=API_KEY)


SERVER_PATH = ROOT_DIR / "02_mcp" / "server.py"

server_params = StdioServerParameters(
    command=sys.executable,
    args=[str(SERVER_PATH)]
)