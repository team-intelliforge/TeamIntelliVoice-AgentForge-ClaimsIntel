import base64

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

key = Ed25519PrivateKey.generate()
raw = lambda k, f: base64.b64encode(k.public_bytes(serialization.Encoding.Raw, f) if f else b"").decode()  # noqa: E731
print("public:", base64.b64encode(key.public_key().public_bytes(
    serialization.Encoding.Raw, serialization.PublicFormat.Raw)).decode())
