# Babelii Commerce

Public product search, marketplace browsing, purchase preparation and confirmed ordering. Guest orders use a payment link.

Pencarian produk dan marketplace, penyiapan serta pemesanan dengan persetujuan pembeli. Pembeli tamu membayar lewat tautan.

## Connect

    https://babelii.diofis.net/mcp/commerce/

Transport: Streamable HTTP.

This endpoint does not require a Babelii login. Use its [JSON configuration](../configs/commerce.json) in a compatible client.

    codex mcp add babelii-commerce --url https://babelii.diofis.net/mcp/commerce/

## Tools

- **discover_babelii**
- **search_products**
- **get_product**
- **search_marketplace**
- **ask_abel**
- **prepare_purchase**
- **inquire_purchase**
- **create_guest_payment_link**
- **purchase_status**
- **renew_purchase**
- **contact_support**
- **reply_ticket**
- **ticket_status**

This list describes the Commerce interface in the 1.7.1 source contract. Clients must use the tool names, schemas and annotations advertised by their actual connection. This guide does not establish which revision is deployed.

## Try it

> Search DANA products with search_products. Show names and prices. Do not prepare or place an order.

Use `prepare_purchase` to obtain a quote, then present the product, masked destination, quoted amount and payment method for the buyer’s explicit approval. After approval of the unchanged, unexpired quote and acceptance of the terms, use the listed `create_guest_payment_link` tool with the returned `intent_id` and `quote_version`, `confirmed=true`, `terms_accepted=true`, and an offered `channel` only if the buyer selected it. Do not send account-only payment options. The result creates an unpaid order and payment link, not a payment or fulfilled product. Hand the returned `payment_url` to the buyer. If execution is uncertain, inspect the existing intent with `purchase_status` rather than creating a replacement order.

For listings found through `search_marketplace`, follow each result’s `order_via` and `buy_url`.

## Troubleshooting

If tools do not appear, check the HTTP endpoint, connection status, and whether your current agent has the connector enabled. Reopen the session after changing configuration. For the account endpoint, review the OAuth state and granted scopes.

[Connection guide](https://babelii.diofis.net/en/ai) · [Privacy](https://babelii.diofis.net/en/privacy-policy) · [Terms](https://babelii.diofis.net/en/terms-of-service) · [All endpoints](../README.md#dedicated-endpoints)
