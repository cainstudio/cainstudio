from __future__ import annotations

import hashlib
import json
from pathlib import Path


def verify_receipt(path: Path) -> bool:
    receipt = json.loads(path.read_text(encoding="utf-8"))
    recorded = receipt.pop("receipt_sha256", None)
    canonical = json.dumps(receipt, sort_keys=True, separators=(",", ":")).encode()
    return bool(recorded) and hashlib.sha256(canonical).hexdigest() == recorded
