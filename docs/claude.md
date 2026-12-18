# Babelii Marketplace & Help for Claude

Physical-goods discovery, approved help, order status and support tickets for the Claude connector.

Pencarian barang fisik, artikel bantuan, status pesanan, dan tiket untuk konektor Claude.

## Directory publication checklist

- Preserve the existing Marketplace & Help connector and its scope.
- Separate the main public MCP endpoint from the dedicated Claude adapter.
- Verify directory URL, listing type, endpoint and public visibility before advertising a directory installation link; do not infer a plugin bundle from the slug.
- Keep both existing entries unchanged in the directory; no endpoint, manifest, tool or authorization changes.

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
