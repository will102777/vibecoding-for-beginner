# Project takeover and delivery
Skip lessons when asked to prioritize delivery. Discussion and prompt-only requests do not authorize implementation. Read the goal and open tasks, cross-check the revision, diff and relevant code. Retrieve history only when needed. Reuse existing documentation. Without permission to write, keep the map in the reply.

## One row per feature
ID | user outcome and failure case | entry point, role, modules and data | dependencies and protected behavior | maturity | evidence revision and recovery point
- Mark undecided, reserved, implemented but unchecked, verified or excluded. Run one journey with sample data before expanding.
- Separate confirmed impact, unknowns and protected areas. Trace imports, shared state, docs, data and indirect dependencies. Public search does not imply permission to search private messages. Follow the preview gate for visible changes.
- A local edit needs a focused check and one adjacent regression. Cross-module work adds old journeys and failures. Explain consequences and obtain a decision on new costs, permissions, data use, major architecture or irreversible actions.
- Keep rejected options with reasons and revisit conditions. A tool needs a purpose, removal impact, fallback and comparison. If unavailable, check manually and disclose gaps.
- Preserve current work before rescue. For refactors, record required behavior and compare before and after with identical cases. Stop retrying without new evidence.

## Handoff
Report the outcome, tested and untested behavior, verified recovery location and next agreed step or stopping point. Retain the revision, constraints, open problems and a restart prompt. Old approvals cannot authorize new designs. See [memory.md](memory.md).

## Cross-module impact preview

Use only a trusted inventory inside the authorized read scope. From the skill directory run

```
python -B scripts/impact.py assets/impact.json --start home.en.json --snapshot assets/home.en.json --key buttons --new "Three buttons" --lang en
```

List relative paths beneath the inventory directory in files and immutable paths in protected. Each flows row names a source, consumer and field or purpose. These are declared leads. Omit snapshot, key and new together unless replacing a requirement. Verify its association with the starting file separately.

- Check protected_hits, memory.protected and gaps first. Preserve protected targets. Manually check missing files, relative or dynamic imports, ambiguous names and parse errors. Exit 1 reports gaps and 2 invalid input. If unavailable, trace consumers, tests and docs manually.
- routes gives one shortest candidate chain. In evidence, import and mention identify simple Python imports and Markdown filename references by line. declared indicates supplied data flow. Names do not prove runtime binding. Packages, runtime resolution, other languages and field propagation require separate checks. Exit 0 cannot prove safety.
- Compare before, after, actual, review, expire and archived version counts. Do not reuse approvals. Report direct references, indirect leads, protections and a failure check. Follow separate approval and verification steps.
