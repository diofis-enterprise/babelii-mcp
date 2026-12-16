# Babelii Marketplace & Help for ChatGPT

Physical-goods discovery, approved help, order status and support tickets for the ChatGPT connector.

Pencarian barang fisik, artikel bantuan, status pesanan, dan tiket untuk konektor ChatGPT.

## Connect

    https://babelii.diofis.net/mcp/openai/

Transport: Streamable HTTP.

This endpoint does not require a Babelii login. Use its [JSON configuration](../configs/openai.json) in a compatible client.

    codex mcp add babelii-openai --url https://babelii.diofis.net/mcp/openai/

## Tools

- **search_physical_goods**
- **search_help**
- **order_status**
- **contact_support**
- **reply_ticket**
- **ticket_status**

This list describes the supported connector contract. Clients discover the current tool schemas and annotations at connection time; verify that a tool is available in your connection before using it.

## Permissions and scope

Ticket tools can create or update support requests. Obtain the user's approval of the message before sending it. Use `reply_ticket` only on an existing ticket, after the user confirms the exact message. Pass its `reference`, `ticket_key` and `message`; a reply may reopen a closed ticket. If the result is uncertain, check `ticket_status` before any further action; do not blindly retry the write. This endpoint provides no purchase execution, cancellation or refund execution tools.

For order status, use a reference returned by Babelii. A full tracking link may provide more information than an order number. Keep the returned `ticket_key` private. Answer policy questions from the official help results.

This connector is limited to eligible physical-goods discovery and help. It does not support digital-product ordering, account operations or payment execution. Respect the current connector's capabilities and do not attempt to bypass its limits.

## Troubleshooting

If tools do not appear, check the HTTP endpoint, connection status, and whether your current agent has the connector enabled. Reopen the session after changing configuration. Use only the tools available in this connector.

[Connection guide](https://babelii.diofis.net/en/ai) · [Privacy](https://babelii.diofis.net/en/privacy-policy) · [Terms](https://babelii.diofis.net/en/terms-of-service) · [All endpoints](../README.md#dedicated-endpoints)
