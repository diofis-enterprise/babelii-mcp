# Developer acceptance guide — Babelii MCP

This extends the [Account guide](account.md) and [Commerce guide](commerce.md). Babelii is a hosted Indonesian PPOB and commerce platform. Its public interfaces let developers distinguish catalogue discovery, authorization, transaction preparation, approved execution and recovery. The guide is not a hosted transaction sandbox, a test result or an SLA.

## Read-only onboarding

1. Choose Commerce for public product search, Account for authorized customer operations, or Support for official help. Directory connectors have separate, narrower capabilities. Use the endpoint in the [inventory](../endpoints.json), with Streamable HTTP.
2. Read [Babelii's public developer guide](https://babelii.diofis.net/en/ai), [purchase skill](https://babelii.diofis.net/en/ai/skill.md) and [backend capability manifest](https://babelii.diofis.net/commerce/capabilities). The manifest describes operations and backend scopes; it is not an MCP tool list or a session grant.
3. Inspect your client's active tool list. If discover_babelii is exposed, inspect the connection origin and permissions. Do not infer that a listed tool is executable.
4. If search_products is exposed, search DANA or Telkomsel without a recipient number. Show only actual results; prices and availability are live, not fixtures.
5. Stop before inquiry, prepare_purchase, execute_purchase, top-up or ticket-writing operations. Even preparation may create server-side state; a read-only onboarding check must not do so.

Account discovery starts at the [protected resource metadata](https://babelii.diofis.net/.well-known/oauth-protected-resource/mcp/account) and [authorization server metadata](https://babelii.diofis.net/.well-known/oauth-authorization-server). The existing code supports OAuth 2.1 authorization code with PKCE S256 and separate scopes. Consent, owner-defined limits and revocation are independent of a successful connection. For an OAuth client, registration and token operations are not read-only checks.

## Offline Python and JavaScript client examples

The [offline examples](../examples/offline/) share 17 synthetic review cases. They demonstrate how a client can present the next safe review step when a quote expires, access is missing, a payment method changes, or a transaction outcome is uncertain.

From the root of a reviewed checkout:

```sh
python3 examples/offline/review.py
node examples/offline/review.mjs
```

No dependencies beyond the standard runtimes, environment variables, credentials, network calls, provider interactions, or financial writes are needed. Both scripts read the same local JSON and compare their decisions with the expected fixture labels. Exit code 1 indicates at least one mismatch. The observations are normalized illustrative inputs, not Babelii wire schemas, and the labels are client review states, not backend order states. Even the `ready_for_authorized_review` label does not authorize or execute a purchase. Do not copy these examples into an execution path as an authorization engine; the live tools, consent and Laravel backend remain authoritative.

These examples do not establish live interoperability, backend idempotency, payment settlement, or a hosted sandbox. They are authored candidates and must be run by the reviewer before claiming passing results.

## Transaction acceptance — synthetic scenarios only

The following is a specification for a dedicated, authorized isolated environment with fake catalogue, identities, payment/provider adapters and balances. Do not execute these scenarios against the hosted Babelii service. A public transaction sandbox has not been established by this document.

| Scenario | Expected assertion |
| --- | --- |
| Valid prepared quote | Verify product reference, recipient, amount, payment options, expiry and quote version; no order or debit at preparation. |
| Invalid input or unauthorized actor | Reject according to the selected product and current tool contract; do not expose another actor's intent or create an order. |
| Price/availability/payment change | Require a valid new quote/approval where appropriate; never silently substitute an unapproved payment method. |
| Expired/renewed quote | Check actual expiry, renewal limit and latest quote_version; stale confirmation cannot authorize revised details. |
| Repeated execution of same completed intent | Return original recorded order/outcome; assert one order and one applicable funding event in isolated fixtures. |
| Interrupted or uncertain execution | Preserve original intent/reference; inspect status and reconcile before any retry; never generate replacement intent merely because of a timeout. |
| Payment pending or confirmed | Distinguish settlement from fulfillment; assert fulfillment cannot proceed without required payment authority. |
| Provider failure after settlement | Preserve references and check actual status; apply verified refund/recovery policy, not a second purchase. |
| Revocation, missing scope, exceeded cap | Verify refusal and no unintended financial effect; authentication or a visible tool is not authorization. |
| Support follow-up | In an isolated fixture, check existing ticket authorization, chronological replies, validation and rate limit. Do not assume the tool exists on every directory connector. |

These are desired acceptance checks, not a claim that every scenario has passed. Use the exact current contract and approved fixtures. A public client should not attempt negative authorization against other people's accounts.

## Recovery and transparency

Keep the original intent and order reference secure. The intent is actor-bound; use the current quote version and expiry. A prepared quote is not an order; a payment link is not proof of settlement. Check the final gateway total when additional fees or total_amount are unknown, and obtain the buyer's explicit approval. If payment is already made but delivery is uncertain, inspect the same order and use official support rather than purchasing again. Callback availability depends on the registered connection; status retrieval remains the supported way to inspect results when available.

See [privacy](https://babelii.diofis.net/en/privacy-policy), [refund policy](https://babelii.diofis.net/en/return-policy) and [contact](https://babelii.diofis.net/en/contact). Keep tokens and personal transaction details out of logs and public reports. Send suspected vulnerabilities privately through official contact; do not probe live transactions or other accounts. No public availability or refund-latency commitment is made here.

## Ringkasan Bahasa Indonesia

Mulai dari discovery dan pencarian tanpa nomor tujuan. Manifest kapabilitas backend bukan bukti izin sesi MCP. Untuk Account, periksa metadata OAuth, PKCE S256, scope, persetujuan dan batas yang ditetapkan pemilik. Uji transaksi hanya pada lingkungan terisolasi berizin dengan data sintetis; jangan memanggil prepare/execute, inquiry atau top-up pada layanan publik sebagai uji baca saja. Untuk hasil eksekusi yang belum diketahui, pertahankan intent/referensi asal dan periksa status; jangan membuat transaksi pengganti. Periksa total bayar aktual dan bedakan pelunasan, pemenuhan, dan refund. Daftar skenario di atas adalah kriteria penerimaan, bukan hasil uji atau janji SLA.

[Panduan AI](https://babelii.diofis.net/ai) · [Kebijakan privasi](https://babelii.diofis.net/privacy-policy) · [Pengembalian dana](https://babelii.diofis.net/return-policy) · [Kontak resmi](https://babelii.diofis.net/contact)
