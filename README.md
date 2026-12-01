# Babelii MCP

Connect your AI agent to Babelii, an Indonesian PPOB and commerce platform operated by PT Data Infra Ekselen under the Diofis Enterprise brand.

Search for mobile credit (pulsa), data packages, PLN electricity tokens, e-wallet top-ups and bill payments. Browse vendor listings for physical goods, food, services and hotspot vouchers through the marketplace tools.

[Connection guide](https://babelii.diofis.net/en/ai) · [Bahasa Indonesia](README.id.md) · [Hermes plugin](https://github.com/diofis-enterprise/babelii-hermes)

## Choose an endpoint

| Endpoint | Authentication | Use it for |
| --- | --- | --- |
| [Babelii Commerce](docs/commerce.md) | No sign-in | Public product search, marketplace browsing, purchase preparation and confirmed ordering. Guest orders use a payment link. |
| [Babelii Account](docs/account.md) | OAuth | Commerce tools plus authorized account operations. OAuth consent controls account access, payment authority and spending limits. |
| [Babelii Support](docs/support.md) | No sign-in | Official help, product advice, order lookup and support tickets. |
| [Babelii Marketplace & Help for Claude](docs/claude.md) | No sign-in | Physical-goods discovery, approved help, order status and support tickets for the Claude connector. |
| [Babelii Marketplace & Help for ChatGPT](docs/openai.md) | No sign-in | Physical-goods discovery, approved help, order status and support tickets for the ChatGPT connector. |

The endpoint inventory is in **endpoints.json**. Each endpoint has its own configuration under **configs/** and a guide under **docs/**. The default **mcp.json**, **server.json**, and **lhm.plugin.json** continue to describe Commerce, the existing LobeHub listing.

The [Hermes repository](https://github.com/diofis-enterprise/babelii-hermes) bundles a Hermes-specific plugin and skills. This repository documents the shared Babelii services for remote MCP clients. The public [buying skill](https://babelii.diofis.net/en/ai/skill.md) provides workflow instructions.

LobeHub binds each listing to a separate repository. [Babelii MCP](https://lobehub.com/mcp/diofis-enterprise-babelii-mcp) uses Commerce and is bound to this repository. [Babelii Support](https://lobehub.com/mcp/diofis-enterprise-babelii-support) uses Support and is bound to the [dedicated metadata repository](https://github.com/diofis-enterprise/babelii-support). The source Support manifest stays in listings/support/. Use the manual configuration above for Account with OAuth.

## Connect to Commerce

Babelii Commerce is a hosted MCP service. Use **Streamable HTTP** with this endpoint:

    https://babelii.diofis.net/mcp/commerce/

The public endpoint accepts connections without a Babelii account or API key. It works with clients supporting remote MCP over Streamable HTTP.

### Codex CLI

    codex mcp add babelii-commerce --url https://babelii.diofis.net/mcp/commerce/
    codex mcp list

### Claude Code

    claude mcp add --transport http --scope user babelii-commerce https://babelii.diofis.net/mcp/commerce/
    claude mcp list

### Gemini CLI

    gemini mcp add --transport http --scope user babelii-commerce https://babelii.diofis.net/mcp/commerce/
    gemini mcp list

### LobeHub

[Complete LobeHub setup guide](https://babelii.diofis.net/en/ai/lobehub)

Add a remote MCP server using the Streamable HTTP endpoint above. Select **Babelii Commerce** if it appears in the marketplace, or enter the endpoint in your custom MCP connection settings.

### JSON configuration

For clients accepting mcpServers with an explicit HTTP transport:

    {
      "mcpServers": {
        "babelii-commerce": {
          "type": "http",
          "url": "https://babelii.diofis.net/mcp/commerce/"
        }
      }
    }

See the [connection guide](https://babelii.diofis.net/en/ai#cli) for client-specific steps. Hermes users can install the [existing portable plugin](https://github.com/diofis-enterprise/babelii-hermes), which includes the buying workflow.

## Try a catalogue search

Start a new session after adding the connection, check its tools, then ask:

> Use Babelii Commerce to find Telkomsel data packages valid for one week. Show the prices and data allowances, and wait for me to choose.

For a simple connection test:

> Use search_products to search for DANA products. Show their names and prices. Do not prepare or place an order.

A working connection returns catalogue results from the tool. Prices, availability and purchase limits follow the live service.

## Buying through an agent

1. Search for a product and choose an offer.
2. Provide the recipient information required by that product.
3. The agent calls prepare_purchase and shows the product, recipient, price, payment method and applicable terms.
4. Approve the summary before the agent calls execute_purchase.
5. Guest buyers receive a Babelii payment link. Fulfilment follows payment settlement, and the tracking link shows the result.

Marketplace listings describe their supported ordering path through fields such as order_via and buy_url. Follow that path for each listing.

## Tools

The live service currently exposes these public tools:

| Tool | Purpose |
| --- | --- |
| discover_babelii | Discover the service, available scopes and connection origin. |
| search_products | Search orderable platform products. |
| get_product | Read details for a product reference. |
| search_marketplace | Browse vendor listings. |
| ask_abel | Ask Babelii's product adviser for help choosing. |
| prepare_purchase | Prepare a quote for buyer approval. |
| inquire_purchase | Look up a bill or recipient when required. |
| execute_purchase | Place a prepared order after buyer confirmation. |
| purchase_status | Check an order using a supported reference. |
| renew_purchase | Refresh an unexecuted quote. |
| contact_support | Open a support ticket at the buyer's request. |
| reply_ticket | Add information to a support ticket. |
| ticket_status | Read ticket status and replies. |

The server also supplies policy resources and workflow prompts. Clients discover current tools, schemas and annotations at connection time.

## With a Babelii account

Customers who want their agent to use their Babelii balance or read authorized account information can connect to **Babelii Account** using OAuth:

    https://babelii.diofis.net/mcp/account/

Review requested permissions and limits on the consent page. Account orders follow the payment method shown in the confirmed summary. The default listing and configuration in this repository connect to the public Commerce endpoint.

[Account connection guide](https://babelii.diofis.net/en/ai#account)

## Data and permissions

Tool calls are sent to babelii.diofis.net. Ordering sends the buyer and recipient information required for fulfilment. A catalogue search can be tried without supplying a personal recipient number.

Keep client approval prompts enabled for actions that prepare purchases, place orders, or write support messages. Payment links open in the buyer's browser. Read the current policies before transacting:

- [Privacy](https://babelii.diofis.net/en/privacy-policy)
- [Terms](https://babelii.diofis.net/en/terms-of-service)
- [Refund policy](https://babelii.diofis.net/en/return-policy)
- [Support](https://babelii.diofis.net/en/contact)

## Repository and versions

This repository publishes connection configuration, marketplace metadata and documentation for the hosted service.

- **mcp.json** provides a client connection example.
- **lhm.plugin.json** is generated by the official LobeHub Market CLI against the live Commerce endpoint. It contains the endpoint plus discovered tool, resource and prompt declarations.
- **server.json** describes the existing net.diofis/babelii MCP Registry entry.
- **assets/babelii.png** is the official product logo.

The MCP Registry entry is version **1.1.2**. The service server card and LobeHub declaration are version **1.7.0** at publication. Registry metadata revisions and service revisions are maintained separately.

[Live server card](https://babelii.diofis.net/mcp/commerce/server-card) · [Official registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=net.diofis%2Fbabelii&version=latest)

Maintainer: **Diofis Enterprise / PT Data Infra Ekselen**. Repository files are MIT licensed. The service and transactions follow the policies linked above.
