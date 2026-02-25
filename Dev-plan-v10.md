# Development Plan v10: Application Isolation & Workspace Management

This phase introduces a robust isolation strategy for generated applications, ensuring they have their own independent environments and directory structures.

## Phase 19: Isolated Workspace Implementation
- [x] **Establish Central Output Registry**: Create `App-created/` as the parent directory for all generated software.
- [ ] **Dynamic Workspace Generation**:
    - Format: `app-<timestamp>-<app_name>`.
    - Example for current project: `App-created/app-20260221-xyz/`.
- [ ] **Environment Isolation**:
    - Initialize a fresh `uv` environment inside each isolated app folder.
    - Ensure `pyproject.toml` is created specifically for the requirements of the generated app (e.g., adding `yfinance` to the local environment).

## Phase 20: Migration & Refactoring
- [ ] **Refactor Builder Tools**: 
    - Update `tools/builder_tools.py` to target the isolated workspace instead of the global `src/` folder.
    - Implement a `move_to_isolated_workspace` logic to migrate current work in `src/` to `App-created/app-20260221-xyz/`.
- [ ] **Dependency Mirroring**: Ensure the Builder correctly identifies and installs local dependencies in the isolated `uv` environment.

---
*Created on: 2026-02-21*
*Status: Architecture approved - Moving to isolate 'xyz' application.*
