---
paths:
  - "src/api/**/*.py"
---

# API Adapter Rules

- Validate externally supplied values before producing successful responses. Validation may be delegated to core functions that raise ValueError; API adapters must convert these errors into an error response envelope.
- Successful response dictionaries must contain a data key.
- Error response dictionaries must contain an error key.
- Do not place transport concerns into core modules.
