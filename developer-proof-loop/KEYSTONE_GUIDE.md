# Keystone Guide

Keystone plans patches without changing the working tree. The current safe fixer converts data-only `eval` call sites to `ast.literal_eval` and adds the import when needed. Shell-command findings are plan-only because automatic command rewriting can change behavior.

Applying requires both:

```bash
cain check . --apply-approved --approve <finding-id>
```

The patch is rechecked against the original file hash and confined beneath the selected repository. There is no automatic push, merge, or destructive cleanup.
