---
paths:
  - "src/api/**/*.py"
---

# API Adapter Rules

- Validate externally supplied values before calling core functions.
- Successful response dictionaries must contain a data key.
- Error response dictionaries must contain an error key.
- Do not place transport concerns into core modules.
