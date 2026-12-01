# Babelii Marketplace & Help for Claude

Physical-goods discovery, approved help, order status and support tickets for the Claude connector.

Pencarian barang fisik, artikel bantuan, status pesanan, dan tiket untuk konektor Claude.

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

The list above was checked against the live endpoint. Clients discover the current tool schemas and annotations at connection time.

## Permissions and scope

Ticket tools can create or update support requests. Keep permission prompts enabled and use them when the user asks. These endpoints provide no purchase execution, cancellation or refund execution tools.

For order status, use a reference returned by Babelii. A full tracking link may provide more information than an order number. Keep ticket access codes private. Answer policy questions from the official help results.

This connector focuses on physical goods and help. For digital-product ordering, choose [Commerce](commerce.md), or [Account](account.md) for authorized account operations.

## Troubleshooting

If tools do not appear, check the HTTP endpoint, connection status, and whether your current agent has the connector enabled. Reopen the session after changing configuration. For the account endpoint, review the OAuth state and granted scopes.

[Connection guide](https://babelii.diofis.net/en/ai) · [Privacy](https://babelii.diofis.net/en/privacy-policy) · [Terms](https://babelii.diofis.net/en/terms-of-service) · [All endpoints](../README.md#choose-an-endpoint)
