# From approved scope to checked delivery
When a user is unsure what to say, recover the last verified outcome. Continue authorized reversible work. Only ask when a real choice remains. If the goal is met, stop without asking for another “continue”.

## Optional single-writer records
After [saving a replacement](memory.md), run python scripts/workflow.py with the following arguments. S is the latest snapshot. T is an existing target, repeat --target as needed. Use reviewed local paths and fresh output files. Without a snapshot use the [project map](project-map.md).
1. next S --lang en lists decisions and checks. stop only means no recorded work.
2. Adapt the [proposal](../../assets/change.en.json). List every decision and affected check, a regression and a verified recovery location. Show the actual preview P for visible changes. Only internal work may use internal mode and omit --preview. Resolve sensitive decisions separately.
3. plan S --spec change.json --target T --preview P --out ticket.json. Explain scope and recovery. Only after explicit approval of this version run authorize S --ticket ticket.json --confirm DIGEST --target T --preview P --out approval.json. Use the ticket digest. A digest cannot authenticate consent. Memory approval never authorizes edits.
4. Implement separately and inspect the full diff. Run build S --approval approval.json --target T --preview P to obtain revision. Test every check and regression. Record each actual observation and evidence reference. Never infer success.
5. finish S --approval approval.json --target T --preview P --evidence results.json --out final.json. Keep prior files. Inspect next final.json and focus the next task. Changed inputs or post-test edits require rechecking affected approval or evidence.

## Evidence / 驗收結果格式
Replace placeholders. Repeat the entry for every check ID plus regression. 每個受驗 ID 與 regression 都要填入實測結果。
```json
{"revision":"BUILD_DIGEST","tester":"WHO","results":{"buttons":{"passed":false,"observed":"WHAT HAPPENED","proof":"LOG OR TEST REFERENCE"},"regression":{"passed":false,"observed":"WHAT HAPPENED","proof":"LOG OR TEST REFERENCE"}}}
```
The helper does not edit product files, inspect image semantics, authenticate supplied evidence or detect undeclared edits. Manually audit new/deleted files, conflicting prerequisites and concurrent work. Preserve all protection and review steps.
