# mcp-tdx-traffic

[![PyPI version](https://img.shields.io/pypi/v/mcp-tdx-traffic)](https://pypi.org/project/mcp-tdx-traffic/)
[![Python](https://img.shields.io/pypi/pyversions/mcp-tdx-traffic)](https://pypi.org/project/mcp-tdx-traffic/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub release](https://img.shields.io/github/v/release/asgard-ai-platform/mcp-tdx-traffic)](https://github.com/asgard-ai-platform/mcp-tdx-traffic/releases)
[![Publish to PyPI](https://github.com/asgard-ai-platform/mcp-tdx-traffic/actions/workflows/publish.yml/badge.svg)](https://github.com/asgard-ai-platform/mcp-tdx-traffic/actions/workflows/publish.yml)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)

MCP Server for [TDX (Transport Data eXchange, 運輸資料流通服務平臺)](https://tdx.transportdata.tw/) — **Traffic & Road Network**.

Real-time traffic, road events, road network topology (link encoding), road safety hotspots, spatial reference. 30 tools for navigation and traffic intelligence.

[繁體中文](README.zh-TW.md)

Part of the [Asgard AI Platform](https://github.com/asgard-ai-platform) open-source ecosystem.

## Use Cases

- **Highway traffic status** — `查國道路況`
- **Road construction events** — `施工資訊`
- **Traffic accident hotspots** — `查事故熱點`

## Quick Start

### Install from PyPI

```bash
pip install mcp-tdx-traffic
```

### Or clone and install locally

```bash
git clone https://github.com/asgard-ai-platform/mcp-tdx-traffic.git
cd mcp-tdx-traffic
uv venv && source .venv/bin/activate
uv pip install -e .
```

### Configure

1. Register at [TDX Portal](https://tdx.transportdata.tw/register)
2. Go to **會員中心 → API 金鑰** to obtain your `Client ID` / `Client Secret`
3. Set environment variables:

```bash
cp .env.example .env
# Edit .env:
# TDX_CLIENT_ID=your_client_id
# TDX_CLIENT_SECRET=your_client_secret
```

### Run

```bash
python mcp_server.py
```

### Claude Code / Claude Desktop Integration

```json
{
  "mcpServers": {
    "tdx-traffic": {
      "command": "python",
      "args": ["mcp_server.py"],
      "cwd": "/path/to/mcp-tdx-traffic",
      "env": {
        "TDX_CLIENT_ID": "your_client_id",
        "TDX_CLIENT_SECRET": "your_client_secret"
      }
    }
  }
}
```

## Tools

This server exposes **30 tools** across the Traffic & Road Network domain.

Run the server and use `tools/list` MCP method to enumerate them, or see [`mcp_server.py`](mcp_server.py) for the imported modules.

## Testing

```bash
# E2E smoke test (requires real TDX credentials)
TDX_CLIENT_ID=xxx TDX_CLIENT_SECRET=yyy python tests/test_all_tools.py
```

## License

MIT — see [LICENSE](LICENSE)

## See Also

This server is one of several [scenario-focused TDX MCPs](https://github.com/asgard-ai-platform):

- [mcp-tdx-bus](https://github.com/asgard-ai-platform/mcp-tdx-bus) — 公車與客運
- [mcp-tdx-rail](https://github.com/asgard-ai-platform/mcp-tdx-rail) — 軌道運輸
- [mcp-tdx-tourism](https://github.com/asgard-ai-platform/mcp-tdx-tourism) — 觀光
- [mcp-tdx-traffic](https://github.com/asgard-ai-platform/mcp-tdx-traffic) — 路況與路網
- [mcp-tdx-mobility](https://github.com/asgard-ai-platform/mcp-tdx-mobility) — 停車/單車/充電
- [mcp-tdx-airport](https://github.com/asgard-ai-platform/mcp-tdx-airport) — 航空航運
- [mcp-tdx-meta](https://github.com/asgard-ai-platform/mcp-tdx-meta) — 綜合服務（GIS/MaaS/Geocoding 等）
