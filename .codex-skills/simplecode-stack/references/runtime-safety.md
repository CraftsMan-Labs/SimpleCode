# Runtime and isolation safety

SimpleCode supports Claude, Cursor, Codex, OpenCode, and Pi. Prompts belonging to one agent share a CLI session; the next agent receives only the prior agent's final `output.md`.

Use `read-only` for exploration, planning, review, and QA. Use `write` for an implementation agent limited to an isolated worktree where practical. Reserve `full` for an explicitly approved need: with Codex it maps to `danger-full-access`.

Use `branch_strategy: merge-to-head` when changes must not touch the host checkout until a clean successful run. It merges committed changes only. Use a named `branch` worktree when work must be retained for review. `docker_image` adds process/filesystem isolation around the worktree; it does not replace a worktree strategy.

The runtime container must include the selected CLI. Do not bake API keys into an image. Pass secrets at run time through the deployment environment or the approved gateway.
