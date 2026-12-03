"""x25519ku — pertukaran kunci X25519 (RFC 7748) dari nol.

Inti Curve25519 hanya butuh koordinat-u: tangga Montgomery
menaiki kurva y^2 = x^3 + 486662x^2 + x (mod 2^255 - 19)
tanpa pernah menghitung y. Skalar di-clamp (kelipatan 8,
bit 254 terpasang) sehingga setiap kunci privat 32 byte
apa pun sah.

PENDIDIKAN SEMATA: cswap di sini bercabang seperti Python
biasa — BUKAN constant-time. Jangan pakai untuk data
sungguhan.
"""

P = 2 ** 255 - 19
A24 = 121665  # (486662 - 2) / 4
TITIK_DASAR = (9).to_bytes(32, "little")


class GalatX25519(Exception):
    pass


def _dekode_skalar(k):
    b = bytearray(k)
    b[0] &= 248
    b[31] &= 127
    b[31] |= 64
    return int.from_bytes(b, "little")


def _dekode_u(u):
    b = bytearray(u)
    b[31] &= 127  # bit puncak ditopeng untuk X25519
    return int.from_bytes(b, "little") % P


def _cswap(tukar, a, b):
    # Dalam implementasi sungguhan ini masker aritmetika;
    # di sini cabang biasa demi kejelasan (lihat docstring).
    if tukar:
        return b, a
    return a, b


def x25519(skala_bytes, u_bytes):
    """Fungsi mentah RFC 7748 §5: 32 byte -> 32 byte."""
    if len(skala_bytes) != 32 or len(u_bytes) != 32:
        raise GalatX25519("skalar dan u harus tepat 32 byte")
    k = _dekode_skalar(skala_bytes)
    x_1 = _dekode_u(u_bytes)
    x_2, z_2 = 1, 0
    x_3, z_3 = x_1, 1
    tukar = 0
    for t in range(254, -1, -1):
        k_t = (k >> t) & 1
        tukar ^= k_t
        x_2, x_3 = _cswap(tukar, x_2, x_3)
        z_2, z_3 = _cswap(tukar, z_2, z_3)
        tukar = k_t
        a = (x_2 + z_2) % P
        aa = a * a % P
        b_ = (x_2 - z_2) % P
        bb = b_ * b_ % P
        e = (aa - bb) % P
        c = (x_3 + z_3) % P
        d = (x_3 - z_3) % P
        da = d * a % P
        cb = c * b_ % P
        x_3 = (da + cb) ** 2 % P
        z_3 = x_1 * (da - cb) ** 2 % P
        x_2 = aa * bb % P
        z_2 = e * (aa + A24 * e) % P
    x_2, x_3 = _cswap(tukar, x_2, x_3)
    z_2, z_3 = _cswap(tukar, z_2, z_3)
    hasil = x_2 * pow(z_2, P - 2, P) % P
    return hasil.to_bytes(32, "little")


def kunci_publik(kunci_privat):
    return x25519(kunci_privat, TITIK_DASAR)


def rahasia_bersama(kunci_privat, kunci_publik_lawan):
    """DH §6.1 dengan penolakan hasil nol-semua: keluaran
    nol berarti titik orde-rendah — rahasia yang bisa ditebak
    siapa pun (wajib ditolak, gaya TLS 1.3)."""
    hasil = x25519(kunci_privat, kunci_publik_lawan)
    if hasil == bytes(32):
        raise GalatX25519(
            "hasil nol-semua: kunci publik lawan berorde rendah")
    return hasil
