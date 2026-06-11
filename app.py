import streamlit as st
import os
from orchestrator import OrchestratorAgent
from config import Config

# Initialize the agent once to save resources
@st.cache_resource
def get_agent():
    return OrchestratorAgent()

agent = get_agent()

st.title("Orchestrator Agent - Intent Analysis and Subgoal Decomposition")
st.write("Analyzes intent, subgoals, and parameters for downstream execution.")

# Dynamically list available prompt versions from the prompts folder
if not os.path.exists(Config.PROMPT_DIR):
    os.makedirs(Config.PROMPT_DIR)
    
prompt_files = [f.split(".")[0] for f in os.listdir(Config.PROMPT_DIR) if f.endswith(".txt")]

if not prompt_files:
    st.warning("No prompt files found. Please add a 'v1.txt' to the 'prompts' folder.")
    prompt_version = "default"
else:
    # Dropdown to select different prompt versions
    prompt_version = st.selectbox("Select Prompt Version", prompt_files)

# User input area
user_input = st.text_area(
    "Enter user query:", 
    "Book a flight to Paris for tomorrow and check the weather."
)

if st.button("Analyze Intent"):
    if not Config.HF_TOKEN:
        st.error("Hugging Face API key missing. Please add HF_TOKEN to your .env file.")
    else:
        with st.spinner("Analyzing..."):
            result = agent.analyze_query(user_input, prompt_version)
            
            st.markdown("### Orchestrator Output:")
            # If the output looks like JSON, render it nicely in Streamlit
            if "{" in result and "}" in result:
                st.json(result) 
            else:
                st.write(result)