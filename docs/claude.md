# Babelii in Claude / Babelii di Claude

## English

Choose the connection for your task. Open its directory page, connect it and enable it in your chat. If the listing is unavailable, add the matching URL as a custom Streamable HTTP connector in Claude. Check the tools available in your session.

| Claude Directory | Manual server URL | What you can do |
| --- | --- | --- |
| [Babelii Main](https://claude.ai/directory/babelii-main) | `https://babelii.diofis.net/mcp` | Find digital products and marketplace goods, check bills, prepare quotes, track orders and send or reply to support tickets. After confirmation and acceptance of terms, guest checkout creates a real unpaid order. Pay separately through the payment link. |
| [Babelii Marketplace & Help](https://claude.ai/directory/babelii) | `https://babelii.diofis.net/mcp/claude/` | Find physical goods, read help, check an existing order, open a ticket and check its status. No Babelii sign-in, checkout, payment or ticket replies. |

Main offers optional sign-in to read your own account summary and order history. Root OAuth does not grant permission to spend your balance. See the [full action and permission guide](https://babelii.diofis.net/en/ai/claude#root-capabilities). If a result is unclear, check the existing order or ticket before trying again.

## Bahasa Indonesia

Buka halaman direktori yang sesuai, hubungkan ke Claude, lalu aktifkan di percakapan. Bila belum muncul, tambahkan alamat yang sesuai sebagai konektor khusus Streamable HTTP. Periksa alat yang tersedia di sesi Anda.

- [Babelii Main](https://claude.ai/directory/babelii-main) · `https://babelii.diofis.net/mcp` untuk mencari produk digital atau barang fisik, cek tagihan, menyiapkan penawaran, melacak pesanan, serta membuka dan membalas tiket. Setelah Anda mengonfirmasi dan menyetujui ketentuan, pesanan tamu dibuat dengan status belum dibayar. Bayar terpisah melalui tautan pembayaran. Login Root opsional hanya untuk membaca ringkasan akun dan riwayat pesanan Anda. Izin ini tidak memberi hak untuk membelanjakan saldo.
- [Babelii Marketplace & Help](https://claude.ai/directory/babelii) · `https://babelii.diofis.net/mcp/claude/` untuk mencari barang fisik, membaca bantuan, mengecek pesanan, membuka tiket, dan memeriksa status tiket tanpa login Babelii. Tidak tersedia pembuatan pesanan, pembayaran, atau balasan tiket.

Jika hasilnya belum jelas, cek pesanan atau tiket yang sudah ada sebelum mencoba lagi. Lihat [panduan pemasangan](https://babelii.diofis.net/ai#hubungkan).

## Marketplace & Help only / Khusus Marketplace & Help

    https://babelii.diofis.net/mcp/claude/

Transport: Streamable HTTP.

This endpoint does not require a Babelii login. Use its [JSON configuration](../configs/claude.json) in a compatible client.

    codex mcp add babelii-claude --url https://babelii.diofis.net/mcp/claude/

### Tools

- **search_physical_goods**
- **search_help**
- **order_status**
- **contact_support**
- **ticket_status**

This list describes the supported connector contract. Clients must use the tools and schemas advertised by their actual connection; this guide does not establish the deployed revision.

### Permissions and scope

The connector can create a support request with the user's approval and read its status. This connector does not expose a ticket-reply tool. If creating a ticket has an uncertain outcome, reconcile the existing request before trying again. This endpoint provides no purchase execution, cancellation or refund execution tools.

For order status, use a reference returned by Babelii. A full tracking link may provide more information than an order number. Keep the returned `access_code` private and use it with the ticket `reference` when checking status. Answer policy questions from the official help results.

This connector is limited to eligible physical-goods discovery and help. It does not support digital-product ordering, account operations or payment execution. Respect the current connector's capabilities and do not attempt to bypass its limits.

### Troubleshooting

If tools do not appear, check the HTTP endpoint, connection status, and whether your current agent has the connector enabled. Reopen the session after changing configuration. Use only the tools available in this connector.

[Connection guide](https://babelii.diofis.net/en/ai) · [Privacy](https://babelii.diofis.net/en/privacy-policy) · [Terms](https://babelii.diofis.net/en/terms-of-service) · [All endpoints](../README.md#dedicated-endpoints)
