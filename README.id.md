# Babelii MCP

Babelii adalah platform PPOB dan perdagangan Indonesia yang dikelola PT Data Infra Ekselen dengan nama dagang Diofis Enterprise.

Hubungkan agen AI untuk mencari pulsa, paket data, token PLN, isi saldo dompet digital, dan pembayaran tagihan. Pencarian marketplace juga membantu menemukan barang, makanan, jasa, serta voucher hotspot dari vendor.

[Panduan koneksi](https://babelii.diofis.net/ai) · [Dokumentasi lengkap dan daftar alat](README.md)

## Pilih endpoint

| Endpoint | Autentikasi | Kegunaan |
| --- | --- | --- |
| [Babelii Commerce](docs/commerce.md) | Tanpa login | Pencarian produk dan marketplace, penyiapan serta pemesanan dengan persetujuan pembeli. Pembeli tamu membayar lewat tautan. |
| [Babelii Account](docs/account.md) | OAuth | Alat Commerce dan operasi akun sesuai izin. Persetujuan OAuth menentukan akses akun, pembayaran, serta batas penggunaan. |
| [Babelii Support](docs/support.md) | Tanpa login | Artikel bantuan resmi, rekomendasi produk, pemeriksaan pesanan, dan tiket dukungan. |
| [Babelii Marketplace & Help for Claude](docs/claude.md) | Tanpa login | Pencarian barang fisik, artikel bantuan, status pesanan, dan tiket untuk konektor Claude. |
| [Babelii Marketplace & Help for ChatGPT](docs/openai.md) | Tanpa login | Pencarian barang fisik, artikel bantuan, status pesanan, dan tiket untuk konektor ChatGPT. |

Inventaris endpoint ada di **endpoints.json**, dengan konfigurasi per endpoint di **configs/** dan panduan di **docs/**. File default **mcp.json**, **server.json**, dan **lhm.plugin.json** menjelaskan Commerce yang sudah terdaftar di LobeHub.

Repo [babelii-hermes](https://github.com/diofis-enterprise/babelii-hermes) menyediakan plugin dan skill khusus Hermes. Repo ini mendokumentasikan layanan Babelii untuk klien MCP umum. [Skill pembelian publik](https://babelii.diofis.net/ai/skill.md) menjelaskan alur penggunaan.

LobeHub mengikat setiap listing ke repo terpisah. [Babelii MCP](https://lobehub.com/mcp/diofis-enterprise-babelii-mcp) memakai Commerce dan terikat ke repo ini. [Babelii Support](https://lobehub.com/mcp/diofis-enterprise-babelii-support) memakai Support dan terikat ke [repo khusus metadata](https://github.com/diofis-enterprise/babelii-support). Manifest sumber Support tetap ada di listings/support/. Untuk Account, gunakan konfigurasi manual di atas dan login OAuth.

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

Di LobeHub, tambahkan koneksi MCP jarak jauh menggunakan alamat berikut:

    https://babelii.diofis.net/mcp/commerce/

Untuk Hermes, gunakan [plugin Babelii yang sudah tersedia](https://github.com/diofis-enterprise/babelii-hermes).

## Coba pencarian

Buka sesi baru setelah konektor ditambahkan, lalu minta:

> Gunakan search_products dari Babelii Commerce untuk mencari DANA. Tampilkan nama produk dan harganya. Jangan menyiapkan atau membuat pesanan.

Agen yang terhubung menampilkan hasil katalog dari alat. Harga dan ketersediaan mengikuti layanan saat pencarian.

## Alur pembelian

Agen mencari produk, lalu menyiapkan ringkasan berisi produk, nomor tujuan, harga, metode bayar, dan ketentuan yang berlaku. Periksa ringkasan itu sebelum menyetujui pesanan. Pembeli tamu menyelesaikan pembayaran lewat tautan Babelii dan mengikuti hasilnya melalui tautan pelacakan.

Pelanggan yang ingin memakai saldo atau mengizinkan pembacaan informasi akun bisa menggunakan [Babelii Account dengan login OAuth](https://babelii.diofis.net/ai#account). Hak akses dan batasnya mengikuti persetujuan pemilik akun.

Baca [privasi](https://babelii.diofis.net/privacy-policy), [syarat layanan](https://babelii.diofis.net/terms-of-service), dan [pengembalian dana](https://babelii.diofis.net/return-policy) sebelum bertransaksi.

## Metadata

Repo ini memuat konfigurasi koneksi, dokumentasi, logo, metadata registry server.json, serta deklarasi LobeHub lhm.plugin.json yang dibangkitkan dari endpoint aktif. Versi registry saat diterbitkan adalah 1.1.2 dan versi layanan 1.7.0.

Pemelihara: Diofis Enterprise / PT Data Infra Ekselen.
