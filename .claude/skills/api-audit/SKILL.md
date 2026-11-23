---
name: api-audit
description: Audit Python API adapters for response contracts, validation, and separation from domain logic.
argument-hint: "[module-path]"
disable-model-invocation: true
---

# API Adapter Audit

Audit the Python module specified by $ARGUMENTS.

Read the module and applicable API instructions.

Evaluate:
1. External input validation.
2. Success response envelope requirements.
3. Error response envelope requirements.
4. Separation between API and core responsibilities.

Do not modify files.

Return ONLY one JSON object, without Markdown fences:

{
  "skill": "api-audit",
  "module": "requested module path",
  "compliant": true,
  "findings": [],
  "evidence": []
}

Contract:
- skill must be "api-audit".
- module must be the exact requested relative path.
- compliant must be a JSON boolean.
- findings and evidence must be arrays of strings.
- Report confirmed contract violations.
- Do not invent validation or test results.
- If evidence is insufficient, report the limitation.
