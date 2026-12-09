# Pre Deploy

Check exact SHA/tree, status/diff, target environment, change owner, tests, migration and rollback. Obtain required release authority. Use documented wrapper; never infer approval from green tests.

Use the relevant skills; follow the target repository’s local instructions when they are more specific.

## Release integrity gate
Before changing production, reconcile the running release marker, repository SHA, served assets and expected build. If the intended release is already running and its served assets and relevant health checks match, record evidence and resolve any missing repository reference through the authorized process; do not restart unnecessarily. Otherwise use a read-only dry run of the approved deploy path. Compare expected file changes with actual target diff, including deletions and owner/group/mode changes. Unexpected changes stop the release; obtain a reviewed correction before proceeding. Preserve required backup and rollback evidence.
