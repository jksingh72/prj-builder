import os
import gradio as gr
from pathlib import Path
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# Import specialized agents
from agents.architect import get_architect_executor
from agents.builder import get_builder_executor

# Load environment variables
load_dotenv()

# Check for API Key
api_key = os.getenv("OPENAI_API_KEY")
if not api_key or api_key == "your_openai_api_key_here":
    print("Warning: OPENAI_API_KEY not found or using placeholder. Please update your .env file.")

# Initialize the Executors
architect_executor = get_architect_executor(api_key)
builder_executor = get_builder_executor(api_key)

def get_available_projects():
    designs_dir = Path("designs")
    if not designs_dir.exists():
        return []
    return [d.name for d in designs_dir.iterdir() if d.is_dir()]

def get_project_details(app_name):
    if not app_name:
        return "**Select a project**", "Please select a project from the list above to view the design requirements."
    
    # Check status
    created_dir = Path("App-created")
    if not created_dir.exists():
        created_dir.mkdir(parents=True, exist_ok=True)
        
    workspaces = [d.name for d in created_dir.iterdir() if d.is_dir() and d.name.endswith(f"-{app_name}")]
    
    status_msg = f"**Status:** {'🔴 FRESH BUILD' if not workspaces else '🟢 EXISTING (' + workspaces[0] + ')'}"
    
    # Get design
    design_dir = Path("designs") / app_name
    files = list(design_dir.glob("*.md"))
    if not files:
        return status_msg, "### Design Document\nNo design document found for this project."
    
    latest_file = max(files, key=os.path.getmtime)
    with open(latest_file, "r") as f:
        design_content = f.read()
    
    return status_msg, f"### Latest Design: {latest_file.name}\n\n{design_content}"

def predict(message, history, mode, project_name):
    """
    Orchestrator function that routes messages to the appropriate agent.
    """
    # Convert Gradio history format to LangChain message format
    messages = []
    for msg in history:
        if isinstance(msg, dict):
             role = msg.get('role')
             content = msg.get('content')
        else:
             # Handle legacy list format if necessary
             role, content = msg
             
        if role == 'user':
            messages.append(HumanMessage(content=content))
        elif role == 'assistant':
            messages.append(AIMessage(content=content))
    
    # Context Injection based on selection
    if mode == "Build Mode" and project_name:
        message = f"[CONTEXT: Build Task for Project '{project_name}']\n{message}"
    
    # Add current user message
    messages.append(HumanMessage(content=message))
    
    try:
        # Explicit Phase Routing based on UI Selection
        if mode == "Build Mode":
            active_executor = builder_executor
            agent_type = "Builder"
        else:
            active_executor = architect_executor
            agent_type = "Architect"
            
        # Invoke the active agent
        result = active_executor.invoke({"messages": messages})
        last_message = result["messages"][-1]
        
        return last_message.content
    except Exception as e:
        return f"System Error ({agent_type}): {str(e)}"

# Custom CSS for a premium look
custom_css = """
footer {visibility: hidden}
.gradio-container {
    background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    font-family: 'Inter', sans-serif;
}
.design-box {
    background: rgba(255, 255, 255, 0.9);
    border-radius: 10px;
    padding: 15px;
    height: 500px;
    overflow-y: auto;
    border: 1px solid #ddd;
    box-shadow: 0 4px 6px rgba(0,0,0,0.05);
}
.sidebar {
    background: rgba(255, 255, 255, 0.8);
    border-radius: 10px;
    padding: 15px;
    margin-bottom: 10px;
}
"""

# Build the Gradio Interface
with gr.Blocks() as demo:
    gr.Markdown("# 🚀 Multi-Agent AI Software Factory")
    
    with gr.Row():
        with gr.Column(scale=1):
            mode_selector = gr.Radio(
                choices=["Requirement Mode", "Build Mode"],
                value="Requirement Mode",
                label="Step 1: Select Operation Mode",
                info="Requirement: Talk to the Architect | Build: Talk to the Developer"
            )
        
        with gr.Column(scale=2, visible=False) as build_controls:
            project_dropdown = gr.Dropdown(
                choices=get_available_projects(),
                label="Step 2: Select Application Project",
                interactive=True
            )
            project_status = gr.Markdown("**Status:** Awaiting Selection")

    with gr.Row():
        # LEFT SIDE: Design View
        with gr.Column(scale=1, visible=False) as design_sidebar:
            with gr.Group(elem_classes=["design-box"]):
                design_view = gr.Markdown("### Design Blueprint\nSelect a project to view requirements.")
        
        # RIGHT SIDE: Chat Interface
        with gr.Column(scale=1):
            chatbot = gr.Chatbot(height=500)
            with gr.Row():
                msg_input = gr.Textbox(placeholder="Enter your instructions here...", scale=9)
                submit_btn = gr.Button("Send", scale=1)

    # State management functions
    def on_mode_change(mode):
        if mode == "Build Mode":
            # Refresh projects when switching to build
            projects = get_available_projects()
            return (
                gr.update(visible=True), 
                gr.update(visible=True), 
                gr.update(choices=projects)
            )
        return gr.update(visible=False), gr.update(visible=False), gr.update()

    def on_project_select(app_name):
        status, design = get_project_details(app_name)
        return status, design

    def respond(message, chat_history, mode, project_name):
        bot_message = predict(message, chat_history, mode, project_name)
        chat_history.append({"role": "user", "content": message})
        chat_history.append({"role": "assistant", "content": bot_message})
        return "", chat_history

    # Event Wiring
    mode_selector.change(
        on_mode_change, 
        inputs=[mode_selector], 
        outputs=[build_controls, design_sidebar, project_dropdown]
    )
    
    project_dropdown.change(
        on_project_select,
        inputs=[project_dropdown],
        outputs=[project_status, design_view]
    )

    submit_btn.click(
        respond, 
        inputs=[msg_input, chatbot, mode_selector, project_dropdown], 
        outputs=[msg_input, chatbot]
    )
    msg_input.submit(
        respond, 
        inputs=[msg_input, chatbot, mode_selector, project_dropdown], 
        outputs=[msg_input, chatbot]
    )

if __name__ == "__main__":
    demo.launch(css=custom_css, theme="soft")
