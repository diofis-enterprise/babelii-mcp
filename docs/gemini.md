# Babelii for Gemini CLI

[English](#install) · [Bahasa Indonesia](#bahasa-indonesia)

Babelii is an Indonesian PPOB and commerce platform operated by PT Data Infra Ekselen (Diofis Enterprise). Search pulsa (mobile credit), paket data, PLN electricity tokens, e-wallet top-ups, bill payments and marketplace listings, and access official help.

## Install

```sh
gemini extensions install https://github.com/diofis-enterprise/babelii-mcp
gemini extensions list
```

Start Gemini CLI and use `/mcp` to inspect the discovered servers and tools. The extension registers the existing public Commerce and Support Streamable HTTP endpoints from [endpoints.json](../endpoints.json). No local server, API key or Babelii login is required for these public connections. The extension does not enable trusted tool execution.

Try a read-only request: "Use Babelii Commerce to find Telkomsel data packages. Show prices and allowances; do not prepare or place an order."

For account-specific access, add the existing OAuth endpoint separately:

```sh
gemini mcp add --transport http --scope user babelii-account https://babelii.diofis.net/mcp/account/
```

In the interactive CLI, inspect `/mcp` and use `/mcp auth babelii-account` if authorization is required. Review the consent page and spending permissions. OAuth interoperability must be verified with the installed CLI version; the public extension does not depend on it.

Keep approval prompts enabled. Review the prepared product, recipient, total price and payment method before explicitly confirming an order. Do not retry uncertain purchase executions; check order status or contact support. Guest payment links are completed in the buyer's browser. See [Commerce](commerce.md), [Support](support.md), [Account](account.md) and [official connection guide](https://babelii.diofis.net/en/ai).

Update or uninstall with `gemini extensions update babelii-mcp` or `gemini extensions uninstall babelii-mcp`. Avoid adding duplicate manual aliases for the same public servers.

## Bahasa Indonesia

Pasang ekstensi dengan perintah instalasi di atas. Buka Gemini CLI dan periksa `/mcp`. Koneksi Commerce dan Support menggunakan endpoint publik yang sudah tersedia, tanpa API key atau login Babelii. Untuk akses akun, tambahkan Account secara terpisah dan tinjau izin OAuth.

Contoh aman: "Cari paket data Telkomsel melalui Babelii Commerce, tampilkan harga dan kuota, jangan siapkan atau buat pesanan."

Pertahankan konfirmasi alat. Periksa produk, tujuan, total harga dan metode bayar sebelum menyetujui pesanan. Jangan mengulang eksekusi transaksi yang hasilnya belum pasti; periksa status atau hubungi dukungan. [Panduan Babelii](https://babelii.diofis.net/ai).

## Gallery publication and acceptance

The root [gemini-extension.json](../gemini-extension.json) is the Gemini CLI distribution manifest. Its version is independent of service and MCP Registry versions. The existing LobeHub and registry manifests remain unchanged.

For gallery discovery, the repository owner must ensure the public default branch contains the manifest and add the GitHub topic `gemini-cli-extension`, preserving existing topics. Indexing is external and not guaranteed on a fixed timetable. [Gallery](https://geminicli.com/extensions/browse/) · [Publishing guide](https://geminicli.com/docs/extensions/releasing/) · [Manifest reference](https://geminicli.com/docs/extensions/reference/).

Before claiming client acceptance, install in an isolated Gemini CLI profile, inspect both connections and execute only a read-only catalogue/help query. Do not place real orders or open test tickets. Verify optional Account OAuth separately. Gallery discovery and live CLI interoperability are distinct checks.
