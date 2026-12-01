---
name: simplecode-stack
description: Operate or troubleshoot the local SimpleCode agent stack, including runtimes, 9Router, CocoIndex, Plane, Keycloak, and Coder. Use for setup and operational questions, not for designing a new pipeline.
---

# SimpleCode stack

Use this skill for the long-lived local services around this repository. Treat them as separate from a per-run `docker_image` sandbox and from a pipeline's worktree isolation.

## Choose the smallest stack

- For ordinary CLI pipeline work, install SimpleCode and a supported runtime; do not start Docker services unnecessarily.
- For model routing or shared credentials, start only `docker/compose.yml` (9Router and CocoIndex).
- For the full local workspace platform, use `make stack-up`; it also starts Plane, Keycloak, and Coder.
- For indexing, scope `COCOINDEX_HOST_WORKSPACE` to the projects directory rather than mounting all of a home directory when possible.

Read [operations.md](references/operations.md) before running or diagnosing services. Read [runtime-safety.md](references/runtime-safety.md) before changing runtime permissions, Docker use, or API-key routing.

## Operational boundaries

- Keep dashboards loopback-only unless an explicit access design provides HTTPS and authentication. The factory dashboard has neither.
- Store provider credentials in the configured gateway or deployment secret store, never pipeline YAML, prompts, source files, or checked-in `.env` files.
- Use the least capable runtime permission that completes the agent's role. `full` gives Codex danger-full-access and is exceptional.
- Inspect status and logs before restarting or deleting containers, volumes, worktrees, sessions, or indexes. Do not turn a local configuration action into a cloud deployment.

## Handoff

Use `$simplecode-pipelines` when the goal is to create or change a YAML pipeline. Use `$digitalocean-simplecode-deploy` when deployment on DigitalOcean is requested.
