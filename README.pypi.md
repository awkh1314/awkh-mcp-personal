# AWKH MCP Personal Edition

<!-- mcp-name: io.github.awkh1314/awkh-mcp-personal -->

Source-available, noncommercial, local MCP stdio server. Inspect system, disk, bounded workspace files, and processes without an account, API key, remote server, or cloud dashboard. Read-only by default; optional local owner-defined fixed tasks run with your own OS privileges. This is a preview, not the hosted AWKH backend.

## Install

Python 3.11+; install the explicitly pinned preview:

```sh
python -m pip install awkh-mcp-personal==0.1.0rc1
awkh-mcp-personal --root /absolute/path/to/dedicated/workspace
```

Or using uvx in an MCP client: `uvx awkh-mcp-personal==0.1.0rc1 --root /absolute/path/to/dedicated/workspace`. Create the directory beforehand; run as a standard user, not Administrator/root. Clients must use direct argv, not shell interpolation. This process communicates via stdin/stdout.

The six default tools are read-only. File guards are not an OS sandbox; authorize only a dedicated workspace. Optional `--tasks` runs only owner-authored fixed argv commands and is disabled by default. Linux/Python 3.12 tested; Windows and macOS preview only.

[Full source and setup guide](https://github.com/awkh1314/awkh-mcp-personal) · [Security](https://github.com/awkh1314/awkh-mcp-personal/blob/main/SECURITY.md) · [PolyForm Noncommercial 1.0.0 license](https://github.com/awkh1314/awkh-mcp-personal/blob/main/LICENSE). Personal noncommercial use only, subject to the license.
