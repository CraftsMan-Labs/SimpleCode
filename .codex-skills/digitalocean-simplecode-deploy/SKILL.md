---
name: digitalocean-simplecode-deploy
description: Plan or deploy SimpleCode services on DigitalOcean with a cost-conscious, least-exposure design. Use for DigitalOcean deployment, hardening, and operations—not local-only pipelines.
---

# Deploy SimpleCode on DigitalOcean

Start by classifying the workload, then present the recommended architecture, monthly cost drivers, security boundary, rollback plan, and exact resources before creating billable infrastructure. Treat agent runtime credentials and inbound webhooks as sensitive.

## Architecture selection

- Static frontend or ordinary public web service with no local-agent worker: prefer App Platform; it eliminates server patching and can deploy directly from Git/container images.
- Persistent SimpleCode factory worker, agent CLI, Docker sandbox, or long-running multi-process setup: use one small general-purpose Droplet first. This is normally the least expensive controllable option at low scale.
- Split public webhook ingress from workers only when demand, availability, or blast-radius requirements justify the extra components. Use managed PostgreSQL only when the API/worker/reconciler are separate or operational durability exceeds a single host's scope.

Read [architecture.md](references/architecture.md) before selecting a product. Read [hardening.md](references/hardening.md) before provisioning or opening any port. Read [operations.md](references/operations.md) for cost controls, backup, observability, and lifecycle actions.

## Mandatory security decisions

- Put workloads in a VPC; do not give databases, dashboards, or workers public addresses unless their function requires it.
- Use SSH keys and a non-root sudo operator account; disable password SSH and root password login. Restrict SSH at the cloud firewall to known administrator CIDRs or a bastion/VPN.
- Expose only 443 (and 80 solely for HTTP-to-HTTPS redirect/certificate issuance) to a reverse proxy. Keep the SimpleCode dashboard on `127.0.0.1`; never publish it.
- Terminate TLS with automatic renewal, authenticate any operator surface, and validate Plane/GitHub webhook HMACs before enqueueing work.
- Inject secrets through deployment environment/secrets management with least-privilege scoped tokens. Do not commit, bake, log, or pass secrets in prompts.

Never create, resize, delete, snapshot, or expose a DigitalOcean resource without explicit authorization after showing the selected plan and its tradeoffs. Use `$simplecode-pipelines` to define the pipeline that will run on the worker.
