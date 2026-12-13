# Babelii

[English](README.md) · **Bahasa Indonesia**

Babelii adalah platform PPOB dan perdagangan Indonesia yang dikelola PT Data Infra Ekselen dengan nama dagang Diofis Enterprise.

Hubungkan agen AI untuk mencari pulsa, paket data, token PLN, isi saldo dompet digital, dan pembayaran tagihan. Pencarian marketplace juga membantu menemukan barang, makanan, jasa, serta voucher hotspot dari vendor.

[Panduan koneksi](https://babelii.diofis.net/ai) · [Plugin Hermes](https://github.com/diofis-enterprise/babelii-hermes)

**Rujukan resmi produk:** [Situs Babelii](https://babelii.diofis.net/) · [Tentang Babelii](https://babelii.diofis.net/about) · [Profil Babelii di Diofis Enterprise](https://diofis.net/id/babelii) · [Babelii di Product Hunt](https://www.producthunt.com/products/babelii).

Babelii adalah identitas produk dan unit usaha, sedangkan Diofis Enterprise (PT Data Infra Ekselen) adalah pengelolanya. Babelii Commerce, Account, dan Support merupakan koneksi berbeda ke platform yang sama, bukan perusahaan terpisah. Repositori ini mendokumentasikan layanan MCP yang dihosting, bukan kode sumber seluruh platform Babelii.

## Mulai dengan Babelii

Jika klien AI Anda mendukung konektor MCP jarak jauh melalui **Streamable HTTP**, gunakan alamat publik utama Babelii:

    https://babelii.diofis.net/mcp

Satu koneksi mencakup belanja tamu untuk produk PPOB Indonesia, artikel bantuan resmi, pelacakan pesanan, dan tiket dukungan. Koneksi ini tidak memerlukan akun atau kunci API Babelii. Pesanan tamu dibayar lewat tautan setelah pembeli menyetujui pesanan.

Di LobeHub, pasang [Babelii](https://lobehub.com/mcp/diofis-enterprise-babelii-mcp). Untuk pemasangan manual, gunakan alamat yang sama. [Panduan LobeHub](https://babelii.diofis.net/ai/lobehub).

### Konfigurasi terminal dan JSON

Codex CLI:

    codex mcp add babelii --url https://babelii.diofis.net/mcp
    codex mcp list

Claude Code:

    claude mcp add --transport http --scope user babelii https://babelii.diofis.net/mcp
    claude mcp list

Gemini CLI:

    gemini mcp add --transport http --scope user babelii https://babelii.diofis.net/mcp
    gemini mcp list

### Konfigurasi JSON

Untuk klien yang menerima mcpServers dengan transport HTTP eksplisit:

    {
      "mcpServers": {
        "babelii": {
          "type": "http",
          "url": "https://babelii.diofis.net/mcp"
        }
      }
    }

Lihat [panduan koneksi](https://babelii.diofis.net/ai#cli) untuk langkah khusus tiap klien. Pengguna Hermes dapat memasang [plugin portabel yang sudah tersedia](https://github.com/diofis-enterprise/babelii-hermes), yang menyertakan alur pembelian.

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

Buka sesi baru setelah konektor ditambahkan, periksa alat yang tersedia, lalu minta:

> Gunakan Babelii untuk mencari paket data Telkomsel dengan masa berlaku satu minggu. Tampilkan harga dan kuota data, lalu tunggu saya memilih.

Untuk pengujian koneksi sederhana:

> Gunakan search_products dari Babelii untuk mencari DANA. Tampilkan nama produk dan harganya. Jangan menyiapkan atau membuat pesanan.

Agen yang terhubung menampilkan hasil katalog dari alat. Harga, ketersediaan, dan batas pembelian mengikuti layanan aktif.

[Panduan acceptance developer](docs/developer-acceptance.md): discovery baca saja, manifest kapabilitas dan skenario transaksi sintetis. Bukan sandbox publik atau bukti eksekusi aktif.

## Alur pembelian

1. Cari produk dan pilih penawaran.
2. Berikan informasi penerima yang diwajibkan produk tersebut.
3. Agen memanggil prepare_purchase dan menampilkan produk, penerima, harga, metode pembayaran, dan ketentuan yang berlaku.
4. Setujui ringkasan sebelum agen memanggil execute_purchase.
5. Pembeli tamu menerima tautan pembayaran Babelii. Pemenuhan pesanan dimulai setelah pembayaran selesai, dan tautan pelacakan menampilkan hasilnya.

Listing marketplace menjelaskan jalur pemesanan yang didukung melalui field seperti order_via dan buy_url. Ikuti jalur tersebut untuk setiap listing.

## Alat

Layanan aktif saat ini menyediakan alat publik berikut:

| Alat | Kegunaan |
| --- | --- |
| discover_babelii | Menemukan informasi layanan, cakupan izin yang tersedia, dan asal koneksi. |
| search_products | Mencari produk platform yang dapat dipesan. |
| get_product | Membaca detail berdasarkan referensi produk. |
| search_marketplace | Menelusuri listing vendor. |
| ask_abel | Meminta bantuan penasihat produk Babelii dalam memilih produk. |
| search_help | Mencari artikel bantuan resmi Babelii. |
| prepare_purchase | Menyiapkan penawaran untuk persetujuan pembeli. |
| inquire_purchase | Memeriksa tagihan atau penerima apabila diperlukan. |
| execute_purchase | Membuat pesanan yang telah disiapkan setelah konfirmasi pembeli. |
| purchase_status | Memeriksa pesanan menggunakan referensi yang didukung. |
| renew_purchase | Memperbarui penawaran yang belum dieksekusi. |
| contact_support | Membuka tiket dukungan atas permintaan pembeli. |
| reply_ticket | Menambahkan informasi pada tiket dukungan. |
| ticket_status | Membaca status dan balasan tiket. |

Server juga menyediakan resource kebijakan dan prompt alur kerja. Klien menemukan alat, skema, dan anotasi yang berlaku saat koneksi dibuat.

## Dengan akun Babelii

Pelanggan yang ingin agen menggunakan saldo Babelii atau membaca informasi akun sesuai izin dapat menghubungkan **Babelii Account** menggunakan OAuth:

    https://babelii.diofis.net/mcp/account/

Account mendukung OAuth 2.1 authorization code dengan PKCE S256, DCR, dan dokumen metadata client ID. Tinjau izin yang terpisah dan batas belanja pada halaman persetujuan; pemilik dapat mengelola dan mencabut koneksi. Token Bearer pribadi merupakan alternatif untuk klien tanpa OAuth. Pesanan akun mengikuti metode pembayaran pada ringkasan yang disetujui, dengan tetap tunduk pada izin dan ketersediaan fungsi eksekusi. Listing LobeHub menggunakan endpoint publik utama. Entri MCP Registry dan konfigurasi Commerce mandiri menggunakan endpoint khusus Commerce.

[Autentikasi, izin dan kontrol belanja](docs/account.md#autentikasi-izin-dan-kontrol-belanja) · [Metadata resource OAuth yang dilindungi](https://babelii.diofis.net/.well-known/oauth-protected-resource/mcp/account)

[Panduan koneksi akun](https://babelii.diofis.net/ai#account)

## Data dan izin

Panggilan alat dikirim ke babelii.diofis.net. Pemesanan mengirim informasi pembeli dan penerima yang diperlukan untuk pemenuhan. Pencarian katalog dapat dicoba tanpa memberikan nomor pribadi penerima.

Pertahankan prompt persetujuan klien untuk tindakan yang menyiapkan pembelian, membuat pesanan, atau menulis pesan dukungan. Tautan pembayaran dibuka di browser pembeli. Baca kebijakan yang berlaku sebelum bertransaksi:

- [Privasi](https://babelii.diofis.net/privacy-policy)
- [Syarat layanan](https://babelii.diofis.net/terms-of-service)
- [Kebijakan pengembalian dana](https://babelii.diofis.net/return-policy)
- [Dukungan](https://babelii.diofis.net/contact)

## Repository dan versi

Repository ini menerbitkan konfigurasi koneksi, metadata marketplace, dan dokumentasi layanan yang dihosting.

- **mcp.json** menyediakan contoh koneksi klien.
- **lhm.plugin.json** dibangkitkan oleh LobeHub Market CLI resmi dari endpoint publik gabungan. File tersebut memuat endpoint beserta deklarasi alat, resource, dan prompt yang ditemukan.
- **server.json** mendeskripsikan entri MCP Registry net.diofis/babelii yang sudah ada.
- **assets/babelii.png** adalah logo resmi produk.

Versi entri MCP Registry adalah **1.1.2**. Server card layanan dan deklarasi LobeHub berada pada versi **1.7.0** saat diterbitkan. Revisi metadata registry dan revisi layanan dikelola secara terpisah.

[Server card aktif](https://babelii.diofis.net/mcp/commerce/server-card) · [Registry resmi](https://registry.modelcontextprotocol.io/v0.1/servers?search=net.diofis%2Fbabelii&version=latest)

Pemelihara: **Diofis Enterprise / PT Data Infra Ekselen**. File repository berlisensi MIT. Layanan dan transaksi mengikuti kebijakan yang ditautkan di atas.
