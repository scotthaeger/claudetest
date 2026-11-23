---
name: core-audit
description: Audit Python core modules for domain architecture violations and forbidden dependencies.
argument-hint: "[module-path]"
disable-model-invocation: true
---

# Core Architecture Audit

Audit the Python module specified by $ARGUMENTS.

Read the requested file and applicable project instructions.

Check:
1. Whether core imports API-layer modules.
2. Whether domain logic depends on transport formatting.
3. Whether calculations remain independent of HTTP concerns.

Do not modify files.

Return ONLY one JSON object, without Markdown fences:

{
  "skill": "core-audit",
  "module": "requested module path",
  "compliant": true,
  "findings": [],
  "evidence": []
}

Contract:
- skill must be "core-audit".
- module must be the exact requested relative path.
- compliant must be a JSON boolean.
- findings must be an array of strings.
- evidence must be an array of strings citing
  concrete source code or instruction references.
- If any confirmed violation exists, compliant=false.
- Do not invent file contents or test results.
- If evidence cannot be established, report that
  limitation in findings instead of claiming compliance.
