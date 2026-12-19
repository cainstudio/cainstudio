# GitHub Action

The candidate workflow is `.github/workflows/cain-proof-loop.yml`. It uses read-only analysis by default, installs this local package, writes JSON output, and uploads the receipt as an artifact.

The workflow requests `contents: read` and `actions: read`. It does not request secrets, write contents, pull-request write access, or merge permissions. Pull requests from forks must remain untrusted: do not add privileged secrets or execute autonomous remediation.

Third-party actions are pinned to immutable commit SHAs in the candidate workflow. The Action has not been published as a separate marketplace action.
