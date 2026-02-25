from pathlib import Path
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from tools.designer_tools import create_design_document, list_projects

def get_architect_executor(api_key):
    # Load the constant prompt
    prompt_path = Path("prompts/architect.txt")
    with open(prompt_path, "r") as f:
        system_instructions = f.read()

    # Initialize LLM
    llm = ChatOpenAI(model="gpt-4o-mini", api_key=api_key, temperature=0.7)
    
    # Define Tools
    tools = [create_design_document, list_projects]
    
    # Create the Agent
    return create_agent(llm, tools, system_prompt=system_instructions)
