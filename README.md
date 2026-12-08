# webhook-hmac-verifier

Constant-time HMAC-SHA256 webhook signature verifier with replay-window timestamp protection.

## Overview

`webhook-hmac-verifier` is a small, zero-dependency Python 3.10+ module designed to drop cleanly into backend services, CLI pipelines, and LLM/API integrations without pulling heavy framework dependencies.

## Quickstart

Copy `webhook_verify.py` into your project or install directly from source:

```bash
git clone https://github.com/epabuka510-tech/webhook-hmac-verifier.git
cd webhook-hmac-verifier
python -m py_compile webhook_verify.py
```

Import `webhook_verify` in Python:

```python
import webhook_verify
```

## Requirements

- Python 3.10 or newer (standard library only)

## License

Released under the [MIT License](./LICENSE).
