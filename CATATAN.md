# Catatan — Build 39: X25519 (RFC 7748)

## Konsep inti

- Curve25519 dalam bentuk Montgomery hanya membutuhkan
  koordinat-u: tangga Montgomery memelihara dua titik yang
  selisihnya tetap titik masukan, sehingga penambahan
  diferensial berjalan tanpa koordinat-y dan tanpa inversi
  sampai satu inversi terakhir.
- Clamping membuat setiap 32 byte acak menjadi kunci sah:
  tiga bit terbawah dibersihkan (skalar kelipatan kofaktor
  8, menetralkan titik orde-kecil lawan), bit 254 dipasang
  (panjang skalar seragam 255 langkah).
- Karena kofaktornya 8, kunci publik lawan yang berorde
  rendah memaksa hasil ke titik tak-hingga — terenkode
  sebagai 32 byte nol. Itulah satu-satunya "jebakan" DH di
  sini, dan pemeriksaannya murah: hasil nol = tolak.

## Temuan

- Uji iterasi §5.2 adalah wasit paling kejam untuk tangga:
  1.000 pemanggilan berantai, satu bit saja meleset di
  langkah mana pun dan nilai akhir pada iterasi ke-1.000
  berubah total. Lulus byte-exact dalam ±2 detik Python
  murni (1 juta iterasi resmi tidak dijalankan — di
  Python murni itu ±35 menit; dicatat terbuka).
- Bit puncak koordinat-u WAJIB ditopeng saat dekode
  (vektor 2 §5.2 memasangnya dengan sengaja) — tanpa
  penopengan, tangga menaiki titik yang salah secara
  diam-diam.
- Nilai u non-kanonik (>= p) diterima RFC; mereduksinya
  mod p di dekode setara karena semua aritmetika tangga
  memang mod p.
- cswap di sini bercabang biasa. RFC menulisnya sebagai
  pertukaran tanpa cabang karena waktu eksekusi yang
  bergantung pada bit skalar membocorkan kunci — di
  README dan docstring dinyatakan terus terang bahwa
  build ini bukan constant-time.

## Hasil uji

- Irisan 1: 4 cek — dua vektor §5.2 byte-exact + iterasi
  ke-1 dan ke-1.000 byte-exact.
- Irisan 2: 9 cek — contoh DH §6.1 lengkap (kedua kunci
  publik + rahasia bersama dari dua sisi); u = 0 dan u = 1
  menghasilkan nol di fungsi mentah dan ditolak lapisan
  protokol; panjang salah ditolak.
- Irisan 3: 75 cek — 25 kunci acak: kunci publik dan
  rahasia bersama identik dengan `cryptography`, plus
  simetri DH di dalam implementasi sendiri.

Total: **88 cek, semua lulus.**
