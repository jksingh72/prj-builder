from pathlib import Path
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from tools.builder_tools import (
    list_available_projects, 
    get_project_status,
    get_latest_design_for_project, 
    write_source_code, 
    initialize_isolated_environment,
    list_workspace_files,
    read_workspace_file
)

def get_builder_executor(api_key):
    # Load the constant prompt
    prompt_path = Path("prompts/builder.txt")
    with open(prompt_path, "r") as f:
        system_instructions = f.read()

    # Initialize LLM
    llm = ChatOpenAI(model="gpt-4o-mini", api_key=api_key, temperature=0.7)
    
    # Define Tools
    tools = [
        list_available_projects, 
        get_project_status,
        get_latest_design_for_project, 
        write_source_code, 
        initialize_isolated_environment,
        list_workspace_files,
        read_workspace_file
    ]
    
    # Create the Agent
    return create_agent(llm, tools, system_prompt=system_instructions)
