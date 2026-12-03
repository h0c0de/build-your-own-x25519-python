# Rencana — Build 39: X25519 (RFC 7748)

Sumber: teks RFC 7748 utuh (di `../x25519-ref/rfc7748.txt`)
untuk algoritma §5 + vektor §5.2 dan §6.1.
Wasit: vektor resmi RFC (byte-exact, termasuk uji iterasi
1.000 putaran) + diferensial pustaka `cryptography` 50.0.2
(venv warisan build 38 di `../ecdsa-ref/venv`).

## Lingkup

- Fungsi X25519 saja (Curve25519, koordinat-u Montgomery):
  dekode skalar + clamping, dekode u (bit puncak ditopeng),
  tangga Montgomery 255 langkah persis pseudocode §5,
  enkode little-endian.
- Lapisan protokol §6.1: `kunci_publik` dan
  `rahasia_bersama` dengan penolakan hasil nol-semua
  (titik orde-rendah) — gaya TLS 1.3, dinyatakan terbuka;
  fungsi mentah `x25519` tetap setia RFC tanpa cek itu.
- X448 di luar lingkup (dicatat, bukan disembunyikan).
- Pendidikan semata — tangga di sini memakai cswap
  bercabang Python, BUKAN constant-time; jangan pakai
  untuk data sungguhan.

## Irisan

- [x] Irisan 1 — fungsi inti: dua vektor §5.2 byte-exact +
      uji iterasi 1 dan 1.000 putaran byte-exact.
- [x] Irisan 2 — protokol: contoh DH §6.1 (kunci publik
      Alice/Bob + rahasia bersama dari dua sisi); titik
      orde-rendah (u = 0, u = 1) menghasilkan nol dan
      ditolak lapisan protokol.
- [x] Irisan 3 — diferensial: kunci publik & rahasia
      bersama acak identik dengan `cryptography`, dua arah.
- [x] README + CATATAN lengkap. Total 88 cek (4+9+75), semua lulus.
- [x] Terbit di github.com/h0c0de/build-your-own-x25519-python
