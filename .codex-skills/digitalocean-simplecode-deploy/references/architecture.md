# Architecture and cost selection

## Default low-scale factory

Use one current Ubuntu LTS general-purpose Droplet in the region nearest the team and integrations. Run the reverse proxy plus a single SimpleCode factory `standalone` process or a deliberately configured worker. This keeps fixed costs and operational surface low, but is not highly available.

Use Docker Compose only if it materially simplifies service versioning; do not expose container ports directly. Persist state to a protected volume/database and test restore before relying on backups.

If the factory is webhook-driven with separated API, worker, and reconciler roles, use PostgreSQL: this repository requires it for that topology. Publish only the API's signed webhook endpoints via the reverse proxy. The worker, reconciler, database, 9Router, and dashboard stay private/loopback.

## App Platform boundary

App Platform is suitable for a stateless web/API component and static sites. It deploys from a Git repository or container image and charges per running component. Do not select it by default for a SimpleCode agent worker that needs a local coding runtime, durable checkout/worktree behavior, or Docker execution; confirm those requirements first.

## Cost drivers to state explicitly

- Droplet size, region, and hours running.
- Daily vs. weekly Droplet backups (Basic-plan backup pricing is 30% vs. 20% of the Droplet monthly cost).
- Managed database size/high availability, load balancers, snapshots, volumes, and outbound transfer.
- App Platform component size/count and managed database charges, if using PaaS.

Use DigitalOcean's current pricing calculator before giving a dollar total. Prefer monitoring alerts and explicit budgets/usage reviews to surprise spending.

## Source material

- https://docs.digitalocean.com/products/app-platform/details/pricing/
- https://docs.digitalocean.com/products/backups/details/pricing/
- https://docs.digitalocean.com/products/networking/firewalls/
- https://docs.digitalocean.com/products/droplets/how-to/provide-user-data/
