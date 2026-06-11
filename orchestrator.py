import os
from huggingface_hub import InferenceClient
from config import Config

class OrchestratorAgent:
    def __init__(self):
        # Initialize the free Hugging Face Inference API client
        self.client = InferenceClient(
            model=Config.LLM_MODEL,
            token=Config.HF_TOKEN
        )

    def load_prompt(self, version: str) -> str:
        """Loads a specific prompt version from the prompts folder."""
        prompt_path = os.path.join(Config.PROMPT_DIR, f"{version}.txt")
        try:
            with open(prompt_path, "r", encoding="utf-8") as f:
                return f.read()
        except FileNotFoundError:
            return "You are a helpful assistant." # Fallback if file is missing

    def analyze_query(self, user_query: str, prompt_version: str) -> str:
        """Passes the query and the selected system prompt to the LLM."""
        system_prompt = self.load_prompt(prompt_version)
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_query}
        ]
        
        # Call the Hugging Face API
        response = self.client.chat_completion(
            messages=messages,
            temperature=Config.LLM_TEMPERATURE,
            max_tokens=1000
        )
        return response.choices[0].message.content