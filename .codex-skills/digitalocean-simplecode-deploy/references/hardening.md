# Provisioning and hardening checklist

Before provisioning, record the authorized region, users, source-control integration, domain, public routes, admin CIDRs, recovery objective, data classification, and max monthly spend.

1. Create a project, VPC, tagging convention, and least-privilege team access. Enable MFA for DigitalOcean and source-control accounts.
2. Use an SSH key at creation and cloud-init to create the non-root operator. Ensure password authentication and root password login are disabled before relying on remote access.
3. Attach a tag-based DigitalOcean Cloud Firewall. Allow SSH only from known CIDRs; allow TCP 443 publicly; allow TCP 80 only if needed for redirect/ACME. Deny every other inbound port by omission. Add host UFW rules that agree with cloud rules.
4. Enable DigitalOcean monitoring and alerts. Monitoring is no additional cost. Enable automated backups only after choosing a frequency and verifying its added cost.
5. Run the application under a non-root service account. Put secrets in a root-readable environment file or platform secret store with strict permissions; rotate and revoke them through their providers.
6. Configure a reverse proxy with TLS, redirect HTTP to HTTPS, request-size/rate limits appropriate to webhook sources, and structured access logs that redact authorization headers.
7. Run the SimpleCode API/worker/reconciler topology only behind the intended private boundaries. Bind dashboards and internal services to loopback or VPC addresses. Verify webhook HMAC rejection with an invalid signature.
8. Confirm patch policy, backup restoration, alert delivery, log retention, and rollback before accepting traffic.

Cloud Firewalls are stateful and free, but are separate from UFW. Do not assume a rule in one is reflected in the other.
