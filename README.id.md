# Babelii

Babelii adalah platform PPOB dan perdagangan Indonesia yang dikelola PT Data Infra Ekselen dengan nama dagang Diofis Enterprise.

Hubungkan agen AI untuk mencari pulsa, paket data, token PLN, isi saldo dompet digital, dan pembayaran tagihan. Pencarian marketplace juga membantu menemukan barang, makanan, jasa, serta voucher hotspot dari vendor.

[Panduan koneksi](https://babelii.diofis.net/ai) · [Dokumentasi lengkap dan daftar alat](README.md)

**Rujukan resmi produk:** [Situs Babelii](https://babelii.diofis.net/) · [Tentang Babelii](https://babelii.diofis.net/about) · [Profil Babelii di Diofis Enterprise](https://diofis.net/id/babelii) · [Babelii di Product Hunt](https://www.producthunt.com/products/babelii).

Babelii adalah identitas produk dan unit usaha, sedangkan Diofis Enterprise (PT Data Infra Ekselen) adalah pengelolanya. Babelii Commerce, Account, dan Support merupakan koneksi berbeda ke platform yang sama, bukan perusahaan terpisah. Repositori ini mendokumentasikan layanan MCP yang dihosting, bukan kode sumber seluruh platform Babelii.

## Mulai dengan Babelii

Jika klien AI Anda mendukung konektor MCP jarak jauh melalui **Streamable HTTP**, gunakan alamat publik utama Babelii:

    https://babelii.diofis.net/mcp

Satu koneksi mencakup belanja tamu untuk produk PPOB Indonesia, artikel bantuan resmi, pelacakan pesanan, dan tiket dukungan. Koneksi ini tidak memerlukan akun atau kunci API Babelii. Pesanan tamu dibayar lewat tautan setelah pembeli menyetujui pesanan.

Di LobeHub, pasang [Babelii](https://lobehub.com/mcp/diofis-enterprise-babelii-mcp). Untuk pemasangan manual, gunakan alamat yang sama. [Panduan LobeHub](https://babelii.diofis.net/ai/lobehub).

### Sambungkan dari terminal

Codex CLI:

    codex mcp add babelii --url https://babelii.diofis.net/mcp
    codex mcp list

Claude Code:

    claude mcp add --transport http --scope user babelii https://babelii.diofis.net/mcp
    claude mcp list

Gemini CLI:

    gemini mcp add --transport http --scope user babelii https://babelii.diofis.net/mcp
    gemini mcp list

## Endpoint khusus

| Endpoint | Autentikasi | Kegunaan |
| --- | --- | --- |
| [Babelii Commerce](docs/commerce.md) (`/mcp/commerce/`) | Tanpa login | Pencarian produk dan marketplace, penyiapan serta pemesanan dengan persetujuan pembeli. Pembeli tamu membayar lewat tautan. |
| [Babelii Account](docs/account.md) (`/mcp/account/`) | OAuth 2.1 + PKCE S256; alternatif token Bearer pribadi | Alat Commerce dan operasi akun sesuai izin, batas belanja yang ditetapkan pemilik, serta akses yang dapat dicabut. |
| [Babelii Support](docs/support.md) (`/mcp/support/`) | Tanpa login | Artikel bantuan resmi, rekomendasi produk, pemeriksaan pesanan, dan tiket dukungan. |
| [Babelii Marketplace & Help for Claude](docs/claude.md) | Tanpa login | Pencarian barang fisik, artikel bantuan, status pesanan, dan tiket untuk konektor Claude. |
| [Babelii Marketplace & Help for ChatGPT](docs/openai.md) | Tanpa login | Pencarian barang fisik, artikel bantuan, status pesanan, dan tiket untuk konektor ChatGPT. |

Inventaris endpoint ada di **endpoints.json**, dengan konfigurasi per endpoint di **configs/** dan panduan di **docs/**. File default **mcp.json** dan **server.json** menjelaskan Commerce. Manifest LobeHub **lhm.plugin.json** memakai endpoint publik gabungan.

Repo [babelii-hermes](https://github.com/diofis-enterprise/babelii-hermes) menyediakan plugin dan skill khusus Hermes. Repo ini mendokumentasikan layanan Babelii untuk klien MCP umum. [Skill pembelian publik](https://babelii.diofis.net/ai/skill.md) menjelaskan alur penggunaan.

## Coba pencarian

Buka sesi baru setelah konektor ditambahkan, lalu minta:

> Gunakan search_products dari Babelii untuk mencari DANA. Tampilkan nama produk dan harganya. Jangan menyiapkan atau membuat pesanan.

Agen yang terhubung menampilkan hasil katalog dari alat. Harga dan ketersediaan mengikuti layanan saat pencarian.

[Panduan acceptance developer](docs/developer-acceptance.md): discovery baca saja, manifest kapabilitas dan skenario transaksi sintetis. Bukan sandbox publik atau bukti eksekusi aktif.

## Alur pembelian

Agen mencari produk, lalu menyiapkan ringkasan berisi produk, nomor tujuan, harga, metode bayar, dan ketentuan yang berlaku. Periksa ringkasan itu sebelum menyetujui pesanan. Pembeli tamu menyelesaikan pembayaran lewat tautan Babelii dan mengikuti hasilnya melalui tautan pelacakan.

Pelanggan yang ingin memakai saldo atau mengizinkan pembacaan informasi akun bisa menggunakan [Babelii Account dengan login OAuth](https://babelii.diofis.net/ai#account). Hak akses dan batasnya mengikuti persetujuan pemilik akun. Babelii Account mendukung OAuth 2.1 authorization code dengan PKCE S256, DCR, dokumen metadata client ID dan token akun pribadi sebagai alternatif. Pelajari [autentikasi, izin dan kontrol belanja](docs/account.md#autentikasi-izin-dan-kontrol-belanja). Koneksi publik tetap tanpa login.

Pembaruan layanan dan kebijakan terbaru yang perlu diperhatikan:

- **Akses gabungan pada satu koneksi:** koneksi akun yang disetujui dapat membawa beberapa cakupan (*combined access*) sesuai izin pada halaman persetujuan.
- **Batas & keamanan:** pesanan tamu dan akun baru dapat dikenai batas nominal transaksi; setiap *wallet* dibatasi maksimal **3 permintaan top-up yang sedang menunggu** bersamaan; mengganti email akun mereset status verifikasi sampai dikonfirmasi ulang; tiket dukungan melewati tinjauan staf terlebih dahulu sebelum dapat dibaca agen AI internal.
- **Panduan publik & pelacakan:** [Panduan ChatGPT](https://babelii.diofis.net/chatgpt), [Google Chat™](https://babelii.diofis.net/google-chat), dan pelacakan pesanan publik di [`/track/ord`](https://babelii.diofis.net/track/ord).

Baca [privasi](https://babelii.diofis.net/privacy-policy), [syarat layanan](https://babelii.diofis.net/terms-of-service), dan [pengembalian dana](https://babelii.diofis.net/return-policy) sebelum bertransaksi.

## Metadata

Repo ini memuat konfigurasi koneksi, dokumentasi, logo, metadata registry server.json, serta deklarasi LobeHub lhm.plugin.json yang dibangkitkan dari endpoint aktif. Versi registry saat diterbitkan adalah 1.1.2 dan versi layanan 1.7.0.

Pemelihara: Diofis Enterprise / PT Data Infra Ekselen.
