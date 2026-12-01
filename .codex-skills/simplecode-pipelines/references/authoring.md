# Pipeline authoring

```yaml
name: feature-delivery
description: Plan, implement, and review a bounded change
branch_strategy: merge-to-head
agents:
  - id: planner
    prompts: prompts/planner/
    permissions: read-only
    gate: human
  - id: implementer
    prompts: prompts/implementer/
    permissions: write
  - id: reviewer
    prompts: prompts/reviewer/
    permissions: read-only
    gate: human
```

The planner should state scope, acceptance criteria, changed files, risks, and a concrete handoff. The implementer should change only the approved scope, run relevant checks, and summarize files and test results. The reviewer should verify requirements and report findings by severity; it should not silently change production code.

Set `timeout` as an idle-output limit, not a total runtime limit. Use `setup` only for required, repeatable preparation; it runs on the host and has a 10-minute limit, so do not use it to hide mutations or introduce unpinned global tooling.

Use `-i TASK.md` (and other bounded input files) for task-specific context, rather than editing static prompt templates for each run.
