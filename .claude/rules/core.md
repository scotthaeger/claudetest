---
paths:
  - "src/core/**/*.py"
---

# Core Domain Rules

- Core modules must not import from src.api.
- Reject invalid domain inputs with ValueError.
- Keep domain calculations independent of HTTP and JSON.
- Prefer pure functions where practical.
