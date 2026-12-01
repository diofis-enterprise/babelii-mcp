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

The list above was checked against the live endpoint. Clients discover the current tool schemas and annotations at connection time.

## Permissions and scope

Ticket tools can create or update support requests. Keep permission prompts enabled and use them when the user asks. These endpoints provide no purchase execution, cancellation or refund execution tools.

For order status, use a reference returned by Babelii. A full tracking link may provide more information than an order number. Keep ticket access codes private. Answer policy questions from the official help results.

## Troubleshooting

If tools do not appear, check the HTTP endpoint, connection status, and whether your current agent has the connector enabled. Reopen the session after changing configuration. For the account endpoint, review the OAuth state and granted scopes.

[Connection guide](https://babelii.diofis.net/en/ai) · [Privacy](https://babelii.diofis.net/en/privacy-policy) · [Terms](https://babelii.diofis.net/en/terms-of-service) · [All endpoints](../README.md#choose-an-endpoint)
