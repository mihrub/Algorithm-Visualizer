# AlgoBench Agent Guidelines

## UI & Layout Rules
- **No Rigid Screen Locks:** Do not use `overflow-hidden` on main content areas in `h-screen` flex column layouts when child components have fixed/dynamic heights.
- **Enable Vertical Scrolling:** Always apply `overflow-y-auto` to primary content containers so layouts remain scrollable on smaller screens.
- **Set Minimum Heights:** Always set explicit minimum heights (e.g., `min-h-[250px]`) on `flex-1` structural panels (code editor, tab panels, visualization canvas) to prevent elements collapsing to zero height.

## Architecture & Data Contracts
- **Tech Stack:** React + Vite + Tailwind CSS (frontend), FastAPI + Python Tracer (backend).
- **Metadata Fields:** Preserve standard algorithm fields (`time_complexity`, `space_complexity`, `algorithm_desc`) and fallback aliases across all components.
- **Execution Step Properties:** Ensure trace steps maintain `step_index`, `array_state`, `pointers`, `description`, `line_no`, and `call_stack`.

