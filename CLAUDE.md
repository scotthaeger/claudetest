# Instruction Architecture Lab

## Architecture

- `src/core/` contains domain logic.
- `src/api/` contains API-facing adapters.
- `tests/` contains Python unittest tests.
- API modules may import core modules.
- Core modules must not import API modules.

## Engineering workflow

- Keep changes focused on the requested task.
- Preserve existing public function signatures unless
  explicitly authorized to change them.
- Use Python 3.10-compatible syntax.
- Do not introduce third-party dependencies.
- Do not modify acceptance tests unless explicitly authorized.

## Verification

- Run `python3 -m unittest discover -s tests`
  when tool permissions permit.
- If tests cannot be executed, explicitly state that.
- Never claim a test passed without executing it.

## Responsibility boundaries

- Project instructions guide implementation.
- Python orchestration determines workflow state.
- Deterministic quality gates determine acceptance.
- Agents cannot approve their own promotion.
