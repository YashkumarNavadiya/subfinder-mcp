# subfinder-mcp

[![PyPI](https://img.shields.io/pypi/v/subfinder-mcp.svg)](https://pypi.org/project/subfinder-mcp/) [![CI](https://github.com/YashkumarNavadiya/subfinder-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/YashkumarNavadiya/subfinder-mcp/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![MCP Registry](https://img.shields.io/badge/MCP_Registry-Published-38bdf8.svg)](https://registry.modelcontextprotocol.io/)

Zero-dependency MCP server for ProjectDiscovery Subfinder subdomain discovery.

## Highlights

- **Zero runtime dependencies** — pure Python standard library (`urllib`, `json`, `subprocess`, `ssl`), minimal supply-chain footprint.
- **Token-efficient output** — compact structured JSON responses designed to conserve LLM context.
- **Dual transport** — `stdio` (default for desktop clients) and `--http` (Streamable HTTP on `127.0.0.1:8000/mcp`).

## Quickstart & Client Configuration

### Claude Desktop / Cursor / VS Code (`uvx`)

```json
{
  "mcpServers": {
    "subfinder": {
      "command": "uvx",
      "args": [
        "subfinder-mcp"
      ],
      "env": {
        "SUBFINDER_MCP_ALLOWED_ROOTS": "your-subfinder-mcp-allowed-roots",
        "SUBFINDER_MCP_BIN": "your-subfinder-mcp-bin"
      }
    }
  }
}
```

### CLI Usage (`pip` / `pipx`)

```bash
pip install subfinder-mcp
subfinder-mcp           # stdio (default)
subfinder-mcp --http    # Streamable HTTP on 127.0.0.1:8000/mcp
```

## Tools (4)

| Tool | Description | Parameters |
|---|---|---|
| `subfinder_status` | Check subfinder binary availability | — |
| `subfinder_enum` | Enumerate subdomains for a domain (supports dry_run) | `domain`*, `dry_run` |
| `subfinder_sources` | List available Subfinder passive sources (supports dry_run) | `dry_run` |
| `subfinder_batch` | Enumerate subdomains for multiple root domains | `domains`*, `dry_run` |

*Parameters marked with `*` are required.*

## Environment Variables

| Variable | Required | Secret | Description |
|---|---|---|---|
| `SUBFINDER_MCP_ALLOWED_ROOTS` | No | No | Optional path-separated allowed root directories |
| `SUBFINDER_MCP_BIN` | No | No | Optional path override for subfinder binary |

## Security & License

- Scanned with `bandit` and tested with `pytest` on every commit via GitHub Actions CI.
- Dependabot vulnerability alerts and automated security updates enabled.
- **License:** MIT — see [LICENSE](LICENSE).

<!-- mcp-name: io.github.YashkumarNavadiya/subfinder-mcp -->
