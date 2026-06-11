# Orchestrator Agent

A lightweight, secure, and highly modular Orchestrator Agent built with Python and Streamlit. 

This agent focuses purely on **cognitive breakdown**. It does not execute tools itself; instead, it analyzes a user's query and outputs a structured JSON payload containing the intent, goals, subgoals, parameters, and suggested function calls. This output is designed to be parsed and executed by downstream agents.

## Features
* **Cognitive Separation:** Separates the "thinking" (orchestration) from the "doing" (execution).
* **Secure by Design:** Uses `python-dotenv` to ensure API keys and configurations are never hardcoded or pushed to version control.
* **Prompt Versioning:** Dynamically loads prompt templates from a `prompts/` directory, allowing for seamless A/B testing of system prompts directly in the UI.
* **Blazing Fast Setup:** Powered by `uv` for near-instant dependency management and isolated virtual environments.
* **100% Free LLM Integration:** Uses the `huggingface_hub` Inference API to communicate with powerful open-source models (e.g., Llama 3, Mistral) without needing heavy frameworks.

---

