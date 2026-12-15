# MCP TDX Traffic

[![PyPI version](https://img.shields.io/pypi/v/mcp-tdx-traffic)](https://pypi.org/project/mcp-tdx-traffic/)
[![Python versions](https://img.shields.io/pypi/pyversions/mcp-tdx-traffic)](https://pypi.org/project/mcp-tdx-traffic/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/asgard-ai-platform/mcp-tdx-traffic)](https://github.com/asgard-ai-platform/mcp-tdx-traffic/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/asgard-ai-platform/mcp-tdx-traffic)](https://github.com/asgard-ai-platform/mcp-tdx-traffic/issues)
[![GitHub last commit](https://img.shields.io/github/last-commit/asgard-ai-platform/mcp-tdx-traffic)](https://github.com/asgard-ai-platform/mcp-tdx-traffic/commits/main)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)
[![GitHub release](https://img.shields.io/github/v/release/asgard-ai-platform/mcp-tdx-traffic)](https://github.com/asgard-ai-platform/mcp-tdx-traffic/releases)
[![Publish to PyPI](https://github.com/asgard-ai-platform/mcp-tdx-traffic/actions/workflows/publish.yml/badge.svg)](https://github.com/asgard-ai-platform/mcp-tdx-traffic/actions/workflows/publish.yml)

[繁體中文](README.zh-TW.md)

MCP Server for [TDX (Transport Data eXchange, 運輸資料流通服務平臺)](https://tdx.transportdata.tw/) — **Traffic & Road Network**.

Real-time traffic, road events, road network topology (link encoding), road safety hotspots, spatial reference. 30 tools for navigation and traffic intelligence.

Part of the [Asgard AI Platform](https://github.com/asgard-ai-platform) open-source ecosystem.

## What This Does

- **30 tools** exposed over MCP (stdio) that wrap the TDX (Transport Data eXchange) API
- Authenticates to TDX with OAuth2 client credentials (`TDX_CLIENT_ID` / `TDX_CLIENT_SECRET`)

### Use Cases

- **Highway traffic status** — `查國道路況`
- **Road construction events** — `施工資訊`
- **Traffic accident hotspots** — `查事故熱點`

## Quick Start

### Install

```bash
pip install git+https://github.com/asgard-ai-platform/mcp-tdx-traffic.git
```

Or clone and install locally:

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

### Use with Claude Code

After installing, register the server with the entry point `mcp-tdx-traffic`:

```bash
claude mcp add --transport stdio tdx-traffic -e TDX_CLIENT_ID=your_client_id -e TDX_CLIENT_SECRET=your_client_secret -- mcp-tdx-traffic
```

### Use with Claude Desktop

Add to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "tdx-traffic": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/asgard-ai-platform/mcp-tdx-traffic.git", "mcp-tdx-traffic"],
      "env": {
        "TDX_CLIENT_ID": "your_client_id",
        "TDX_CLIENT_SECRET": "your_client_secret"
      }
    }
  }
}
```

## Tools (30)

This server exposes **30 tools** across the Traffic & Road Network domain.

Run the server and use `tools/list` MCP method to enumerate them, or see [`mcp_server.py`](mcp_server.py) for the imported modules.

### Road Event (3)

| Tool | Description |
|------|-------------|
| `get_road_event` | 取得道路事件(施工/繞道/封閉/事故/活動)。 |
| `get_road_event_live` | 取得即時道路事件。 |
| `get_road_event_nearby` | 取得附近道路事件。 |

### Road Link (8)

| Tool | Description |
|------|-------------|
| `get_road_link` | 取得路段編碼(Link)資料。 |
| `get_road_link_shape` | 取得路段線型 GIS 資料。 |
| `get_road_node` | 取得路段節點(Node)資料。 |
| `get_road_milepost` | 取得里程標(Milepost)資料。 |
| `get_road_section` | 取得路段區間資料。 |
| `get_road_network_hierarchy` | 取得道路路網層級。 |
| `post_road_link_query` | 以路段ID清單批次查詢路段資料（POST）。 |
| `get_road_data_version` | 取得路段編碼資料版本。 |

### Safety (3)

| Tool | Description |
|------|-------------|
| `get_road_accident` | 取得交通事故資料。可依年度/縣市篩選。 |
| `get_road_safety_stats` | 取得道安統計。A1=死亡事故, A2=受傷事故, A3=財損事故。 |
| `get_road_safety_hotspot` | 取得事故熱點。 |

### Spatial (1)

| Tool | Description |
|------|-------------|
| `get_spatial_ref` | 取得空間參照資料。ref_type: Coordinate/Milepost/ReferencePoint/Section/Link。 |

### Traffic (15)

| Tool | Description |
|------|-------------|
| `get_traffic_vd` | 取得車輛偵測器(VD)基本資料。 |
| `get_traffic_vd_live` | 取得 VD 偵測器即時資料。 |
| `get_traffic_cctv` | 取得 CCTV 即時影像資料。 |
| `get_traffic_cms` | 取得資訊可變標誌(CMS)基本資料。 |
| `get_traffic_cms_live` | 取得 CMS 即時顯示資料。 |
| `get_traffic_etag` | 取得 ETag 門架基本資料。 |
| `get_traffic_etag_pair` | 取得 ETag 配對基本資料。 |
| `get_traffic_etag_live` | 取得 ETag 即時旅行時間。 |
| `get_traffic_section` | 取得路段基本/路段連結/路段線型資料。resource: Section/SectionLink/SectionShape。 |
| `get_traffic_live` | 取得道路即時路況（速度/旅行時間）。 |
| `get_traffic_congestion_level` | 取得道路壅塞等級。 |
| `get_traffic_news` | 取得路況最新消息。 |
| `get_traffic_authority` | 取得路況業管機關。 |
| `get_etag_stats` | 取得 ETC 統計資料（國道計程收費）。指標：M03A(5分鐘車流)/M04A(旅行時間)/M05A(旅次)/M06A(OD)/M07A(高架)/M08A(30秒)。 |
| `get_traffic_aps` | 取得有聲號誌(APS)資料。不帶 city 查業管機關。 |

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
