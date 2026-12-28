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

Account tools follow the scopes you granted. The server challenges anonymous requests with HTTP 401 and OAuth resource metadata. The account can authorize balance-funded orders and access to its own information. Read-only account grants and ordering grants are separate. Check the actual summary for the payment method before approving a purchase. Use only the tools and fields advertised for the current grant; do not infer ordering permission from account-data access or account-data access from an ordering grant.

## Authentication, permissions and spending controls

Babelii Account is the authenticated MCP surface of Babelii's Indonesian PPOB platform. The existing authorization service supports the OAuth 2.1 authorization code flow with Proof Key for Code Exchange (**PKCE S256**, not plain). The client discovers the authorization server, registers through Dynamic Client Registration (DCR) or a supported Client ID Metadata Document, and uses access and refresh tokens. For a client without OAuth support, an owner-issued personal Bearer token is an alternative.

| Layer | Account access |
| --- | --- |
| Discovery | [OAuth protected resource metadata (RFC 9728)](https://babelii.diofis.net/.well-known/oauth-protected-resource/mcp/account) and [authorization server metadata (RFC 8414)](https://babelii.diofis.net/.well-known/oauth-authorization-server). |
| Permissions | `commerce:read` for catalogue access, `commerce:order` for ordering, `account:read` for read-only account information, and optional ticket-management scope (`can_ticket` / TicketDesk) where explicitly granted. Combined permissions can be approved on one connection; tickets requiring staff handling are reviewed by staff before being exposed to agents. |
| Owner controls | Review permissions and spending limits per order, per hour and per day; manage and revoke connections in **AI agent tokens**. |
| Transaction consent | Review the prepared product, recipient, total and payment method. Ordering requires the applicable permissions, enabled execution, backend limits and explicit buyer approval. |

OAuth does not automatically grant ordering privileges or access to balance information. Never share a personal token in a chat, repository or support ticket. Use the official login page and keep credentials in the client. Discovery metadata describes the supported interface, not proof of a working session.

### Autentikasi, izin dan kontrol belanja

Babelii Account mendukung OAuth 2.1 authorization code dengan PKCE S256, pendaftaran klien dinamis (DCR), dokumen metadata client ID dan pembaruan token. Token akun pribadi (Bearer) adalah alternatif untuk klien tanpa OAuth. Izin katalog, pemesanan, data akun hanya baca, dan pengelolaan tiket (`can_ticket` / TicketDesk) bersifat terpisah dan dapat digabungkan dalam satu sambungan sesuai persetujuan; tiket tertentu ditinjau staf terlebih dahulu sebelum dapat dibaca agen. Pemilik akun meninjau batas per pesanan, per jam dan per hari, serta dapat mencabut akses melalui AI agent tokens. Autentikasi tidak menggantikan persetujuan atas rincian pembelian. Rujukan teknis adalah kedua dokumen metadata HTTPS pada tabel di atas.

Commerce, Support dan koneksi publik LobeHub tetap tidak memerlukan akun Babelii. Konektor Marketplace & Help untuk ChatGPT dan Claude memiliki cakupan tersendiri, bukan akses saldo atau pemesanan Account.

## Troubleshooting

If tools do not appear, check the HTTP endpoint, connection status, and whether your current agent has the connector enabled. Reopen the session after changing configuration. For the account endpoint, review the OAuth state and granted scopes.

[Connection guide](https://babelii.diofis.net/en/ai) · [Security](https://babelii.diofis.net/en/security) · [Privacy](https://babelii.diofis.net/en/privacy-policy) · [Terms](https://babelii.diofis.net/en/terms-of-service) · [All endpoints](../README.md#dedicated-endpoints)
