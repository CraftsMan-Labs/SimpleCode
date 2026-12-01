---
name: simplecode-pipelines
description: Design, scaffold, or review SimpleCode YAML agent pipelines with prompts, gates, permissions, and isolation. Use for SimpleCode pipeline work, not generic CI workflows.
---

# SimpleCode pipelines

Build the smallest pipeline that gives each stage a clear artifact and least privilege. First inspect the repository's existing examples and match their conventions.

## Design rules

- A pipeline is a YAML file plus numbered prompt directories. Prompts must start at `1.md`, have no numeric gaps, and run sequentially in one agent session.
- Input files enter only the first prompt of the first agent. Between agents, rely on the previous agent's final `output.md`; make required handoff facts explicit in prompts.
- Start with planner (read-only) → implementer (write) → reviewer (read-only). Add a fixer or QA stage only when its decision cannot belong to an existing agent.
- Put a human gate after consequential planning and before an irreversible publication or merge. For CI/cloud, use file gates or checkpoints rather than interactive stdin.
- Prefer `branch_strategy: merge-to-head` for change-producing pipelines. Use `head` only when writes to the current checkout are intended.
- Use a per-agent runtime/model only when it gives a concrete advantage; otherwise inherit the command defaults.

Read [authoring.md](references/authoring.md) before creating YAML or prompts. Read [execution-modes.md](references/execution-modes.md) for CI, cloud, Docker, or unattended factory work.

## Validation and handoff

Run `simplecode list -f pipeline.yaml` before execution, then exercise the smallest safe task in an isolated checkout. Do not grant `full`, publish a PR, configure webhooks, or create cloud resources merely to validate a pipeline.

Use `$simplecode-stack` for the supporting local services and `$digitalocean-simplecode-deploy` when the target is DigitalOcean.
