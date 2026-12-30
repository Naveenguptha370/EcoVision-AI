"""Signed webhook event payload construction helper."""

from __future__ import annotations

import hashlib
import hmac
import json
import time
from typing import Any, Dict


def build_signed_payload(event_type: str, data: Dict[str, Any], secret: str) -> Dict[str, str]:
    envelope = {
        "event": event_type,
        "timestamp": int(time.time()),
        "data": data,
    }
    body = json.dumps(envelope, separators=(",", ":"), sort_keys=True)
    sig = hmac.new(secret.encode("utf-8"), body.encode("utf-8"), hashlib.sha256).hexdigest()
    return {"body": body, "signature": f"sha256={sig}"}
