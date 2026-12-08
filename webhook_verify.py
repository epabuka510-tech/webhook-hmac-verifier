"""Constant-time HMAC-SHA256 webhook verifier with replay window enforcement."""
from __future__ import annotations

import hashlib
import hmac
import time


class WebhookVerificationError(ValueError):
    """Raised when a webhook signature or timestamp is invalid."""


def sign_payload(secret: str, timestamp: int, raw_body: bytes) -> str:
    signing_input = f"{timestamp}.".encode("ascii") + raw_body
    return hmac.new(secret.encode("utf-8"), signing_input, hashlib.sha256).hexdigest()


def verify_webhook(
    secret: str,
    raw_body: bytes,
    signature_hex: str,
    timestamp: int,
    tolerance_seconds: int = 300,
) -> bool:
    now = int(time.time())
    if abs(now - int(timestamp)) > tolerance_seconds:
        raise WebhookVerificationError("Webhook timestamp outside replay tolerance window")
    clean_sig = signature_hex.removeprefix("sha256=").strip().lower()
    expected = sign_payload(secret, int(timestamp), raw_body)
    if not hmac.compare_digest(expected, clean_sig):
        raise WebhookVerificationError("HMAC-SHA256 signature mismatch")
    return True
