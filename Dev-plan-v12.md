# Development Plan v12: Lifecycle Management & Application Selection

This phase evolves the system into a project-aware lifecycle management tool, allowing the user to manage multiple independent application designs and builds through a structured selection and confirmation process.

## Phase 23: Project-Centric Design Repository [COMPLETED]
- [x] **Dynamic Design Hierarchy**: 
    - Updated tools to store designs in `designs/<app-name>/`.
    - Implemented timestamped files: `<app-name>-requirement-design-<timestamp>.md`.
- [x] **Cumulative Documentation Protocol**:
    - Updated `prompts/architect.txt` to ensure every new design version is independent and contains all previous details (cumulative).
    - Enforced mandatory application naming during the design finalization phase.

## Phase 24: Intelligent Handoff & Selection [COMPLETED]
- [x] **Selection Workflow Tooling**:
    - Created `list_available_projects` and `get_latest_design_for_project` tools for the Builder.
- [x] **Builder State Machine**:
    - Updated `prompts/builder.txt` to follow a new sequential logic:
        1. List available projects in the `/designs` directory.
        2. Prompt user for selection.
        3. Extract and present a high-level outline of the latest design.
        4. Require explicit "Confirm creation" before executing build tools.

## Phase 25: UI & Logic Stabilization [COMPLETED]
- [x] **Phase Switching in UI**:
    - Updated `main.py` UI to explicitly toggle between "Requirement Mode" and "Build Mode" using a phase selector.
- [x] **File Management Refinement**:
    - Builder correctly identifies and links to the specific project design selected by the user.

---
*Created on: 2026-02-23*
*Status: Planned - Architecture for Multi-Project Selection.*
