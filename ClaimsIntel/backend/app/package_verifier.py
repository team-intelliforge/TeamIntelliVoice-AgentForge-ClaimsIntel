"""Sign / verify a JSON package with Ed25519 (standard `cryptography` usage, illustrative)."""
import base64
import json

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey


def canonical(doc: dict) -> bytes:
    return json.dumps(doc, sort_keys=True, separators=(",", ":")).encode()


def sign(doc: dict, key: Ed25519PrivateKey) -> str:
    return base64.b64encode(key.sign(canonical(doc))).decode()


def verify(doc: dict, signature: str, public_key) -> bool:
    try:
        public_key.verify(base64.b64decode(signature), canonical(doc))
        return True
    except InvalidSignature:
        return False
