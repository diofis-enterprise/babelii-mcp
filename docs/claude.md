# Babelii Marketplace & Help for Claude

Physical-goods discovery, approved help, order status and support tickets for the Claude connector.

Pencarian barang fisik, artikel bantuan, status pesanan, dan tiket untuk konektor Claude.

## Claude connections and directory links / Koneksi dan tautan direktori

| Connection / Koneksi | Scope / Cakupan | Installation / Pemasangan |
| --- | --- | --- |
| Babelii Marketplace & Help | Dedicated physical-goods discovery, help, order status and support tickets; no purchase or payment execution. / Pencarian barang fisik, bantuan, status pesanan dan tiket; tanpa eksekusi pesanan atau pembayaran. | [Claude Directory](https://claude.ai/directory/babelii), endpoint `https://babelii.diofis.net/mcp/claude/` |
| Babelii Main (public root MCP) | General Babelii public connection, including PPOB discovery and guest checkout subject to the advertised tools and buyer confirmation. / Koneksi publik umum, termasuk pencarian PPOB dan checkout tamu sesuai alat yang tersedia dan persetujuan pembeli. | [Manual setup / Pemasangan manual](../README.md#start-with-babelii), endpoint `https://babelii.diofis.net/mcp` |

The dedicated Marketplace & Help listing was visible in the public Claude Directory on 18 December 2026, with five tools and no Babelii sign-in requirement. The owner reported a second listing as published under `https://claude.ai/directory/babelii-main`; the signed-out directory check did not resolve that page or return it in the Babelii search. Its public availability, listing type (connector or plugin), and displayed scope remain unverified. Until verified, use the manual root setup for the main connection rather than advertising the second directory URL as an installation link.

Listing Marketplace & Help terlihat di direktori publik Claude pada 18 Desember 2026, dengan lima alat dan tanpa kewajiban login Babelii. Pemilik melaporkan listing kedua berstatus Published; pemeriksaan tanpa login belum dapat membuka halaman itu atau menemukannya dalam pencarian Babelii. Jenis listing, cakupan yang ditampilkan, dan akses publiknya belum terverifikasi. Sementara itu, gunakan pemasangan manual endpoint utama.

Do not treat the two endpoint scopes as interchangeable. A directory listing is not proof that an Agent Skill or plugin bundle is installed, nor that account permissions or payment execution are available. Keep the existing dedicated connector available; verify the second listing before adding its installation link to public surfaces.

## Connect

    https://babelii.diofis.net/mcp/claude/

Transport: Streamable HTTP.

This endpoint does not require a Babelii login. Use its [JSON configuration](../configs/claude.json) in a compatible client.

    codex mcp add babelii-claude --url https://babelii.diofis.net/mcp/claude/

## Tools

- **search_physical_goods**
- **search_help**
- **order_status**
- **contact_support**
- **ticket_status**

This list describes the supported connector contract. Clients must use the tools and schemas advertised by their actual connection; this guide does not establish the deployed revision.

## Permissions and scope

The connector can create a support request with the user's approval and read its status. This connector does not expose a ticket-reply tool. If creating a ticket has an uncertain outcome, reconcile the existing request before trying again. This endpoint provides no purchase execution, cancellation or refund execution tools.

For order status, use a reference returned by Babelii. A full tracking link may provide more information than an order number. Keep the returned `access_code` private and use it with the ticket `reference` when checking status. Answer policy questions from the official help results.

This connector is limited to eligible physical-goods discovery and help. It does not support digital-product ordering, account operations or payment execution. Respect the current connector's capabilities and do not attempt to bypass its limits.

## Troubleshooting

If tools do not appear, check the HTTP endpoint, connection status, and whether your current agent has the connector enabled. Reopen the session after changing configuration. Use only the tools available in this connector.

[Connection guide](https://babelii.diofis.net/en/ai) · [Privacy](https://babelii.diofis.net/en/privacy-policy) · [Terms](https://babelii.diofis.net/en/terms-of-service) · [All endpoints](../README.md#dedicated-endpoints)
