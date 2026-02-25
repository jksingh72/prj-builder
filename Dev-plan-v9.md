# Development Plan v9: Modular Multi-Agent System (MAS)

This phase reorganizes the project into a professional, modular Multi-Agent System. It segregates responsibilities between a **Requirement-Design Agent** and a **Build Agent**, using static file-based prompts and "Tool-Led Discovery" for context management.

## Phase 15: Structural Foundation [COMPLETED]
- [x] **Establish Directory Hierarchy**:
    - `agents/`: Python modules for specialized agent logic.
    - `tools/`: Specialized toolsets for designers and developers.
    - `prompts/`: Static `.txt` files for constant system instructions.
    - `designs/`: Shared persistence layer for agent handoffs.
    - `src/`: Destination folder for the Builder's generated code.
- [x] **Create Constant Prompt Files**:
    - `prompts/architect.txt`: Focus on discovery, probing questions, and Markdown design generation.
    - `prompts/builder.txt`: Focus on reading design docs, writing source code, and environment setup.

## Phase 16: Specialized Agent Implementation [COMPLETED]
- [x] **The Architect Agent (`agents/architect.py`)**:
    - Port existing design logic to a dedicated module.
    - Connect to `tools/designer_tools.py` (File creation).
- [x] **The Build Agent (`agents/builder.py`)**:
    - Implement the "Developer" persona.
    - Connect to `tools/builder_tools.py` (File reading, code generation, directory management).
    - **Tool-Led Discovery**: Instructions to check `/designs` as the first step of any task.

## Phase 17: Orchestration & Handoff Logic [COMPLETED]
- [x] **Refactor `main.py`**:
    - Implement the **Phase Router**: Logic that detects design files and routes traffic to the appropriate agent.
    - Ensure Gradio `predict` function handles the transition seamlessly.
- [x] **State Persistence**: Ensure chat history is preserved when switching agents to maintain conversational context.

## Phase 18: Validation & Integration Test
- [ ] **End-to-End Test**:
    1. Start a project discussion (Architect).
    2. Finalize design and save to `/designs`.
    3. Trigger the transition and verify the Builder reads the file.
    4. Verify the Builder generates a "Hello World" or equivalent based on the design.

---
*Created on: 2026-02-21*
*Status: Architecture Proposed - Awaiting Implementation.*
