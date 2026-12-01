# Safe operations

Use immutable or repeatable deployment configuration where possible. Make a fresh database backup/snapshot before schema changes, test restoration periodically, and document the exact image/version being deployed.

Review weekly: resource inventory by tag, CPU/RAM/disk/bandwidth trends, running component counts, backup/snapshot retention, dormant volumes/IPs/load balancers, and token/user access. Delete resources only after identifying dependent traffic and recovery needs and receiving authorization.

For incidents, first contain public exposure using the cloud firewall/reverse proxy, then rotate exposed credentials and preserve logs/snapshots for analysis. Do not treat a reboot as a security fix.
