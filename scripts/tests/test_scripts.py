import sys
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "ClaimsIntel" / "backend"))
from app.package_verifier import sign, verify  # noqa: E402


def test_sign_roundtrip_and_tamper():
    key = Ed25519PrivateKey.generate()
    doc = {"name": "x", "version": "1"}
    sig = sign(doc, key)
    assert verify(doc, sig, key.public_key())
    assert not verify({**doc, "version": "2"}, sig, key.public_key())
