# Coinpred MCP & API

Read-only crypto market data, on-chain data and model-based analysis for AI assistants and research scripts.

[Coinpred](https://coinpred.com/) runs a remote [MCP](https://modelcontextprotocol.io/) server and a read-only REST API on top of WEEX USDT perpetual data (500+ contracts). Connect Claude, Cursor, VS Code, Windsurf, Codex or any MCP client, and your assistant can read live prices, candles, order books, funding rates, liquidations, sentiment indices and on-chain whale data, or pull Coinpred's Signal Lab and Kronos model outputs for research.

- **MCP endpoint:** `https://coinpred.com/mcp` (Streamable HTTP)
- **REST base URL:** `https://coinpred.com/api/v1`
- **OpenAPI:** [`https://coinpred.com/api/v1/openapi.json`](https://coinpred.com/api/v1/openapi.json)
- **Docs and API keys:** [coinpred.com/developers](https://coinpred.com/developers/)

This repository holds setup guides and examples. The server itself is hosted by Coinpred; there is nothing to install.

> Outputs are market data and model-based reference suggestions for research. They are not investment advice or trade instructions.

## Get an API key

1. Sign in at [coinpred.com](https://coinpred.com/) and open the [Developer Center](https://coinpred.com/developers/).
2. Create a key under **API keys**. Keys start with `cpk_` and are shown once.
3. Send it as `Authorization: Bearer cpk_...` on every request.

Every registered account gets **20 free calls a day**. Members get a higher daily quota (see [pricing](https://coinpred.com/pricing/)). Sentiment, signal-rule and on-chain endpoints are free and need no key.

Quotas reset at 00:00 UTC.

## Connect an MCP client

Replace `cpk_YOUR_KEY` with your key. Ready-to-copy files are in [`mcp/`](mcp/).

**Claude Code**

```bash
claude mcp add --transport http coinpred https://coinpred.com/mcp \
  --header "Authorization: Bearer cpk_YOUR_KEY"
```

**Cursor** (`~/.cursor/mcp.json`)

```json
{
  "mcpServers": {
    "coinpred": {
      "url": "https://coinpred.com/mcp",
      "headers": { "Authorization": "Bearer cpk_YOUR_KEY" }
    }
  }
}
```

**VS Code** (`.vscode/mcp.json`)

```json
{
  "servers": {
    "coinpred": {
      "type": "http",
      "url": "https://coinpred.com/mcp",
      "headers": { "Authorization": "Bearer cpk_YOUR_KEY" }
    }
  }
}
```

**Claude Desktop** (`claude_desktop_config.json`, through `mcp-remote`)

```json
{
  "mcpServers": {
    "coinpred": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://coinpred.com/mcp", "--header", "Authorization:${AUTH_HEADER}"],
      "env": { "AUTH_HEADER": "Bearer cpk_YOUR_KEY" }
    }
  }
}
```

**Windsurf** (`~/.codeium/windsurf/mcp_config.json`)

```json
{
  "mcpServers": {
    "coinpred": {
      "serverUrl": "https://coinpred.com/mcp",
      "headers": { "Authorization": "Bearer cpk_YOUR_KEY" }
    }
  }
}
```

**Codex CLI** (`~/.codex/config.toml`)

```toml
[mcp_servers.coinpred]
url = "https://coinpred.com/mcp"
http_headers = { "Authorization" = "Bearer cpk_YOUR_KEY" }
```

Gemini CLI, Cline and other clients: see [`mcp/`](mcp/) or the [Developer Center](https://coinpred.com/developers/#mcp).

### Try these prompts

- "Use Coinpred Signal Lab to analyze BTCUSDT on the 1h chart. Give the direction, up-probability and the main reasons."
- "Read the last 500 15-minute candles for ETHUSDT and compute RSI and ATR. Describe the current volatility regime."
- "Compare current funding rates and open interest for BTC, ETH and SOL. Which side looks more crowded?"
- "Summarize the last 24 hours of whale transfers and exchange netflows for BTC and ETH."

## Tools

Each MCP tool maps to one REST endpoint under `https://coinpred.com/api/v1`.

### Market data (WEEX USDT perpetuals)

| MCP tool | REST endpoint | What it returns |
|----------|---------------|-----------------|
| `list_symbols` | `GET /markets/symbols` | Tradable symbols, filter with `q` |
| `get_ticker` | `GET /markets/ticker` | Last price, 24h change and volume |
| `get_klines` | `GET /markets/klines` | Candles with taker-buy volume |
| `get_orderbook` | `GET /markets/orderbook` | Bids and asks |
| `get_trades` | `GET /markets/trades` | Recent trades |
| `get_funding` | `GET /markets/funding` | Funding rate and premium history |
| `get_open_interest` | `GET /markets/open-interest` | Current open interest |
| `get_liquidation_map` | `GET /markets/liquidation-map` | Estimated liquidation levels |
| `get_order_flow` | `GET /markets/order-flow` | Order flow and CVD |
| `get_indicators` | `GET /markets/indicators` | Technical indicator suite |
| `get_liquidations` | `GET /signals/liquidations` | Live liquidations |

### Sentiment and on-chain (free, no key)

| MCP tool | REST endpoint | What it returns |
|----------|---------------|-----------------|
| `get_fear_greed` | `GET /sentiment/fear-greed` | Fear & Greed index |
| `get_altcoin_season` | `GET /sentiment/altcoin-season` | Altcoin season index |
| `get_onchain_feed` | `GET /onchain/feed` | Whale transfers and large on-chain events |
| `get_exchange_flows` | `GET /onchain/flows` | Exchange netflow |
| `get_onchain_summary` | `GET /onchain/summary` | On-chain 24h summary |
| `list_onchain_stories` | `GET /onchain/stories` | On-chain stories and daily reports |
| `get_top_traders` | `GET /onchain/traders` | Top-trader positions |
| `list_scan_rules` | `GET /signals/rules` | Signal rule book |

### Models and analysis

| MCP tool | REST endpoint | What it returns |
|----------|---------------|-----------------|
| `get_signal_lab_analysis` | `GET /signal-lab/analysis` | 19 algorithms fused with order book, funding and liquidation data: direction, up-probability, confidence and reasons |
| `get_coin_signals` | `GET /signals/scan` | Market-wide signal scan |
| `get_coin_signal_detail` | `GET /signals/coin` | One coin on every timeframe |
| `predict_kronos` | `GET /kronos/predict` | Kronos time-series model prediction |
| `get_kronos_daily` | `GET /kronos/daily` | Daily Kronos forecasts and their review |
| `get_price_predictions` | `GET /price-predictions` | 1 to 10 year bear, base and bull scenarios |

### Records and utilities

| MCP tool | REST endpoint | What it returns |
|----------|---------------|-----------------|
| `get_signal_review` | `GET /signals/review` | Public history of past signals and outcomes |
| `list_strategies` | `GET /strategies` | Indicator and strategy article library |

Full parameters and response fields: [coinpred.com/developers](https://coinpred.com/developers/) or the [OpenAPI spec](https://coinpred.com/api/v1/openapi.json).

## Call the REST API

```bash
curl -H "Authorization: Bearer cpk_YOUR_KEY" \
  "https://coinpred.com/api/v1/signal-lab/analysis?symbol=BTCUSDT&interval=1h"
```

Runnable examples:

- Python: [`examples/python/signal_lab.py`](examples/python/signal_lab.py)
- Node.js: [`examples/node/signal-lab.mjs`](examples/node/signal-lab.mjs)

## Links

- Website: [coinpred.com](https://coinpred.com/)
- Developer Center: [coinpred.com/developers](https://coinpred.com/developers/)
- Signal history: [coinpred.com/review](https://coinpred.com/review/)
- On-chain monitor: [coinpred.com/onchain](https://coinpred.com/onchain/)

## License

The examples and configuration files in this repository are released under the [MIT License](LICENSE). Use of the Coinpred API and MCP server is subject to the terms on [coinpred.com](https://coinpred.com/).
