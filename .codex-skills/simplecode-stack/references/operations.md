# Stack operations

| Component | Purpose | Exposure rule |
| --- | --- | --- |
| SimpleCode CLI | Runs pipelines and factory roles | Local shell or controlled worker only |
| 9Router | OpenAI-compatible model gateway | Bind to loopback; change the default dashboard password |
| CocoIndex | AST code index | Scope its host mount; access through its CLI/MCP |
| Plane + Keycloak + Coder | Optional planning, identity, and workspaces | Start only for their workflows |
| Factory dashboard | Read-only operations view | Loopback only; it has no authentication/TLS |

From the repository root:

```bash
make stack-up
make stack-down
make stack-ps
docker compose -f docker/compose.yml up -d
docker compose -f docker/compose.yml down
```

For Linux host file ownership, start the shared stack with the invoking user's UID/GID. For narrow indexing, set `COCOINDEX_HOST_WORKSPACE` to a projects directory before starting it.

Diagnose in this order: identify the runtime/pipeline/service/role; inspect status and relevant logs; check bind address, endpoint, credentials, and reachability; restart only the affected service after preserving the failure evidence.

The shared 9Router endpoint for host CLIs is `http://127.0.0.1:20128/v1`; agent containers on the `simplecode-stack` network use `http://9router:20128/v1`.
