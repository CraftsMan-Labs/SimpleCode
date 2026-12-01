# Execution modes

For interactive work, use `gate: human` and approve with `approve` or `PNS`; feedback resumes the same agent session.

For CI/cloud, use `--gate-mode file --gate-dir ./gates`. The orchestrator writes `<agent>.gate`; supply feedback in `<agent>.feedback`, use `PNS` to continue, or create `<agent>.rejected` to stop. Use checkpoint mode when the next action should be a separate explicit resume.

For continuous ticket delivery, use the repository's factory examples rather than inventing a new queue. Single-process development can use SQLite. Split `api`, `worker`, and `reconciler` roles require PostgreSQL. Keep the API and dashboard on loopback; only publish signed webhook paths through an HTTPS reverse proxy. Webhook secrets must be environment variables, and HMAC verification must remain enabled.

`docker_image` runs agents in one long-lived container with the effective worktree mounted at `/workspace`. It isolates the process but does not make untrusted prompts safe to give excessive permissions. Build an image that contains only the required runtime/tooling and inject secrets at runtime.
