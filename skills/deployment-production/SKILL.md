---
name: deployment-production
description: Prepare and verify controlled releases.
---

# Deployment Production

Before deploy, identify exact commit/tree, reviewed diff, target environment, lease or governance mechanism, migration impact and rollback target. Use the project's documented deploy wrapper. Afterward verify served release identity, API/worker health, migrations and a real browser path. Distinguish dev from production and deployed from user-visible.

Use the [pre-deploy](../../playbooks/pre-deploy.md) and [post-deploy](../../playbooks/post-deploy.md) integrity gates. Unexpected file deletions or ownership/permission changes in a dry run block release. If the intended build is already demonstrably live, avoid an unnecessary restart. Use deterministic checks for hashes, metadata and release identity; models interpret reviewed overlaps and user consequences. Record the three-release measurement baseline; never infer cost savings or authorize deployment from CI.
