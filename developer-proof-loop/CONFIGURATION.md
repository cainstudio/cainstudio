# Configuration

The first candidate intentionally has no configuration file. This keeps the default local run deterministic and avoids hidden network or credential behavior.

Supported CLI options:

```text
cain check PATH
cain check PATH --report json|markdown
cain check PATH --report-dir PATH
cain check PATH --no-fix
cain check PATH --approve FINDING_ID --apply-approved
```

Only the listed options are implemented.
