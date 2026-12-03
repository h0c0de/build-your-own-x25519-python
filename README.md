# Build Your Own X25519 (RFC 7748)

Implementasi pertukaran kunci X25519 (Curve25519) dari nol
dengan Python murni: dekode skalar + clamping, tangga
Montgomery koordinat-u 255 langkah, dan lapisan protokol
Diffie-Hellman §6.1 dengan penolakan titik orde-rendah.

Bagian dari seri *build-your-own-x* (build ke-39).

> **Pendidikan semata** — cswap di sini bercabang, bukan
> constant-time. Jangan pakai untuk data sungguhan.

## Isi

- `x25519ku.py` — implementasinya: `x25519` (fungsi mentah
  §5), `kunci_publik`, `rahasia_bersama` (menolak hasil
  nol-semua).
- `uji_irisan1.py` — vektor §5.2 + uji iterasi 1 & 1.000
  putaran, byte-exact.
- `uji_irisan2.py` — contoh DH §6.1 dua sisi; penolakan
  orde-rendah.
- `uji_irisan3.py` — diferensial acak vs `cryptography`.
- `CATATAN.md` — konsep inti dan temuan.
- `RENCANA.md` — rencana irisan dan pagar selesai.

## Bukti

- **88 cek, semua lulus**, termasuk uji iterasi 1.000
  putaran RFC 7748 §5.2 yang cocok byte-exact di ujung
  rantainya, dan contoh Alice/Bob §6.1 yang menghasilkan
  rahasia bersama yang sama dari kedua sisi.

## Menjalankan uji

```bash
python3 -m venv venv && venv/bin/pip install cryptography
venv/bin/python uji_irisan1.py
venv/bin/python uji_irisan2.py
venv/bin/python uji_irisan3.py
```

## Contoh pakai

```python
import os
from x25519ku import kunci_publik, rahasia_bersama

privat = os.urandom(32)
publik = kunci_publik(privat)
# ... tukar `publik` dengan kunci publik lawan ...
rahasia = rahasia_bersama(privat, publik_lawan)  # turunkan lagi via KDF
```
