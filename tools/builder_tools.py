import os
import json
from pathlib import Path
from langchain_core.tools import tool

@tool
def list_available_projects():
    """
    Lists all available application projects from the 'designs/' directory.
    These are the project names the user can choose to build.
    """
    try:
        designs_dir = Path("designs")
        if not designs_dir.exists():
            return "ERROR: No designs directory found."
        
        projects = [d.name for d in designs_dir.iterdir() if d.is_dir()]
        if not projects:
            return "No projects found in the designs directory."
            
        return "AVAILABLE PROJECTS:\n" + "\n".join(projects)
    except Exception as e:
        return f"ERROR: Failed to list projects: {str(e)}"

@tool
def get_project_status(project_name: str):
    """
    Checks the status of a project. Returns the latest design details and 
    whether a build workspace already exists in 'App-created/'.
    """
    try:
        designs_dir = Path("designs") / project_name
        if not designs_dir.exists():
            return f"ERROR: Project '{project_name}' not found in designs/."
            
        # Get latest design
        files = list(designs_dir.glob("*.md"))
        latest_design_file = max(files, key=os.path.getmtime) if files else None
        
        # Check for existing workspace
        created_dir = Path("App-created")
        if not created_dir.exists():
            created_dir.mkdir(parents=True, exist_ok=True)
            
        workspaces = [d.name for d in created_dir.iterdir() if d.is_dir() and d.name.endswith(f"-{project_name}")]
        
        status = "FRESH" if not workspaces else "EXISTING"
        workspace_folder = workspaces[0] if workspaces else None
        
        result = {
            "project_name": project_name,
            "status": status,
            "latest_design_file": latest_design_file.name if latest_design_file else "None",
            "workspace_folder": workspace_folder
        }
        
        return json.dumps(result, indent=2)
    except Exception as e:
        return f"ERROR: Failed to get project status: {str(e)}"

@tool
def get_latest_design_for_project(project_name: str):
    """
    Fetches the latest (most recent) cumulative design document for a specific project.
    Use this to show the user an outline before starting the build.
    """
    try:
        project_dir = Path("designs") / project_name
        if not project_dir.exists():
            return f"ERROR: Project directory '{project_name}' not found."
            
        files = list(project_dir.glob("*.md"))
        if not files:
            return f"ERROR: No design documents found for project '{project_name}'."
            
        # Get the most recently modified file
        latest_file = max(files, key=os.path.getmtime)
        
        with open(latest_file, "r") as f:
            content = f.read()
            
        return f"LATEST DESIGN FOR {project_name} ({latest_file.name}):\n\n{content}"
    except Exception as e:
        return f"ERROR: Failed to read latest design: {str(e)}"

@tool
def write_source_code(content: str, filename: str, workspace_name: str, sub_dir: str = ""):
    """
    Writes source code to a file in an isolated workspace within 'App-created/'.
    'workspace_name' should follow the pattern 'app-YYYYMMDD-name'.
    'sub_dir' can be used to organize code into subfolders (e.g., 'src/ui', 'api').
    """
    try:
        base_path = Path("App-created") / workspace_name
        target_dir = base_path / sub_dir
        target_dir.mkdir(parents=True, exist_ok=True)
        
        file_path = target_dir / filename
        
        with open(file_path, "w") as f:
            f.write(content)
            
        return f"SUCCESS: File created at {file_path}"
    except Exception as e:
        return f"ERROR: Failed to write code: {str(e)}"

@tool
def initialize_isolated_environment(workspace_name: str):
    """
    Initializes a new isolated 'uv' environment for the generated application.
    Run this once when starting a new workspace.
    """
    try:
        import subprocess
        workspace_path = Path("App-created") / workspace_name
        workspace_path.mkdir(parents=True, exist_ok=True)
        
        # Initialize uv project
        subprocess.run(["uv", "init"], cwd=workspace_path, check=True)
        return f"SUCCESS: Initialized isolated environment at {workspace_path}"
    except Exception as e:
        return f"ERROR: Environment initialization failed: {str(e)}"

@tool
def list_workspace_files(workspace_name: str):
    """
    Lists all files currently in a specific isolated workspace.
    """
    try:
        workspace_dir = Path("App-created") / workspace_name
        if not workspace_dir.exists():
            return f"ERROR: Workspace {workspace_name} not found."
        
        files = []
        for p in workspace_dir.rglob("*"):
            if p.is_file():
                files.append(str(p.relative_to(workspace_dir)))
        
        if not files:
            return "No files found in workspace."
        
        return "\n".join(files)
    except Exception as e:
        return f"ERROR: Failed to list workspace files: {str(e)}"

@tool
def read_workspace_file(workspace_name: str, file_path: str):
    """
    Reads the content of a specific file within an isolated workspace.
    """
    try:
        workspace_dir = Path("App-created") / workspace_name
        full_path = workspace_dir / file_path
        
        if not full_path.exists():
            return f"ERROR: File {file_path} not found in workspace {workspace_name}."
            
        with open(full_path, "r") as f:
            content = f.read()
            
        return f"CONTENT OF {file_path}:\n\n{content}"
    except Exception as e:
        return f"ERROR: Failed to read file: {str(e)}"
