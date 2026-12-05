# One Line to Your Past Self Before That Trade

Competition: `u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966`
Pot: $2.00 (juara 1 $1.00, juara 2 $0.60, juara 3 $0.40), tenggat 6 Des 2026 16:25 WIB.
30 entri sudah masuk saat build.

## Entri

> That 100x leverage button you're about to press is not a trade, it's a donation — close the app and keep your rent money.

121 karakter, 24 kata, satu baris.

## Kenapa baris ini memenuhi brief

- **Satu momen spesifik**: jari yang hendak menekan tombol leverage 100x — bukan nasihat trading generik, melainkan peringatan tepat sebelum SATU trade.
- **Brutal dan lucu**: "not a trade, it's a donation" membingkai ulang trade itu sebagai sumbangan; punchline mendarat di tengah baris, nasihat menutup di akhir ("keep your rent money").
- **Taruhan konkret**: uang sewa disebut namanya — kerugiannya nyata, bukan abstrak.
- **Orisinal**: bukan tiruan entri yang sudah masuk (tidak memakai "Don't open that 100x LUNA long" atau varian dekatnya); tidak menyebut nama koin apa pun, trade-nya adalah leverage itu sendiri.

## Reproduksi deterministik

`main.py` (Python 3, stdlib saja, tanpa jaringan) menulis baris entri ke
`/output/entry.txt` (atau path yang diberikan sebagai argumen). Dijalankan 2x,
hasil byte-identik (SHA-256 `5d93c187d23c9cde3f6ec75c8481f9ed6832031d503ddc0627d6dabbd1aac183`).

```sh
python3 main.py /output/entry.txt
```

## Validation

`main.py` memvalidasi entri sebelum menulis lewat `validate_entry()`: satu
baris, tidak kosong, UTF-8 valid, maksimal 280 karakter. Entri ini lolos
semua cek (121 karakter, 24 kata, satu baris) dan output byte-identik
dengan build awal (SHA-256
`5d93c187d23c9cde3f6ec75c8481f9ed6832031d503ddc0627d6dabbd1aac183`).

## Status

Repo GitHub publik dibuat dan push; kit check/bundle/submit menyusul.
