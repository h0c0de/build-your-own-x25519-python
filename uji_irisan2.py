"""Irisan 2 — protokol DH §6.1 + penolakan orde-rendah."""
import sys

sys.path.insert(0, ".")

from x25519ku import GalatX25519, kunci_publik, rahasia_bersama, x25519

lulus = 0


def cek(kondisi, pesan):
    global lulus
    assert kondisi, pesan
    lulus += 1


def h(s):
    return bytes.fromhex(s)


A_PRIV = h("77076d0a7318a57d3c16c17251b26645df4c2f87ebc099"
           "2ab177fba51db92c2a")
A_PUB = h("8520f0098930a754748b7ddcb43ef75a0dbf3a0d26381af"
          "4eba4a98eaa9b4e6a")
B_PRIV = h("5dab087e624a8a4b79e17f8b83800ee66f3bb1292618b6"
           "fd1c2f8b27ff88e0eb")
B_PUB = h("de9edb7d7b7dc1b4d35b61c2ece435373f8343c85b7867"
          "4dadfc7e146f882b4f")
RAHASIA = h("4a5d9d5ba4ce2de1728e3bf480350f25e07e21c947d19"
            "e3376f09b3c1e161742")

cek(kunci_publik(A_PRIV) == A_PUB, "6.1 kunci publik Alice")
cek(kunci_publik(B_PRIV) == B_PUB, "6.1 kunci publik Bob")
cek(rahasia_bersama(A_PRIV, B_PUB) == RAHASIA,
    "6.1 rahasia dari sisi Alice")
cek(rahasia_bersama(B_PRIV, A_PUB) == RAHASIA,
    "6.1 rahasia dari sisi Bob")

# Titik orde-rendah: fungsi mentah menghasilkan nol-semua,
# lapisan protokol wajib menolaknya.
for u_jahat in (bytes(32), (1).to_bytes(32, "little")):
    cek(x25519(A_PRIV, u_jahat) == bytes(32),
        "orde-rendah -> nol pada fungsi mentah")
    try:
        rahasia_bersama(A_PRIV, u_jahat)
        cek(False, "orde-rendah ditolak protokol")
    except GalatX25519:
        cek(True, "orde-rendah ditolak protokol")

# Panjang salah ditolak
try:
    x25519(b"pendek", bytes(32))
    cek(False, "skalar pendek ditolak")
except GalatX25519:
    cek(True, "skalar pendek ditolak")

print(f"irisan 2: {lulus} cek lulus")
