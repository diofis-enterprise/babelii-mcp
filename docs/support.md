# Babelii Support

Official help, product advice, order lookup and support tickets.

Artikel bantuan resmi, rekomendasi produk, pemeriksaan pesanan, dan tiket dukungan.

## Connect

    https://babelii.diofis.net/mcp/support/

Transport: Streamable HTTP.

This endpoint does not require a Babelii login. Use its [JSON configuration](../configs/support.json) in a compatible client.

    codex mcp add babelii-support --url https://babelii.diofis.net/mcp/support/

## Tools

- **discover_support**
- **search_help**
- **find_products**
- **order_status**
- **contact_support**
- **reply_ticket**
- **ticket_status**

This list describes the supported connector contract. Clients must use the tools and schemas advertised by their actual connection; this guide does not establish the deployed revision.

## Permissions and scope

Ticket tools can create or update support requests. Obtain the user's approval of the message before sending it. Use `reply_ticket` only for the existing ticket, passing its `reference`, approved `message` and guest `access_code` when required. A reply may reopen a closed ticket. If a write is uncertain, inspect `ticket_status` before any further action; do not blindly retry. This endpoint provides no purchase execution, cancellation or refund execution tools.

For order status, use one supported selector from Babelii. A full tracking link may provide more information than an order number. Keep full tracking links and ticket access codes private. Answer policy questions from the official help results; if no result answers the question, say so. For older staff replies, use `ticket_status` with the same reference/access code, `limit` 1–20 and the returned `next_before_cursor` as `before_cursor`; stop when `has_older=false`. Pagination belongs to the status tool, not the reply tool.

## Troubleshooting

If tools do not appear, check the HTTP endpoint, connection status, and whether your current agent has the connector enabled. Reopen the session after changing configuration. For the account endpoint, review the OAuth state and granted scopes.

[Connection guide](https://babelii.diofis.net/en/ai) · [Privacy](https://babelii.diofis.net/en/privacy-policy) · [Terms](https://babelii.diofis.net/en/terms-of-service) · [All endpoints](../README.md#dedicated-endpoints)
