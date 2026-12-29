"""Reproducible demo using synthetic files, actual MCP stdio requests."""
from __future__ import annotations
import asyncio, json, sys, tempfile
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "hello.txt").write_text("hello", encoding="utf-8")
        (root / "notes.md").write_text("Sample workspace.\n", encoding="utf-8")
        p = StdioServerParameters(command=sys.executable, args=["-m", "awkh_personal", "--root", str(root)])
        async with stdio_client(p) as (read, write):
            async with ClientSession(read, write) as s:
                await s.initialize()
                print(json.dumps({"event":"initialize","transport":"stdio","status":"connected"}))
                tools = await s.list_tools()
                print(json.dumps({"event":"tools/list","tools":[t.name for t in tools.tools]}))
                for name, args in [
                    ("filesystem_list", {"relative_path":"."}),
                    ("filesystem_hash", {"relative_path":"hello.txt"}),
                    ("filesystem_stat", {"relative_path":"../outside"}),
                ]:
                    response = await s.call_tool(name, args)
                    data = response.structuredContent
                    if data is None:
                        data = json.loads(response.content[0].text)
                    print(json.dumps({"event":name,"arguments":args,"receipt":data}, ensure_ascii=False))
if __name__ == "__main__":
    asyncio.run(main())
