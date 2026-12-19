# Security and Threat Model

## Controls

- No source upload or account requirement.
- No automatic push, merge, release, or package publication.
- Path confinement and before-file hash checks for patches.
- Explicit finding-ID approval before applying a patch.
- Static findings disclose confidence and limitations.
- Receipts preserve partial and failed states.

## Threats and limits

The tool does not sandbox arbitrary project tests, guarantee network isolation, detect every vulnerability, or replace dependency/SAST/DAST review. Running tests may execute repository code; use a disposable environment for untrusted repositories. The GitHub workflow is analysis-only and must not receive privileged secrets on untrusted pull requests.
