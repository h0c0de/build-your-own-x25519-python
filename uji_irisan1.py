"""Irisan 1 — vektor fungsi §5.2 + uji iterasi RFC 7748."""
import sys

sys.path.insert(0, ".")

from x25519ku import x25519

lulus = 0


def cek(kondisi, pesan):
    global lulus
    assert kondisi, pesan
    lulus += 1


def h(s):
    return bytes.fromhex(s)


# Vektor 1 (u berbit puncak bersih)
cek(x25519(h("a546e36bf0527c9d3b16154b82465edd62144c0ac1fc5a"
             "18506a2244ba449ac4"),
           h("e6db6867583030db3594c1a424b15f7c726624ec26b3353b"
             "10a903a6d0ab1c4c"))
    == h("c3da55379de9c6908e94ea4df28d084f32eccf03491c71f754"
         "b4075577a28552"), "5.2 vektor 1")

# Vektor 2 (bit puncak u terpasang — wajib ditopeng)
cek(x25519(h("4b66e9d4d1b4673c5ad22691957d6af5c11b6421e0ea"
             "01d42ca4169e7918ba0d"),
           h("e5210f12786811d3f4b7959d0538ae2c31dbe7106fc03c3"
             "efc4cd549c715a493"))
    == h("95cbde9476e8907d7aade45cb4b873f88b595a68799fa152e6"
         "f8f7647aac7957"), "5.2 vektor 2")

# Uji iterasi: (k, u) = (X25519(k, u), k), mulai 09 00...00
k = u = (9).to_bytes(32, "little")
for i in range(1, 1001):
    k, u = x25519(k, u), k
    if i == 1:
        cek(k.hex() == "422c8e7a6227d7bca1350b3e2bb7279f7897b8"
                       "7bb6854b783c60e80311ae3079",
            "iterasi 1 byte-exact")
cek(k.hex() == "684cf59ba83309552800ef566f2f4d3c1c3887c4936"
               "0e3875f2eb94d99532c51", "iterasi 1000 byte-exact")

print(f"irisan 1: {lulus} cek lulus")
