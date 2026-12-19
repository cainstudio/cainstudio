# Installation

## Local candidate

No package has been published to PyPI. Install the candidate from this directory:

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -e .
```

The package has no runtime dependencies. Python 3.10 or newer is required. `pytest` is used only when a target repository already provides it; the candidate itself does not silently install target-project dependencies.

## Verification

```bash
cain --help
python3 -m pytest -q
```
