import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

class Config:
    HF_TOKEN = os.getenv("HF_TOKEN")
    LLM_MODEL = os.getenv("LLM_MODEL", "meta-llama/Meta-Llama-3-8B-Instruct")
    # Cast temperature to float, default to 0.1 for analytical, structured output
    LLM_TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", 0.1))
    PROMPT_DIR = "prompts"