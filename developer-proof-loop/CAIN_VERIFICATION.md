# CAIN-42 Verification

Verification is independent of Keystone's success message: it rescans the repository, compares original finding IDs, reruns discovered tests, checks for regressions, and hashes the resulting source surface.

Verdicts:

- `VERIFIED`: original findings addressed and discovered tests pass.
- `PARTIALLY_VERIFIED`: some original findings remain.
- `FAILED`: tests fail or a regression is detected.
- `BLOCKED`: unsafe or unauthorized operation was prevented.
- `NOT_TESTED`: no post-change verification was performed.

A passing test suite is not proof of complete security.
