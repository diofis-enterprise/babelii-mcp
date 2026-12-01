# Babelii Account

Commerce tools plus authorized account operations. OAuth consent controls account access, payment authority and spending limits.

Alat Commerce dan operasi akun sesuai izin. Persetujuan OAuth menentukan akses akun, pembayaran, serta batas penggunaan.

## Connect

    https://babelii.diofis.net/mcp/account/

Transport: Streamable HTTP.

Sign in through the browser authorization flow of an MCP client that supports OAuth. Review the permissions and limits on the Babelii consent page. Credentials are stored by your client.

### Codex CLI

    codex mcp add babelii-account --url https://babelii.diofis.net/mcp/account/
    codex mcp login babelii-account

### Claude Code

    claude mcp add --transport http --scope user babelii-account https://babelii.diofis.net/mcp/account/

Open /mcp and follow the sign-in prompt.

Account tools follow the scopes you granted. The server challenges anonymous requests with HTTP 401 and OAuth resource metadata. The account can authorize balance-funded orders and access to its own information. Read-only account grants and ordering grants are separate. Check the actual summary for the payment method before approving a purchase.

## Troubleshooting

If tools do not appear, check the HTTP endpoint, connection status, and whether your current agent has the connector enabled. Reopen the session after changing configuration. For the account endpoint, review the OAuth state and granted scopes.

[Connection guide](https://babelii.diofis.net/en/ai) · [Privacy](https://babelii.diofis.net/en/privacy-policy) · [Terms](https://babelii.diofis.net/en/terms-of-service) · [All endpoints](../README.md#choose-an-endpoint)
