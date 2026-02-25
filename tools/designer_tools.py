import os
import datetime
from pathlib import Path
from langchain_core.tools import tool

@tool
def create_design_document(content: str, app_name: str):
    """
    Creates a design document in Markdown format within the 'designs/<app_name>' directory.
    The filename will be '<app_name>-requirement-design-<timestamp>.md'.
    Use this tool ONLY when the user has explicitly finalized the software features 
    and confirmed they want the document generated.
    """
    try:
        # Sanitize app_name for directory structure
        safe_app_name = "".join([c if c.isalnum() else "-" for c in app_name]).lower()
        
        # Create the specific project directory inside designs
        project_dir = Path("designs") / safe_app_name
        project_dir.mkdir(parents=True, exist_ok=True)
        
        # Create timestamped filename
        timestamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        filename = f"{safe_app_name}-requirement-design-{timestamp}.md"
        file_path = project_dir / filename
        
        # Write the content
        with open(file_path, "w") as f:
            f.write(content)
            
        return f"SUCCESS: The design document has been created at: {file_path}"
    except Exception as e:
        return f"ERROR: Failed to create design document: {str(e)}"

@tool
def list_projects():
    """
    Lists all available application project folders in the 'designs' directory.
    """
    try:
        designs_dir = Path("designs")
        if not designs_dir.exists():
            return "No designs directory found."
        
        # List only directories (projects)
        projects = [d.name for d in designs_dir.iterdir() if d.is_dir()]
        
        if not projects:
            return "No projects found."
        
        return "\n".join(projects)
    except Exception as e:
        return f"ERROR: Failed to list projects: {str(e)}"
