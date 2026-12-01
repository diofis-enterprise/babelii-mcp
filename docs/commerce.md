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
- **execute_purchase**
- **purchase_status**
- **renew_purchase**
- **contact_support**
- **reply_ticket**
- **ticket_status**

The list above was checked against the live endpoint. Clients discover the current tool schemas and annotations at connection time.

## Try it

> Search DANA products with search_products. Show names and prices. Do not prepare or place an order.

Purchases require the buyer to approve the prepared summary before execute_purchase. For listings found through search_marketplace, follow each result’s order_via and buy_url.

## Troubleshooting

If tools do not appear, check the HTTP endpoint, connection status, and whether your current agent has the connector enabled. Reopen the session after changing configuration. For the account endpoint, review the OAuth state and granted scopes.

[Connection guide](https://babelii.diofis.net/en/ai) · [Privacy](https://babelii.diofis.net/en/privacy-policy) · [Terms](https://babelii.diofis.net/en/terms-of-service) · [All endpoints](../README.md#choose-an-endpoint)
