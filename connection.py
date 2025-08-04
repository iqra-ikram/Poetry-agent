# connection.py

from dotenv import load_dotenv
import os
from openai import AsyncOpenAI
from openai._models import OpenAIChatCompletionsModel
from openai._utils._run_config import RunConfig

# Load environment variables from .env file
load_dotenv()

# Load Gemini API Key from .env
gemini_api_key = os.getenv("GEMINI_API_KEY")

# Check if the API key is present
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY is not set. Please ensure it is defined in your .env file.")

# Create external OpenAI-compatible client for Gemini
external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

# Define model to use (Gemini)
model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",  # You can change to gemini-1.5-pro etc.
    openai_client=external_client,
)

# Define run configuration (No tracing needed!)
config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_enabled=False  # ✅ Disable tracing
)
