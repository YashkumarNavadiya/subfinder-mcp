import json
from subfinder_mcp.server import TOOLS, handle_rpc_request


def test_initialize_ping_and_tools():
    assert handle_rpc_request({"jsonrpc": "2.0", "id": 1, "method": "ping"})["result"] == {}
    tl = handle_rpc_request({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
    assert len(tl["result"]["tools"]) == len(TOOLS)


def test_subfinder_dry_run():
    r = handle_rpc_request({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "subfinder_enum", "arguments": {"domain": "example.com", "dry_run": True}}})
    d = json.loads(r["result"]["content"][0]["text"])
    assert d["dry_run"] is True and "subfinder" in d["command"]
