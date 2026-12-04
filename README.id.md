# Babelii MCP

Babelii adalah platform PPOB dan perdagangan Indonesia yang dikelola PT Data Infra Ekselen dengan nama dagang Diofis Enterprise.

Hubungkan agen AI untuk mencari pulsa, paket data, token PLN, isi saldo dompet digital, dan pembayaran tagihan. Pencarian marketplace juga membantu menemukan barang, makanan, jasa, serta voucher hotspot dari vendor.

[Panduan koneksi](https://babelii.diofis.net/ai) · [Dokumentasi lengkap dan daftar alat](README.md)

## Pilih endpoint

| Endpoint | Autentikasi | Kegunaan |
| --- | --- | --- |
| [Babelii Commerce](docs/commerce.md) | Tanpa login | Pencarian produk dan marketplace, penyiapan serta pemesanan dengan persetujuan pembeli. Pembeli tamu membayar lewat tautan. |
| [Babelii Account](docs/account.md) | OAuth 2.1 + PKCE S256; alternatif token Bearer pribadi | Alat Commerce dan operasi akun sesuai izin, batas belanja yang ditetapkan pemilik, serta akses yang dapat dicabut. |
| [Babelii Support](docs/support.md) | Tanpa login | Artikel bantuan resmi, rekomendasi produk, pemeriksaan pesanan, dan tiket dukungan. |
| [Babelii Marketplace & Help for Claude](docs/claude.md) | Tanpa login | Pencarian barang fisik, artikel bantuan, status pesanan, dan tiket untuk konektor Claude. |
| [Babelii Marketplace & Help for ChatGPT](docs/openai.md) | Tanpa login | Pencarian barang fisik, artikel bantuan, status pesanan, dan tiket untuk konektor ChatGPT. |

Inventaris endpoint ada di **endpoints.json**, dengan konfigurasi per endpoint di **configs/** dan panduan di **docs/**. File default **mcp.json** dan **server.json** menjelaskan Commerce. Manifest LobeHub **lhm.plugin.json** memakai endpoint publik gabungan.

Repo [babelii-hermes](https://github.com/diofis-enterprise/babelii-hermes) menyediakan plugin dan skill khusus Hermes. Repo ini mendokumentasikan layanan Babelii untuk klien MCP umum. [Skill pembelian publik](https://babelii.diofis.net/ai/skill.md) menjelaskan alur penggunaan.

Tombol Install di [Babelii MCP](https://lobehub.com/mcp/diofis-enterprise-babelii-mcp) menyambungkan pencarian produk, belanja tamu, pemeriksaan pesanan, dan artikel bantuan resmi. Tambahkan Babelii Account secara terpisah melalui OAuth untuk mengakses akun.

## Sambungkan dari terminal

Gunakan klien yang mendukung MCP jarak jauh dengan Streamable HTTP. Endpoint Commerce publik bisa digunakan tanpa akun atau token Babelii.

Codex CLI:

    codex mcp add babelii-commerce --url https://babelii.diofis.net/mcp/commerce/
    codex mcp list

Claude Code:

    claude mcp add --transport http --scope user babelii-commerce https://babelii.diofis.net/mcp/commerce/
    claude mcp list

Gemini CLI:

    gemini mcp add --transport http --scope user babelii-commerce https://babelii.diofis.net/mcp/commerce/
    gemini mcp list

[Panduan lengkap LobeHub](https://babelii.diofis.net/ai/lobehub).

Untuk memasang konektor LobeHub secara manual, gunakan alamat Streamable HTTP berikut.

    https://babelii.diofis.net/mcp

Panduan LobeHub juga menjelaskan pemasangan konektor khusus Support dan cara memberi izin ke konektor Account.

Untuk Hermes, gunakan [plugin Babelii yang sudah tersedia](https://github.com/diofis-enterprise/babelii-hermes).

## Coba pencarian

Buka sesi baru setelah konektor ditambahkan, lalu minta:

> Gunakan search_products dari Babelii Commerce untuk mencari DANA. Tampilkan nama produk dan harganya. Jangan menyiapkan atau membuat pesanan.

Agen yang terhubung menampilkan hasil katalog dari alat. Harga dan ketersediaan mengikuti layanan saat pencarian.

[Panduan acceptance developer](docs/developer-acceptance.md): discovery baca saja, manifest kapabilitas dan skenario transaksi sintetis. Bukan sandbox publik atau bukti eksekusi aktif.

## Alur pembelian

Agen mencari produk, lalu menyiapkan ringkasan berisi produk, nomor tujuan, harga, metode bayar, dan ketentuan yang berlaku. Periksa ringkasan itu sebelum menyetujui pesanan. Pembeli tamu menyelesaikan pembayaran lewat tautan Babelii dan mengikuti hasilnya melalui tautan pelacakan.

Pelanggan yang ingin memakai saldo atau mengizinkan pembacaan informasi akun bisa menggunakan [Babelii Account dengan login OAuth](https://babelii.diofis.net/ai#account). Hak akses dan batasnya mengikuti persetujuan pemilik akun. Babelii Account mendukung OAuth 2.1 authorization code dengan PKCE S256, DCR, dokumen metadata client ID dan token akun pribadi sebagai alternatif. Pelajari [autentikasi, izin dan kontrol belanja](docs/account.md#autentikasi-izin-dan-kontrol-belanja). Koneksi publik tetap tanpa login.

Baca [privasi](https://babelii.diofis.net/privacy-policy), [syarat layanan](https://babelii.diofis.net/terms-of-service), dan [pengembalian dana](https://babelii.diofis.net/return-policy) sebelum bertransaksi.

## Metadata

Repo ini memuat konfigurasi koneksi, dokumentasi, logo, metadata registry server.json, serta deklarasi LobeHub lhm.plugin.json yang dibangkitkan dari endpoint aktif. Versi registry saat diterbitkan adalah 1.1.2 dan versi layanan 1.7.0.

Pemelihara: Diofis Enterprise / PT Data Infra Ekselen.
