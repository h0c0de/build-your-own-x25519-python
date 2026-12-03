"""Irisan 3 — diferensial vs pustaka cryptography (X25519)."""
import os
import sys

sys.path.insert(0, ".")

from cryptography.hazmat.primitives.asymmetric.x25519 import (
    X25519PrivateKey)
from cryptography.hazmat.primitives.serialization import (
    Encoding, NoEncryption, PrivateFormat, PublicFormat)

import x25519ku as x

lulus = 0


def cek(kondisi, pesan):
    global lulus
    assert kondisi, pesan
    lulus += 1


for putaran in range(25):
    mentah = os.urandom(32)
    wasit = X25519PrivateKey.from_private_bytes(mentah)
    pub_w = wasit.public_key().public_bytes(Encoding.Raw,
                                            PublicFormat.Raw)
    cek(x.kunci_publik(mentah) == pub_w,
        f"putaran {putaran}: kunci publik identik")
    lawan = X25519PrivateKey.generate()
    lawan_pub = lawan.public_key().public_bytes(
        Encoding.Raw, PublicFormat.Raw)
    cek(x.rahasia_bersama(mentah, lawan_pub)
        == wasit.exchange(lawan.public_key()),
        f"putaran {putaran}: rahasia identik dgn exchange wasit")
    # Simetri DH murni di dalam implementasiku sendiri
    lawan_priv = lawan.private_bytes(Encoding.Raw,
                                     PrivateFormat.Raw,
                                     NoEncryption())
    cek(x.rahasia_bersama(lawan_priv, pub_w)
        == x.rahasia_bersama(mentah, lawan_pub),
        f"putaran {putaran}: simetri DH")

print(f"irisan 3: {lulus} cek lulus")
